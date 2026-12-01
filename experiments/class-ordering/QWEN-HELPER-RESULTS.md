# Qwen helper-only feedback results

November 30, 2026. **The bounded run failed after its initial request and one
repair. Neither helper was accepted or exercised through the instrumented API.**
The contract review and helper-only feedback pipeline are implemented. This run
does not complete the working generated-perturbation milestone.

## Review and frozen input

[CONTRACT-REVIEW.md](CONTRACT-REVIEW.md) records the source-based review: preserve
the complete copied result, original caller/security checks and both denial
branches; vary only order within the fixture guard. The fresh input has 19 typed
facts, 41 accounted passages and two concrete outcomes. The two security branches
are now separate facts. All ten reused source excerpts match the pinned Temurin
11.0.33+10 archive. This review and its controls are coding-assistant-authored,
not independent human adjudication.

The historical Call 2 remains provisional evidence about the earlier reviewed
input. No new Call 1 or Call 2 was made, and no rejected model classification was
silently promoted. The [frozen review receipt](evidence/helper-1/contract-review.json)
records the original evidence hashes and the new assistant-reviewed scope.

## Live experiment

The existing Qwen3-Coder-30B-A3B-Instruct Q4_K_M ran locally at temperature zero.
It generated only `java/lang/ClassOrderingWitness.java`. Deterministic,
assistant-authored `Transform.java` remained outside the generation task. The
reference helper, transformer source and independent control sources were withheld.
Original documentation, implementation text, typed facts and helper requirements
were supplied. [Input audit](evidence/helper-1/input-audit.json).

| Attempt | Prompt / completion tokens | Compilation | Direct controls | Instrumented API |
| --- | --- | --- | --- | --- |
| Initial | 7,830 / 296 | Passed | Failed exact package boundary | Not run |
| One repair | 9,322 / 296 | Passed | Same failure | Not run |

The repair request contained the previous raw response, unchanged requirements,
execution receipt and failing assertion log. Its response and helper source were
identical to the first attempt. Both helpers used:

```java
receiver.getName().startsWith("orderfixture")
```

The required boundary includes the trailing dot: `"orderfixture."`. The generated
guard also selects `orderfixturex.Outside`, reverses its array and increments the
reversal counter. That violates the experiment's reviewed scope. The direct test
stopped execution before transformation, API controls, security controls or
baseline/perturbed/recheck runs. Reversing an additional array is not itself
evidence of violating Java's unspecified-order contract; the failure here is the
explicit guard requirement, so neither candidate is accepted for this experiment.

The helpers' direct cases for lengths 0, 1, 2, 3, 4 and 9 completed before the
out-of-scope assertion failed. That limited observation does not substitute for
the skipped instrumented controls. The source review also rejects both attempts.
No Qwen source was edited, no reference helper was substituted, no model critic
approved a candidate and no third request was made. The loop took about 270
seconds, excluding server startup. The server was stopped afterward.

## Feedback limitation and subsequent tooling changes

The original failing assertion only said that out-of-scope diagnostic counters
were wrong. Although the requirement and candidate source were present, this log
did not identify the receiver, expected values or exact boundary. We cannot
determine from this run why Qwen returned the same answer.

After preserving the run, the tooling was improved to name the receiver, exact
prefix, expected and actual counters. The helper request also explicitly quotes
the Java string literal `"orderfixture."`. Replaying the unchanged failed helper
with the improved controls now reports the `orderfixturex.Outside` boundary
violation directly. This was a diagnostic replay, **not a new model repair**.
The current protocol is v2; the live run and its snapshots preserve v1.

The helper path's `--compile-only` option was also corrected to avoid executing
direct controls. These post-run changes passed fake-endpoint/real-compiler
regressions, including a compiling wrong-behavior helper rejected before
instrumentation, a compiler-log-driven successful repair, source-tampering
rejection, request-budget exhaustion and the separate source-review gate.
The fake-model success is a harness check, not Qwen success.

## Evidence and next step

The [raw run](evidence/helper-1/run/result.json), [source review](evidence/helper-1/source-review.json),
requests, responses, original tooling snapshots, logs and hashes are preserved
under `evidence/helper-1/`. Rebuildable classfiles are omitted; their recorded
hashes remain in execution receipts. Archived raw relative paths retain their
original build-directory context; use the top-level frozen review receipt for a
fresh run. The earlier reference and full-patch Qwen evidence remain unchanged.

Next, make one fresh bounded helper experiment with the explicit quoted boundary
and informative diagnostics. If it passes, inspect the actual generated source
and require the instrumented/security/baseline-recheck evidence before accepting
it for the reviewed scope. If boundary logic remains a recurring distraction,
move the guard and diagnostic counters into deterministic tooling and generate
only the array transformation. Do not expand into stronger-model comparisons or
a general agent to explain one failed development run. Seeded NonDex integration
still follows an accepted scoped helper; it has not been attempted here.
