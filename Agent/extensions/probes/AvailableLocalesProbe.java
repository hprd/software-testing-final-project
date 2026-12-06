package registryprobe;

import edu.illinois.nondex.extensions.ExtensionEntry;
import edu.illinois.nondex.extensions.ExtensionRuntime;
import java.util.Arrays;
import java.util.HashMap;
import java.util.Locale;
import java.util.Map;

public final class AvailableLocalesProbe {
    private static ExtensionEntry entry() {
        return ExtensionRuntime.find(System.getProperty("probe.entry"));
    }

    private static void check(boolean condition, String message) {
        if (!condition) {
            throw new AssertionError(message);
        }
    }

    private static Locale[] current(int mode) {
        ExtensionEntry entry = entry();
        entry.fixtureMode = mode;
        try {
            return Locale.getAvailableLocales();
        } finally {
            entry.fixtureMode = ExtensionEntry.MODE_SEEDED;
        }
    }

    private static Map<Locale, Integer> counts(Locale[] locales) {
        Map<Locale, Integer> result = new HashMap<>();
        for (Locale locale : locales) {
            check(locale != null, "null locale");
            result.merge(locale, 1, Integer::sum);
        }
        return result;
    }

    private static void validate(Locale[] original, Locale[] alternate) {
        Map<Locale, Integer> expected = counts(original);
        check(expected.containsKey(Locale.US), "Locale.US missing");
        check(expected.equals(counts(alternate)), "locale membership or multiplicity changed");
        check(!Arrays.equals(original, alternate), "alternate order unchanged");
    }

    private static void paired() {
        Locale[] original = current(ExtensionEntry.MODE_FORCE_ORIGINAL);
        Locale[] alternate = current(ExtensionEntry.MODE_FORCE_ALTERNATE);
        validate(original, alternate);
        check(Arrays.equals(alternate, current(ExtensionEntry.MODE_FORCE_ALTERNATE)), "alternate replay");
        check(Arrays.equals(original, current(ExtensionEntry.MODE_FORCE_ORIGINAL)), "baseline recheck");
    }

    private static void trace(boolean excluded, boolean disabled) {
        Locale[] original = current(ExtensionEntry.MODE_FORCE_ORIGINAL);
        Locale[] alternate = current(ExtensionEntry.MODE_FORCE_ALTERNATE);
        validate(original, alternate);
        ExtensionEntry entry = entry();
        if (disabled) {
            entry.enabled = false;
        }

        StringBuilder decisions = new StringBuilder();
        for (int i = 0; i < 24; i++) {
            long before = entry.alternates;
            Locale[] value = Locale.getAvailableLocales();
            boolean tookAlternate = entry.alternates != before;
            check(Arrays.equals(value, tookAlternate ? alternate : original), "choice does not match array");
            check(!tookAlternate || (!excluded && !disabled), "alternate escaped exclusion");
            decisions.append(tookAlternate ? '1' : '0');
        }
        System.out.println("decisions=" + decisions);
    }

    public static void main(String[] args) throws ReflectiveOperationException {
        switch (args[0]) {
            case "contracts":
                if (args.length == 1) {
                    paired();
                } else {
                    Locale[] original = Locale.getAvailableLocales();
                    Class<?> payload = Class.forName(System.getProperty("probe.payload"), true, null);
                    Locale[] alternate = (Locale[]) payload.getMethod("perturb", Locale[].class)
                            .invoke(null, (Object) original.clone());
                    validate(original, alternate);
                }
                break;
            case "paired":
                paired();
                break;
            case "bypass":
                long before = entry().invocations;
                check(Locale.getDefault() != null, "default locale missing");
                check(entry().invocations == before, "getDefault reached getAvailableLocales hook");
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
