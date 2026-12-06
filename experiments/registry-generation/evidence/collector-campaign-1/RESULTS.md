# GPU-backed collector extension

The local model proposed wrapping the result of `Collectors.toList()` to
make its list unmodifiable while retaining encounter order. The first
classification passed the schema and quotation checks. Its source expansion
stopped because the fixture directory contained other extracted Java trees.
A fresh isolated classification quoted a passage incorrectly. A later
grounded attempt also failed. The review reused the first accepted model
proposal after verifying that the isolated fixture produced identical
model-facing documentation. It selected mutability from the two proposals
because the subject sorts the result.

The model's implementation assessment proposed changing the list after the
method runs. The generation review corrected the hook boundary. The factory
returns a collector, so the alternate must wrap the list at the finishing
step. The guidance specified preserving accumulation, combination,
encounter order, duplicates and nulls, and clearing `IDENTITY_FINISH`.
No reference payload was supplied. The first generated source failed the
public-class gate. Repair made one additional model request. Its source
compiled unchanged and passed all 19 registry controls.

The accepted source uses the original supplier, accumulator and combiner
with a new unmodifiable-list finisher. It relies on the pinned Java 11
factory having an identity finisher and a list as its accumulation type.
The probe exercised ordered sequential and parallel collection, empty
input, nulls, duplicates, rejected sort and append, bypass, exclusion,
disablement and repeatable seeds. This staged candidate was selected
explicitly and remains disabled.

| Stage | Commons IO `PathUtilsContentEqualsTest` |
| --- | --- |
| Plain baseline | 19/19 passed |
| Project NonDex plugin, stock instrumentation | All 19 passed in each of ten seeds |
| Registry candidate isolated | 69 errors across 190 test invocations. Nine seeds had seven errors, one had six. |
| Registry candidate combined with stock | 62 errors across 190 test invocations. Four seeds had seven errors, four had six, two had five. |
| Plain recheck | 19/19 passed |

Every recorded error in both instrumented stages was an
`UnsupportedOperationException` at `PathUtils.toSortedList:1942`. All
ten seeds in each stage recorded alternate activations. Differing outcomes
across seeds include subject invocations that passed in one run and failed
in another. This is evidence of scoped implementation dependence,
confirmed through the registry-enabled Maven goal. A separate earlier
comparison ran the unmodified upstream plugin and observed no failures on
the same subject selection across three FULL seeds.

Scope is Commons IO commit `0c640aef74c65292ef313596f58c48b1b121e1e7`,
Temurin 11.0.33+10, and the project NonDex copy at base repository commit
`22f4027` with generic registry support. The unrelated Agent changes and
collector probe do not modify the composer. No claim is made about
independently reviewed admission or other JDKs.

## Evidence

- [Original model classification](collector-call1-gpu/result.json)
- [Reviewed classification](reviewed-classification.json)
- [Model implementation assessment](call2.json)
- [Generation guidance](generation-input.json)
- [Attempt receipts](generation.json) and [accepted model source](CollectorsToListGeneratedOrder.java)
- [Control record](validation.json) and [subject stage record](subject.json)

The receipts preserve their original paths and hashes. Full requests,
responses, integration logs, and Surefire reports are in the local
`Agent/results/exhaustive-api-inventory-20261201/` run directory.
