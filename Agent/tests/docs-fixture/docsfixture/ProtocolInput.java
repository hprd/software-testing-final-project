package docsfixture;
public class ProtocolInput {
    /** A result protocol: exhaustion must be reported without inventing elements. */
    public interface Cursor {
        /** Returns whether an element remains. */
        boolean hasNext();
        /** Returns the next element.
         * @throws java.util.NoSuchElementException when exhausted
         */
        String next();
    }
    /** Returns a cursor, or null when no cursor is available. */
    public static Cursor open() { return null; }
    public static void main(String[] args) { open(); }
}
