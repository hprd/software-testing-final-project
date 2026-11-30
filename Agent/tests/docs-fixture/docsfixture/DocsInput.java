package docsfixture;
public class DocsInput {
    public static void main(String[] args) {
        String input = "value";
        if (new Base().echo(input) != input) throw new AssertionError();
    }
}
