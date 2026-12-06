# Java API analysis prototype

This is the first narrow milestone, not a complete agent. It runs a user-supplied baseline command, inventories source-level method invocations, constructor calls and method references with javac, and applies one manually reviewed contract rule for `Hashtable.keys()`. It reports a direct fixed-list assertion as a candidate and leaves other uses inconclusive. It does not trace values across statements or methods, inspect arbitrary API contracts, use an LLM, retrieve documentation, or prove a dependency. Sorting and membership examples are deliberately left inconclusive, not certified safe.

Requirements: Python 3.8+, a JDK with `javac` (tested on 21), and a Maven cache containing the project's dependencies. Build the subject first. The prototype accepts any explicit baseline command, but scans only `src/main/java` and `src/test/java`. It includes JARs in the provided cache plus `target/classes` and `target/test-classes` as an approximate classpath. That can resolve the wrong library version; it is not a substitute for the actual build classpath. It does not scan dependencies, alternate source sets, generated code, or runtime calls. Diagnostics should be reviewed, particularly if the project uses a different JDK release or compilation configuration. Dynamic dispatch and reflection are not resolved to every runtime target. javac can add implicit constructor calls to the analyzed tree.

Example (the baseline command must be last):

```bash
cd software-testing-final-project   # the repository root
python3.11 Agent/run.py search/sources/commons-lang \
  --java-home ../testing-tools/temurin-jdk21 \
  --maven-repo ../testing-tools/maven-repository \
  --output Agent/results/commons-lang \
  --baseline ../testing-tools/apache-maven-3.9.9/bin/mvn \
  -o -B -Dmaven.repo.local=../testing-tools/maven-repository \
  '-Dtest=StreamsTest#testOfEnumeration' test
```

`summary.json` records revision, working-tree status, JDK, baseline command and exit code, scanned roots, counts and limitations. `baseline.log` contains the test output. `calls.jsonl` has one JSON object per compiler-observed call, including source, line, expression, compiler-resolved owner and signature when available, and containing statement. `diagnostics.log` records per-batch compiler errors (first ten details per batch) and process failures. `findings.json` contains the Hashtable call sites, supporting contract record and narrow classifications. Other APIs are inventoried but **not assessed**. `resolved` is the compiler's best-effort static resolution with the approximate classpath; it does not establish the runtime target.

The baseline above runs one targeted test, not the entire suite. The program returns nonzero if an inventory batch fails, but records rather than treats a failing baseline as a fatal error. Unresolved calls are explicitly marked. Output and compiled scanner files are ignored by Git. Run `python3.11 Agent/tests/test_workflow.py` for the small direct-assertion, sorting, membership and missing-type controls; its tool paths are currently configured for this workspace.

A first run against Commons Lang revision `d58c7ed8d4d3283ee5fbd01a866ce9a10ecf80a8` scanned 636 files and recorded 92,282 compiler-observed calls with no compiler errors in its batches. The targeted baseline passed. The rule flagged the direct assertion at `StreamsTest.java:246` as a candidate and reported three other `Hashtable.keys()` calls as inconclusive. This count is not the number of unique APIs or a claim that the project has been fully analyzed for nondeterministic assumptions.

A reproducible method-scoped live experiment using these inventory, documentation, and staged-review components is in [experiments/classifying-nondeterministic-specification](../experiments/classifying-nondeterministic-specification/README.md). The manual fixtures and their stock NonDex comparison runs are under [manual-perturbations](../experiments/manual-perturbations/README.md).

## New bounded source-context preparation

Use [CONTEXT-PREPARATION.md](CONTEXT-PREPARATION.md) for the standalone documentation-first flow: explicit-file javac inventory, JavaParser documentation collection, a documentation-only classification call, conditional implementation expansion and a second source-assessment call. Documentation is the default preparation stage; bundles can be cached with source integrity checks. Existing-support checks default on; reconstruction runs use `--no-check-existing-support`. These commands are separate from the legacy coordinator. The latest uncorrected [Class classification attempt](../experiments/documentation-first/RESULTS.md) passes JSON/plain-text quotation checks and proposes ordering freedom, but duplicate ideas and omitted guarantees still require review.

The [Class working milestone](../experiments/class-ordering/README.md) adds an explicit assistant-reviewed development input, one live implementation assessment and an assistant-authored standalone return hook with passing scoped contract/security controls. Use its one-command runner to replay the executable witness. `--reviewed-input` preserves the original model answer and corrections while retaining all current evidence gates. Local Qwen did not generate the patch, and it is not integrated into NonDex.

The historical Class experiment used `code_perturbation.py` for generation, a separate model review labeled Call 4, and one repair. Its commands remain available for replay. The default design now uses deterministic validation and one diagnostic-driven repair through the registry generator. [Historical Class commands](CONTEXT-PREPARATION.md#calls-3-and-4-for-the-scoped-class-experiment), [registry generation](#model-written-registry-entries).

## Documentation and perturbation review queue

Run the contract-preparation stage after an inventory:

```bash
python3.11 Agent/contracts_deep_dive.py \
  --inventory Agent/results/commons-lang/calls.jsonl \
  --java-home ../testing-tools/temurin-jdk21 \
  --output Agent/results/contracts
```

This groups all inventory entries by static owner, signature and call kind, counts uses, and extracts raw Javadoc from that JDK's `src.zip`. `api-queue.jsonl` records every group and up to five example sites. `jdk-docs.jsonl` records class and same-name method documentation; `coverage.json` records the JDK source archive hash and status counts. `pending_review` means evidence was collected, not that the API was analyzed or is perturbable. Project, third-party, unresolved, missing, synthetic and inherited members without a matching declaration remain `documentation_unavailable` and need separate investigation. Comments are not rendered Javadoc: `inheritDoc`, links, interface contracts and exact overload matching require further work.

To request a bounded, resumable set of LLM proposals from an already-running OpenAI-compatible endpoint, add for example:

```bash
--endpoint http://127.0.0.1:8080/v1/chat/completions --model local-coder --limit 10
```

Optionally use `--select 'java.util.Hashtable.keys()'` (repeatable). Each response is stored separately in `analyses/`. Evidence quotes must exactly match supplied raw documentation; malformed, unsupported or unquoted proposals are recorded as retryable errors. Matching a quote does **not** prove that a model interpreted the contract correctly or selected the right overload. All model proposals require human review and downstream validation; the model's analysis is not automatically substituted into Java code. Existing reviewed proposals are skipped; failed proposals are retried. IDs include the JDK source archive hash.

The manually reviewed references in `contracts/` cover Hashtable key ordering and Collector list mutability/order. They are not a complete catalogue. No method can guarantee enumeration of every specification-permitted behavior from documentation alone; the correct result may be insufficient evidence. The pipeline does not yet resolve exact inherited contracts, identify concrete receiver guarantees, analyze dependencies beyond JDK source, generate or validate perturbations, or perform project dataflow analysis. Do not treat the queue as a list of confirmed nondeterministic APIs or bugs.

Run `python3.11 Agent/tests/test_contracts.py` for grouping, missing evidence, invalid quotation rejection and retry behavior.

## Staged contract-review orchestrator

`orchestrator.py` implements three specialized LLM roles as separate, sequential calls to the configured model: a contract extractor, a variation analyst, and an adversarial reviewer. These are role-specific model requests orchestrated in code, not independently deployed models or autonomous processes. The orchestrator supplies the original Javadoc to each stage, checks response schemas, checks quoted evidence with whitespace normalization, requires the critic to address each proposal, and records completed stage responses on an error. Inferences from absent guarantees are explicitly marked and require review of missing inherited and overload contracts. No response is automatically considered contract-compliant, exhaustive, or ready for execution.

With the local server running, pilot the known Hashtable reference:

```bash
python3.11 Agent/orchestrator.py \
  --queue Agent/results/contracts/api-queue.jsonl \
  --output Agent/results/staged-reviews \
  --endpoint http://127.0.0.1:18080/v1/chat/completions \
  --model local-coder \
  --select 'java.util.Hashtable.keys()' --limit 1
```

This may make three model calls. Successful results are retained and skipped on rerun; errors are retried. Use `--force` to rerun a successful review. Review the JSON, including every role's response and unresolved questions, against the documentation and the manual reference before expanding to a larger batch. The pipeline does not fetch missing documents, decide the exact overload, expand inherited contracts, trace project dataflow, or produce and execute instrumentation. Run `python3.11 Agent/tests/test_orchestrator.py` for deterministic mocked-role checks.

## Overall coordinator

`pipeline.py` connects the baseline and compiler inventory in `run.py`, the JDK documentation queue, and the per-API staged contract reviewer. For a fresh project run (the baseline command must be last):

```sh
python3.11 Agent/pipeline.py \
  --project search/sources/commons-lang \
  --java-home ../testing-tools/temurin-jdk21 \
  --maven-repo ../testing-tools/maven-repository \
  --output Agent/results/full-pipeline \
  --baseline ../testing-tools/apache-maven-3.9.9/bin/mvn \
  -o -B -Dmaven.repo.local=../testing-tools/maven-repository \
  '-Dtest=StreamsTest#testOfEnumeration' test
```

Or reuse a prepared queue: `python3.11 Agent/pipeline.py --queue Agent/results/contracts/api-queue.jsonl --output Agent/results/full-pipeline --limit 3`. Compiler-observed groups route directly to per-API contract extraction, variation proposals, and adversarial review; there is no LLM inventory-listing request. Grouping avoids repeated analysis of calls to the same API. Call counts and sample sites remain in the manifest, which keeps every group, including unresolved or unavailable documentation. `--limit` caps new contract reviews and `--select` restricts them by owner/signature substring. Without a limit the program attempts all eligible groups; this may take a very long time on the local single-slot model. Successful contract reviews are reused, while errors are retried. Fresh runs rerun the baseline and inventory; use `--queue` to resume without doing so. The former `--batch-size` option has been removed. Existing `list-review/` artifacts are ignored and preserved when resuming older outputs.

Contract stages run once per owner/signature/call-kind group, not once per individual site. Their outputs are unvalidated proposals requiring human review. The manifest and list results are not findings and do not establish complete coverage, correct overload resolution, concrete runtime receiver contracts, or dataflow. A nonzero baseline is recorded by `run.py` and must be inspected; it does not automatically stop later analysis. Inspect `baseline.log`, compiler diagnostics, and all staged responses before interpreting results. Run `python3.11 Agent/tests/test_pipeline.py` for coordinator controls. The live pilot and manual assessments are in `LIVE-EVALUATION.md`.

The staged reviewer currently uses the `staged-v4` prompt and schema rules; its output directory identity includes that version. It asks for at most three alternatives and requires nonempty preserved constraints and critic reasons. These checks enforce response shape, not semantic validity. The 2026-11-19 live controls in `LIVE-EVALUATION.md` still expose missed guarantees, invented operations, and incorrect critic judgments; continue to review every proposal independently.

## Experimental isolated roles

`isolated_review.py` is a separate prototype; the overall coordinator still uses `orchestrator.py`. It requests facts from each class or same-name method passage separately, asks a second model call whether each claim is supported by its original passage, proposes alternatives using the source passages and only model-supported facts, and audits each alternative in a separate call with the original passages. The source and raw role responses are retained on completion; in the current version completed responses are also retained when a later stage errors. Run:

```sh
python3.11 Agent/isolated_review.py --queue Agent/results/contracts/api-queue.jsonl \
  --select 'java.util.Hashtable.keys()' --output Agent/results/isolated-hashtable.json --timeout 600
python3.11 Agent/tests/test_isolated_review.py
```

These are separate requests to the same model, not independently verified agents. Its entailment decisions can be wrong; `model_supported_facts` are provisional and are not manually reviewed facts. Each proposal audit still sees all supplied same-name overload passages because exact overload matching, linked and inherited contracts are unresolved. The source passages are also passed to the proposal stage, so excluded facts can still be inferred again. A successful schema and matching quote do not prove a contract interpretation. The approach needs live evaluation against the existing controls before it can replace the staged reviewer. The number of model requests grows with extracted facts and proposals and may be slow on the single-slot CPU server.

## Evidence resolution and scenario controls (experimental)

`resolve_contracts.py` builds attributed passages from a prepared queue and `jdk-docs.jsonl`. It conservatively selects a method comment only when the inventory signature and exactly one source declaration have textually matching method names and parameter types. Type spelling differences, missing documentation and ambiguous declarations remain unresolved; it does not perform generic erasure, type resolution or guess. Textual matching does not establish complete applicability. Class and selected method passages retain owner, source entry, declaration and a stable ID; the source archive digest is recorded. A small manually chosen list attaches relevant JDK class documentation as review leads, not as a complete contract closure. Links, inherited methods, package documentation, third-party dependencies, concrete receivers and dataflow remain unresolved. The existing queue and overall pipeline still use the earlier extraction; this is a separate pilot.

```sh
python3.11 Agent/resolve_contracts.py \
  --queue Agent/results/contracts/api-queue.jsonl \
  --docs Agent/results/contracts/jdk-docs.jsonl \
  --coverage Agent/results/contracts/coverage.json \
  --output Agent/results/resolved-pilot-v2.jsonl \
  --select 'java.util.Hashtable.keys()' \
  --select 'java.util.stream.Collectors.<T>toList()' \
  --select 'java.util.stream.Stream.findFirst()' \
  --select 'java.util.Arrays.<T>asList(T...)' \
  --select 'java.util.Collections.<T>singletonList(T)'
```

`evaluation/cases.json` contains manually reviewed scenario labels: candidate, invalid, or inconclusive. These are scenario-classification controls and **do not measure whether the model discovers a variation by itself**. `review_cases.py` sends one provided scenario and behavioral dimension per request. It requires evidence tied to an existing passage ID and exact quote, or an explicitly marked absence inference; unmatched methods are not sent to the model. The review has no automatic claim-entailment or implementation validation. Example:

```sh
python3.11 Agent/review_cases.py --resolved Agent/results/resolved-pilot-v2.jsonl \
  --output Agent/results/case-pilot.json \
  --select hashtable-stable-order --select tolist-ordered-shuffle --select findfirst-unordered
python3.11 Agent/evaluation/score.py --predictions Agent/results/case-pilot.json
python3.11 Agent/tests/test_resolution.py
```

The scorer reports the confusion matrix and missing cases; failed or unavailable documentation reviews are not counted as successful predictions. This small set was used in development and is not held out. The separate `evaluation/site-cases.json` records the known Hashtable site and scoped experiment with their distinct evidence statuses. No scenario result automatically becomes a call-site finding; tracing and new perturbation execution remain future work.

## Preliminary perturbation experiment

`experiment.py` runs one registered, manually scoped research fixture selected by `--proposal hashtable-keys-two-key-reversal`. Model prose and generated code are not executed. The runner checks the recorded Commons Lang revision, tracked source cleanliness, and fingerprints of the reviewed contract, fixture sources/build script, JDK modules and ASM. It creates a clean git archive of the project in a new output directory, runs the targeted test without perturbation, builds the fixture and runs its empty/singleton/membership/order/exhaustion controls, then reruns the identical test with the patch and performs a fresh unpatched recheck. Logs, commands, hashes, version, timings and the classification are stored in `result.json` and companion logs. The original project source and existing build outputs are not used as the execution directory.

```sh
python3.11 Agent/experiment.py --proposal hashtable-keys-two-key-reversal \
  --project search/sources/commons-lang \
  --java-home ../testing-tools/temurin-jdk21 \
  --maven ../testing-tools/apache-maven-3.9.9/bin/mvn \
  --maven-repo ../testing-tools/maven-repository \
  --output Agent/results/my-hashtable-experiment --timeout 900
python3.11 Agent/tests/test_experiment.py
```

Use a new empty output directory for each run. `confirmed_scoped_order_dependency` requires the baseline, post-patch unperturbed recheck and controls to pass, the pinned subject and fixture to remain unchanged, and the exact reviewed `StreamsTest.java:246` ordered assertion to fail with the expected reversed values. An unrelated test failure, missing test execution, failed control, baseline failure, changed subject or unreviewed fixture is inconclusive. A passing perturbed test is `no_failure_observed`, not proof of independence. The exact fixture is a deterministic patch to the JDK's `Hashtable.keys()` behavior, not source replacement in arbitrary call sites or a general NonDex extension. Its evidence is limited to the stable two-key plain table; eager enumeration and subclass/concurrency behavior are not generally validated. Additional API proposals need their own reviewed adapters, controls, attribution and contract evidence before this runner can investigate them.

### Run the registered experiment from the overall coordinator

The overall coordinator can invoke the Hashtable experiment **after** the matching `java.util.Hashtable.keys()` method-invocation group has a completed staged documentation review. It does so only when explicitly requested with `--experiment`; it does not generate, select, or execute a model's proposed patch. The reviewed fixture and the model review are independent evidence: a completed model review is a workflow gate, not proof that the model found the variation or that the fixture is generally valid.

For an existing documentation queue, for example:

```sh
python3.11 Agent/pipeline.py \
  --queue Agent/results/contracts/api-queue.jsonl \
  --output Agent/results/overall-with-experiment \
  --select 'java.util.Hashtable.keys()' --limit 1 \
  --experiment hashtable-keys-two-key-reversal \
  --experiment-project search/sources/commons-lang \
  --java-home ../testing-tools/temurin-jdk21 \
  --maven ../testing-tools/apache-maven-3.9.9/bin/mvn \
  --maven-repo ../testing-tools/maven-repository \
  --experiment-timeout 900
```

For a fresh project inventory, use the earlier `--project` example and add the `--experiment`, `--maven`, and `--experiment-timeout` options **before** `--baseline`; the project passed to `--project` is also the experiment subject unless `--experiment-project` is specified. Only eligible API groups selected for contract review trigger model requests (plus the optional normative passes when enabled). A previously completed matching review is reused only when its API ID, reviewer version and model match; an errored or unselected review does not open the experiment gate.

The final `manifest.json` has an `experiment` object with the adapter, relevant model-review path, fixture result path and status. `not_run_contract_review_unavailable` means there was no matching completed review; `not_run_output_exists` preserves existing experiment evidence and requires a new pipeline output directory for a new run. Other `inconclusive_*` statuses come from the fixture runner's baseline, identity, controls or attribution checks. A `confirmed_scoped_order_dependency` applies only to the known two-key plain-table fixture and assertion. Without `--experiment`, the coordinator does not run perturbations. Unregistered APIs or arbitrary model proposals cannot be executed by this adapter.

## Reliability iteration and task boundaries

[WORKFLOW.md](WORKFLOW.md) specifies the inputs, outputs, decision gates and unresolved limitations of each current task. `review_cases_isolated.py` is an experimental evidence-first scenario evaluator: quotation selection, a scenario judgment, and a blind same-model assessment are separate requests. It preserves their raw responses, validates selected quote/source IDs, and makes disagreement or absent evidence inconclusive. Same-model agreement and matching quotations are not proof. It is not yet integrated into the overall coordinator or used to authorize implementation. `Agent/tests/test_review_cases_isolated.py` covers its context and fail-closed gates.

The Hashtable experiment also snapshots the exact Surefire XML for baseline and perturbed runs and requires the patched report to be fresh and match the target test and reviewed failure. Timed-out test commands terminate their own process group and remain inconclusive. `Agent/tests/test_experiment.py` covers these report and timeout gates.

`evaluation/reliability_report.py` reports invalid scenarios labeled candidate, missing/errored cases, incorrect labels and whether a dataset is *declared* held out. For example:

```sh
python3.11 Agent/evaluation/reliability_report.py \
  --cases Agent/evaluation/cases.json --results Agent/results/iteration-baseline-merged.json
```

The `held_out` flag is dataset metadata, not proof of independent curation. Passing this scenario gate alone would not establish variation discovery, valid instrumentation or confirmed site dependencies. The development set has no held-out designation and the baseline failed; see `LIVE-EVALUATION.md` for outcomes. The optional experimental `review_cases_isolated.py --constraint-check` adds an independent same-model constraint question; it can only downgrade judgments to inconclusive and cannot approve execution.

Fresh documentation preparation records the generated `jdk-docs.jsonl` SHA-256 in `coverage.json`. The resolver verifies that hash when available and reads passage text from the documentation artifact rather than trusting queue-embedded comments. Legacy output without the hash is marked unverified, and a mismatch is rejected. This check detects artifact mismatch; it does not authenticate mutable local metadata or establish contract completeness.

The eight-iteration reliability record is in [evaluation/ITERATION-LOG.md](evaluation/ITERATION-LOG.md). The current guarded reviewer remains a separate experiment and has not passed the full development or independently curated held-out gate; it is not used to authorize perturbations. The original and clarified case files have different wording and must not be scored interchangeably. New reviewer outputs include the case-file hash, and the reliability report refuses to pass a run scored against different or unverified case text.

## Two-pass normative review

`normative_review.py` performs two model passes over the selected resolved source passages. The first extracts at most four source-quoted normative statements per chunk, identifying a proposed kind, claim, condition and scope. The second audits every statement in that chunk, separately assessing its wording and kind, and may report additional quoted omissions. A condition left blank means the model did not state one; it is not proof the requirement is unconditional. Every response, chunk offset, source ID, omission and error is recorded incrementally. Large passages are split, so a requirement spanning chunks may be missed. A completed pair of passes is **not** proof that the statements, audit or source coverage are correct. The same local model performs both passes, and exact quotes do not prove entailment.

Run one API against a resolved documentation file:

```sh
python3.11 Agent/normative_review.py \
  --resolved Agent/results/iteration-resolved-provenance.jsonl \
  --select 'java.util.Hashtable.keys()' \
  --output Agent/results/normative-example.json
python3.11 Agent/tests/test_normative_review.py
```

By default the reviewer processes all included class, matched-method and related-class passages. Add `--source-kind matched_method` for a shorter pilot; omitted passage IDs are recorded and this is **partial** documentation review. An unmatched method, failed extraction, invalid quote, incomplete audit or model error is reported as unresolved/incomplete. Reported omissions, unsupported or unclear audit verdicts, flagged source/condition issues, an extraction that flags possible additional statements, and a chunk that reaches the four-statement cap are marked `needs_manual_resolution` and block automatic handoff. Existing result files are not overwritten. Source archive provenance and unresolved linked, inherited, dependency and receiver contracts remain material limitations.

To run the two passes from the overall coordinator **before** the existing staged variation review, add:

```sh
--normative-resolved Agent/results/iteration-resolved-provenance.jsonl \
--normative-limit 1 --normative-source-kind matched_method
```

Place these options before `--baseline` if starting a fresh inventory. Without `--normative-source-kind`, all supplied passage types are processed. `normative-manifest.json` links the two-pass output for each selected group; a missing, failed or incomplete two-pass result blocks that group's later staged review. `--normative-limit` limits API groups and defaults to one. The later staged reviewer runs independently and does **not** consume or treat the audited statements as verified facts. An auditor saying `supported` is still a model judgment. The separately registered experiment remains a manually scoped fixture, not a generated implementation from these statements.

The normative reviewer includes conservative triage flags for an undefined-result passage categorized as a prohibition and for conditional wording with an empty conditions field. These flags can produce false alarms and cannot establish that unflagged statements are correct.

The scoped [helper feedback experiment](../experiments/class-ordering/README.md#helper-only-bounded-feedback-experiment)
uses `helper_feedback.py`: a frozen reviewed Class proposal, helper-only generation,
compiler/direct/instrumented controls and at most one diagnostic-driven repair.
Its interception is deterministic tooling, and passing controls still require a
separate source review. It is independent of the legacy coordinator and does not
establish general automatic contract discovery or NonDex integration.

The preferred Class synthesis control is now `helper_feedback.py --transformation-only`:
only `perturb(Method[])` is generated. Applicability, counters, interception and
validation remain deterministic. See [the transformation results](../experiments/class-ordering/QWEN-TRANSFORMATION-RESULTS.md)
for the unchanged Qwen candidate, corrected same-JVM witness and separate source
review. Known behavior primitives should normally be reused without generation.

## NonDex registry support

`NonDex/` is the project's modified NonDex, tracked directly in this repository
(version `2.2.5-registry-SNAPSHOT`; [provenance](../NonDex/LOCAL-COPY.md)). NonDex reads `nondex-registry-1` files and
composes their entries in its own Maven goal; it contains no per-API behavior. See
[NonDex/docs/registry-extensions.md](../NonDex/docs/registry-extensions.md) for its
options and entry format. The project registry is
[contracts/extensions/REGISTRY.json](contracts/extensions/REGISTRY.json). Its reviewed payload sources
and compiled JARs are under `contracts/extensions/payloads/`.

`nondex_registry.py` drives the project side, with no model calls:

```sh
python3.11 Agent/nondex_registry.py package --registry Agent/contracts/extensions/REGISTRY.json --entry ID
python3.11 Agent/nondex_registry.py compose --registry Agent/contracts/extensions/REGISTRY.json \
  --candidate ID [--candidate ID2] --output OUT/compose
python3.11 Agent/nondex_registry.py validate-class --compose OUT/compose/result.json \
  --entry class-declared-methods-reversal-v1 --output OUT/class
python3.11 Agent/nondex_registry.py validate-entry --compose OUT/compose/result.json \
  --entry hashtable-keys-reversal-v1 --output OUT/hashtable
python3.11 -m unittest Agent.tests.test_nondex_registry
```

- `package` verifies the recorded source hashes, compiles the payload against
  `java.base`, writes a deterministic JAR and records its hash in the registry.
- `compose` builds stock instrumentation with `NonDex/`, then calls NonDex's
  `ComposeMain`.
- `validate-class` reruns the v1 23-case Class suite on NonDex's output.
- `validate-entry` runs the 19-case suites in `extensions/probes/`.

Subject runs through `mvn nondex:nondex` are in
[experiments/registry-extensions](../experiments/registry-extensions/README.md).
Entries stay `"enabled": false` and are staged with `-DnondexRegistryCandidates`.

## Batched Call 1

`batched_call1.py` (prompt v16) runs Call 1 as independent extraction batches plus one proposal request. The merged result goes through the same quotation and coverage gates as `analyze_api.py`.

```sh
python3.11 Agent/batched_call1.py --documentation DOCS/bundles/ID.json --output OUT \
  --batch-size 8 --workers N --server-slots N     # N concurrent batches; start the server with PARALLEL=N
python3.11 experiments/call1-batching/run_matrix.py --output OUT   # single v13 vs batched on 1, 2, 4 slots
python3.11 -m unittest Agent.tests.test_batched_call1               # fake endpoint, real gate
```

Each run records per-request and end-to-end timings, machine load, slot and worker counts, deterministically accounted tags and merged duplicates. Results: [experiments/call1-batching](../experiments/call1-batching/README.md).

## Model-written registry entries

For the original model-written cases, start with the [review-gated extension command](../experiments/registry-generation/README.md#run-the-review-gated-pipeline). It connects documentation preparation, classification, source expansion, feasibility assessment and registry generation. The run records one request ledger and pauses for approval of the exact candidate before generation. The [unattended array command](../experiments/registry-generation/README.md#run-the-unattended-array-pipeline) uses a reviewed `String[]` permutation primitive after automated candidate selection and can exercise a pinned subject case in the same run.

`generate_registry_entry.py` has the local model write a registry entry's alternate
behavior for an API that stock NonDex does not cover. The model receives the
original documentation, the Call 1 facts and one selected alternative. It returns only:
- the payload source, with a fixed class and `public static R perturb(R original)` signature;
- guard predicates chosen from NonDex's fixed vocabulary.

Deterministic tooling owns everything else:
- the target's exact descriptor, invocation kind and return count, read from JDK bytecode;
- the stock-overlap check, hook template and seeded choice;
- the gates: JSON shape, guard applicability, and a source policy rejecting randomness, clocks, IO, reflection, threads, NonDex internals and recursive target calls;
- compilation, packaging, NonDex composition and the target's control suite.

One repair request is allowed, built from actionable gate, compiler, composition or control
diagnostics. Hand-written payloads for the same API are never sent.

```sh
python3.11 Agent/generate_registry_entry.py run \
  --target 'java/util/Hashtable.keys()Ljava/util/Enumeration;' \
  --documentation DOCS/bundles/ID.json --classification CALL1/result.json \
  --entry-id hashtable-keys-generated-v1 --output OUT
python3.11 Agent/generate_registry_entry.py admit --result OUT/result.json --evidence EVIDENCE_DIR
python3.11 -m unittest Agent.tests.test_generate_registry_entry   # fake endpoint, real controls
```

`--reviewed` marks an explicitly reviewed classification instead of raw Call 1
output. `admit` copies a passing entry into `REGISTRY.json`, still disabled,
with state `generated_controls_passed_requires_review`. Control suites are keyed by
target in `nondex_registry.TARGET_SUITES`. Model-written behavior families without
a generic probe still need a contract-level control suite for a new target. The
reviewed static zero-argument `String[]` family uses the reusable
`extensions/probes/StringArrayReturnProbe.java` and requires no per-API probe.
Results: [experiments/registry-generation](../experiments/registry-generation/README.md).

## External registry planner and composer (v1, pinned NonDex)

This earlier route uses the pinned stock NonDex `f1f407c` JARs, verified by hash
(`extension_registry.PINNED_STOCK_SHA256`). They are kept outside `NonDex/` in
`../testing-tools/nondex-stock-f1f407c/` (`PROJECT_STOCK_NONDEX_JARS`); pass `--instrumenter`
and `--runtime` elsewhere. Its tests skip when those JARs are absent.


`extension_registry.py` stages the reviewed Class transformation with unchanged
NonDex. It makes no model calls and writes fresh output directories. Run from
the repository root, choosing an unused output root:

```sh
python3.11 Agent/extension_registry.py plan \
  --registry Agent/contracts/extensions/CLASS-ORDERING.example.json \
  --candidate class-declared-methods-reversal-v1 \
  --output experiments/class-ordering/build/registry-demo/plan
python3.11 Agent/extension_registry.py build \
  --plan experiments/class-ordering/build/registry-demo/plan/result.json \
  --output experiments/class-ordering/build/registry-demo/build
python3.11 Agent/extension_registry.py validate \
  --build experiments/class-ordering/build/registry-demo/build/result.json \
  --output experiments/class-ordering/build/registry-demo/validation
python3.11 -m unittest Agent.tests.test_extension_registry -v
```

The planner accepts `--java-home`, `--instrumenter`, `--runtime` and `--asm-dir`.
Defaults use this workspace's pinned Temurin 11.0.33+10, unchanged NonDex
2.2.5-SNAPSHOT instrumentation/common JARs, and local ASM 9.9 modules
(`asm`, `asm-tree`, `asm-util`, `asm-analysis`). Nothing is downloaded. Other
workspaces must supply equivalent paths; registry JDK/source hashes must match.
The first receiver-name guard requires `java.lang.Class`; methods must be
concrete instance methods with no arguments and one reference-array return.

The build emits `augmented.jar`, generated deterministic adapter source,
unchanged copied transformation source, a class manifest and result receipt.
It rejects stale hashes, wrong descriptors/counts, unreviewed evidence and
implicit stock overlap. `validate` launches isolated Java fixture processes
with the augmented artifact plus unchanged runtime in one module patch and
records their exact commands, logs and NonDex reports. It currently validates
only Class.getDeclaredMethods, not arbitrary subjects or the stock Maven goal.
See [the report](../experiments/class-ordering/REGISTRY-RESULTS.md) for provenance,
checks and remaining work. An explicit staged candidate is not production admission.
