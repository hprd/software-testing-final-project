import java.util.Locale;

public final class IsoCountriesFixture {
    public static void main(String[] args) {
        String[] countries = Locale.getISOCountries();
        if (countries.length < 2) {
            throw new AssertionError("Expected multiple ISO countries");
        }
    }
}
