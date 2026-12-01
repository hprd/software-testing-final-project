package orderfixture;

import java.lang.ClassOrderingWitness;
import java.lang.reflect.Method;

/** Independent helper checks, run without intercepting Class.getDeclaredMethods. */
public final class DirectControls {
    static void check(boolean value, String message) {
        if (!value) throw new AssertionError(message);
    }
    public static void main(String[] args) {
        Method[] methods = Controls.Subject.class.getDeclaredMethods();
        for (int length : new int[]{0, 1, 2, 3, 4, 9}) {
            Method[] array = new Method[length];
            for (int i = 0; i < length; i++) array[i] = methods[i % methods.length];
            Method[] original = array.clone();
            long calls = ClassOrderingWitness.calls, reversals = ClassOrderingWitness.reversals;
            check(ClassOrderingWitness.reverse(array, Controls.Subject.class) == array, "helper replaced caller array");
            check(ClassOrderingWitness.calls == calls + 1, "helper call counter must increment exactly once");
            check(ClassOrderingWitness.reversals == reversals + (length >= 2 ? 1 : 0), "reversal counter mismatch");
            for (int i = 0; i < length; i++) {
                check(array[i] == original[length - i - 1], "exact reference/multiplicity reversal failed at length " + length);
            }
        }
        // Similar package names must not enter the guard; bootstrap types must also remain unchanged.
        for (Class<?> outside : new Class<?>[]{orderfixturex.Outside.class, String.class}) {
            Method[] array = {methods[0], methods[1], methods[0]};
            Method[] original = array.clone();
            long calls = ClassOrderingWitness.calls, reversals = ClassOrderingWitness.reversals;
            check(ClassOrderingWitness.reverse(array, outside) == array, "out-of-scope array identity changed");
            check(ClassOrderingWitness.calls == calls + 1 && ClassOrderingWitness.reversals == reversals,
                    "out-of-scope guard violated for receiver=" + outside.getName() +
                    "; prefix must be literal orderfixture. including trailing dot; expected calls=" + (calls + 1) +
                    " actual=" + ClassOrderingWitness.calls + "; expected reversals=" + reversals +
                    " actual=" + ClassOrderingWitness.reversals);
            for (int i = 0; i < array.length; i++) check(array[i] == original[i], "out-of-scope contents changed");
        }
        System.out.println("DIRECT_HELPER_CONTROLS_PASSED");
    }
}
