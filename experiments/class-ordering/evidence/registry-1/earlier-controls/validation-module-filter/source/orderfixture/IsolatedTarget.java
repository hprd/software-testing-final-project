package orderfixture;

/** Loaded by a sibling loader to exercise package-access denial. */
public class IsolatedTarget {
    public void alpha() {}
    private void beta() {}
}
