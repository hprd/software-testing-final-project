import java.util.*;
import java.util.stream.*;
public class CollectorControl {
  public static void main(String[] args) {
    for (boolean parallel : new boolean[]{false,true}) {
      Stream<String> stream = Arrays.asList("a", null, "b").stream();
      if (parallel) stream = stream.parallel();
      List<String> result = stream.collect(Collectors.toList());
      if (!result.equals(Arrays.asList("a", null, "b"))) throw new AssertionError(result);
      try { result.add("x"); throw new AssertionError("modifiable"); }
      catch (UnsupportedOperationException expected) { }
    }
    System.out.println("PASS: ordered sequential/parallel, null and unmodifiable result");
  }
}
