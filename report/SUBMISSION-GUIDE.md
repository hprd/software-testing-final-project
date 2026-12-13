# Evaluation submission guide

Updated December 12, 2026. Paths below are relative to the repository root. This pass audited saved artifacts and packaged evidence; it did not rerun experiments.

## What to submit

Submit `report/report.pdf`, `report/evaluation-data-results.zip`, and `report/evaluation-raw-evidence.zip`, together with this guide. The first ZIP contains the eight CSV tables, the generated evidence narrative, pinned subject inventory, 48 stock-baseline result JSON files, two baseline summaries, and selected experiment summaries/results. The second ZIP adds raw baseline logs, targeted case-study records and patch sources, locale-generation evidence, and manual-review decisions. Extract both ZIPs into the same directory. Archived `Agent/` contents are placed directly at the ZIP root: repository `Agent/results/...` becomes archive `results/...`. All other paths retain their repository-relative layout. Each manifest records both the archive path and original repository source path. References to `Agent/` inside historical evidence describe the repository layout.

The compact ZIP was checked against the live files on December 12: every archived file matched. It is a summary package, not a complete raw-data export. The supplemental ZIP has a SHA-256 manifest for every included file. `report/EVALUATION-ARCHIVES.json` records archive sizes, checksums, and file counts. Rebuild both packages with `python3 report/package_evaluation.py` from the repository root.

## Where to find each result

| Result or question | Data / summary | Raw evidence in supplemental ZIP |
| --- | --- | --- |
| Subject revisions | `search/Evaluation-subjects.csv` | Inventory is also in the compact ZIP |
| Stock baseline, 3 versus 10 seeds | `report/data/stock_nondex_by_project.csv` | `results/stock-nondex-20261209/<ID>/*.log` and `results/stock-nondex-20261209-10seeds/<ID>/*.log`; result JSON and summaries in compact ZIP |
| Individual stock failures | `report/data/stock_nondex_flaky_tests.csv` | Same baseline logs |
| Comparison with paper tests | `report/data/paper_table_iv_comparison.csv` | Same baseline results; matching is heuristic |
| Campaign funnel and assessments | `report/data/campaign_funnel_by_project.csv`, `report/data/campaign_assessments.csv` | Manual answers in `search/manual-review-20261210/`; complete request/response receipts remain in the repository's `Agent/results/` tree |
| 35 experiment proposals and triage | `report/data/experiment_queue.csv` | Targeted experiments below; full queue remains at `Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/experiment-queue.jsonl` |
| Beyond-stock findings | `report/data/beyond_stock_findings.csv` | Five case directories under `experiments/campaign-queue/` plus `experiments/registry-generation/evidence/locale-campaign-1/` |
| Date string variation | `report/data/date_tostring_experiment.csv` | `experiments/campaign-queue/P03-date-tostring/` |
| Optional string format | `report/REPORT-EVIDENCE.md`, case E | `experiments/campaign-queue/P14-optional-tostring/` |
| Subject DN representation | `report/REPORT-EVIDENCE.md`, case F | `experiments/campaign-queue/P15-subjectdn-principal/` |
| Stack-frame omission | `report/REPORT-EVIDENCE.md`, case C | `experiments/campaign-queue/P18-stacktrace-omission/` |
| Disputed serialized map order | `report/REPORT-EVIDENCE.md`, case D | `experiments/campaign-queue/S02-linkedhashmap-serialized-order/` |

## Interpreting the numbers

The final report uses two research questions. The generated `REPORT-EVIDENCE.md` is a saved working narrative whose suggested outline still refers to three; use the submitted PDF for the final structure. Its ten beyond-stock failures count distinct test methods; stock NonDex's 186 counts reported test identifiers, including parameter cases. The Gson serialized-order variation is disputed: excluding it leaves nine methods. Of 35 queued proposals, one survived review as written; redirected experiments and manually reviewed escalations account for additional findings. Model classifications, review decisions, and controlled test outcomes are separate evidence levels.

Screening completion does not mean all errors were resolved. The saved campaign covers 23 projects; P01 was reviewed separately. Two projects failed to build in the stock baseline. Experiments and results are specific to the pinned revisions, JDK, seeds, and controls documented in the report. Standalone patches and disabled registry candidates do not establish supported NonDex coverage; consult `NonDex.wiki/SUPPORTED-APIS.md`.

## What is excluded

The supplemental ZIP omits subject clones, build trees, compiled binaries, model weights, full campaign request/response receipts, and the large model-server logs. Its manifest is the exact inventory; it is not a full reproduction environment. Historical fixtures outside the six cohort behaviors are available in the repository and are not all duplicated here.

Complete model requests, responses, and assessments live in `Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/<ID>/<hash>/`. Scheduler logs and large local model-server logs live in `search/jobs/`. In this checkout the three untracked `model-3659495.log`, `model-3659499.log`, and `model-3660451.log` files total about 3.5 GB uncompressed; they are operational traces, not the primary test-result evidence. They are not included in either ZIP. Preserve them locally if needed.

The ZIPs are submission artifacts. The compact ZIP is already tracked by Git; the supplemental ZIP is also small enough for Git (about 2.4 MB). Both can be submitted directly. Missing files in another checkout cannot be reconstructed from documentation alone. Reproduction commands and environment requirements are in `report/REPORT-EVIDENCE.md`, `TACC-SETUP.md`, and the case-specific scripts.
