# Project progress: LLM-assisted flaky-test discovery

Update (December 1): the latest status is in [HANDOFF.md](HANDOFF.md), and [TACC-SETUP.md](TACC-SETUP.md) has the plan for continuing on TACC GPUs.

Integration note (November 30): this report preserves Aryan's contract-analysis findings. Local main also includes the scoped Class reference and the failed Qwen code-generation experiment. [HANDOFF.md](HANDOFF.md) is the combined current status; the [immediate next steps](PROJECT_OVERVIEW.md#immediate-next-steps-generated-helper-with-bounded-feedback) prioritize deterministic interception plus generated helpers and bounded execution feedback. Statements below about later stages not being implemented refer to general automated support, not absence of the scoped experiment.

Last updated: December 1, 2026.

The project is building a workflow that uses an LLM to help extend NonDex to APIs whose specifications permit more than one valid behavior. The intended result is to expose tests that depend on a particular permitted behavior, while preserving the API's actual guarantees. The full path now works end to end for one API: a model-written alternate behavior, integrated through NonDex's registry, exposed a real order dependency. It still relies on a human-reviewed contract input, and it does not yet work for every API.

## What works today

- **Project and API analysis:** the prototype can inventory Java API calls, prepare versioned documentation, and ask the local model to identify guarantees and possible variation. A newer documentation-first path collects bounded linked and inherited context and checks source quotations and passage accounting.
- **Two manually scoped witnesses:** a Hashtable enumeration-order patch exposed an order-sensitive assertion in an unchanged Commons Lang test. A separate `Files.list()` patch exposed a cross-listing order dependency in an unchanged Commons IO test. The experiments recorded passing baselines and controls, the expected patched failures, and passing unpatched rechecks. These are standalone research fixtures, not LLM-generated NonDex extensions. See [manual perturbations](experiments/manual-perturbations/README.md).
- **NonDex extended through an external registry:** the project's copy of NonDex can now read a registry file of extra APIs, while each API's alternate behavior stays outside NonDex's source. Through the normal `mvn nondex:nondex` goal, registry entries for `Hashtable.keys()` and `Files.list(Path)` made the same unchanged Commons Lang and Commons IO tests fail: in 12 of 20 and 3 of 10 executions. Stock NonDex passed them every time. Those two payloads were written by the coding assistant from the manual witnesses, not by the model, and await independent review. See [registry extension results](experiments/registry-extensions/RESULTS.md).
- **First model-written NonDex extension:** starting from a reviewed contract, the local model wrote the alternate behavior for `Hashtable.keys()`. It passed the independent controls, and through `mvn nondex:nondex` it made the unchanged Commons Lang test fail 12 of 20 times, the same as the hand-written version (stock NonDex: 0). For `Files.list(Path)`, which needs a lazy, closeable stream, the model has not yet produced a working version. The model's own contract analysis still fails its completeness checks. See [registry generation results](experiments/registry-generation/RESULTS.md).
- **Stock NonDex comparison:** the selected Apache tests passed in recorded stock NonDex runs, while a deliberately order-dependent HashSet control was detected. These results do not by themselves prove which paths NonDex instruments; the authoritative coverage and its limits are in [SUPPORTED-APIS.md](NonDex.wiki/SUPPORTED-APIS.md).
- **Evidence gates:** documentation analysis checks response structure, quotations and accounting for selected source passages. A source-pinned Class reconstruction control also checks evidence for nine groups of documented requirements. A passing check is not proof that the model interpreted a contract correctly.

## Current LLM findings

The local model can identify useful behavior, such as order that is not guaranteed, but it still omits or misclassifies requirements. On a `Class.getDeclaredMethods()` control, the latest completed return-focused run identified both documented empty-result cases and gave two possible ordering outcomes. It labeled a required result property and a security exception as permissions, and left three passages unaccounted for. The coverage gate rejected the result before any implementation assessment. The [saved run](experiments/documentation-first/evidence/classification-9/result.json) and [coverage report](experiments/documentation-first/evidence/classification-9/coverage-check.json) contain the full evidence.

The earlier [HashSet reconstruction benchmark](Agent/evaluation/nondex-hashset/RESULTS.md) also exposed a false positive: the model accepted an iterator removing an element other than the last one returned. Separate model roles did not correct the mistake. That benchmark and its reviewers are development tools, not a requirement for every future model call; its answer key still needs independent human review.

**December 1 updates.** Two deterministic changes made Call 1 account for every documentation passage without being cut off:
- **Less irrelevant documentation:** links inside the returned type's documentation are no longer followed.
- **Prefilled table:** a passage table that the server forces the answer to follow.

On `Hashtable.keys()` and `Files.list(Path)` it still failed the completeness checks. A batched version, a few passages per request, was tried next. Its first form padded the answer with invented facts. The second passed the checks for Hashtable, but only by labeling real requirements as background: it found 2 of the 7 reviewed facts. A third form, which requires `@return` and `@throws` lines to produce facts, is built but not yet run. In every version the model found the key ordering freedom. It also kept attaching "order is unspecified" to sentences that do not say it, and kept proposing one invalid extra alternative. See [batched Call 1](experiments/call1-batching/README.md) and [registry generation](experiments/registry-generation/RESULTS.md).

The current analyzer requests atomic source-backed facts with categories and conditions, and two distinct example outcomes for each proposed variation. Automated checks reject malformed categories, quotations, missing passage coverage and malformed outcome pairs. They do **not** prove a claim follows from a quotation, that all applicable documentation was collected, or that the proposed outcomes are valid. The current Class control is a development case, not a held-out accuracy estimate.

## What remains

1. Improve extraction of return guarantees and conditional exception branches, and evaluate the model against the unchanged reconstruction controls without weakening the evidence gates.
2. Independently review the reference cases, resolve ambiguous benchmark scenarios, and measure both missed guarantees and false candidates on held-out APIs.
3. Trace proposed variations to concrete project uses and assertions. An API's permitted variation alone is not evidence that a test depends on a particular result.
4. Model-written registry entries: done for `Hashtable.keys()`, not yet achieved for `Files.list(Path)`. Next, make Call 1 reliable enough to skip the reviewed input, get the generated entries independently reviewed, and evaluate findings, false positives, runtime and manual effort across more subjects.
5. Move model requests to a TACC GPU and measure whether running several requests in parallel is actually faster ([TACC-SETUP.md](TACC-SETUP.md)).

The operational details, exact commands and most recent results are in [HANDOFF.md](HANDOFF.md). [CONTRACT-REASONING.md](Agent/CONTRACT-REASONING.md) describes the intended documentation-analysis procedure and its limits.
