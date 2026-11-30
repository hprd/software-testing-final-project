/** Reconstruction input: repeated calls share one API contract-analysis group. */
public class DeclaredMethodsFixture {
    static class Subject {
        private void alpha() {}
        public int beta() { return 1; }
    }
    public static void main(String[] args) {
        java.lang.reflect.Method[] first = Subject.class.getDeclaredMethods();
        java.lang.reflect.Method[] second = Subject.class.getDeclaredMethods();
        // A membership/count control: no assumption about either result's order.
        if (first.length != 2 || second.length != 2) throw new AssertionError("Wrong method count");
    }
}
