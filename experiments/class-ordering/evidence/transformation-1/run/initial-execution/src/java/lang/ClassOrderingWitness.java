package java.lang;

import java.lang.reflect.Method;

/** Deterministic selection and diagnostics; generated code owns only transformation. */
public final class ClassOrderingWitness {
    public static long calls;
    public static long reversals;

    public static Method[] reverse(Method[] result, Class<?> receiver) {
        calls++;
        if (result.length < 2 || !receiver.getName().startsWith("orderfixture.")) {
            return result;
        }
        Method[] transformed = ClassOrderingTransformation.perturb(result);
        reversals++;
        return transformed;
    }
}
