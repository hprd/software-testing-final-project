/*
The MIT License (MIT)
Copyright (c) 2015 Alex Gyori
Copyright (c) 2022 Kaiyao Ke
Copyright (c) 2015 Owolabi Legunsen
Copyright (c) 2015 Darko Marinov
Copyright (c) 2015 August Shi


Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

The above copyright notice and this permission notice shall be
included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE
LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION
OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION
WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
*/


package edu.illinois.nondex.extensions;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.FileSystems;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.util.Collection;
import java.util.Map;

import edu.illinois.nondex.shuffling.ControlNondeterminism;

/**
 * Runtime dispatch for externally registered extensions.
 *
 * <p>Instrumented successful returns call {@link #apply(Object, ExtensionEntry, Object)}. The seeded
 * original/alternate choice reuses the public NonDex array shuffle on a fresh two-marker array, so seed, mode,
 * filter, range and exploration accounting are the existing NonDex mechanisms. This class lives under
 * {@code edu.illinois.nondex} so the NonDex filter attributes the choice to the intercepted API frame.
 */
public final class ExtensionRuntime {

    public static final String GENERATED_PACKAGE = "edu/illinois/nondex/extensions/generated/";

    private static final Object LOCK = new Object();

    private static ExtensionEntry[] entries = new ExtensionEntry[0];

    private ExtensionRuntime() {
    }

    /**
     * Dispatches one successful result through a registered extension.
     *
     * @param result the successful result of the unchanged API body
     * @param entry the generated extension entry for this hook
     * @param context the receiver for instance targets, the first reference argument for static targets, or null
     * @return the original result, the alternate result, or the stock NonDex result outside the guard
     */
    public static Object apply(Object result, ExtensionEntry entry, Object context) {
        entry.count(0);
        if (!entry.enabled || result == null || !applies(entry, result, context)) {
            entry.count(4);
            return entry.stockFallback ? ControlNondeterminism.shuffle((Object[]) result) : result;
        }
        entry.count(1);
        int mode = entry.fixtureMode;
        if (mode == ExtensionEntry.MODE_FORCE_ORIGINAL) {
            return result;
        }
        if (mode == ExtensionEntry.MODE_FORCE_ALTERNATE) {
            entry.count(3);
            return entry.alternate(result);
        }
        Boolean[] markers = {Boolean.FALSE, Boolean.TRUE};
        ControlNondeterminism.shuffle(markers);
        entry.count(2);
        if (markers[0].booleanValue()) {
            entry.count(3);
            return entry.alternate(result);
        }
        return result;
    }

    /**
     * Returns the generated binary class name for an extension identifier.
     *
     * @param id the registry entry identifier
     * @return the internal class name of the generated entry
     */
    public static String generatedName(String id) {
        try {
            byte[] digest = MessageDigest.getInstance("SHA-256").digest(id.getBytes(StandardCharsets.UTF_8));
            // Manual hex: avoid Formatter, whose internals reach NonDex-instrumented JDK paths.
            String digits = "0123456789abcdef";
            StringBuilder hex = new StringBuilder(GENERATED_PACKAGE).append('E');
            for (int i = 0; i < 8; i++) {
                hex.append(digits.charAt((digest[i] >> 4) & 0xf)).append(digits.charAt(digest[i] & 0xf));
            }
            return hex.toString();
        } catch (NoSuchAlgorithmException exc) {
            throw new IllegalStateException(exc);
        }
    }

    /**
     * Finds a registered entry, initializing its generated class if needed.
     *
     * @param id the registry entry identifier
     * @return the entry
     */
    public static ExtensionEntry find(String id) {
        for (ExtensionEntry entry : registered()) {
            if (entry.id.equals(id)) {
                return entry;
            }
        }
        try {
            Class.forName(generatedName(id).replace('/', '.'), true, null);
        } catch (ClassNotFoundException exc) {
            throw new IllegalArgumentException("Extension is not composed into this run: " + id, exc);
        }
        for (ExtensionEntry entry : registered()) {
            if (entry.id.equals(id)) {
                return entry;
            }
        }
        throw new IllegalStateException("Generated extension did not register: " + id);
    }

    /**
     * Returns the entries whose generated classes have been initialized.
     *
     * @return a copy of the registered entries
     */
    public static ExtensionEntry[] registered() {
        synchronized (LOCK) {
            return entries.clone();
        }
    }

    /**
     * Appends per-extension counters, if any extension was initialized in this JVM.
     *
     * @param path the report file
     * @throws IOException if the report cannot be written
     */
    public static void writeReport(Path path) throws IOException {
        ExtensionEntry[] current = registered();
        if (current.length == 0) {
            return;
        }
        StringBuilder report = new StringBuilder();
        for (ExtensionEntry entry : current) {
            long[] values = entry.snapshot();
            report.append(entry.id).append(" invocations=").append(values[0]).append(" eligible=").append(values[1])
                .append(" choices=").append(values[2]).append(" alternates=").append(values[3])
                .append(" fallback=").append(values[4]).append(String.format("%n"));
        }
        Files.write(path, report.toString().getBytes(StandardCharsets.UTF_8), StandardOpenOption.CREATE,
                StandardOpenOption.APPEND);
    }

    static void register(ExtensionEntry entry) {
        synchronized (LOCK) {
            ExtensionEntry[] next = new ExtensionEntry[entries.length + 1];
            System.arraycopy(entries, 0, next, 0, entries.length);
            next[entries.length] = entry;
            entries = next;
        }
    }

    private static boolean applies(ExtensionEntry entry, Object result, Object context) {
        if (entry.receiverNamePrefix != null
                && (!(context instanceof Class) || !((Class<?>) context).getName().startsWith(entry.receiverNamePrefix))) {
            return false;
        }
        if (entry.minimumResultLength >= 0
                && (!(result instanceof Object[]) || ((Object[]) result).length < entry.minimumResultLength)) {
            return false;
        }
        if (entry.contextExactClass != null
                && (context == null || !context.getClass().getName().equals(entry.contextExactClass))) {
            return false;
        }
        if (entry.contextMinimumSize >= 0) {
            int size;
            if (context instanceof Map) {
                size = ((Map<?, ?>) context).size();
            } else if (context instanceof Collection) {
                size = ((Collection<?>) context).size();
            } else {
                return false;
            }
            if (size < entry.contextMinimumSize) {
                return false;
            }
        }
        if (entry.contextDefaultFileSystem
                && (!(context instanceof Path) || ((Path) context).getFileSystem() != FileSystems.getDefault())) {
            return false;
        }
        return true;
    }
}
