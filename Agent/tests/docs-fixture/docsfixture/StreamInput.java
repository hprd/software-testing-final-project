package docsfixture;
import java.util.stream.Stream;
public class StreamInput {
    public static void main(String[] args) {
        Stream.of("a", "b").unordered().findFirst();
    }
}
