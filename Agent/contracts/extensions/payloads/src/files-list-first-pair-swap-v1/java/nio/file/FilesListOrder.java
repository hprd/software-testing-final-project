package java.nio.file;

import java.util.Objects;
import java.util.Spliterator;
import java.util.function.Consumer;
import java.util.stream.Stream;
import java.util.stream.StreamSupport;

/**
 * Registry payload for Files.list(Path): the alternate directory encounter order.
 *
 * <p>Invoked by NonDex only for default-filesystem directories after a seeded choice selected the alternate.
 * Each Files.list call is an independent choice, so two listings of one unchanged directory can differ, which
 * DirectoryStream's unspecified order permits. The wrapper does not traverse at construction; when traversal
 * starts it reads at most two entries, emits the second then the first, and forwards the rest unchanged.
 * Closing it closes the original directory stream. Entries, path values and multiplicity are preserved.
 * Two-entry read-ahead can move when an I/O error becomes visible. Authored by the coding assistant from
 * the manual Files.list witness; not model-generated.
 */
public final class FilesListOrder {
    private FilesListOrder() {
    }

    public static Stream perturb(Stream original) {
        final Stream<Path> source = (Stream<Path>) original;
        final Spliterator<Path> input = source.spliterator();
        Spliterator<Path> reordered = new SwapFirstPair(input);
        return StreamSupport.stream(reordered, false).onClose(new Runnable() {
            @Override
            public void run() {
                source.close();
            }
        });
    }

    private static final class Holder implements Consumer<Path> {
        Path value;

        @Override
        public void accept(Path path) {
            value = path;
        }
    }

    private static final class SwapFirstPair implements Spliterator<Path> {
        private final Spliterator<Path> input;
        private boolean initialized;
        private Path pending;
        private boolean hasPending;

        SwapFirstPair(Spliterator<Path> input) {
            this.input = input;
        }

        @Override
        public boolean tryAdvance(Consumer<? super Path> action) {
            Objects.requireNonNull(action);
            if (!initialized) {
                initialized = true;
                Holder first = new Holder();
                if (!input.tryAdvance(first)) {
                    return false;
                }
                Holder second = new Holder();
                if (input.tryAdvance(second)) {
                    pending = first.value;
                    hasPending = true;
                    action.accept(second.value);
                } else {
                    action.accept(first.value);
                }
                return true;
            }
            if (hasPending) {
                Path first = pending;
                pending = null;
                hasPending = false;
                action.accept(first);
                return true;
            }
            return input.tryAdvance(action);
        }

        @Override
        public Spliterator<Path> trySplit() {
            return null;
        }

        @Override
        public long estimateSize() {
            return Long.MAX_VALUE;
        }

        @Override
        public int characteristics() {
            return input.characteristics() & ~(Spliterator.SORTED | Spliterator.SIZED | Spliterator.SUBSIZED);
        }
    }
}
