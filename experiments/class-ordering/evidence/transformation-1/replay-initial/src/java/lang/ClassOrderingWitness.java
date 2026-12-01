package java.lang;

import java.lang.reflect.Method;

/** Deterministic selection and diagnostics; generated code owns only transformation. */
public final class ClassOrderingWitness {
    public static long calls;
    public static long reversals;
    /** Single-threaded control switch for paired baseline/perturbation/recheck. */
    public static boolean enabled = true;

    public static Method[] reverse(Method[] result, Class<?> receiver) {
        calls++;
        if (!enabled || result.length < 2 || !receiver.getName().startsWith("orderfixture.")) {
            return result;
        }
        Method[] transformed = ClassOrderingTransformation.perturb(result);
        reversals++;
        return transformed;
    }
}
