package java.util;

import java.util.spi.LocaleServiceProvider;

public class LocaleGetAvailableLocalesGeneratedOrder {
    public static Locale[] perturb(Locale[] original) {
        // If the array has fewer than 2 elements, return as-is to preserve guarantees
        if (original.length < 2) {
            return original.clone();
        }
        
        // Create a copy of the original array to avoid modifying the input
        Locale[] result = original.clone();
        
        // Find Locale.US in the array
        int usIndex = -1;
        for (int i = 0; i < result.length; i++) {
            if (result[i].equals(Locale.US)) {
                usIndex = i;
                break;
            }
        }
        
        // If Locale.US is not found, return as-is to preserve guarantees
        if (usIndex == -1) {
            return result;
        }
        
        // Swap Locale.US with the first element to ensure it's at the beginning
        // This ensures that Locale.US is always in a predictable position
        // while still allowing other elements to be reordered
        Locale temp = result[0];
        result[0] = Locale.US;
        result[usIndex] = temp;
        
        return result;
    }
}