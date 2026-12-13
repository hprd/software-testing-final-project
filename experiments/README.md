# Experiments

For the final report’s evaluation tables, raw logs, and submission archives, start with the [evaluation submission guide](../report/SUBMISSION-GUIDE.md). Cohort case studies are under `campaign-queue/`; the locale-array case is under `registry-generation/evidence/locale-campaign-1/`. The older pilots below are historical development evidence.

## Model-generated extensions

- **Unattended ISO country extension.** The local model reviewed `Locale.getISOCountries()`, and the pipeline selected a reviewed array permutation primitive, validated the registry entry and ran an unchanged Commons Lang test with no mid-run intervention. [Results](registry-generation/evidence/iso-countries-unattended-1/RESULTS.md)
- **TimeZone available-ID ordering.** Contract extraction from an inventoried Commons Lang call site, assisted feasibility review and generation, stock runtime audit, registry controls and unchanged subject comparison. [Results and replay](registry-generation/evidence/timezone-available-ids-1/RESULTS.md)
- **Model-written registry entries.** The model generates the payload and guard from a reviewed contract, and NonDex runs the controls and subject comparison. The Hashtable entry remains staged after a subclass guard failure. Files.list reached a passing generated payload after explicit implementation guidance and is staged disabled. [Workflow](registry-generation/README.md) · [Files.list results](registry-generation/RESULTS.md#assisted-fileslist-generation-and-subject-comparison)
- **Batched Call 1.** Small extraction batches feed one proposal request. The Lonestar6 A100 matrix compared single-request analysis with batched analysis on one, two, and four slots. [Timing and evidence checks](call1-batching/README.md#lonestar6-gpu-matrix-december-1-2026)

## Reference perturbations and reconstruction

- **Commons Lang collector mutability witness.** An unchanged subject test passed normally, failed under a scoped standalone JDK patch returning an unmodifiable collector result, and passed on recheck. Independent contract review is pending. [Collector evidence](classifying-nondeterministic-specification/evidence/uncovered-tolist-20261201/RESULTS.md)
- **Registry extensions through NonDex.** Hand-written Hashtable and Files.list entries supply reference payloads and controls for the registry-enabled Maven goal. The Class entry exercises replacement of an existing stock hook. [Registry experiments](registry-extensions/README.md) · [Results](registry-extensions/RESULTS.md)
- **Files.list primitive selection.** The model chose a behavior from a fixed menu using the reviewed contract. The selected hand-written payload passed 19 controls in a fresh NonDex composition. [Selection and limits](registry-generation/RESULTS.md#fileslist-primitive-selection)
- **Stock ordering reconstruction.** The Class runs cover helper generation and controls. The untuned `java.io.File.list()` run recovered the stock ordering hook and exposed a false positive in contract assessment. [Class reconstruction](class-ordering/README.md) · [File.list result](registry-generation/RESULTS.md#untuned-filelist-stock-reconstruction)
- **Manual perturbations.** Standalone Hashtable and Files.list JDK patches, fixture controls, and stock NonDex comparisons establish scoped witnesses. [Manual experiments](manual-perturbations/README.md)

## Inventory and contract-analysis pilots

- **Specification classification.** API inventory, JDK documentation collection, and staged model review on the Commons Lang Hashtable witness. [Pilot](classifying-nondeterministic-specification/README.md)
- **Documentation-first reconstruction.** Separate Javadoc collection and five recorded Class classifications covering quotation checks, overlapping proposals, and missing guarantees. [Classification runs](documentation-first/README.md)
- **Focused documentation review.** Ten prompt iterations on fixed excerpts used provisional labels to explore conditions, permissions, and uncertainty. [Development results](../Agent/evaluation/documentation-loop/RESULTS.md)
- **Source-context extraction.** JavaParser and Spoon probes on the pinned JDK, with raw excerpts and resolution results. [Extraction comparison](source-context-comparison/README.md)

[NonDex API support](../NonDex.wiki/SUPPORTED-APIS.md) is the authoritative coverage record. [Handoff](../HANDOFF.md#project-standing) records project status and next work.
