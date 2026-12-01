import java.io.File;

/** Minimal caller for the no-argument stock NonDex selector. */
public class FileListFixture {
    public static void main(String[] args) {
        String[] entries = new File(".").list();
        if (entries == null) {
            throw new AssertionError("Expected a directory listing");
        }
    }
}
