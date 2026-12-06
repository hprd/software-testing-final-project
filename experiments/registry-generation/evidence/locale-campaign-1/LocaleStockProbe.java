import edu.illinois.nondex.common.NonDex;
import java.util.Arrays;
import java.util.HashSet;
import java.util.Locale;
import java.util.Set;

public final class LocaleStockProbe {
    public static void main(String[] args) {
        Locale[] original = Locale.getAvailableLocales();
        NonDex nondex = NonDex.getInstance();
        int before = nondex.getPossibleExplorations();
        Set<java.util.List<Locale>> orders = new HashSet<>();
        for (int i = 0; i < 24; i++) {
            orders.add(Arrays.asList(Locale.getAvailableLocales()));
        }
        int choices = nondex.getPossibleExplorations() - before;
        System.out.println("locales=" + original.length + " orders=" + orders.size() + " choices=" + choices);
    }
}
