import java.util.List;
import java.util.stream.Collectors;
import java.util.stream.Stream;

public final class CollectorListFixture {
    public static void main(String[] args) {
        List<String> values = Stream.of("b", "a", "b").collect(Collectors.toList());
        if (!values.equals(List.of("b", "a", "b"))) {
            throw new AssertionError(values);
        }
    }
}
