# Model-written registry entry results

December 1, 2026. Local Qwen3-Coder-30B-A3B Q4_K_M (`local-coder`) on the project's own llama.cpp server (port 18080, CPU, 16K context, one slot), Temurin 11.0.33+10, `NonDex/` with registry support. Evidence: [evidence/](evidence/), hashed in [evidence-manifest.json](evidence/evidence-manifest.json).

## Summary

- **`Hashtable.keys()`: a model-written entry works end to end.**
  - Starting from an explicitly reviewed contract input, the model's first and only generation request produced a payload and guard that passed every deterministic gate and all 19 independent controls through NonDex.
  - The unchanged Commons Lang `StreamsTest#testOfEnumeration` then failed in **12/20** executions in both the isolated and combined stages, with stock NonDex at 0/20. Every failure was the expected assertion, `expected: <[OneOne, TwoTwo]> but was: <[TwoTwo, OneOne]>`. Baseline and recheck passed.
  - This matches the hand-written entry's result exactly. The entry is admitted to `REGISTRY.json` as `hashtable-keys-generated-v1`, disabled, with state `generated_controls_passed_requires_review`.
- **`Files.list(Path)`: no working model-written entry in three runs (five requests).** The model did not produce a payload that reorders a lazily populated, closeable stream while keeping its guarantees. No hand-written code was substituted.
- **Call 1 did not pass its gates for either API,** before or after the two Call 1 changes. Generation therefore used assistant-reviewed inputs built from the model's own `v13` analysis, so the result is not a fully automatic pipeline.

## Call 1 (contract analysis)

| Run | API | Passages | Prompt / output tokens | Time | Outcome |
| --- | --- | --- | --- | --- | --- |
| `v12`, original bundle | Hashtable | 56 | 5,188 / 2,647 | 486 s | Rejected: 50/56 passages accounted for, 3 facts, "returns an enumeration of the keys" labeled a permission |
| `v12`, original bundle | Files.list | 87 | 8,289 / 4,096 | 982 s | No result: cut off at the output limit while accounting for unrelated passages |
| `v13`, trimmed bundle and constrained output | Hashtable | 34 | 4,247 / 2,220 | 339 s | Rejected: 34/34 accounted for; three coverage rows cite facts from other passages. Found the ordering alternative, plus an invalid one (whether `nextElement()` throws after exhaustion) |
| `v13`, trimmed bundle and constrained output | Files.list | 44 | 5,103 / 3,442 | 596 s | Rejected: 44/44 accounted for; five passages (the `@param`/`@return`/`@throws` tags) labeled promise without facts. Found the ordering alternative, plus two that are not same-input variations |

The two changes:
1. **Relevance policy v2:** links inside the returned type's documentation are no longer expanded.
2. **Prompt `v13`:** a prefilled passage table, with server-side JSON-schema decoding that forces one row per passage.

Together they removed the omission and truncation failures and cut prompt sizes by 18–38%. The remaining errors are fact/passage cross-references and labeled-but-unextracted promises.

Neither Javadoc actually states that the order is unspecified. The model attached "order is not specified" to sentences that do not say it. In the reviewed inputs, ordering freedom is an explicit inference from the absence of an order promise. For Files.list, the explicit `DirectoryStream` statement is outside the bundle and is recorded under `missing_information`.

## Reviewed inputs

[reviewed/hashtable.json](reviewed/hashtable.json) (7 facts) and [reviewed/files-list.json](reviewed/files-list.json) (11 facts) start from the `v13` responses. Each records its corrections: facts kept, relabeled or removed; facts added, including the inherited `Dictionary.keys()` contract, the `Enumeration` protocol and the three `Files.list` exceptions; and invalid alternatives removed. Every quote passes the analyzer's quotation check. The reviewer is the coding assistant, not an independent human.

## Generation

| Run | Protocol | Attempt | Output tokens / time | Outcome |
| --- | --- | --- | --- | --- |
| Hashtable | 1 | 1 | 461 / 135 s | **Controls passed** (19/19). Guard `context_minimum_size: 2`. Buffers the keys when `keys()` returns (while the table lock is held) and enumerates them in reverse |
| Files.list run 1 | 1 | 1 | 3,000 / 538 s | Cut off: repeated the same planning comments inside `java_source` until the limit. Version 1 stopped without a repair |
| Files.list run 2 | 2 | 1 | 1,728 / 280 s | Gate-rejected: `context_minimum_size` on a `Path` context, and a source-policy flag on `java.io.IOException` (a false positive). The payload returned the original stream unchanged |
| | | 2 (repair) | 372 / 117 s | Gate-rejected: same guard. The payload read the whole directory when `Files.list` returned (not lazy) and dropped the directory close |
| Files.list run 3 | 3 | 1 | 538 / 82 s | `javac` failed: generic type mismatch in `elements::add` |
| | | 2 (repair) | 420 / 74 s | Control `contracts` failed: "payload must produce a different order: [a, b, c]". It sorted by hash code, which can keep the original order; it was also eager and dropped the close |

Generator changes during the experiment (the model outputs are preserved unchanged):
- **v2:** a cut-off or unparseable response uses the one repair, with a diagnostic, instead of ending the run.
- **v3:** the model is offered only guard predicates that apply to the target's context type. The source policy allows the `java.io` exception types `IOException` and `UncheckedIOException`.

The successful Hashtable entry was generated under version 1.

Other checks:
- The generalized probes still pass the hand-written entries (19/19 each) and reject a no-op payload.
- 6 fake-endpoint generator tests pass: acceptance, randomness rejection and repair, no-op rejection, truncation repair, guard-applicability and recursion gates.
- The 17 composer tests pass with the new registry entry.
- From `REGISTRY.json`, the admitted entry composes and passes 19/19 controls again.

## What this shows and its limits

The registry route separates concerns:
- **The model writes:** the alternate behavior and the guard choice.
- **Deterministic tooling owns:** method resolution, hooks, seeded choice, policy and controls.

That split was enough for the model to produce a working entry for a simple materialized result (an `Enumeration`). It was not enough for a lazy, resource-holding `Stream`: the attempts were eager, lost the close handler, or did not change the order.

Limits:
- Two APIs and one model; a development case, not an accuracy estimate.
- The contract inputs were assistant-reviewed, because Call 1 still fails its gates.
- The controls are hand-written per target; a new API needs its own probe.
- The successful payload is assistant-reviewed only.

**Next:** batched Call 1, with a measured comparison of sequential and parallel execution (see [HANDOFF.md](../../HANDOFF.md)). For Files.list, the options are to give the model the lazy-wrapper requirements more explicitly (for example, "read entries only when traversal starts; register the original stream's close"), to reuse a reviewed lazy-reorder primitive and let the model choose only the order, or to compare with a stronger model.
