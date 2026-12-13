# Manual review brief (December 10, 2026): S01–S03 manual_review escalations

The local-model pipeline escalated these selectors with a `manual_question`. Answer each one.
The goal is to find JDK API behaviors that a test wrongly assumes are fixed, which the JDK
contract leaves open (a *legal variation*), so that a perturbation could make the test fail.

Inputs per entry (`## <receipt>  <selector>` blocks in your digest file):
- Caller anchor: file:line in the subject and the quoted code; what the screen thinks the caller needs; the question.
- Full receipt: `Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/<PROJECT>/<receipt>/`
  (`input.json` has the contract passages and call sites; `assessment-v3.json` has the model's reasoning).
- Subject source at the pinned commit: `git -C search/sources/campaign/<PROJECT> show <commit>:<path>`
  (commit is in `search/Evaluation-subjects.csv`; also `git ... grep` at that commit). S01 = commons-collections, S02 = gson, S03 = jackson-core.
- JDK 11 sources: `unzip -p /work/11161/hprasad/ls6/testing-tools/source-context-comparison/jdk-11.0.33+10/lib/src.zip java.base/java/util/HashMap.java`
- What stock NonDex already perturbs: `NonDex.wiki/SUPPORTED-APIS.md`.

For each entry, determine the actual runtime receiver/argument at the anchor (trace the test's
factory methods/fixtures), then pick ONE disposition:
- `receiver_is_project_code`: the call dispatches to a subject (or third-party) implementation, not JDK code; the JDK cannot vary it.
- `specified_by_contract`: the JDK documentation (method, class, or a related contract such as the concrete class, JLS, a charset/RFC) fixes what the caller needs. Name the passage.
- `caller_tolerates_variation`: a legal variation exists, but the asserted outcome does not observe it (e.g. compares as sets, only checks non-null).
- `misidentified_dependency`: the caller does not depend on what the screen/question claims.
- `covered_by_stock_nondex`: the dependency is legal-to-vary AND stock NonDex already perturbs it (e.g. HashMap/HashSet iteration order); per SUPPORTED-APIS.md.
- `environment_precondition`: depends on environment/config (default locale set by the test, file system), not a variation on the same platform.
- `legal_variation_candidate`: the JDK contract permits a different result on this exact path, the asserted outcome would observe it, and stock NonDex does not perturb it. Be strict: quote the permissive contract text and state the exact alternate result and which assertion fails.

Rules: model labels and the screen's claim are not evidence. Do not run builds or tests (login node). Do not write
or edit any file other than your answers file. Do not write manual-review.json sidecars. Cite real lines you looked at.

Output: one JSON object per line in your answers file (append; valid JSONL):
{"project":"S01","receipt":"<20-hex id>","selector":"<selector>","disposition":"<one above>",
 "reason":"<2-4 sentences: concrete receiver/argument, the contract or code that settles it, effect on the assertion>",
 "evidence":["src/test/java/...:LINE[-LINE]","java.base/java/util/HashMap.java:LINE[-LINE]", ...],
 "variation":"<only for legal_variation_candidate: exact alternate result and failing assertion>"}
Evidence paths: subject paths repo-relative as in the digest; JDK paths as module/path inside src.zip.
Entries with the same selector and the same caller pattern may share reasoning, but every receipt needs its own line.
When finished, reply with: count answered, counts per disposition, and the full list of legal_variation_candidate entries with their variation text.
