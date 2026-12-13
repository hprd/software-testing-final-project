package java.util;

/**
 * Alternate for Date.toString(): writes a custom GMT offset zone as GMT+hhmm
 * instead of GMT+hh:mm. Day, date, time, year and the offset value are kept;
 * named zone abbreviations and every other string are returned unchanged.
 * Date.toString() only says zzz "is the time zone"; Date.parse accepts both forms.
 */
public final class DateToStringOffsetFormat {
    private DateToStringOffsetFormat() {
    }

    public static String perturb(String text) {
        if (text == null) {
            return text;
        }
        // "EEE MMM dd HH:mm:ss " is 20 characters; the zone starts at index 20.
        int zone = 20;
        int end = zone + 9; // "GMT+hh:mm"
        if (text.length() < end + 2 || !text.startsWith("GMT", zone) || text.charAt(end) != ' ') {
            return text;
        }
        char sign = text.charAt(zone + 3);
        if ((sign != '+' && sign != '-') || text.charAt(zone + 6) != ':'
                || !digits(text, zone + 4, zone + 6) || !digits(text, zone + 7, end)) {
            return text;
        }
        return text.substring(0, zone + 6) + text.substring(zone + 7);
    }

    private static boolean digits(String text, int from, int to) {
        for (int i = from; i < to; i++) {
            char c = text.charAt(i);
            if (c < '0' || c > '9') {
                return false;
            }
        }
        return true;
    }
}
