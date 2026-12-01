# Project progress

Last updated: December 1, 2026. [HANDOFF.md](HANDOFF.md) is the operational record; [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md) describes the goals and roadmap.

The project investigates using a local language model to help extend NonDex to Java APIs that permit multiple valid behaviors. The intended outcome is to expose tests that depend on one particular behavior, while preserving the API contract.

## What has been demonstrated

- A review-gated pipeline connects documentation analysis, implementation assessment, payload generation and registry validation for two fixture-backed targets. It does not yet automatically extend arbitrary APIs. See [workflow](Agent/WORKFLOW.md).
- A model-written `Hashtable.keys()` payload, based on an assistant-reviewed contract, passed 19 controls and exposed the expected Commons Lang assertion in 12 of 20 recorded runs; stock NonDex exposed it in none. The entry remains disabled pending independent review. [Evidence](experiments/registry-generation/RESULTS.md).
- Hand-written Hashtable and `Files.list()` registry entries exposed scoped order dependencies. Separate standalone patches and controls provide reference witnesses. [Registry results](experiments/registry-extensions/RESULTS.md) · [Manual experiments](experiments/manual-perturbations/README.md).
- A manually investigated collector witness found a Commons Lang test that fails when `Collectors.toList()` returns an unmodifiable list. It needs independent contract review and is not integrated into NonDex. [Evidence](experiments/classifying-nondeterministic-specification/evidence/uncovered-tolist-20261201/RESULTS.md).

## Limits and next work

Model classifications have omitted or misclassified guarantees, and passing quotation and coverage checks does not establish semantic correctness. Repeated short-excerpt development results are not a held-out accuracy estimate; full collector requests timed out or reached output limits. [Development results](Agent/evaluation/documentation-loop/RESULTS.md). Files.list generation failed its source gate and requires further work on resource closure and read-ahead behavior. The next recorded trial is the stock `File.list()` reconstruction control, followed by independent contract review and broader evaluation. See the [handoff](HANDOFF.md#pipeline-checkpoint-before-the-untuned-trial) for details.

The branches were reconciled in a separate checkout because the original checkout had read-only Git metadata. Historical results above have not been reproduced by this integration. The authoritative coverage and execution-path limitations are in [SUPPORTED-APIS.md](NonDex.wiki/SUPPORTED-APIS.md).
