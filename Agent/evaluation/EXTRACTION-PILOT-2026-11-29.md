# Documentation extraction pilot, 2026-11-29

Two existing JDK 21 method passages were sent to the local `local-coder` model using `normative_review.py` and its current extraction and audit prompts. This is a small, single-run development pilot, not a reliability estimate or a test of full contract resolution. The input `Agent/results/resolved-pilot-v2.jsonl` predates the documentation-artifact hash and is marked unverified. Method-only selection excludes class and related passages; linked and inherited contracts remain unresolved. Raw results are in the Git-ignored `Agent/results/extraction-eval-20261129-hashtable.json` and `Agent/results/extraction-eval-20261129-tolist.json`; preserve them separately when sharing.

| Method | Extraction and audit | Manual assessment |
| --- | --- | --- |
| `Hashtable.keys()` | Extraction rejected; audit not run. | The model captured that keys are enumerated and that structural modification while enumerating makes the result undefined. It labeled the latter a prohibition, which changes its meaning. It also asserted a lack of thread-safety guarantee without a quotation; the empty quotation caused validation to reject the whole response. |
| `Collectors.toList()` | Extraction completed; audit completed; `needs_manual_resolution`. | The model captured the input elements, encounter order and all four listed properties without guarantees. It also labeled the recommendation to use `toCollection` as a permission; the same-model audit accepted that kind. The four-statement cap and a conditional claim with an empty conditions field triggered review flags. The audit reported no omissions. |

The pilot shows the model can extract important statements but cannot yet be relied on to classify them or produce a complete, supported contract without review. The rejection and review flags worked in these cases; neither they nor agreement with the audit establish semantic correctness. Repeated runs and a reviewed, independently curated extraction benchmark are required to quantify reliability, including omission, unsupported-claim and kind/condition errors. Fresh hashed documentation and complete applicable sources are needed for broader contract conclusions.

Commands, run from the repository root with the local server on port 8080:

```sh
python3.11 Agent/normative_review.py --resolved Agent/results/resolved-pilot-v2.jsonl --select 'java.util.Hashtable.keys()' --output Agent/results/extraction-eval-20261129-hashtable.json --source-kind matched_method --endpoint http://127.0.0.1:8080/v1/chat/completions --timeout 600
python3.11 Agent/normative_review.py --resolved Agent/results/resolved-pilot-v2.jsonl --select 'java.util.stream.Collectors.<T>toList()' --output Agent/results/extraction-eval-20261129-tolist.json --source-kind matched_method --endpoint http://127.0.0.1:8080/v1/chat/completions --timeout 600
```
