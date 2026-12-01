package registryprobe;

import edu.illinois.nondex.common.NonDex;
import edu.illinois.nondex.extensions.ExtensionEntry;
import edu.illinois.nondex.extensions.ExtensionRuntime;
import edu.illinois.nondex.shuffling.ControlNondeterminism;
import java.io.File;
import java.io.IOException;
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
    static Path dir(int n) throws IOException {
        Path d = Files.createTempDirectory("registry-files-list");
        for (int i = 0; i < n; i++) Files.write(d.resolve("entry-" + i + ".txt"), new byte[] {(byte) i});
        return d;
    }
    static List<Path> list(Path d) throws IOException { try (Stream<Path> s = Files.list(d)) { return s.collect(Collectors.toList()); } }
    static List<Path> list(Path d, int mode) throws IOException { e().fixtureMode = mode; try { return list(d); } finally { e().fixtureMode = ExtensionEntry.MODE_SEEDED; } }
    static List<Path> swapped(List<Path> l) { List<Path> r = new ArrayList<>(l); if (r.size() >= 2) Collections.swap(r, 0, 1); return r; }
    static int fds() { return new File("/proc/self/fd").list().length; }

    static void contracts(boolean plain) throws Exception {
        Path a = Paths.get("a"), b = Paths.get("b"), c = Paths.get("c");
        check(((Stream<Path>) FilesListOrder()).count() == 0, "payload empty");
        check(perturb(Stream.of(a)).equals(Arrays.asList(a)), "payload singleton");
        check(perturb(Stream.of(a, b, b, c)).equals(Arrays.asList(b, a, b, c)), "payload first-pair swap/multiplicity");
        AtomicInteger pulled = new AtomicInteger();
        AtomicInteger closed = new AtomicInteger();
        Iterator<Path> source = Arrays.asList(a, b, c, Paths.get("d")).iterator();
        Stream<Path> counted = Stream.generate(() -> { pulled.incrementAndGet(); return source.next(); }).limit(4).onClose(closed::incrementAndGet);
        Stream<Path> wrapped = (Stream<Path>) java.nio.file.FilesListOrder.perturb(counted);
        check(pulled.get() == 0, "payload traversed at construction");
        check(wrapped.findFirst().get().equals(b) && pulled.get() == 2, "payload read-ahead must be two entries, was " + pulled.get());
        wrapped.close();
        check(closed.get() == 1, "close did not propagate");
        if (plain) { System.out.println("PLAIN_PAYLOAD_CONTROLS_PASSED"); return; }
        for (int n : new int[] {0, 1, 2, 5}) {
            Path d = dir(n);
            long eligible = e().eligible, fallback = e().fallback;
            List<Path> original = list(d, ExtensionEntry.MODE_FORCE_ORIGINAL), alternate = list(d, ExtensionEntry.MODE_FORCE_ALTERNATE);
            check(original.size() == n && new HashSet<>(original).equals(new HashSet<>(alternate)) && alternate.size() == n, "membership n=" + n);
            check(alternate.equals(swapped(original)), "first-pair swap n=" + n);
            List<Path> s1 = new ArrayList<>(original), s2 = new ArrayList<>(alternate); Collections.sort(s1); Collections.sort(s2);
            check(s1.equals(s2), "sorted consumer n=" + n);
            check(e().eligible - eligible == 2 && e().fallback == fallback, "eligibility n=" + n);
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
    static Object FilesListOrder() { return java.nio.file.FilesListOrder.perturb(Stream.empty()); }
    static List<Path> perturb(Stream<Path> s) { return ((Stream<Path>) java.nio.file.FilesListOrder.perturb(s)).collect(Collectors.toList()); }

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
        Path zip = Files.createTempDirectory("registry-zipfs").resolve("fixture.zip");
        try (FileSystem fs = FileSystems.newFileSystem(URI.create("jar:" + zip.toUri()), Collections.singletonMap("create", "true"))) {
            for (int i = 0; i < 3; i++) Files.write(fs.getPath("/z" + i), new byte[] {1});
        }
        try (FileSystem fs = FileSystems.newFileSystem(URI.create("jar:" + zip.toUri()), Collections.<String, Object>emptyMap())) {
            long eligible = e().eligible, fallback = e().fallback;
            List<Path> original = list(fs.getPath("/"), ExtensionEntry.MODE_FORCE_ORIGINAL), alternate = list(fs.getPath("/"), ExtensionEntry.MODE_FORCE_ALTERNATE);
            check(original.size() == 3 && original.equals(alternate), "non-default filesystem changed");
            check(e().eligible == eligible && e().fallback - fallback == 2, "non-default filesystem must take the original path");
        }
        System.out.println("BYPASS_CONTROLS_PASSED");
    }
    static void trace(boolean disabled, boolean excluded) throws Exception {
        Path d = dir(3);
        List<Path> original = list(d, ExtensionEntry.MODE_FORCE_ORIGINAL), alternate = swapped(original);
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
