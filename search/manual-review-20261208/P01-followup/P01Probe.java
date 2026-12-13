import com.esotericsoftware.reflectasm.ClassLoaderTest;
import com.esotericsoftware.reflectasm.benchmark.Benchmark;
import junit.framework.TestResult;

public class P01Probe {
    public static void main(String[] args) {
        if (args[0].equals("chart")) {
            Benchmark benchmark = new Benchmark();
            benchmark.testTimes.put("ReflectASM", 100L);
            benchmark.testTimes.put("Reflection", 100L);
            benchmark.chart("Tied durations");
            return;
        }
        ClassLoaderTest test = new ClassLoaderTest();
        test.setName("testAutoUnloadClassloaders");
        TestResult result = test.run();
        result.failures().asIterator().forEachRemaining(f -> System.out.println(f.trace()));
        result.errors().asIterator().forEachRemaining(f -> System.out.println(f.trace()));
        System.out.printf("tests=%d failures=%d errors=%d%n", result.runCount(), result.failureCount(), result.errorCount());
        if (!result.wasSuccessful()) System.exit(1);
    }
}
