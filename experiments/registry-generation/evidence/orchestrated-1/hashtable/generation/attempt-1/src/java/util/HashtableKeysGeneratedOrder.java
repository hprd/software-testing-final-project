package java.util;

import java.util.Enumeration;
import java.util.Vector;

public class HashtableKeysGeneratedOrder {
    public static Enumeration perturb(Enumeration original) {
        // Create a new enumeration that returns keys in reverse order
        return new Enumeration() {
            private final Vector<Object> keys = new Vector<>();
            private int index = 0;
            
            {
                // Collect all keys from the original enumeration
                while (original.hasMoreElements()) {
                    keys.addElement(original.nextElement());
                }
                // Reverse the order of keys
                for (int i = 0; i < keys.size() / 2; i++) {
                    Object temp = keys.elementAt(i);
                    keys.setElementAt(keys.elementAt(keys.size() - 1 - i), i);
                    keys.setElementAt(temp, keys.size() - 1 - i);
                }
            }
            
            @Override
            public boolean hasMoreElements() {
                return index < keys.size();
            }
            
            @Override
            public Object nextElement() {
                if (!hasMoreElements()) {
                    throw new java.util.NoSuchElementException();
                }
                return keys.elementAt(index++);
            }
        };
    }
}