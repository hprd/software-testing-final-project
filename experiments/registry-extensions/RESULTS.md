# Registry extension results

November 30, 2026. NonDex with registry support (`2.2.5-registry-SNAPSHOT`; code commit `c9bcd54`, made while NonDex was a submodule; now tracked as `NonDex/`), Temurin 11.0.33+10, Maven 3.9.9. Zero model requests in this stage. Evidence: [evidence/](evidence/), with hashes in [evidence-manifest.json](evidence/evidence-manifest.json).

## Summary

- **NonDex without a registry behaves like stock NonDex.** Its instrumentation output matches the pinned stock JAR entry for entry (31/31). The wiki's coverage verifier, rerun on the registry code, reproduced the pinned audit exactly on Java 8 and Java 11: 15 registered classes, 20 selectors, the same hook signatures, and identical results for all 175 probes × 3 seeds. All 92 upstream `nondex-test` tests pass on both JDKs. In the shared Maven repository, the stock `2.2.5-SNAPSHOT` artifacts are unchanged.
- **The Class reconstruction runs through NonDex's own composer.** All 23 v1 control cases pass. The seeded decision traces are identical to those of the v1 companion for all 12 FULL/ONE seed runs.
- **Two APIs that stock NonDex does not cover now expose real order dependencies through `mvn nondex:nondex`**, on unchanged tests, with an unperturbed baseline and recheck that both pass:
  - `Hashtable.keys()`: Commons Lang `StreamsTest#testOfEnumeration` failed in 12/20 executions. Stock NonDex: 0/20.
  - `Files.list(Path)`: Commons IO `IOBinaryOperatorStreamTest#testReduce` failed in 3/10 executions. Stock NonDex: 0/10.

  With `nondexFilter` restricted to the target API, the failures still occur. The only explorations in those runs are the extension's own choices.

## Controls

| Suite | Cases | Result | Evidence |
| --- | --- | --- | --- |
| Class reconstruction (v1 suite, now on NonDex's composer) | 23 | passed | [class-validation](evidence/controls-1/class-validation/result.json) |
| `hashtable-keys-reversal-v1` | 19 | passed | [hashtable](evidence/controls-1/hashtable-keys-reversal-v1/result.json) |
| `files-list-first-pair-swap-v1` | 19 | passed | [files-list](evidence/controls-1/files-list-first-pair-swap-v1/result.json) |
| Composer admission/determinism tests | 17 | passed | `Agent/tests/test_nondex_registry.py` |

Composition: the Class entry replaced exactly one stock hook and verified the other 138 Class methods unchanged; 30 stock entries were untouched. The Hashtable and Files.list entries each added one hook with no stock overlap. 45 and 82 unrelated methods were verified unchanged, and all 31 stock entries were untouched ([manifests](evidence/controls-1/new-compose/registry/)).

The Hashtable suite checks:
- an exact reversal with multiplicity for tables of 0, 1, 2, 5 and 40 keys
- the size guard
- exhaustion behavior (`NoSuchElementException`)
- that `elements()` and `keySet()` do not reach the hook
- the subclass bypass; `Properties` overrides `keys()` and never reaches the hook
- a same-JVM order witness: `[One, Two]` → `[Two, One]`
- disabled, filter- and range-excluded fallback
- seed replay

The Files.list suite checks:
- membership and a first-pair swap for directories of 0, 1, 2 and 5 entries
- that the payload does not traverse at construction and reads ahead exactly two entries on `findFirst()`
- close propagation, using `/proc/self/fd` counts
- rejection of a closed stream
- that a missing directory throws before the hook
- the non-default (zip) filesystem bypass
- a same-JVM cross-listing witness
- exclusion, fallback and seed replay

## Subject runs

Each NonDex stage ran 10 seeds. Commons Lang has two Surefire configurations, so it reports 20 executions.

| Case | Stage | Failing executions | NonDex `SHUFFLES` per execution | Extension (alternates / eligible) |
| --- | --- | --- | --- | --- |
| Commons Lang `StreamsTest#testOfEnumeration`, `hashtable-keys-reversal-v1` | stock | 0 / 20 | ≈7,320 | — |
| | registry-isolated | **12 / 20** | 4 | 0–4 / 4 |
| | registry-combined | **12 / 20** | ≈7,324 | 1–4 / 4 |
| Commons IO `IOBinaryOperatorStreamTest#testReduce`, `files-list-first-pair-swap-v1` | stock | 0 / 10 | ≈613 | — |
| | registry-isolated | **3 / 10** | 2 | 0–2 / 2 |
| | registry-combined | **3 / 10** | ≈615 | 0–2 / 2 |
| Commons Lang `MethodUtilsTest` (68 tests), `class-declared-methods-reversal-commons-lang-v1` | stock | 0 / 20 | ≈18,950 | — |
| | registry-isolated | 0 / 20 | 223 | 81–98 / 172 |
| | registry-combined | 0 / 20 | ≈18,950 | 70–99 / 172 |

Baseline and recheck passed in all three cases (1, 1 and 68 tests).

- **Hashtable:** every failure is the test's ordered assertion at `StreamsTest.java:246`, `expected: <[OneOne, TwoTwo]> but was: <[TwoTwo, OneOne]>`. That is the same assertion the manual witness exposed. Each execution made 4 eligible `keys()` choices. Which of them belongs to the test's own table was not separately instrumented. All 12 failing executions had at least 2 alternates, and every execution with 0 or 1 alternates passed.
- **Files.list:** every failure is the cross-listing equality at `IOBinaryOperatorStreamTest.java:102`, for example `expected: <…/.gitattributes> but was: <…/.asf.yaml>`. The test lists the same directory twice. In every execution where exactly one of the two listings took the alternate order (`alt=1`), the test failed. Every execution with `alt=0` or `alt=2` passed, because two identically ordered listings agree. This matches the test's assumption that independent listings return the same first entry.
- **Class (reconstruction):** the entry activated about 85 times per execution on `org.apache.commons.lang3` receivers. No test failed. This is consistent with stock NonDex already perturbing this method and does not add coverage. `nondexFilter` selects an API frame, so in the isolated stage it also admits the 51 stock-fallback shuffles from calls outside the guard (223 = 172 entry choices + 51).

Runtime overhead was negligible in these focused runs; stage times for each case were within about 2 s of one another.

## Attribution and limits

The isolated stage is the attribution control. Its filter matches only the target API's frame. Stock hooks still count opportunities but do not explore, and the per-extension counters show the extension produced the alternates. Combined with a passing unperturbed baseline and recheck, and the same assertion as the manual witnesses, the Hashtable and Files.list failures are **scoped dependencies exposed by validated registry extensions**. They are not tool-induced failures of the subject.

Limits:
- The payloads, guards and controls were written and reviewed by the coding assistant. No independent human review has taken place, and the entries remain `"enabled": false`.
- Scope is single-JDK (Temurin 11.0.33+10), `java.base`, with focused tests rather than full subject suites.
- The Hashtable reversal snapshots the enumeration eagerly while `keys()` holds the table lock. The Files.list wrapper reads ahead two entries, which can shift when an I/O error becomes visible. Concurrent mutation and custom filesystem providers are outside scope.
- The choice is binary (original or alternate), not a full permutation.
- These two APIs were found earlier by a manual search. This stage demonstrates registry integration, not automatic discovery or LLM-generated payloads.

## After converting NonDex to a tracked folder

NonDex was then imported as a plain directory, blob-identical to `1c5f015`. On the committed tree (`3a8804c`), the verifier again reproduced the stock audit on Java 8 and 11, with 92/92 upstream tests passing ([java8](../../NonDex.wiki/verification/java8-registry-results.json), [java11](../../NonDex.wiki/verification/java11-registry-results.json)). The rebuilt plugin, the 17 composer tests and the Files.list suite (19/19) all pass. A fresh Commons IO run gave the same outcome: stock 0/10, isolated 3/10, combined 3/10 ([post-conversion evidence](evidence/post-conversion/io-files/result.json)). These runs record NonDex by project commit and content digest instead of a submodule revision.
