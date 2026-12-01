import java.util.Enumeration;
import java.util.Hashtable;

/** Minimal caller so the inventory resolves java.util.Hashtable.keys(). */
public class HashtableKeysFixture {
    public static void main(String[] args) {
        Hashtable<String, Integer> table = new Hashtable<>();
        table.put("One", 1);
        table.put("Two", 2);
        int count = 0;
        for (Enumeration<String> keys = table.keys(); keys.hasMoreElements(); keys.nextElement()) {
            count++;
        }
        if (count != 2) throw new AssertionError(count);
    }
}
