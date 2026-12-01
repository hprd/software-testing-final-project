# Model-written registry entries

This experiment has the local model, not the coding assistant, write the alternate behavior for NonDex registry entries for two APIs that stock NonDex does not perturb: `Hashtable.keys()` and `Files.list(Path)`. Each generated entry then goes through the same NonDex composition, control suite and unchanged subject tests as the hand-written entries in [registry-extensions](../registry-extensions/README.md). Results are in [RESULTS.md](RESULTS.md).

## Pipeline and who owns each stage

| Stage | Owner | Tool |
| --- | --- | --- |
| Documentation bundle for the exact API (Javadoc only, no implementation) | deterministic | `Agent/prepare_context.py --stage documentation`, with the fixtures in `fixtures/` |
| Call 1: contract facts and proposed alternatives | **model** | `Agent/analyze_api.py`, which applies its quotation and passage-coverage gates |
| Target facts: descriptor, invocation kind, return count, stock overlap | deterministic | `generate_registry_entry.py` (`javap`, stock instrumentation) |
| Payload source and guard choice | **model** | `generate_registry_entry.py`, one request plus at most one repair |
| Gates: JSON, guard vocabulary and applicability, source policy, compilation | deterministic | `generate_registry_entry.py` |
| Composition, hook, seeded choice, counters | deterministic (NonDex) | `nondex_registry.py compose` → `ComposeMain` |
| Controls | deterministic, written independently of any payload | `Agent/extensions/probes/*Probe.java` via `nondex_registry.py validate-entry` |
| Subject tests | deterministic | `experiments/registry-extensions/run_subjects.py --registry … --candidate …` |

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
