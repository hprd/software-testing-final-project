package registryprobe;

import edu.illinois.nondex.extensions.ExtensionEntry;
import edu.illinois.nondex.extensions.ExtensionRuntime;
import java.util.Arrays;
import java.util.List;
import java.util.stream.Collector;
import java.util.stream.Collectors;
import java.util.stream.Stream;

/** Controls for a collector whose alternate finish is unmodifiable. */
public final class CollectorListProbe {
    private static ExtensionEntry entry() {
        return ExtensionRuntime.find(System.getProperty("probe.entry"));
    }

    private static void check(boolean condition, String message) {
        if (!condition) {
            throw new AssertionError(message);
        }
    }

    @SuppressWarnings("unchecked")
    private static Collector<String, ?, List<String>> payload() throws ReflectiveOperationException {
        Class<?> type = Class.forName(System.getProperty("probe.payload"), true, null);
        return (Collector<String, ?, List<String>>) type.getMethod("perturb", Collector.class)
                .invoke(null, Collectors.toList());
    }

    private static Collector<String, ?, List<String>> collector(int mode) {
        ExtensionEntry entry = entry();
        entry.fixtureMode = mode;
        try {
            return Collectors.toList();
        } finally {
            entry.fixtureMode = ExtensionEntry.MODE_SEEDED;
        }
    }

    private static boolean rejectsSort(List<String> list) {
        try {
            list.sort(java.util.Comparator.nullsFirst(java.util.Comparator.naturalOrder()));
            return false;
        } catch (UnsupportedOperationException expected) {
            return true;
        }
    }

    private static boolean rejectsAppend(List<String> list) {
        try {
            list.add("extra");
            return false;
        } catch (UnsupportedOperationException expected) {
            return true;
        }
    }

    private static void verifyAlternate(Collector<String, ?, List<String>> collector) {
        check(!collector.characteristics().contains(Collector.Characteristics.IDENTITY_FINISH),
                "alternate requires an active finisher");
        List<String> values = Arrays.asList("b", null, "a", "b");
        check(Stream.<String>empty().collect(collector).isEmpty(), "empty result");
        for (boolean parallel : new boolean[] {false, true}) {
            Stream<String> input = parallel ? values.parallelStream() : values.stream();
            List<String> list = input.collect(collector);
            check(values.equals(list), "encounter order, duplicates, or null changed");
            check(rejectsSort(list) && rejectsAppend(list), "alternate must reject both sort and append");
        }
    }

    private static void trace(boolean excluded, boolean disabled) {
        ExtensionEntry entry = entry();
        if (disabled) {
            entry.enabled = false;
        }
        long initialInvocations = entry.invocations;
        StringBuilder decisions = new StringBuilder();
        for (int i = 0; i < 32; i++) {
            long before = entry.alternates;
            boolean alternate = rejectsSort(Stream.of("b", "a").collect(Collectors.toList()));
            check(alternate == (entry.alternates != before), "choice does not match the returned result");
            check(!alternate || (!excluded && !disabled), "alternate escaped exclusion");
            decisions.append(alternate ? '1' : '0');
        }
        check(entry.invocations - initialInvocations == 32, "expected one hook per collector factory");
        System.out.println("decisions=" + decisions);
    }

    public static void main(String[] args) throws ReflectiveOperationException {
        switch (args[0]) {
            case "contracts":
                verifyAlternate(args.length > 1 ? payload() : collector(ExtensionEntry.MODE_FORCE_ALTERNATE));
                break;
            case "paired":
                check(!rejectsSort(Stream.of("b", "a").collect(collector(ExtensionEntry.MODE_FORCE_ORIGINAL))),
                        "original collector must sort");
                verifyAlternate(collector(ExtensionEntry.MODE_FORCE_ALTERNATE));
                check(!rejectsSort(Stream.of("b", "a").collect(collector(ExtensionEntry.MODE_FORCE_ORIGINAL))),
                        "original recheck");
                break;
            case "bypass":
                long before = entry().invocations;
                check(Stream.of("b", "a").collect(Collectors.toUnmodifiableList()).equals(List.of("b", "a")),
                        "untargeted collector changed");
                check(entry().invocations == before, "untargeted collector hit the hook");
                break;
            case "disabled":
                trace(true, true);
                break;
            case "seeded":
                trace("excluded".equals(args[1]), false);
                break;
            default:
                throw new IllegalArgumentException(args[0]);
        }
    }
}
