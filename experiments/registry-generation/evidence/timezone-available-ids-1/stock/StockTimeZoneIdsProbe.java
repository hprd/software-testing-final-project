import edu.illinois.nondex.common.NonDex;
import java.util.Arrays;
import java.util.TimeZone;

public final class StockTimeZoneIdsProbe {
    public static void main(String[] args) {
        String[] expected = TimeZone.getAvailableIDs();
        NonDex runtime = NonDex.getInstance();
        int before = runtime.getPossibleExplorations();
        for (int i = 0; i < 24; i++) {
            if (!Arrays.equals(expected, TimeZone.getAvailableIDs())) {
                throw new AssertionError("stock changed timezone ID order");
            }
        }
        int choices = runtime.getPossibleExplorations() - before;
        if (choices != 0) {
            throw new AssertionError("stock choices on warmed path: " + choices);
        }
        System.out.printf("ids=%d warmed_calls=24 choices=%d distinct_orders=1%n", expected.length, choices);
    }
}
