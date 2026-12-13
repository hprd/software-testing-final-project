# P14 assertj-core: `Optional.toString()` presentation format

Lead from the December 10 manual review of P14 escalations (receipt `e58dd1f5a3d28273a61a`,
`java.util.Optional.of(Object)` at `AutoCloseableBDDSoftAssertionsTest.java:208`).

## Caller and contract

- `should_be_able_to_catch_exceptions_thrown_by_all_proxied_methods` collects soft-assertion
  errors and compares their exact text. assertj prints an `Optional` with its `toString()`, and
  line 208 expects `expected:<["empty"]> but was:<[Optional[not empty]]>`.
- JDK 11 `Optional.toString()`: "The exact presentation format is unspecified and may vary between
  implementations and versions." The `@implSpec` only requires that a present value's string appear in
  the result and that empty and present Optionals be unambiguously differentiable.
  `OptionalInt/Double/Long.toString()` (lines 209-211) have the same wording.

## Variation and result

`patch/java/util/Optional.java` is the JDK 11.0.33 source with `Optional[%s]` changed to
`Optional{%s}`: the value still appears and `Optional.empty` is still distinct.
`run.sh org.assertj.core.api.AutoCloseableBDDSoftAssertionsTest` on Temurin 11.0.33+10
(v330-014, `runs/20261210T035151Z/`):

| Configuration | Result |
| --- | --- |
| plain | OK (2 tests) |
| patched `Optional.toString` | 1 failure: `should_be_able_to_catch_exceptions_thrown_by_all_proxied_methods`, ComparisonFailure on `Optional[not empty]` vs `Optional{not empty}` |
| plain recheck | OK (2 tests) |

Stock NonDex (3 and 10 seeds) never flagged this test. NonDex has no `Optional` model.

## Limits

Standalone JDK patch, not a NonDex integration. The classpath was assembled from the POM's declared
versions in the offline cache (`classpath.txt`) because this old Surefire run did not record one.
