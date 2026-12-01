import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.Arrays;
import java.util.List;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.function.Function;
import java.util.stream.Collectors;
import java.util.stream.Stream;

public class FilesListScopeProbe {
    public static void main(String[] args) throws Exception {
        java.lang.reflect.Method perturb = Class.forName(args[0]).getMethod("perturb", Stream.class);
        Function<Stream<Path>, Stream<Path>> wrap = input -> {
            try {
                @SuppressWarnings("unchecked")
                Stream<Path> output = (Stream<Path>) perturb.invoke(null, input);
                return output;
            } catch (ReflectiveOperationException failure) {
                throw new AssertionError(failure);
            }
        };
        Path a = Paths.get("a");
        Path b = Paths.get("b");
        Path c = Paths.get("c");
        Path d = Paths.get("d");
        try (Stream<Path> result = wrap.apply(Stream.of(a, b, c, d))) {
            check(!result.isParallel(), "wrapper must start sequential");
            List<Path> entries = result.collect(Collectors.toList());
            check(entries.equals(Arrays.asList(b, a, c, d)), "expected exact first-pair swap: " + entries);
        }
        try (Stream<Path> result = wrap.apply(Stream.of(a, b, c, d))) {
            check(result.parallel().spliterator().trySplit() == null, "wrapper exposed a split");
        }
        AtomicInteger closes = new AtomicInteger();
        IllegalStateException sentinel = new IllegalStateException("source close sentinel");
        Stream<Path> input = Stream.of(a).onClose(() -> {
            closes.incrementAndGet();
            throw sentinel;
        });
        Stream<Path> result = wrap.apply(input);
        try {
            result.close();
            throw new AssertionError("source close failure was swallowed");
        } catch (IllegalStateException actual) {
            check(actual == sentinel, "source close failure was changed");
        }
        result.close();
        check(closes.get() == 1, "source close ran more than once");
        System.out.println("PASS: exact first-pair swap, sequential construction, disabled splitting, delegated close exception");
    }

    private static void check(boolean condition, String message) {
        if (!condition) {
            throw new AssertionError(message);
        }
    }
}
