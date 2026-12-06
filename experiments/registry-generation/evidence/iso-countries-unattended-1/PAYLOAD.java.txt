package java.util;

public final class LocaleGetISOCountriesGeneratedOrder {
    public static String[] perturb(String[] original) {
        if (original == null || original.length < 2) {
            return original;
        }
        int different = 1;
        while (different < original.length && java.util.Objects.equals(original[0], original[different])) {
            different++;
        }
        if (different == original.length) {
            return original;
        }
        String[] result = original.clone();
        String first = result[0];
        result[0] = result[different];
        result[different] = first;
        return result;
    }
}
