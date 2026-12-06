package java.util;

public class TimeZoneGetAvailableIDsGeneratedOrder {
    public static String[] perturb(String[] original) {
        // If the array has fewer than two elements, return it as-is
        if (original == null || original.length < 2) {
            return original;
        }
        
        // Find the first element that differs from the first element
        int swapIndex = -1;
        for (int i = 1; i < original.length; i++) {
            if (!original[0].equals(original[i])) {
                swapIndex = i;
                break;
            }
        }
        
        // If no differing element was found, return the original array
        if (swapIndex == -1) {
            return original;
        }
        
        // Clone the array to avoid modifying the original
        String[] result = original.clone();
        
        // Swap the first element with the found differing element
        String temp = result[0];
        result[0] = result[swapIndex];
        result[swapIndex] = temp;
        
        return result;
    }
}