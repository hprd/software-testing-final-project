# Ten documentation-review development iterations

The local `local-coder` model was given the same seven source-attributed, short JDK documentation excerpts in each iteration. The provisional expected category for each excerpt is in [CASES.json](CASES.json). Each successive request added one instruction and, when applicable, generic feedback based on the previous iteration's failed format, quotation or category checks. The feedback did not disclose item labels, but it used scores from this same development set. Exact prompts, responses, scores, token usage and timestamps are retained in [run-20261130](run-20261130/manifest.json). The set and labels are coding-assistant-prepared and have not been independently human-reviewed. JDK 21 excerpts came from a legacy resolved artifact whose documentation-artifact hash was not verified; the Class excerpts are from the source-pinned JDK 11 bundle. These inputs are deliberately short and do not establish complete applicable contracts.

| Iteration | New instruction | Valid response | Category matches | Verifiable quotations |
| --- | --- | --- | --- | --- |
| 1 | Baseline categories | Yes | 6/7 | 7/7 |
| 2 | Define guarantee, permission, no guarantee and undefined condition | Yes | 7/7 | 7/7 |
| 3 | Conditional requirements remain guarantees | Yes | 7/7 | 7/7 |
| 4 | Unspecified order does not permit breaking other constraints | Yes | 7/7 | 7/7 |
| 5 | Undefined results are not normal permitted variation | Yes | 7/7 | 7/7 |
| 6 | Preserve conditions on explicit choices | No: top-level array | Not scored | Not scored |
| 7 | Copy literal evidence | Yes | 7/7 | 7/7 |
| 8 | Account for each source ID | No: top-level array | Not scored | Not scored |
| 9 | Compare alternatives for the same input | Yes | 7/7 | 7/7 |
| 10 | Check scope and exception conditions | Yes | 7/7 | 7/7 |

The baseline classified `findFirst()`'s explicit choice for an unordered stream as `no_guarantee`; the second iteration classified it as `permission`. Later valid responses retained the no-encounter-order and structural-modification conditions in the sampled outputs. In iteration 2, the `class_result` conditions field partly restated the required result rather than isolating the condition, so category accuracy and a nonempty conditions field did not establish a correct extraction. Iterations 6 and 8 returned parseable arrays but violated the required object schema. Their visible labels are not counted as completed results. The script recorded all attempts and did not silently retry them.

The model received the same seven preselected sentences ten times. Thus this loop measures only narrow sentence-level category and literal-quote matching during prompt development; it does not test discovery, completeness, full contract context, exception-branch reasoning, or call-site analysis. Scores cannot establish general reliability or isolate a single prompt's effect. The original full Class control remains important: its v12 result omitted passage coverage and mislabeled requirements. The ten iterations use different inputs and output schema from that full analysis and must not be presented as an improvement on that control.

The useful general instruction—that a required outcome remains a guarantee when conditional, whereas an explicitly allowed choice is a permission—was added to `analyze_api.py` as v13. This is a candidate refinement based on development evidence, not an established improvement. After the loop, one separate full-path v13 run on the same Class bundle failed its coverage gate with the same three unaccounted passages and four missing required evidence groups as v12. The full result and coverage report are in [classification-10](../../../experiments/documentation-first/evidence/classification-10/result.json). This is one comparison per prompt, not evidence of general reliability; no perturbation was run. Next, independently review [HUMAN-REVIEW.md](HUMAN-REVIEW.md), then run fixed positive, negative and conditional controls with complete documentation and separately curated held-out cases. Measure missed guarantees and false permitted variations, not just category agreement.
