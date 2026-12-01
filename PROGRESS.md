# Project progress

Last updated: December 1, 2026. [HANDOFF.md](HANDOFF.md) is the operational record; [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md) describes the goals and roadmap.

The project investigates using a local language model to help extend NonDex to Java APIs that permit multiple valid behaviors. The intended outcome is to expose tests that depend on one particular behavior, while preserving the API contract.

## What has been demonstrated

- A review-gated pipeline connects documentation analysis, implementation assessment, payload generation and registry validation for two fixture-backed targets. It does not yet automatically extend arbitrary APIs. See [workflow](Agent/WORKFLOW.md).
- A model-written `Hashtable.keys()` payload, based on an assistant-reviewed contract, passed 19 controls and exposed the expected Commons Lang assertion in 12 of 20 recorded runs; stock NonDex exposed it in none. The entry remains disabled pending independent review. [Evidence](experiments/registry-generation/RESULTS.md).
- A model-written `Files.list(Path)` payload used an assistant-reviewed contract and explicit implementation guidance. It passed 19 controls and exposed the expected Commons IO assertion in 3 of 10 executions in each extension mode. All 10 stock executions passed. The entry is staged disabled. [Evidence](experiments/registry-generation/RESULTS.md#assisted-fileslist-generation-and-subject-comparison).
- Hand-written Hashtable and `Files.list()` registry entries exposed scoped order dependencies. Separate standalone patches and controls provide reference witnesses. [Registry results](experiments/registry-extensions/RESULTS.md) · [Manual experiments](experiments/manual-perturbations/README.md).
- A manually investigated collector witness found a Commons Lang test that fails when `Collectors.toList()` returns an unmodifiable list. It needs independent contract review and is not integrated into NonDex. [Evidence](experiments/classifying-nondeterministic-specification/evidence/uncovered-tolist-20261201/RESULTS.md).

## Limits and next work

Model classifications have omitted or misclassified guarantees. The full collector requests timed out or reached output limits. Short-excerpt results measure performance on a repeated development set. The completed stock `File.list()` reconstruction exposed a false-positive duplicate-removal proposal that the new outcome check blocks in offline replay. Independent review of the staged entries and evaluation on untuned APIs remain open. [Documentation-loop results](Agent/evaluation/documentation-loop/RESULTS.md) · [Current handoff](HANDOFF.md#current-checkpoint).

The authoritative coverage and execution-path limitations are in [SUPPORTED-APIS.md](NonDex.wiki/SUPPORTED-APIS.md).
