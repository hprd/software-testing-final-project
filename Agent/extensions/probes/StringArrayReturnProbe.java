package registryprobe;

import edu.illinois.nondex.extensions.ExtensionEntry;
import edu.illinois.nondex.extensions.ExtensionRuntime;
import java.lang.reflect.Method;
import java.util.Arrays;
import java.util.IdentityHashMap;
import java.util.Map;
import java.util.Locale;

public final class StringArrayReturnProbe {
    private static ExtensionEntry entry() {
        return ExtensionRuntime.find(System.getProperty("probe.entry"));
    }

    private static void check(boolean condition, String message) {
        if (!condition) {
            throw new AssertionError(message);
        }
    }

    private static Map<String, Integer> identities(String[] ids) {
        Map<String, Integer> counts = new IdentityHashMap<>();
        for (String id : ids) {
            check(id != null, "null timezone ID");
            counts.merge(id, 1, Integer::sum);
        }
        return counts;
    }

    private static boolean sameOrder(String[] first, String[] second) {
        if (first.length != second.length) {
            return false;
        }
        for (int i = 0; i < first.length; i++) {
            if (first[i] != second[i]) {
                return false;
            }
        }
        return true;
    }

    private static void validate(String[] original, String[] alternate) {
        check(alternate != original, "alternate reused the original array");
        Map<String, Integer> expected = identities(original);
        Map<String, Integer> observed = identities(alternate);
        check(expected.size() == observed.size(), "ID reference membership changed");
        expected.forEach((id, count) ->
                check(count.equals(observed.get(id)), "ID reference or multiplicity changed"));
        check(!Arrays.equals(original, alternate), "alternate order unchanged");
    }

    private static String[] call() {
        try {
            Class<?> owner = Class.forName(System.getProperty("probe.target.owner"), false, null);
            return (String[]) owner.getMethod(System.getProperty("probe.target.name")).invoke(null);
        } catch (ReflectiveOperationException error) {
            throw new AssertionError(error);
        }
    }

    private static String[] current(int mode) {
        ExtensionEntry entry = entry();
        entry.fixtureMode = mode;
        try {
            return call();
        } finally {
            entry.fixtureMode = ExtensionEntry.MODE_SEEDED;
        }
    }

    private static void paired() {
        String[] original = current(ExtensionEntry.MODE_FORCE_ORIGINAL);
        String[] alternate = current(ExtensionEntry.MODE_FORCE_ALTERNATE);
        validate(original, alternate);
        check(sameOrder(alternate, current(ExtensionEntry.MODE_FORCE_ALTERNATE)), "alternate replay");
        alternate[0] = null;
        check(sameOrder(original, current(ExtensionEntry.MODE_FORCE_ORIGINAL)), "baseline changed");
        check(current(ExtensionEntry.MODE_FORCE_ALTERNATE)[0] != null, "alternate shared mutable storage");
    }

    private static void direct() throws ReflectiveOperationException {
        Class<?> payload = Class.forName(System.getProperty("probe.payload"), true, null);
        Method perturb = payload.getMethod("perturb", String[].class);
        String[] actual = call();
        String[] snapshot = actual.clone();
        validate(snapshot, (String[]) perturb.invoke(null, (Object) actual));
        check(sameOrder(snapshot, actual), "payload mutated the original result");

        String first = new String("duplicate");
        String second = new String("duplicate");
        String[] repeated = {first, second, first, "other"};
        String[] original = repeated.clone();
        String[] alternate = (String[]) perturb.invoke(null, (Object) repeated);
        check(!Arrays.equals(original, alternate),
                "mixed duplicate IDs: first two values are equal, so find a later different ID to change order");
        validate(original, alternate);
        check(sameOrder(original, repeated), "payload mutated duplicate input");
    }

    private static void trace(boolean excluded, boolean disabled) {
        String[] original = current(ExtensionEntry.MODE_FORCE_ORIGINAL);
        String[] alternate = current(ExtensionEntry.MODE_FORCE_ALTERNATE);
        validate(original, alternate);
        ExtensionEntry entry = entry();
        entry.enabled = !disabled;
        StringBuilder decisions = new StringBuilder();
        for (int i = 0; i < 24; i++) {
            long before = entry.alternates;
            String[] value = call();
            boolean changed = entry.alternates != before;
            check(sameOrder(value, changed ? alternate : original), "choice did not match the result");
            check(!changed || (!excluded && !disabled), "alternate escaped exclusion");
            decisions.append(changed ? '1' : '0');
        }
        System.out.println("decisions=" + decisions);
    }

    public static void main(String[] args) throws ReflectiveOperationException {
        switch (args[0]) {
            case "contracts":
                if (args.length == 1) {
                    paired();
                } else {
                    direct();
                }
                break;
            case "paired":
                paired();
                break;
            case "bypass":
                long before = entry().invocations;
                check(Locale.getDefault() != null, "default locale missing");
                check(entry().invocations == before, "unrelated API reached target hook");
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
