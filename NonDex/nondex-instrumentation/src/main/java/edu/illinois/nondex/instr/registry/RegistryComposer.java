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


package edu.illinois.nondex.instr.registry;

import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.PrintWriter;
import java.io.StringWriter;
import java.net.URI;
import java.nio.ByteBuffer;
import java.nio.charset.StandardCharsets;
import java.nio.file.FileSystem;
import java.nio.file.FileSystems;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.nio.file.StandardCopyOption;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collection;
import java.util.Enumeration;
import java.util.HashSet;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.TreeMap;
import java.util.regex.Pattern;
import java.util.zip.ZipEntry;
import java.util.zip.ZipFile;
import java.util.zip.ZipOutputStream;

import edu.illinois.nondex.common.ConfigurationDefaults;
import edu.illinois.nondex.common.Level;
import edu.illinois.nondex.common.Logger;
import edu.illinois.nondex.extensions.ExtensionRuntime;

import com.google.gson.Gson;
import com.google.gson.GsonBuilder;
import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import org.objectweb.asm.ClassReader;
import org.objectweb.asm.ClassWriter;
import org.objectweb.asm.Opcodes;
import org.objectweb.asm.Type;
import org.objectweb.asm.tree.AbstractInsnNode;
import org.objectweb.asm.tree.ClassNode;
import org.objectweb.asm.tree.FieldInsnNode;
import org.objectweb.asm.tree.FieldNode;
import org.objectweb.asm.tree.InsnList;
import org.objectweb.asm.tree.InsnNode;
import org.objectweb.asm.tree.LdcInsnNode;
import org.objectweb.asm.tree.MethodInsnNode;
import org.objectweb.asm.tree.MethodNode;
import org.objectweb.asm.tree.TypeInsnNode;
import org.objectweb.asm.tree.VarInsnNode;
import org.objectweb.asm.util.CheckClassAdapter;
import org.objectweb.asm.util.Textifier;
import org.objectweb.asm.util.TraceMethodVisitor;

/**
 * Composes stock NonDex instrumentation with entries from an external extension registry.
 *
 * <p>NonDex contains only this generic mechanism. Each entry names an exact JDK method, a declarative guard and
 * a precompiled reviewed payload; no per-API behavior is part of NonDex. The stock instrumentation JAR and its
 * MD5 cache are never modified: output is a separate, content-addressed JAR.
 */
public final class RegistryComposer {

    public static final String SCHEMA = "nondex-registry-1";
    public static final String COMPOSER_VERSION = "nondex-registry-composer-1";
    public static final String TEMPLATE = "successful_reference_return_v1";
    public static final String CHOICE = "nondex_two_marker_v1";
    public static final String ADD = "add_uncovered";
    public static final String REPLACE = "replace_exact_stock_hook";
    public static final String MANIFEST = "META-INF/nondex-registry.json";

    private static final String NONDEX = "edu/illinois/nondex/";
    private static final String STOCK_OWNER = "edu/illinois/nondex/shuffling/ControlNondeterminism";
    private static final String STOCK_DESC = "([Ljava/lang/Object;)[Ljava/lang/Object;";
    private static final String RUNTIME = "edu/illinois/nondex/extensions/ExtensionRuntime";
    private static final String ENTRY = "edu/illinois/nondex/extensions/ExtensionEntry";
    private static final String APPLY_DESC = "(Ljava/lang/Object;L" + ENTRY + ";Ljava/lang/Object;)Ljava/lang/Object;";
    private static final String ENTRY_CTOR =
            "(Ljava/lang/String;ZLjava/lang/String;ILjava/lang/String;IZ)V";
    private static final long FIXED_TIME = 315532800000L;
    private static final Pattern NAME = Pattern.compile("[A-Za-z_$][A-Za-z0-9_$]*");
    private static final Pattern OWNER = Pattern.compile("[A-Za-z_$][A-Za-z0-9_$]*(/[A-Za-z_$][A-Za-z0-9_$]*)*");
    private static final Pattern ID = Pattern.compile("[a-z0-9][a-z0-9.-]*");
    private static final Set<String> GUARDS = new HashSet<String>(Arrays.asList("receiver_name_prefix",
            "minimum_result_length", "context_exact_class", "context_minimum_size", "context_default_filesystem"));

    private final Path registryPath;
    private final JsonObject registry;
    private final List<JsonObject> selected = new ArrayList<JsonObject>();
    private FileSystem jrt;

    private RegistryComposer(Path registryPath, Collection<String> candidates) throws IOException {
        this.registryPath = registryPath.toAbsolutePath().normalize();
        this.registry = JsonParser.parseString(new String(Files.readAllBytes(this.registryPath),
                StandardCharsets.UTF_8)).getAsJsonObject();
        if (!SCHEMA.equals(string(this.registry, "schema_version"))) {
            throw new RegistryException("Unsupported registry schema; expected " + SCHEMA);
        }
        this.checkCompatibility();
        Set<String> ids = new HashSet<String>();
        Set<String> remaining = new LinkedHashSet<String>(candidates);
        for (JsonElement element : this.registry.getAsJsonArray("entries")) {
            JsonObject entry = element.getAsJsonObject();
            String id = string(entry, "id");
            if (!ID.matcher(id).matches() || !ids.add(id)) {
                throw new RegistryException("Invalid or duplicate extension id: " + id);
            }
            boolean enabled = entry.has("enabled") && entry.get("enabled").getAsBoolean();
            if (enabled || remaining.remove(id)) {
                this.selected.add(entry);
            }
        }
        if (!remaining.isEmpty()) {
            throw new RegistryException("Unknown registry candidates: " + remaining);
        }
    }

    /**
     * Composes the selected registry entries with a stock instrumentation JAR.
     *
     * @param registry the external registry JSON file
     * @param candidates disabled entry ids explicitly staged for this run
     * @param stockJar the unchanged stock NonDex instrumentation JAR
     * @param outputRoot the directory under which a content-addressed output directory is created
     * @return the directory containing the composed {@code nondex-instr.jar}
     * @throws IOException if inputs cannot be read or the output cannot be written
     */
    public static Path compose(Path registry, Collection<String> candidates, Path stockJar, Path outputRoot)
            throws IOException {
        return new RegistryComposer(registry, candidates).composeInto(stockJar, outputRoot);
    }

    /**
     * Parses a comma-separated candidate list.
     *
     * @param value the list, possibly null or empty
     * @return the candidate ids
     */
    public static List<String> candidates(String value) {
        List<String> result = new ArrayList<String>();
        if (value != null) {
            for (String part : value.split(",")) {
                if (!part.trim().isEmpty()) {
                    result.add(part.trim());
                }
            }
        }
        return result;
    }

    static String sha256(byte[] data) {
        try {
            byte[] digest = MessageDigest.getInstance("SHA-256").digest(data);
            StringBuilder hex = new StringBuilder();
            for (byte b : digest) {
                hex.append(String.format("%02x", b & 0xff));
            }
            return hex.toString();
        } catch (NoSuchAlgorithmException exc) {
            throw new IllegalStateException(exc);
        }
    }

    private static String string(JsonObject object, String key) {
        if (!object.has(key) || !object.get(key).isJsonPrimitive()) {
            throw new RegistryException("Missing registry field: " + key);
        }
        return object.get(key).getAsString();
    }

    private static Map<String, byte[]> readJar(Path jar) throws IOException {
        Map<String, byte[]> entries = new TreeMap<String, byte[]>();
        try (ZipFile zip = new ZipFile(jar.toFile())) {
            Enumeration<? extends ZipEntry> all = zip.entries();
            while (all.hasMoreElements()) {
                ZipEntry entry = all.nextElement();
                if (entry.isDirectory()) {
                    continue;
                }
                try (InputStream in = zip.getInputStream(entry)) {
                    if (entries.put(entry.getName(), readAll(in)) != null) {
                        throw new RegistryException("Duplicate JAR entry: " + entry.getName());
                    }
                }
            }
        }
        return entries;
    }

    private static byte[] readAll(InputStream in) throws IOException {
        ByteArrayOutputStream out = new ByteArrayOutputStream();
        byte[] buffer = new byte[8192];
        int read;
        while ((read = in.read(buffer)) != -1) {
            out.write(buffer, 0, read);
        }
        return out.toByteArray();
    }

    private static ClassNode node(byte[] bytes) {
        ClassNode node = new ClassNode();
        new ClassReader(bytes).accept(node, 0);
        return node;
    }

    private static String trace(MethodNode method) {
        Textifier textifier = new Textifier();
        method.accept(new TraceMethodVisitor(textifier));
        StringWriter writer = new StringWriter();
        textifier.print(new PrintWriter(writer));
        return writer.toString();
    }

    private static boolean isStockShuffle(AbstractInsnNode insn) {
        if (!(insn instanceof MethodInsnNode)) {
            return false;
        }
        MethodInsnNode call = (MethodInsnNode) insn;
        return call.getOpcode() == Opcodes.INVOKESTATIC && STOCK_OWNER.equals(call.owner)
                && "shuffle".equals(call.name) && STOCK_DESC.equals(call.desc);
    }

    private static boolean isNonDexCall(AbstractInsnNode insn) {
        return insn instanceof MethodInsnNode && ((MethodInsnNode) insn).owner.startsWith(NONDEX);
    }

    private static AbstractInsnNode previous(AbstractInsnNode insn) {
        AbstractInsnNode current = insn.getPrevious();
        while (current != null && current.getOpcode() < 0) {
            current = current.getPrevious();
        }
        return current;
    }

    private static byte[] write(ClassNode node) {
        ClassWriter writer = new ClassWriter(ClassWriter.COMPUTE_MAXS);
        node.accept(writer);
        byte[] result = writer.toByteArray();
        new ClassReader(result).accept(new CheckClassAdapter(new ClassWriter(0)), 0);
        return result;
    }

    private static void writeJar(Path jar, Map<String, byte[]> entries) throws IOException {
        Path temp = jar.resolveSibling(jar.getFileName() + ".tmp");
        try (ZipOutputStream out = new ZipOutputStream(Files.newOutputStream(temp))) {
            for (Map.Entry<String, byte[]> entry : entries.entrySet()) {
                ZipEntry zipEntry = new ZipEntry(entry.getKey());
                zipEntry.setTime(FIXED_TIME);
                out.putNextEntry(zipEntry);
                out.write(entry.getValue());
                out.closeEntry();
            }
        }
        Files.move(temp, jar, StandardCopyOption.REPLACE_EXISTING);
    }

    private void checkCompatibility() throws IOException {
        if (!this.registry.has("compatibility")) {
            return;
        }
        JsonObject compatibility = this.registry.getAsJsonObject("compatibility");
        if (compatibility.has("modules_sha256")) {
            Path modules = Paths.get(System.getProperty("java.home"), "lib", "modules");
            if (!Files.isRegularFile(modules)
                    || !sha256(Files.readAllBytes(modules)).equals(string(compatibility, "modules_sha256"))) {
                throw new RegistryException("Registry JDK compatibility mismatch: " + modules);
            }
        }
    }

    private Path composeInto(Path stockJar, Path outputRoot) throws IOException {
        Map<String, byte[]> stock = readJar(stockJar);
        Map<String, byte[]> entries = new TreeMap<String, byte[]>(stock);
        Set<String> changed = new HashSet<String>();
        Set<String> targets = new HashSet<String>();
        Map<String, String> payloadOwners = new TreeMap<String, String>();
        JsonArray report = new JsonArray();
        MessageDigest inputs = digest();
        update(inputs, COMPOSER_VERSION);
        update(inputs, Files.readAllBytes(this.registryPath));
        for (Map.Entry<String, byte[]> entry : stock.entrySet()) {
            update(inputs, entry.getKey());
            update(inputs, entry.getValue());
        }
        for (JsonObject entry : this.selected) {
            update(inputs, string(entry, "id"));
            JsonObject target = entry.getAsJsonObject("target");
            String key = string(target, "owner") + "." + string(target, "name") + string(target, "descriptor");
            if (!targets.add(key)) {
                throw new RegistryException("Version 1 permits one extension per exact method: " + key);
            }
            JsonObject row = this.composeEntry(entry, entries, stock, changed, payloadOwners, inputs);
            report.add(row);
        }
        for (Map.Entry<String, byte[]> entry : stock.entrySet()) {
            if (!changed.contains(entry.getKey()) && !Arrays.equals(entry.getValue(),
                    entries.get(entry.getKey()))) {
                throw new RegistryException("Untargeted stock entry changed: " + entry.getKey());
            }
        }
        String digest = hex(inputs.digest());
        JsonObject manifest = new JsonObject();
        manifest.addProperty("composer", COMPOSER_VERSION);
        manifest.addProperty("input_digest", digest);
        manifest.addProperty("registry", this.registryPath.toString());
        manifest.addProperty("registry_sha256", sha256(Files.readAllBytes(this.registryPath)));
        manifest.addProperty("stock_entries", stock.size());
        int untouched = 0;
        for (String name : stock.keySet()) {
            if (!changed.contains(name)) {
                untouched++;
            }
        }
        manifest.addProperty("untouched_stock_entries", untouched);
        manifest.add("entries", report);
        Gson gson = new GsonBuilder().setPrettyPrinting().disableHtmlEscaping().create();
        JsonObject embedded = manifest.deepCopy();
        embedded.remove("registry");
        entries.put(MANIFEST, (gson.toJson(embedded) + "\n").getBytes(StandardCharsets.UTF_8));
        Path out = outputRoot.resolve(digest.substring(0, 16));
        Path jar = out.resolve(ConfigurationDefaults.INSTRUMENTATION_JAR);
        Files.createDirectories(out);
        if (Files.isRegularFile(jar) && Arrays.equals(readJar(jar).get(MANIFEST), entries.get(MANIFEST))) {
            Logger.getGlobal().log(Level.INFO, "Reusing composed registry instrumentation " + jar);
        } else {
            writeJar(jar, entries);
        }
        manifest.addProperty("jar_sha256", sha256(Files.readAllBytes(jar)));
        Files.write(out.resolve("manifest.json"), (gson.toJson(manifest) + "\n").getBytes(StandardCharsets.UTF_8));
        Logger.getGlobal().log(Level.INFO, "Composed " + this.selected.size() + " registry extension(s) into " + jar);
        return out;
    }

    private JsonObject composeEntry(JsonObject entry, Map<String, byte[]> entries, Map<String, byte[]> stock,
            Set<String> changed, Map<String, String> payloadOwners, MessageDigest inputs) throws IOException {
        String id = string(entry, "id");
        JsonObject target = entry.getAsJsonObject("target");
        JsonObject hook = entry.getAsJsonObject("hook");
        JsonObject guard = entry.has("guard") ? entry.getAsJsonObject("guard") : new JsonObject();
        JsonObject behavior = entry.getAsJsonObject("behavior");
        String policy = string(entry.getAsJsonObject("stock_conflict"), "policy");
        String owner = string(target, "owner");
        String name = string(target, "name");
        String desc = string(target, "descriptor");
        boolean isStatic = "static".equals(string(target, "invocation"));
        if (!"java.base".equals(string(target, "module")) || !OWNER.matcher(owner).matches()
                || !NAME.matcher(name).matches() || owner.startsWith(NONDEX)
                || !isStatic && !"instance".equals(string(target, "invocation"))) {
            throw new RegistryException(id + ": unsupported target");
        }
        if (!TEMPLATE.equals(string(hook, "template"))) {
            throw new RegistryException(id + ": unsupported hook template");
        }
        if (!CHOICE.equals(string(entry.getAsJsonObject("choice"), "adapter"))) {
            throw new RegistryException(id + ": unsupported choice adapter");
        }
        if (!ADD.equals(policy) && !REPLACE.equals(policy)) {
            throw new RegistryException(id + ": unsupported stock conflict policy");
        }
        Type returnType = Type.getReturnType(desc);
        boolean referenceArray = returnType.getSort() == Type.ARRAY && returnType.getDimensions() == 1
                && returnType.getElementType().getSort() == Type.OBJECT;
        if (returnType.getSort() != Type.OBJECT && !referenceArray) {
            throw new RegistryException(id + ": only reference or one-dimensional reference-array returns supported");
        }
        if (REPLACE.equals(policy) && !referenceArray) {
            throw new RegistryException(id + ": stock replacement requires a reference-array return");
        }
        for (String key : guard.keySet()) {
            if (!GUARDS.contains(key)) {
                throw new RegistryException(id + ": unknown guard " + key);
            }
        }
        String prefix = guard.has("receiver_name_prefix") ? string(guard, "receiver_name_prefix") : null;
        if (prefix != null && (isStatic || !"java/lang/Class".equals(owner) || !prefix.endsWith("."))) {
            throw new RegistryException(id + ": receiver_name_prefix needs a Class receiver and a package boundary");
        }
        int minimumLength = guard.has("minimum_result_length") ? guard.get("minimum_result_length").getAsInt() : -1;
        if (minimumLength >= 0 && !referenceArray) {
            throw new RegistryException(id + ": minimum_result_length needs an array return");
        }
        String exactClass = guard.has("context_exact_class") ? string(guard, "context_exact_class") : null;
        int minimumSize = guard.has("context_minimum_size") ? guard.get("context_minimum_size").getAsInt() : -1;
        boolean defaultFs = guard.has("context_default_filesystem")
                && guard.get("context_default_filesystem").getAsBoolean();

        String payloadOwner = string(behavior, "owner");
        String payloadName = string(behavior, "name");
        String payloadDesc = string(behavior, "descriptor");
        if (!payloadDesc.equals("(" + returnType.getDescriptor() + ")" + returnType.getDescriptor())
                || !OWNER.matcher(payloadOwner).matches() || payloadOwner.startsWith(NONDEX)) {
            throw new RegistryException(id + ": payload must be a static transform of the target return type");
        }
        JsonObject artifact = behavior.getAsJsonObject("artifact");
        Path payloadJar = this.registryPath.getParent().resolve(string(artifact, "path")).normalize();
        byte[] payloadBytes = Files.readAllBytes(payloadJar);
        if (!sha256(payloadBytes).equals(string(artifact, "sha256"))) {
            throw new RegistryException(id + ": payload artifact hash mismatch " + payloadJar);
        }
        update(inputs, payloadBytes);
        Map<String, byte[]> payload = readJar(payloadJar);
        if (!payload.containsKey(payloadOwner + ".class")) {
            throw new RegistryException(id + ": payload artifact lacks " + payloadOwner);
        }
        this.checkPayloadMethod(id, payload.get(payloadOwner + ".class"), payloadName, payloadDesc);
        for (Map.Entry<String, byte[]> cls : payload.entrySet()) {
            String file = cls.getKey();
            if (file.startsWith("META-INF/")) {
                continue;
            }
            if (!file.endsWith(".class") || file.startsWith(NONDEX) || stock.containsKey(file)
                    || this.jdkHasClass(file)) {
                throw new RegistryException(id + ": payload entry collides or is not a class: " + file);
            }
            String previous = payloadOwners.get(file);
            String hash = sha256(cls.getValue());
            if (previous != null && !previous.equals(hash)) {
                throw new RegistryException(id + ": payload class differs between entries: " + file);
            }
            payloadOwners.put(file, hash);
            entries.put(file, cls.getValue());
        }

        String classFile = owner + ".class";
        byte[] original = entries.containsKey(classFile) ? entries.get(classFile) : this.jdkClass(classFile);
        update(inputs, original);
        String generated = ExtensionRuntime.generatedName(id);
        JsonObject inspection = new JsonObject();
        byte[] transformed = this.transform(id, original, name, desc, isStatic, policy, generated,
                hook.get("expected_return_hooks").getAsInt(), inspection);
        entries.put(classFile, transformed);
        changed.add(classFile);
        entries.put(generated + ".class", generateEntry(generated, id, REPLACE.equals(policy), prefix, minimumLength,
                exactClass, minimumSize, defaultFs, returnType, payloadOwner, payloadName, payloadDesc));

        JsonObject row = new JsonObject();
        row.addProperty("id", id);
        row.addProperty("target", owner + "." + name + desc);
        row.addProperty("policy", policy);
        row.addProperty("generated_entry", generated);
        row.addProperty("payload_sha256", string(artifact, "sha256"));
        row.addProperty("original_class_sha256", sha256(original));
        row.addProperty("transformed_class_sha256", sha256(transformed));
        row.add("inspection", inspection);
        return row;
    }

    private void checkPayloadMethod(String id, byte[] bytes, String name, String desc) {
        for (MethodNode method : node(bytes).methods) {
            int required = Opcodes.ACC_PUBLIC | Opcodes.ACC_STATIC;
            if (method.name.equals(name) && method.desc.equals(desc) && (method.access & required) == required) {
                return;
            }
        }
        throw new RegistryException(id + ": payload lacks public static " + name + desc);
    }

    private byte[] transform(String id, byte[] bytes, String name, String desc, boolean isStatic, String policy,
            String generated, int expected, JsonObject inspection) {
        ClassNode node = node(bytes);
        MethodNode method = null;
        int matches = 0;
        for (MethodNode candidate : node.methods) {
            if (candidate.name.equals(name) && candidate.desc.equals(desc)) {
                method = candidate;
                matches++;
            }
        }
        if (matches != 1) {
            throw new RegistryException(id + ": exact target method count " + matches);
        }
        if ((method.access & (Opcodes.ACC_NATIVE | Opcodes.ACC_ABSTRACT)) != 0
                || ((method.access & Opcodes.ACC_STATIC) != 0) != isStatic) {
            throw new RegistryException(id + ": target must be concrete with the declared invocation kind");
        }
        Type[] arguments = Type.getArgumentTypes(desc);
        boolean hasContext = !isStatic || arguments.length > 0
                && (arguments[0].getSort() == Type.OBJECT || arguments[0].getSort() == Type.ARRAY);
        Type returnType = Type.getReturnType(desc);
        int returns = 0;
        int hooks = 0;
        int nondexCalls = 0;
        for (AbstractInsnNode insn : method.instructions) {
            if (insn.getOpcode() == Opcodes.ARETURN) {
                returns++;
            }
            if (isStockShuffle(insn)) {
                hooks++;
            }
            if (isNonDexCall(insn)) {
                nondexCalls++;
            }
        }
        inspection.addProperty("returns", returns);
        inspection.addProperty("stock_hooks_before", hooks);
        inspection.addProperty("nondex_calls_before", nondexCalls);
        if (returns != expected) {
            throw new RegistryException(id + ": return-hook count " + returns + " != " + expected);
        }
        if (REPLACE.equals(policy) && (hooks != expected || nondexCalls != hooks)) {
            throw new RegistryException(id + ": expected exact stock hook absent or ambiguous");
        }
        if (ADD.equals(policy) && nondexCalls != 0) {
            throw new RegistryException(id + ": stock overlap requires explicit replace_exact_stock_hook");
        }
        Map<String, String> untouched = new TreeMap<String, String>();
        for (MethodNode other : node.methods) {
            if (other != method) {
                untouched.put(other.name + other.desc, trace(other));
            }
        }
        for (AbstractInsnNode insn : method.instructions.toArray()) {
            if (insn.getOpcode() != Opcodes.ARETURN) {
                continue;
            }
            InsnList call = new InsnList();
            call.add(new FieldInsnNode(Opcodes.GETSTATIC, generated, "INSTANCE", "L" + ENTRY + ";"));
            call.add(hasContext ? new VarInsnNode(Opcodes.ALOAD, 0) : new InsnNode(Opcodes.ACONST_NULL));
            call.add(new MethodInsnNode(Opcodes.INVOKESTATIC, RUNTIME, "apply", APPLY_DESC, false));
            if (REPLACE.equals(policy)) {
                AbstractInsnNode cast = previous(insn);
                AbstractInsnNode shuffle = cast == null ? null : previous(cast);
                if (!(cast instanceof TypeInsnNode) || cast.getOpcode() != Opcodes.CHECKCAST
                        || !((TypeInsnNode) cast).desc.equals(returnType.getInternalName())
                        || !isStockShuffle(shuffle)) {
                    throw new RegistryException(id + ": expected stock shuffle, cast, return pattern");
                }
                method.instructions.insert(shuffle, call);
                method.instructions.remove(shuffle);
            } else {
                call.add(new TypeInsnNode(Opcodes.CHECKCAST, returnType.getInternalName()));
                method.instructions.insertBefore(insn, call);
            }
        }
        byte[] result = write(node);
        ClassNode after = node(result);
        for (MethodNode other : after.methods) {
            if (other.name.equals(name) && other.desc.equals(desc)) {
                int added = 0;
                int remaining = 0;
                for (AbstractInsnNode insn : other.instructions) {
                    if (isStockShuffle(insn)) {
                        remaining++;
                    }
                    if (insn instanceof MethodInsnNode && RUNTIME.equals(((MethodInsnNode) insn).owner)) {
                        added++;
                    }
                }
                if (added != expected || remaining != 0) {
                    throw new RegistryException(id + ": composition verification failed");
                }
                inspection.addProperty("extension_hooks", added);
                inspection.addProperty("remaining_stock_hooks", remaining);
            } else if (!trace(other).equals(untouched.remove(other.name + other.desc))) {
                throw new RegistryException(id + ": unrelated method changed " + other.name + other.desc);
            }
        }
        if (!untouched.isEmpty()) {
            throw new RegistryException(id + ": unrelated method removed");
        }
        inspection.addProperty("unrelated_methods_verified", after.methods.size() - 1);
        return result;
    }

    private static byte[] generateEntry(String generated, String id, boolean stockFallback, String prefix,
            int minimumLength, String exactClass, int minimumSize, boolean defaultFs, Type returnType,
            String payloadOwner, String payloadName, String payloadDesc) {
        ClassNode node = new ClassNode();
        node.version = Opcodes.V1_8;
        node.access = Opcodes.ACC_PUBLIC | Opcodes.ACC_FINAL | Opcodes.ACC_SUPER;
        node.name = generated;
        node.superName = ENTRY;
        node.sourceFile = "registry:" + id;
        node.fields.add(new FieldNode(Opcodes.ACC_PUBLIC | Opcodes.ACC_STATIC
                | Opcodes.ACC_FINAL, "INSTANCE", "L" + ENTRY + ";", null, null));

        MethodNode clinit = new MethodNode(Opcodes.ACC_STATIC, "<clinit>", "()V", null, null);
        clinit.instructions.add(new TypeInsnNode(Opcodes.NEW, generated));
        clinit.instructions.add(new InsnNode(Opcodes.DUP));
        clinit.instructions.add(new MethodInsnNode(Opcodes.INVOKESPECIAL, generated, "<init>", "()V", false));
        clinit.instructions.add(new FieldInsnNode(Opcodes.PUTSTATIC, generated, "INSTANCE", "L" + ENTRY + ";"));
        clinit.instructions.add(new InsnNode(Opcodes.RETURN));
        node.methods.add(clinit);

        MethodNode init = new MethodNode(Opcodes.ACC_PRIVATE, "<init>", "()V", null, null);
        InsnList code = init.instructions;
        code.add(new VarInsnNode(Opcodes.ALOAD, 0));
        code.add(new LdcInsnNode(id));
        code.add(new InsnNode(stockFallback ? Opcodes.ICONST_1 : Opcodes.ICONST_0));
        code.add(prefix == null ? new InsnNode(Opcodes.ACONST_NULL) : new LdcInsnNode(prefix));
        code.add(new LdcInsnNode(Integer.valueOf(minimumLength)));
        code.add(exactClass == null ? new InsnNode(Opcodes.ACONST_NULL)
                : new LdcInsnNode(exactClass));
        code.add(new LdcInsnNode(Integer.valueOf(minimumSize)));
        code.add(new InsnNode(defaultFs ? Opcodes.ICONST_1 : Opcodes.ICONST_0));
        code.add(new MethodInsnNode(Opcodes.INVOKESPECIAL, ENTRY, "<init>", ENTRY_CTOR, false));
        code.add(new InsnNode(Opcodes.RETURN));
        node.methods.add(init);

        MethodNode alternate = new MethodNode(Opcodes.ACC_PROTECTED, "alternate",
                "(Ljava/lang/Object;)Ljava/lang/Object;", null, null);
        alternate.instructions.add(new VarInsnNode(Opcodes.ALOAD, 1));
        alternate.instructions.add(new TypeInsnNode(Opcodes.CHECKCAST, returnType.getInternalName()));
        alternate.instructions.add(new MethodInsnNode(Opcodes.INVOKESTATIC, payloadOwner, payloadName, payloadDesc,
                false));
        alternate.instructions.add(new InsnNode(Opcodes.ARETURN));
        node.methods.add(alternate);
        return write(node);
    }

    private static MessageDigest digest() {
        try {
            return MessageDigest.getInstance("SHA-256");
        } catch (NoSuchAlgorithmException exc) {
            throw new IllegalStateException(exc);
        }
    }

    private static void update(MessageDigest digest, String value) {
        update(digest, value.getBytes(StandardCharsets.UTF_8));
    }

    private static void update(MessageDigest digest, byte[] value) {
        digest.update(ByteBuffer.allocate(8).putLong(value.length).array());
        digest.update(value);
    }

    private static String hex(byte[] bytes) {
        StringBuilder hex = new StringBuilder();
        for (byte b : bytes) {
            hex.append(String.format("%02x", b & 0xff));
        }
        return hex.toString();
    }

    private FileSystem jrt() {
        if (this.jrt == null) {
            this.jrt = FileSystems.getFileSystem(URI.create("jrt:/"));
        }
        return this.jrt;
    }

    private boolean jdkHasClass(String file) {
        return Files.exists(this.jrt().getPath("/modules/java.base", file));
    }

    private byte[] jdkClass(String file) throws IOException {
        Path path = this.jrt().getPath("/modules/java.base", file);
        if (!Files.isRegularFile(path)) {
            throw new RegistryException("Target class not found in java.base: " + file);
        }
        return Files.readAllBytes(path);
    }
}
