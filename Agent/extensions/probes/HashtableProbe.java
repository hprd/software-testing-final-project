package registryprobe;

import edu.illinois.nondex.common.NonDex;
import edu.illinois.nondex.extensions.ExtensionEntry;
import edu.illinois.nondex.extensions.ExtensionRuntime;
import edu.illinois.nondex.shuffling.ControlNondeterminism;
import java.lang.reflect.Method;
import java.util.*;

/** Controls for the hashtable-keys-reversal-v1 registry entry; independent of the payload source. */
public final class HashtableProbe {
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
    static Enumeration<?> perturb(Enumeration<?> original) {
        try {
            Method m = Class.forName(System.getProperty("probe.payload"), true, null).getMethod("perturb", Enumeration.class);
            return (Enumeration<?>) m.invoke(null, original);
        } catch (java.lang.reflect.InvocationTargetException e) {
            throw new AssertionError("payload threw " + e.getCause(), e.getCause());
        } catch (ReflectiveOperationException e) { throw new AssertionError(e); }
    }
    static boolean guard(String key) { return System.getProperty("probe.guard." + key) != null; }
    static int minimumSize() { return guard("context_minimum_size") ? Integer.getInteger("probe.guard.context_minimum_size") : 0; }
    static List<Object> list(Enumeration<?> en) { List<Object> l = new ArrayList<>(); while (en.hasMoreElements()) l.add(en.nextElement()); return l; }
    static Map<Object, Integer> counts(List<Object> l) { Map<Object, Integer> m = new TreeMap<>(); for (Object o : l) m.merge(o, 1, Integer::sum); return m; }
    static Hashtable<String, Integer> table(int n) { Hashtable<String, Integer> t = new Hashtable<>(); for (int i = 0; i < n; i++) t.put("k" + i, i); return t; }
    static List<Object> keys(Hashtable<?, ?> t, int mode) { e().fixtureMode = mode; try { return list(t.keys()); } finally { e().fixtureMode = ExtensionEntry.MODE_SEEDED; } }
    static List<Object> reversed(List<Object> l) { List<Object> r = new ArrayList<>(l); Collections.reverse(r); return r; }

    static void contracts(boolean plain) {
        List<Object> dup = Arrays.asList("a", "b", "b", "c");
        List<Object> permuted = list(perturb(Collections.enumeration(dup)));
        check(counts(permuted).equals(counts(dup)), "payload must preserve elements/multiplicity: " + permuted);
        List<Object> distinct = Arrays.asList("a", "b", "c");
        List<Object> once = list(perturb(Collections.enumeration(distinct))), twice = list(perturb(Collections.enumeration(distinct)));
        check(counts(once).equals(counts(distinct)) && !once.equals(distinct), "payload must produce a different order: " + once);
        check(once.equals(twice), "payload must be deterministic for the same input");
        check(list(perturb(Collections.enumeration(Arrays.asList("x")))).equals(Arrays.asList("x")), "payload singleton");
        Enumeration<?> empty = perturb(Collections.emptyEnumeration());
        check(!empty.hasMoreElements(), "payload empty");
        try { empty.nextElement(); check(false, "payload exhaustion"); } catch (NoSuchElementException expected) { }
        if (plain) { check(list(table(3).keys()).size() == 3, "plain keys"); System.out.println("PLAIN_PAYLOAD_CONTROLS_PASSED"); return; }
        for (int n : new int[] {0, 1, 2, 5, 40}) {
            Hashtable<String, Integer> t = table(n);
            long eligible = e().eligible, fallback = e().fallback;
            List<Object> original = keys(t, ExtensionEntry.MODE_FORCE_ORIGINAL), alternate = keys(t, ExtensionEntry.MODE_FORCE_ALTERNATE);
            check(original.size() == n && counts(original).equals(counts(alternate)), "contents/multiplicity n=" + n);
            check(new HashSet<>(alternate).equals(t.keySet()), "membership n=" + n);
            check(keys(t, ExtensionEntry.MODE_FORCE_ALTERNATE).equals(alternate), "alternate not deterministic n=" + n);
            int minimum = minimumSize();
            if (n >= Math.max(2, minimum)) {
                check(!alternate.equals(original), "alternate order unchanged n=" + n);
            }
            if (n >= minimum) check(e().eligible - eligible == 3 && e().fallback == fallback, "eligibility n=" + n);
            else check(e().eligible == eligible && e().fallback - fallback == 3, "size guard n=" + n);
        }
        Hashtable<String, Integer> t = table(3);
        e().fixtureMode = ExtensionEntry.MODE_FORCE_ALTERNATE;
        Enumeration<String> drained = t.keys();
        while (drained.hasMoreElements()) drained.nextElement();
        try { drained.nextElement(); check(false, "exhaustion"); } catch (NoSuchElementException expected) { }
        long invocations = e().invocations;
        List<Object> values = list(t.elements());
        List<Object> keySet = new ArrayList<>(t.keySet());
        e().fixtureMode = ExtensionEntry.MODE_SEEDED;
        check(e().invocations == invocations, "elements()/keySet() must not reach the keys() hook");
        check(values.equals(list(t.elements())) && keySet.equals(new ArrayList<>(t.keySet())), "untargeted views changed");
        System.out.println("HASHTABLE_CONTRACT_CONTROLS_PASSED");
    }
    static void paired() {
        Hashtable<String, String> t = new Hashtable<>(); t.put("One", "One"); t.put("Two", "Two");
        for (int i = 2; i < minimumSize(); i++) t.put("Extra" + i, "Extra" + i);
        List<Object> original = keys(t, ExtensionEntry.MODE_FORCE_ORIGINAL), alternate = keys(t, ExtensionEntry.MODE_FORCE_ALTERNATE);
        check(counts(alternate).equals(counts(original)) && !alternate.equals(original), "paired alternate order");
        List<Object> sortedOriginal = new ArrayList<>(original), sortedAlternate = new ArrayList<>(alternate);
        sortedOriginal.sort(null); sortedAlternate.sort(null);
        check(sortedOriginal.equals(sortedAlternate), "sorted consumer must pass");
        boolean failed = false;
        try { check(alternate.equals(original), "EXPECTED_ORDER_DEPENDENCY"); }
        catch (AssertionError expected) { if (!"EXPECTED_ORDER_DEPENDENCY".equals(expected.getMessage())) throw expected; failed = true; }
        check(failed, "order-dependent consumer did not fail");
        check(keys(t, ExtensionEntry.MODE_FORCE_ORIGINAL).equals(original), "paired recheck");
        System.out.println("PAIRED_ORDER_WITNESS_PASSED original=" + original + " alternate=" + alternate);
    }
    static class Sub extends Hashtable<String, Integer> { }
    static void bypass() {
        Sub sub = new Sub(); sub.put("a", 1); sub.put("b", 2); sub.put("c", 3);
        long eligible = e().eligible, fallback = e().fallback, invocations = e().invocations;
        List<Object> subAlt = keys(sub, ExtensionEntry.MODE_FORCE_ALTERNATE), subOrig = keys(sub, ExtensionEntry.MODE_FORCE_ORIGINAL);
        check(counts(subAlt).equals(counts(subOrig)), "subclass contents changed");
        if ("java.util.Hashtable".equals(System.getProperty("probe.guard.context_exact_class"))) {
            check(subAlt.equals(subOrig), "subclass changed under exact-class guard");
            check(e().eligible == eligible && e().fallback - fallback == 2, "subclass must take the original path");
        }
        Properties p = new Properties(); p.setProperty("x", "1"); p.setProperty("y", "2");
        invocations = e().invocations;
        keys(p, ExtensionEntry.MODE_FORCE_ALTERNATE);
        check(e().invocations == invocations, "Properties overrides keys() and must not reach the Hashtable hook");
        System.out.println("BYPASS_CONTROLS_PASSED");
    }
    static void trace(boolean disabled, boolean excluded) {
        Hashtable<String, Integer> t = table(Math.max(3, minimumSize()));
        List<Object> original = keys(t, ExtensionEntry.MODE_FORCE_ORIGINAL), reverse = keys(t, ExtensionEntry.MODE_FORCE_ALTERNATE);
        if (disabled) e().enabled = false;
        ControlNondeterminism.shuffle(new Boolean[] {Boolean.FALSE, Boolean.TRUE});
        NonDex nd = NonDex.getInstance();
        long p = nd.getPossibleExplorations(), a = nd.getActualExplorations();
        long eligible = e().eligible, choices = e().choices, alternates = e().alternates, fallback = e().fallback;
        StringBuilder decisions = new StringBuilder();
        for (int i = 0; i < 24; i++) {
            long prior = e().alternates;
            List<Object> result = list(t.keys());
            boolean alt = e().alternates != prior;
            check(result.equals(alt ? reverse : original), "chosen behavior mismatch");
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
    public static void main(String[] args) {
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
