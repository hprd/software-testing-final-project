# API variation workflow: task boundaries and gates

Use `extension_pipeline.py` for the fixture-backed NonDex extension workflow. It runs contract extraction and proposal, expands implementation context, and assesses feasibility. The review-gated route pauses for approval of the exact candidate before model-written generation. The selected static `String[]` route uses automated candidate selection and a reviewed permutation primitive. Both routes apply deterministic registry checks. [Pipeline commands](../experiments/registry-generation/README.md#run-the-unattended-array-pipeline) · [Project standing](../HANDOFF.md#project-standing)

For the selected static `String[]` return family, `extension_pipeline.py --unattended --primitive string-array-permutation` can continue through generation controls and an optional pinned subject case. It requires two concrete same-membership array outcomes and a source-backed all-elements fact. The primitive is fixed tooling; the model supplies contract facts, an ordering proposal and implementation feasibility. [ISO country run](../experiments/registry-generation/evidence/iso-countries-unattended-1/RESULTS.md)

The earlier `pipeline.py` coordinator connects the staged reviewer and the opt-in standalone Hashtable fixture. It can run a two-pass normative review before staged variation review. The evidence-first scenario reviewer remains a separate evaluation prototype. [Contract reasoning workflow](CONTRACT-REASONING.md)

The standalone [documentation-first flow](CONTEXT-PREPARATION.md) now separates `prepare_context.py --stage documentation`, `analyze_api.py` classification, candidate-gated `expand_implementation.py`, and `analyze_api.py` implementation assessment. It supports bounded linked/inherited documentation, source-checked extraction caching and explicit implementation/native gaps. The extension pipeline invokes these same stages; the older coordinator described below remains separate. Successful structural checks do not authorize generation; failed or negative classifications do not trigger expansion. See the linked guide for commands, tests, source-provenance restrictions and recorded live failures.

The model-written route hands a reviewed alternative to Call 3. The registry generator produces a payload and guard, then runs source checks, compilation, NonDex composition and applicable controls. Actionable failure diagnostics can trigger one repair, followed by the same checks on the revised payload. The reviewed `String[]` primitive skips Call 3 and uses a generic probe for supported static zero-argument targets. Passing candidates stay disabled pending independent review. [Design and request budget](../PROJECT_OVERVIEW.md#6-control-request-counts-and-retries), [registry commands](README.md#model-written-registry-entries).

The historical Class generation experiment used `code_perturbation.py` with a separate model review labeled Call 4. Its commands and evidence are available for replay. [Class generation experiment](../experiments/class-ordering/QWEN-RESULTS.md).

The newer [helper-only experiment](../experiments/class-ordering/README.md#helper-only-bounded-feedback-experiment)
uses an explicitly frozen assistant-reviewed contract and deterministic interception.
`helper_feedback.py` permits at most two generation requests: initial and one repair
from actual compiler/control failures. Direct controls precede instrumented API,
security and baseline-recheck controls. Automatic success is only
`checks_passed_requires_source_review`; actual generated-source inspection remains
a separate acceptance step. This path does not require a same-model critic.

The compiler-grouped API queue routes directly to per-API contract extraction, variation proposals, and adversarial review; the coordinator does not ask the model to reproduce the inventory. Call-site samples remain inventory metadata.

1. **Subject baseline and inventory** (`run.py`). Record the project revision, tracked changes, toolchain, command and baseline outcome. Inventory calls with javac. Output call sites and diagnostics. A failure to execute a test, unresolved owner/signature, incomplete source scope, or approximate classpath is an explicit limitation. A failed baseline must not be attributed to perturbation.
2. **Documentation collection** (`contracts_deep_dive.py`). Group compiler-observed calls and collect JDK source comments, retaining the JDK source archive digest. Collected documentation is not yet a contract conclusion. Third-party and unavailable sources remain unresolved.
3. **Contract source resolution** (`resolve_contracts.py`). Match a source declaration only if name and parameter types match textually and uniquely. Attach identified class documentation and limited related source passages with stable IDs. The match is not proof of runtime dispatch, generic erasure, linked/inherited contract closure or receiver behavior. When uncertain, leave a gap rather than guess.
4. **Evidence selection** (`review_cases_isolated.py`, experimental). Given one API and behavior dimension, ask for a bounded set of exact source passages. Check source ID, passage integrity, and quotation. Record missing evidence. Selection is provisional, and missing a source can hide constraints.
5. **Scenario assessment** (experimental). For a concrete input and proposed alternative, ask for a provisional candidate/invalid/inconclusive assessment using the selected excerpts. In a separate request, assess the scenario against original passages without the first verdict. Do not treat model agreement as verification: both calls use the same model. Disagreement or no selected evidence is inconclusive. The control suite supplies scenarios; it does not evaluate discovery of new alternatives.
6. **Human contract and site review**. Check conditions, all applicable guarantees and the concrete receiver. Trace returned values into assertions and other uses. Keep model proposals, manually reviewed contract interpretations and potential site dependencies separate. The existing `site-cases.json` covers one manually reviewed narrow case; automated cross-statement and interprocedural tracing are not implemented.
7. **Implementation and controls** (`experiment.py`). An explicitly selected registered adapter is independent of model prose. Verify subject/fixture/toolchain fingerprints, run an unperturbed baseline, build the fixture, and check its controls. The only registered implementation is a plain two-key Hashtable experiment. Unknown APIs and arbitrary model-supplied code are not executable by this flow.
8. **Attribution**. Require the same target test, an unchanged scoped subject, a fresh Surefire XML report for that test, matching failure and source location, passing controls, and a fresh passing unperturbed recheck after the patched run. A single recheck cannot rule out all flakiness. A failing build, unrelated test failure, stale/missing report, absent test, baseline failure or failed controls is inconclusive. `confirmed_scoped_order_dependency` is only the already reviewed Hashtable witness; it does not certify a general implementation. Passing tests do not prove the absence of a dependency.

The current standalone first call additionally requires per-passage guarantee accounting and source-pinned expected evidence for the Class control. Exact duplicate behaviors are rejected; semantic overlap remains a review task. Every implementation assessment receives all extracted source facts with their kinds; applicable guarantees constrain every alternative, while permissions and no-guarantee statements are not obligations. See the context-preparation guide for the v12 schema and explicit historical replay policy.

## Campaign screening and manual escalation

The campaign follows the [repository review rules](../AGENTS.md#api-review-campaign).
The local model first receives the versioned contract and bounded caller context
for each project/API selector. A caller assumption must cite a concrete code
location and state the behavior the caller relies on before the pipeline expands
the API implementation. The model may then trace the relevant path and assess
legal alternatives. The pipeline asks for manual review only with a concrete
evidence gap, conflicting interpretation, or control result that it cannot resolve.

The historical `search/screen_api_contracts.py` screen sees documentation
alone. Run the caller-aware campaign stage with:

```sh
python3.11 search/screen_caller_assumptions.py \
  --start-project P02 --through-project P02 --follow-with-assessment \
  --execute-experiments \
  --output Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3
```

Use `--java-home /tmp/manual-review-jdk11` when the shared JDK cannot launch
child processes. The runner skips existing source/contract dispositions and
joins every inventoried site in the pending selectors with pinned caller
excerpts and available documentation. It saves model inputs and responses in
content-addressed directories. Implementation assessments run only for
candidates whose model quote matches a supplied source line. `--assess` can
process already saved candidates without repeating screening.

First-pass prompts deduplicate overlapping source lines within each caller
file and send brief contract excerpts. Full caller context and source
provenance stay in the saved input for validation and gated assessment.
A restart with the same output directory retains successful selector records
and retries errors without resending successful model requests. Inventory
selectors without a declaring owner stay deferred as `unresolved_selector`
until the grouped call sites are resolved. Confirmed anonymous-class groups
recorded in `inventory-resolutions/<project>.jsonl` are out of scope for
exact API screening when the pinned revision and site-group hash both match.
A focused
`manual_question` is the handoff for manual review. With
`--execute-experiments`, a proposal must cite a supplied contract clause and
match a registered project, revision, selector, behavior and test source.
The route defines the variation and test command. Model prose is evidence
only. Run `--assess --execute-experiments` to execute eligible saved candidates
without scanning additional selectors.

Run `python3.11 search/monitor_caller_campaign.py --output <campaign-dir>`
to refresh the live section in `PROGRESS_ALL_PROJECTS.md` from saved receipts.
The monitor checks every 30 seconds by default and writes when counts or
health change. Use `--once` for a single refresh. It preserves the rest of the
progress document and keeps model decisions, execution records, and verified
failures distinct. Add `--wake-on-blocker` on a node with an authenticated
Codex CLI to start a separate local diagnostic for new blockers. The monitor
batches and deduplicates incidents, runs one diagnostic at a time, and keeps
the evidence and outcome under `blocker-wakes/` in the campaign directory.
Existing recorded issues remain in the campaign handoff. A runner or model
health incident must persist for three consecutive checks before a wake.

The registered routes exercise YamlBeans HashMap traversal with stock NonDex,
and Hashtable key enumeration with the audited registry payload on two pinned
subjects. `--generate-new-payloads` selects bounded local-model generation
for those Hashtable routes. The existing fixture pipeline must pass its
contract, implementation, generation and composition controls before it can
run the subject. Generated entries remain disabled in the generated registry.
Missing routes and failed controls retain a focused review question and raw
receipts. Successful comparisons record activation and test outcomes
separately from screening and manual checklist dispositions. For registry
runs, point `PROJECT_MAVEN_REPO` at a cache containing the pinned subject and
NonDex dependencies.

## Evaluation and iteration

The [contract-reasoning guide](CONTRACT-REASONING.md) directs the model to identify preserved return guarantees, permitted changes and their conditions. The stock NonDex HashSet control and separate reviewer agents are development tools for improving and evaluating that analysis; separate agent calls are not required for every future analysis. Source-unit coverage and other planned controls are not all implemented in the current coordinator.

`evaluation/cases.json` holds nine manually reviewed development controls across five APIs. `evaluation/score.py` reports the full confusion matrix and missing cases. `evaluation/merge_results.py` combines nonoverlapping interrupted runs without hiding incomplete status. Do not use the development set as a held-out accuracy estimate. For a reliability claim, independently review a held-out set with positive, negative and inconclusive examples; define thresholds before running it, report false positives and missing/errored cases, and include contract-preserving implementation checks and call-site attribution. No such general reliability claim has yet been established.

Run the narrow checks with `python3.11 Agent/tests/test_resolution.py`, `test_review_cases_isolated.py`, `test_experiment.py`, `test_pipeline.py`, and `test_merge_results.py` (each under `Agent/tests/`). See `README.md` for full commands and `LIVE-EVALUATION.md` for actual model outputs and experiment evidence.

The experimental `--constraint-check` option adds a fourth, isolated model request asking separately about explicit contradictions and undefined-result conditions. Its result can only downgrade a proposed classification to inconclusive; it cannot upgrade or approve a candidate. It still uses the same model and can miss a constraint. It remains outside the coordinator and requires manual review.

The experimental scenario reviewer writes a sidecar checkpoint after each completed model role, including source/run hashes and the raw response. A checkpoint is labeled `in_progress_or_interrupted`; it is not a completed classification and does not automatically resume. Existing output or checkpoints are preserved, so use a new output path for another run. Results from a process started before this change do not contain these checkpoints or the newer metadata.

For newly prepared documentation, `coverage.json` records the generated `jdk-docs.jsonl` hash. The resolver verifies it and uses the documentation artifact, rather than queue-embedded comment text, as its passage source. Older artifacts without that hash are marked `unverified`; a mismatch is rejected. A hash stored alongside an artifact is an integrity check, not independent authentication of the JDK source or full contract applicability.

## Two-pass normative task

`normative_review.py` first extracts source-attributed normative statements from each selected source chunk. Once all extractions finish, a separate pass audits each statement's wording, conditions, scope and proposed kind, and checks for omissions in that chunk. Each pass is a call to the same model. Missing linked or inherited sources, boundaries between chunks, extraction errors and output caps prevent a completeness guarantee. `requires_human_review` means the responses passed structural checks, not that all statements are correct or complete. The coordinator's optional normative gate blocks later staged review on incomplete responses, audit omissions, unsupported or unclear statement/kind judgments, or a model warning that more statements may exist, but does not treat the audit as ground truth or feed its claims into the staged review.

The preferred scoped synthesis mode is now `helper_feedback.py --transformation-only`:
deterministic tooling owns applicability, counters and interception; generated code
owns only `perturb(Method[])`. Frozen tooling hashes accompany the reviewed input.
Direct transformation checks precede adapter boundary checks and the existing
instrumented/API/security/recheck controls. Reuse known reviewed primitives in
normal operation; the reversal-generation call is an evaluation control. The
[overview policy](../PROJECT_OVERVIEW.md#deterministic-tooling-first) assigns ordinary
inventory, collection, build, execution and validation work to deterministic tools.

For unspecified-order reconstruction, compare order in a paired same-JVM witness
(adapter disabled/enabled/disabled), not across fresh JVMs. Keep separate
unpatched membership/security controls. Baseline command failures stop as
`inconclusive_tooling_failure`; they are not sent for model repair. The raw run
that exposed this harness defect remains distinct from the corrected replay.

The integration boundary is now the [registry-enabled NonDex copy](../PROJECT_OVERVIEW.md#8-integrate-through-an-external-registry-consumed-by-nondex):
NonDex composes registry entries in its own Maven goal, while per-API payloads and
admission stay in the project registry. `nondex_registry.py` packages payloads,
drives NonDex's composer and runs the control suites; see
[commands](README.md#nondex-registry-support) and
[results](../experiments/registry-extensions/RESULTS.md).

The earlier pinned-NonDex companion below is preserved as history; it runs only against the
pinned stock `f1f407c` JARs, verified by hash.
`extension_registry.py plan` checks the registry, pinned inputs and actual stock
bytecode; `build` compiles unchanged reviewed behavior and composes an augmented
artifact; `validate` runs the separate Class control suite with unchanged NonDex
runtime. All three stages are deterministic and make zero model calls. These
commands remain separate from the legacy coordinator and helper feedback loop.

The disabled [Class example](contracts/extensions/CLASS-ORDERING.example.json)
requires explicit `--candidate` selection. Stage results are `staged_plan_ready`,
`staged_artifact_ready_requires_validation`, then
`integrated_controls_passed_requires_review`. None grants production admission.
The source review is assistant-authored, not independently human adjudicated.
Default additions reject stock overlap; Class reconstruction explicitly replaces
one stock shuffle so the original and external behavior do not both apply.
Disabled or ineligible calls restore stock behavior. Fixture force modes are
separate from that switch. Stock (pinned) Maven goals do not consume this v1 registry.
See [commands](README.md#external-registry-planner-and-composer-v1-pinned-nondex) and
[results and limits](../experiments/class-ordering/REGISTRY-RESULTS.md).
