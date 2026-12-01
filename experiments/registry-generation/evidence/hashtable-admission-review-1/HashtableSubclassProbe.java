import java.util.Hashtable;

public class HashtableSubclassProbe {
    private static final IllegalStateException FAILURE = new IllegalStateException("size override");

    private static final class Table extends Hashtable<String, Integer> {
        @Override
        public int size() {
            throw FAILURE;
        }
    }

    public static void main(String[] args) {
        Table table = new Table();
        table.put("one", 1);
        table.put("two", 2);
        try {
            if (!table.keys().hasMoreElements()) {
                throw new AssertionError("stable table must enumerate both keys");
            }
            System.out.println("keys returned a nonempty enumeration");
        } catch (IllegalStateException exception) {
            if (exception != FAILURE) {
                throw exception;
            }
            System.out.println("keys propagated the size override exception");
        }
    }
}
