# Documentation-first reconstruction control

This experiment exercises separate documentation collection and first-call classification on `Class.getDeclaredMethods()`, an API already supported by NonDex. It is a reconstruction control, not a new API discovery or integration. Existing-support filtering was explicitly disabled; see [authoritative coverage](../../NonDex.wiki/SUPPORTED-APIS.md).

Five live attempts are preserved. The latest uses plain-text selected contracts and explicit distinct-behavior instructions. It identifies ordering freedom and passes JSON/quotation checks, but still overlaps ordering proposals and omits supplied constraints. Its [full transcript](TRANSCRIPT-5.md) is saved separately from prior attempts. Those uncorrected attempts did not proceed to implementation. The later [Class working milestone](../class-ordering/RESULTS.md) preserves the original answer, records explicit assistant corrections, runs a live implementation assessment and checks an assistant-authored standalone patch.

Read [RESULTS.md](RESULTS.md) for observed outcomes and [context-preparation instructions](../../Agent/CONTEXT-PREPARATION.md) for current commands. The new standalone stages do not replace the legacy coordinator.

Evidence contains the original documentation preparation, exact prompts/responses, token/timing metadata, separately attributed assessments and source snapshots matching the original receipts. The current collector has subsequently gained package-definition handling and return-path selection; historical snapshots preserve what actually produced the model inputs. Absolute paths in evidence describe the original machine, not files available to the model. Source archives, binaries and weights are not vendored.

`evidence/SHA256SUMS.json` records saved artifact hashes. JDK excerpts retain their raw source and markup; license notices are included. Do not alter raw responses to pass quotation validation.
