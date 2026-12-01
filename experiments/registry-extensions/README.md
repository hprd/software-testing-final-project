# Registry extensions through the NonDex Maven goal

This experiment runs unchanged subject tests through `mvn nondex:nondex` from the project's NonDex fork. The fork reads [Agent/contracts/extensions/REGISTRY.json](../../Agent/contracts/extensions/REGISTRY.json). NonDex contains only the generic registry mechanism ([fork documentation](../../NonDex/docs/registry-extensions.md)). Each API's alternate behavior is a reviewed payload in the registry. The design is [PROJECT_OVERVIEW.md §8](../../PROJECT_OVERVIEW.md#8-integrate-through-an-external-registry-consumed-by-nondex); results are in [RESULTS.md](RESULTS.md).

## Entries exercised

| Entry | Target | Kind | Payload | Guard |
| --- | --- | --- | --- | --- |
| `class-declared-methods-reversal-v1` | `Class.getDeclaredMethods()` | Reconstruction: replaces the stock hook | Unchanged Qwen transformation (reversal) | Receiver in `orderfixture.`, ≥ 2 methods |
| `class-declared-methods-reversal-commons-lang-v1` | same | Reconstruction scope variant | same payload | Receiver in `org.apache.commons.lang3.`, ≥ 2 methods |
| `hashtable-keys-reversal-v1` | `Hashtable.keys()` | **New coverage**: no stock hook | Snapshot and reverse the key enumeration | Exact `java.util.Hashtable` receiver, ≥ 2 keys |
| `files-list-first-pair-swap-v1` | `Files.list(Path)` | **New coverage**: no stock hook | Lazily swap the first two entries | Default filesystem |

All entries are `"enabled": false` and are staged per run with `-DnondexRegistryCandidates`. The Hashtable and Files.list payloads were written by the coding assistant from the [manual witnesses](../manual-perturbations/README.md). Their fixture-specific selection (exact keys, a test-name stack check, an odd/even call schedule) was removed. The registry guard and NonDex's seeded choice replace it. They are not model-generated.

## What runs

1. **Controls** ([Agent/nondex_registry.py](../../Agent/nondex_registry.py)): `compose` builds stock instrumentation with the fork and calls NonDex's own `ComposeMain`. `validate-class` reruns the 23-case Class suite from the v1 companion against that output. `validate-entry` runs 19-case suites for Hashtable and Files.list from [Agent/extensions/probes/](../../Agent/extensions/probes/). These cover payload controls without NonDex, contents/multiplicity, guard bypass, the production-disabled fallback, the same-JVM order witness, filter/range exclusion and FULL/ONE replay for three seeds × two repetitions.
2. **Subject runs** ([run_subjects.py](run_subjects.py)), from a fresh `git archive` of each pinned subject:
   - `baseline`: plain `mvn test`.
   - `stock`: the fork with no registry.
   - `registry-isolated`: one candidate, with `nondexFilter` set to the target API frame so only that API explores.
   - `registry-combined`: the candidate together with all stock perturbations.
   - `recheck`: plain `mvn test`.

   Each NonDex stage uses 10 seeds (`nondexRuns=10`, one clean run). The script records each execution's seed, NonDex counters, the per-extension `extensions` report and fresh Surefire XML.
3. **Composer admission tests** ([Agent/tests/test_nondex_registry.py](../../Agent/tests/test_nondex_registry.py)): 17 tests of real composition against tampered registries, determinism and reuse.

## Reproduce

Requires the fork built and installed (`2.2.5-registry-SNAPSHOT`), Temurin 11.0.33+10, Maven 3.9.9 and the subjects' dependencies in the offline repository, as in [NONDEX-TEST-RESULTS.md](../manual-perturbations/NONDEX-TEST-RESULTS.md). The script defaults point at this workspace's paths.

```sh
# Build and install the fork (from NonDex/, on branch registry-extensions)
mvn -o -B -Dmaven.repo.local=$REPO -DskipTests -Drat.skip=true -Dmaven.javadoc.skip=true \
  -pl nondex-maven-plugin -am install

# Payloads are already packaged; repackage after editing a payload source:
python3.11 Agent/nondex_registry.py package --registry Agent/contracts/extensions/REGISTRY.json --entry hashtable-keys-reversal-v1

# Controls
O=experiments/registry-extensions/build/controls-new
python3.11 Agent/nondex_registry.py compose --registry Agent/contracts/extensions/REGISTRY.json \
  --candidate hashtable-keys-reversal-v1 --candidate files-list-first-pair-swap-v1 --output $O/compose
python3.11 Agent/nondex_registry.py validate-entry --compose $O/compose/result.json \
  --entry hashtable-keys-reversal-v1 --output $O/hashtable
python3.11 -m unittest Agent.tests.test_nondex_registry

# Subject runs: lang-hashtable, io-files, lang-class
python3.11 experiments/registry-extensions/run_subjects.py --case lang-hashtable --runs 10 \
  --output experiments/registry-extensions/build/subjects-new/lang-hashtable
python3.11 experiments/registry-extensions/summarize.py experiments/registry-extensions/build/subjects-new/lang-hashtable/result.json
```

Or directly in a subject checkout:

```sh
mvn -o edu.illinois:nondex-maven-plugin:2.2.5-registry-SNAPSHOT:nondex -Dtest='StreamsTest#testOfEnumeration' \
  -DnondexRegistry=/abs/path/Agent/contracts/extensions/REGISTRY.json \
  -DnondexRegistryCandidates=hashtable-keys-reversal-v1
```

Use fresh output directories. `build/` is ignored. Selected evidence is in `evidence/`, hashed in `evidence/evidence-manifest.json`; subject checkouts, archives and stock JARs are excluded. The development run `build/run-1/`, made before a manifest-reporting fix, is not archived.
