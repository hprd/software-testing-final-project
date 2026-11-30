package docsfixture;
/** A protocol whose generic method contract must survive specialization. */
public interface Contract<T> {
    /** Returns the same argument, preserving its identity.
     * @param input the value, including null
     * @return the identical argument reference
     */
    T echo(T input);
}
