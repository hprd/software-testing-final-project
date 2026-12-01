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

/**
 * One externally registered extension point.
 *
 * <p>Subclasses are generated at build time from an external registry entry. NonDex itself contains no
 * per-API behavior: the generated subclass supplies the guard constants and forwards
 * {@link #alternate(Object)} to a reviewed payload. Counters are diagnostics, updated under the entry lock.
 */
public abstract class ExtensionEntry {

    public static final int MODE_SEEDED = 0;
    public static final int MODE_FORCE_ORIGINAL = 1;
    public static final int MODE_FORCE_ALTERNATE = 2;

    public final String id;
    public final boolean stockFallback;
    public final String receiverNamePrefix;
    public final int minimumResultLength;
    public final String contextExactClass;
    public final int contextMinimumSize;
    public final boolean contextDefaultFileSystem;

    /** Production switch: when false, calls take the stock path. */
    public volatile boolean enabled = true;

    /** Fixture-only control; distinct from production disable semantics. */
    public volatile int fixtureMode = MODE_SEEDED;

    public long invocations;
    public long eligible;
    public long choices;
    public long alternates;
    public long fallback;

    protected ExtensionEntry(String id, boolean stockFallback, String receiverNamePrefix, int minimumResultLength,
            String contextExactClass, int contextMinimumSize, boolean contextDefaultFileSystem) {
        this.id = id;
        this.stockFallback = stockFallback;
        this.receiverNamePrefix = receiverNamePrefix;
        this.minimumResultLength = minimumResultLength;
        this.contextExactClass = contextExactClass;
        this.contextMinimumSize = contextMinimumSize;
        this.contextDefaultFileSystem = contextDefaultFileSystem;
        ExtensionRuntime.register(this);
    }

    /**
     * Returns the reviewed alternate behavior for an eligible original result.
     *
     * @param original the successful result produced by the unchanged API body
     * @return the alternate result
     */
    protected abstract Object alternate(Object original);

    synchronized long[] snapshot() {
        return new long[] {this.invocations, this.eligible, this.choices, this.alternates, this.fallback};
    }

    synchronized void count(int kind) {
        switch (kind) {
            case 0:
                this.invocations++;
                break;
            case 1:
                this.eligible++;
                break;
            case 2:
                this.choices++;
                break;
            case 3:
                this.alternates++;
                break;
            default:
                this.fallback++;
                break;
        }
    }
}
