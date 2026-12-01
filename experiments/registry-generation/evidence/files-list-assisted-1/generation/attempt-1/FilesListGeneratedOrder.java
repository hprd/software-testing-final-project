package java.nio.file;

import java.io.IOException;
import java.io.UncheckedIOException;
import java.util.Spliterator;
import java.util.Spliterators;
import java.util.concurrent.atomic.AtomicBoolean;
import java.util.function.Consumer;
import java.util.stream.Stream;
import java.util.stream.StreamSupport;

public final class FilesListGeneratedOrder {
    public static Stream perturb(Stream original) {
        // The original stream is expected to be a directory stream from Files.list()
        // We wrap it to provide the alternative encounter order behavior
        return StreamSupport.stream(new Spliterator() {
            private final Spliterator delegate = original.spliterator();
            private boolean firstElementRead = false;
            private boolean secondElementRead = false;
            private Object firstElement = null;
            private Object secondElement = null;
            private AtomicBoolean closed = new AtomicBoolean(false);

            @Override
            public boolean tryAdvance(Consumer action) {
                if (closed.get()) {
                    throw new IllegalStateException("Stream already closed");
                }
                
                // If we've already read the first two elements, just return them in order
                if (firstElementRead && secondElementRead) {
                    if (firstElement != null) {
                        action.accept(firstElement);
                        firstElement = null;
                        return true;
                    }
                    return false;
                }
                
                // If we haven't read the first element yet
                if (!firstElementRead) {
                    if (delegate.tryAdvance(element -> firstElement = element)) {
                        firstElementRead = true;
                        // If we're at the first element, we'll return it after reading the second
                        if (!secondElementRead) {
                            return tryAdvance(action); // Try to read the next element
                        }
                    } else {
                        // No more elements
                        return false;
                    }
                }
                
                // If we haven't read the second element yet
                if (!secondElementRead && firstElementRead) {
                    if (delegate.tryAdvance(element -> secondElement = element)) {
                        secondElementRead = true;
                        // Return the second element first, then the first
                        action.accept(secondElement);
                        secondElement = null; // Clear it so we don't return it again
                        return true;
                    } else {
                        // Only one element in the stream
                        action.accept(firstElement);
                        firstElement = null;
                        return true;
                    }
                }
                
                // If we've already read both elements, return them in swapped order
                if (firstElementRead && secondElementRead) {
                    if (firstElement != null) {
                        action.accept(firstElement);
                        firstElement = null;
                        return true;
                    }
                    return false;
                }
                
                // Fallback - should not happen
                return false;
            }

            @Override
            public Spliterator trySplit() {
                // Return null to indicate that this spliterator does not support splitting
                return null;
            }

            @Override
            public long estimateSize() {
                return delegate.estimateSize();
            }

            @Override
            public int characteristics() {
                // Indicate that this is a non-splitting, sequential-only spliterator
                return Spliterator.ORDERED;
            }
        }, false)
        .onClose(() -> {
            if (closed.compareAndSet(false, true)) {
                original.close();
            }
        });
    }
}