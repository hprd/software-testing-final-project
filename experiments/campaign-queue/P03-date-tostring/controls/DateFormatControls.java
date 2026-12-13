import java.util.*;

/** Direct payload controls, run against the payload class on the patched java.base. */
public class DateFormatControls {
    static int failures = 0;

    static void check(String name, boolean ok) {
        System.out.println((ok ? "PASS " : "FAIL ") + name);
        if (!ok) failures++;
    }

    @SuppressWarnings("deprecation")
    public static void main(String[] args) throws Exception {
        java.lang.reflect.Method p = Class.forName("java.util.DateToStringOffsetFormat").getMethod("perturb", String.class);
        TimeZone saved = TimeZone.getDefault();
        try {
            String[][] cases = {
                {"custom +02:00", "Mon Apr 02 01:00:00 GMT+02:00 2007", "Mon Apr 02 01:00:00 GMT+0200 2007"},
                {"custom -05:30", "Tue Jan 09 10:20:30 GMT-05:30 1970", "Tue Jan 09 10:20:30 GMT-0530 1970"},
                {"named zone unchanged", "Mon Apr 02 01:00:00 BST 2007", "Mon Apr 02 01:00:00 BST 2007"},
                {"plain GMT unchanged", "Mon Apr 02 01:00:00 GMT 2007", "Mon Apr 02 01:00:00 GMT 2007"},
                {"five-digit year", "Mon Apr 02 01:00:00 GMT+02:00 12007", "Mon Apr 02 01:00:00 GMT+0200 12007"},
                {"other text unchanged", "not a date string at all, GMT+02:00 x", "not a date string at all, GMT+02:00 x"},
                {"empty unchanged", "", ""},
            };
            for (String[] c : cases) {
                check(c[0], c[2].equals(p.invoke(null, c[1])));
            }
            check("null unchanged", p.invoke(null, (Object) null) == null);
            for (String id : new String[] {"GMT+02:00", "GMT-05:30", "GMT+00:00", "GMT+14:00"}) {
                TimeZone.setDefault(TimeZone.getTimeZone(id));
                for (long t : new long[] {0L, 1175468400000L, 253402300799000L}) {
                    Date d = new Date(t);
                    String text = d.toString();
                    String alt = (String) p.invoke(null, text);
                    // Same zone, same offset: restoring the colon gives back the original text,
                    // and the written offset equals the zone's offset at this instant.
                    String restored = alt.length() == text.length() ? alt
                            : alt.substring(0, 26) + ":" + alt.substring(26);
                    check("invertible " + id + " " + t, restored.equals(text));
                    if (alt.length() < text.length()) {
                        int sign = alt.charAt(23) == '-' ? -1 : 1;
                        int minutes = Integer.parseInt(alt.substring(24, 26)) * 60
                                + Integer.parseInt(alt.substring(26, 28));
                        check("offset equals zone offset " + id + " " + t,
                              sign * minutes * 60000 == TimeZone.getDefault().getOffset(t));
                    }
                    check("length shrinks by one " + id + " " + t,
                          !text.matches(".* GMT[+-]\\d\\d:\\d\\d .*") || alt.length() == text.length() - 1);
                    check("idempotent " + id + " " + t, alt.equals(p.invoke(null, alt)));
                }
            }
        } finally {
            TimeZone.setDefault(saved);
        }
        System.out.println(failures == 0 ? "ALL CONTROLS PASSED" : failures + " CONTROL(S) FAILED");
        System.exit(failures == 0 ? 0 : 1);
    }
}
