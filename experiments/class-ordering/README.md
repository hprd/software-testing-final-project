# Class declared method ordering reconstruction

This experiment takes the existing Class ordering proposal through explicit assistant review, implementation expansion, a live local-model assessment and a standalone executable perturbation. It reconstructs existing support; see [the NonDex coverage record](../../NonDex.wiki/SUPPORTED-APIS.md). The Java patch is authored by the coding assistant from a fixed permutation template. Local Qwen assesses the design; it does not generate this patch.

**The existing files under `src/` are reference implementations and independent controls.** The separate [Qwen generation experiment](QWEN-RESULTS.md) runs Calls 3 and 4 with the reference implementation withheld, preserving the first output and one repair unchanged. The helper improves after repair, but the generated transformer fails; the passing reference result is not a Qwen-generated-patch success.

## Reproduce the executable milestone

From the project root, run:

```sh
python3.11 experiments/class-ordering/run.py \
  --java-home /misc/scratch/hkp423/testing-tools/source-context-comparison/jdk-11.0.33+10 \
  --asm /misc/scratch/hkp423/testing-tools/maven-repository/org/ow2/asm/asm/9.9/asm-9.9.jar \
  --output experiments/class-ordering/build/new-run
```

Use a new output directory. Adjust the tool paths on another machine; the runner requires the reviewed Temurin 11.0.33+10 source archive and runtime build. No LLM call or download is needed to replay the executable witness with these installed dependencies.

A successful run reports `confirmed_scoped_order_dependency`. The runner expects one constructed order assertion to fail, so that failure is a successful experiment outcome. Failed builds/controls, wrong reversals, timeouts or unrelated failures leave the experiment inconclusive and return nonzero. Commands, versions, hashes, source snapshots and logs are saved in the output directory.

## Behavior and controls

ASM inserts one hook immediately before the original `Class.getDeclaredMethods()` successful return. The original method, its caller-sensitive annotation, caller/security checks, native retrieval, filtering and `copyMethods` execution stay in place. The helper reverses the copied result only for classes in `orderfixture`; unrelated types retain their original result. Empty and singleton results stay unchanged. Diagnostic counters measure successful-return hook execution in this single-threaded fixture.

The runner compares the full baseline and perturbed method descriptors, including modifiers, declaring types, bridge/synthetic flags, parameter types and return types, and requires the exact reversed sequence. Additional controls cover all access levels, inherited-method/constructor/class-initializer exclusions, interfaces, empty classes/interfaces, arrays, all primitive types and `void`, singletons, and compiler-generated bridge methods with distinct return types. Repeated calls and caller array/accessibility mutations check that cached method data has not been altered. A direct helper check verifies exact element references and duplicate multiplicities; that direct check also increments the counters in the unmodified controls process.

Separate JVMs exercise both security-denial branches before and after patching. An application caller reflecting on bootstrap `String` encounters an `accessDeclaredMembers` denial. A target defined in a sibling loader encounters package-access denial. Each requires the expected exception and zero successful-return hook invocations for the denied call.

The baseline adds the helper class to `java.base` so the same controls compile and run, but uses the unmodified `Class`. The perturbed run adds the transformed `Class`. The order-dependent test captures one unmodified method order and asserts that order later. It is a constructed consumer, not a newly discovered client bug. The runner requires passing unmodified checks, the expected patched assertion failure and a fresh passing unmodified recheck.

The scope excludes class redefinition, concurrency, resource-exhaustion behavior and arbitrary client libraries. Native bodies are not inspected or replaced. Fixed reversal is one ordering alternative rather than exhaustive exploration or seeded NonDex support.

## Reproduce the assisted analysis

Prepare the fixture using [the documentation-first commands](../../Agent/CONTEXT-PREPARATION.md), selecting `java.lang.Class.getDeclaredMethods()` with existing-support filtering disabled. Replace `PREPARATION` below with the new preparation directory.

```sh
python3.11 experiments/class-ordering/prepare_reviewed.py \
  --preparation PREPARATION --output experiments/class-ordering/build/reviewed

python3.11 Agent/expand_implementation.py \
  --preparation PREPARATION \
  --classification experiments/class-ordering/build/reviewed/result.json \
  --reviewed-input \
  --java-home /misc/scratch/hkp423/testing-tools/source-context-comparison/jdk-11.0.33+10 \
  --output experiments/class-ordering/build/expansion

python3.11 Agent/analyze_api.py \
  --documentation PREPARATION/bundles/4e63fb7351743955ccbc.json \
  --classification experiments/class-ordering/build/reviewed/result.json \
  --reviewed-input \
  --implementation experiments/class-ordering/build/expansion/implementation.json \
  --endpoint http://127.0.0.1:8080 --max-output-tokens 2400 \
  --output experiments/class-ordering/build/assessment
```

Start the [local server](../../local-llm/README.md) before assessment. The recorded milestone used a separate server on port 18081. The normal candidate route still accepts only model classifications that pass current evidence/coverage checks. `--reviewed-input` explicitly selects assisted development and retains quotation, passage coverage, source-version and nine-rule Class-reference checks. A reviewed candidate is rejected without the flag, and an ordinary model record is rejected as a reviewed input.

`prepare_reviewed.py` verifies that fresh selected documentation matches the historical reconstruction text. It preserves attempt 5's answer, consolidates overlapping ordering proposals, removes unsupported type-identity claims, restores omitted empty-result/security conditions, and records 18 facts. The reviewer is the coding assistant; this is not independent human validation or automatic discovery. Call 2 receives the original answer, correction explanations, reviewed proposal, complete guarantees and actual source excerpts. Native and deferred dependencies remain explicit gaps.

See [RESULTS.md](RESULTS.md) for the selected run and evidence. OpenJDK/Temurin source excerpts retain the upstream [license](../source-context-comparison/evidence/JDK-LICENSE.txt), [additional information](../source-context-comparison/evidence/JDK-ADDITIONAL-LICENSE-INFO.txt) and [assembly exception](../source-context-comparison/evidence/JDK-ASSEMBLY-EXCEPTION.txt).

Fresh `prepare_reviewed.py` output now includes typed facts and two concrete outcomes. Historical `evidence/run-1/reviewed/result.json` remains unchanged; replaying that older input through expansion, assessment or generation requires both `--reviewed-input` and `--legacy-reviewed-schema`. New inputs use the stricter schema by default. See the [next milestone](../../PROJECT_OVERVIEW.md#immediate-next-steps-generated-helper-with-bounded-feedback) for helper-only generation; the retained generator still requests both helper and transformer.
