# Qwen perturbation generation results

Recorded November 30, 2026. **The full Qwen-generated perturbation failed after one repair.** The repaired helper passes direct controls and both source files compile, but the generated transformer fails before producing a patched class. The [reference result](RESULTS.md) remains a separate assistant-authored implementation.

## Inputs and attribution

Call 3 received the reviewed ordering proposal, all 18 guarantees, 41 documentation units, ten original JDK implementation excerpts, the provisional Call 2 assessment and explicit helper/transformer interfaces. Requirements specify a fixed reversal for `orderfixture.` classes on pinned Temurin 11.0.33+10 with ASM 9.9. This is constrained synthesis from an assisted design, not autonomous contract discovery.

The reference helper, reference transformer and test sources were withheld. Original and repaired Qwen code are preserved unchanged. No assistant-authored implementation was substituted, and no Qwen source was edited. The output format was clarified for repair to show both required filenames explicitly; the original generation request remains preserved. Review inputs subsequently number all guarantees and list all required review rows explicitly. These protocol changes are recorded by version and exact runner snapshots.

## First attempt

Qwen returned valid JSON with only `ClassOrderingWitness.java`, omitting `Transform.java`. The helper used `startsWith("orderfixture")` instead of the required `startsWith("orderfixture.")`. The runner rejected the incomplete response and did not create a runnable candidate.

The helper's exact response bytes were extracted for a separate diagnostic using the unmodified Class implementation and independent direct-helper controls. Compilation passed. The control for `orderfixturex.Outside`, which is outside the allowed package, failed with `package-prefix boundary violated`. No transformer was filled in to make this attempt executable.

The first [Call 4 response](evidence/qwen-1/review-initial/response.txt) returned `accept_for_execution` with no issues, claiming correct bytecode and hook placement despite the absent transformer. It accounted for only 17 of 18 guarantees, so structural validation failed. Its later reasons also misalign with the numbered requirements and assert unsupported implementation details. That review never approved execution in the harness. This is an observed same-model review failure, not evidence that role separation validates code.

## Single repair

The repair request included the original Qwen output, the raw failed review and its validation error, the missing-file/scope findings and the direct-control failure. Qwen returned both required files and corrected the helper's package prefix. Neither source file was modified afterward.

| Check | Repaired candidate outcome |
| --- | --- |
| Helper compilation | Pass |
| Transformer compilation | Pass |
| Independent control compilation | Pass |
| Direct helper controls with unmodified Class | Pass, including package boundary and reference/multiplicity checks |
| Generated transformer in a fresh isolated directory | Fail with `NoSuchFileException: java/lang/Class.class` |
| Patched class produced | No |
| Generated patched-JVM contract/security controls | Not reached |
| Generated perturbation subject test | Not reached |
| NonDex integration | Not attempted because the candidate is invalid |

Source inspection identifies additional defects beyond the observed missing-input failure:

- It reads a relative filesystem class file instead of retrieving the running `java.base` module resource.
- It selects `()Ljava/lang/reflect/Method;`, while the actual array-returning method descriptor is `()[Ljava/lang/reflect/Method;`. It also omits the required target/hook-count checks.
- Its proposed `ALOAD 0; DUP` sequence leaves `[result, this, this]` for a helper expecting `[Method[], Class]`. This is a latent stack/type error if that insertion were reached; a JVM verification failure was not observed because transformation failed earlier and the descriptor is wrong.
- It treats the output argument as a complete filename instead of a root directory containing `java/lang/Class.class`.

The final [Call 4 response](evidence/qwen-1/review-repair/response.txt) again returned `accept_for_execution` with no issues. This time it supplied all 18 review rows and passed structural validation. It still missed the concrete transformer failures. This review used the repaired source and the same contracts/interfaces, with the earlier critic verdict and old repair-context code withheld. A subsequent [normal candidate-harness attempt](evidence/qwen-1/generated-execution/result.json) compiled the exact files and then failed at transformation with the same [missing-input exception](evidence/qwen-1/generated-execution/transform.log), before any patched JVM ran. The receipt is inconclusive for client dependency and records the implementation failure; it does not establish a passing perturbation.

The preserved [Qwen helper](evidence/qwen-1/repair/src/java/lang/ClassOrderingWitness.java) and [Qwen transformer](evidence/qwen-1/repair/src/Transform.java) are the exact repaired response contents. The [assistant source review](evidence/qwen-1/repair-assistant-review.json), [partial-helper failure](evidence/qwen-1/initial-diagnostics/direct-helper-controls.log) and [repaired-helper controls](evidence/qwen-1/repair-helper-diagnostics/direct-helper-controls.log) provide separate evidence rather than overwriting model judgments.

## Calls and validation

Four new local-Qwen requests were made, with one code repair and no automatic retry. The shared ledger additionally counts the reused Call 2, for five requests in this experiment sequence. Historical Call 1 runs are not new requests in this evaluation. All responses stopped normally without token truncation.

| Request | Prompt tokens | Completion tokens | Recorded prompt and generation seconds |
| --- | --- | --- | --- |
| Initial Call 3 | 7,596 | 474 | 225.04 |
| Initial Call 4 | 7,893 | 1,202 | 364.07 |
| Single Call 3 repair | 9,138 | 863 | 208.55 |
| Repaired-code Call 4 | 9,114 | 1,341 | 386.17 |

The deterministic endpoint tests passed for exact source extraction, source/raw-response integrity, unsafe/duplicate path rejection, complete guarantee accounting, false acceptance of incomplete code, retention of truncated responses, repair-limit and shared-budget enforcement. Real compiler tests passed for preserving generated compilation failures, using no reference fallback, compile-only behavior, review requirements and tamper rejection. The reference patch also passed the expanded runtime suite. These checks validate the harness; Qwen's repaired transformer still fails.

## Interpretation and next step

The experiment establishes code-generation and review plumbing, exact artifact attribution and useful failure detection. It does not establish a working Qwen-generated API perturbation. First-attempt generation failed; the one repair improved the helper but did not produce a usable transformer. No further repair was attempted.

The reference implementation passes the expanded independent suite, including the new boundary control. Its results must not be attributed to Qwen. The practical next experiment is to make instrumentation deterministic with a reviewed generic scaffold and let Qwen generate the behavior helper. That would explicitly measure helper synthesis, rather than claiming Qwen generated the entire patch. Native implementations, independent contract evaluation, seeded NonDex integration and general API support remain separate work.

See [the command guide](../../Agent/CONTEXT-PREPARATION.md#calls-3-and-4-for-the-scoped-class-experiment) for generation/review and isolated compilation modes. Selected requests, responses, exact source files, runner snapshots, tests and provenance are retained under [evidence/qwen-1](evidence/qwen-1); the [evidence manifest](evidence/qwen-1/evidence-manifest.json) records their hashes. Build outputs and original installed JDK files are not copied into tracked evidence. [Evaluation metadata](evidence/qwen-1/evaluation.json) records the overall failed outcome and attribution.
