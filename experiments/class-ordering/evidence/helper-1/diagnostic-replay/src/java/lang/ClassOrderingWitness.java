package java.lang;

import java.lang.reflect.Method;

public final class ClassOrderingWitness {
    public static long calls = 0L;
    public static long reversals = 0L;

    public static Method[] reverse(Method[] result, Class<?> receiver) {
        calls++;
        if (result == null || result.length < 2 || !receiver.getName().startsWith("orderfixture")) {
            return result;
        }
        reversals++;
        for (int i = 0; i < result.length / 2; i++) {
            Method temp = result[i];
            result[i] = result[result.length - 1 - i];
            result[result.length - 1 - i] = temp;
        }
        return result;
    }
}