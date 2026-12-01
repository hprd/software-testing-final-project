# Batched Call 1

`Agent/batched_call1.py` splits Call 1 into per-batch fact extraction (about 8 passages per request) plus one proposal request. The batches are independent, so they can run concurrently on a multi-slot server. `run_matrix.py` measures the single-request Call 1 (`v13`) against batched Call 1 on 1, 2 and 4 server slots for both APIs. **The measurement has not been run yet.** It is planned for a TACC GPU node; see [TACC-SETUP.md](../../TACC-SETUP.md).

## Recorded runs (Hashtable.keys(), trimmed bundle, 34 passages, CPU, 1 slot, sequential)

| Prompt | What changed | Time | Facts | Gate | Notes |
| --- | --- | --- | --- | --- | --- |
| `v13` single request (reference) | n/a | 339 s | 3 | rejected | rows cite facts from other passages |
| `v14` batched ([evidence](evidence/v14-hashtable-w1/result.json)) | 5 batches + proposal | 622 s | 30 | rejected | background rows listing facts; unlinked facts; padded and invented facts |
| `v15` batched ([evidence](evidence/v15-hashtable-w1/result.json)) | facts nested in rows with schema-enforced kind/fact consistency; "empty is normal" prompt; 7 navigation tags accounted deterministically; exact-duplicate merge | 311 s | 3 | **passed** | passed by under-labeling: five real requirements (undefined-on-modification, not fail-fast, successive elements, `hasMoreElements` iff, `NoSuchElementException`) labeled background. Second alternative ("snapshot or live") is not a same-input variation |
| `v16` batched | `@return`/`@throws`/`@exception` rows must be promise/permission with at least one fact | not run | | | offline tests pass; the live run was stopped at the user's request |

Machine load differed between runs (load average 12–35 on a shared 64-core host), so these times are indicative only. The gate has no reference record for Hashtable, so it checks consistency, not completeness. Next steps are in [TACC-SETUP.md](../../TACC-SETUP.md#next-steps) and [HANDOFF.md](../../HANDOFF.md).
