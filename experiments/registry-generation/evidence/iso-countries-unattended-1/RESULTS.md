# Unattended ISO country array extension

December 6, 2026. The input API was `java.util.Locale.getISOCountries()`, reached by Commons Lang `LocaleUtilsTest#testToLocaleGetIso3Country` at commit `d58c7ed8d4d3283ee5fbd01a866ce9a10ecf80a8`. The pinned runtime was Temurin 11.0.33+10. Qwen3-Coder-30B-A3B-Instruct Q4_K_M ran on one A100. The workflow command below ran from documentation preparation through the unchanged subject comparison without a pause, human correction of a model answer, or a payload edit during the run.

## How the run worked

1. A fixture named the exact method and a subject case named the unchanged test. The documentation collector supplied pinned JDK 11 contract passages and the source expander supplied relevant implementation context.
2. Qwen made two classification requests and one feasibility request. Deterministic gates checked quotations, passage coverage, the two concrete array outcomes and their membership. A narrow source-quote rule relabeled three fact kinds using explicit wording in the cited passages.
3. The pipeline chose the feasible ordering alternative and used a reviewed permutation primitive to generate Java source and a guard. Qwen did not write this payload. The registry composer installed the exact successful-return hook and used NonDex's seeded choice.
4. The generic `String[]` probe ran 19 controls against the composed entry. The pipeline then ran baseline, stock, isolated extension, combined extension and plain recheck on the selected unchanged subject test. The entry stayed disabled for independent admission review.

This is unattended execution for supplied API and subject inputs. The API, fixture, subject case, behavior family and primitive had been selected during development. Earlier attempts on the same API informed the context limit and primitive choice, so this is not a held-out reliability estimate.

The Java 11 method contract requires an array of all ISO 3166 two-letter country codes. It excludes obsolete two-letter codes and states equivalence with the typed `PART1_ALPHA2` lookup. It specifies no order. The model proposed permuting the returned array and its feasibility assessment accepted the candidate. The source-quote rule recorded three automatic kind corrections when the model called exclusions and the typed-overload statement permissions. The selected candidate's two example arrays had identical members and different orders. The exact target was absent from stock instrumentation. [Documentation](documentation.json) · [Classification and corrections](classification.json) · [Feasibility assessment](assessment.json)

The selected behavior family uses a reviewed deterministic primitive. It clones the successful `String[]` result, finds the first element different from the first, and swaps their references. This handles repeated values without a no-op when a different order exists. The registry composer owns the exact successful-return hook and seeded choice. The generic `String[]` probe checks reference multiplicity, unchanged input, independent results, equal-prefix duplicates, activation, exclusion, disablement and replay. The composed candidate passed 19/19 controls. [Payload](PAYLOAD.java.txt) · [Controls](validation.json) · [Pipeline receipt](pipeline-result.json)

Each fork of the unchanged selected Commons Lang test ran 249 cases. The plain baseline and recheck passed. Stock NonDex passed six seeded forks. The isolated and combined candidate each passed six seeded forks, with 108–138 and 120–130 alternate selections per fork respectively. Every fresh Surefire XML contained the same 249 passing cases. The test consumes each country code individually, so this result establishes an active, contract-preserving extension without an additional flaky-test finding in this scope. [Subject receipt](subject.json) · [Verified fork counts](subject-summary.json)

The run used two classification requests and one feasibility request. Generation used the reviewed primitive and zero model requests. Earlier development attempts on the same API remain in the ignored build directory. One stopped at a context limit, and one model-written payload failed the duplicate-ID control despite one repair request. The final run used the corrected context cap and the fixed primitive. [Request ledger](model-requests.json)

The extension is staged disabled as `locale-iso-countries-unattended-v1`. Its verification covers this JDK build and selected subject test. A later review can decide whether to enable it. The current pipeline still needs an API fixture and a selected subject case supplied before launch. It does not choose arbitrary APIs from a project inventory on its own.

## Replay

Run from the repository root with the pinned JDK, Maven repository, built project NonDex and model server. The command creates a fresh directory.

```sh
python3.11 Agent/extension_pipeline.py \
  --target 'java.util.Locale.getISOCountries()' \
  --entry-id locale-iso-countries-unattended-v1 \
  --batched --grounded-quotes --assessment-max-output-tokens 1000 \
  --unattended --primitive string-array-permutation \
  --subject-case lang-iso-countries --subject-runs 3 \
  --endpoint http://127.0.0.1:18083 \
  --output experiments/registry-generation/build/iso-countries-replay
```
