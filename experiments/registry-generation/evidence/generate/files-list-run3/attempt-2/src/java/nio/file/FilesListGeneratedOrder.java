package java.nio.file;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.Spliterator;
import java.util.Spliterators;
import java.util.stream.Stream;
import java.util.stream.StreamSupport;

public class FilesListGeneratedOrder {
    public static Stream perturb(Stream original) {
        // Collect the elements into a list to allow reordering
        ArrayList<Object> elements = new ArrayList<>();
        original.forEach(elements::add);
        
        // Sort by hash code to create a deterministic but different ordering
        // This ensures that for the same directory, we get a consistent reordering
        // while still providing a different order than the original
        elements.sort(Comparator.comparingInt(Object::hashCode));
        
        // Create a new lazy stream from the reordered elements
        @SuppressWarnings("unchecked")
        Spliterator<Object> spliterator = Spliterators.spliteratorUnknownSize(elements.iterator(), 0);
        return (Stream) StreamSupport.stream(spliterator, false);
    }
}