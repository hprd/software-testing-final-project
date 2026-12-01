package java.lang;

import java.lang.reflect.Method;

public final class ClassOrderingTransformation {
    public static Method[] perturb(Method[] result) {
        if (result == null || result.length <= 1) {
            return result;
        }
        for (int i = 0; i < result.length / 2; i++) {
            Method temp = result[i];
            result[i] = result[result.length - 1 - i];
            result[result.length - 1 - i] = temp;
        }
        return result;
    }
}