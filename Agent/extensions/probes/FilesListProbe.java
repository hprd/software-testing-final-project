package registryprobe;

import edu.illinois.nondex.common.NonDex;
import edu.illinois.nondex.extensions.ExtensionEntry;
import edu.illinois.nondex.extensions.ExtensionRuntime;
import edu.illinois.nondex.shuffling.ControlNondeterminism;
import java.io.File;
import java.io.IOException;
import java.io.UncheckedIOException;
import java.lang.reflect.Method;
import java.net.URI;
import java.nio.file.*;
import java.util.*;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.stream.Collectors;
import java.util.stream.Stream;

/** Controls for the files-list-first-pair-swap-v1 registry entry; independent of the payload source. */
public final class FilesListProbe {
    static ExtensionEntry cache;
    static ExtensionEntry e() {
        if (cache != null) return cache;
        try { cache = ExtensionRuntime.find(System.getProperty("probe.entry")); }
        catch (IllegalArgumentException notComposed) {
            cache = new ExtensionEntry("inert-plain-control", false, null, -1, null, -1, false) {
                protected Object alternate(Object o) { throw new AssertionError("inert"); }
            };
        }
        return cache;
    }
    static void check(boolean ok, String why) { if (!ok) throw new AssertionError(why); }
    /** Payload under test, named by the registry entry (probe.payload); controls do not assume a specific order. */
    static Stream<Path> perturbRaw(Stream<Path> original) {
        try {
            Method m = Class.forName(System.getProperty("probe.payload"), true, null).getMethod("perturb", Stream.class);
            return (Stream<Path>) m.invoke(null, original);
        } catch (java.lang.reflect.InvocationTargetException e) {
            throw new AssertionError("payload threw " + e.getCause(), e.getCause());
        } catch (ReflectiveOperationException e) { throw new AssertionError(e); }
    }
    static Map<Path, Integer> counts(List<Path> l) { Map<Path, Integer> m = new TreeMap<>(); for (Path p : l) m.merge(p, 1, Integer::sum); return m; }
    static Path dir(int n) throws IOException {
        Path d = Files.createTempDirectory("registry-files-list");
        for (int i = 0; i < n; i++) Files.write(d.resolve("entry-" + i + ".txt"), new byte[] {(byte) i});
        return d;
    }
    static List<Path> list(Path d) throws IOException { try (Stream<Path> s = Files.list(d)) { return s.collect(Collectors.toList()); } }
    static List<Path> list(Path d, int mode) throws IOException { e().fixtureMode = mode; try { return list(d); } finally { e().fixtureMode = ExtensionEntry.MODE_SEEDED; } }
    static List<Path> swapped(List<Path> l) { List<Path> r = new ArrayList<>(l); if (r.size() >= 2) Collections.swap(r, 0, 1); return r; }
    static int fds() { return new File("/proc/self/fd").list().length; }

    static void resourceControls(Path first) {
        AtomicInteger closes = new AtomicInteger();
        Stream<Path> untouched = Stream.<Path>generate(() -> {
            throw new AssertionError("closed without traversal");
        }).onClose(closes::incrementAndGet);
        Stream<Path> wrapper = perturbRaw(untouched);
        wrapper.close();
        wrapper.close();
        check(closes.get() == 1, "close before traversal must reach source exactly once");

        UncheckedIOException error = new UncheckedIOException(new IOException("second read"));
        try (Stream<Path> wrapped = perturbRaw(failingSecondRead(first, error))) {
            wrapped.collect(Collectors.toList());
            throw new AssertionError("full traversal swallowed I/O failure");
        } catch (UncheckedIOException actual) {
            check(actual == error, "traversal I/O failure changed");
        }

        boolean originalFailed = firstReadFailed(failingSecondRead(first, error), error);
        boolean alternateFailed = firstReadFailed(perturbRaw(failingSecondRead(first, error)), error);
        check(!originalFailed, "unwrapped first read should succeed");
        System.out.println("PAYLOAD_IO_TIMING original_findFirst_threw=" + originalFailed
                + " alternate_findFirst_threw=" + alternateFailed);
    }

    static Stream<Path> failingSecondRead(Path first, UncheckedIOException error) {
        AtomicInteger reads = new AtomicInteger();
        return Stream.generate(() -> {
            if (reads.getAndIncrement() == 0) {
                return first;
            }
            throw error;
        });
    }

    static boolean firstReadFailed(Stream<Path> source, UncheckedIOException expected) {
        try (Stream<Path> stream = source) {
            check(stream.findFirst().isPresent(), "first read lost the available entry");
            return false;
        } catch (UncheckedIOException actual) {
            check(actual == expected, "first-read I/O failure changed");
            return true;
        }
    }

    static void contracts(boolean plain) throws Exception {
        Path a = Paths.get("a"), b = Paths.get("b"), c = Paths.get("c");
        resourceControls(a);
        check(perturbRaw(Stream.empty()).count() == 0, "payload empty");
        check(perturb(Stream.of(a)).equals(Arrays.asList(a)), "payload singleton");
        List<Path> dup = Arrays.asList(a, b, b, c);
        check(counts(perturb(dup.stream())).equals(counts(dup)), "payload must preserve entries/multiplicity");
        List<Path> distinct = Arrays.asList(a, b, c);
        List<Path> once = perturb(distinct.stream());
        check(counts(once).equals(counts(distinct)) && !once.equals(distinct), "payload must produce a different order: " + once);
        check(once.equals(perturb(distinct.stream())), "payload must be deterministic for the same input");
        AtomicInteger pulled = new AtomicInteger();
        AtomicInteger closed = new AtomicInteger();
        Iterator<Path> source = Arrays.asList(a, b, c, Paths.get("d")).iterator();
        Stream<Path> counted = Stream.generate(() -> { pulled.incrementAndGet(); return source.next(); }).limit(4).onClose(closed::incrementAndGet);
        Stream<Path> wrapped = perturbRaw(counted);
        check(pulled.get() == 0, "payload traversed at construction (Files.list is lazily populated)");
        wrapped.findFirst().get();
        check(pulled.get() <= 2, "first-pair experiment exceeded two reads on findFirst(): " + pulled.get());
        System.out.println("PAYLOAD_READ_AHEAD findFirst_pulled=" + pulled.get() + " of 4");
        wrapped.close();
        check(closed.get() == 1, "close did not propagate");
        if (plain) { System.out.println("PLAIN_PAYLOAD_CONTROLS_PASSED"); return; }
        for (int n : new int[] {0, 1, 2, 5}) {
            Path d = dir(n);
            long eligible = e().eligible, fallback = e().fallback;
            List<Path> original = list(d, ExtensionEntry.MODE_FORCE_ORIGINAL), alternate = list(d, ExtensionEntry.MODE_FORCE_ALTERNATE);
            check(original.size() == n && new HashSet<>(original).equals(new HashSet<>(alternate)) && alternate.size() == n, "membership n=" + n);
            check(list(d, ExtensionEntry.MODE_FORCE_ALTERNATE).equals(alternate), "alternate not deterministic n=" + n);
            if (n >= 2) check(!alternate.equals(original), "alternate order unchanged n=" + n);
            List<Path> s1 = new ArrayList<>(original), s2 = new ArrayList<>(alternate); Collections.sort(s1); Collections.sort(s2);
            check(s1.equals(s2), "sorted consumer n=" + n);
            check(e().eligible - eligible == 3 && e().fallback == fallback, "eligibility n=" + n);
        }
        Path d = dir(5);
        int baseline = fds();
        e().fixtureMode = ExtensionEntry.MODE_FORCE_ALTERNATE;
        Stream<Path> open = Files.list(d);
        open.iterator().next();
        open.close();
        e().fixtureMode = ExtensionEntry.MODE_SEEDED;
        check(fds() == baseline, "directory stream not closed: " + baseline + " -> " + fds());
        boolean rejected = false;
        try { open.iterator().next(); } catch (IllegalStateException expected) { rejected = true; }
        check(rejected, "closed stream still traversable");
        long invocations = e().invocations;
        try { Files.list(d.resolve("missing")); check(false, "missing directory listed"); } catch (NoSuchFileException expected) { }
        check(e().invocations == invocations, "exception path reached the return hook");
        System.out.println("FILES_LIST_CONTRACT_CONTROLS_PASSED");
    }
    static List<Path> perturb(Stream<Path> s) { return perturbRaw(s).collect(Collectors.toList()); }

    static void paired() throws Exception {
        Path d = dir(3);
        List<Path> first = list(d, ExtensionEntry.MODE_FORCE_ORIGINAL), second = list(d, ExtensionEntry.MODE_FORCE_ALTERNATE);
        check(!first.get(0).equals(second.get(0)), "listings did not differ in first entry");
        boolean failed = false;
        try { check(first.get(0).toRealPath().equals(second.get(0).toRealPath()), "EXPECTED_CROSS_LISTING_DEPENDENCY"); }
        catch (AssertionError expected) { if (!"EXPECTED_CROSS_LISTING_DEPENDENCY".equals(expected.getMessage())) throw expected; failed = true; }
        check(failed, "cross-listing consumer did not fail");
        check(list(d, ExtensionEntry.MODE_FORCE_ORIGINAL).equals(first), "paired recheck");
        System.out.println("PAIRED_CROSS_LISTING_WITNESS_PASSED first=" + first.get(0).getFileName() + " second=" + second.get(0).getFileName());
    }
    static void bypass() throws Exception {
        check(Boolean.getBoolean("probe.guard.context_default_filesystem"),
                "the Files.list experiment requires context_default_filesystem=true");
        Path zip = Files.createTempDirectory("registry-zipfs").resolve("fixture.zip");
        try (FileSystem fs = FileSystems.newFileSystem(URI.create("jar:" + zip.toUri()), Collections.singletonMap("create", "true"))) {
            for (int i = 0; i < 3; i++) Files.write(fs.getPath("/z" + i), new byte[] {1});
        }
        try (FileSystem fs = FileSystems.newFileSystem(URI.create("jar:" + zip.toUri()), Collections.<String, Object>emptyMap())) {
            long eligible = e().eligible, fallback = e().fallback;
            List<Path> original = list(fs.getPath("/"), ExtensionEntry.MODE_FORCE_ORIGINAL), alternate = list(fs.getPath("/"), ExtensionEntry.MODE_FORCE_ALTERNATE);
            check(original.size() == 3 && counts(original).equals(counts(alternate)), "non-default filesystem contents changed");
            check(original.equals(alternate), "non-default filesystem changed under default-filesystem guard");
            check(e().eligible == eligible && e().fallback - fallback == 2,
                    "non-default filesystem must take the original path");
        }
        System.out.println("BYPASS_CONTROLS_PASSED");
    }
    static void trace(boolean disabled, boolean excluded) throws Exception {
        Path d = dir(3);
        List<Path> original = list(d, ExtensionEntry.MODE_FORCE_ORIGINAL), alternate = list(d, ExtensionEntry.MODE_FORCE_ALTERNATE);
        if (disabled) e().enabled = false;
        ControlNondeterminism.shuffle(new Boolean[] {Boolean.FALSE, Boolean.TRUE});
        NonDex nd = NonDex.getInstance();
        long p = nd.getPossibleExplorations(), a = nd.getActualExplorations();
        long eligible = e().eligible, choices = e().choices, alternates = e().alternates, fallback = e().fallback;
        StringBuilder decisions = new StringBuilder();
        for (int i = 0; i < 24; i++) {
            long prior = e().alternates;
            Stream<Path> s = Files.list(d);
            boolean alt = e().alternates != prior;
            List<Path> result = s.collect(Collectors.toList());
            s.close();
            check(result.equals(alt ? alternate : original), "chosen behavior mismatch");
            decisions.append(alt ? '1' : '0');
        }
        long pd = nd.getPossibleExplorations() - p, ad = nd.getActualExplorations() - a;
        if (disabled) {
            check(pd == 0 && e().eligible == eligible && e().choices == choices && e().fallback - fallback == 24, "disabled must fall back without choices");
            check(decisions.indexOf("1") < 0, "disabled produced alternate");
        } else {
            check(pd == 24, "expected one opportunity per call, got " + pd);
            check(ad == (excluded ? 0 : 24), "filter/range attribution mismatch: " + ad);
            check(e().eligible - eligible == 24 && e().choices - choices == 24, "choice/eligibility count");
            if (excluded) check(e().alternates == alternates, "excluded choice invoked payload");
            if ("ONE".equals(System.getProperty("nondexMode"))) check(decisions.chars().distinct().count() == 1, "ONE mode did not repeat choice");
        }
        System.out.println("TRACE disabled=" + disabled + " opportunities=" + pd + " explorations=" + ad + " decisions=" + decisions);
    }
    public static void main(String[] args) throws Exception {
        switch (args[0]) {
            case "contracts": contracts(args.length > 1 && args[1].equals("plain")); break;
            case "paired": paired(); break;
            case "bypass": bypass(); break;
            case "disabled": trace(true, false); break;
            case "seeded": trace(false, args[1].equals("excluded")); break;
            default: throw new IllegalArgumentException(args[0]);
        }
    }
}
