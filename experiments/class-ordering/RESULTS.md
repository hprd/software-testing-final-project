# Class ordering reconstruction results

Recorded November 30, 2026. [Reproduction and scope](README.md) describe the executable milestone; [run 1 evidence](evidence/run-1) preserves the inputs, outputs, corrections, source review and execution logs.

## Outcome

The standalone experiment reports **`confirmed_scoped_order_dependency`**. A return hook in the pinned Java 11 `Class.getDeclaredMethods()` implementation reverses the caller-owned array for fixture classes. The full result descriptor sequence exactly matches the reverse of the unmodified sequence. Contract controls pass, both tested security-denial branches still throw without reaching the hook, a constructed order assertion fails only under the patch, and the fresh unmodified recheck passes.

This reconstructs an already supported ordering freedom. It is not new NonDex coverage, a NonDex integration, an independently validated general implementation, or a newly found subject bug. The patch is coding-assistant-authored; local Qwen provided the implementation assessment rather than the code.

The patch serves as a **reference implementation and control-harness check**. These results do not establish Qwen-generated perturbation success. The subsequent [Qwen generation experiment](QWEN-RESULTS.md) preserves one first attempt, one repair and code reviews, with this reference patch withheld.

## Assisted analysis

Fresh documentation preparation compiled and ran `DeclaredMethodsFixture`, inventoried five calls in three groups, and collected 11 selected documentation excerpts with three recorded gaps. Implementation bodies were absent from this preparation. The [preparation receipt](evidence/run-1/preparation/manifest.json) records the pinned Temurin 11.0.33+10 source archive and actual toolchain.

The [reviewed input](evidence/run-1/reviewed/result.json) preserves the [original attempt 5 answer](evidence/run-1/reviewed/original-classification.json) unchanged. The coding assistant consolidated its two ordering proposals into one, removed class-loader/loading-time identity claims, restored empty-result rules and all documented security exception branches, and accounted for 41 passages. All 18 retained facts bind the proposal. The [coverage check](evidence/run-1/reviewed/coverage-check.json) passes the same current structural, quotation and nine-rule reference checks used for ordinary candidates. The explicit `--reviewed-input` route records manual assistance and rejects the input on the normal model-only route. This does not measure automatic discovery or independent human review.

Conditional expansion retrieved ten implementation excerpts with 27 recorded gaps, including the full entry method, `copyMethods`, private method retrieval/cache logic and the native declaration. The [implementation bundle](evidence/run-1/expansion/implementation.json) retains the gaps and the complete guarantee record.

One live [Call 2 request](evidence/run-1/assessment/request.json) supplied original documentation, the unchanged original model answer, corrections, reviewed proposal, guarantees and actual implementation excerpts. Qwen3-Coder-30B-A3B-Instruct Q4_K_M returned [eligible_for_external_review](evidence/run-1/assessment/response.txt). It suggested reversing only after successful completion, retaining elements and exceptions and leaving empty/singleton results alone. JSON/schema checks passed without truncation. Usage was 11,330 prompt tokens and 387 completion tokens; recorded prompt/generation time was approximately 341 seconds. There was one assessment call and no retry or new first-pass call.

The model answer did not cite implementation excerpt IDs or map every guarantee to source, despite the instructions. It retained documentation gaps and included a vacuous singleton-position test. It therefore remains a high-level proposal. The [assistant source review](evidence/run-1/source-review.json) inspected the concrete return/copy path and supplementary security-helper source and related that design to the runtime controls. Implementation work proceeded in parallel with the live assessment; the patch does not claim to be generated from its answer.

## Execution checks

The [execution receipt](evidence/run-1/execution/result.json) records 18 commands. Seventeen exited successfully; the perturbed order test exited 1 with the exact expected assertion marker, which the runner requires. Both baseline and patched executions add the helper class to `java.base`; only the patched execution replaces `Class`.

| Check | Result |
| --- | --- |
| Full method sequence | Exact reversal; declaring type, modifiers, flags, parameters and return types retained |
| Contents and exclusions | All four access levels retained; inherited methods, constructors and class initializer excluded |
| Special results | Empty classes/interfaces, arrays, every primitive type and `void` pass; singleton/interface controls pass |
| Bridges and multiplicities | Distinct return types and bridge identity retained; direct helper preserves duplicate references |
| Repeated calls and isolation | Stable perturbed sequence; caller array/accessibility changes do not leak to subsequent results |
| Member permission denial | Original and patched calls both deny access; successful-return hook delta is zero |
| Package access denial | Original and patched sibling-loader calls both deny access; hook delta is zero |
| Constructed order assumption | Unmodified assertion passes, patched assertion fails with the expected marker |
| Fresh unmodified recheck | Order assertion and contract controls pass |

The helper restricts reordering to `orderfixture` types. Its counters are single-threaded diagnostics, and a direct helper unit control also increments them in the unmodified controls process. Tests do not cover concurrent execution, redefinition, all security policies, arbitrary clients or resource exhaustion. Native bodies remain untouched and uninspected.

## Validation and next work

The existing model-interface and contract-coverage tests, new reviewed-input routing tests and real compiler/parser documentation integration tests passed. The real integration checks include the existing normal candidate path, source integrity, conditional expansion, native/deferred gaps and negative classification gate. [Verification metadata](evidence/run-1/verification.json) and [evidence hashes](evidence/run-1/evidence-manifest.json) record the selected checks and retained files. Binary build outputs and extracted JDK source trees can be recreated; selected receipts retain their hashes rather than copying those outputs into tracked evidence.

The standalone reference milestone is complete. The subsequent [Qwen generation/review evaluation](QWEN-RESULTS.md) records the unchanged candidate and one repair separately; the generated transformer fails. Seeded integration in a staged NonDex build requires an accepted implementation. General contract discovery, independent evaluation and autonomous repair remain separate work.
