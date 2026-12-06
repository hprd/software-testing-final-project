package registryprobe;

import edu.illinois.nondex.extensions.ExtensionEntry;
import edu.illinois.nondex.extensions.ExtensionRuntime;
import java.util.Arrays;
import java.util.HashSet;
import java.util.LinkedHashSet;
import java.util.Set;
import java.util.stream.Collector;
import java.util.stream.Collectors;
import java.util.stream.Stream;

/** Contract controls for a toSet alternate using a different Set implementation. */
public final class CollectorSetProbe {
    private static ExtensionEntry entry() {
        return ExtensionRuntime.find(System.getProperty("probe.entry"));
    }

    private static void check(boolean condition, String message) {
        if (!condition) {
            throw new AssertionError(message);
        }
    }

    @SuppressWarnings("unchecked")
    private static Collector<String, ?, Set<String>> payload() throws ReflectiveOperationException {
        Class<?> type = Class.forName(System.getProperty("probe.payload"), true, null);
        return (Collector<String, ?, Set<String>>) type.getMethod("perturb", Collector.class)
                .invoke(null, Collectors.toSet());
    }

    private static Collector<String, ?, Set<String>> collector(int mode) {
        ExtensionEntry entry = entry();
        entry.fixtureMode = mode;
        try {
            return Collectors.toSet();
        } finally {
            entry.fixtureMode = ExtensionEntry.MODE_SEEDED;
        }
    }

    private static Set<String> expected() {
        return new HashSet<>(Arrays.asList("b", null, "a"));
    }

    private static void verifyOriginal(Collector<String, ?, Set<String>> collector) {
        check(collector.characteristics().contains(Collector.Characteristics.UNORDERED),
                "original must remain an unordered collector");
        check(Stream.<String>empty().collect(collector).isEmpty(), "empty result");
        for (boolean parallel : new boolean[] {false, true}) {
            Stream<String> input = Stream.of("b", null, "a", "b");
            Set<String> set = (parallel ? input.parallel() : input).collect(collector);
            check(set.equals(expected()) && set.size() == 3, "set membership or duplicate elimination changed");
        }
    }

    private static void verifyPlainOriginal() {
        Collector<String, ?, Set<String>> collector = Collectors.toSet();
        check(collector.characteristics().contains(Collector.Characteristics.UNORDERED),
                "plain collector must be unordered");
        check(Stream.<String>empty().collect(collector).isEmpty(), "plain empty result");
        for (boolean parallel : new boolean[] {false, true}) {
            Stream<String> input = Stream.of("b", null, "a", "b");
            Set<String> set = (parallel ? input.parallel() : input).collect(collector);
            check(set.equals(expected()) && set.size() == 3, "plain set membership or duplicate elimination changed");
        }
    }

    private static Set<String> alternate(Collector<String, ?, Set<String>> collector, boolean parallel) {
        Stream<String> input = Stream.of("b", null, "a", "b");
        Set<String> set = (parallel ? input.parallel() : input).collect(collector);
        check(set instanceof LinkedHashSet, "alternate should use the reviewed LinkedHashSet implementation");
        check(set.equals(expected()) && set.size() == 3, "alternate changed set membership or duplicate elimination");
        check(Arrays.asList("b", null, "a").equals(Arrays.asList(set.toArray(new String[0]))),
                "alternate should expose the input encounter order for this witness");
        return set;
    }

    private static void verifyAlternate(Collector<String, ?, Set<String>> collector) {
        check(collector.characteristics().contains(Collector.Characteristics.UNORDERED),
                "alternate must preserve UNORDERED characteristic");
        check(Stream.<String>empty().collect(collector) instanceof LinkedHashSet, "empty alternate type");
        alternate(collector, false);
        alternate(collector, true);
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
            Set<String> set = Stream.of("b", "a").collect(collector(ExtensionEntry.MODE_SEEDED));
            boolean observedAlternate = set instanceof LinkedHashSet;
            check(observedAlternate == (entry.alternates != before), "choice does not match returned Set");
            check(!observedAlternate || (!excluded && !disabled), "alternate escaped exclusion");
            check(set.equals(new HashSet<>(Arrays.asList("b", "a"))), "seeded membership changed");
            decisions.append(observedAlternate ? '1' : '0');
        }
        check(entry.invocations - initialInvocations == 32, "expected one hook per collector factory");
        System.out.println("decisions=" + decisions);
    }

    public static void main(String[] args) throws ReflectiveOperationException {
        switch (args[0]) {
            case "contracts":
                if (args.length > 1) {
                    verifyPlainOriginal();
                    verifyAlternate(payload());
                } else {
                    verifyOriginal(collector(ExtensionEntry.MODE_FORCE_ORIGINAL));
                    verifyAlternate(collector(ExtensionEntry.MODE_FORCE_ALTERNATE));
                }
                break;
            case "paired":
                verifyOriginal(collector(ExtensionEntry.MODE_FORCE_ORIGINAL));
                verifyAlternate(collector(ExtensionEntry.MODE_FORCE_ALTERNATE));
                verifyOriginal(collector(ExtensionEntry.MODE_FORCE_ORIGINAL));
                break;
            case "bypass":
                long before = entry().invocations;
                check(Stream.of("b", "a").collect(Collectors.toList()).equals(Arrays.asList("b", "a")),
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
