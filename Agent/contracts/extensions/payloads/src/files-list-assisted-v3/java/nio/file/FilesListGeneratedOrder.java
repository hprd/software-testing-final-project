package java.nio.file;

import java.util.Objects;
import java.util.Spliterator;
import java.util.function.Consumer;
import java.util.stream.Stream;
import java.util.stream.StreamSupport;

public final class FilesListGeneratedOrder {
    public static Stream perturb(Stream original) {
        @SuppressWarnings("unchecked")
        Stream<Path> source = (Stream<Path>) original;
        Spliterator<Path> input = source.spliterator();
        Spliterator<Path> wrapper = new Spliterator<Path>() {
            private boolean initialized = false;
            private boolean hasPending = false;
            private Path pending;

            @Override
            public boolean tryAdvance(Consumer<? super Path> action) {
                Objects.requireNonNull(action);
                if (hasPending) {
                    Path toEmit = pending;
                    pending = null;
                    hasPending = false;
                    action.accept(toEmit);
                    return true;
                }
                if (!initialized) {
                    initialized = true;
                    final Path[] first = new Path[1];
                    if (!input.tryAdvance(path -> first[0] = path)) {
                        return false;
                    }
                    final Path[] second = new Path[1];
                    if (!input.tryAdvance(path -> second[0] = path)) {
                        action.accept(first[0]);
                        return true;
                    }
                    pending = first[0];
                    hasPending = true;
                    action.accept(second[0]);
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
        };
        return StreamSupport.stream(wrapper, false).onClose(source::close);
    }
}