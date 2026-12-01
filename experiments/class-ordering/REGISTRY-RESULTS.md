# External registry composition results

> **Superseded route (later November 30):** the same composition and seeded choice now run inside the
> project's NonDex fork, consuming `Agent/contracts/extensions/REGISTRY.json` from the Maven goal. The
> 23 cases below pass there with identical decision traces; see
> [registry-extensions/RESULTS.md](../registry-extensions/RESULTS.md). This report and its companion
> remain the pinned-NonDex (`f1f407c`) record.

November 30, 2026. The deterministic companion now plans, composes and validates
the reviewed Class transformation alongside stock NonDex. NonDex source and
existing JARs are unchanged. This reconstructs existing support; authoritative
stock coverage remains [SUPPORTED-APIS.md](../../NonDex.wiki/SUPPORTED-APIS.md).

## What runs

1. `Agent/extension_registry.py plan` resolves the external JSON entry, verifies
   pinned JDK/source/tool/evidence hashes and inspects freshly generated stock
   instrumentation. It reports explicit replacement of one exact stock hook.
2. `build` compiles the accepted transformation unchanged, generates the package
   guard and seeded-choice adapter, replaces the hook and emits `augmented.jar`.
   The other stock entries and Class methods are checked for preservation.
3. `validate` launches isolated fixture JVMs with that artifact and unchanged
   NonDex runtime in one `java.base` patch. It preserves commands, output and
   NonDex reports; compilation alone never counts as validation.

The accepted Qwen transformation still has SHA-256
`e2f5978327c9bca230a24d14e55edf5cea061876082dbb300f556f10f5c663ca`.
The coding assistant authored the registry tools, adapter and controls. This
stage made **zero LLM requests** and did not change the accepted transformation.
The prior source review is assistant-authored, not independently human reviewed.

The adapter shuffles a fresh two-marker array through the public NonDex runtime
to choose original or reversed order. It uses the existing seed, FULL/ONE mode,
filter, range and opportunity accounting. No independent RNG or private runtime
field access is used. Disabled or out-of-scope calls invoke the original stock
shuffle; fixture force-original/force-reverse modes are separate controls.

## Validation and evidence

[Verification](evidence/registry-1/verification.json),
[plan](evidence/registry-1/plan/result.json),
[build](evidence/registry-1/build/result.json), and
[execution receipt](evidence/registry-1/validation/result.json) record the final
`registry-3` build/run. The final augmented artifact is archived under
[artifacts](evidence/registry-1/artifacts/augmented.jar); its SHA-256 is
`63eed7097f991bcb3f0c8c9a12a7190e191ef220b4bb055c6b846a674be57caf`.
The evidence directory retains original execution paths in receipts, source
snapshots, the complete final validation tree and a content-hash manifest.

- All **23 runtime cases passed** under `-Xverify:all`: unmodified contents;
  stock comparison; paired original/reversal/original witness and expected
  constructed order-dependency assertion; contents, access flags, copy isolation,
  empty/special types, bridge/interface methods and duplicate references; both
  security-denial branches with zero return-hook activity; disabled/out-of-scope
  fallback; excluded filter/range; unrelated stock field instrumentation; FULL
  and ONE with three seeds, each repeated twice.
- Each measured target trace had exactly 24 opportunities. Included traces had
  24 actual explorations; excluded traces had zero and never invoked the payload.
  Seeded original/alternate decisions replayed for the controlled trace. This
  does not assume that incidental reflection order matches across JVMs.
- Exactly one stock hook was replaced, with no remaining stock hook in that
  method. All 30 unrelated stock artifact entries remained byte-identical;
  instruction/metadata traces for the other 138 Class methods were unchanged.
- Two builds from the same final plan produced identical augmented JAR bytes.
  **Fresh-plan recheck (a later session, November 30):** a new
  plan/build/validate run (`build/registry-4/`, ignored) also passed all 23
  cases with zero model requests. Its augmented JAR hash differs
  (`f0ffb12e877016981a266b4fdb7e7e2e0446c92c30af034a7dea0aef22fbf055`)
  only because of `META-INF/external-nondex.json`. Every other entry matches the
  archived artifact. The stock NonDex instrumenter writes current ZIP
  timestamps, so `stock.jar` entry contents match across plans but its file
  hash does not. That hash enters the plan fingerprint embedded in the
  manifest. Byte-identical output is therefore established per plan, not
  across independent plans. Normalizing stock entry contents into the
  fingerprint would remove this difference; that change is not implemented.
- All **13 companion tests passed**, including real bytecode replacement and
  rejection of overlap, wrong overload/count, stale or unbound evidence,
  unsupported receiver guard, missing package boundary and tampered plans.
- The upstream offline Maven common/instrumentation reactor completed
  `BUILD SUCCESS`. Its two instrumentation tests were **skipped**; they do not
  supply additional passing-test evidence. The execution phase ran successfully.
- All 361 files covered by the four prior evidence manifests were unchanged.

Two earlier control failures are preserved under `earlier-controls/`. The first
used a filter without Java 11's `java.base/` stack-frame prefix, so no exploration
was selected. The corrected filter targets the actual API frame. The second
loaded permission-check dependencies after installing the fixture security
manager, recursively entering stock ConcurrentHashMap instrumentation. The
fixture now resolves those dependencies before installing the manager. Neither
failure caused a model request or a change to NonDex or the generated behavior.

## Reproduce and continue

Use the three commands in [Agent/README.md](../../Agent/README.md#external-registry-planner-and-composer-v1-pinned-nondex)
with fresh output directories. The local final run is
`experiments/class-ordering/build/registry-3/`; these build outputs are ignored,
while the archived evidence is tracked by the main project.

The current entry stays disabled and requires explicit `--candidate` staging.
Automatic result status is `integrated_controls_passed_requires_review` with
`production_admission: false`. The prototype format still uses its initial
`external-nondex-registry-design-1` schema identifier. Scope is pinned Temurin
11.0.33+10, concrete zero-argument reference-array methods on `java.lang.Class`;
the available execution suite covers only `getDeclaredMethods`. This is a
single-threaded development fixture, not broad JDK, concurrency or subject
validation. Runtime diagnostic counters are not thread-safe telemetry.

Next, review the staged artifact and add a companion launcher for a real Maven
subject, recording seeds, activation and fresh reports without changing NonDex.
The stock `mvn nondex:nondex` goal does not consume this registry. After that,
select an actually uncovered API through the authoritative coverage check,
extend deterministic templates/controls where needed, and repeat the same
admission and execution gates. A registry entry alone cannot introduce a new
behavior family or establish its legality.
