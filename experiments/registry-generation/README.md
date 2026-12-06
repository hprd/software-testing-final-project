# Registry generation experiments

The original experiment has the local model write alternate behavior for `Hashtable.keys()` and `Files.list(Path)`. Each generated entry goes through NonDex composition, controls and unchanged subject tests. [Original results](RESULTS.md). The later [unattended ISO-country run](evidence/iso-countries-unattended-1/RESULTS.md) used the local model for contract classification and feasibility assessment, then generated the payload from a reviewed deterministic array primitive.

## Run the unattended array pipeline

With the pinned JDK, Maven repository, project NonDex build and local model server, run the [ISO-country replay command](evidence/iso-countries-unattended-1/RESULTS.md#replay). `extension_pipeline.py` starts from an exact API fixture. Call 1 extracts facts and proposes alternatives; a source-quote rule corrects a narrow set of mislabeled fact kinds; Call 2 assesses feasibility. Tooling selects a candidate only when the two sample arrays preserve membership and a source-backed all-elements guarantee is present. The reviewed primitive creates the payload and the generic `StringArrayReturnProbe` validates it through NonDex. The command then runs the selected unchanged subject case if controls pass. It stages the candidate disabled for independent admission review. Target discovery and subject selection still require inputs before launch.

## Pipeline and who owns each stage

The default design places implementation feasibility (Call 2) and contract review between classification and generation. This experiment invokes the registry generator separately with an explicit classification and selected alternative. It implements the default generation loop with concrete tool diagnostics and up to one repair. [Pipeline design](../../PROJECT_OVERVIEW.md#model-calls-and-execution).

| Stage | Owner | Tool |
| --- | --- | --- |
| Documentation bundle for the exact API (Javadoc only, no implementation) | deterministic | `Agent/prepare_context.py --stage documentation`, with the fixtures in `fixtures/` |
| Call 1: contract facts and proposed alternatives | **model** | `Agent/analyze_api.py`, which applies its quotation and passage-coverage gates |
| Target facts: descriptor, invocation kind, return count, stock overlap | deterministic | `generate_registry_entry.py` (`javap`, stock instrumentation) |
| Call 3: payload source and guard choice | **model** | `generate_registry_entry.py` |
| Gates: JSON, guard vocabulary and applicability, source policy, compilation | deterministic | `generate_registry_entry.py` |
| Composition, hook, seeded choice, counters | deterministic (NonDex) | `nondex_registry.py compose` → `ComposeMain` |
| Controls | deterministic, written independently of any payload | `Agent/extensions/probes/*Probe.java` via `nondex_registry.py validate-entry` |
| Repair when actionable diagnostics are available | **model** | `generate_registry_entry.py`, at most one additional generation request, then rerun the checks |
| Subject tests | deterministic | `experiments/registry-extensions/run_subjects.py --registry … --candidate …` |
| Admission review | independent reviewer | Passing candidates can be staged disabled with `generate_registry_entry.py admit`. Enabling requires review. |

The model never receives the hand-written payloads (`HashtableKeysOrder`, `FilesListOrder`), the probe sources or the subject tests. The generated payload class names (`HashtableKeysGeneratedOrder`, `FilesListGeneratedOrder`) differ from the hand-written ones, so the two cannot be confused when composed.

The probes check contract-level properties, not a particular order:
- same elements and multiplicity
- a different order for two or more distinct elements
- determinism for the same input
- exhaustion, laziness, close and exception behavior where the API has them
- guard bypasses for the predicates the entry declares
- the same-JVM order witness, filter and range exclusion, and FULL/ONE seed replay

They were generalized from the hand-written suites before any model run, and both hand-written entries still pass them.

## Reproduce

Requires `NonDex/` built and installed, Temurin 11.0.33+10, the offline Maven repository, and a local model server (`PORT=18080 local-llm/serve.sh`). Use fresh output directories.

```sh
J=/path/to/jdk-11.0.33+10; M=/path/to/mvn; R=/path/to/maven-repository
B=experiments/registry-generation/build
python3.11 Agent/prepare_context.py --source experiments/registry-generation/fixtures/HashtableKeysFixture.java \
  --java-home $J --maven $M --maven-repo $R --offline --stage documentation --output $B/docs/hashtable \
  --select 'java.util.Hashtable.keys()' --main-class HashtableKeysFixture
python3.11 Agent/analyze_api.py --documentation $B/docs/hashtable/bundles/*.json --output $B/call1/hashtable \
  --endpoint http://127.0.0.1:18080 --timeout 1500
python3.11 Agent/generate_registry_entry.py run --target 'java/util/Hashtable.keys()Ljava/util/Enumeration;' \
  --documentation $B/docs/hashtable/bundles/*.json --classification $B/call1/hashtable/result.json \
  --entry-id hashtable-keys-generated-v1 --output $B/generate/hashtable
python3.11 experiments/registry-extensions/run_subjects.py --case lang-hashtable --runs 10 \
  --registry $B/generate/hashtable/attempt-1/REGISTRY.generated.json --candidate hashtable-keys-generated-v1 \
  --output $B/subjects/lang-hashtable
```

Use `Files.list` analogously, with `FilesListFixture`, selector `java.nio.file.Files.list(java.nio.file.Path)`, target `java/nio/file/Files.list(Ljava/nio/file/Path;)Ljava/util/stream/Stream;` and case `io-files`. If Call 1 fails its gates, the failure is kept. Generation can then proceed only from an explicitly reviewed classification (`--reviewed`), and the route is recorded.

## Run the review-gated pipeline

With the same prerequisites, select either `java.util.Hashtable.keys()` or `java.nio.file.Files.list(java.nio.file.Path)`. The command copies the corresponding fixture into the run directory and uses the pinned Java and Maven paths. A failing classification stops before expansion. The Files.list development profile uses `--batched --grounded-quotes` on a one-slot server. It selects numbered citations from the source and distinguishes permissions from guarantees. Use `--batched --target-prose` to replay the v17 prompt.

```sh
python3.11 Agent/extension_pipeline.py --target 'java.nio.file.Files.list(java.nio.file.Path)' \
  --output experiments/registry-generation/build/extension-files-1 --batched --grounded-quotes \
  --assessment-max-output-tokens 1200
```

On a one-slot 16K server, this gives Call 2 room for the Files.list implementation evidence and its response. The token check still stops the call if both do not fit. Call 1 uses its own batch and proposal limits.

To resume a stopped classification, supply `--reviewed-classification PATH` with the same target and output. Use the [reviewed development format](../../Agent/CONTEXT-PREPARATION.md#gather-implementation-then-call-2) and bind it to this run's exact documentation and original classification. The same citation and coverage checks apply.

If the selected alternative is eligible after assessment, the command writes `candidate-for-review.json` and prints its SHA-256. Inspect the selection, source, assessment and applicable guarantees. Record the reviewer, approved scope and digest in a JSON file with keys `reviewer`, `scope`, and `candidate_sha256`. Resume with the same target and output plus `--approval PATH`. Changing the bound evidence or supplying the wrong digest blocks generation.

The shared `model-requests.json` ledger counts each inference request attempt, including batches and repair, against the default cap of ten. A passing generation leaves a staged registry in the run directory. Independent review still gates enabling an entry. [Recorded run and checks](RESULTS.md#review-gated-pipeline-and-fileslist-primitive).

## Replay the Hashtable demo

The [presentation progress](../../HANDOFF.md#presentation-progress) section links the saved payload, controls, and assertion log. To replay the subject comparison in the same checkout, use the local registry from its generation run. This uses Java and Maven only.

```sh
python3.11 experiments/registry-extensions/run_subjects.py \
  --case lang-hashtable --runs 10 \
  --registry experiments/registry-generation/build/pipeline-hashtable-2/generation/attempt-1/REGISTRY.generated.json \
  --candidate hashtable-orchestrated-v1 \
  --output experiments/registry-generation/build/pipeline-hashtable-subject-replay
```

[Resume results](RESULTS.md#lonestar6-resume).

## Replay the assisted Files.list subject comparison

The staged `files-list-assisted-v3` entry uses the model's Java source unchanged. The local model received a reviewed contract and explicit implementation guidance after earlier failures. The existing registry payload can be exercised with Java and Maven using a fresh output directory. [Generation evidence](RESULTS.md#assisted-fileslist-generation-and-subject-comparison).

```sh
python3.11 experiments/registry-extensions/run_subjects.py \
  --case io-files --runs 10 --candidate files-list-assisted-v3 \
  --output experiments/registry-generation/build/files-list-assisted-subject-replay
```

## Run the untuned File.list stock control

The [frozen expectation](evidence/file-list-stock-reconstruction-1/expected-before-model.json) records the exact method, expected ordering variation, and contract checks before any model output. This trial deliberately overrides the existing-support routing to reconstruct a stock behavior. Use the pinned A100 server and Java toolchain. [Server restart](../../TACC-SETUP.md#restart-on-a-new-a100-allocation).

```sh
out=experiments/registry-generation/build/file-list-stock-reconstruction-1
mkdir -p "$out/fixture"
cp experiments/registry-generation/fixtures/FileListFixture.java "$out/fixture/"
mapfile -t project_paths < <(PYTHONPATH=Agent python3.11 -c \
  'import project_paths as p; print(p.JAVA_HOME, p.MAVEN, p.MAVEN_REPO, sep="\n")')
python3.11 Agent/prepare_context.py --source "$out/fixture/FileListFixture.java" \
  --select 'java.io.File.list()' --main-class FileListFixture --no-check-existing-support --offline \
  --java-home "${project_paths[0]}" --maven "${project_paths[1]}" --maven-repo "${project_paths[2]}" \
  --output "$out/preparation"
docs=("$out"/preparation/bundles/*.json)
python3.11 Agent/batched_call1.py --grounded-quotes --server-slots 1 \
  --documentation "${docs[0]}" --output "$out/classification"
```

Use a fresh output directory for a replay. The isolated fixture directory keeps implementation expansion's source-integrity check scoped to the fixture supplied at preparation.

If classification reports `classification_proposal_requires_review` and `alternatives_found`, run feasibility against the same artifacts.

```sh
python3.11 Agent/expand_implementation.py --preparation "$out/preparation" \
  --classification "$out/classification/result.json" --java-home "${project_paths[0]}" \
  --output "$out/expansion"
python3.11 Agent/analyze_api.py --documentation "${docs[0]}" --classification "$out/classification/result.json" \
  --implementation "$out/expansion/implementation.json" --max-output-tokens 1200 \
  --endpoint http://127.0.0.1:18080 --output "$out/assessment"
```

Score the first run against the frozen expectations for permitted ordering, base-name membership, special-link exclusions, empty and null results, and the security exception. Compare any proposed interception with the exact `File.list()` array-return hook and its three Java 11 stock audit seeds. Preserve rejected outputs and incomplete runs. The current generator rejects stock-instrumented targets, so the run ends at analysis or feasibility. [Stock hook and runtime audit](../../NonDex.wiki/verification/COVERAGE-MATRIX.md).

## Replay the Files.list primitive selection

Start the pinned A100 server. Submit either archived request once to replay that condition. The second request supplies the behavioral constraints and omits the earlier approval text that named the swap. Inspect the choice and rationale before composing the selected entry. [Scoring and scope](RESULTS.md#fileslist-primitive-selection).

```sh
request=experiments/registry-generation/evidence/files-list-primitive-selection-2/selection/request.json
out=experiments/registry-generation/build/files-list-primitive-selection-replay
mkdir "$out"
curl -fsS http://127.0.0.1:18080/v1/chat/completions -H 'Content-Type: application/json' \
  --data-binary "@$request" --output "$out/response.json"
```

For a supported first-pair selection, run the existing disabled entry's controls.

```sh
entry=files-list-first-pair-swap-v1
python3.11 Agent/nondex_registry.py compose --registry Agent/contracts/extensions/REGISTRY.json \
  --candidate "$entry" --output "$out/compose"
python3.11 Agent/nondex_registry.py validate-entry --compose "$out/compose/result.json" \
  --entry "$entry" --output "$out/validation"
```
