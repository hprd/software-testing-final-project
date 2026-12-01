package orderfixture;

import java.lang.ClassOrderingTransformation;
import java.lang.reflect.Method;

/** Test the generated transformation directly, without the adapter or API hook. */
public final class TransformationControls {
    public static void main(String[] args) {
        Method[] methods = Controls.Subject.class.getDeclaredMethods();
        for (int length : new int[]{0, 1, 2, 3, 4, 9}) {
            Method[] array = new Method[length];
            for (int i = 0; i < length; i++) array[i] = methods[i % methods.length];
            Method[] original = array.clone();
            if (ClassOrderingTransformation.perturb(array) != array) {
                throw new AssertionError("transformation must return the same array at length=" + length);
            }
            for (int i = 0; i < length; i++) {
                if (array[i] != original[length - i - 1]) {
                    throw new AssertionError("transformation changed references/multiplicity or failed reversal at length=" + length + " index=" + i);
                }
            }
        }
        System.out.println("DIRECT_TRANSFORMATION_CONTROLS_PASSED");
    }
}
