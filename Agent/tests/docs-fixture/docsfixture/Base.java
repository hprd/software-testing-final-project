package docsfixture;
/** Implementation of the generic protocol.
 * <p>All implementations must preserve argument identity.
 * <p>This includes null arguments; no copy may be substituted.
 * @author EXCLUDED_AUTHOR_METADATA
 */
public class Base implements Contract<String> {
    /** {@inheritDoc}
     * The meaning of identity is described by {@link Definitions}.
     * See also {@link MissingContract#rule()} for an intentionally unavailable reference.
     * @see Base#echo(int)
     */
    public String echo(String input) { String IMPLEMENTATION_SECRET = "not documentation"; return input; }
    /** A distinct overload, not the inherited String contract. */
    public String echo(int input) { return "different overload"; }
}
