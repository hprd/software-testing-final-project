package java.lang;

import java.lang.reflect.Method;

/** Assistant-authored scoped reconstruction helper, not a general NonDex extension. */
public final class ClassOrderingWitness {
    // Diagnostic counters are for the single-threaded witness only.
    public static long calls;
    public static long reversals;

    private ClassOrderingWitness() {}

    public static Method[] reverse(Method[] result, Class<?> receiver) {
        calls++;
        // Avoid perturbing unrelated JDK/framework reflection during this experiment.
        if (!receiver.getName().startsWith("orderfixture.") || result.length < 2) {
            return result;
        }
        // Class.copyMethods has already produced the caller's array. Never alter
        // the cached array in privateGetDeclaredMethods or move the original call.
        for (int left = 0, right = result.length - 1; left < right; left++, right--) {
            Method saved = result[left];
            result[left] = result[right];
            result[right] = saved;
        }
        reversals++;
        return result;
    }
}
