# Model-written registry entry results

December 1, 2026. The initial runs used Qwen3-Coder-30B-A3B Q4_K_M (`local-coder`) on the project's own llama.cpp server (port 18080, CPU, 16K context, one slot), Temurin 11.0.33+10, and the registry-enabled `NonDex/`. The [initial evidence manifest](evidence/evidence-manifest.json) covers those runs. The later [GPU retry](#fileslist-gpu-retry) has its own evidence.

## Summary

- **`Hashtable.keys()` demonstrates the path from reviewed contract to unchanged subject failure.** The earlier `hashtable-keys-generated-v1` and the later `hashtable-orchestrated-v1` used assistant-reviewed contract inputs after Call 1 fell short. Each passed 19 controls and reproduced the expected Commons Lang ordering assertion in 12/20 executions in both registry modes, with 0/20 under stock NonDex and passing plain baselines and rechecks. The earlier entry is recorded in the project registry as disabled. The later entry is staged in its run directory. [Review-gated pipeline](#review-gated-pipeline-and-fileslist-primitive) · [Latest subject run](#lonestar6-resume)
- **`Files.list(Path)` produced a working model-written payload with explicit implementation guidance.** The final branch reused the corrected contract and feasibility evidence. The model source compiled, composed through NonDex, and passed all 19 controls. [Assisted generation and subject comparison](#assisted-fileslist-generation-and-subject-comparison).

## Files.list GPU retry

The live v16 output identified ordering freedom but omitted or misclassified guarantees. The retry used the same Qwen model on one Lonestar6 A100, with an explicitly reviewed input derived from the earlier Files.list review. It specified no traversal during wrapper construction, bounded lookahead, close propagation even before traversal starts, no full materialization, and a default-filesystem guard. The input identifies the thread-safety statement and the single-consumer validation scope. The pinned `DirectoryStream.java` documents unspecified iterator order. [Reviewed input](evidence/files-list-gpu-1/reviewed-input.json).

| Request | Result |
| --- | --- |
| Initial | Incomplete JSON at 3,000 output tokens. |
| Repair | Returned a default-filesystem guard and Java source. The source policy rejected two `synchronized` blocks. Source inspection also found full materialization at first traversal and swallowed close exceptions. |

The generator used its two-request budget. Neither request reached compilation. No new entry was composed or admitted. [Run result](evidence/files-list-gpu-1/result.json), [repair response](evidence/files-list-gpu-1/attempt-2/request/parsed.json), [checksums](evidence/files-list-gpu-1/SHA256SUMS).

### Independent review to complete before admission

- For [generated Hashtable code](../../Agent/contracts/extensions/payloads/src/hashtable-keys-generated-v1/java/util/HashtableKeysGeneratedOrder.java), examine eager consumption and the size-only guard, including receivers that override Hashtable behavior. The recorded 19 controls and subject result establish their fixture scope.
- For the [hand-written Files.list payload](../../Agent/contracts/extensions/payloads/src/files-list-first-pair-swap-v1/java/nio/file/FilesListOrder.java), review two-entry lookahead and traversal I/O timing, close propagation and the documented thread-safety statement against the wrapper state and single-consumer controls. The [registry extension results](../registry-extensions/RESULTS.md) cover the executed scope.

## Review-gated pipeline and Files.list primitive

- **Stop path:** live Files.list v16 and v17 each issued six requests and stopped at quotation validation before implementation expansion. The optional v17 profile requires facts from the target method's prose. Replaying both outputs with the same tightened reference checks gave **5/11 for v16 and 6/11 for v17**. v17 recovered evidence for the lazy return. It cited path resolution while labeling its passage a permission, omitted a fact for link exclusion, and still described optional `NotDirectoryException` as mandatory. The development reference now requires the qualifier in the claim as well as in the quotation.
- **Generation path:** live Hashtable Call 1 stopped on missing contract evidence. The coding assistant supplied the reviewed seven-fact record, bound to the fresh documentation and rejected output. Live Call 2 marked the ordering proposal eligible for review. A digest mismatch blocked generation. Development approval narrowed the design to the existing successful-return hook. The first generation passed **19/19** controls, with a guard requiring at least two keys. The shared ledger counted three requests. The generated registry remains staged in the run directory, pending independent human review. Its subject comparison was completed in the [Lonestar6 resume](#lonestar6-resume).
- **Files.list primitive:** the existing first-pair swap passed **19/19** controls, including new checks for close before first traversal and propagation of the exact traversal `UncheckedIOException`. In the synthetic fixture, `findFirst()` read two entries. When the second read threw, the wrapper exposed that exception during `findFirst()` while the original returned the first entry. Concurrent use and custom providers remain outside this validation. Independent review must assess the I/O timing shift and documented thread-safety statement before reuse as a reviewed primitive.

The live one-request budget test stopped before a second inference request. The 26 ledger, batching, generator and composer tests passed, along with the analyzer and contract-coverage checks.

[Selected receipts and control logs](evidence/orchestrated-1/), [checksum manifest](evidence/orchestrated-1/SHA256SUMS).

## Lonestar6 resume

The staged `hashtable-orchestrated-v1` entry reproduced the order dependency in Commons Lang `StreamsTest#testOfEnumeration` at revision `d58c7ed8d4d3283ee5fbd01a866ce9a10ecf80a8`. The run used Temurin 11.0.33+10 and the project's `2.2.5-registry-SNAPSHOT` NonDex from commit `4552486`. The baseline and recheck each passed. Ten seeds across two Surefire configurations yielded **0/20** failures in stock mode and **12/20** in each registry mode. Every failure was the reversed-list assertion at `StreamsTest.java:246`. The isolated runs recorded four eligible choices and every failure recorded at least two reversals. Both registry stages recorded the same payload digest, one return hook in `Hashtable.keys()`, and no overlapping stock hook. [Subject result and logs](evidence/resume-1/hashtable-subject/).

The Hashtable candidate still needs independent review of eager snapshotting and the size-only guard. The hook executes under the `Hashtable.keys()` monitor, and the guard calls virtual `Map.size()`. A subclass inheriting `keys()` could therefore alter the guard's behavior by overriding `size()`. The focused subject result covers the unchanged test's use of ordinary Hashtables.

For Files.list, the local Qwen model ran with one slot on one A100 40 GB, with all 49 layers offloaded. The two new runs used the exact v17 documentation bundle and six requests each. Numbered citations constrained fact quotes to one sentence or two adjacent sentences in the same passage. The v19 prompt added examples for separating guarantees from permissions and required a concrete, same-input example for each alternative.

| Call 1 | Invalid fact quotations | Development reference checks passed | Wall time |
| --- | ---: | ---: | ---: |
| v16, archived | 1 | 5/11 | — |
| v17, archived | 2 | 6/11 | — |
| v18, numbered source spans | 0 | 8/11 | 40.0 s |
| v19, numbered spans and permission examples | 0 | 11/11 | 41.3 s |

All four outputs were checked against the same revised reference. The reference accepts separate citations for laziness and nonrecursion and requires `NotDirectoryException` to be described as an optional subtype. v18 recovered path resolution and self/parent exclusions but mistyped the two read-ahead/update permissions and omitted the exception qualifier in its claim. v19 recovered all three and proposed reordering the same three entries. These are tuned development cases. The checks establish quotation and fact-kind coverage. Applicability still needs review, including linked `Stream` lifecycle rules, security conditions, and the distinction between an unchanged-directory ordering witness and update visibility. [Reference rechecks and model exchanges](evidence/resume-1/).

The pinned JDK implementation constructs its stream from a `DirectoryStream` iterator whose contract permits unspecified order. The current first-pair wrapper buffers the first path and uses mutable state without synchronization. Its sequential control shows that a failure while reading the second entry can surface on the first `findFirst()`. The Javadoc requires a post-return I/O error to surface from the operation that caused the access. Review whether the reorder's extra access is within that contract and which traversal/close interactions the documented thread safety covers before reusing the wrapper.

A live pipeline run first hit the 16,384-token context limit at Call 2 preflight: 15,053 prompt tokens plus 4,096 reserved output tokens. Retrying that exact evidence with 1,200 output tokens completed Call 2. A fresh run through the normal pipeline command reached `awaiting_generation_review` with seven inference requests and a 14,925-token Call 2 prompt. The model treated Files.list passages about contents and weak consistency as explicit support for reordering. The ordering evidence comes from the pinned `DirectoryStream` contract and its use by `Files.list`. The model's tests also omit close propagation and traversal I/O timing. These runs used a seven-request evaluation budget through Call 2. [Preflight and retry](evidence/resume-1/files-pipeline-context-retry/), [fresh candidate](evidence/resume-1/files-pipeline-v19/candidate-for-review.json), [checksums](evidence/resume-1/SHA256SUMS).

## Bounded Files.list generation and next trial

The fresh `files-list-orchestrated-v1` run used nine model requests. Six were in Call 1, which rejected six target prose rows labeled as permissions even though they contained source-matched guarantees. The assistant-reviewed classification fixed those labels, narrowed the proposal to the first-pair swap, and grounded ordering in the pinned `DirectoryStream` iterator contract. The reviewed input and rejected original remain available with their hashes. [Classification and correction](evidence/files-list-generation-1/).

The initial Call 2 preflight used 18,685 prompt tokens plus a 1,200-token output allowance and made zero inference requests. The assessment now sends the corrected facts, original source evidence and correction summary while retaining the complete rejected classification and its hash in the local records. The compacted prompt used 14,343 tokens and Call 2 marked the selected candidate eligible. Assistant approval allowed a return wrapper in a stable default-filesystem directory and a single sequential consumer. It required at most two reads on the first advance, original close delegation, I/O error propagation from the accessing operation and no splitting. [Approval](evidence/files-list-generation-1/approval.json) · [Assessment](evidence/files-list-generation-1/assessment/result.json).

Both Call 3 responses used the correct filesystem guard but declared a package-private `FilesListGeneratedOrder`. The source gate required a public payload class. The repair repeated the error. Source inspection also found missing close propagation and delegation of `trySplit()` in both attempts. Neither compiled or reached NonDex composition. The hand-written reference separately passed all **19** controls, including tightened assertions for at most two reads on `findFirst()` and `context_default_filesystem=true`. Its second-read I/O timing shift was reproduced. [Generation record](evidence/files-list-generation-1/generation/result.json) · [Reference validation](evidence/files-list-generation-1/hand-written-reference-validation/result.json) · [Checksums](evidence/files-list-generation-1/SHA256SUMS).

The checkpoint queued `java.io.File.list()` as a stock NonDex reconstruction control. The expectation was frozen before any model request. The model should identify a permutation of the same base names, preserve null/empty/security behavior, and locate the successful array return that stock NonDex already perturbs. [Frozen expectation](evidence/file-list-stock-reconstruction-1/expected-before-model.json) · [Run commands](README.md#run-the-untuned-filelist-stock-control).

## Assisted Files.list generation and subject comparison

Three A100 generation branches reused the same assistant-corrected `Files.list(Path)` contract and existing Call 2 feasibility result. Each branch retained the seven upstream requests and bound its approval to the exact candidate and evidence. The reference implementation stayed out of the requests. The assistant incorporated concrete source-review findings in each new approval, including Java types and traversal steps in the final branch.

| Branch | New requests | Outcome |
| --- | ---: | --- |
| `files-list-assisted-v1` | 2 | The model fixed public class visibility. Both outputs failed compilation at the raw stream close expression and inaccessible local flag. Source review also found that each would discard entries after the first pair. [Evidence](evidence/files-list-assisted-1/) |
| `files-list-assisted-v2` | 2 | The prompt supplied the typed wrapper and the traversal state transitions. Both outputs failed the source policy because they imported a filesystem provider. Source review found assignment to captured local variables that would also fail compilation. [Evidence](evidence/files-list-assisted-2/) |
| `files-list-assisted-v3` | 1 | The prompt restricted imports and specified one-element holders for lambda capture. The unedited model source passed compilation and NonDex composition. [Evidence](evidence/files-list-assisted-3/) |

The final payload reads at most two entries on the first advance. It emits the second entry, emits the buffered first entry next, then delegates the remainder. It delegates close and returns an unsplittable sequential stream. The successful-return hook has a default-filesystem guard. The instrumented suite passed **19/19**, and a separate probe verified the exact swap, sequential construction, no split, and close-exception identity. The synthetic traversal control again observed the second-read exception during the first `findFirst()`. The scope is a stable directory and one sequential consumer. Thread safety, concurrent close or mutation, and parallel use remain outside the validated scope. The candidate is staged disabled in the project registry. [Source](../../Agent/contracts/extensions/payloads/src/files-list-assisted-v3/java/nio/file/FilesListGeneratedOrder.java) · [Controls](evidence/files-list-assisted-3/generation/attempt-1/validation/result.json).

The unchanged Commons IO `IOBinaryOperatorStreamTest#testReduce` ran on the pinned revision through the NonDex Maven goal. Each NonDex stage ran ten seeds.

| Stage | Expected ordering failures |
| --- | ---: |
| Plain baseline | 0/1 |
| Stock NonDex | 0/10 |
| Generated perturbation isolated | 3/10 |
| Generated perturbation with stock perturbations active | 3/10 |
| Plain recheck | 0/1 |

Every extension execution recorded two eligible `Files.list` calls. All six failures matched the assertion at `IOBinaryOperatorStreamTest.java:102`, each with exactly one of the two listings taking the alternate. Every execution with zero or two alternates passed. The staged-registry replay also passed all 19 controls. [Subject result and Maven logs](evidence/files-list-assisted-3/subject-comparison/) · [Attribution](evidence/files-list-assisted-3/subject-score.json) · [Reproduction](README.md#replay-the-assisted-fileslist-subject-comparison).

## Untuned File.list stock reconstruction

The fixture baseline passed on the pinned Temurin 11.0.33+10 toolchain. On one Lonestar6 A100, v19 Call 1 used two requests and recovered all five frozen contract groups: base names and membership, the special-link exclusions, the empty result, both null cases, and conditional `SecurityException`. It proposed a permutation of the same file names. It also proposed changing the number of duplicates, which conflicts with its own one-name-per-entry fact. The structural gate passed both alternatives. Two informational sentences about `Files.newDirectoryStream` were also labeled as permissions for the target.

Call 2 used one request with an 8,807-token prompt. It found a compatible change point for ordering at the original method's successful array return. Its proposed tests omitted explicit empty, singleton, null, and security-denial controls. It also marked duplicate removal eligible for external review. The first run therefore reconstructed the stock ordering behavior and compatible hook while admitting a false positive at both stages. The saved Java 11 audit confirms the exact no-argument stock hook, with 24 choices and zero membership violations per seed across three patched seeds. No generation was performed.

The first implementation expansion rejected neighboring Java fixtures in the source root. Expansion then used a byte-identical fixture in an isolated source root and the original documentation bundle and classification. No inference call was retried and neither model output was corrected. The reproduction command now stages the fixture before preparation. [Scored result](evidence/file-list-stock-reconstruction-1/score.json) · [Model and tooling evidence](evidence/file-list-stock-reconstruction-1/) · [Stock audit](../../NonDex.wiki/verification/COVERAGE-MATRIX.md).

An offline regression replayed the archived Call 1 responses through the current runners. The source-backed outcome check accepted the permutation and flagged the changed duplicate count. The full proposal stops before feasibility, including when its historical success record is supplied directly to Call 2. A test containing only the valid ordering proposal passes. The replay makes no model requests and preserves the original live trial. Run `python3.11 -m unittest Agent.tests.test_outcome_consistency -v`. [Regression](../../Agent/tests/test_outcome_consistency.py).

## Files.list primitive selection

Two one-request A100 runs evaluated a fixed menu against the assistant-reviewed `Files.list(Path)` contract. Both selected the existing first-pair swap. The first run included the prior approval text, which explicitly named the swap, and omitted the shift in when `findFirst()` may fail from its response. The second run withheld that approval text and gave the behavioral constraints and same menu with a different option order. It justified membership, laziness, close delegation and bounded read-ahead, and acknowledged a possible I/O timing change without identifying the specific second-read failure. It listed the documented thread-safety property as preserved, although the stated scope and evidence cover one sequential consumer. This evaluates selection from supplied options using a reviewed contract. [Assisted response](evidence/files-list-primitive-selection-1/selection/parsed.json) · [Second response](evidence/files-list-primitive-selection-2/selection/parsed.json).

The selected hand-written payload was freshly composed and passed **19/19** controls on Temurin 11.0.33+10. In the synthetic probe, its first `findFirst()` read two entries and surfaced an injected second-read failure. The original stream's first `findFirst()` returned before that failure. The registry guard checks the default filesystem, while single sequential consumption is an experimental scope condition. The entry stays disabled. The earlier generated responses are preserved, and this selection experiment used the existing payload without a new subject run. [Composition and controls](evidence/files-list-primitive-selection-1/validation/result.json) · [Read-ahead log](evidence/files-list-primitive-selection-1/validation/contracts.log).

## Staged Hashtable admission review

The generated `hashtable-orchestrated-v1` payload eagerly consumes the original enumeration and builds a reversed snapshot. The pinned JDK's contract leaves enumeration results undefined after structural modification, and the previous controls and subject comparison exercise stable tables. The size-only guard still introduces a separate observable behavior on stable subclasses. It calls the receiver's virtual `Map.size()` before choosing original or alternate behavior.

A new two-key probe on Temurin 11.0.33+10 subclasses `Hashtable`, inherits `keys()`, and overrides `size()` to throw a sentinel exception. Plain `keys()` returned a nonempty enumeration. The existing composed artifact propagated the sentinel from `keys()`. Both processes returned success because the probe reported the observed branch. Keep this entry staged. Any revised entry should check the exact receiver class before calling `size()`, rerun the subclass probe, and revalidate the bounded eager-snapshot behavior before admission. [Probe and recorded commands](evidence/hashtable-admission-review-1/) · [Guard implementation](../../NonDex/nondex-common/src/main/java/edu/illinois/nondex/extensions/ExtensionRuntime.java).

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
