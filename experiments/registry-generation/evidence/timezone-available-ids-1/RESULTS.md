# TimeZone available-ID ordering

December 6, 2026. Temurin 11.0.33+10, Qwen3-Coder-30B-A3B-Instruct Q4_K_M on one Lonestar6 A100, and the project copy of NonDex at repository base `22f4027`. The disabled entry `timezone-available-ids-order-v1` is in the [project registry](../../../../Agent/contracts/extensions/REGISTRY.json).

## Contract and implementation review

The preparation compiled and inventoried unchanged `TimeZones.java` from Commons Lang `d58c7ed8d4d3283ee5fbd01a866ce9a10ecf80a8`. It resolved the call to the static zero-argument method. The compiler used a fingerprinted JAR of production classes built from the same subject archive. The reference was fixed before model inference. The historical revision was dropped after a plain run had nine timezone display-name failures. The replacement revision sorts the returned IDs before the parameterized test consumes them, so this comparison checks that a legal perturbation preserves correct client behavior. [Frozen reference](expected-before-model.json) · [Inventory](preparation/selected-inventory.json) · [Historical baseline](rejected/historical-baseline.log)

The pinned method Javadoc requires an array of all supported IDs and specifies no order. A permutation under a fixed timezone database and alias configuration preserves the array type, ID references, multiplicities and contents. The implementation returns a fresh array through a synchronized factory. The registry hooks the single successful return after that work. The raw-offset overload shares the underlying array-building helper, so changing that helper would widen the experiment. The exact hook leaves the overload's bytecode and call path alone. [Documentation](preparation/d800ae87c575969f0175.json) · [Expanded sources](implementation/implementation.json) · [Composition](generation/composition.json)

The unmodified model classification recovered both direct facts and proposed a valid ID permutation. Its example referred to a receiver for the static method and its passage explanation partially contradicted its own membership extraction. The implementation assessment found the array-building code but suggested modifying the shared helper. The assistant retained the proposed variation and selected the exact public return hook. The first generated source and one repair produced the same ineffective swap for input with repeated IDs. A guided generation passed the original probe, but source review found that it could return the same order with an equal prefix. The final guided generation scans for a different ID, clones the original array and swaps the two existing references. Its source compiled unchanged. [Classification](classification/result.json) · [Assessment](assessment/result.json) · [Rejected attempts](rejected/) · [Final guidance](generation/input.json) · [Final source](../../../../Agent/contracts/extensions/payloads/src/timezone-available-ids-order-v1/java/util/TimeZoneGetAvailableIDsGeneratedOrder.java)

The full workflow used seven model requests, including four generation requests across three branches. The final payload passed all 19 controls, including the strengthened equal-prefix case, reference and multiplicity preservation, result independence, raw-offset overload bypass, disabled and excluded cases, and paired FULL and ONE seed replay. The staged registry entry passed the same suite on recomposition. The new deterministic outcome gate accepted the original example offline and rejected an ID substitution in the regression test. [Model request ledger](model-requests.json) · [Registry controls](generation/validation.json) · [Staged replay](generation/staged-validation.json) · [Offline outcome gate](classification/outcome-check-replay.json)

Exact stock NonDex `f1f407c` reached zero exploration opportunities in 24 warmed calls per seed for three FULL seeds and returned one ID order per process. The stock instrumented artifact contained no `TimeZone`, `ZoneInfo`, or `ZoneInfoFile` class. [Stock runtime results](stock/stock-probe.log) · [Stock bytecode and artifact identities](stock/manifest.json)

## Unchanged subject comparison

Every fork ran the same 10,112 parameterized cases of `FastDatePrinterTimeZonesTest`. The table counts forks. Each NonDex stage used two clean forks and six FULL forks across three seeds.

| Stage | Passing forks | FULL forks that selected the alternate |
| --- | ---: | ---: |
| Plain baseline | 1/1 | 0 |
| Project NonDex plugin, stock instrumentation | 8/8 | 0 |
| Registry candidate isolated | 8/8 | 6/6 |
| Registry candidate with stock instrumentation | 8/8 | 6/6 |
| Plain recheck | 1/1 | 0 |

Each seeded candidate fork recorded two eligible calls, one alternate and zero fallbacks. Fresh Surefire XML matched the baseline's case names and multiplicities in every fork and on the plain recheck. The observed outcome is a successful perturbation of a correctly order-insensitive subject. [Subject receipt](subject.json) · [XML verification and activation counters](subject-verification.json)

## Reproduce the validated entry

Use the pinned tools and an installed registry-enabled NonDex as in the [registry extension setup](../../../registry-extensions/README.md). Ensure `search/sources/commons-lang` is at the revision above. From the repository root, with a fresh output directory:

```sh
out=experiments/registry-generation/build/timezone-available-ids-replay
entry=timezone-available-ids-order-v1
python3.11 Agent/nondex_registry.py compose \
  --registry Agent/contracts/extensions/REGISTRY.json --candidate "$entry" --output "$out/compose"
python3.11 Agent/nondex_registry.py validate-entry \
  --compose "$out/compose/result.json" --entry "$entry" --output "$out/validation"
python3.11 experiments/registry-extensions/run_subjects.py \
  --case lang-timezone-ids --runs 3 --output "$out/subject"
python3.11 -m unittest Agent.tests.test_outcome_consistency
```

The saved requests and receipts preserve their original paths and hashes. Full subject XML, full command output and build products are under the ignored `experiments/registry-generation/build/timezone-available-ids-1/` in the original checkout. The experiment covers a scoped API and the tested JDK. Independent admission and unattended generation remain open.
