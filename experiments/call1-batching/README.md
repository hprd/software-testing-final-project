# Batched Call 1

`Agent/batched_call1.py` splits Call 1 into per-batch fact extraction (about 8 passages per request) plus one proposal request. The batches are independent, so they can run concurrently on a multi-slot server. `run_matrix.py` measures the single-request Call 1 (`v13`) against batched Call 1 on 1, 2 and 4 server slots for both APIs. See [TACC-SETUP.md](../../TACC-SETUP.md).

## Lonestar6 GPU matrix (December 1, 2026)

One A100 40 GB, CUDA 12.8, driver 570.195.03, pinned llama.cpp and Qwen Q4_K_M, 16,384 context tokens per slot, temperature zero, identical pinned documentation per API. The batched rows are live **v16**. Each cell has one run. Wall time excludes server restart and model loading. The original checks ran before the new contract references were installed.

| Call 1 mode | Hashtable wall | Files.list wall | Original checks (Hashtable / Files.list) | New reference replay (Hashtable / Files.list) |
| --- | ---: | ---: | --- | --- |
| v13, single request | 15.5 s | 26.5 s | coverage rejected / coverage rejected | 1/7 / 4/11 |
| v16, 1 slot | 22.0 s | 32.7 s | passed / passed | 1/7 / 6/11 |
| v16, 2 slots | 17.9 s | 26.9 s | quotation rejected / quotation rejected | 2/7 / 6/11 |
| v16, 4 slots | 16.1 s | 24.1 s | passed / passed | 2/7 / 6/11 |

Four slots reduced elapsed time against sequential v16 by 27% for Hashtable and 26% for Files.list. Higher concurrency increased individual request latency. Median batched HTTP completion latency went from 4.18 to 9.42 s for Hashtable and 5.63 to 9.93 s for Files.list. The single-request and batched prompts do different work. This single pass per cell does not establish the best default. [Wall times and statuses](evidence/gpu-matrix-1/matrix.json), [per-request latencies, token usage and throughput](evidence/gpu-matrix-1/timings.json).

Both APIs yielded an ordering proposal at every slot count. The one- and four-slot Hashtable outputs omitted the undefined-on-modification condition, the non-fail-fast behavior, and the successive-element protocol. The four-slot output correctly stated the exhaustion exception, but its passage was labeled a permission. Files.list v16 reliably extracted facts for all three target `@throws` tags. The facts still overstate optional `NotDirectoryException` as mandatory, and the four-slot output misstates the security trigger and omits target laziness. It also proposes including self/parent links, which the target Javadoc excludes. Every v16 Files.list run omitted a fact for path resolution and one for the self/parent-link exclusion.

The replay checks pinned source spans, fact types, passage classification and designated source symbols. Its counts measure those checks. A fact can quote an optional clause and still misstate it, so the counts do not establish semantic accuracy. Full raw artifacts are in the local `build/gpu-matrix-1/` directory. [Archived results and replay reports](evidence/gpu-matrix-1/), [generation follow-up](../registry-generation/RESULTS.md#fileslist-gpu-retry).

## Recorded runs (Hashtable.keys(), trimmed bundle, 34 passages, CPU, 1 slot, sequential)

| Prompt | What changed | Time | Facts | Gate | Notes |
| --- | --- | --- | --- | --- | --- |
| `v13` single request (reference) | n/a | 339 s | 3 | rejected | rows cite facts from other passages |
| `v14` batched ([evidence](evidence/v14-hashtable-w1/result.json)) | 5 batches + proposal | 622 s | 30 | rejected | background rows listing facts; unlinked facts; padded and invented facts |
| `v15` batched ([evidence](evidence/v15-hashtable-w1/result.json)) | facts nested in rows with schema-enforced kind/fact consistency; "empty is normal" prompt; 7 navigation tags accounted deterministically; exact-duplicate merge | 311 s | 3 | **passed** | passed by under-labeling: five real requirements (undefined-on-modification, not fail-fast, successive elements, `hasMoreElements` iff, `NoSuchElementException`) labeled background. Second alternative ("snapshot or live") is not a same-input variation |
| `v16` batched | `@return`/`@throws`/`@exception` rows must be promise/permission with at least one fact | not run | | | offline tests pass; the live run was stopped at the user's request |

Machine load differed between runs (load average 12–35 on a shared 64-core host), so these times are indicative only. The gate has no reference record for Hashtable, so it checks consistency, not completeness. Next steps are in [TACC-SETUP.md](../../TACC-SETUP.md#next-steps) and [HANDOFF.md](../../HANDOFF.md).
