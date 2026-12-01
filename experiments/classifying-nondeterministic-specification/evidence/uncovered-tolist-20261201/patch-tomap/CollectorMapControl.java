import java.util.*;
import java.util.stream.*;
public class CollectorMapControl {
  public static void main(String[] args) {
    for (boolean parallel : new boolean[]{false,true}) {
      Stream<String> stream = Stream.of("a", "bb");
      if (parallel) stream = stream.parallel();
      Map<String,Integer> result = stream.collect(Collectors.toMap(x -> x, String::length));
      if (!result.equals(Map.of("a",1,"bb",2))) throw new AssertionError(result);
      try { result.put("c",1); throw new AssertionError("modifiable"); }
      catch (UnsupportedOperationException expected) { }
      Stream<String> duplicates = Stream.of("a", "a");
      if (parallel) duplicates = duplicates.parallel();
      try { duplicates.collect(Collectors.toMap(x -> x, String::length)); throw new AssertionError("duplicate accepted"); }
      catch (IllegalStateException expected) { }
    }
    System.out.println("PASS: sequential/parallel contents, duplicate-key exception and unmodifiable map");
  }
}
