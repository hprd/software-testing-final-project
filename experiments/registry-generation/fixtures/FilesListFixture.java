import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.stream.Stream;

/** Minimal caller so the inventory resolves java.nio.file.Files.list(Path). */
public class FilesListFixture {
    public static void main(String[] args) throws IOException {
        Path dir = Files.createTempDirectory("files-list-fixture");
        Files.createFile(dir.resolve("a"));
        Files.createFile(dir.resolve("b"));
        try (Stream<Path> entries = Files.list(dir)) {
            if (entries.count() != 2) throw new AssertionError();
        }
        Files.delete(dir.resolve("a"));
        Files.delete(dir.resolve("b"));
        Files.delete(dir);
    }
}
