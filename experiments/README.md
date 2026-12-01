# Experiments

- [Class ordering reconstruction](class-ordering/README.md): reviewed input, live implementation assessment and a passing assistant-authored reference patch. The separate [Qwen generation/review evaluation](class-ordering/QWEN-RESULTS.md) preserves failed first/repair attempts and independent compiler/runtime diagnostics.

- [Manual perturbations](manual-perturbations/README.md): the scoped Hashtable and Files.list JDK patches, controls, and stock NonDex test runs.
- [Classifying nondeterministic specification](classifying-nondeterministic-specification/README.md): a live pilot of the existing `Agent/` API inventory, JDK documentation collection, and staged LLM review on Commons Lang's `StreamsTest#testOfEnumeration`.

- [Source-context extraction comparison](source-context-comparison/README.md): JavaParser and Spoon probes on the pinned JDK, with raw extracted source, documentation, resolution results, and setup limitations.

- [Documentation-first reconstruction](documentation-first/README.md): separate Javadoc collection and five recorded Class.getDeclaredMethods() classifications. The latest passes JSON/plain-text quotation checks; overlapping proposals and missing guarantees remain review issues.

Consult [NonDex.wiki/SUPPORTED-APIS.md](../NonDex.wiki/SUPPORTED-APIS.md) for authoritative NonDex coverage. Experiment results and model proposals do not automatically add supported APIs.
