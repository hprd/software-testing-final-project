package java.util;

import java.util.Enumeration;
import java.util.Vector;

public class HashtableKeysGeneratedOrder {
    public static Enumeration perturb(Enumeration original) {
        // Create a new enumeration that returns the same elements in reversed order
        return new Enumeration() {
            private Vector<Object> elements = new Vector<>();
            private int currentIndex = 0;
            
            // Initialize the vector with all elements from the original enumeration
            {
                while (original.hasMoreElements()) {
                    elements.add(original.nextElement());
                }
                // Reverse the order of elements
                for (int i = 0; i < elements.size() / 2; i++) {
                    Object temp = elements.get(i);
                    elements.set(i, elements.get(elements.size() - 1 - i));
                    elements.set(elements.size() - 1 - i, temp);
                }
            }
            
            @Override
            public boolean hasMoreElements() {
                return currentIndex < elements.size();
            }
            
            @Override
            public Object nextElement() {
                if (!hasMoreElements()) {
                    throw new java.util.NoSuchElementException();
                }
                return elements.get(currentIndex++);
            }
        };
    }
}