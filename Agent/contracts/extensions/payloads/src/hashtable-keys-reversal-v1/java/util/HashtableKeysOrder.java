package java.util;

/**
 * Registry payload for Hashtable.keys(): the alternate enumeration order.
 *
 * <p>Invoked by NonDex only after the registry guard (exact java.util.Hashtable receiver, at least two keys)
 * and a seeded choice selected the alternate. It runs at the successful return of the synchronized keys()
 * method, so the snapshot is taken while the table lock is held. It preserves every key exactly once and
 * reverses their encounter order. Hashtable's key enumeration order is unspecified, and its enumerations are
 * documented as not fail-fast; results after later structural modification are not guaranteed either way.
 * Authored by the coding assistant from the manual Hashtable witness; not model-generated.
 */
public final class HashtableKeysOrder {
    private HashtableKeysOrder() {
    }

    public static Enumeration perturb(Enumeration original) {
        ArrayList<Object> keys = new ArrayList<Object>();
        while (original.hasMoreElements()) {
            keys.add(original.nextElement());
        }
        Collections.reverse(keys);
        return Collections.enumeration(keys);
    }
}
