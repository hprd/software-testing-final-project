package java.util.stream;

import java.util.*;
import java.util.function.BiConsumer;
import java.util.function.BinaryOperator;
import java.util.function.Function;
import java.util.function.Supplier;

public class CollectorsToListGeneratedOrder {
    public static Collector perturb(Collector original) {
        // Extract the original collector's characteristics
        Set<Collector.Characteristics> characteristics = original.characteristics();
        
        // Use the original supplier, accumulator and combiner
        Supplier<List> supplier = original.supplier();
        BiConsumer<List, Object> accumulator = original.accumulator();
        BinaryOperator<List> combiner = original.combiner();
        
        // Wrap the original finisher to return an immutable view
        Function<List, List> finisher = list -> Collections.unmodifiableList(list);
        
        // If the original collector had IDENTITY_FINISH, we must not add a finisher
        // However, since we are adding a finisher, we remove IDENTITY_FINISH
        Set<Collector.Characteristics> newCharacteristics = new HashSet<>(characteristics);
        newCharacteristics.remove(Collector.Characteristics.IDENTITY_FINISH);
        
        return Collector.of(supplier, accumulator, combiner, finisher, newCharacteristics.toArray(new Collector.Characteristics[0]));
    }
}