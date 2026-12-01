# Experiments

## Model-generated extensions

- **Model-written registry entries.** The model generates the payload and guard from a reviewed contract, and NonDex runs the controls and subject comparison. Hashtable completed this path. Files.list reached feasibility review, but both subsequent generated candidates failed the source gate. [Workflow](registry-generation/README.md) · [Latest results](registry-generation/RESULTS.md#lonestar6-resume)
- **Batched Call 1.** Small extraction batches feed one proposal request. The Lonestar6 A100 matrix compared single-request analysis with batched analysis on one, two, and four slots. [Timing and evidence checks](call1-batching/README.md#lonestar6-gpu-matrix-december-1-2026)

## Reference perturbations and reconstruction

- [Commons Lang collector mutability witness](classifying-nondeterministic-specification/evidence/uncovered-tolist-20261201/RESULTS.md): one unchanged subject test passes normally, fails with a scoped unmodifiable collector result, and passes again; human contract review is still needed.

- [Source-context extraction comparison](source-context-comparison/README.md): JavaParser and Spoon probes on the pinned JDK, with raw extracted source, documentation, resolution results, and setup limitations.

- **Registry extensions through NonDex.** Hand-written Hashtable and Files.list entries supply reference payloads and controls for the registry-enabled Maven goal. The Class entry exercises replacement of an existing stock hook. [Registry experiments](registry-extensions/README.md) · [Results](registry-extensions/RESULTS.md)
- **Class ordering reconstruction.** An assistant-authored reference patch and the model generation runs provide controls for reconstructing existing behavior. [Reconstruction](class-ordering/README.md) · [Model attempts and diagnostics](class-ordering/QWEN-RESULTS.md)
- **Manual perturbations.** Standalone Hashtable and Files.list JDK patches, fixture controls, and stock NonDex comparisons establish scoped witnesses. [Manual experiments](manual-perturbations/README.md)

## Inventory and contract-analysis pilots

- **Specification classification.** API inventory, JDK documentation collection, and staged model review on the Commons Lang Hashtable witness. [Pilot](classifying-nondeterministic-specification/README.md)
- **Documentation-first reconstruction.** Separate Javadoc collection and five recorded Class classifications covering quotation checks, overlapping proposals, and missing guarantees. [Classification runs](documentation-first/README.md)
- **Source-context extraction.** JavaParser and Spoon probes on the pinned JDK, with raw excerpts and resolution results. [Extraction comparison](source-context-comparison/README.md)

[NonDex API support](../NonDex.wiki/SUPPORTED-APIS.md) is the authoritative coverage record. [Handoff](../HANDOFF.md#project-standing) records project status and next work.
