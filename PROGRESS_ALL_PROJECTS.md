# Progress across all 24 projects

Last updated: December 9, 2026.

<!-- BEGIN LIVE CALLER CAMPAIGN -->
## Live local model campaign

Latest saved model batch: S03 `java.util.Arrays.copyOf(java.lang.Object[],int)` at 2026-12-10 02:30:41 UTC (`implementation_candidate`). The table counts completed selectors, which may span multiple batches.

Updated 2026-12-10 03:05 UTC. Runner **stopped**. Model health **ok**.

Of **20,706** inventory entries, **143** have previous source/contract dispositions and **3,638** more have completed first-pass model screening. **317** are still awaiting a successful first pass. This includes deferred entries. **16,608** non-JDK entries (project, library and test-framework APIs NonDex cannot perturb) were set aside without model screening.

| Project | First pass complete | Out of scope | Deferred | Selectors flagged | Assessment records |
| --- | ---: | ---: | ---: | ---: | ---: |
| [P02](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P02.json) | 105/105 | 0 | 0 | 10 | 12 |
| [P03](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P03.json) | 527/2,783 | 2,252 | 4 | 40 | 12 |
| [P04](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P04.json) | 179/821 | 629 | 13 | 21 | 35 |
| [P05](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P05.json) | 13/107 | 94 | 0 | 2 | 2 |
| [P06](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P06.json) | 50/225 | 171 | 4 | 8 | 10 |
| [P07](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07.json) | 408/2,888 | 2,407 | 73 | 113 | 158 |
| [P08](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08.json) | 91/732 | 623 | 18 | 40 | 70 |
| [P09](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P09.json) | 53/136 | 80 | 3 | 11 | 11 |
| [P10](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10.json) | 145/1,257 | 1,071 | 41 | 50 | 108 |
| [P11](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P11.json) | 42/158 | 111 | 5 | 13 | 18 |
| [P12](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P12.json) | 50/541 | 484 | 7 | 8 | 8 |
| [P13](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P13.json) | 139/534 | 382 | 13 | 32 | 35 |
| [P14](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14.json) | 267/3,165 | 2,834 | 64 | 113 | 351 |
| [P15](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P15.json) | 89/319 | 211 | 19 | 30 | 32 |
| [P16](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P16.json) | 244/1,006 | 743 | 19 | 48 | 69 |
| [P17](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P17.json) | 13/129 | 116 | 0 | 0 | 0 |
| [P18](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P18.json) | 111/404 | 283 | 10 | 15 | 21 |
| [P19](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P19.json) | 8/35 | 27 | 0 | 2 | 2 |
| [P20](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P20.json) | 117/585 | 458 | 10 | 16 | 16 |
| [P21](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P21.json) | 57/81 | 21 | 3 | 5 | 5 |
| [S01](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/S01.json) | 373/2,071 | 1,692 | 6 | 128 | 288 |
| [S02](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/S02.json) | 249/619 | 369 | 1 | 96 | 118 |
| [S03](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/S03.json) | 308/1,862 | 1,550 | 4 | 92 | 226 |

Recorded model review requests: 524. Assessment validation errors: 82. Completed experiment records pending attribution: 0. Blocked experiment records: 35. These are raw receipt counts and may include cases with a separate manual disposition.

Verified results are recorded below with their evidence. Model decisions and execution records awaiting attribution do not change the confirmed failure count.

[Live runner log](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/live-campaign.log).
<!-- END LIVE CALLER CAMPAIGN -->

## Goal and review rule

Screen every pinned project/API selector through the local LLM pipeline using
the applicable versioned contract and bounded caller context. Expand the API
implementation only after the model identifies a concrete, source-anchored
caller assumption and the guarantee it needs. The pipeline owns tracing,
contract comparison, and justified NonDex experiments. The coding assistant
handles an individual selector only when the pipeline records a focused manual
review request. Model screening, manual dispositions, and controlled test
findings are separate measures. See the [campaign rules](AGENTS.md#api-review-campaign).

## Scope

The test API lookup contains **20,706 project/API pairs** across **24 projects**. The canonical per-project tables and call-site receipts are in:

- `Agent/results/exhaustive-api-inventory-20261201/test-api-lookups/INDEX.csv`
- `Agent/results/exhaustive-api-inventory-20261201/test-api-lookups/<project>.csv`
- `Agent/results/exhaustive-api-inventory-20261201/test-api-lookups/<project>.sites.jsonl`

The durable human-review checklists are in `search/manual-review-20261208/`: one CSV per project plus `INDEX.csv`. Each of the 20,706 rows tracks documentation, caller assumption, contract comparison, legal perturbation, NonDex result, finding and evidence. At this update, **143 rows have recorded source/contract review dispositions and 20,563 lack one**. P01 has 120/120 and P02 has 10/115. These counts reflect the earlier review process and do not measure coverage of the new model screening stage. The CSV column named `human_reviewed` counts coding-assistant review dispositions; it does not certify independent human adjudication. Model classifications do not change that state. The earlier referenced generated `Agent/results/.../checklists-20261208/` directory is absent in this checkout and is not the current tracker.

## Current execution environment

The local Qwen3-Coder-30B-A3B-Instruct Q4_K_M server is running at `http://127.0.0.1:18080` on `c302-001.ls6.tacc.utexas.edu`. It uses CUDA device 0, an NVIDIA A100 40 GB. Health returned `{"status":"ok"}`, a completion returned `GPU-ACCESS-OK`, and `nvidia-smi` showed about 19 GB in use. Start command used:

```sh
CUDA_VISIBLE_DEVICES=0 LLAMA_LOADER_LIBRARY_PATH="/opt/apps/cuda/12.8/lib64:/opt/apps/gcc/9.4.0/lib64:$PWD/local-llm/build-cuda/bin" BUILD_DIR=build-cuda GPU_LAYERS=99 PORT=18080 local-llm/serve.sh
```

Check with `curl -fsS http://127.0.0.1:18080/health` and `nvidia-smi --query-gpu=index,name,memory.used --format=csv`. The pinned JDK under `testing-tools/source-context-comparison/jdk-11.0.33+10` has setgid permissions that prevent Java child processes loading `libjli.so` in some contexts. A writable copy may be needed for test execution. Earlier successful copies lived in `/tmp`, so recreate them if this allocation changes.

## Documentation recovery and screening

`search/recover_project_api_docs.py` traversed the 24 pinned checkouts and extracted **3,239** exact textual method/Javadoc matches from project source. The output and source hashes are under `Agent/results/exhaustive-api-inventory-20261201/project-source-docs-20261208/`. Its screen is in `screen/`. At the last complete summary, 3,239 records were queued, 2,863 received no-variation suggestions, 64 were marked insufficient evidence, 13 were candidates, and 46 batches returned model errors. Candidate and no-variation responses require source and contract review.

VRaptor P10 also had 22 Servlet API method contracts recovered from the declared `org.mortbay.jetty:servlet-api:3.0.20100224` source archive. The source archive was downloaded and parsed under `dependency-docs-20261208/`. All 22 screened with no-variation suggestions. This does not resolve every non-JDK dependency or inherited contract.

A retry of the 46 malformed screen batches was started at `project-source-docs-20261208/retries-c302-final/`. Inspect its `summary.json` after the process completes. Resume only the rows still marked `model_error`, preserving original receipts. The command is:

```sh
python3.11 search/retry_api_screen_errors.py \
  --input Agent/results/exhaustive-api-inventory-20261201/project-source-docs-20261208/screen \
  --output Agent/results/exhaustive-api-inventory-20261201/project-source-docs-20261208/retries-<allocation> \
  --endpoint http://127.0.0.1:18080 --model local-coder
```

## Manual reviewer pass (December 8, 2026)

I manually reviewed all 13 model-labeled `candidate` leads in the 3,239-group project-source screen against the pinned implementation and project test call sites. The detailed dispositions and evidence pointers are in [search/MANUAL-REVIEW-20261208.md](search/MANUAL-REVIEW-20261208.md).

Result: **0 newly confirmed legal perturbations and 0 new flaky failures** from this manual pass. All 13 labels were false positives for this purpose (Javadoc typo, explicit behavior/configuration, or conflated overloads). The Jackson Core `JsonRecyclerPools.newBoundedPool(int)` conflict resolves to a copy/paste `@return` typo: `BoundedPool.construct(size)` allocates a new pool, while `sharedBoundedPool()` returns the static shared instance; tests exercise them separately. These 13 are only model leads. The pass does not complete the 20,706 project/API inventory and does not validate the 3,239 model “no variation” labels.

The reviewer initially stopped after those candidate leads, which did not meet the requested scope. To make the full workload explicit and resumable, `search/build_manual_review_checklists.py` now materializes all 20,706 lookup rows into the tracked per-project CSVs. `INDEX.csv` records reviewed/remaining counts by project. This starts at 13/20,706; the next work is to review the remaining rows systematically, starting with P01, rather than treating model `no_variation_found` as a human decision.

## Perturbation and subject test comparisons

The registry comparison runner is `experiments/registry-extensions/run_subjects.py`. It performs baseline, stock NonDex, candidate-only, combined and plain recheck stages. Existing cases cover a small number of targets, so new project/API pairs need a runner case or equivalent carefully recorded commands and evidence.

Completed during this campaign:

- **Commons Collections S01, Hashtable.keys()**. Four focused tests passed baseline and recheck. Stock, candidate-only and combined runs each covered three seeds with zero failures. The alternate was selected in two candidate-only forks and one combined fork. Receipt: `Agent/results/exhaustive-api-inventory-20261201/test-api-campaign-a100-3653555/S01-hashtable-subject-provider/result.json`.
- **Jackson Core S03, Collectors.toList()**. Three tests passed baseline, stock, candidate-only, combined and recheck. The mutability candidate activated in all candidate forks, with zero failures. Receipt: `Agent/results/exhaustive-api-inventory-20261201/test-api-campaign-a100-3653555/jackson-restored-runtime/result.json`.
- **VRaptor P10, Hashtable.keys()**. The seven-test baseline passed after adapting the temporary test copy to Java 8 settings and excluding the previously documented unrelated ambiguous JMock test source. NonDex failed because Surefire provider `surefire-junit47:3.2.5` was missing. A provider download was started into the campaign Maven cache. Resume by checking `vraptor-provider-bootstrap.log`, then rerun the case using the same disposable JDK and cache. Receipt directory: `.../test-api-campaign-a100-3653555/vraptor-restored-runtime/`.

Do not call a baseline or tooling error a flaky failure. Report failure counts by distinct affected test and execution count.

## Prior confirmed examples in this cohort

These precede the current project-wide campaign and remain separate evidence:

- Commons Lang historical revision, `Locale.getAvailableLocales()` ordering caused one unchanged test to fail 6/20 candidate executions versus 0/20 stock.
- Commons Lang, `Hashtable.keys()` ordering caused one unchanged test to fail 12/20 candidate executions versus 0/20 stock.
- Commons IO, `Files.list(Path)` ordering caused one unchanged test to fail 3/10 candidate executions versus 0/10 stock.
- Commons IO, `Collectors.toList()` mutability caused 69/190 isolated candidate errors versus 0/190 stock executions.

These are scoped findings with receipts already documented in `HANDOFF.md` and the linked experiment reports. They do not establish a total for all 24 projects.

## Model-led campaign

The caller-aware screen started at P02's first pending selector,
`YamlConfig.<init>()`. It uses pinned Git blobs, versioned Javadoc and the
inventory call sites. An additional source lookup recovered declarations or
documentation records for 99 of P02's 105 pending selectors. A declaration
without method Javadoc stays marked as partial evidence. Individual
source/contract review dispositions remain unchanged by model output.

Requests, responses, documentation provenance and project summaries are under
`Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/`.
The runner assesses validated candidates after each project screen. An initial
mixed-file prompt missed the exact-output assertion in YamlBeans GenericTest.
Grouping excerpts by caller file corrected that miss on replay. The model
then cited GenericTest.java:51 and identified its serialized output ordering
requirement. Both prompt receipts were preserved.

### Workflow for the report

1. Build a selector inventory from attributed Java calls in pinned subject
   checkouts. Join each project/API pair to its versioned contract and bounded
   caller excerpts. Record missing contracts and unresolved dispatch.
2. Send those inputs to the local model on the A100. A candidate must name
   the behavior a caller relies on and cite the exact source line that shows
   the dependency. Check that the quote appears in the pinned source.
3. Expand the implementation for validated candidates. The local model traces
   the behavior and proposes a variation that preserves the applicable
   contract. Check the contract citation and match the project, revision,
   selector, behavior, and test to a registered execution route. Send
   unresolved cases to focused manual review.
4. Run the unchanged subject with plain controls and seeded NonDex runs.
   Stock routes isolate the relevant stock behavior. Registry routes compare
   stock, extension only, and combined runs. Verify fresh test results,
   actual perturbation activation, and a plain recheck. Record proposals,
   observed failures, and tooling errors separately.

GPT coordinates inputs, validates receipts, and handles escalations. The
local model performs the per-selector inference. For the paused P02
checkpoint, 119 saved local screening responses report **295,935 local
tokens** (277,755 input and 18,180 output) across 86 selectors. Ten selectors
had a candidate in at least one excerpt batch. The isolated YamlBeans
validation used **8,624 local tokens** across its screening and assessment
requests, excluding earlier attempts. These figures come from the local
responses' usage fields. Offloading saves GPT inference on the routine API
checks. Total token savings remain unmeasured because the same inventory
sample has yet to be run through a GPT-only comparison.

### Report checkpoint

The inventory run is paused by request at 86 of 105 pending P02 selectors.
There are 143 recorded source/contract dispositions across 20,706 inventory
entries. The pilot routes cover YamlBeans map traversal and two pinned
Hashtable subject cases. The automated YamlBeans pilot reproduced the known
ordering failure in two of three active stock NonDex forks. Plain and
shuffling-disabled controls passed. In Commons Collections, the existing
Hashtable registry alternate activated and all four selected tests passed
per fork. The fresh Hashtable generation trial stopped at the contract-coverage
gate before emitting a payload. These comparisons establish a working handoff
for registered cases. Campaign-wide detection accuracy and recall remain
unmeasured. [Current handoff](HANDOFF.md#exhaustive-review-checkpoint--december-9-2026).

The compact first-pass runner resumed at P02's 87th pending selector after
preserving 86 saved decisions. It reuses overlapping caller lines and retains
full provenance in receipts. Tokenizing the same focused GenericTest input
measured 1,260 tokens for the older prompt and 630 for the compact prompt.
The accepted replay cites the writer call and identifies the exact serialized
output requirement. This comparison measures one request. The registered
NonDex routes are enabled for validated experiment proposals.

P02 finished first-pass screening for all 105 pending selectors. Its saved
implementation assessments include four response-validation errors. The
campaign continued into P03 (Joda-Time). Four ownerless selector groups at the
start of P03 are recorded as unresolved inventory entries, preserving the sites
without spending model tokens on ambiguous API names. The resumed runner reuses
successful P03 decisions and continues through the remaining projects. Deferred
inventory groups and validation errors remain open.

Focused review resolved the four P02 assessment errors and the unregistered
auto-anchor proposal. The exact-text writer case already has a controlled
stock reproduction. The other raised variations lack a legal alternate for
the cited caller. These decisions leave the original model receipts intact.
[P02 follow-up](search/manual-review-20261208/P02-REVIEW.md#campaign-assessment-follow-up).

### December 9 P03 caller screen blocker

The 16:37 UTC wake identified one `screen_error` for P03 Joda-Time's
`junit.framework.Assert.assertEquals(long,long)`, batch `46ad0fd086ca6e81c406`.
The model quoted the assertion at `TestDateTimeZone.java:206–207`. Both
lines match pinned Joda-Time revision `0700250167244fa2883162d44dedb64aa75b4c6f`
after trimming indentation. The validator previously searched only the start
line, which rejected the quote. [Wake evidence](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T163736874722Z/events.json) ·
[Original batch](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P03/46ad0fd086ca6e81c406/result.json).

The caller screen now accepts exact, contiguous quotes across supplied lines
from the cited file and start line, allowing leading and trailing whitespace
to differ. The updated prompt explains the same rule. Offline replay passed
against the pinned Git blob, and all 12 validator checks passed, including
rejection of missing lines, altered text, and wrong locations. The four original
batch files retained their hashes. [Validator](search/screen_caller_assumptions.py) ·
[Replay and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T163736874722Z/anchor-replay.json).

The campaign log continued advancing after the wake. The existing runner
still has the old validator loaded, so its deferred batch remains pending
for the next normal resume. The pinned P03 POM specifies `junit:junit:3.8.2`.
The saved batch has no applicable contract passages, and the local source
archive available to the documentation collector is JUnit 4.8.2 for P02.
Supply version-matched documentation when retrying the batch. The replay
only validates the model's caller anchor. There was no implementation trace,
controlled test execution, or verified flaky failure from this wake.

### December 9 P03 caller screen wake at 16:42 UTC

The monitor reported two deferred P03 batches with the same anchor validation
error. The saved quotes cover `TestUnsupportedDateTimeField.java:141–142`
for `junit.framework.Assert.assertNull(java.lang.Object)` (batch
`f6cf03b894d574092e94`) and `TestParseISO.java:324–326` for
`junit.framework.Assert.assertTrue(java.lang.String,boolean)` (batch
`8cf292632da473dc2aa3`). Both replies pass offline replay with the multiline
validator from the earlier wake. Every supplied caller line matched Git at
P03 revision `0700250167244fa2883162d44dedb64aa75b4c6f`. All six altered-anchor
checks failed as expected, and the eight original batch files retained their
SHA-256 hashes. [Wake evidence](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T164237565053Z/events.json) ·
[Replay, hashes and retry keys](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T164237565053Z/anchor-replay.json).

Both saved inputs lacked contract text. The pinned POM declares JUnit 3.8.2
for tests. The next normal resume will load the two overloads' release Javadoc
from the campaign's revision-scoped supplemental input. Offline requests
included the new passages and pinned callers. The assessment stage now records
a missing-contract input error before source expansion. [JUnit 3.8.2 release Javadoc](https://www.cs.rice.edu/~javaplt/javadoc/junit3.8.2/junit/framework/Assert.html) ·
[Supplemental input](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P03.jsonl) ·
[Campaign code](search/screen_caller_assumptions.py).

The existing monitor reported the runner advancing after the wake. Both
selectors still have a deferred batch in the live checkpoint and await fresh
local-model screening on a normal resume. This wake covered the two input
errors. No deep implementation review or controlled subject run was performed,
and no flaky failure was verified.

### December 9 P03 caller screen wake at 16:47 UTC

The wake identified one `screen_error` for Joda-Time P03's
`junit.framework.Assert.fail()`, batch `7caa0d2103a7bd9663db`. The model cited
`TestDateTime_Properties.java:1071`, the `fail()` call, but its quote begins on
line 1070. All supplied caller lines matched the pinned Git blob. Offline replay
rejected the submitted location and matched the quote at line 1070. The
required guarantee in the response concerns the neighboring `compareTo` call.
The batch still lacks a validated caller assumption for `Assert.fail()`.
[Wake evidence](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T164738313627Z/events.json) ·
[Replay and original receipt hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T164738313627Z/anchor-replay.json).

The screen prompt now asks for the guarantee of the selected API and the line
where the quote begins. The original input lacked contract text, so the
revision-scoped supplemental input now includes the exact no-argument
`fail()` Javadoc from the JUnit 3.8.2 release pinned by P03. Offline preflight
confirmed that the new request includes that passage and the same caller
context. The original batch files retained their SHA-256 hashes.
[Screen prompt](search/screen_caller_assumptions.py) ·
[Supplemental input](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P03.jsonl) ·
[JUnit 3.8.2 release Javadoc](https://www.cs.rice.edu/~javaplt/javadoc/junit3.8.2/junit/framework/Assert.html#fail()).

The existing runner continued advancing. This batch remains deferred in its
checkpoint and will receive fresh local-model screening on the next normal
resume. This wake produced no implementation assessment, controlled subject
run, or verified flaky failure.

### December 9 P03 caller screen wake at 17:03 UTC

The monitor reported one `screen_error` for Joda-Time P03's
`org.joda.time.DateTime.minusDays(int)`, batch `028ef0e998dffd5c8f25`.
The saved local-model quote starts at `TestDateTimeZoneCutover.java:162`
and includes the assertion on line 163. Offline replay matched the quote and
all supplied caller lines to revision `0700250167244fa2883162d44dedb64aa75b4c6f`.
The updated multiline validator accepted the saved anchor and rejected four
altered anchors. The request already contained the pinned method Javadoc,
including the daylight-saving cutover adjustment cited in the model reply.
[Wake event](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T170310858925Z/events.json) ·
[Replay, retry key and receipt hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T170310858925Z/anchor-replay.json).

The retry code now reuses completed batches whose pinned inputs match when a
sibling batch is deferred. Offline preflight rebuilt both inputs from the
inventory, generated one retry request for the failed batch under a new key,
and reused successful batch `844d65f15611855dc211`. Changing its revision or
contract triggered a fresh request in preflight. All eight original receipt
files retained their SHA-256 hashes. [Campaign code](search/screen_caller_assumptions.py).

The live receipts advanced after the wake. The failed batch remains deferred
for fresh local-model screening on the next normal resume. The wake was a
model-response validation error. There was no manual-review request, deep
implementation trace, controlled subject test, or verified flaky failure.

### December 9 assessment rule: missing guarantees are findings

P02's `YamlWriterTest.checkWriterOutput` assessment returned
`no_legal_variation` because no contract mandated the asserted output. That
reasoning is inverted: an unguaranteed behavior the caller depends on is the
target of the campaign. The verdict was not traced through `YamlWriter`; the
excerpt held only the test helper. Its inputs are plain strings, so the
outcome may still be correct, but the reasoning could dismiss real cases.

The assessment prompt now forbids dismissing a candidate because the contract
is silent or the assertion is test-specific. `no_legal_variation` must carry a
`basis`: either a contract passage ID with an exact quote that guarantees the
needed behavior, or implementation lines from the supplied excerpt plus an
empty list of unspecified behaviors on the asserted path. A path entering
omitted code goes to `manual_review`. The validator rejects a missing or
unknown basis, a quote absent from the cited passage, lines outside the
excerpt, and a nonempty dependency list. Receipts move to `assessment-v3*`,
so the 7 saved P02 `no_legal_variation` replies, none of which has a basis,
will be reassessed on the next resume; the v2 receipts stay untouched.
Offline checks against saved P02 inputs passed 10/10.
[Validator](search/screen_caller_assumptions.py) ·
[Checks](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/assessment-basis-check/output.txt).

Limits: the validator cannot confirm that cited lines cover the whole path, so
the checkWriterOutput gap (trace stops at the test helper) is prompt-enforced
only. The local model was unreachable from the login node, so no new model
reply was produced. The running campaign process keeps the old prompt until it
is restarted.

### December 9 P03 caller screen wake at 17:08 UTC

Two P03 Joda-Time batches were deferred with `Candidate anchor does not match
pinned source`. The saved `DateTime.withMonthOfYear(int)` reply quoted the
calls and assertions at `TestLenientChronology.java:64–67` (batch
`af46ed1a4c054e3cfe4f`). The `DateTimeField.getLeapAmount(long)` reply quoted
the two assignments at `MainTest.java:266–267` (batch `8e11b9bad0761a0ed765`).
The latter quote stops before the comparison call on line 268, and its stated
guarantee does not explain the property that comparison relies on. The retry
prompt now asks for a specific property and an exact source quote that includes
the assertion, comparison, or other use when it shows the dependency.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T170811764382Z/events.json) ·
[Caller screen](search/screen_caller_assumptions.py).

Both quotes match contiguous lines at pinned revision
`0700250167244fa2883162d44dedb64aa75b4c6f` and pass the multiline validator
already on disk. Six altered-anchor checks failed as expected. Both requests
already contain matching pinned method Javadoc. Offline preflight built one
fresh retry request per deferred batch, reused each successful sibling, and
verified the hashes of all 16 original receipt files.
[Replay, retry keys and receipt hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T170811764382Z/anchor-replay.json).

The existing runner advanced after the wake. Both batches remain deferred
for fresh local-model screening on the next normal resume. The offline replay
checked the quotes and retry inputs. This wake contained no manual-review
request and produced no implementation assessment, controlled subject test,
or verified flaky failure.

### December 9 campaign scope and ordering

The caller screen now sends only JDK APIs to the local model. NonDex and its
registry extensions perturb JDK behavior, so a flag on a project method or a
JUnit assertion cannot lead to a NonDex experiment. Of P03's first 43 flags,
21 were Joda-Time methods and 14 were JUnit assertions. An owner counts as JDK
when its source is in the pinned JDK 11 `src.zip` and not in the project's
tracked sources. Unscreened project, library and test-framework selectors are
recorded as `out_of_scope` with no model call; `--include-non-jdk` screens them
later. Saved decisions are kept. Across the 20,563 unreviewed rows this keeps
3,474 JDK selectors and sets aside 16,205 project, 313 library and 520
test-framework selectors; 51 remain unresolved.
[Per-project counts](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/scope-priority-check/scope-by-project.txt).

Each project now screens JDK selectors by behavior family: iteration order (89
selectors), returned-collection mutability (70), default environment such as
locale, time zone, charset and time (370), then the other 2,945. With
`--follow-with-assessment`, a newly flagged selector is assessed at once
instead of after the whole project. Saved assessments are reused without
reading source again. The monitor reports out-of-scope rows separately from
first-pass screening.

Trade-off: a project API can reach unspecified JDK behavior internally.
P02's `YamlWriter.write`, the campaign's only real hit, is a project method that
traverses a `HashMap`. Such cases now depend on stock NonDex runs or a later
`--include-non-jdk` pass. Offline checks: a P19 dry run with no model recorded
27 out-of-scope rows and screened its 8 JDK selectors first; a scratch copy of
P02's 12 candidates exercised fresh and reused assessments without touching the
live receipts. The running runner and monitor keep the old code until restarted.

Restart, 17:21–17:24 UTC: the runner and monitor run on `c305-003` (job
3659082), not `c302-001`. Both were restarted there with their original
arguments; a second runner restart made assessment skip non-JDK candidates
too. P03 set aside 2,622 non-JDK rows; all 157 of its JDK selectors had
already been screened. The first v3 assessments of P03 JDK flags gave 6
`no_legal_variation`, 3 `manual_review`, 1 `ready_for_experiment`
(`Date.toString()`, blocked for lack of a registered route) and 1 citation
error. Two accepted `contract_guarantee` bases quote real but irrelevant text
(a `listFiles` null-return clause; a class summary), so the validator checks
quotes exist but not that they cover the needed guarantee. The runner starts
at P03, so P02's candidates have not been reassessed under v3.

P02 reassessment under v3 (all 12 candidates, `--assess --include-non-jdk`;
log `P02-reassess-v3.log`; v2 summary kept as `P02.assessments.v2-summary.json`):
4 `no_legal_variation`, 3 `manual_review`, 5 `assessment_error`, 0 ready for
experiment. Of the 7 earlier `no_legal_variation` verdicts, 4 now justify the
verdict with a basis, 2 became manual-review questions about code the excerpt
omits, and `checkWriterOutput` was rejected: the model listed "HashMap entry
traversal order in YamlWriter" as an unspecified dependency yet still chose
`no_legal_variation`. The rule check caught the contradiction; the model did
not choose `manual_review` itself. `setAutoAnchor` moved from
`ready_for_experiment` to a cited guarantee, matching the earlier manual
disposition.

17:39 UTC: the assessment prompt now has the model list
`unspecified_dependencies` before choosing. A nonempty list requires
`manual_review` (or `ready_for_experiment` with a cited open clause). If a
reply still pairs `no_legal_variation` with a listed dependency, the runner asks
once more with the contradiction stated (`assessment-v3-reconsider-*` receipts)
and, if it persists, records `manual_review` with `converted_by_validator`.
A stand-in model exercised both paths. On the live model, P02's
`checkWriterOutput` now chooses `manual_review` on the first reply, asking for
YamlWriter's implementation; `YamlWriter.write` and `setConstructorParameters`
also moved from errors to `manual_review`. The runner restarted at P04.

The blocker monitor's Codex sessions have failed on a usage limit since
17:08 UTC, and the monitor dropped each failed batch. It now requeues the
batch and waits 30 minutes before retrying. The 41 incidents from five failed
sessions were restored to the queue, which resumes at 20:30 UTC, after the
reported reset. Four `ready_for_experiment` proposals (`Date.toString()`,
`String.split`, `Path.toRealPath`, `Paths.get`) are blocked for lack of a
registered NonDex route; no new controlled run has executed.

17:50 UTC: `ready_for_experiment` proposals now go to a durable queue,
`experiment-queue.jsonl` with a readable `EXPERIMENT-QUEUE.md`, in the campaign
output directory. The monitor syncs it every tick and no longer sends
`execution_blocked` items to Codex; four such items were removed from the
review backlog. `search/experiment_queue.py` lists entries, records an
approve/reject decision with a note, and runs approved entries through the
registered `campaign_nondex` routes, marking unrouted ones `needs_route`. The
queue holds 4 entries pending triage (`Date.toString()`, `String.split`,
`Path.toRealPath`, `Paths.get`); none has a registered route. Sync, decide and
the `needs_route` path were tested on a scratch copy; the routed execution
path reuses the runner's `execute` call and has not run from the queue.

18:00 UTC queue triage (assistant, recorded in `experiment-queue.jsonl`):
`String.split` rejected (result order is specified); both `Path`/`Paths`
proposals rejected (`Path.toUri` guarantees the directory trailing slash).
Separate unqueued lead: `ConfigUtilsTest.java:76` hard-codes `file:///tmp/`,
while `Path.toUri` leaves the authority component implementation dependent.
`Date.toString()` (P03-bfffd31459) approved: `TestLocalDateTime_Basics`
asserts `GMT+02:00`, and the contract specifies `zzz` only as "the time zone".
Its route is `experiments/campaign-queue/P03-date-tostring/`: disabled registry
entry `date-tostring-offset-format-v1` (writes a custom offset as `GMT+0200`;
packaged, not yet composed or run), direct payload controls, and
`run_experiment.py` (plain, disabled, stock, isolated and combined at three
seeds, plain recheck). GPU job 3659082 reached its 3-hour limit at about
17:55 UTC with the runner in P07, so the runner, monitor and model stopped.
The experiment ran as described below (`run.sbatch`, CPU development queue).

### December 9 caller campaign blocker wake at 20:30 UTC

The wake listed 12 incidents across P03 Joda-Time and P04 Oryx. The shared
monitor and runner logs continued advancing on idev job 3659495 and showed
screening in P12. The local process namespace could not inspect the remote
runner PID, and Slurm socket access was unavailable in the Codex sandbox.
No runner or model server was started. Offline preflight matched every
saved caller excerpt in the wake against its pinned Git revision and
recorded the receipt hashes visible at triage time.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T203017983773Z/events.json) ·
[Offline preflight and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T203017983773Z/triage-preflight.json).

| Wake item | Triage disposition |
| --- | --- |
| P03 `DateTime.withMonthOfYear(int)` (`af46ed1a4c054e3cfe4f`) and `DateTimeField.getLeapAmount(long)` (`8e11b9bad0761a0ed765`) | The current validator matches both saved multiline quotes. The active checkpoint places both project methods out of scope. The leap-amount quote ends before the comparison on line 268 and still lacks a concrete required comparison property. |
| P03 `Calendar.getTime()` (`c8250a9623bf930cb02d`) | Still an assessment error. The model omitted punctuation from the quoted passage, and the general timestamp guarantee does not establish the specific equality with Joda-Time `LocalDate.toDate()`. The next assessment request includes the bounded caller excerpt as well as the anchor and asks for an exact substring and applicable guarantee. No selector-level implementation review was opened. |
| P03 `GregorianCalendar.getTimeZone()` (`bb5f02cb83d23a8f783c`) | The zero-argument constructor uses the default time zone. This test sets both defaults to London and Joda-Time's conversion passes the calendar an explicit zone. The saved manual disposition documents that path. |
| P03 `System.setSecurityManager(SecurityManager)` (`1c0bc47f32d11e7ef1e7`, `3e5674e8561bcf21590d`) | JDK 11 checks permission to replace an already installed manager. The test policy permits that permission and denies `JodaTimePermission`, which the subsequent converter operations check. The setter is test setup. The recovered overload contract and the two saved manual dispositions record the distinction. |
| P04 `Map.values()` (`803836721175555af168`) | The live receipt now has the local model's `no_deep_dive` decision. The wake's screen error was superseded before this triage. |
| P04 `Map.keySet()` (`c85bd4abbcbfe6551caf`) | The live receipt superseded the citation error with an explicit manual question. The manual answer records that `HashMap` gives no iteration-order guarantee and `TreeMap.keySet` specifies ascending key order. This fixture wraps a HashMap and serializes its keys. The model still needs to identify an order-sensitive downstream dependency before an experiment. |
| P04 `Arrays.asList(Object[])` (`0257302d1a8bcab7e091`) | The saved quote begins at `KnownItemsTest.java:41`. The answer cites line 42, so it remains deferred for a fresh model response with the recovered overload documentation. |
| P04 `Arrays.asList(Object[])` (`4f35746454ca27263854`, `5c18bf805cb64c15bac7`, `485e3e00f905766f0322`) | The JDK 11 contract supplies a fixed-size, ordered array-backed view with write-through element replacement. The three manual answers document the actual reads, ordered comparison and sorting of a separate list. |

The documentation collector now derives parameter types from the Java AST,
which recovers the `final SecurityManager` parameter and matches unbounded
generic `T...` against the inventory's erased `Object[]`. It retains the
original source declaration and requires a unique match. Both overloads
were collected from Temurin 11.0.33+10 and included in offline prompt
preflight. Failed screening and assessment attempts now retain their raw
requests and responses when retried. The seven explicit manual answers are
saved as `manual-review.json` beside their source receipts and are surfaced
separately when the assessment stage revisits those receipts.
[Collector](Agent/src/Docs.java) · [Campaign code](search/screen_caller_assumptions.py).

The two deferred JDK batches await the next normal resume that visits
P03 and P04. The Map.keySet caller-evidence gap stays pending. The offline
checks used a stand-in response to exercise both retry paths. No new local
model call, controlled subject run or verified flaky failure was produced
in this wake.

### December 9 caller campaign blocker wake at 20:37 UTC

This wake reported 12 P04 Oryx receipts at revision
`833c3fea2547e98a0c0c6488d1ad4dcf59a40e8e`. All 12 saved caller excerpts
matched the pinned Git blobs. The shared logs advanced through P13 during
triage. The existing runner and monitor continued on their current code.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T203751936453Z/events.json) ·
[Offline preflight and receipt hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T203751936453Z/triage-preflight.json).

| Screen issue | Checkpoint and retry disposition |
| --- | --- |
| `Collections.singleton(Object)` (`4012914452aa4344cf3c`) | Deferred. The quote begins at `ALSServingModelTest.java:146` and cites 147. The current collector recovers the exact overload from Temurin 11.0.33+10. |
| `Collections.singletonMap(Object,Object)` (`933702e0e49f5adfcc25`) | The checkpoint superseded the screen error with a candidate whose multiline quote matches. Its subsequent `no_legal_variation` receipt cites the general `Collections` class description for a method-specific guarantee. That assessment remains saved and its citation is insufficient. The exact overload is recoverable. This receipt has no manual question. |
| `InputStreamReader(InputStream,Charset)` (`ba05e36db375b3e9b4cf`) | Deferred. The quote omits the try-with-resources closing parenthesis on line 54. |
| `String.split(String)` (`f0152734337fe2f1273e`) | Deferred. The quote begins at `KnownItemsTest.java:41` and cites 42. |
| `Files.createTempFile(String,String,FileAttribute[])` (`2e9a4dead57f979d9665`) | Deferred. The quote begins at `SecureAPIConfigIT.java:93` and cites 94. Added the same-runtime contract of the referenced directory overload to the revision-scoped P04 input. |
| `Path.resolve(String)` (`7c1d0ce06328776c6aa9`) | The checkpoint superseded the error with the model's `no_deep_dive` decision. |

| Explicit manual question | Answer saved beside the assessment |
| --- | --- |
| `Arrays.asList(Object[])`, `InputSchemaTest` (`fe0ec1403cf1ac99c2fc`) | The overload returns a fixed-size array-backed view. The `containsAll` assertions depend on the expected string values. The indexed reads use the schema's feature names. |
| `Arrays.asList(Object[])`, RDF classification fixture (`8c444d08fa15823a35e8`) | List order follows the supplied array. `TextUtils.joinJSON` hands the iterable to its JSON mapper, so the question about `List.toString()` does not apply to that call. The fixture returns the generated message and supplies no assertion of exact JSON text. |
| `Arrays.asList(Object[])`, `NotContainsPredicateTest` (`15861490cc2bb0afea79`) | The fixed-size view supports write-through replacement. This predicate tests membership only. |
| `Arrays.asList(Object[])`, `IOUtilsTest` (`cdae22f908ec3b19aecf`) | The array-backed list supplies elements in order and `Files.write` writes those elements in sequence. The test reads back string values in order and has no identity or mutation assertion. |
| `Collections.singleton(Object)`, `ALSSpeedModelTest` (`2e05eed5edc95407d8aa`) | The method specifies an immutable set storing the specified object. The test checks ID membership and the fraction loaded, with no reference-identity comparison. |
| `Collections.singletonMap(Object,Object)`, `AppPMMLUtilsTest` (`fc8acfdff2ed98553261`) | The immutable map has one mapping, so there is no relative entry order to vary. Map equality compares mappings. |

The screen prompt now preserves numbered blank lines and instructs the model to
copy the exact source from the first cited line. The normal resume path adds
focused feedback for a prior anchor error on the same caller batch. Offline
stand-ins exercised the four deferred retry requests and confirmed that all
four malformed old quotes still fail exact validation. The assessment stage
read all six manual sidecars in an offline replay and surfaced them alongside
the saved model questions. The next normal resume through P04 can rescreen
the four deferred batches.
No new local-model decisions, controlled subject runs, or verified flaky
failures resulted from this wake.

### December 9 queue experiment: Date.toString() in Joda-Time (P03)

Queue entry P03-bfffd31459, CPU job 3659503,
[receipt](experiments/campaign-queue/P03-date-tostring/runs/20261209T180820Z/result.json).
Unchanged `TestLocalDateTime_Basics` at Joda-Time `0700250`, Temurin
11.0.33+10, registry candidate `date-tostring-offset-format-v1` (custom offset
written `GMT+0200` instead of `GMT+02:00`). Payload controls passed 57/57,
including exact invertibility and offset equality across four zones.

| Stage | Runs failing | Distinct tests failing |
| --- | ---: | --- |
| Plain baseline and recheck | 0/2 | none (62 tests) |
| Stock NonDex, disabled control | 0/1 | none (0 shuffles) |
| Stock NonDex FULL, 3 seeds | 0/3 | none (67 shuffles each) |
| Candidate isolated, 3 seeds | 2/3 | 3 |
| Candidate combined, 3 seeds | 2/3 | 3 |

The alternate was chosen 3, 0 and 1 times across the three `Date.toString()`
calls per seed. Every failure is the exact `GMT+hh:mm` assertion, and failures
match the chosen alternates one to one: `testToDate_springDST` (line 873)
failed 1/3 runs per mode, `testToDate_springDST_2Hour40Savings` (line 889) 2/3
and `testToDate_autumnDST` (line 905) 1/3. These three unchanged tests depend
on the display form of a custom-offset zone, which stock NonDex does not
perturb. Limits: legality is an assistant judgment (`zzz` "is the time zone";
`+hhmm` is the RFC 822 form), not independently reviewed; the standard 19
registry controls have not been run, so this entry is not listed in
SUPPORTED-APIS; three seeds on one JDK build; the first job (3659498) stopped
at an over-strict `Date.parse` control, which showed that `Date.parse` rejects
the JDK's own `GMT+02:00` form.

### December 9 stock NonDex across the 24 subjects

`search/run_stock_nondex.py` builds each pinned subject from a `git archive`
copy (JDK 8 `javac` forked from Maven, falling back to JDK 11 at release 8),
runs the plain suite, then stock NonDex 2.2.5-SNAPSHOT on JDK 11 (FULL mode,
clean run plus seeds 933178, 974622, 1016066). A test counts only if it passed
in the plain run and NonDex's clean run and failed in a shuffled run. Old POMs
without a Surefire declaration get Surefire 2.20 in the disposable copy
(recorded as `pom_changes`), since Maven 3.9's default Surefire rejects JUnit
4.8. Temurin 8u514 was added to `testing-tools/temurin-jdk8` (checksum
verified). Pilot fixes: NonDex was first run with `maven.test.failure.ignore`,
which hid failures from its summary; the console parser missed Surefire's
`[ERROR]` prefix; a NonDex run without a final summary is now `nondex_failed`.
Earlier pilot evidence is kept in `Agent/results/stock-nondex-20261209-pilot1/`
and `-pilot2/`.

Validated pilot: P02 flags `GenericTest#testWrite` (seeds 974622, 1016066);
P01 flags `FieldAccessTest#testIndexSetAndGet` and `#testNameSetAndGet`, plus
`ClassLoaderTest#testAutoUnloadClassloaders`, which fails in all three NonDex
runs but not the clean run and is the known GC-timing test, so instrumentation
rather than shuffling may explain it; P06 flags
`BugCLI162Test#testPrintHelpLongLines` (2 of 3 seeds), which is listed in the original paper's Table IV (`HashMap#values`). The full
run is job 3659657 (`search/jobs/stock-nondex.sbatch`, normal queue, 24 h);
results go to `Agent/results/stock-nondex-20261209/SUMMARY.md`.

Full run result (job 3659657, 6 min): 20 of 24 subjects completed and stock
NonDex flags **174 tests**: P01 3, P02 1, P03 1, P06 1, P07 72, P08 2, P09 1,
P11 1, P13 1, P14 3, P20 2, P21 2, S01 29, S02 55; zero in P12, P15, P16, P17,
P19 and S03. Per-test lists are in `SUMMARY.md`. Four subjects did not build,
so their stock baseline is missing: P04 (Scala 2.10 compiler fails on
JDK 8u514), P05 (maven-plugin-plugin 3.13.1 needs a `goalPrefix`), P10 (dead
`gmultipart` googlecode repository) and P18 (antrun 3.x rejects `tasks`).
Pinning older plugin versions in the disposable copy may fix P05 and P18. The
P01 GC caveat above still applies. These are stock-detectable tests, so any
campaign finding in the same test is not new detection unless it fails under a
different behavior.

On December 9 at 19:58 UTC the caller campaign moved from batch job 3659499,
which was cancelled, to the user's idev job 3659495 on v330-001 (A100 40 GB,
ends about 03:45 UTC). It resumed at P10. Run it with
`FORCE=1 SLURM_JOB_ID=<job> START=<P..> bash search/jobs/caller-campaign-gpu.sbatch`;
`FORCE` skips the duplicate-runner check. The model server was stopped
mid-request when the job was cancelled, so the two P10 `assessment_error`
records written at that moment (`PrintWriter.<init>(File)` and
`String.getBytes()`) are an artifact of the cancellation. `getBytes` was later
reassessed.

10-seed rerun (job 3659992, 12 min; `Agent/results/stock-nondex-20261209-10seeds/`):
`RUNS` and `OUT` are now job parameters. The driver now pins Maven 3.9's
upgraded default plugins in the disposable copy when the first compile fails:
antrun 1.8 for POMs using `<tasks>`, and a `goalPrefix` for plugin projects
whose artifactId Maven cannot derive one from. Each change is recorded in
`pom_changes`. P05 and P18 now build. 22 of 24 subjects completed, and the
total is **186** flaky tests, up from 174. The additions:
- P05 `JavaSourceInspectorTest#testSetGroupNrs`;
- P06 `OptionGroupTest#testToString` (paper Table IV);
- P18 `EventLoggerTest#testEventLogger` (paper Table IV);
- nine P07 date and time-zone tests (`FastDatePrinter`, `FastDateFormat_Printer`,
  `DateUtilsTest#testLANG799_DE_FAIL`). These are unchecked. They may come from
  default-zone or locale state that leaks between tests rather than from a
  NonDex-shuffled API.

No 3-seed result was lost. P04 (Scala 2.10) and P10 (dead repository) still do
not build.

Several paper tests are still missing:
- These fail in the plain run at our revision on JDK 11, so they are excluded:
  P05 `JPAExaminerTest`, P12 `GSLayerEncoder21Test`, P13 `TagTypeTest` and
  P19 `BulkJSONDataESSinkTest`.
- These pass in every run: P05 `JavaSourceTest`, P08 `XstreamRecordMarshallerTest`,
  P15 `CertStoreInspectorTest`, and the P19 JSON and XML utilities.
- No report matched these, which needs a check: P03 `testGetShortName`,
  P04 `TextUtilsTest`, P16 `MethodSorterTest` and P17 `testJSONStringerObject`.

The two P08 proposals in the experiment queue were triaged on December 9 and
both rejected, so no experiment was run.
- `DateFormat.parse` (`XmlRecordMapperTest:69`): the receiver is a
  `SimpleDateFormat("yyyy-MM-dd")`, and parsing follows its pattern. The
  "may not use the entire text" clause covers trailing text, and this input has
  none.
- `Scanner.useDelimiter("\\A")` (`XmlRecordReaderTest:180`): `Pattern`
  defines `\A` as the beginning of input, and `Scanner` skips the delimiter and
  then reads to the next match or the end of input. So `next()` must return the
  whole input.

The reasons are in `experiment-queue.jsonl`. Since the restart, all six queue
proposals have proven illegal except `Date.toString`.

Two more proposals were rejected later on December 9.
- P13 `Writer.append("hello")`: the argument is a `String`, whose `toString`
  returns itself.
- P14 `String.format` with only fixed text and `%n`: `Formatter` defines that
  output fully.

The monitor crashed at 21:01 UTC on a list-valued blocker key, which
stopped queue syncing. The key handling was patched at 21:02, and I
restarted the monitor on v330-001 at 21:46 UTC. The coding assistant now
watches the queue and triages proposals as they arrive. So far 8 have been
triaged: 1 confirmed (`Date.toString`) and 7 rejected.

Report evidence: `python3 search/build_report_evidence.py` writes
`report/REPORT-EVIDENCE.md` and `report/data/*.csv`. It covers subjects and
setup, the stock baseline against the paper's Table IV, the campaign funnel,
queue triage with error categories, findings beyond stock NonDex, the
Date.toString and Locale case studies, threats to validity, operations and
reproduction. It reads only saved receipts. Re-run it after the campaign
finishes.

Parallel runners began on December 9 at about 23:00 UTC: v330-001 (idev job 3659495)
runs P16–P21, and v330-014 (idev job 3660451) runs S01–S03, logging to
`live-campaign-S.log` without a monitor. The one monitor stays on v330-001.
`search/jobs/caller-campaign-gpu.sbatch` accepts THROUGH, LOG and MONITOR for
this.

**Stack-trace frame omission (P18): a new verified dependency, found during
triage.** Two proposals cited `LogRecord.getSourceMethodName()` "approximate"
inference. That reading is wrong, because slf4j-jdk14 sets the caller
explicitly. But the value it sets comes from `new Throwable().getStackTrace()`,
and that method may legally omit frames or return no frames. On unmodified
Temurin 11.0.33+10, the unchanged `org.dummy.Bug131#testBug131` and
`org.dummy.Bug139#test` fail with `-XX:-StackTraceInThrowable` and with
`-XX:MaxJavaStackTraceDepth` from 1 to 5. They pass in the plain run, at depth
6 or more, in the recheck and under stock NonDex with 10 seeds. It is not yet
a NonDex extension. See
[experiments/campaign-queue/P18-stacktrace-omission](experiments/campaign-queue/P18-stacktrace-omission/README.md).
Flaky tests beyond stock NonDex are now 6, from 3 behaviors: `Date.toString`
(3), `Locale.getAvailableLocales` (1) and `Throwable.getStackTrace` (2). The
last is environment-verified only.

Later triage, December 9–10: all rejected. The decision notes are in
`experiment-queue.jsonl`.
- P16 `Throwable.getMessage`: the message is set by project code.
- S01 `Thread.sleep` and P20 `Thread.sleep`: these fail only if the sleep
  wakes at least 50% early.
- P18 `System.setErr`: specified to reassign `System.err`.
- P20 `getSourceMethodName` null: legal, but `StringBuilder.append(null)`
  absorbs it.
- P21 `getSystemJavaCompiler` null: the test needs a JDK, so this is an
  environment prerequisite.

Totals: 20 proposals triaged; 1 approved and run, 19 rejected, 2 of them
redirected into the P18 finding.

P16–P21 finished at 23:52 UTC on v330-001. At 00:06 UTC on December 10 the
remaining work was split: v330-014 runs S01–S02 (`live-campaign-S.log`) and
v330-001 runs S03 (`live-campaign-S03.log`). The monitor stays on v330-001.

**Resume checklist (written December 10, 00:12 UTC, before moving to tmux).**
The runners run detached (`setsid nohup`) on the idev nodes and do not depend
on this session.
- S03 runs on v330-001 (idev job 3659495, ends about 03:40 UTC), logging to
  `live-campaign-S03.log`. That node also runs the monitor and model.
- S01–S02 run on v330-014 (idev job 3660451, ends about 06:50 UTC), logging to
  `live-campaign-S.log`.
- Expected finish: S03 at about 01:30–01:45 UTC, S01–S02 at about 02:00–02:30 UTC.

1. Check status:
   `squeue -u aryanag26`, then `tail -2 <O>/live-campaign-S.log <O>/live-campaign-S03.log`,
   then `for p in S01 S02 S03; do python3 -c "import json;d=json.load(open('<O>/'+'$p'+'.json'));print('$p',d['pending'],d['processed'])"; done`,
   where `<O>` is `Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3`.
2. The monitor dies when job 3659495 ends. After that, sync the queue by hand:
   `python3 search/experiment_queue.py sync`.
3. Triage: `python3 search/experiment_queue.py list --status pending_triage`,
   then `decide <ID> approve|reject --note "..."`. Add each decision's category
   to `TRIAGE_CATEGORY` in `search/build_report_evidence.py`. When the queue
   was last checked at 00:14 UTC, nothing was pending (S03 `getBytes("UTF-8")` ×2 rejected).
4. Once all three projects finish, regenerate the report evidence with
   `python3 search/build_report_evidence.py`, which writes `report/REPORT-EVIDENCE.md`.
5. Open follow-ups, not started:
   - Run the 19 standard registry controls and an independent legality review
     for `date-tostring-offset-format-v1`.
   - Optionally build a NonDex frame-omission extension for
     `Throwable.getStackTrace()` (P18).
   - Check whether the nine extra P07 date tests from the 10-seed stock run
     are real order dependencies.
   - Stock baselines for P04 and P10 are still missing.

Current totals: stock NonDex flags 186 flaky tests (10 seeds). The campaign
adds 6 tests beyond stock NonDex, from 3 behaviors: `Date.toString` (P03, 3),
`Locale.getAvailableLocales` (P07, 1) and `Throwable.getStackTrace` (P18, 2,
verified with JVM flags only). 22 proposals are triaged.


**Automated screening pass complete (December 10, 03:10 UTC); manual review is not.**
Every project in the v3 campaign (P02–P21, S01–S03) has processed all of its pending selectors.
**Correction (03:20 UTC):** 378 of 537 `manual_review` escalations are still unanswered:
P14 17, P15 4, P16 26, P18 15, P20 11, P21 1, S01 127, S02 61 and S03 116.
Answers exist only for P02–P14, from the earlier sweep. These escalations
can still produce proposals, so the 6-test total is provisional until they
are answered. 458 screen errors and 82 assessment errors also remain. P01 was
not in this campaign; its 120 rows were covered by the earlier manual review
(`search/manual-review-20261208/P01-REVIEW.md`). The campaign processed 20,563
of the 20,706 inventory rows; the other 143 rows have earlier manual
dispositions.
- S03 finished its first pass at 00:51 UTC. Retry passes at 02:15 and 02:30
  UTC converged. Its two remaining assessment errors
  (`BigDecimal.valueOf(double)` and `BigInteger.divideAndRemainder`) recur on
  every retry: in both, the model's "no legal variation" verdict cites a
  guarantee that does not match the supplied contract.
- S02 finished its first pass at about 02:24 UTC. S01–S02 retry passes ran on
  v330-014 at 02:26 and 03:02 UTC; the second found nothing new.
- Errors are retried only when a runner restarts on a project. P-project errors
  were retried only where a restart covered that project (restarts resumed at
  P07, P10 and P16), so earlier P errors may be first-attempt failures.
- The launch script `<O>/retry-s01-s02.sh` replaces `restart-s01-s02.sh`, whose
  hard-coded `kill` lines must not be rerun. When checking for a running runner
  over ssh, use `pgrep -f '[s]creen_caller_assumptions'`; the unbracketed
  pattern matches the ssh command itself.

Triage: **35 proposals, 1 legal (P03 `Date.toString`, run), 34 rejected, 0
pending.** The proposals added since 00:14 UTC were all rejected:
- S03-f0fed235db: `BigDecimal.floatValue`; the JLS narrowing conversion is specified.
- S02-990255bc07: `ParameterizedType.getActualTypeArguments`; the receiver is
  Gson project code.
- S03-0a1e64bd27: `getBytes("UTF-8")`. The input is always encodable, since the
  generator's characters stay below 0xCFFF, under the surrogate range.
- S02-63943f2760: `Locale.getVariant` case. The constructor leaves the variant
  as given, and `Locale.Builder.setVariant` says Locale variants are case
  sensitive. The screen supplied only the `getVariant()` passage.
- S03-7e03fb5b7a: `doubleToRawLongBits(3)`; the bit layout is specified.
- S02-0db10844b2: `Map.put`; the receiver is Gson `JsonObject.asMap()`, and no
  null is involved.
- S03-c643baa3fd: `new BigDecimal(0.5)`. The exact value is specified; the
  "unpredictable" note only covers inexact literals.
- S01-346e51aa62: `List.toArray()` returning an internal array. The quoted
  contract itself forbids this.
- S02-381ef8aaec: `CountDownLatch.await()` throwing InterruptedException
  without an interrupt; the contract does not allow it.

A recurring model error worth reporting: the model treats cautionary or
general-clause wording ("can be somewhat unpredictable", "can lose precision",
"unspecified if unencodable") as permission to vary, and sometimes cites the
very sentence that forbids its alternate.

Final totals are unchanged: stock NonDex flags 186 flaky tests (10 seeds). The
campaign adds **6 flaky tests beyond stock NonDex from 3 behaviors**:
- `Date.toString`: P03, 3 tests.
- `Locale.getAvailableLocales`: P07, 1 test.
- `Throwable.getStackTrace`: P18, 2 tests, verified with JVM flags only.

`report/REPORT-EVIDENCE.md` was regenerated at the end. Open follow-ups are
step 5 of the checklist above. Both idev jobs can be released; job 3659495
ends at about 03:40 UTC regardless.


**Manual review of S01–S03 escalations (December 10, 03:20–04:00 UTC).** All 304
open `manual_review` questions for S01–S03 are answered as `manual-review.json`
sidecars (exact question match plus source hashes), written by
`search/answer_manual_reviews.py` from decisions in
`search/manual-review-20261210/{S01a,S01b,S02,S03}-answers.jsonl`.
- **How the answers were made:** four parallel coding-assistant reviewers drafted
  them under `BRIEF.md`. I spot-checked them and re-verified every candidate.
- **Dispositions:**
  - specified by contract: 196
  - receiver is project code: 77
  - misidentified dependency: 12
  - caller tolerates the variation: 10
  - environment precondition: 6
  - covered by stock NonDex: 1
  - legal-variation candidate: 2 (both the same S02 test)
- **New verified finding (S02 gson):** `JavaSerializationTest#testMapIsSerializable`.
  - gson's `LinkedTreeMap` serializes as a JDK `LinkedHashMap`, which inherits
    `HashMap.writeObject`'s "emitted in no particular order" `@serialData`.
  - A JDK patch that only reverses the emitted order fails the unchanged test at
    line 47. Plain and recheck runs pass, and stock NonDex (10 seeds) never flags it.
  - Evidence: `experiments/campaign-queue/S02-linkedhashmap-serialized-order/`.
  - This is a standalone patch, not a NonDex extension.
- **Reviewed leads that are not findings:**
  - S01 `Hashtable.keys()/elements()` and `Locale.getAvailableLocales()`: the
    callers check membership only, or sort the result first.
  - HashMap fail-fast after `clear()`: the class contract says the iterator
    "will throw" in single-threaded use.
  - S03 `String.format("%d")` against concatenated digits: an environment
    precondition, triggered by a default locale with non-ASCII digits.
- **Totals now:** 7 flaky tests beyond stock NonDex, from 4 behaviors.
- **Then open:** 74 escalations in P14–P21 (answered next; see below).


**Manual review of P14–P21 escalations (December 10, 03:45–04:00 UTC).** All 71
open questions are answered (sidecars written; P14 21 incl. P15, P16–P21 50).
Every manual-review escalation in the campaign is now answered.
- **Two new verified findings,** each from a standalone JDK patch:
  - **P14 assertj:** `AutoCloseableBDDSoftAssertionsTest#should_be_able_to_catch_exceptions_thrown_by_all_proxied_methods`
    asserts the text `Optional[not empty]`, but `Optional.toString()`'s "exact
    presentation format is unspecified". Patching the format to `Optional{v}`
    fails the test. See `experiments/campaign-queue/P14-optional-tostring/`.
  - **P15 jscep:** `DefaultCertStoreInspectorTest#example` and
    `HarmonyCertStoreInspectorTest#example` assert `getSubjectDN().getName()`
    equals `CN=ca`, but the method returns "an implementation specific Principal
    object, which should not be relied upon by portable code". Returning the
    RFC 2253 canonical name (`cn=ca`) fails all 16 cases. This is a moderate case.
    See `experiments/campaign-queue/P15-subjectdn-principal/`.
  - For both: the plain and recheck runs pass, and stock NonDex never flags
    either test.
- **Weak lead, not run:** P15 `CapabilitiesTest:91` compares `MessageDigest.toString()`
  output across two instances. The documentation says only "a string
  representation" and gives no explicit permission to vary.
- **Other notes:** P20 `CollectionTests` depends on `HashSet` order, which stock
  NonDex already covers. No P18 escalation was on the stack-trace path.
- **Totals now:** 10 flaky tests beyond stock NonDex, from 6 behaviors. The report
  is regenerated with case studies D–F.
- **Remaining gaps:**
  - screen and assessment errors that recur on retry;
  - P01, which was covered only by the earlier manual review;
  - the P04 and P10 stock baselines;
  - NonDex registry extensions for the patch-only findings.

## Limits at this checkpoint

The 3,239 source-Javadoc matches are not all 20,706 project/API pairs. The old JDK-only contract screen and project-source screen are incomplete. Static compiler ownership is best-effort and does not prove runtime reachability. Candidate labels do not show that a legal perturbation exists or that a project test depends on the behavior. Only completed controlled subject comparisons can establish a campaign finding.

## Live checklist update — December 8

Canonical checklist: `search/manual-review-20261208/INDEX.csv` and the 24 project CSVs alongside it. Current source/contract review count is 15, with 20,691 remaining (including one `in_review` entry). P01 has two reviewed entries and 118 remaining. `ConstructorAccess.newInstance()` has no legal variation identified at its 11 call sites. `System.gc()` has a documented caller assumption gap and remains pending perturbation/execution; this relates to the historical GC-sensitive test and is not a new confirmed flaky finding. `AccessClassLoader.activeAccessClassLoaders()` is in review. Receipts: `search/manual-review-20261208/P01-REVIEW.md`. The checklist generator now preserves existing row decisions on rerun.

Continued P01 review: 20 source/contract reviews recorded, 20,686 remaining. FieldAccess entries are in review for a repeated-factory metadata/cached-bytecode ordering mismatch. The local A100 model request/response is saved in search/manual-review-20261208/P01-model/. Java 11 was copied to /tmp/manual-review-jdk11 to avoid shared setgid executable loading issues; its version command succeeds. Next action: fresh FieldAccessTest baseline and stock NonDex comparison. No new failure confirmed.

## Current batch — December 9, 2026

Completed source/contract review of P01's 22 FieldAccess selectors (86 call sites).
After the field batch: **42/20,706**, with **20,664 remaining**; P01 **29/120**.
The December 8 fields-only passes had zero shuffles because the regex omitted
the Java 11 module prefix. Fresh compilation/instrumentation and corrected
filter runs each fail one of three tests across three seeds, affecting two
distinct unchanged FieldAccessTest methods. Plain, shuffling-disabled and final
plain controls each pass 3/3. This confirms an existing stock-covered field-order
dependency, not new NonDex coverage or 22 independent findings.

[Review and limitations](search/manual-review-20261208/P01-REVIEW.md#fieldaccess-review-and-corrected-execution-december-9-2026) ·
[Durable run receipts](search/manual-review-20261208/P01-fields-20261209/).

The local model was initially offline on this allocation. Restarted with
`local-llm/start-gpu-server.sh`; health is now `ok`, 49/49 layers offloaded,
18,971 MiB used on A100 GPU 0, and a completion returned `GPU-ACCESS-OK`.
The writable `/tmp/manual-review-jdk11` was recreated. These are fresh
observations; the earlier environment section describes the previous allocation.
MethodAccess then added three reviewed selectors (21 sites). Its 3/3 tests pass
plain, disabled, all three methods-only seeds, and plain recheck; five shuffles
per seeded fork include JUnit discovery. No additional failure was found.
At that point **45/20,706** had a disposition and P01 stood at **32/120**.
[Method receipt](search/manual-review-20261208/P01-REVIEW.md#methodaccess-review-december-9-2026).
The subsequent batch reached 120/120 in P01 and 10/115 in P02 before the review
rules changed. The focused HotSpot explicit-GC control reproduced the historical
ReflectASM GC dependency. A tied benchmark chart changed label order and
completed successfully. A fresh HashMap-only NonDex comparison reproduced the
previously documented YamlBeans `GenericTest.testWrite` failure in three seeds.
[ReflectASM follow-up](search/manual-review-20261208/P01-REVIEW.md#remaining-reflectasm-selectors) ·
[YamlBeans receipt](search/manual-review-20261208/P02-REVIEW.md).

## December 9 caller campaign blocker wake at 20:42 UTC

The wake listed 12 receipts across P02 YamlBeans and P04 Oryx. Offline
preflight matched all saved caller excerpts to their pinned Git blobs and
verified that the original receipt files retained their hashes. The shared
monitor and runner logs advanced through P13 during this triage. The
existing runner kept its loaded code.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T204254869915Z/events.json) ·
[Preflight, hashes, and recovered method contract](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T204254869915Z/triage-preflight.json).

| P04 wake receipt | Current disposition |
| --- | --- |
| `Path.toUri()` (`4f55bab5a63d09aaa485`) | Deferred. The model quoted a statement beginning at `AbstractBatchIT.java:106` and cited 107. The saved caller excerpt includes both lines. |
| `Path.toUri()` (`1317bc1faa3666d5c60f`) | Assessment retry pending. The model joined `p` and `.toAbsolutePath()` where the supplied passage has a line break. Its cited round-trip clause addresses converting back to a JDK Path. The recorded caller compares URI text, so the model needs to establish which guarantee applies to that comparison. |
| `Collections.sort(List,Comparator)` (`3862eff7fbe1684eb95b`) | Assessment retry pending. The supplied overload passage contains the comparator order and stability guarantees as plain text. The rejected quote reinserted Javadoc markup. |
| `List.add(Object)` (`746fe4975e68e1bde7ee`) | Deferred. The quote begins at `MockTopicProducer.java:43` and cites 44. The retry will receive the exact `List.add(E)` contract describing append behavior for lists that support the operation. |
| `List.add(Object)` (`a0f64eb68e7e3dbd9e58`) | The checkpoint superseded the citation error with `no_legal_variation`, citing the general List description. The receipt remains saved. The next normal screening pass through P04 will revisit the class-only candidate using the recovered overload. |
| `List.get(int)` (`36133330bdb9fcc94537`) | The checkpoint superseded the screen error with a model candidate whose multiline quote matches, followed by a saved method-citation assessment. |

The collector now erases unbounded owner type parameters for method matching,
which recovered `boolean add(E e)` from Temurin 11.0.33+10. The exact Javadoc
is available in the revision-scoped P04 supplemental input. The screening
resume path revisits a candidate that lacked method text when new supplemental
method text becomes available. A rejected assessment citation gets one focused
model retry with separate request and response files. Stand-in replies
verified that a repeated mismatch remains an error and an exact quote passes.
[Supplemental input](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P04.jsonl) ·
[Collector](Agent/src/Docs.java) · [Campaign code](search/screen_caller_assumptions.py).

Six P02 assessments have explicit manual questions. The two writer errors in
the wake had already advanced to manual review. The answers are saved beside
their model receipts in `manual-review.json` for the assessment stage to
surface on a later visit.

| P02 manual receipt | Answer |
| --- | --- |
| `YamlReaderTest.read(String)` (`e39265ff29b8d044a950`) | The test helper calls `YamlReader.read(Test.class)`. The primitive boolean field uses `Boolean.valueOf` for the four nonempty scalar values. The assertions establish the expected Java coercion for those values. |
| `YamlWriter.write(Object)` (`6e3fc027beb684b45325`) | The writer walks the supplied maps' `entrySet()` and gives no key-order guarantee. `GenericTest.testWrite` compares exact text from two HashMaps. The saved stock NonDex run already covers that order dependency. [Historical control](search/manual-review-20261208/P02-REVIEW.md) |
| `YamlWriterTest.checkWriterOutput(String,String)` (`7227ae7d0054f9b1b885`) | The fixture tests scalar strings. The answer traces scalar style selection, apostrophe doubling, and document termination. A legal JDK variation for that path remains unsubstantiated. |
| `YamlWriterTest.roundTrip(Object,Class,YamlConfig)` (`77ebc8572f3ef3b4fd49`, `67042d8cc53ab3dab5de`) | The helper forwards null to the documented untyped reader path. The reader uses the YAML tag or node kind, yielding the scalar String and mapping that the equality assertions expect. |
| `YamlConfig.ReadConfig.setConstructorParameters(Class,Class[],String[])` (`3c6d79e6df0d1b6b83ec`) | The type array selects the constructor signature. Parsed property names fill argument slots by index in the configured name array. Reordering those names changes argument positions, while YAML key encounter order can vary. |

This wake produced no new local-model replies or controlled subject outcomes.
The pending P04 screens and assessments await a normal resume that revisits
P04. The P02 answers remain alongside their saved assessments.

## December 9 caller campaign blocker wake at 20:48 UTC

The wake reported 12 issues across P02 YamlBeans, P04 Oryx, and P06 Commons
CLI. The shared logs showed the existing runner in P14 with model health
reported as OK. Offline preflight matched all saved caller excerpts to their
pinned Git blobs and verified 59 original event and receipt file hashes.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T204858817223Z/events.json) ·
[Offline preflight and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T204858817223Z/triage-preflight.json).

| Explicit manual escalation | Disposition |
| --- | --- |
| P02 `YamlWriter.getConfig()` (`7446731a60f1b0bcdc57`) | The method has no identity Javadoc. The pinned README's tag example documents that mutations through the returned config affect subsequent writes. The getter returns the writer's active config, and the writer reads the fixture's `WriteClassName.NEVER` setting before the exact YAML assertion. A detached copy that loses the changes conflicts with that documented usage. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P02/7446731a60f1b0bcdc57/manual-review.json) |
| P02 `YamlWriter.write(Object)` (`6e3fc027beb684b45325`) | Existing answer retained. The writer follows the fixture HashMaps' entry traversal, and a historical stock NonDex comparison already reproduced the exact-text failure. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P02/6e3fc027beb684b45325/manual-review.json) |
| P02 `YamlWriterTest.checkWriterOutput(String,String)` (`7227ae7d0054f9b1b885`) | Existing answer retained. The helper checks scalar formatting. A legal JDK variation for this path remains unsubstantiated. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P02/7227ae7d0054f9b1b885/manual-review.json) |
| P04 `Map.keySet()` (`c85bd4abbcbfe6551caf`) | Existing contract answer retained. The fixture uses HashMap-backed keys, and the model still needs to cite an order-sensitive downstream use. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P04/c85bd4abbcbfe6551caf/manual-review.json) |
| P06 `Arrays.asList(Object[])` (`f3460afde9b1b94856c7`) | The JDK 11 fixed-size array-backed view preserves array length. The pinned view implements `size()` as the backing array length. The assertion at `ParserTestCase.java:457` checks the number of parsed values through this view. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P06/f3460afde9b1b94856c7/manual-review.json) |

| Deferred first-pass receipt | Pinned input and retry disposition |
| --- | --- |
| P04 `Set.add(Object)` (`30165062914f59be72f1`) | The quote starts at `IOUtilsTest.java:147` and cites 149. Its stated guarantee concerns the port generator. The next screen has the exact `Set.add(E)` Javadoc and must identify any dependency on the selected API. |
| P04 `ZipOutputStream.closeEntry()` (`b8a0888d3c0fa442c198`) | The quote starts at `AbstractServingTest.java:140` and cites 141. It also alters spacing inside the cast expression. The request already has the method contract. |
| P04 `ZipOutputStream.putNextEntry(ZipEntry)` (`f51fc475afc055e86c2d`) | The quote starts at `AbstractServingTest.java:136` and cites 137. It also alters spacing inside the cast expression. The request already has the method contract. |
| P06 `ByteArrayOutputStream.toString()` (`98103ffd03041ae176e7`) | The quote starts at `BugsTest.java:248` and cites 249. It embeds printed line numbers and omits blank lines. The request already has the zero-argument method contract. |

The four saved quotes still fail exact validation. Offline replay exercised the
updated retry prompt for each batch. Recovered Temurin 11.0.33+10 method
Javadoc for `Set.add(E)` and `Arrays.asList(T...)` is staged in the
revision-scoped inputs. The next normal resume through P04 and P06 can retry
the four anchor errors and revisit the class-only `Arrays.asList` candidate
with the recovered method text. All five manual sidecars appeared beside their
original model assessments in an offline assessment replay.
[P04 contracts](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P04.jsonl) ·
[P06 contracts](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P06.jsonl).

The three P04 ownerless rows comprise 16 anonymous no-argument constructor
sites, three anonymous `ALSEndpoint` constructor sites, and one invocation
of the override declared in an anonymous `Rescorer`. The hashed compiler
census and pinned source confirm all 20 sites. The runner now recognizes the
revision- and site-matched resolution input and records those groups as out of
scope for exact API screening. It retains the original inventory and keeps
unmatched ownerless groups deferred. A scratch run through the normal entry
point verified the three dispositions, including on resume.
[P04 inventory evidence](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/inventory-resolutions/P04.jsonl).

This wake produced no fresh local-model replies, controlled subject outcomes,
or verified flaky failures.

## December 9 caller campaign blocker wake at 20:55 UTC

The wake listed 12 issues across P06 Commons CLI and P07 Commons Lang.
Offline preflight matched all 11 receipt inputs to the pinned Git blobs and
preserved 66 original file hashes. The shared monitor and saved model receipts
showed the existing campaign advancing in P14. The existing runner was left
in place.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T205502426003Z/events.json) ·
[Preflight and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T205502426003Z/triage-preflight.json).

| Deferred screen | Pinned-source finding |
| --- | --- |
| P06 `System.setOut(PrintStream)` (`8e4c54f5b99ecb2c4121`) | The quote embeds printed line numbers and skips blank lines in `BugsTest.java:252–257`. Method documentation was present. |
| P06 `Throwable.getMessage()` (`34fa6869529fe43c25cd`) | The quote joins assertions from `OptionsTest.java:120` and 137. Method documentation was present. |
| P07 `System.getProperties()` (`fbedc223fe58fd92cec7`) | The quote duplicates and reformats part of the body starting at `StrLookupTest.java:62`. Method documentation was present. |
| P07 `Arrays.asList(Object[])` (`15cbbebc4136c5bfda91`) | The quote starts at `ConstructorUtilsTest.java:232` and cites 233. The saved input contained class text. The exact Temurin 11.0.33+10 overload contract is now staged for P07. |
| P07 `String(byte[], Charset)` (`3af34b10f9022be88c3c`) | The quote omits the blank line at `RandomStringUtilsTest.java:344`. Constructor documentation was present. |

The retry prompt now directs the model to cite one sufficient downstream
assertion or use when the relevant lines are disjoint. Offline replay verified
the retry request for all five batches, including the recovered overload
contract for P07. Each original quote still fails exact validation. These
batches await fresh local-model replies when a normal resume revisits P06 and
P07. The P07 supplemental contract also makes the class-only candidates
eligible for rescreening.
[Screening code](search/screen_caller_assumptions.py) ·
[P07 supplemental contract](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P07.jsonl).

The P06 ownerless `.<init>()` group has one resolved compiler census site.
The pinned `HelpFormatterTest.java:288` creates a source-local anonymous
`Comparator<Option>`. The revision- and site-matched resolution was verified
through the campaign's inventory loader. The next normal pass through P06 can
record it as out of scope for exact JDK API screening.
[P06 inventory resolution](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/inventory-resolutions/P06.jsonl).

| Explicit P07 manual escalation | Disposition |
| --- | --- |
| `Class.getDeclaredConstructors()`, ObjectUtils (`5e432b45add7f796cfff`) | The pinned class declares one public no-argument constructor. The reflection contract returns all declared constructors, so permuting this singleton cannot affect the count or access assertions. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/5e432b45add7f796cfff/manual-review.json) |
| `Class.getDeclaredConstructors()`, SystemUtils (`6418f96fbe80f490f3ee`) | The pinned class declares one public no-argument constructor. Adding a private overload to the subject would increase the reflected count to two. The pinned class therefore has no constructor-order dependency. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/6418f96fbe80f490f3ee/manual-review.json) |
| `HashMap.entrySet()` (`b7164b7db1cb19def1fd`) | The fixture inserts one mapping. Its sole entry matches the pair under the key/value equality and XOR hash rules in `Map.Entry`. The asserted property is independent of iteration order. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/b7164b7db1cb19def1fd/manual-review.json) |
| `Locale.getAvailableLocales()` (`ec42bb183db28274d3ec`) | The documented locale inventory has no specified order. `LocaleUtils` caches one call's order, and line 335 compares that list with the ordered view of a later call. Distinct permutations of the same membership can break this assertion. The historical controlled result is documented separately. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/ec42bb183db28274d3ec/manual-review.json) · [Historical controls](experiments/registry-generation/evidence/locale-campaign-1/RESULTS.md) |
| `Arrays.asList(Object[])`, LocaleUtilsTest (`1bc2197b0595d35efbef`) | The array-backed view preserves position, and `List.equals` compares corresponding elements by value in order. The caller's cross-call ordering dependency comes from the two locale arrays. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/1bc2197b0595d35efbef/manual-review.json) |
| `Arrays.asList(Object[])`, AbstractExceptionContextTest (`93f3c44993899c5f2913`) | The view preserves array positions and exposes the stored references by index. The assertion compares values in order. The pinned context appends the new pair and collects values for the requested label in insertion order. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/93f3c44993899c5f2913/manual-review.json) |

Offline assessment replay surfaced all six manual dispositions alongside
their original model assessments. This wake produced no new local-model
replies, controlled subject outcomes, or verified flaky failures.

## December 9 caller campaign blocker wake at 21:00 UTC

The wake covered 12 P07 Commons Lang receipts at revision `fad946a1d794`.
Offline preflight matched every saved caller excerpt to its pinned Git blob
and verified the original 69 file hashes after triage. All twelve inputs
already had versioned method documentation.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T210005952940Z/events.json) ·
[Preflight and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T210005952940Z/triage-preflight.json).

| Screen receipt | Evidence and disposition |
| --- | --- |
| `String.format(String, Object[])` (`30a50d368d1c447f0b21`) | The response joins assertions from separate test methods at `PairTest.java:110` and 116. The focused retry requests one sufficient contiguous quote. |
| `Thread.setUncaughtExceptionHandler(...)` (`3755b5d912267d3f54ad`) | The quote begins at `BasicThreadFactoryTest.java:290` and cites 291. The retry requests the first quoted line number. |
| `Thread.sleep(long)` (`5afab505d6d5d93b1be9`) | The quote starts above `StopWatchTest.java:37` and omits blank lines before the timing assertions. The retry requests a short verbatim downstream use. |
| `DateFormat.parse(String)` (`2e14f1d3a531e1861536`) | The assertion begins at `DateUtilsTest.java:799` and the response cites 800. The retry requests the first quoted line number. |
| `DateFormat.format(Date)` (`907de80e8c86a88bcf2e`) | The server reported `finish_reason: length` at 360 tokens while quoting several assertions. The normal resume can send a 720-token retry for the same batch with feedback requesting one short anchor and complete JSON. |
| `DateFormatSymbols.getInstance(Locale)` (`22d81ba3f412a361db8f`) | The current screen decision already supersedes the wake's anchor error. Its quote at `FastDateParser_TimeZoneStrategyTest.java:32` passed replay, and screening reused the decision. Its separate assessment remains pending after `Missing assessment reason`. |

Offline replay exercised all five deferred retry requests with stand-in
responses. The original four rejected anchors still fail exact validation.
Five batches await fresh local-model replies on a normal resume through P07.
[Screening code](search/screen_caller_assumptions.py).

| Explicit P07 manual escalation | Disposition |
| --- | --- |
| `String.getBytes()` (`da6d089ce32248c4d705`) | Both calls use the same default charset for the encodable fixture string. The no-argument overload leaves unencodable input unspecified, while the explicit `Charset` overload specifies replacement. The receipt identifies no default charset or alternate behavior that would break this fixture. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/da6d089ce32248c4d705/manual-review.json) |
| `String.toUpperCase()` (`e9b01cf18fad93af01ec`) | The JDK specifies default-locale conversion. Both sides of the asserted equality uppercase the same name with that overload, so a stable locale change applies to both. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/e9b01cf18fad93af01ec/manual-review.json) |
| `Thread.getContextClassLoader()`, AnnotationUtils (`d905d53405f8a38e4df4`) | The return may be null. Proxy creation depends on visibility of the JUnit interface through the supplied loader. A permitted context-loader configuration that loses visibility would fail creation. A test-side loader known to resolve `Test.class` can make this dependency explicit. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/d905d53405f8a38e4df4/manual-review.json) |
| `Thread.getContextClassLoader()`, EventUtils (`f052812f5f68e11a9f5a`) | The three listener interfaces used by the test come from boot-loaded modules on the pinned Temurin build. A null loader still meets their visibility requirement. A failing alternate would need a concrete visibility or access gap. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/f052812f5f68e11a9f5a/manual-review.json) |
| `DateFormat.format(Date)`, FastDateParser (`1c4d1c7e3716ec054352`) | The final one-argument method delegates to the concrete `SimpleDateFormat` formatter. Its pattern, locale and time zone govern the string. The assertion is a Commons Lang parser round trip, which the JDK contract does not guarantee. A legal alternate output that breaks the round trip remains unestablished. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/1c4d1c7e3716ec054352/manual-review.json) |
| `DateFormat.format(Date)`, FastDatePrinter (`68514c6a50d34aebe9ce`) | `SimpleDateFormat` inherits the final one-argument method. The assertion compares its output to Commons Lang's `FastDatePrinter`, a separate formatter. The receipt identifies no legal alternate for the concrete pattern and settings that breaks the comparison. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/68514c6a50d34aebe9ce/manual-review.json) |

All six answers surfaced through offline assessment replay. The P14 runner
log continued advancing while the monitor exited on a list-valued diagnostic.
Monitor keys now normalize structured details, and an isolated reload of the
saved state verified that the event is queued once. The monitor still needs
to be resumed in the campaign process and model environment. The diagnostic
sandbox could not see the campaign PIDs or reach the model on loopback. The
existing runner continued independently. This wake recorded no new
local-model replies, controlled subject outcomes, or verified flaky failures.
[Monitor error](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/monitor.log) ·
[Monitor code](search/monitor_caller_campaign.py).

## December 9 caller campaign blocker wake at 21:46 UTC

The wake covered 12 P07 Commons Lang receipts at revision `fad946a1d794`.
Offline preflight checked 57 saved caller excerpts against their pinned Git
blobs, found versioned overload documentation in all 12 inputs, and
verified 62 original file hashes after triage.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T214636397537Z/events.json) ·
[Preflight and probe evidence](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T214636397537Z/triage-preflight.json).

| Screening or assessment receipt | Triage |
| --- | --- |
| `FieldPosition(int)` (`7d7b16d6b0211de1f230`) | The current screening decision is `no_deep_dive`. It supersedes the wake error. |
| `SimpleDateFormat.parse(String, ParsePosition)` (`e70fa118128048f5b8cd`) | The quote starts at `FastDateParserSDFTest.java:197` and cites 198. |
| `Locale.getDefault()` (`63d91d320b1f15b8d5b5`) | The reply reached the 360-token limit while quoting a long block. The bounded retry requests one short anchor and allows up to 720 tokens. |
| `Locale.setDefault(Locale)`, StringUtils (`4157a35621eabacaaad2`) | The quote starts at `StringUtilsEqualsIndexOfTest.java:258` and cites 259. |
| `Locale.setDefault(Locale)`, FastDateFormat (`9d486a824adaf48c3cd8`) | The current `no_legal_variation` model assessment has a reason and passes citation validation. It supersedes the wake error. |
| `TimeZone.getDefault()` (`5dd2434a6486839ab26f`) | The quote joins lines 48 and 55 of `SystemDefaultsSwitchTest.java`, omitting the intervening writes to the default time zone. |
| `TimeZone.setDefault(TimeZone)` (`dfaa564ae786b8da9a62`) | The quote starts at `SystemDefaultsSwitch.java:81` and cites 83. |
| `ByteArrayInputStream(byte[])` (`0f28867d4f0aa7639475`) | The quote starts at `MutablePairTest.java:103` and cites 104. |
| `DateFormatSymbols.getInstance(Locale)` (`22d81ba3f412a361db8f`) | The assessment response omitted its required reason. The screen anchor remains validated. Assessment now requests one corrected reply for a missing reason and preserves both request/response pairs. This question awaits a validated local-model assessment before manual review. |

Offline replay exercised the six existing screen retry routes and the new
assessment repair with stand-in replies. The five rejected anchors still
fail validation. The next normal P07 pass can retry those batches and the
truncated batch, then reassess the pending DateFormatSymbols candidate.
[Retry implementation](search/screen_caller_assumptions.py).

| Explicit manual escalation | Pinned-source answer |
| --- | --- |
| `DecimalFormatSymbols.getInstance()` (`aa0a600d248509a7652c`) | The contract selects the JVM default FORMAT locale. The provider supplies the grouping symbol. The pinned formatter uses that symbol for non-US locales and a comma directly for US. The built-in US and French paths agreed in the probe. A mismatch through the US path would need a provider that actually overrides the US symbol. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/aa0a600d248509a7652c/manual-review.json) |
| `SimpleDateFormat()` (`a51b9f9332e5e928ec6b`) | The pinned constructor combines SHORT/SHORT patterns from resource bundles for the FORMAT locale and calendar. Commons Lang passes the general default locale to the date-format factory. With general locale US and FORMAT locale France, a standalone Temurin probe returned different patterns. The comparison still needs a controlled subject run. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/a51b9f9332e5e928ec6b/manual-review.json) |
| `DateFormat.parse(String)` (`732da923659e9f674a0d`) | The contract explicitly permits partial consumption. The pinned overload returns the parsed Date after positive progress. The cited assertion compares Dates for a fixed literal without observing the consumed index. A standalone probe with a trailing suffix consumed 17 of 26 characters. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/732da923659e9f674a0d/manual-review.json) |

All three manual dispositions surfaced through the assessment reader in an
isolated replay. The existing runner and monitor kept advancing in P14.
This wake added no live model decisions, controlled subject outcomes, or
verified flaky failures.

## December 9 caller campaign blocker wake at 21:51 UTC

The wake identified 12 P07 Commons Lang incidents at revision `fad946a1d794`.
Offline replay matched 33 saved caller excerpts to their pinned Git blobs
and found method documentation in all 12 inputs. All 60 original evidence
files in the preflight hash manifest were preserved.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T215144172712Z/events.json) ·
[Offline replay and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T215144172712Z/triage-preflight.json).

| Wake receipt | Triage |
| --- | --- |
| `ByteArrayOutputStream.toByteArray()` (`6d8278c42d11abe71f49`) | The quote starts at EventListenerSupportTest line 155, cites 157, and copies printed line prefixes into the quote. |
| `ByteArrayOutputStream.toString()` (`1d71bfcee3916a5054d7`) | The quoted block starts at ExceptionUtilsTest line 399 and cites 402. The marker assertion is on line 403. |
| `ObjectInputStream(InputStream)` (`9af753dad93ca4cfc67e`) and `readObject()` (`288b9dbd7abfac4f0711`) | Both EventListenerSupportTest quotes begin at line 155 and cite 156. These batches still need valid model anchors. |
| `ObjectOutputStream.writeObject(Object)` (`50ef7608401aeb9d6a5f`) | The quoted block starts at SerializationUtilsTest line 106 and cites 107. |
| `Reader.close()` (`eca928795fb52365daa6`) and `Reader.read(char[])` (`54728571420d9138772d`) | Both StrBuilderTest quotes start a line before the cited line. |
| `Reader.read(char[], int, int)` (`1296f8f4e26237fe818c`) | The reply reached the 360-token limit with an unfinished quote. The retry requests a short anchor and allows 720 tokens. |
| `Reader.mark(int)` (`34c370b004e2ed2a5df7`) | The screen anchor passed. The assessment omitted its reason, so the current pipeline disposition remains `assessment_error`. Offline replay exercised the bounded reason repair. A valid local-model assessment is pending. |
| `ObjectInputStream.readObject()` (`b15c4a9de2ceacc6fc09`) and `Reader.read()` (`61b423e5d53bc3f32031`) | Current saved `no_legal_variation` model assessments supersede the errors. Both have a reason and pass structural citation validation. |

Screening retry feedback now gives the model a direct way to cite a short
substring and its printed line. A resumed batch carries forward prior
feedback if a bad anchor and a truncated reply occur on successive attempts.
Offline replay exercised all eight pending screen retries and both orders
of successive failures with stand-in replies. Seven anchor retries, one
length retry, and the `Reader.mark(int)` assessment await a regular pass
through P07. [Retry code](search/screen_caller_assumptions.py).

The explicit `ObjectInputStream(InputStream)` escalation for MutablePairTest
(`cbed673700ae2c1eaec4`) has a pinned-source answer. The constructor handles
the stream header and filter initialization. The subsequent `readObject()`
restores the pair fields on successful default deserialization. The
assertions compare the pair's component values and their derived hash.
They do not assert reference identity. The escalation establishes no
contract-permitted alternate constructor behavior that breaks those
assertions under the same stream, classes and filter settings. An isolated
assessment read surfaced the manual answer beside the preserved model result.
[Manual disposition](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/cbed673700ae2c1eaec4/manual-review.json).

The existing P14 runner continued writing campaign results. The diagnostic
sandbox could not reach the model on loopback. This wake started no runner
and produced no new local-model decisions, controlled subject outcomes, or
verified flaky failures.


## Manual review queue sweep

Answered 112 explicit assessment requests across P07–P14, leaving the original
model results intact. The pipeline accepts each answer from its
`manual-review.json` sidecar only when the saved question is an exact match.
An offline replay of the live assessment snapshot loaded 148 matching answers,
including earlier reviews, with zero unanswered requests in that snapshot.
No model requests or subject runs were needed for this replay.

The repeated `Arrays.asList` requests were settled by the backed, fixed-size
array view and the pinned index and iteration behavior. `String.format`
requests were tied to the actual conversions, mostly the documented platform
line separator for `%n`. `DateFormat.parse(String)` permits prefix parsing,
and the cited AssertJ tests compare parsed date values without asserting full
consumption. Source-backed answers also cover locale and charset settings,
resource lookup preconditions, collection wrappers, and date representation.
The P08 report assertion that could observe unordered system properties is
ignored in the pinned test. The answers add no verified flaky failures.

Receipts are under
[`caller-screen-20261209-v3`](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/).
The runner and monitor remained active. Deferred inventory groups, invalid
model responses and blocked experiments are separate from the answered manual
questions.

## December 9 caller campaign blocker wake at 21:56 UTC

The wake covered 12 P07 Commons Lang receipts at revision `fad946a1d794`.
Offline replay matched 68 saved caller excerpts to pinned Git blobs and
found method documentation in all 12 inputs. The preflight verified 62
original evidence files against their captured hashes.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T215652057605Z/events.json) ·
[Offline replay and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T215652057605Z/triage-preflight.json).

| P07 receipt | Triage |
| --- | --- |
| `Reader.reset()` (`d6e6c82380a3ee16e6cb`) | The quote starts at StrBuilderTest line 1709 and cites the call at 1718. |
| `Byte.valueOf(byte)` (`29810baae4fe88b04814`) and `Short.valueOf(short)` (`9f93c0834e5a3e4466be`) | The ArrayUtilsTest quotes start at lines 3691 and 3750, and cite 3693 and 3752 respectively. |
| `Character.valueOf(char)` (`4b823ad254faa25fb6b7`) | The model joins six nonconsecutive CharRangeTest assertions. |
| `Class.getMethod(String, Class[])` (`5c361d6638188b901bf9`) | The quote starts at ClassUtilsTest line 1130 and cites the assertion at 1131. |
| `Integer.toHexString(int)` (`e37cd6e782f872923f49`) | The quote joins a field initializer at RecursiveToStringStyleTest line 34 with two assignments at lines 89–90. |
| `Class.getField(String)` (`3edef5cf12d5e27e1f9d`) | The model hit its 360-token limit. The existing bounded retry allows 720 tokens. |
| `Reader.ready()` (`47391dc9d7408a571486`) and `Class.getComponentType()` (`c6e0bf9978e7b7fd758b`) | Both screens passed. Both assessments omitted their required reason. The rejected `Reader.ready()` reply contains a question about the concrete reader implementation. Its disposition remains `assessment_error` pending a valid assessment. |
| `Class.newInstance()` (`d4407a98df3e6a4e4335`) | The assessment used the supplied passage ID but joined the opening description to the return tag across intervening deprecation text. A valid contiguous citation or a focused escalation is pending. |
| `Writer.write(char[])` (`84fc350550cceb87c714`) | The current saved model assessment is `no_legal_variation`. Its reason and quotation pass structural validation. |

The screen repair now prefers a short single-line downstream quote and
explicitly rules out joining separate assertions. Assessment repairs can
address a missing reason and a bad citation in either order, with one retry
per error type and both corrections retained in the second request. Offline
replay exercised all seven screen retry routes, both assessment repair
orders, and rejection of a repeated citation error. All retries used
stand-in replies. The six anchor screens, one truncated screen, and three
assessments await fresh local-model replies on a regular pass through P07.
[Retry code](search/screen_caller_assumptions.py).

The explicit `Character(char)` escalation (`4e18e6b0b91a6374ceab`) has a
saved manual answer. `ToStringBuilder.reflectionToString` delegates to the
reflection builder, which uses the default style for this call. The fixed
style supplies brackets and the field-name separator. The reflection path
iterates declared fields and excludes static fields. On Temurin 11.0.33+10,
the constructor stores `A` in the sole eligible instance field, `value`.
Field order cannot affect the asserted `[value=A]` suffix under those
conditions. The reflection requires access to that field. The pinned source
anchors are `ToStringBuilderTest.java:102–104`, `ToStringBuilder.java:150–152`,
`ToStringStyle.java:272–282`, `ReflectionToStringBuilder.java:499–520,536–550`,
and `Character.java:7899,7917–7919`. Offline replay verified the source hashes
in the manual receipt and surfaced the answer alongside the model escalation.
[Manual disposition](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/4e18e6b0b91a6374ceab/manual-review.json).

The live monitor and receipts showed the existing runner advancing through
P14. This wake started no runner and produced no live model decisions,
controlled subject outcomes, or verified flaky failures.

## December 9 caller campaign blocker wake at 22:02 UTC

The wake covered 12 P07 Commons Lang screening errors at pinned revision
`fad946a1d79486c5118a596e8ac67ef7d5189070`. Offline replay matched 43 saved
caller excerpts to pinned Git blobs and verified all 49 original evidence
file hashes. The saved prompts omitted blank lines. Current retry prompts
preserve them and present a single-line citation instruction.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T220200091054Z/events.json) ·
[Replay and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T220200091054Z/triage-preflight.json).

| P07 receipt | Saved response issue |
| --- | --- |
| `String(char[])` (`fab7af8eb9d7dae48731`) | Joins assertions at lines 542, 557, 570 and 571. |
| `String.indexOf(int)` (`eb6019474cb51a2e83ad`) | The quote begins at 1884 and cites 1885. |
| `String.indexOf(String)` (`94312053000765a93b4d`) | Omits intervening source between lines 124 and 127. |
| `String.lastIndexOf(String,int)` (`c05411c291858babe7b4`) | The response reached its 360-token limit. The existing bounded retry allows 720 tokens. |
| `String.replaceAll(String,String)` (`b34e65cfadcf5c46dacf`) | The second quoted replacement contains `202003` where line 126 has `2003`. |
| `String.substring(int)` (`6ff4998e1e1133c2e8f2`) | The quote begins at 619 and cites 622. |
| `String.toCharArray()` (`e5d286188a64cac0e653`) | The quote begins at 477 and cites 479. |
| `String.valueOf(char)` (`78fa918d74e06548daa5`) | The quote starts at 1244, omits that line's trailing comment and cites 1245. |
| `StringBuffer.toString()` (`6832e00147d36aa8f741`) | The quote begins at 190 and cites 192. The override inherits method documentation. |
| `StringBuilder.append(String)` (`46f644be5c50a1dc9997`) | The quote begins at 139 and cites 140. The override inherits method documentation. |
| `StringBuilder.toString()` (`fff9577e7a974cc39e59`) | The quote begins at 217 and cites 219. The override inherits method documentation. |
| `System.setProperties(Properties)` (`0afcf10479b31fc398d5`) | The quote begins at 67, cites 69, skips the `try` line and inserts a `test:` prefix. |

The 11 quote retries now request one exact substring from a printed source
line that demonstrates the dependency. The length retry uses the same
citation guidance. Validation still requires the model's quote to match
the pinned source at the cited line. The three declaration-only inputs now
have the applicable `AbstractStringBuilder` method comments extracted from
Temurin 11.0.33+10. The screening prompt names the documentation origin,
and implementation lookup uses the concrete override's declaration.
The existing supplemental entry was preserved. Replay exercised all 12
retry routes with stand-in replies.
[Retry code](search/screen_caller_assumptions.py) ·
[P07 supplemental contracts](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P07.jsonl).

The existing runner continued through P14. The model endpoint was
unreachable inside this run's sandbox. On the next regular P07 pass with
the updated tooling, all 12 batches need fresh local-model decisions.
None of the 12 receipts contained an explicit manual-review request. This
wake left the original screening errors pending and produced no new
controlled test outcomes or verified flaky failures.

## December 9 caller campaign blocker wake at 22:07 UTC

The wake covered 12 P07 Commons Lang receipts at pinned revision
`fad946a1d79486c5118a596e8ac67ef7d5189070`. Offline replay matched 29 saved
caller excerpts to pinned Git blobs and verified 56 original evidence file
hashes. Each receipt contained versioned method documentation.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T220739097778Z/events.json) ·
[Replay and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T220739097778Z/triage-preflight.json).

| P07 screening receipt | Saved quote failure |
| --- | --- |
| `System.setProperty(String,String)` (`03d01eb21d7e7a8b5516`) | Skips the blank line at 596. |
| `Throwable.toString()` (`4673dad589a7bf7ee290`) | Joins assertions at 37 and 43. |
| `Method.getGenericParameterTypes()` (`bfcfa04c4c9ce892a18c`) | Starts at 408 and cites 409. |
| `CharBuffer.put(String)` (`4c6f0729f26cb5bc2d45`) | Starts at 1997, cites 1998 and skips the blank line at 1999. |
| `CharBuffer.read(CharBuffer)` (`4914093298ed116814e8`) | Starts at 170 and cites 171. |
| `CharBuffer.wrap(CharSequence)` (`460416ab47e51217d4b2`) | Starts at 120, cites 124 and omits blank lines. |
| `Charset.forName(String)` (`024ace1b0827c783bb71`) | Starts at 2412 and cites 2413. |
| `DateFormat.setTimeZone(TimeZone)` (`ca143756d6fda2ba8fdc`) | Skips the blank line at 1392. |
| `DecimalFormatSymbols.getGroupingSeparator()` (`6247b6da7394408614cf`) | Starts at 1047 and cites 1050. |

The existing retry path supplied the current one-line exact-quote instruction
and preserved the numbered pinned source for all nine batches in offline
checks with stand-in replies. The original candidates still fail validation.
No implementation tracing was opened for these screening errors.

Assessment prompts now ask for a nonempty reason first. The validator preserves
an explicit manual question when a reply omits its reason and records the
question as the reason's source. It still requires a separate reason for model
conclusions. The saved `BigInteger(String,int)` reply (`51d8c1e83ff383258d9b`)
has a matching citation and no reason. A stand-in reply exercised the bounded
reason retry while preserving its original request and response.
[Assessment tooling](search/screen_caller_assumptions.py).

| P07 explicit manual question | Disposition |
| --- | --- |
| `Array.newInstance(Class,int)` (`749aeccbc669949f76ea`) | The saved raw reply explicitly asked about zero-length array class and Commons Lang's type check. The API specifies the array's component type and length. The caller obtains the array class, and the pinned helper unwraps that component class before classifying it. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/749aeccbc669949f76ea/manual-review.json) |
| `Proxy.newProxyInstance(ClassLoader,Class[],InvocationHandler)` (`7426d3e40ab47183d53b`) | The original review missed the second factory call. The shared handler uses reference identity for `equals`, so assertions at 479–480 require distinct objects. The Proxy method's return clause leaves per-call freshness implicit. Temurin 11.0.33+10 invokes a constructor on every successful call, and that constructor API specifies a new object. The answer records wording that would make freshness explicit and leaves any contract-preserving alternate unestablished. [Corrected receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/7426d3e40ab47183d53b/manual-review.json) · [Archived original](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T220739097778Z/proxy-manual-review.original.json) |

An isolated replay loaded both answers through the normal question-matched
assessment path. Campaign receipts continued advancing through P14. This
sandbox could not reach the model endpoint, and no duplicate runner was
started. The next normal P07 pass can pick up the two saved answers, retry
the nine screen batches and request a fresh BigInteger assessment reason.
This wake produced zero new model decisions, subject test runs or verified
flaky failures.

## December 9 caller campaign blocker wake at 22:12 UTC

The wake listed 12 Commons Lang (P07) incidents at pinned revision
`fad946a1d79486c5118a596e8ac67ef7d5189070`. Offline replay verified 41
caller excerpts against pinned Git blobs and checked 65 original evidence
hashes before and after triage.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T221247263086Z/events.json) ·
[Validation and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T221247263086Z/triage-preflight.json).

| Screening receipt | Saved response issue |
| --- | --- |
| `Format.parseObject(String)` (`2a424d1751a03f123ddf`) | Skips lines 287–288 between the call and the comparison. |
| `ParsePosition.getIndex()` (`95f4ab1ad2e4212327d9`) | Joins disjoint branches and skips intervening lines beginning at 208. |
| `SimpleDateFormat.set2DigitYearStart(Date)` (`01de92ee61693ddc4c42`) | The quote begins at 223 and cites 224. |
| `ArrayList(Collection)` (`e8a5f330b92aae7fc03f`) | The quote begins at 162 and cites 163. |
| `Collection.add(Object)` (`5199e4639ce0887d0c36`) | The quote begins at 492 and cites 494. The original input contained class documentation only. |
| `EnumSet.of(Enum)` (`2011f60e27109160b888`) | The reply stopped at the token limit in the middle of a quote. The original input contained class documentation only. |

The two class-only inputs now have exact method Javadoc from Temurin
11.0.33+10 with archive entry hashes, declaration locations and verified
type erasure. Offline stand-ins exercised all six existing screen retry
paths. The anchor retries supplied the short exact-quote instruction and
the truncation retry raised the output budget to 720 tokens. All six need
fresh local-model screening. No implementation trace was opened for them.
[P07 supplemental contracts](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P07.jsonl).

For `CharBuffer.toString()` (`9cbee974e95fc77c840a`),
`SimpleDateFormat.toPattern()` (`f3cf6c907bfbf640bdc2`) and
`BitSet.nextSetBit(int)` (`c4158db7db7a6c2a7e52`), the original assessment
replies omitted a reason. Offline replay confirmed that the validator asks
for a reason and leaves the assessment pending when the reply still omits
one. Each needs a fresh model assessment.

| Explicit manual question | Disposition |
| --- | --- |
| `MessageFormat.applyPattern(String)` (`9f65ac0dd2feeb3c4298`) | Recovered the model's question from the original reply using the current validator. The JDK parses and canonicalizes the input, and `toPattern()` explicitly allows reconstruction to differ from the applied string. The test compares two formatters' output and reconstructed patterns at lines 380–387. The model cited the call at line 401 and did not show a dependency on preserving the original string. Further analysis needs a fresh model assumption anchored to the comparison. An isolated replay confirmed the normal assessment path reads the question-matched answer. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/9f65ac0dd2feeb3c4298/manual-review.json) |
| `MessageFormat.setLocale(Locale)` (`3591067c859a063c7e5b`) | Verified the existing answer against the pinned caller and JDK hashes. The caller sets locale before applying the pattern, and the pinned implementation uses the configured locale when creating subformats. No behavior change at fixed inputs was justified. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/3591067c859a063c7e5b/manual-review.json) |
| `Calendar.get(int)` (`a61eca24fa0e6de6dfa8`) | Verified the existing answer against the pinned caller and JDK hashes. Calendar field computation can normalize values in lenient mode and reject invalid values in strict mode. The helper reads fields across successive `add` calls. The driver for this helper is commented out at lines 584–592, so the cited path supplies no active test outcome. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/a61eca24fa0e6de6dfa8/manual-review.json) |

The existing runner advanced through P14 during triage. Its model endpoint
was unreachable from this sandbox, and no duplicate runner was started.
The next normal P07 pass can use the staged documentation and saved
manual answer and retry the nine outstanding replies. This wake produced
zero new model decisions, subject test runs or verified flaky failures.

## December 9 caller campaign blocker wake at 22:17 UTC

The wake named 12 P07 Commons Lang receipts at revision
`fad946a1d79486c5118a596e8ac67ef7d5189070`. Offline replay matched 34
caller excerpts to pinned Git blobs and verified 61 original evidence hashes.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T221755568579Z/events.json) ·
[Replay and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T221755568579Z/triage-preflight.json).

| Screening receipt | Saved source quote issue |
| --- | --- |
| `GregorianCalendar.add(int,int)` (`5324846297095bee813c`) | The quote starts at 180 and cites 183. |
| `HashSet.add(Object)` (`a98f07a13b74ad98b24c`) | The quote starts at 85 and cites 86. |
| `Iterator.next()` (`2358bf82908649c51170`) | The quote starts at 270 and cites 271. |
| `Iterator.remove()` (`094af959f61e213d400c`) | The quote starts at 271 and cites 272. |
| `List.add(Object)` (`ec9b72e16aead991f45f`) | The quote starts at 75 and cites 76. |
| `List.addAll(Collection)` (`821c16e5fa5db3718829`) | The quote starts at 163 and cites 164. |
| `Locale.getDisplayName()` (`e1d489d07c1e4b7bc558`) | The quote starts at 41, cites 42 and omits the end of line 43. |
| `Locale.toString()` (`cc8ec083e26199c7d47b`) | The quote skips the branch boundary at 188 and joins a third assertion from elsewhere. |

The existing exact-quote retry was exercised on all eight saved batches
with offline stand-ins. The original quotes still fail validation. Exact
method Javadoc from Temurin 11.0.33+10 now supplements the class-only inputs
for `HashSet.add(Object)`, `List.add(Object)` and the two-argument
`EnumSet.of(Enum,Enum)`. The supplements preserve source hashes and
declaration lines and document the generic type erasure. The next regular
P07 pass needs fresh model quotes for the eight rejected batches and can
rescreen the EnumSet selector with the newly supplied method contract.
[P07 supplemental contracts](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P07.jsonl).

The saved `List.remove(int)` assessment (`6c5d1d1de7aeaba6f6ee`) cites
a matching contract passage and omits its rationale. Offline replay
confirmed that the normal bounded retry requests a reason and leaves an
assessment pending if the second reply still omits it.

| Explicit manual question | Disposition |
| --- | --- |
| `EnumSet.of(Enum,Enum)` (`e71a1df900cb838e29e8`) | Verified the existing answer. The API specifies enum declaration order for iteration. The caller combines ordinal bits with OR, so argument-order traversal would yield the same mask. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/e71a1df900cb838e29e8/manual-review.json) |
| `Locale.getDisplayName()` (`f364db5997fc901cc77d`) | Verified the existing diagnostic-only answer. The no-arg method uses the default display locale. The overload collects nonempty language, script, country, variant and Unicode-extension names in that order, then uses locale-resource patterns for the main name and qualifiers, with a fallback if the display-name pattern is missing. The parser input at line 275 uses the time-zone display name. The locale display name goes into the assertion message at line 276. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/f364db5997fc901cc77d/manual-review.json) |
| `Locale(String)` (`816a6afcf2ba4303fd76`) | Recovered the explicit question from the saved rejected reply using the current validator. The pinned constructor and `BaseLocale` path lowercase the language and handle the legacy `he`, `yi` and `id` aliases. The caller's `udm` and `tet` values survive this path unchanged. The helper and the equality reference use the same constructor. The saved answer includes the pinned caller, helper and JDK source hashes. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/816a6afcf2ba4303fd76/manual-review.json) |

An isolated assessment replay loaded all three question-matched manual
answers. The live receipts continued advancing through P14. This sandbox
could not reach the model endpoint, and the existing run resumed at P10.
This wake started no duplicate runner and produced zero new local-model
replies, controlled subject runs or verified flaky failures.

## December 9 caller campaign blocker wake at 22:23 UTC

The wake covered 12 Commons Lang receipts at pinned revision
`fad946a1d79486c5118a596e8ac67ef7d5189070`. Offline replay checked 15 caller
excerpts against pinned Git blobs and verified the hashes of 67 original
evidence files before and after the changes.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T222303925805Z/events.json) ·
[Replay and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T222303925805Z/triage-preflight.json).

| Screening receipt | Saved quote issue |
| --- | --- |
| `TimeZone.getTimeZone(String)` (`2b6f8bca14da07dbff88`) | The quote omits the blank line at 77. |
| `CountDownLatch.await()` (`655bb0c4a5c4ad577767`) | The quote begins at 349 and cites the call at 352. |
| `ExecutorService.awaitTermination(long,TimeUnit)` (`b5d7d00465dc78796586`) | The quote begins at 118 and cites 119. The reply also claims the test reads the Boolean, although the call is a statement. |
| `Future.get()` (`21e8374c07dab9ebe9a4`) | The quote begins at 115 and cites the assertion at 116. |
| `AtomicLongArray.addAndGet(int,long)` (`3d5d29d76da911e3d531`) | The quote includes the printed line numbers and skips the blank line at 284. |

All five originals still fail validation. The existing retry requests a short
exact quote. It now explicitly asks the model to check whether the caller
reads the returned value or relies on a side effect. Offline stand-ins
exercised all five retry routes. The normal P07 pass needs fresh model
decisions for these batches. [Screening code](search/screen_caller_assumptions.py).

| Assessment receipt | Triage |
| --- | --- |
| `Locale.toString()` (`8cb1cdb08bca7e0b8bfc`) | The prompt used 16,355 of 16,384 tokens, leaving 29 for the reply despite a budget of 1,800. The assessment now uses the existing compact contract formatter and validates new citations against the text sent. Replay reduced the serialized contract list from 38,832 to 2,417 bytes while retaining the exact method text, caller anchor and implementation excerpt. Live completion remains unverified. |
| `Map.put(Object,Object)` (`975ba27b4296cd11de9c`) | The response cited a method sentence under a class-only passage ID. Added the pinned Temurin 11.0.33+10 method Javadoc with its source hash and the verified erasure of unbounded `K` and `V`. Replay confirmed the saved candidate triggers a rescreen with the new contract. The original anchor shows the calls as statements, so the next screen must distinguish mapping effects from the discarded return value. [Supplemental contract](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P07.jsonl) |
| `TimeZone.getDisplayName()` (`5e32da0ce51bdde445ae`) and `ExecutorService.shutdownNow()` (`742c48e2dcabb036cf3e`) | Both replies omit a rationale. Replay confirmed that the existing bounded retry asks for one and keeps the assessment pending when the next reply still omits it. Both need fresh model assessments. |

| Explicit manual question | Disposition |
| --- | --- |
| `Map.Entry.setValue(Object)` (`1a8444751904636f7680`) | Verified the existing answer against the pinned caller and implementation hashes. The receiver is a standalone `MutablePair`. Updating its right component changes the equality and hash calculations for the fixture. There is no backing map in the cited test. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/1a8444751904636f7680/manual-review.json) |
| `TimeZone.getDisplayName(Locale)` (`eb11186419f7f38bb549`) | Verified the existing answer and its source hashes. The contract specifies a localized standard time name and the GMT-offset fallback. The test passes the result into Commons Lang's parser, whose acceptance is outside that contract. The receipt identifies no concrete legal alternate that breaks the round trip. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/eb11186419f7f38bb549/manual-review.json) |
| `ExecutorService.isShutdown()` (`f23f8c0ac5ea490dc49d`) | Recovered the focused question from the saved response with the existing validator. The fixture creates an owned scheduled executor. The first semaphore shutdown calls `shutdownNow()` on that executor, and the pinned JDK advances it to STOP before returning. The inherited state query is then true. The semaphore keeps a supplied shared executor out of this shutdown branch. Saved the question-matched answer with caller, library and JDK source hashes. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/f23f8c0ac5ea490dc49d/manual-review.json) |

An isolated assessment replay loaded all three manual answers. The live
runner continued through P14. Its loopback endpoint was unreachable from
this sandbox. This wake started no runner and produced zero fresh model
replies, controlled subject runs or verified flaky failures. The next
regular P07 pass can load the saved answers, run six screens and retry
the three pending assessments.

## December 9 caller campaign blocker wake at 22:28 UTC

Triaged all 12 events. Offline checks matched 15 caller excerpts to their
pinned Git blobs and verified 53 original receipt hashes before and after
the changes. The inventory and contract additions are keyed to the pinned
subject revisions. [Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T222812377086Z/events.json) ·
[Replay results and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T222812377086Z/triage-preflight.json).

| P07 event | Triage |
| --- | --- |
| Four ownerless constructor groups | Verified all 64 pinned sites as anonymous-class constructions. The counts are 60 with no arguments, one with `Class`, two with `String`, and one with `Map`. The synthesized constructors belong to the anonymous subclasses. Staged digest-bound resolutions that classify the four groups as out of scope when the exact inventory groups match. Offline replay also rejected a modified group. [Inventory resolutions](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/inventory-resolutions/P07.jsonl) |
| `Executors.newSingleThreadExecutor()` | The saved reply supplied a contract citation but omitted the assessment reason. Offline replay exercised the existing reason repair and kept the assessment pending when the stand-in repeated the omission. The next assessment needs a fresh model rationale grounded in the caller's assertion. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/79aa06a010eaf12cbc27) |
| `ScheduledThreadPoolExecutor.getExecuteExistingDelayedTasksAfterShutdownPolicy()` | Recovered the explicit question from the incomplete model reply using the current validator. In the pinned fixture, `TimedSemaphore` constructs its own executor, sets its delayed-task policy to false, and exposes that executor through `getExecutorService()`. The pinned JDK setter stores the configured value and the getter returns it. Saved and replayed the question-matched answer. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/d28453d99997117abc63/manual-review.json) |
| `Pattern.matcher(CharSequence)` | The original HTTP 400 has no saved response body. Offline replay reduced the serialized contract list from 47,443 to 1,269 bytes with the existing assessment compaction, retaining the caller anchor, method passage and implementation excerpt. Assessment requests now save up to 4,096 bytes of the server's diagnostic on HTTP errors. An offline HTTP 400 verified that the diagnostic is saved and the assessment remains retryable. The original cause and live completion remain unresolved. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P07/e022efd8f41a04e0986c) |

| P08 event | Triage |
| --- | --- |
| `Collections.singletonList(Object)` | The model's multiline quote skips the handler setup at lines 97–100 and the next blank line. The saved input also lacks the exact method contract. Added the pinned method Javadoc, which specifies an immutable list containing the sole supplied object. Offline replay verified that the next screen receives this contract and the exact-quote retry instruction. A fresh model screen is pending. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/06e06e49982b304d48f8) |
| `System.getProperties()` | Verified the existing question-matched answer and its source hashes. The properties order is unspecified, and the formatter passes the entries to its template. The cited XML equality test is ignored in the pinned source. [Manual receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/c57b100b36858523f32f/manual-review.json) |
| Three `Arrays.asList(Object[])` questions | Verified each existing answer and its caller and JDK source hashes. The pinned JDK specifies a fixed-size list backed by the supplied array, and its indexed view and traversal preserve array index order. The three original screening inputs supplied only class documentation. Added the exact method passage for the next screening pass and retained the original assessments and manual answers. The cited broadcast test checks both queues, the random dispatcher test checks delivery to either queue, and the extension filter test checks membership. [Broadcast receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/10e4a2ea61f80fd01ae4/manual-review.json) · [Random receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/e72ecd39128ebd1e0ac6/manual-review.json) · [Filter receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/cb6eacc801eb8b3a8d15/manual-review.json) |

The five question-matched answers loaded in isolated replay. The next regular
P07 and P08 passes can apply the new inputs and refresh the project summaries.
The live monitor and receipt log showed the existing runner advancing through
P14. Its loopback model endpoint was unreachable from this sandbox. This wake
produced zero fresh model decisions, controlled subject runs or verified flaky
failures. [P08 supplemental contracts](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P08.jsonl).

## December 9 P08 caller campaign blocker wake at 22:33 UTC

Triaged all 12 events against pinned EasyBatch revision `4761ba5aa1cc` and
Temurin 11.0.33+10. Offline replay checked 19 caller excerpts against Git and
verified 86 original evidence hashes before and after replay. Seven saved
manual answers matched their questions and source hashes. The monitor now
checks those sidecar receipts against the project, selector, revision and
question before queuing an assessment wake. The recorded model-request counts
are preserved. An offline snapshot skipped all seven answered events and
retained the five validation errors from this wake.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T223352344126Z/events.json) ·
[Replay and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T223352344126Z/triage-preflight.json).

| Manual escalation | Verified disposition |
| --- | --- |
| `Arrays.asList(Object[])`, EngineImplTest | The array-backed view preserves input order. Skipping and limiting are checked against payload positions at lines 362 and 384–385. The tests leave the list and array contents untouched. [Answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/4985d6729af2fa408359/manual-review.json) |
| `Arrays.asList(Object[])`, ValidationPipelineTest | The fixed-size view contains the supplied validators. The test checks the returned errors at lines 79 and 90. Its stubs make both orders produce those results, and it exercises no write-through. [Answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/a43c467123ec45f23bff/manual-review.json) |
| `Arrays.asList(Object[])`, IterableMultiRecordReaderTest | The chunk assertions check the supplied payloads in array index order. They require ordered reads. The list allows element replacement and has fixed size. [Answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/2ac2497fca7692f48760/manual-review.json) |
| `Collections.singletonList(Object)`, FilterChainTest | The contract supplies an immutable one-element list containing the original `filter1`. The test observes the configured filter's behavior twice and exercises no mutation. [Answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/cb730dea4d5913552725/manual-review.json) |
| `String.toUpperCase()`, ObjectMapperTest and FlatFileIntegrationTest | The Javadoc specifies `toUpperCase(Locale.getDefault())`, including Turkish dotted uppercase I for lowercase `i`. The pinned inputs are `MALE`, `Web` and `Phone`. A standalone root/Turkish/root Temurin probe returned `MALE/WEB/PHONE` in all three runs and changed the synthetic `title` control from `TITLE` to `TİTLE` under Turkish. This demonstrates a configuration effect in the control. [Mapper answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/a08072ab9b9c23d121dd/manual-review.json) · [Flat-file answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/37044bd864e8de47313d/manual-review.json) · [Probe](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261209T223352344126Z/locale-probe.txt) |
| `DateFormat.format(Date)`, ObjectMapperTest | The final one-argument method delegates to the concrete formatter. `yyyy-MM-dd` sets fields and separators. The default FORMAT locale, calendar, symbols and time zone can affect the literal date string the caller compares. The receipt establishes a configuration dependency. A fixed-configuration alternative remains unestablished. [Answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/235c615d5704acd3aed6/manual-review.json) |

The pinned method passages for both collection factories were already added
during the 22:28 wake and are available for the next P08 screen.
[Supplemental contracts](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P08.jsonl).

| Pending validation | Replay result |
| --- | --- |
| `Object.toString()` | The model joined assertions at lines 73, 75 and 81 into a consecutive quote and changed the receiver in the last assertion. The batch remains at the screening gate. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/ed8f0af03d3714ba123e) |
| `String.getBytes()` | The quoted declaration starts on line 39, while the model cited line 40. The batch awaits an exact model citation and source-anchored assumption. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/6189ade7663dfeb566e4) |
| `ByteArrayInputStream(byte[])` | The quote skips `p1.next()` at line 42. The shown example has a commented-out test annotation. The batch awaits a fresh screen. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/1b251010d5e36768511a) |
| `SimpleDateFormat(String)` | The model's quote skips the two `@see` tags and joins nonconsecutive text. Its rationale also relies on downstream parsing. The assessment needs a contiguous citation and evidence that covers the parse dependency, or a focused question. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/fada892e3bd8acc240c0) |
| `Calendar.getTime()` | The model removed a stray double quote after `Epoch` that is present in both the pinned Javadoc and the supplied passage. The assessment needs an exact citation and a fresh model decision. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/944000f2d06a31d83226) |

The existing one-line caller quote retry was exercised on all three screening
errors. Assessment retry feedback now asks the model to copy from the supplied
contract text, preserve punctuation and check whether the quote covers
downstream dependencies. Replaying the original invalid replies kept all five
rows pending. The existing runner and monitor continued in P14. The local
model endpoint was unreachable from this sandbox. The next regular P08 pass
can retry the three screens and two assessments. The monitor change takes
effect when its process next starts. This wake produced zero fresh model
decisions, controlled subject runs or verified flaky failures.

## December 10 P08 caller campaign blocker wake at 01:44 UTC

Triaged all 12 events against Easy Batch revision
`4761ba5aa1ccbf02c9a34c656b7ef4c466f1cbe3` and Temurin
`11.0.33+10`. Offline replay checked the caller excerpts against their
pinned Git blobs and verified that 79 saved files retained their hashes.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T014418336520Z/events.json)

### Pending local-model replies

The five screen responses quoted consecutive source lines but cited the API
call line, one line after the quote began. Offline replay confirmed that the
existing retry asks for one short exact substring at the printed line number
and still rejects the original responses. All five remain at the screening
gate.

| API and caller | Cited line | First quoted line |
| --- | ---: | ---: |
| `File.createNewFile()` in `FileRecordWriterTest` | 63 | [62](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/fb21505ab641f5a552f7) |
| `File.getAbsolutePath()` in `FileRecordReaderTest` | 78 | [77](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/ac213154db8da0206a17) |
| `File.mkdir()` in `FileRecordReaderTest` | 62 | [61](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/7a781821c56f884a1847) |
| `Class.getResource(String)` in `XmlRecordMapperTest` | 135 | [134](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/cd8bb900d032113cef22) |
| `Class.getResourceAsStream(String)` in `JsonRecordReaderTest` | 137 | [136](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/1a7115dc6ecad54c8b0e) |

The `StringBuilder.append(boolean)` assessment omitted its required
`reason`. Its original screen received class documentation and an
undocumented override. Added the inherited `AbstractStringBuilder.append(boolean)`
Javadoc from lines 691–702 to the revision-bound P08 supplemental contracts.
It specifies appending the characters of `String.valueOf(boolean)` and
returning the same builder. Verified that the contract index supplies the
passage to the next screen and that the old candidate qualifies for
rescreening. Assessment remains conditional on that screen.
[Rejected assessment](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/de64fc8e7a2a7709615f)
· [Supplemental contracts](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P08.jsonl)

### Explicit manual escalations

The monitor's current answer check recognized all six saved manual reviews.
Each matches the exact question and revision, and all recorded caller and JDK
source hashes verified. The pinned parent POM configures Java 6 compilation
and Surefire 2.18. The pinned tree has no module descriptor, so the configured
tests use classpath fixtures. Runtime packaging was checked from the pinned
configuration and fixture paths.

| Escalation | Verified disposition |
| --- | --- |
| `File.getAbsolutePath()`, `FileMultiRecordReaderTest` | The test builds a temporary-directory fixture and appends `Utils.FILE_SEPARATOR`, which comes from `file.separator`. The Javadoc specifies a system-dependent absolute pathname. Canonicalization and safety of arbitrary concatenation are outside that guarantee. The saved answer identifies a filesystem precondition for this caller. [Answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/a7eb207966c8759e589d/manual-review.json) |
| `Class.getResource(String)`, `FlatFileIntegrationTest` | A non-null result requires lookup to find a URL-addressable resource. The contract allows null for missing resources, URL lookup failure, applicable named-module encapsulation, or denied access. The leading-slash CSV names refer to tracked test resource roots. The test also requires a URL convertible to a file URI. [Answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/04d0c37eb6d1aea63bdf/manual-review.json) |
| `Class.getResource(String)`, `FlatFileMultiRecordReaderTest` | `/complaints.csv` is tracked at the flat-file test resource root. The configured classpath launch uses the unnamed module, so a named-module package opening is unnecessary. [Answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/65738b99fbbef0f16282/manual-review.json) |
| `Class.getResource(String)`, `FlatFileRecordReaderTest` | `/tweets.csv` is tracked at the flat-file test resource root. The configured launch has no named resource module or `opens` declaration to check. [Answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/2f533733d1731727d198/manual-review.json) |
| `Class.getResourceAsStream(String)`, `XmlRecordMapperTest` | The XML inputs passed to the Scanner helper are tracked at the XML test resource root. Their leading slashes select root-relative names. The saved answer identifies classpath publication and access as fixture preconditions. [Answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/fa0507bbf5f057676cfd/manual-review.json) |
| `Class.getResourceAsStream(String)`, `XmlRecordReaderTest` | The pinned JDK checks the selected module and relevant package openness on the named-module path. On the unnamed-module path it delegates the resolved name to the defining loader or system resource lookup. The pinned XML fixtures use the latter classpath route. [Answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/5a603dcbb3079093500f/manual-review.json) |

The existing campaign log and monitor counts continued advancing during
triage. The compute-node model endpoint was unreachable from this session,
and the recorded runner PIDs were outside the visible process namespace.
No duplicate runner was started. The next normal P08 pass needs five
screening retries and a fresh screen for `append(boolean)`, followed by
assessment if it passes the gate. This wake produced zero fresh model
decisions, controlled subject runs, or verified flaky failures.


## December 10 P08 caller campaign blocker wake at 01:49 UTC

Triaged all 12 wake events against Easy Batch revision
`4761ba5aa1ccbf02c9a34c656b7ef4c466f1cbe3` and Temurin `11.0.33+10`.
Compared saved caller excerpts with pinned Git blobs and verified 63 original
wake and receipt files by SHA-256 after staging the updates.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T014926018912Z/events.json)

### Pending model screens and corrected inputs

All eight saved screen replies still fail the exact-source gate. Seven quote
consecutive lines starting before the cited line. The `ResultSet.getInt(int)`
quote moves a blank line and has no contiguous match in its supplied excerpt.
Offline replay verified that the existing retry path asks for one short verbatim
quote at its printed line number for every affected batch.

| API | Cited line | First quoted line |
| --- | ---: | ---: |
| `StringBuilder.append(String)` | 89 | [88](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/fcec5eb22dd700e0b210) |
| `StringBuilder.toString()` | 106 | [96](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/e668dd485eb548a69a77) |
| `URL.getFile()` | 135 | [134](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/099b8831f330e0ddaeba) |
| `URL.toURI()` | 269 | [268](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/83467039320d29a68355) |
| `ResultSet.getInt(int)` | 79 | [No consecutive match](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/fba3b356045e915fdb26) |
| `Scanner(InputStream)`, XStream XML helper | 109 | [108](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/ed491c894b6a9db52b87) |
| `Scanner.next()` | 139 | [138](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/d6feea71a2b6d63b0176) |
| `Scanner.nextLine()` | 89 | [88](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/a8ca31a189ac9cfd27ee) |

Added revision-bound inherited Javadoc from `AbstractStringBuilder` for
`append(String)` (515–532), `append(int)` (760–771), and `toString()`
(1523–1532). The original inputs had class documentation and undocumented
overrides. The campaign contract index loads all three new passages.
The saved `append(int)` assessment chose `no_legal_variation` without a reason
and still fails validation. Its caller must be screened again with the
method contract. Any further assessment depends on the new screen.
[Supplemental contracts](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P08.jsonl)
· [Rejected assessment](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/13ade9a1ea26e29cf82c)

### Explicit manual escalations

- `Date.valueOf(String)` uses the JVM default time zone on the pinned path
  through the date-field constructor and `java.util.Date`. A standalone JDK
  probe for `1990-12-12` returned `660960000000` in UTC and `660981600000`
  in America/Chicago. The subject assertion compares with another date
  constructed at runtime and supplies no fixed epoch value. Verified the saved
  answer and its source hashes.
  [Existing answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/dbb7dfd98715f837a215/manual-review.json)
- `Scanner(InputStream)` in `HtmlReportFormatterTest` decodes with the default
  charset. `hasNextLine()` preserves position and `nextLine()` advances in
  input order while omitting the separator. The caller concatenates those lines.
  The pinned method is annotated `@Ignore`. Verified the existing answer and
  its source hashes.
  [Existing answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/0f21dbaea3a76b4fb6c3/manual-review.json)
- `Scanner(InputStream)` in `XmlRecordReaderTest` had a complete
  `manual_review` reply with a specific question and no separate reason.
  Replayed the raw reply through the current validator, which records the
  model question as the reason. Saved the normalized assessment and a
  source-hashed answer. The pinned Scanner token path skips the zero-width
  beginning-of-input delimiter and returns the nonempty decoded remainder
  at EOF. The constructor supplies the default-charset decoder. Read errors
  are treated as EOF, and empty input has no token. A standalone JDK probe
  returned one token for the 159-character pinned XML fixture and a
  15,900-character repetition, and found no token in empty input.
  An isolated run of the normal assessment entry point loaded the saved
  manual disposition without a model request.
  [Raw reply](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/6b238af18b6c429987bb/assessment-v3-response.json)
  · [Recovered assessment](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/6b238af18b6c429987bb/assessment-v3.json)
  · [Manual answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/6b238af18b6c429987bb/manual-review.json)

The shared monitor recorded 3,297 screened entries at wake time and 3,303
during triage. Recorded runner PIDs were outside this session's visible
processes, and the local model endpoint was unreachable from this session.
The next regular P08 pass can retry the eight batches, rescreen
`append(int)`, and refresh the aggregate from the recovered Scanner receipt.
This wake started no additional runner and produced zero new model replies,
controlled subject runs, or verified flaky failures.

## December 10 P08–P09 caller campaign blocker wake at 01:54 UTC

Triaged all 12 events against Easy Batch `4761ba5aa1cc`, EDN Java
`c1d891d6437f` and Temurin `11.0.33+10`. Offline replay checked 16
caller excerpts against pinned Git blobs and confirmed that 79 original
files retained their SHA-256 hashes. Seven manual answers matched their
exact questions, subject revisions and pinned source hashes.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T015433603074Z/events.json) ·
[Replay and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T015433603074Z/triage-preflight.json).

| Explicit escalation | Verified disposition |
| --- | --- |
| P08 `Scanner.next()`, XStream mapper and XML reader | A fresh scanner with the beginning-of-input delimiter returns the decoded nonempty remainder as one token on the pinned path. The delimiter alone cannot supply a token for empty input. `next()` throws `NoSuchElementException` when no token exists. The pinned callers depend on readable resources and the applicable encoding. The stated caller path requires no Scanner change. [XStream answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/3cdf07bafa412cbb3b6a/manual-review.json) · [XML reader answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/66c08b7776e2ec14e66b/manual-review.json) |
| P08 `Context.lookup(String)` | The casts at `JmsIntegrationTest.java:74–75,126–127` require assignment-compatible JMS objects. The lookup contract delegates resolution to the naming provider and gives no object identity or exact concrete class guarantee. The pinned `jndi.properties` selects ActiveMQ and configures queue `q`. [Answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/64801f7dff98e20d7479/manual-review.json) |
| P09 `Arrays.asList(Object[])` | The fixed-size array-backed view traverses elements in array index order and writes element replacement through to the array. `PrinterTest.java:100–102` asserts the outer list order through the printed result. Its inner set and map traversals are distinct from the outer list order. [Answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P09/93230e59084ff6f8a798/manual-review.json) |
| P09 `String.format(String,Object[])` | `%+03d` specifies decimal conversion, an explicit sign and localized zero padding to a minimum width of three. Digits depend on the default FORMAT locale. The pinned caller builds offsets for parsing in a benchmark whose `@Test` annotation is commented out. [Answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P09/ff3e2ac24d515c66edf9/manual-review.json) |
| P09 `Class.getResourceAsStream(String)` | The benchmark passes the stream straight to `InputStreamReader` and needs the classpath resource to be published and accessible. The pinned method allows null for failed lookup, applicable module encapsulation or denied access. [Answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P09/ec3e9791be0c129948c3/manual-review.json) |
| P09 `ClassLoader.getResource(String)` | `ClassLoader.java:1385–1389` allows null when lookup fails, a URL cannot be constructed, the package is closed or access is denied. A URL provides a locator. `URL.java:1151–1165` allows `openStream()` to fail with `IOException`. `IOUtil.java:19–36` handles lookup absence and wraps opening or reading errors. [Answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P09/8298fe77490655dcd9f0/manual-review.json) |

| Tooling or input event | Resolution |
| --- | --- |
| P08 ownerless `.<init>()` | All six pinned sites instantiate source-local anonymous classes. Staged a revision- and inventory-digest-bound resolution. The normal inventory loader classifies the exact group as out of scope on the next P08 pass. [Resolution](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/inventory-resolutions/P08.jsonl) |
| P09 `Reader.read(char[])` | The live aggregate already contains `no_legal_variation`. The saved model reply now includes a reason and a valid citation for the read count and EOF used by `IOUtil.java:47–48`. Replay matched the saved assessment and aggregate. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P09/0fe2b2605e85ce328350/assessment-v3.json) |
| P08 `Scanner.useDelimiter(String)` | The assessment omitted its required reason. Its suggested `Pattern.compile` call is the documented equivalent of the original delimiter call. Isolated replay exercised the reason retry and kept the invalid reply pending. A fresh model assessment is required. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P08/6b31cd0824f96358cc6b) |
| P09 `StringBuilder.toString()` | The candidate cited line 198 for a quote that begins at line 197. Added the inherited `AbstractStringBuilder.toString()` Javadoc from lines 1523–1532 for the fresh screen. It specifies a string snapshot of the builder's current character sequence. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P09/ccf228c3a71964831360) · [Supplemental contract](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P09.jsonl) |
| P09 `URI.create(String)` | The model's quote skips the intervening `p.close()` at line 31. The existing retry asks for one short verbatim quote at its printed line number. Both P09 candidates remain at the caller-assumption gate pending fresh screens. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P09/c5f2f80a0bb5ec7b4d80) |

The monitor now rechecks queued events against the latest blocker snapshot
at dispatch. Offline replay discarded a resolved assessment, refreshed
the receipt for a still-pending issue and skipped dispatch when the queue
contained only a resolved event. This change takes effect when the monitor
next starts. The existing runner advanced into S02 in the shared log.
The diagnostic sandbox could not reach the local-model endpoint. The next
regular P08–P09 pass can apply the inventory resolution and request the
three pending replies. This wake started no additional runner and
produced no new model decisions, controlled subject outcomes or verified
flaky failures. [Monitor code](search/monitor_caller_campaign.py).

## December 10 P09–P10 caller campaign blocker wake at 01:59 UTC

Triaged all 12 events against EDN Java `c1d891d6437f`, VRaptor
`443cf0ed1debd`, and Temurin `11.0.33+10`. Offline replay verified
17 saved caller excerpts against pinned Git blobs, seven manual answers
against their exact questions and source hashes, and 78 original file
hashes. [Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T015941420538Z/events.json) ·
[Replay and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T015941420538Z/triage-preflight.json).

| Tooling or input event | Disposition |
| --- | --- |
| P09 `URI.toString()` assessment HTTP 400 | The model's saved caller quote passes the source gate. The historical receipt lacks the response body, so the cause remains unknown. For this receipt, the current assessment code builds a 32,459-byte request, down from 64,613 bytes, and retains the matched method Javadoc, caller quote and pinned method body. An isolated HTTP 400 stand-in verified that retry saves the diagnostic in a separate attempt directory and preserves the original request. A fresh local-model assessment remains pending. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P09/23ec18a9ede5dd3f974e) |
| P09 ownerless `.<init>()` | All 11 pinned sites instantiate anonymous classes with synthesized constructors. Added a revision- and site-digest-bound resolution. The normal inventory loader accepts the exact group and rejects a group with a changed site list. [Resolution](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/inventory-resolutions/P09.jsonl) |
| P10 rejected caller quotes | The exact quotes begin at `GenericContainerTest.java:424`, `VRaptorRequestTest.java:51`, and `ParametersProviderTest.java:389`. In each reply the model cited the next line. Offline replay exercised the short verbatim-quote retry and preserved rejection of each original reply. All three cases await fresh screens. |
| P10 missing exact Javadoc | The current extractor resolves both erased signatures to unique declarations. Staged the pinned `Arrays.asList(T...)` and `Set.toArray(T[])` method contracts for the next P10 pass. Verified the normal contract index loads both. [Supplemental contracts](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P10.jsonl) |

| Explicit P10 escalation | Verified disposition |
| --- | --- |
| `Set.toArray(T[])` in `HttpSessionMock` | The method preserves iterator order when the set promises one. The helper converts a `HashMap` key view and returns all names at line 117. Its body supplies no first-element assertion. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/261306edc96087d8db68/manual-review.json) |
| `Arrays.asList` in `IogiParametersProviderTest` | The array-backed view preserves the specified element sequence supplied to `Parameters` at lines 98–99. Line 105 checks the expected object in a mock verification. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/2b010260c56ceb100c07/manual-review.json) |
| `Arrays.asList` in `ReflectionBasedNullHandlerTest` | The view preserves the references and sequence in the supplied array. At line 131, `hasItem(foundMethod)` checks membership by equality, with no positional or reference-identity assertion. Reflection supplies the input sequence. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/8115558f8e900879b859/manual-review.json) |
| `Arrays.asList` in `FixedMethodStrategyTest` | The line 85 helper builds a singleton `HashSet`, so the call depends on membership. The array-backed list supplies the element and has only one possible element order for this input. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/91e88a485c9c2640002b/manual-review.json) |
| `Arrays.asList` in `JavaEvaluatorTest` | The array-backed list provides positional reads. Line 108 requires index 1 of the supplied sequence to yield `red`. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/d0e5d9932424483af433/manual-review.json) |
| `Arrays.asList` in `DefaultInterceptorRegistryTest` | Line 18 compares lists with `Assert.assertEquals`. `List.equals` requires corresponding elements in the same order. The pinned array-backed implementation inherits `AbstractCollection.toString()`, which formats elements in iterator order using brackets and comma-space separators. That formatting does not decide this assertion. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/ddf5140ec3d659d49826/manual-review.json) |
| `Arrays.asList` in `ParametersInstantiatorInterceptorTest` | The fixed-size view writes element replacements through to the supplied array. Structural changes that resize the list are unsupported. The mock supplies an enumeration and the test verifies writes on the request at lines 134–136. The caller makes no structural changes to the list. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/4637aca81bbb82d21d6a/manual-review.json) |

The shared S02 log and receipts advanced during triage. The recorded
S02 runner is on a different node and its PID was outside this session's
process view. The local model endpoint was unreachable from here. The next
regular P09–P10 pass can consume the staged inputs and request the pending
replies. This wake added no runner, model decisions, controlled subject
outcomes, or verified flaky failures.

## December 10 P10 caller campaign blocker wake at 02:04 UTC

Triaged all 12 events against VRaptor `443cf0ed1debd` and Temurin
`11.0.33+10`. Offline replay checked 20 caller excerpts from 12 pinned Git
blobs, matched eight manual answers to the exact escalation questions and
source digests, and verified 83 original file hashes.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T020449100380Z/events.json) ·
[Replay and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T020449100380Z/triage-preflight.json).

| Explicit escalation | Verified disposition |
| --- | --- |
| `Arrays.asList` in `VraptorPart.java:34` | The caller constructs the header text before passing it as the sole list element. The fixed-size array-backed view preserves that element. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/acc43e3983b6d4f40110/manual-review.json) |
| `Arrays.asList` in `XStreamJSONSerializationTest.java:94` | Element replacement on the array-backed view writes through. The caller immediately copies the view into an independent list structure that retains the element references in traversal order. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/9d94c0b835b164affd5d/manual-review.json) |
| `Arrays.asList` in `DefaultExtJsonTest.java:52–54` | The array-backed view preserves sequence and element references. The JSON comparison observes sequence and serialized content. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/f313a7de32099ad0a55e/manual-review.json) |
| `Arrays.asList` in `DefaultValidatorTest.java:153` | The fixed-size list supplies the validator with input. The receiver of `addAll` is the validator. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/9d6f261fe5789645a99e/manual-review.json) |
| `Arrays.asList` in `ValidationsTest.java:248–250` | The view contains both supplied messages in array order. The cited assertion observes the resulting count of three messages. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/3305666f3983a56efc0a/manual-review.json) |
| `Arrays.asList` in `DefaultStatusTest.java:184` | The fixture supplies one serializer from the array-backed view. The assertions check serialized content. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/f116ac457221baacee1b/manual-review.json) |
| `Collections.singletonMap` in `DefaultParametersControlTest.java:79–85` | The immutable singleton supplies the regex mapping for `id`. Its one entry gives a single traversal sequence, and the verifier checks the extracted `id` value. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/748d3152f26fc8e45bca/manual-review.json) |
| `Collections.singletonMap` in `XStreamXMLSerializationTest.java:94` | The immutable singleton holds the supplied mapping. `HashMap(Map)` copies it into a separate mutable map. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/fa38e9fdfc5db84e4f87/manual-review.json) |

The monitor's matching logic recognizes all eight saved answers. The P10
assessment aggregate still reports the original model escalations. The regular
P10 pass can consume the staged inputs and refresh the aggregate.

| Deferred event | Evidence and pending work |
| --- | --- |
| `Collections.singletonList(Object)` | The exact quote starts at `UsersControllerTest.java:177`. The model cited 178. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/da7e3ef91a6c6538562b) |
| `Collections.singletonMap(Object,Object)` | The exact quote starts at `FlashInterceptorTest.java:80`. The model cited 81. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/c5a2678e7b830efa1a50) |
| `String(byte[])` | The exact quote starts at `MockFileItem.java:76`. The model cited 77. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/0d03e33a28b92298c5f9) |
| `PrintWriter(File)` | The caller quote passes the source gate at `DownloadInterceptorTest.java:117`. The assessment reply omitted its reason. Isolated replay sent the existing reason-retry prompt and kept the unchanged reply pending. A fresh local-model assessment is required. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/93f00d722d711e77c576) |

Staged the exact JDK method Javadoc for `singletonList(T)` and
`singletonMap(K,V)` and verified both passages through the campaign's
contract index. All three rejected caller quotes remain at the source gate.
Offline replay exercised the short verbatim-quote retry for each, including
the new method passages for the two singleton calls.
[Supplemental contracts](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P10.jsonl).

The shared S02 runner log grew during triage despite the monitor's
`stopped` label. The model endpoint could not be reached from this diagnostic
session. The next regular P10 pass still needs three fresh screens and one
fresh assessment for these receipts. This wake added no runner, model
decisions, controlled subject runs, or verified flaky failures.
[Shared S02 runner log](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/live-campaign-S.log).

## December 10 P10 caller campaign blocker wake at 02:09 UTC

Triaged all 12 events against VRaptor revision
`443cf0ed1debd4fefe8b3279b814cf8db38df550` and Temurin 11.0.33+10.
The saved caller excerpts match the pinned Git blobs. Offline replay exercised
the existing short-quote retry for each screening error. Each retry request
included the anchor feedback and each unchanged reply still failed validation.
All ten batches remain pending a fresh local-model screen. No caller anchor
was corrected by hand or admitted to implementation assessment.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T020956864024Z/events.json) ·
[Replay, hashes, and probe](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T020956864024Z/triage-preflight.json).

| Pending screen | Pinned source finding |
| --- | --- |
| `String(byte[], Charset)` | The full quote starts at `MockFileItem.java:80`. The model cited 82. |
| `String.getBytes()` in `DownloadInterceptorTest` | The first quoted line starts at 96. The model cited 95, and the full quote is nonverbatim. |
| `Thread.getContextClassLoader()` | The full quote starts at `GenericContainerTest.java:278`. The model cited 279. |
| `DateFormat.format(Date)` in `LocaleBasedDateConverterTest` | The first quoted line starts at 87. The model cited 88, and the full quote is nonverbatim. |
| `DateFormat.getDateInstance(int)` | The first quoted line starts at `LocaleBasedDateConverterTest.java:87`. The model cited 88, and the full quote is nonverbatim. |
| `Format.format(Object)` | The full quote starts at `LocaleBasedBigDecimalConverterTest.java:100`. The model cited 105. |
| `NumberFormat.format(double)` | The full quote starts at `LocaleBasedPrimitiveDoubleConverterTest.java:101`. The model cited 102. |
| `GregorianCalendar(int,int,int)` | The full quote starts at `LocaleBasedCalendarConverterTest.java:76`. The model cited 77. |
| `Locale.getDefault()` | The full quote starts at `LocaleBasedBigDecimalConverterTest.java:96`. The model cited 97. |
| `ByteArrayOutputStream.toByteArray()` | The full quote starts at `XStreamXMLSerializationTest.java:349`. The model cited 350. |

- **Recovered assessment and answered the explicit charset escalation.**
  The caller anchor passes at `SafeResourceBundleTest.java:19`. The saved
  assessment omitted its reason and supplied a specific manual question.
  The current validator accepted the question as the rationale. The new
  assessment cache and manual answer are ready for the regular P10 assessment
  pass to import. The default charset is determined at JVM startup.
  `PropertyResourceBundle(InputStream)` uses its own decoding rules. In an
  isolated JDK probe the bundle found `abc` under UTF-8 and missed it under
  UTF-16BE. [Replayed assessment](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/33cf098866a17ee25802/assessment-v3.json) ·
  [Manual answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/33cf098866a17ee25802/manual-review.json).
- **Verified the existing calendar-format escalation answer.**
  The question and all three pinned source hashes match. At
  `LocaleBasedCalendarConverterTest.java:92–93`, the formatter uses the
  default FORMAT locale and the converter falls back to the general default
  locale. In the isolated JDK probe, UK formatting and UK parsing preserved
  May 10, 2010. Switching only the FORMAT locale to US produced `5/10/10`
  and UK parsing changed the date. The existing answer remains in place.
  [Manual answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/13abce34c0846781a70d/manual-review.json).

The S02 log advanced during triage despite the monitor's `stopped` label.
The next regular P10 pass can retry the ten batches and import the recovered
assessment. The raw receipts and P10 aggregates were preserved. This wake
started no runner and added zero controlled subject runs or verified flaky
failures. The JDK probes exercised only the two escalated environment
dependencies. [Shared S02 runner log](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/live-campaign-S.log).

## December 10 P10 caller campaign blocker wake at 02:15 UTC

Triaged all 12 events against VRaptor revision
`443cf0ed1debd4fefe8b3279b814cf8db38df550` and Temurin 11.0.33+10.
The saved caller excerpts match the pinned Git blobs. Offline replay
verified 61 original file hashes, including both P10 aggregates. The S03
log advanced during triage and no duplicate runner was started.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T021505255587Z/events.json) ·
[Replay and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T021505255587Z/triage-preflight.json).

The screening retry now tells the model where the first line of a rejected
quote occurs when it uniquely matches a line in the pinned excerpt. The
model still has to identify the dependency and provide an exact quote at
its cited location. Seven replayed requests carried the specific hint.
The unchanged replies still failed in all eight batches, which remain
pending fresh local-model screens.
[Screening code](search/screen_caller_assumptions.py).

| Pending screen | Pinned source finding |
| --- | --- |
| `File.getAbsolutePath()` | The quote starts at `DefaultStaticContentHandlerTest.java:46`. The reply cited 47. |
| `Class.getDeclaredField(String)` and `Field.getGenericType()` | Both quotes start at `DefaultTypeNameExtractorTest.java:82`. Both replies cited 83. |
| `Class.getDeclaredMethod(String,Class[])` | The first quoted line is `DefaultRouterTest.java:277`. The reply cited 278 and the full quote is nonverbatim. |
| `Class.getMethod(String,Class[])` | The quote starts at `DefaultParameterNameProviderTest.java:49`. The reply cited 50. |
| `Class.getResource(String)` and `URL.getFile()` | Both quotes start at `SpringBasedContainerTest.java:95`. Both replies cited 96. |
| `Throwable.getMessage()` | The full quote starts at `BasicConfigurationTest.java:109`. The reply cited 113. The first line also occurs at 124, so the retry uses general anchor feedback. |

- **Recovered the explicit `PrintWriter.append(CharSequence)` escalation.**
  The saved model question supplies the missing assessment rationale.
  The pinned `PrintWriter` contract specifies writing `csq.toString()`
  for this non-null input. `String.toString()` returns the same String,
  so the writer receives the complete literal `abc` from
  `DownloadInterceptorTest.java:117`. The assertion at line 123
  also depends on encoding and successful file I/O. Isolated replay
  verified that the routine assessment pass imports both the recovered
  assessment and manual answer without another model request.
  [Recovered assessment](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/80a1706ccdcd7b4c9912/assessment-v3.json) ·
  [Manual answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/80a1706ccdcd7b4c9912/manual-review.json).
- **Verified the existing `Class.getResource(String)` escalation answer.**
  The question and all three source hashes match. At
  `SpringProviderRegisteringComponentsTest.java:87–88`, the caller supplies
  `URL.getFile()` to a servlet real-path stub and makes no stream comparison.
  `Class.getResourceAsStream` returns an `InputStream` or null
  (`Class.java:2600–2614`). `Class.getResource` can also return null when
  no URL can locate the resource (`Class.java:2697–2703`). Its relative
  lookup uses the receiver package (`Class.java:2676–2693`). The fixture
  needs a successful lookup and a URL component usable as a local path
  under the actual packaging, resource protocol and path encoding.
  The existing answer cites the right URL source file but the wrong line
  range. `URL.getFile()` is documented and implemented at `URL.java:929–942`.
  The original answer is preserved.
  [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/b7faeacb52e9e022a617/manual-review.json).
- **Two assessments still need model replies.** The separate
  `Class.getMethod(String,Class[])` batch in `DefaultRelationBuilderTest`
  passed the caller gate. Its assessment joined separate contract clauses
  with an ellipsis, and replay exercised the contiguous-citation retry.
  The `ClassLoader.getResource(String)` assessment gave a citation and
  omitted the required reason. Replay exercised the reason retry.
  The unchanged replies failed validation in both cases.
  [Reflection receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/a196aec47544b5522b60) ·
  [Class loader receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/e53bbc37d611dbb70428).

The next regular P10 pass can retry the eight screens and two assessments
and import the two manual answers. This wake added zero controlled subject
runs or verified flaky failures.

## December 10 P10 caller campaign blocker wake at 02:20 UTC

Triaged all 12 events against VRaptor revision
`443cf0ed1debd4fefe8b3279b814cf8db38df550` and Temurin 11.0.33+10.
The caller excerpts match the pinned Git blobs. Offline replay verified 72
original file hashes, including the P10 screening, assessment and contract
aggregates. S03 continued writing receipts while this wake ran.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T022013378744Z/events.json) ·
[Replay and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T022013378744Z/triage-preflight.json).

| Pending screen | Pinned source finding |
| --- | --- |
| `Charset.forName(String)` | The quote starts at `MockFileItem.java:80`. The reply cited 82. |
| `Collections.enumeration(Collection)` in `ParametersProviderTest` | The first line is 344. The quote skips the `ImmutableMap` declaration at 345 and differs from later source lines. |
| `EnumSet.of(Enum,Enum)` | The call and header verification are at `DefaultMethodNotAllowedHandlerTest.java:40,42`. The quote omits blank line 41. |
| `Hashtable.put(Object,Object)` | The quote starts at `VRaptorRequestTest.java:46`. The reply cited 47. |
| `List.add(Object)` | The quote starts at `ParametersInstantiatorInterceptorTest.java:248`. The reply cited 249. |
| `List.size()` | The quote starts at `ListNullHandlerTest.java:116`. The reply cited 117. |
| `Queue.remove()` | The quote starts at `InstanceContainer.java:32`. The reply cited 33. |

The existing screening retry sent line hints for the five offset errors and
short-quote guidance for all seven. Every unchanged replay reply still
failed the source gate. Staged five pinned method contracts for
`Collection.add`, `Collections.enumeration`, the two-argument `EnumSet.of`,
`Hashtable.put`, and `List.add`. The campaign contract index loaded all
five. The pinned runtime's `javap -s` output verified the two `Enum`
parameters for the selected `EnumSet.of` overload.
[Supplemental contracts](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P10.jsonl).

The `Locale.toString()` assessment reached 16,384 total tokens after
producing 34 completion tokens. The current assessment retry removes
duplicate and oversized contract passages. Replay reduced this request
from 64,475 to 27,798 bytes and retained the method Javadoc, pinned method
body and validated caller quote at `JstlLocalizationTest.java:92`.
The truncated reply remained pending, and the replay wrote the attempt
separately from the original.
[Locale receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/ecefb3ee89c076c220e1).

| Verified manual escalation | Scoped answer |
| --- | --- |
| `Collection.add` in `XStreamJSONPSerializationTest` | The concrete `ArrayList` appends under its own contract and traverses in list sequence. The append Javadoc and implementation are at `ArrayList.java:491–500`, beyond the range cited in the saved answer. The two addresses serialize to identical entries in the checked output at lines 85 and 95. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/0d6df6ef98fe735995fb/manual-review.json) |
| `Collections.enumeration` in `HttpSessionMock` | The method Javadoc promises an enumeration over the supplied collection. The pinned implementation forwards to that collection's iterator at `Collections.java:5312–5324`. The caller returns a `HashMap` key enumeration at line 112, and the cited accessor has no assertion of a particular order. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/1ebaf59b2bbaa25ae3ce/manual-review.json) |
| `ResourceBundle.getBundle` in `BooleanConverterTest` | `getBundle(String)` uses the base name and default locale. The bundle supplies the `is_not_a_valid_boolean` key for the error branch at `BooleanConverter.java:59`. The converter accepts the literals `true` and `false` as inputs. Those literals are absent as keys in the pinned fixture. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/b853f36489c6d763814d/manual-review.json) |
| `ResourceBundle.getBundle` in `LocaleBasedCalendarConverterTest` | The key-enumeration contract specifies key membership. The pinned property bundle stores entries in a hash map at `PropertyResourceBundle.java:197–221`. The calendar converter uses keyed lookup for `is_not_a_valid_date` on parse failure at `LocaleBasedCalendarConverter.java:67`. The cited path supplies no dependency on properties-file key order. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/0a4e9007c8f3b51eccf7/manual-review.json) |

The assessment replay imported all four original manual answers. The
next regular P10 pass needs fresh local-model replies for seven rejected
screens and one truncated assessment. This wake started zero runners
and produced zero controlled subject runs or verified flaky failures.

## December 10 P10 caller campaign blocker wake at 02:25 UTC

Triaged the 12 wake events against VRaptor revision
`443cf0ed1debd4fefe8b3279b814cf8db38df550` and Temurin 11.0.33+10.
Offline replay verified 48 original file hashes, including the P10 screening,
assessment and contract aggregates. The shared monitor advanced from 3,560
screened selectors at wake time to 3,569 at 02:28 UTC.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T022521628646Z/events.json) ·
[Replay and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T022521628646Z/triage-preflight.json).

Resolved all six ownerless constructor groups. The pinned compiler census
and Git blobs show 78 anonymous-class creations with synthesized
constructors. The site counts are 69 with no arguments, four with
`Router`, one with `XStreamBuilder`, one with `XStreamConverters` and
`TypeNameExtractor`, one with `Mapper`, and two with `ResourceBundle`.
The normal loader accepted all six revision- and site-digest-bound
resolutions, rejected each shortened site group, and rejected a revision
mismatch. On the next P10 pass it can classify those six exact inventory
groups as out of scope.
[Inventory resolutions](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/inventory-resolutions/P10.jsonl).

| Explicit `ResourceBundle.getBundle(String)` escalation | Verified disposition |
| --- | --- |
| `PrimitiveIntConverterTest` | The assertion at line 50 checks the exception text. The converter looks up `is_not_a_valid_integer` at `PrimitiveIntConverter.java:47`, and line 2 of the pinned root `messages.properties` supplies its format string. The API resolves the base name using the default locale and caller module. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/c3c4aed4b15d79abed9b/manual-review.json) |
| `LocaleBasedFloatConverterTest` | The numeric assertion at line 76 uses locale-aware parsing. The resource lookup is in the parse-error branch at `LocaleBasedFloatConverter.java:65–66`. Line 1 of the root fixture supplies the key checked by the separate error-message assertion at test line 131. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/9d0786095b601658fab7/manual-review.json) |
| `LocaleBasedPrimitiveDoubleConverterTest` | The pinned JDK looks up the cache by base name, locale and modules, returns a valid cached bundle, or searches candidate locales and formats and caches the loaded bundle at `ResourceBundle.java:1625–1663,1747–1784`. Test line 75 checks the parsed number. The error branch at `LocaleBasedPrimitiveDoubleConverter.java:66–67` reads the fixture key used for the separate message assertion at test line 130. The cited assertions have no bundle-identity dependency. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/34be25cc3b67782fd61b/manual-review.json) |

The monitor recognized all three pre-existing answers. The assessment
stage imported them in isolated replay, and all of their cited source hashes
matched. The saved manual dispositions and live aggregates were preserved.

| Pending local-model reply | Verified retry behavior |
| --- | --- |
| `ExecutorService.submit(Callable)` screen | The quote starts at `SpringProviderRegisteringComponentsTest.java:70` and omits blank line 71. The retry asks for one short verbatim source quote. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/2ae26b49574d3cd2993e) |
| `Future.get(long, TimeUnit)` screen | The quote preserves blank line 71 and starts at line 70. The reply cited line 73. The retry provides the correct starting-line hint and asks the model to reassess the caller dependency. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/a9202c5c13989cafc5c8) |
| `ResourceBundle.getBundle(String)` assessment for `PrimitiveFloatConverterTest` | The saved reply chose `no_legal_variation` and omitted its reason. The existing retry requested a reason grounded in the supplied evidence and saved its attempt separately in replay. The unchanged reply remained pending. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P10/9d5c9100d4069a6c7245) |

Both unchanged screen replies still fail the caller-assumption gate.
The model endpoint was unreachable from this session while shared S03
receipts continued to advance. The next regular P10 pass needs two fresh
screens and one fresh assessment for these events. This wake started zero
runners and produced zero controlled subject runs or verified flaky failures.

## December 10 P10–P12 caller campaign blocker wake at 02:30 UTC

Triaged all 12 reported events against the pinned VRaptor, Scribe and
GeoServer Manager revisions and Temurin 11.0.33+10. The offline replay
verified 56 original hashes, including the three projects' screening,
contract and assessment aggregates. The monitor's completed-screen count
advanced from 3,572 at the wake to 3,577 at 02:33 UTC. The local model
endpoint was unreachable from this diagnostic session. This wake started
zero runners and produced zero controlled subject runs or verified flaky
failures.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T023030044686Z/events.json) ·
[Replay and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T023030044686Z/triage-preflight.json).

Resolved three ownerless inventory groups by rebuilding the relevant
compiler census lookups and checking each creation against the pinned Git
blob. P10 has two anonymous `RestfulSerialization` creations at line 70
of `RestfulSerializationJSONTest.java` and `RestfulSerializationTest.java`,
and one anonymous `XStreamJSONSerialization` creation at
`XStreamJSONSerializationTest.java:401`. P11 has one anonymous
`InputStream` creation at `StreamUtilsTest.java:35`. The regular loader
accepted all three revision- and site-digest-bound resolutions and rejected
incomplete site groups and a mismatched revision in replay. The next P10
and P11 passes can classify those groups as out of scope.
[P10 resolutions](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/inventory-resolutions/P10.jsonl) ·
[P11 resolution](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/inventory-resolutions/P11.jsonl).

Staged the inherited `AbstractStringBuilder.toString()` method Javadoc
and the `List.add(E)` method Javadoc for P11. The pinned JVM's
`(Ljava/lang/Object;)Z` descriptor confirms the one-argument List overload.
The campaign contract index loaded both passages, and replay supplied both
to the relevant screening requests.
[P11 supplemental contracts](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P11.jsonl).

| Pending screen | Pinned source finding |
| --- | --- |
| P11 `String.getBytes()` | The first quoted line is at `ConnectionStub.java:46`. The next source line closes the method. The remaining quote cannot be read contiguously there. |
| P11 `StringBuilder.toString()` | The full quote begins at `RenrenExample.java:73`. The reply cited 74. |
| P11 `List.add(Object)` | The two calls are at `RenrenExample.java:64,66`. The quote omits the intervening closing brace and includes a line number as source text. |
| P11 `Scanner.nextLine()` | The quote starts at `AWeberExample.java:41`. The reply cited 42 and misspelled `Verifier`. |
| P12 `String.toUpperCase()` | The full quote begins at `StoreIntegrationTest.java:111`. The reply cited 112. |
| P12 `System.getProperty(String,String)` | The full quote begins at `GeoserverRESTTest.java:118`. The reply cited 120. |
| P12 `Integer.parseInt(String)` | The full quote begins at `GeoServerRESTImageMosaicManagerTest.java:287`. The reply cited 288. |

All seven unchanged replies failed the exact source gate in isolated
replay. The existing retry sent single-line quote guidance for each batch
and pinned first-line hints in five cases. P11 and P12 still need seven
fresh local-model replies. These errors remain pending in the campaign.

| Explicit escalation | Verified saved answer |
| --- | --- |
| P11 `String.format(String,Object...)` | The general contract uses the default FORMAT locale. For the two plain lowercase `%s` conversions at `RenrenExample.java:64`, the pinned formatter uses the supplied string content and the literal equals sign. There is no uppercase flag, width, or precision. The assembled strings are sorted at line 67 before they feed the signature at line 75. `String.java:2859–2898` and `Formatter.java:3019–3058` cover the formatting path. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P11/e6d87801412986306406/manual-review.json) |
| P12 `File.listFiles(FilenameFilter)` | The contract permits null for a non-directory or an I/O error, so existence and matching entries alone do not ensure an array. The pinned implementation filters a successful listing into an array, including an empty array when no entries match. `ConfigTest.java:62–67` iterates the listing directly and checks each publication. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P12/aaad46b17b8e5c3ea86e/manual-review.json) |

Both saved answers match the explicit questions and pinned source hashes.
Isolated assessment replay imported both answers. The next regular passes
can refresh the assessment aggregates from those saved dispositions.

## December 10 P12–P13 caller campaign blocker wake at 02:35 UTC

Triaged all 12 events against GeoServer Manager revision
`a4268dda604fd34f331466845ebde3a989407bc4`, Handlebars revision
`83dd013af44b9300f92a261fc116c4436ad92d58`, and Temurin 11.0.33+10.
Verified 43 saved caller excerpts against pinned Git blobs and preserved
74 original file hashes, including the P12 and P13 campaign aggregates.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T023538029893Z/events.json) ·
[Replay and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T023538029893Z/triage-preflight.json).

- Rebuilt the P12 compiler-census lookup and matched it byte-for-byte to the saved lookup. All four `.<init>()` sites instantiate anonymous `Filter` classes at `GSFeatureDimensionInfoEncoderTest.java:33,54` and `ElementUtilsTest.java:28,72`. The regular loader accepted the revision- and site-digest-bound resolution and rejected an incomplete group and a revision mismatch. The next P12 pass can set aside this group as out of scope. [Inventory resolution](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/inventory-resolutions/P12.jsonl).
- Staged the P13 `Arrays.asList` method Javadoc from `Arrays.java:4290–4306`. The pinned runtime descriptor is `([Ljava/lang/Object;)Ljava/util/List;`. The contract index loaded the supplement and offline replay included it in the request for the previously partial `NoFalsyValueTest` batch. [Supplemental contract](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P13.jsonl).
- Recovered the P13 `Map.entrySet()` escalation from the complete raw model reply. The current validator accepts its own focused question as the missing reason. Both the caller and resolver build insertion-ordered `LinkedHashMap` instances. The resolver follows the node's field encounter order. The assertion at `JsonNodeValueResolverTest.java:170` uses set equality, which checks size and entry membership. It requires no agreement between iteration orders. Saved the validated escalation and scoped answer alongside the original reply and verified both through isolated assessment replay. [Recovered assessment](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P13/2fa42fbd55eceacd9a08/assessment-v3.json) · [Manual answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P13/2fa42fbd55eceacd9a08/manual-review.json).

| Pending local-model screen | Pinned source or reply finding |
| --- | --- |
| P12 `String.split(String)` | The quote begins at `GSLayerEncoder21Test.java:78` and skips blank line 79. |
| P12 `String.substring(int,int)` | The quote begins at `GSLayerEncoder21Test.java:74`. The reply cited 75. The first quoted line repeats in the supplied context, so the retry uses general quote guidance. |
| P12 `BigDecimal.valueOf(long)` | The response ended at the 360-token output limit. The existing retry requests a short complete response with a 720-token limit. |
| P13 `Arrays.asList(Object[])` | The quote begins at `NoFalsyValueTest.java:39`, while the reply cited 40. It also differs in internal spacing and closing punctuation. The retry gives the first-line hint and includes the pinned method contract. |
| P13 `String.format(String,Object[])` | The quote begins at `ReflectiveHelperTest.java:147`. The reply cited 148. The retry includes the first-line hint. |

All five unchanged replies remained pending in offline replay. The next regular
P12 and P13 passes need fresh local-model replies for these batches.

| Explicit escalation | Verified disposition or clarification |
| --- | --- |
| P12 `URL.toString()` | `URL` delegates external formatting to its handler. The base handler builds protocol, optional authority, path, query and fragment in that order at `URLStreamHandler.java:460–475`. The Javadoc promises a representation of the URL, and an override can supply protocol-specific formatting. The fixture uses `file:` URLs at lines 83–84 and compares stored text to the fixture's URL string at lines 116 and 141. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P12/89f5c91c29497d85b218/manual-review.json) |
| P13 `Arrays.asList(Object[])` in `FalsyValueTest` | The fixed-size array-backed list exposes the elements by index in array sequence, with the same element references and write-through replacement. The parameterized test checks emptiness for each input at line 38. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P13/5170eaa1318f20b26fe4/manual-review.json) |
| P13 `Arrays.asList(Object[])` in `PseudoVarsTest` | The factory promises an array-backed list. Both pinned ArrayList implementations inherit `AbstractCollection.toString()`, whose Javadoc at lines 455–460 specifies bracketed element rendering in iterator order. The saved caller supplies the list for template iteration and checks rendered output. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P13/e67f6f7b284b896c522c/manual-review.json) |
| P13 `String.toUpperCase()` | The no-argument overload uses the default locale. `String.java:2588–2608` directs locale-independent text to `toUpperCase(Locale.ROOT)`. The fixture at lines 293–302 uses the literal inputs `goodbye` and `world`. No failing locale case was demonstrated for these inputs. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P13/69e831716c521a4da703/manual-review.json) |
| P13 `DecimalFormatSymbols(Locale)` | The constructor uses JRE-supported locale data. The constructor Javadoc at lines 92–107 conditions `nu` support on the runtime. Class Javadoc at lines 60–62 documents `rg`, and the pinned initializer at lines 614–628 looks up a region override when `nu` is absent. The saved answer's installed-provider wording is broader than the constructor contract. The fixture uses the default locale and French, and supplies no explicit extension test. Its helper parses the locale string before calling the constructor at `StringHelpers.java:646–655`. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P13/6246e7770ae62f7f6d9d/manual-review.json) |

The five existing review answers matched the saved questions and source hashes.
Isolated replay imported them along with the recovered Map answer. The shared
monitor continued reporting newly completed screens during this wake, despite
its stopped runner label. The model endpoint was unreachable from this diagnostic
session. This wake started zero runners and produced zero controlled subject runs
or verified flaky failures.

## December 10 P13 caller campaign blocker wake at 02:40 UTC

Triaged all 12 events against Handlebars revision
`83dd013af44b9300f92a261fc116c4436ad92d58` and Temurin 11.0.33+10.
Verified 22 saved caller excerpts against pinned Git blobs and preserved
64 original file hashes, including all three P13 aggregates and the
original model replies. The shared S01 log advanced during triage, and the
monitor count rose from 3,587 to 3,590 by 02:44 UTC while its runner label
read `stopped`. The model endpoint was unreachable from this diagnostic
session. This wake started zero runners and produced zero controlled
subject runs or verified flaky failures.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T024045854653Z/events.json) ·
[Replay and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T024045854653Z/triage-preflight.json).

| Pending screen | Pinned source finding |
| --- | --- |
| `Locale.getDefault()` | The quote embeds line numbers in the source text at `DateFormatTest.java:44–46`. |
| `Writer.write(char[],int,int)` | The call matches `FastStringWriterTest.java:56`. The next statement is `IOUtils.closeQuietly(writer)`. The expected exception appears in the annotation at line 53. |
| `Writer.write(int)` | The quote begins at `FastStringWriterTest.java:22`. The reply cited the call at line 24. |
| `Class.getResource(String)` | The quote begins at `GuavaTemplateCacheTest.java:33` and includes the line number as source text on the continuation. |
| `Class.getResourceAsStream(String)` | The quote begins at `PrecompileHelperTest.java:41`, cites 42, and omits blank line 43. |
| `StringBuilder.append(Object)` | The quote at `HelpersTest.java:96` changes the string literal after `entry.getKey()`. The retry also includes newly supplied method Javadoc. |
| `Map.put(Object,Object)` in `Spec` | The quote begins at `Spec.java:111`. The reply cited the call at line 112. The retry has the exact method Javadoc and asks the model to distinguish a used return value from a side effect. |

All seven saved replies still fail source-anchor validation. The regular P13
pass needs fresh model screens. The retry requests a short exact quote and
gives a first-line hint where the match is unique. Staged the inherited
`AbstractStringBuilder.append(Object)` and `toString()` Javadoc and the
`Map.put(K,V)` method Javadoc. Verified the runtime descriptors, source
digests, and contract loader. Isolated request replay included each new
passage. The earlier `StringBuilder.toString()` assessment omitted its reason
and cited class-level append text. The `Map.put(Object,Object)` assessment for
`Jackson2HelperTest` cited a sentence absent from its class-only evidence.
Both earlier candidates now qualify for rescreening with method documentation
on the next regular pass. The `Map.clear()` assessment joined the description
and throws tag as `returns.@throws` and still needs a fresh assessment that
accounts for the caller dependency. Replay exercised each assessment retry
and reproduced all three historical validation errors.
[Supplemental contracts](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P13.jsonl).

| Explicit escalation | Scoped disposition |
| --- | --- |
| `File(String,String)` | The complete raw reply asked whether `getPath()` promised an absolute, normalized pathname. The current validator accepted the original focused question as the missing reason. On pinned Temurin Linux, the two relative path components resolve to `src/test/resources/inheritance/home.hbs`. `getPath()` returns that relative pathname with the system name separator. The selected file loader constructs the same string from its prefix, name and suffix. The assertion compares the two strings, and the contract permits platform-specific separators. [Recovered assessment](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P13/816e0858ee0f2832727c/assessment-v3.json) · [Manual answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P13/816e0858ee0f2832727c/manual-review.json) |
| `Collection.add(Object)` | The existing answer matches the focused question and all three source hashes. `Collection.add` specifies membership, while the concrete `ArrayList` appends at the end at `ArrayList.java:484–501` and `List.iterator` promises list sequence. `ScalarContextTest.java:151–157` supplies two parameter rows. Line 154 is an addition, and the cited method contains no assertion about which row runs first. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P13/56844b891c1d6ca8587d/manual-review.json) |

The regular assessment stage imported both manual answers in isolated replay.
The next regular P13 pass can refresh the shared aggregates and request the
outstanding model replies.

## December 10 P13–P14 caller campaign blocker wake at 02:45 UTC

Triaged all 12 events against the pinned Handlebars and AssertJ revisions
and Temurin 11.0.33+10. Offline replay verified 26 saved caller excerpts
against pinned Git blobs and checked 64 original file hashes. The shared
S01 log advanced from 327,569 to 329,592 bytes during triage while the
monitor continued reporting `stopped`. The model endpoint was unreachable
from this diagnostic session. This wake started zero runners and produced
zero controlled subject runs or verified flaky failures.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T024553658182Z/events.json) ·
[Replay and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T024553658182Z/triage-preflight.json).

Staged two P13 anonymous-constructor resolutions bound to the subject
revision and exact site digests. The 146 no-argument sites all instantiate
anonymous classes, and the three `TemplateSource` sites instantiate
anonymous subclasses of `ForwardingTemplateSource`. Checked each creation
expression at its pinned source line. The campaign loader accepted both
groups and rejected an incomplete group in replay.
[P13 inventory resolutions](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/inventory-resolutions/P13.jsonl).

Staged the P14 `Arrays.asList` method Javadoc, which the saved receipts
had omitted. The pinned JVM descriptor confirms that `T...` erases to
`Object[]`. The method contract specifies a fixed-size view backed by
the supplied array. Replay supplied the exact passage on both flagged
screen retries. The regular P14 pass can revisit the selector with the
method evidence, including older batches that lacked it.
[P14 supplemental contract](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P14.jsonl).

| Pending screen | Pinned evidence |
| --- | --- |
| P13 `Set.remove(Object)` | The quoted `nothing` block starts at `StringHelpersTest.java:504`. The reply cited the different block's removal call at line 486. |
| P13 `ExecutorService.shutdownNow()` | The `finally` starts on line 66 of `ToJavaScriptTest.java`. Line 67 is a standalone call and line 69 checks `exceptions.isEmpty()`. The return value is discarded, so a corrected line number alone would leave the claimed dependency unsupported. |
| P14 `AbstractCollection.toArray()` | The quoted initialization starts at `Sets_newLinkedHashSet_GenericArray_Test.java:31`. The reply cited the assertion at line 32. |
| P14 `Arrays.asList(Object[])`, hexadecimal test | The quoted `expectMessage` starts at `Assertions_assertThat_inHexadecimal_Test.java:137`. The reply cited the two list calls at line 138. |
| P14 `Arrays.asList(Object[])`, iterable formatting test | The saved completion ended at its output limit. Replay confirmed that the retry requests a short quote and provides 720 output tokens. |

All five saved replies remain unusable for the caller-assumption gate.
The regular passes need five fresh local-model replies for these events.
For the already gated P13 `Pattern.compile(String)` candidate, the
historical HTTP 400 has no saved response body. The existing compact
assessment request reduced model input from 61,393 to 15,794 characters
in replay. A simulated HTTP 400 verified that the retry would keep its
server diagnostic separately. The original cause remains unknown and a
fresh assessment remains pending.
[Pattern screening receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P13/81e71035bbaba36e2edd/).

| Explicit P14 escalation | Verified saved disposition |
| --- | --- |
| List compatibility | `Arrays.asList` promises a `List`. The pinned runtime returns its private `Arrays.ArrayList`. `AbstractAssert.asList()` checks assignability to `List` at lines 384–386, and the test checks that the values are sorted. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/04deb1c95fcd918cdc20/manual-review.json) |
| Iterator order | The pinned array-backed list traverses in index order, consistent with `List.iterator()` returning elements in list sequence. The cited `containsOnly` assertion tests membership. The later `containsExactly` assertion at line 63 explicitly checks order. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/a13bc9dd2ae6be845f77/manual-review.json) |
| Order in the delegation test | The `LinkedHashSet` is initialized from the array-backed list at line 135. The condition at lines 138–139 checks `jedis.contains(value)`, so this path depends on membership. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/e72601010888697f9c1a/manual-review.json) |
| Order in the character-sequence test | The list is passed to `containsSequence` at line 31 and the verification at line 36 expects the array in input order. The pinned method converts the iterable into an array, and the ordered view supplies that sequence. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/072922e001308c1ea98b/manual-review.json) |

The regular assessment loader imported all four existing answers in
isolated replay. The next regular P13–P14 passes can apply the staged
inputs and request the outstanding model replies.

## December 10 P14 caller campaign blocker wake at 02:51 UTC

Triaged all 12 events against AssertJ revision
`e8a696e8d08310b47e4444f92db0fc9d79e5f8cf` and Temurin 11.0.33+10.
Verified 31 saved caller excerpts against pinned Git blobs and preserved
85 original file hashes. The monitor recognizes all nine existing
question-matched manual answers. The saved P14 assessment summary predates
their import. The normal assessment loader imported all nine answers in
isolated replay without making model calls.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T025101554454Z/events.json) ·
[Replay and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T025101554454Z/triage-replay.json).

| Explicit escalation | Verified disposition |
| --- | --- |
| `Arrays.asList(Object[])` order, identity and write-through (six receipts) | The fixed-size view exposes the array's references in index order and writes through on element replacement. The three extractor comparisons use `containsExactly` on ordered extracted results. The `containsOnly` case checks membership and the field-fallback test reads a single element. The `VehicleFactory` quote shows the return expression and supplies no downstream assertion. [Replay with caller anchors and manual answers](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T025101554454Z/triage-replay.json) |
| `Collections.singletonList(Object)` element identity (two receipts) | The method promises an immutable list containing the supplied object. The pinned constructor stores the reference. At `Assertions_assertThat_with_List_Test.java:83–84`, `isSameAs` compares the list stored in `names` with the assertion's actual value. At `IterableAssert_usingFieldByFieldElementComparator_Test.java:56–58`, two separately allocated `Foo` objects are compared by fields. [List assertion answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/6731b116e81087ecf7cf/manual-review.json) · [Field comparator answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/78b18c653bf079325799/manual-review.json) |
| `String.format(String,Object[])` line separator (one receipt) | The pinned `Formatter.java:2913–2915` expands `%n` through `System.lineSeparator()`. Its contract at `System.java:738–748` specifies the startup value of `line.separator`. The assertion separately concatenates a read of the current property at `AutoCloseableBDDSoftAssertionsTest.java:172–174`. Those values agree when the property retains its startup value. [Saved answer](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/d181875068131dd41cc6/manual-review.json) |

Staged the revision-bound `Collections.singletonList(Object)` method
Javadoc alongside the existing `Arrays.asList` passage. The two
`singletonList` receipts had only class documentation. The pinned
`javap` descriptor verifies erasure of the parameter to `Object`.
The campaign contract loader accepted both supplements and the compact
screening input retained their method text. The next regular P14 pass can
rescreen the candidates with complete method passages.
[P14 supplemental contracts](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P14.jsonl).

| Pending screen | Pinned quote mismatch |
| --- | --- |
| `Object.hashCode()` | The assertion quote starts at `ShouldBeEqual_newAssertionError_differentiating_expected_and_actual_Test.java:72`. The reply cited the nested call at line 74. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/a069066f2d747ab125fd/) |
| `Object.toString()` | The comparator declaration starts at `Lists_assertIsSortedAccordingToComparator_Test.java:47`. The reply cited the comparator return statement at line 50. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/a6d0646e63774295003e/) |
| `String.format(String,Object[])` | The quoted assertion starts at `LocalDateTimeAssert_isEqualToIgnoringMinutes_Test.java:40`. The reply cited the formatting call at line 41. The first quoted line recurs in the supplied batch, so the retry uses general exact-quote feedback. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/e044b0243eacad211479/) |

Offline replay verified the short-quote retry instruction for all three
batches. The original replies still fail validation and the batches await
fresh local-model screens on the regular P14 pass. The shared S01 log grew
from 331,255 to 331,991 bytes while the monitor reported `stopped`. The
loopback model endpoint was unreachable from this session. This wake
started zero runners and produced zero controlled subject runs or verified
flaky failures.

## December 10 P14 caller campaign blocker wake at 02:56 UTC

Triaged the 12 wake events against AssertJ revision
`e8a696e8d08310b47e4444f92db0fc9d79e5f8cf` and Temurin 11.0.33+10.
Offline replay checked 17 saved caller excerpts against pinned Git blobs
and verified 108 original file hashes. All ten `String.format(String,Object[])`
answers matched their manual questions, source hashes and accepted model
anchors. The monitor's current matcher accepted all ten, and the standard
assessment loader imported them in isolated replay. The shared P14 aggregates
remain as saved.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T025609495423Z/events.json) ·
[Replay, caller anchors and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T025609495423Z/triage-replay.json).

The ten anchored assertions format fixed strings containing `%n`.
The linked `Formatter` specification treats spaces, brackets and
punctuation outside conversions as fixed text. In the quote-escaping
case, the Java string literal supplies the quote characters before
formatting. The pinned formatter appends fixed text unchanged and
expands `%n` with `System.lineSeparator()`. The implicit FORMAT locale
can vary with JVM startup configuration or an explicit default change.
These fixed-text and `%n` anchors are independent of that locale. The
iterable comparator batch also contains a separate `Person.toString()`
call with lowercase `%s` at line 225. Its string contents come from the
supplied arguments. The model anchored its escalation to the error
assertion at line 116.

Staged two revision-bound supplements. `String.format` now has linked
passages for fixed text, `%n`, lowercase `%s` and the default FORMAT
locale. `System.getProperty(String)` now has linked passages for the
standard `line.separator` property and the startup value used by `%n`.
The contract loader rejected the supplements for a mismatched revision.
The compact prompt retained all seven selector-to-passage entries in
full. The saved formatting answers still import from their original
receipts.
[P14 supplemental contracts](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P14.jsonl).

| Pending screen | Pinned quote mismatch |
| --- | --- |
| `System.getProperty(String)` | The model cited the property read at `AutoCloseableBDDSoftAssertionsTest.java:173`, while its quote starts at the assertion on line 172. The existing retry supplied the line-172 hint and included the linked contract passages. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/a354c68d5befdc200653/) |
| `DateFormat.parse(String)` | The model joined the setup at lines 69–70 to the assertion at line 72 of `DateAssert_with_string_based_date_representation_Test.java`, omitting blank line 71. The assertion compares the parsed date with a string generated from that date. A fresh screen must substantiate any claim that the assertion requires complete consumption of the original input. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/89fa3d8b0434d6f6224a/) |

Both original replies still fail the anchor gate. Offline replay exercised
the normal short-quote retry for each. Both need fresh local-model replies
on the next regular P14 pass. The loopback model endpoint was unreachable
from this diagnostic session. The shared S02 runner log grew from 334,665 to
337,038 bytes during triage while the monitor reported `stopped`. This wake
started zero runners and produced zero controlled subject runs or verified
flaky failures.

## December 10 P14 caller campaign blocker wake at 03:01 UTC

The 12 wake events are rejected candidate replies for AssertJ revision
`e8a696e8d08310b47e4444f92db0fc9d79e5f8cf`. All 12 batches match pinned
caller blobs and inventory sites. Each saved request contains method
documentation verified against the pinned Temurin 11.0.33+10 source archive.
The original prompts omitted blank source lines. The current prompt includes
them and retains the same nonblank lines and contract text.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T030117401024Z/events.json) ·
[Retry replay and 52 preserved SHA-256 hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T030117401024Z/triage-replay.json).

| Rejected reply | Pinned quote diagnosis |
| --- | --- |
| `ZonedDateTime.now()` | The quote starts at line 36. The reply cites the call at line 38. |
| `Date.getTime()` | The quote starts at the setup on line 41. The reply cites the call at line 42. |
| `File(String)` | The quote starts at the helper declaration on line 76. The reply cites the call at line 77. |
| `File.createNewFile()` | The quote starts at the condition on line 46. The reply cites the call at line 47. |
| `File.delete()` | The quote starts at the path assignment on line 86. The reply cites the call at line 87. |
| `File.getAbsolutePath()` | The quote starts at the helper declaration on line 66. The reply cites the call at line 67. |
| `File.getCanonicalPath()` | The quote starts at the setup on line 35. The reply cites the call at line 36. |
| `File.getName()` | The reply joins Mockito stubs at lines 67 and 80. The quote stops matching at line 68. |
| `File.getParentFile()` | The reply joins Mockito stubs at lines 47 and 59. The quote stops matching at line 48. |
| `File.toURI()` | The quote starts at the exception expectation on line 51. The reply cites the call at line 52. |
| `AssertionError(Object)` | The quote starts at the constructor declaration on line 67. The reply cites `super(message)` at line 68. |
| `CharSequence.toString()` | The reply cites line 27. The quote starts at the method declaration on line 25 and skips blank line 26. |

Updated the regular screening retry to flag the first mismatch after a
uniquely located quote start. The short-quote retry also asks the model to
check for test doubles and to ground any claimed downstream dependency in the
caller excerpt. Offline replay exercised all 12 retry requests, rejected all
12 original replies, and verified that a completed sibling batch is reused.
These receipts contain zero explicit manual escalations. All 12 batches
remain pending fresh local-model replies on the next regular P14 pass.

The model endpoint was unreachable from this session. The shared S01 log
advanced while the monitor reported its runner as stopped. This wake started
zero runners and produced zero controlled subject runs or verified flaky
failures.

## December 10 P14 caller campaign blocker wake at 03:06 UTC

All 12 P14 batches match the compiler inventory and caller excerpts from
pinned AssertJ revision `e8a696e8d08310b47e4444f92db0fc9d79e5f8cf`.
Each saved response proposed a candidate and failed anchor validation.
The wake contains zero explicit manual escalations. Offline replay verified
52 original file hashes, preserved the P14 aggregates and receipts, and
confirmed reuse of a completed sibling batch.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T030625518784Z/events.json) ·
[Replay, retry keys and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T030625518784Z/triage-replay.json).

| Rejected reply | Pinned quote diagnosis |
| --- | --- |
| `Class.getName()` | The quote starts at line 73. The reply cites line 74. |
| `Integer.toHexString(int)` | The quote starts at line 72. The reply cites line 74. |
| `Number.doubleValue()` | The quote starts at line 78. The reply cites line 79. |
| `StackTraceElement.getClassName()` | The quote starts at line 64. The reply cites line 65. |
| `StackTraceElement.getMethodName()` | The quote starts at line 64. The reply cites line 65. |
| `String(char[])` | The quote starts at line 87. The reply cites line 88. |
| `String.substring(int)` | The quote appears at line 54. The reply cites line 53. |
| `StringBuilder.append(String)` | The full quote starts at lines 50 and 61. The reply cites line 51. |
| `StringBuilder.toString()` | The quote starts at line 49. The reply cites line 52. |
| `Throwable.getCause()` | The quote starts at line 118. The reply cites line 119. |
| `Throwable.getMessage()` | The quote starts at line 24. The reply cites line 25. |
| `Files.createFile(Path,FileAttribute[])` | The quote starts at line 52 and reverses the order of lines 53 and 54. The call at line 54 is a standalone statement, so the excerpt cannot support the reply's return-value dependency. |

The retry now checks the full quote when its first line appears more than
once and reports the possible starting lines if the full quote repeats.
Offline replay verified the ambiguous and uniquely matching cases. All 12
original replies still fail the source-anchor gate.

The original prompts for the two StringBuilder methods supplied the override
declarations and class documentation. Added their inherited Temurin
11.0.33+10 method Javadoc from `AbstractStringBuilder.java:515–532` and
`1523–1532` to the P14 supplemental inputs. The normal contract loader
included both complete passages in the retry prompts and rejected them for
a mismatched project revision.
[P14 supplemental contracts](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P14.jsonl).

All 12 batches await fresh local-model replies on the next regular P14
pass. The loopback model endpoint was unreachable and the sandbox blocked
the Slurm socket query. The shared logs did not advance during the checks,
so remote runner status remains unverified. This wake started zero
runners and produced zero controlled subject runs or verified flaky failures.


## December 10 P14 caller campaign blocker wake at 03:11 UTC

The wake flagged five rejected screens and seven explicit `String.format`
assessment escalations for pinned AssertJ revision
`e8a696e8d08310b47e4444f92db0fc9d79e5f8cf`. Offline replay checked the
exact compiler sites, pinned caller excerpts, Temurin 11.0.33+10 contract
source hashes, and 95 original receipt and aggregate file hashes.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T031133061708Z/events.json) ·
[Replay and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T031133061708Z/triage-replay.json).

| Pending screen | Pinned quote mismatch |
| --- | --- |
| `Files.createSymbolicLink(Path,Path,FileAttribute[])` | The quote joins calls at lines 50, 55 and 59. The first divergence is at blank line 51. |
| `Path.endsWith(Path)` | The quote repeats the stub at line 71 and puts its preceding comment at line 73. The comment is at line 70. |
| `Path.normalize()` | The quote skips the closing brace at line 44. The supplied calls are Mockito stubs. |
| `Path.startsWith(Path)` | The quote places the second stub on blank line 108. It is at line 109. |
| `Timestamp(long)` | The quote starts at the setup on line 41. The reply cites the constructor on line 42, and the downstream assertion is on line 43. |

The caller-screen retry now identifies a blank source line at the first
quote mismatch and gives the printed location of the mismatched fragment
when it appears exactly once in the supplied excerpt. All five retries
already have matching method documentation. Offline replay exercised the
normal retry request builder and kept all five original replies behind
the source-anchor gate. The next regular P14 pass still needs five fresh
local-model replies.

All seven existing manual answers match their explicit questions, accepted
caller anchors, pinned source hashes and saved assessment results. Across
the 11 calls in those batches, the format arguments are fixed literals
with `%n`. Java resolves escaped quotes in the literals before formatting.
The pinned `Formatter` contract specifies that `%n` consumes no argument
and expands to `System.lineSeparator()`. The FORMAT locale does not affect
these conversions. The current monitor snapshot omits all seven answered
escalations. The normal assessment loader imported all seven in an isolated
output directory. The original shared assessments and answers were preserved.

The loopback model endpoint was unreachable, the sandbox blocked the Slurm
socket, and the shared runner logs did not advance during the checks.
Runner status outside this session remains unverified. This wake started
zero runners and produced zero controlled subject runs or verified flaky
failures.

## December 10 P14 caller campaign blocker wake at 03:16 UTC

The wake contained 12 P14 events. Offline replay matched all 12 caller
batches to the compiler inventory and pinned AssertJ revision
`e8a696e8d08310b47e4444f92db0fc9d79e5f8cf`, checked their contract hashes
against Temurin 11.0.33+10, and verified 99 original receipt and aggregate
file hashes. The regular assessment loader imported ten existing manual
answers in a temporary directory. The current monitor snapshot has one
outstanding blocker from this wake.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T031640747214Z/events.json) ·
[Replay and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T031640747214Z/triage-replay.json).

| Explicit escalation | Verified saved answer |
| --- | --- |
| `String.format(String,Object[])` | The fixture uses fixed text and `%n`. The formatter appends the JVM startup line separator. The default FORMAT locale does not change this conversion. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/5896479d843c518a5ff0/manual-review.json) |
| `String.getBytes(String)` | The pinned charset provider maps `ASCII` to US-ASCII. The fixture uses representable characters and supplies the charset explicitly. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/15636928fa07ac1bea4e/manual-review.json) |
| `String.toLowerCase()` | The comparator lowercases both operands using the default locale. The contract specifies locale-sensitive mappings. The saved answer establishes no variation under a fixed locale. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/2ac7c597a2b170fbfbee/manual-review.json) |
| `Charset.defaultCharset()` | The assertion object initializes its charset field from the same JVM default that the test uses for comparison. The actual charset can vary across JVM environments. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/30e893992d450ff14678/manual-review.json) |
| `DateFormat.parse(String)` (three batches) | Javadoc permits unused suffix text. The fixtures assert parsed or formatted date values using inputs that match their patterns. They do not inspect how many characters the parser consumed. Prefix parsing supplies no justification for dropping required pattern fields. [Datetime receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/682c2a2126a0d98e4fd0/manual-review.json) · [Milliseconds receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/e1b977083ceb6e3368c7/manual-review.json) · [Truncation receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/a322ef3b9d570198bb2c/manual-review.json) |
| `GregorianCalendar(int,int,int,int,int,int)` | The saved reconsideration supplied a valid reason and asked how AssertJ formats the calendar. The saved answer traces the assertion through `DateUtil` to its shared formatter and identifies the dependence on compatible defaults between calendar construction and formatting. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/2814e7049f10d8e75435/manual-review.json) |
| `File.exists()` | The call is a pre-creation guard. The fixture asserts the success of `createNewFile()` and contains no post-creation `exists()` check. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/263dd35f52fa80caccab/manual-review.json) |
| `File.getAbsolutePath()` | On the pinned Linux JDK, `UnixFileSystem.resolve(File)` returns an absolute path as stored and prefixes a relative path with the working directory. The test compares pathname text against the configured temp directory and appends the same separator to both sides. The saved answer is scoped to that configuration. [Receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/823b3c70b41a1ad2fbe3/manual-review.json) |

The historical `Calendar.getTime()` citation rejection is absent from the
current aggregate. The saved quote matches the transmitted contract and
passes the current validator, which checks citation text. The quoted clause
guarantees a `Date` representing the calendar time. The cached model reply
does not connect that guarantee to the downstream formatted string in the
assertion. Its `no_legal_variation` label remains unverified and would need
a targeted fresh model assessment. The receipt supplied no manual question.
[Calendar receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/d6009ff507b7f4194251/assessment-v3.json).

The `File(String)` reply omitted its reason and cited the empty-path rule
even though the pinned caller passes `"."` and compares canonical paths.
The assessment prompt and bounded reason retry now ask the model to
reconcile the actual inputs and assertion with the screen and to reconsider
a basis that describes a different input. Replay confirmed that the original
reply still fails validation and that the retry preserves the raw response.
The next P14 assessment pass needs a fresh local-model reply for this case.
[File receipt](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/P14/67b83420a56f187dd644) ·
[Assessment runner](search/screen_caller_assumptions.py).

The loopback model endpoint was unreachable, Slurm socket access was blocked,
and the shared runner logs did not advance during the checks. Runner status
outside this session remains unverified. This wake started zero campaign
runners and produced zero controlled subject runs or verified flaky failures.


## December 10 P14 caller campaign blocker wake at 03:23 UTC

Matched all 12 receipts to the compiler inventory and pinned AssertJ
revision `e8a696e8d08310b47e4444f92db0fc9d79e5f8cf`, checked the cited source
hashes against Temurin 11.0.33+10, and verified 84 saved file hashes. The
normal assessment loader imported all five explicit manual answers in
an isolated output directory. Four answers were corrected in their
standard receipt locations. Their originals are archived byte for byte
with hashes. The saved screens, assessments and campaign aggregates
were preserved.
[Wake events](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T032320617515Z/events.json) ·
[Offline replay and hashes](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T032320617515Z/triage-replay.json) ·
[Archived answers](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/blocker-wakes/20261210T032320617515Z/original-manual-reviews).

| Explicit escalation | Manual disposition |
| --- | --- |
| `File.getCanonicalFile()` | The linked `getCanonicalPath()` contract specifies an absolute, unique, system-dependent pathname within a fixed filesystem state. AssertJ canonicalizes both parent paths for the comparison. Only line 93 calls the real API in this batch. Lines 104 and 114 stub IOException handling. |
| `File.toURI()` | The cited test checks that `missing.txt` is absent and expects `RuntimeIOException` from `URLs.contentOf`. The URI represents that local pathname and the pinned file URL handler opens the corresponding file. The separate byte-content assertion uses a resource URL. |
| `Charset.availableCharsets()` (two batches) | `SortedMap.values()` iterates in ascending key order, and the charset map sorts canonical names case-insensitively. Both loops keep the last non-default charset. Required standard charsets ensure an alternative exists, and provider changes can change which alternative the fixture selects. |
| `LocalDate.of(int,int,int)` | The existing answer applies the linked `LocalDate.toString()` ISO-8601 contract to the fixture dates in 2000 and 2012. |

| Pending model work | Evidence and recovery |
| --- | --- |
| `StringBuilder.append(int)` | The old assessment changed punctuation in its class-level quote. The old screen carried an overload declaration and class text only. Added the inherited `AbstractStringBuilder.append(int)` Javadoc from lines 760–771, including its `String.valueOf(int)` and append guarantees. The contract loader passed matching-revision and mismatched-revision checks. The next regular P14 screen can refresh the candidate with the overload contract, then assess it if it clears the gate. |
| `Throwable.getStackTrace()`, `URL(String)`, `Timestamp.toString()` | The three saved conclusions omit their reasons. Offline replay exercised the existing bounded reason retry and kept the original replies rejected. Fresh assessments are pending. |
| `URI(String)`, `Path.startsWith(Path)` | The current validator can use each saved model question as its rationale in isolated replay. The shared aggregates still record assessment errors. The next model pass needs to reconcile the URI question with the port-less string in the collecting soft assertion and the Path question with the two Mockito stub sites. No manual disposition was added for these errors. |
| `LocalDate.toString()` | The saved reply hit its 360-token output limit. Offline replay sent the existing short-quote retry with a 720-token budget and kept the incomplete reply behind the gate. A complete local-model screen is pending. |

[P14 supplemental contracts](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/additional-contracts/P14.jsonl).

The loopback model endpoint was unreachable from this session. The
shared runner logs did not advance during the checks, and the sandbox
blocked the Slurm socket query. Runner status outside this session
remains unverified. This wake started zero runners and produced zero
controlled subject runs or verified flaky failures.
