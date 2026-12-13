# Report evidence: LLM-assisted API perturbation for NonDex

Generated 2026-12-10 03:57 UTC by `search/build_report_evidence.py` from saved receipts. Re-run it to refresh; campaign numbers change while screening continues. Every table has a CSV in `report/data/`.

## Headline numbers

- Stock NonDex baseline (10 seeds, JDK 11): **186 flaky tests** in 22/24 subjects; 102 in P01–P21, against 60 in the original paper.
- Campaign: 20563 selector records processed so far (including out-of-scope non-JDK ones), 1783 candidate screen parts, 1538 saved assessments, 35 experiment proposals.
- Proposals: 1 legal, 34 rejected, 0 pending.
- Beyond stock NonDex: **10 flaky tests** from **6 JDK behaviors** that NonDex does not perturb; stock NonDex flagged none of them.
- Local-model cost: 32,535,013 tokens over 18,809 requests.

## Suggested 6-page outline

1. Introduction and motivation: wrong assumptions on unspecified behavior, NonDex's fixed API list (0.5 page).
2. Approach: pipeline, gates and validator, registry extensions, controls (sections 3 and 5 here; 1.5 pages, one figure for the funnel).
3. Evaluation setup: subjects, environment, stock baseline method (section 2 and the start of section 4; 0.5 page).
4. Results: RQ1, the stock baseline vs the paper (section 4); RQ2, the campaign funnel and proposal precision (sections 5–6); RQ3, new flaky tests and case studies (section 7) (2.5 pages).
5. Threats, related work and conclusion (section 8; 1 page).

## 1. Research question and claim boundaries

Can a local LLM, given versioned JDK contracts and the exact test call sites, find JDK API behaviors that tests wrongly assume are fixed, beyond the ones NonDex already perturbs? It does this by screening each caller assumption, checking the contract for a legal alternate, and handing proposals to NonDex as registry extensions.

Keep these categories separate in the report:
- **Model labels** (screen and assessment dispositions) are not findings.
- **Triage decisions** on queue proposals are the coding assistant's judgment, recorded with reasons.
- **Verified outcomes** are test runs with plain, disabled, stock NonDex, isolated-extension and combined controls.
- **NonDex coverage claims** go only through `NonDex.wiki/SUPPORTED-APIS.md`. The extensions here are disabled registry candidates, not supported APIs.

## 2. Subjects and setup

Subjects are 24 pinned Java projects: the 21 open-source projects with flaky tests in the original NonDex paper's Table III (P01–P21, exact paper revisions) and three supplemental projects (S01–S03). The list is in `search/Evaluation-subjects.csv` and `report/data/stock_nondex_by_project.csv`.

| ID | Repository | Commit | Cohort |
| --- | --- | --- | --- |
| P01 | EsotericSoftware/reflectasm | 455f612e98 | nondex-2016-table-iii |
| P02 | EsotericSoftware/yamlbeans | 2ccfbd9d57 | nondex-2016-table-iii |
| P03 | JodaOrg/joda-time | 0700250167 | nondex-2016-table-iii |
| P04 | OryxProject/oryx | 833c3fea25 | nondex-2016-table-iii |
| P05 | Thomas-S-B/visualee | 410a80f0f4 | nondex-2016-table-iii |
| P06 | apache/commons-cli | a0dcd6a0aa | nondex-2016-table-iii |
| P07 | apache/commons-lang | fad946a1d7 | nondex-2016-table-iii |
| P08 | benas/easy-batch | 4761ba5aa1 | nondex-2016-table-iii |
| P09 | bpsm/edn-java | c1d891d643 | nondex-2016-table-iii |
| P10 | caelum/vraptor | 443cf0ed1d | nondex-2016-table-iii |
| P11 | fernandezpablo85/scribe-java | 0311a435fa | nondex-2016-table-iii |
| P12 | geosolutions-it/geoserver-manager | a4268dda60 | nondex-2016-table-iii |
| P13 | jknack/handlebars.java | 83dd013af4 | nondex-2016-table-iii |
| P14 | joel-costigliola/assertj-core | e8a696e8d0 | nondex-2016-table-iii |
| P15 | jscep/jscep | a224cc2536 | nondex-2016-table-iii |
| P16 | junit-team/junit | 1d63100e6d | nondex-2016-table-iii |
| P17 | ning/org-json | 9be37018a3 | nondex-2016-table-iii |
| P18 | qos-ch/slf4j | 52fcbbe855 | nondex-2016-table-iii |
| P19 | sematext/ActionGenerator | 10f4a3e680 | nondex-2016-table-iii |
| P20 | stickfigure/objectify | 819eb72fb3 | nondex-2016-table-iii |
| P21 | versly/wsdoc | 89480c5d2a | nondex-2016-table-iii |
| S01 | apache/commons-collections | cab58b3a80 | supplemental |
| S02 | google/gson | 828a97be0f | supplemental |
| S03 | FasterXML/jackson-core | a6f49caedc | supplemental |

Environment:
- TACC Lonestar6. Model inference ran on NVIDIA A100 40 GB nodes (gpu-a100 and gpu-a100-small), and the NonDex and Maven runs on CPU nodes (normal and development queues).
- Runtime JDK: Temurin 11.0.33+10. Subjects compile with Temurin 8u514 `javac`, forked from Maven, falling back to JDK 11 `javac --release 8`.
- Build tool: Maven 3.9.9.
- NonDex: stock 2.2.5-SNAPSHOT (upstream f1f407c); `NonDex/` adds generic registry-extension loading (`Agent/contracts/extensions/REGISTRY.json`).
- Local model: Qwen3-Coder-30B served by llama.cpp (`local-llm/start-gpu-server.sh`) at temperature 0, with JSON responses.

## 3. Pipeline

1. **Inventory.** The pipeline resolved every JDK and library call in each pinned checkout to an owner and signature. Each project/selector pair is joined to versioned Javadoc and to bounded caller excerpts (the call line plus the assertions that use it).
2. **Scope and priority.** Only JDK-owned selectors are screened. Selectors owned by project code, libraries or test frameworks are recorded as out of scope. JDK selectors are ordered by priority: iteration order, then collection mutability, then environment defaults, then everything else.
3. **Caller screen.** For each call-site batch, the model must name the guarantee the caller relies on and quote the source line that shows it. The quote is checked against the pinned source. Outcomes are `no_deep_dive`, `implementation_candidate`, `screen_error` and `unresolved_selector`.
4. **Assessment** of each implementation candidate, using the contract plus an implementation excerpt. The disposition is `no_legal_variation`, `manual_review` or `ready_for_experiment`. Rules enforced by a validator:
   - A missing guarantee is the target, never a reason to dismiss a candidate.
   - `no_legal_variation` needs a basis: a quoted contract passage, or implementation lines with no unspecified dependencies.
   - Any listed unspecified dependency forces `manual_review`, after one reconsideration request to the model.
5. **Experiment queue.** `ready_for_experiment` proposals go to `experiment-queue.jsonl` for triage. An approved proposal becomes a disabled registry entry and runs against the unchanged test with these controls:
   - plain run and plain recheck;
   - shuffling disabled;
   - stock NonDex with the same seeds;
   - the extension alone (isolated);
   - the extension together with stock NonDex (combined);
   - per-run extension activation counters.
6. **Stock baseline.** Stock NonDex runs on all 24 subjects (`search/run_stock_nondex.py`) with the same seeds. A finding counts as beyond NonDex only if stock NonDex never flags that test.

Code: `search/screen_caller_assumptions.py` (screen and assessment), `search/monitor_caller_campaign.py` (health, queue sync, blocker escalation), `search/experiment_queue.py` (queue, triage, runs) and `search/run_stock_nondex.py` (baseline).

## 4. Stock NonDex baseline (RQ: what does existing NonDex already find?)

Configuration: FULL mode, one clean run plus N seeded shuffled runs starting at seed 933178. A test is flaky if it passed in the plain run and in NonDex's clean run, then failed in at least one shuffled run.

- 3 seeds: **174** flaky tests.
- 10 seeds: **186** flaky tests across 22/24 subjects that built.

| Project | Tests (plain pass) | Plain failures | Flaky, 3 seeds | Flaky, 10 seeds | Paper Table IV | Status / build note |
| --- | --- | --- | --- | --- | --- | --- |
| P01 | 16 (16) | 0 | 3 | 3 | 1 | completed; pom.xml: maven-surefire-plugin 2.20 |
| P02 | 26 (26) | 0 | 1 | 1 | 1 | completed |
| P03 | 3865 (3844) | 21 | 1 | 1 | 1 | completed |
| P04 |  () | 0 | 0 | 0 | 1 | build_failed |
| P05 | 76 (74) | 1 | 0 | 1 | 2 | completed; pom.xml: maven-plugin-plugin goalPrefix=visualee |
| P06 | 424 (424) | 0 | 1 | 2 | 2 | completed |
| P07 | 3694 (3675) | 15 | 72 | 81 | 18 | completed |
| P08 | 336 (315) | 17 | 2 | 2 | 3 | completed |
| P09 | 90 (90) | 0 | 1 | 1 | 1 | completed |
| P10 |  () | 0 | 0 | 0 | 14 | build_failed |
| P11 | 101 (99) | 2 | 1 | 1 | 1 | completed |
| P12 | 131 (129) | 1 | 0 | 0 | 1 | completed |
| P13 | 727 (699) | 27 | 1 | 1 | 1 | completed |
| P14 | 7393 (7389) | 3 | 3 | 3 | 1 | completed |
| P15 | 159 (158) | 0 | 0 | 0 | 2 | completed |
| P16 | 863 (862) | 1 | 0 | 0 | 1 | completed |
| P17 | 79 (79) | 0 | 0 | 0 | 1 | completed |
| P18 | 119 (118) | 0 | 0 | 1 | 1 | completed; slf4j-api/pom.xml: maven-antrun-plugin 1.8 |
| P19 | 7 (6) | 1 | 0 | 0 | 3 | completed |
| P20 | 325 (325) | 0 | 2 | 2 | 2 | completed |
| P21 | 47 (47) | 0 | 2 | 2 | 2 | completed |
| S01 | 46449 (46449) | 0 | 29 | 29 |  | completed |
| S02 | 1403 (1382) | 2 | 55 | 55 |  | completed |
| S03 | 1401 (1400) | 0 | 0 | 0 |  | completed |

Build notes:
- P04 fails because Scala 2.10's compiler cannot load JDK 8u514 classes.
- P10 fails because its `gmultipart` googlecode repository no longer exists.
- P05 and P18 build after pinning, in a disposable copy, the Maven plugins that Maven 3.9 upgrades by default: `goalPrefix` for `maven-plugin-plugin` (P05) and antrun 1.8 (P18).
- P01 needs Surefire 2.20 because its JUnit is older than 4.12.

Per-test list: `report/data/stock_nondex_flaky_tests.csv`. Raw logs: `Agent/results/stock-nondex-20261209{,-10seeds}/<ID>/`.

### Comparison with the original NonDex paper

The paper reports 60 flaky tests in P01–P21 (Java 8, 10 seeds, then 100 seeds to measure). Our stock NonDex run flags 102 in P01–P21 on JDK 11 with 10 seeds. P07 accounts for most of the difference (81 here, 18 in the paper): JDK 11 reflection order exposes many more field-order tests. The nine extra P07 date and time-zone tests are unverified; they may come from default-zone state leaking between tests.

How each test the paper names fares in our 10-seed run:

| Outcome | Paper tests |
| --- | --- |
| detected by stock NonDex (10 seeds) | 18 |
| ran and passed in all runs | 7 |
| fails in plain run at this revision/JDK (excluded) | 5 |
| not run (build_failed) | 2 |
| no matching test report found | 1 |

Per test: `report/data/paper_table_iv_comparison.csv`. The table above uses heuristic name matching, so check the "no matching report" rows by hand.

## 5. LLM campaign funnel

Inventory scope (all 24 projects): TOTAL {'project': 16205, 'jdk': 3474, 'test_framework': 520, 'unresolved': 51, 'library': 313} {'other_jdk': 2945, 'environment_default': 370, 'iteration_order': 89, 'collection_mutability': 70}

Projects whose pending selectors are all processed: P02, P03, P04, P05, P06, P07, P08, P09, P10, P11, P12, P13, P14, P15, P16, P17, P18, P19, P20, P21, S01, S02, S03.

P01 (ReflectASM) is not in this campaign: its 120 inventory rows were reviewed under the earlier manual source/contract review (`search/manual-review-20261208/P01-REVIEW.md`, 120/120) before the campaign rules changed, so the automated campaign started at P02. P02 also carries 10 earlier manual dispositions. This is why the campaign processed 20,563 of the 20,706 inventory rows (143 rows had earlier manual dispositions). Report P01 under the manual review, not the LLM funnel.

Error retries: errors are retried only when a runner restarts on a project. S01–S03 got two dedicated retry passes; P-project errors were retried only where a runner restart covered that project (restarts resumed at P07, P10 and P16), so earlier P errors may be first-attempt failures. The S errors left after the second pass recurred on every retry: mostly citations the validator cannot match to the supplied contract (including "no legal variation" verdicts whose guarantee citation does not match), Java symbol-resolution failures in the caller tracer, truncated responses, and failed helper controls. They are tooling or validation failures, not candidates.

| Project | Pending | Processed | Out of scope | Screen: no deep dive | Screen: candidate | Screen errors | Assessed | No legal variation | Manual review | Ready for experiment | Assessment errors | Converted by validator | Manual answers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P01 |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P02 | 105 | 105 | 0 | 140 | 12 | 0 | 12 | 5 | 7 | 0 | 0 | 0 | 7 |
| P03 | 2783 | 2783 | 2252 | 3493 | 188 | 0 | 11 | 7 | 3 | 1 | 1 | 0 | 3 |
| P04 | 821 | 821 | 629 | 657 | 35 | 10 | 33 | 20 | 10 | 3 | 2 | 0 | 10 |
| P05 | 107 | 107 | 94 | 46 | 2 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| P06 | 225 | 225 | 171 | 92 | 10 | 3 | 10 | 9 | 1 | 0 | 0 | 0 | 1 |
| P07 | 2888 | 2888 | 2407 | 1314 | 158 | 88 | 139 | 110 | 29 | 0 | 24 | 0 | 29 |
| P08 | 732 | 732 | 623 | 411 | 70 | 21 | 64 | 39 | 23 | 2 | 7 | 0 | 23 |
| P09 | 136 | 136 | 80 | 73 | 11 | 2 | 10 | 6 | 4 | 0 | 1 | 0 | 4 |
| P10 | 1257 | 1257 | 1071 | 567 | 108 | 58 | 99 | 73 | 26 | 0 | 11 | 0 | 26 |
| P11 | 158 | 158 | 111 | 219 | 18 | 25 | 18 | 17 | 1 | 0 | 0 | 0 | 1 |
| P12 | 541 | 541 | 484 | 103 | 8 | 7 | 8 | 6 | 2 | 0 | 0 | 0 | 2 |
| P13 | 534 | 534 | 382 | 359 | 35 | 15 | 31 | 23 | 7 | 1 | 6 | 0 | 7 |
| P14 | 3165 | 3165 | 2834 | 1716 | 351 | 177 | 334 | 269 | 63 | 2 | 17 | 0 | 63 |
| P15 | 319 | 319 | 211 | 215 | 32 | 19 | 28 | 24 | 4 | 0 | 4 | 0 | 4 |
| P16 | 1006 | 1006 | 743 | 750 | 69 | 13 | 72 | 45 | 26 | 1 | 0 | 0 | 23 |
| P17 | 129 | 129 | 116 | 17 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P18 | 404 | 404 | 283 | 285 | 21 | 9 | 21 | 3 | 15 | 3 | 0 | 0 | 15 |
| P19 | 35 | 35 | 27 | 10 | 2 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| P20 | 585 | 585 | 458 | 502 | 16 | 7 | 16 | 3 | 11 | 2 | 0 | 0 | 11 |
| P21 | 81 | 81 | 21 | 91 | 5 | 1 | 5 | 3 | 1 | 1 | 0 | 0 | 1 |
| S01 | 2071 | 2071 | 1692 | 1934 | 288 | 1 | 282 | 148 | 127 | 7 | 6 | 0 | 127 |
| S02 | 619 | 619 | 369 | 373 | 118 | 0 | 117 | 52 | 61 | 4 | 1 | 0 | 61 |
| S03 | 1862 | 1862 | 1550 | 1030 | 226 | 2 | 224 | 100 | 116 | 8 | 2 | 0 | 116 |

Totals: 1783 screen parts became implementation candidates. Of 1538 assessments, 966 were no legal variation, 537 manual review, 35 ready for experiment and 82 errors that are retried on resume. When the model answered no legal variation while listing unspecified dependencies, it was asked to reconsider: 30 times. In 0 cases it kept the contradiction and the validator converted the answer to manual review. 534 manual-review questions were answered from source by the coding assistant or Codex (`manual-review.json` sidecars). The December 10 review answered every remaining escalation (375 questions in P14–P21 and S01–S03; decisions in `search/manual-review-20261210/*-answers.jsonl`, brief in `BRIEF.md`). It produced three legal variations, each verified by a standalone JDK patch (section 7, case studies D–F): LinkedHashMap serialized order (S02), `Optional.toString()` format (P14) and the `getSubjectDN()` Principal name (P15). One weak lead was not run: P15 `MessageDigest.toString()`, whose documentation says only "a string representation" (no explicit permission). Earlier answers (P02–P14) added no verified failures.

Manual-review dispositions (December 10 review):

| Disposition | P14 | P15 | P16 | P18 | P20 | P21 | S01 | S02 | S03 | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| caller_tolerates_variation | 0 | 0 | 1 | 1 | 1 | 0 | 5 | 4 | 1 | 13 |
| covered_by_stock_nondex | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 2 |
| environment_precondition | 0 | 0 | 3 | 0 | 0 | 0 | 1 | 1 | 4 | 9 |
| legal_variation_candidate | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 5 |
| misidentified_dependency | 0 | 0 | 0 | 3 | 1 | 0 | 9 | 0 | 3 | 16 |
| receiver_is_project_code | 1 | 1 | 2 | 0 | 0 | 0 | 60 | 16 | 1 | 81 |
| specified_by_contract | 15 | 1 | 17 | 11 | 8 | 1 | 51 | 38 | 107 | 249 |

Model cost, from the saved response `usage` fields of first-pass screening and v3 assessment requests (retries and reconsiderations excluded): 18809 requests, 29,851,416 prompt tokens and 2,683,597 completion tokens, all on the local GPU with no paid API calls.

A "screen part" is one call-site batch of a selector, so one selector can have several parts. Per assessment: `report/data/campaign_assessments.csv`.

## 6. Experiment queue and triage

Status counts: {'completed': 1, 'rejected': 34}. Proposal precision so far: 1 legal of 35 triaged.

| ID | Selector | Caller | Status | Triage category |
| --- | --- | --- | --- | --- |
| P03-bfffd31459 | `java.util.Date.toString()` | TestLocalDateTime_Basics.java:873 | completed | legal: format detail left unspecified ("the time zone") |
| P04-0770cfd71b | `java.lang.String.split(java.lang.String)` | PreferenceTest.java:74 | rejected | illegal: behavior specified by the method contract |
| P04-cabb9dc7f2 | `java.nio.file.Path.toRealPath(java.nio.file.LinkOption[])` | ConfigUtilsTest.java:75 | rejected | illegal: behavior specified by a related contract (Path.toUri) |
| P04-85cbb0b5a0 | `java.nio.file.Paths.get(java.lang.String,java.lang.String[])` | ConfigUtilsTest.java:71 | rejected | illegal: behavior specified by a related contract (Path.toUri) |
| P08-fb9ec05e97 | `java.text.DateFormat.parse(java.lang.String)` | XmlRecordMapperTest.java:69 | rejected | illegal: general clause misapplied to the concrete receiver/input |
| P08-8424452405 | `java.util.Scanner.useDelimiter(java.lang.String)` | XmlRecordReaderTest.java:180 | rejected | illegal: behavior specified by a related contract (Pattern, Scanner) |
| P13-e920f84429 | `java.io.Writer.append(java.lang.CharSequence)` | FastStringWriterTest.java:78 | rejected | illegal: general clause misapplied to the concrete argument type |
| P14-dff972866b | `java.lang.String.format(java.lang.String,java.lang.Object[])` | ShouldNotContainValue_create_Test.java:33 | rejected | illegal: behavior specified by a related contract (Formatter) |
| P14-0a97c64f60 | `java.time.LocalDateTime.plusDays(long)` | LocalDateTimeAssert_isNotIn_Test.java:38 | rejected | illegal: caller dependency misidentified (no ordering used) |
| S01-f69fa7a9fe | `java.util.Collection.iterator()` | MultiValueMapTest.java:134 | rejected | out of scope: receiver is project code, not the JDK |
| S01-2d457d7868 | `java.util.Map.keySet()` | LinkedMapTest.java:73 | rejected | out of scope: receiver is project code, not the JDK |
| S01-55611ca9a7 | `java.util.Set.iterator()` | AbstractSortedMapTest.java:87 | rejected | illegal: behavior specified by a related contract (SortedMap.keySet) |
| P16-13ec35ce4f | `java.lang.Throwable.getMessage()` | RepeatedTestTest.java:57 | rejected | illegal: behavior specified by the method contract |
| S01-231aa44fb1 | `java.lang.Thread.sleep(long)` | PassiveExpiringMapTest.java:253 | rejected | implausible: timing deviation far beyond the stated timer precision (no route) |
| P18-a166034823 | `java.lang.System.setErr(java.io.PrintStream)` | CompatibilityAssertionTest.java:45 | rejected | illegal: behavior specified by the method contract |
| P18-a6d8a36b3c | `java.util.logging.LogRecord.getSourceMethodName()` | Bug131.java:65 | rejected | redirected: wrong as stated; adjacent legal variation confirmed (Throwable.getStackTrace) |
| P18-9a798ddeb4 | `java.util.logging.LogRecord.getSourceMethodName()` | Bug139.java:54 | rejected | redirected: wrong as stated; adjacent legal variation confirmed (Throwable.getStackTrace) |
| P20-ae124002d6 | `java.lang.Thread.sleep(long)` | CachingTests.java:112 | rejected | implausible: timing deviation far beyond the stated timer precision (no route) |
| P20-ba7a149fc2 | `java.util.logging.LogRecord.getSourceMethodName()` | ReallySimpleFormatter.java:35 | rejected | legal but unobservable: caller tolerates the alternate |
| P21-348834ea5a | `javax.tools.ToolProvider.getSystemJavaCompiler()` | AbstractRestAnnotationProcessorTest.java:95 | rejected | environment prerequisite, not a variation on the same platform |
| S03-ef2161d56f | `java.lang.String.getBytes(java.lang.String)` | SymbolTableMergingTest.java:113 | rejected | illegal: behavior specified by a related contract (UTF-8 charset) |
| S03-86dcc15f82 | `java.lang.String.getBytes(java.lang.String)` | TestSymbolTables.java:65 | rejected | illegal: behavior specified by a related contract (UTF-8 charset) |
| S01-6cbbd5fada | `java.util.Set.toArray(java.lang.Object[])` | TransformedMapTest.java:86 | rejected | out of scope: receiver is project code, not the JDK |
| S01-83c8baa997 | `java.util.Set.toArray(java.lang.Object[])` | TransformedSortedMapTest.java:114 | rejected | out of scope: receiver is project code, not the JDK |
| S03-e9a02698ca | `java.lang.Class.getResourceAsStream(java.lang.String)` | JUnit5TestBase.java:427 | rejected | environment prerequisite, not a variation on the same platform |
| S03-963f05f61e | `java.lang.Throwable.getMessage()` | BigIntegerParserTest.java:27 | rejected | illegal: behavior specified by the method contract |
| S03-f0fed235db | `java.math.BigDecimal.floatValue()` | FloatToDecimalChecker.java:72 | rejected | illegal: behavior specified by a related contract (JLS narrowing conversion) |
| S02-990255bc07 | `java.lang.reflect.ParameterizedType.getActualTypeArguments()` | ParameterizedTypeTest.java:47 | rejected | out of scope: receiver is project code, not the JDK |
| S03-0a1e64bd27 | `java.lang.String.getBytes(java.lang.String)` | TestJsonStringEncoder.java:100 | rejected | illegal: behavior specified by the method contract |
| S02-63943f2760 | `java.util.Locale.getVariant()` | DefaultTypeAdaptersTest.java:269 | rejected | illegal: behavior specified by a related contract (Locale constructor; variant case-sensitive) |
| S03-7e03fb5b7a | `java.lang.Double.doubleToRawLongBits(double)` | MathUtilsTest.java:44 | rejected | illegal: behavior specified by the method contract |
| S02-0db10844b2 | `java.util.Map.put(java.lang.Object,java.lang.Object)` | JsonObjectAsMapTest.java:94 | rejected | out of scope: receiver is project code, not the JDK |
| S03-c643baa3fd | `java.math.BigDecimal.<init>(double)` | GeneratorMiscTest.java:77 | rejected | illegal: behavior specified by the method contract |
| S01-346e51aa62 | `java.util.List.toArray()` | AbstractSortedMapTest.java:156 | rejected | illegal: behavior specified by the method contract |
| S02-381ef8aaec | `java.util.concurrent.CountDownLatch.await()` | GsonTest.java:283 | rejected | illegal: behavior specified by the method contract |

Rejection categories (the error analysis for the report):

| Category | Count |
| --- | --- |
| illegal: behavior specified by the method contract | 9 |
| illegal: behavior specified by a related contract | 9 |
| out of scope: receiver is project code, not the JDK | 6 |
| implausible: timing deviation far beyond the stated timer precision | 2 |
| redirected: wrong as stated; adjacent legal variation confirmed | 2 |
| environment prerequisite, not a variation on the same platform | 2 |
| legal: format detail left unspecified | 1 |
| illegal: general clause misapplied to the concrete receiver/input | 1 |
| illegal: general clause misapplied to the concrete argument type | 1 |
| illegal: caller dependency misidentified | 1 |
| legal but unobservable: caller tolerates the alternate | 1 |

The dominant model error is citing a true "may vary" clause from the general contract without checking whether it applies to the concrete receiver, argument or input in the test. It also treats behavior as unspecified when a related class's contract defines it, such as `Formatter`, `Pattern` or `Path.toUri`. Full decision notes: `report/data/experiment_queue.csv`.

## 7. Findings beyond stock NonDex

| Project | Test | API | Perturbed behavior | Found by | Verified by | Flagged by stock NonDex? |
| --- | --- | --- | --- | --- | --- | --- |
| P03 | TestLocalDateTime_Basics#testToDate_springDST | `java.util.Date.toString()` | zone offset rendered GMT+hhmm instead of GMT+hh:mm | LLM proposal (queue, approved) | NonDex registry extension | no |
| P03 | TestLocalDateTime_Basics#testToDate_springDST_2Hour40Savings | `java.util.Date.toString()` | zone offset rendered GMT+hhmm instead of GMT+hh:mm | LLM proposal (queue, approved) | NonDex registry extension | no |
| P03 | TestLocalDateTime_Basics#testToDate_autumnDST | `java.util.Date.toString()` | zone offset rendered GMT+hhmm instead of GMT+hh:mm | LLM proposal (queue, approved) | NonDex registry extension | no |
| P07 | LocaleUtilsTest#testAvailableLocaleList | `java.util.Locale.getAvailableLocales()` | permuted order of the returned array | earlier registry-generation campaign (model-written payload) | NonDex registry extension | no |
| P18 | Bug131#testBug131 | `java.lang.Throwable.getStackTrace()` | frames omitted (HotSpot -XX:-StackTraceInThrowable / MaxJavaStackTraceDepth<=5); no NonDex extension yet | triage of a wrong LLM proposal, redirected | HotSpot JVM flags | no |
| P18 | Bug139#test | `java.lang.Throwable.getStackTrace()` | frames omitted (HotSpot -XX:-StackTraceInThrowable / MaxJavaStackTraceDepth<=5); no NonDex extension yet | triage of a wrong LLM proposal, redirected | HotSpot JVM flags | no |
| S02 | JavaSerializationTest#testMapIsSerializable | `java.util.LinkedHashMap serialization (HashMap.writeObject @serialData)` | key-value mappings emitted in non-linked order ("no particular order"); standalone JDK patch, no NonDex extension | LLM escalation, answered in manual review | standalone JDK patch | no |
| P14 | AutoCloseableBDDSoftAssertionsTest#should_be_able_to_catch_exceptions_thrown_by_all_proxied_methods | `java.util.Optional.toString()` | another presentation format (Optional{v}); standalone JDK patch, no NonDex extension | LLM escalation, answered in manual review | standalone JDK patch | no |
| P15 | DefaultCertStoreInspectorTest#example | `java.security.cert.X509Certificate.getSubjectDN()` | implementation-specific Principal named in RFC 2253 canonical form; standalone JDK patch | LLM escalation, answered in manual review | standalone JDK patch | no |
| P15 | HarmonyCertStoreInspectorTest#example | `java.security.cert.X509Certificate.getSubjectDN()` | implementation-specific Principal named in RFC 2253 canonical form; standalone JDK patch | LLM escalation, answered in manual review | standalone JDK patch | no |

Discovery route matters for the research question. Only the P03 behavior reached `ready_for_experiment` as a model proposal and was approved as stated. P07 came from the earlier registry-generation campaign. P18 came from correcting a wrong model proposal. S02, P14 and P15 came from questions the model escalated as `manual_review` (it found the right call site and the open contract question but did not settle it). In every case the model located the call site; the legality decision and the experiment were the assistant's.

### Case study A: `Date.toString()` in Joda-Time (P03)

Contract: `Date.toString` documents its format as `EEE MMM dd HH:mm:ss zzz yyyy`, with `zzz` described only as "the time zone", which may be empty if unavailable. Temurin 11 prints a custom zone as `GMT+02:00`. `TestLocalDateTime_Basics` hard-codes that form at lines 873, 889 and 905. The alternate `GMT+0200` keeps every other field and the instant unchanged (payload controls 57/57). It ran as disabled registry entry `date-tostring-offset-format-v1` through NonDex's `successful_reference_return_v1` hook with a two-way choice per call.

| Stage | Tests | Failures | Failed tests | Shuffles | Extension counters |
| --- | --- | --- | --- | --- | --- |
| baseline | 62 | 0 | - | - | - |
| disabled | 62 | 0 | - | - | - |
| stock-933178 | 62 | 0 | - | 67 | - |
| stock-974622 | 62 | 0 | - | 67 | - |
| stock-1016066 | 62 | 0 | - | 67 | - |
| isolated-933178 | 62 | 3 | testToDate_springDST testToDate_springDST_2Hour40Savings testToDate_autumnDST | 3 | date-tostring-offset-format-v1 invocations=3 eligible=3 choices=3 alternates=3 fallback=0 |
| isolated-974622 | 62 | 0 | - | 3 | date-tostring-offset-format-v1 invocations=3 eligible=3 choices=3 alternates=0 fallback=0 |
| isolated-1016066 | 62 | 1 | testToDate_springDST_2Hour40Savings | 3 | date-tostring-offset-format-v1 invocations=3 eligible=3 choices=3 alternates=1 fallback=0 |
| combined-933178 | 62 | 3 | testToDate_springDST_2Hour40Savings testToDate_springDST testToDate_autumnDST | 70 | date-tostring-offset-format-v1 invocations=3 eligible=3 choices=3 alternates=3 fallback=0 |
| combined-974622 | 62 | 0 | - | 70 | date-tostring-offset-format-v1 invocations=3 eligible=3 choices=3 alternates=0 fallback=0 |
| combined-1016066 | 62 | 1 | testToDate_springDST_2Hour40Savings | 70 | date-tostring-offset-format-v1 invocations=3 eligible=3 choices=3 alternates=1 fallback=0 |
| recheck | 62 | 0 | - | - | - |

Every failure lines up with a run where the extension chose the alternate: 3 alternates gave 3 failures, 1 gave 1 and 0 gave 0. Stock NonDex made 67 shuffles per run with no failures. Hashes: registry `a7079e70fb592768…`, composed runtime `dbc2334c3aafcd3a…`. Open items: the 19 standard registry controls have not been run for this entry, legality is the assistant's judgment, and the scope is Temurin 11.0.33+10 with the default locale.

### Case study B: `Locale.getAvailableLocales()` in Commons Lang (P07)

From `experiments/registry-generation/evidence/locale-campaign-1/RESULTS.md`: the model proposed a permutation of the returned array that keeps membership and multiplicity. The generated payload passed 19/19 registry controls. `LocaleUtilsTest#testAvailableLocaleList` failed in 6/20 isolated and 6/20 combined executions, each time one of its two calls selected the alternate, and in 0/20 stock executions. The plain recheck passed. This API is not among the paper's Table I models.

### Case study C: stack-trace frame omission in slf4j (P18)

The model flagged `LogRecord.getSourceMethodName()`, citing that an inferred caller "may only be approximate". That is wrong as stated: slf4j-jdk14 sets the caller explicitly, which turns off the JDK's inference. The value slf4j sets comes from `new Throwable().getStackTrace()`, whose contract lets a VM "omit one or more stack frames" or return a zero-length array. HotSpot does both with product flags. The unchanged `Bug131` and `Bug139` tests fail with `-XX:-StackTraceInThrowable` and with `MaxJavaStackTraceDepth` from 1 to 5 (`expected:<testBug131> but was:<log>`). They pass in the plain run, at depth 6 or more, in the recheck and under stock NonDex with 10 seeds. This finding came from triaging an incorrect model proposal and following the data flow one call further. It is verified on an unmodified JVM, but it is not yet a NonDex extension. Evidence: `experiments/campaign-queue/P18-stacktrace-omission/`.

### Case study D: LinkedHashMap serialized order in gson (S02)

The model escalated `ObjectInputStream.readObject()` and `Map.keySet()` in `JavaSerializationTest#testMapIsSerializable` for manual review, without proposing a variation. Manual review traced the path: gson parses `{"b":1,"c":2,"a":3}` into its `LinkedTreeMap`, whose `writeReplace()` serializes it as a JDK `LinkedHashMap`. LinkedHashMap has no serialized form of its own; it inherits `HashMap.writeObject`, whose `@serialData` says the mappings "are emitted in no particular order", and `readObject` re-inserts them in stream order. The test asserts the copy iterates `b, c, a`. A JDK 11 `LinkedHashMap` patched only to emit mappings in reverse linked order (`--patch-module java.base`) makes the unchanged test fail ("contents match, but order was wrong; expected [b, c, a] but was [a, c, b]"); plain and recheck runs pass, and stock NonDex with 10 seeds never flags it. Soft spot: one can argue LinkedHashMap's insertion-order contract implies order survives serialization; its documentation does not say so. Standalone patch, not a NonDex extension. Evidence: `experiments/campaign-queue/S02-linkedhashmap-serialized-order/`.

### Case studies E and F: `Optional.toString()` (P14) and `getSubjectDN()` (P15)

Both came from manual review of escalations, and both are documented as unportable. assertj's `AutoCloseableBDDSoftAssertionsTest` asserts the exact text `Optional[not empty]`, although JDK 11 says the `Optional.toString()` "presentation format is unspecified and may vary between implementations and versions"; a patch printing `Optional{not empty}` (value still present, empty still distinct) fails the test. jscep's `CertStoreInspectorTest#example` asserts `getSubjectDN().getName()` equals `CN=ca`, although the method "returns the subject as an implementation specific Principal object, which should not be relied upon by portable code"; a patch returning the RFC 2253 canonical name (`cn=ca`) fails all 16 parameterized cases. Plain and recheck runs pass and stock NonDex never flags either. Evidence: `experiments/campaign-queue/P14-optional-tostring/`, `experiments/campaign-queue/P15-subjectdn-principal/`.

## 8. Threats to validity and limitations

- **Legality judgment.** Whether an alternate is allowed by the contract is decided by the assistant and the model, without independent human review.
- **Single JDK.** Every result is for Temurin 11.0.33+10. The paper used Java 8, so JDK-dependent order changes the stock counts.
- **Seeds.** The stock baseline uses 10 seeds; the paper used 10 to detect and 100 to measure. Low-rate flaky tests can be missed.
- **Test identity.** Paper-test matching uses class and method name heuristics.
- **Model coverage.** The screen sees bounded excerpts, so assumptions spread across files can be missed. Assessment and screen errors are retried, not hand-checked.
- **Remaining gaps.** Screening finished for P02–P21 and S01–S03, and every manual-review escalation is answered. Screen and assessment errors that recur on retry were not hand-reviewed, and P01 was covered by the earlier manual review, so the beyond-NonDex count is still a lower bound.
- **Manual review by assistant subagents.** The S01–S03 answers were drafted by four parallel coding-assistant reviewers under one written brief and spot-checked; every legal-variation candidate was re-checked against source and run. Other dispositions were not individually re-verified.
- **Recall.** Recall against a ground truth is unmeasured. The paper's Table IV covers only NonDex-modeled APIs.
- **Unverified stock additions.** The nine new P07 date tests in the stock run are unverified as order dependencies.

## 9. Operations log (for the methods section)

- **Campaign GPU jobs:**
  - 3659082 (ended at its time limit, 17:55 UTC)
  - 3659499 (c306-003, from P07)
  - idev 3659495 (v330-001, P10–P21, from 19:58 UTC)
  - idev 3660451 (v330-014, S01–S03, from 23:00 UTC)
- **Stock NonDex jobs:**
  - 3659657 (3 seeds, 6 min)
  - 3659992 (10 seeds, 12 min)
- **Date.toString experiment:** job 3659503.
- **Incidents:**
  - The model ignored the "missing guarantee" rule; fixed with a basis requirement, a validator and a reconsideration retry.
  - Immediate assessment re-ran old non-JDK flags; fixed by restricting it to JDK selectors.
  - Codex usage limits paused blocker review; the monitor now requeues failed batches.
  - The monitor crashed on a list-valued blocker key at 21:01 UTC; patched and restarted at 21:46 UTC.
  - Cancelling jobs mid-request left a few `assessment_error` records, which are retried on resume.
- **Narrative history:** `PROGRESS_ALL_PROJECTS.md` and `HANDOFF.md`, December 9 sections.

## 10. Reproduction

```bash
# Stock NonDex baseline (CPU node)
RUNS=10 OUT=Agent/results/stock-nondex-20261209-10seeds JOBS=6 sbatch --export=ALL search/jobs/stock-nondex.sbatch
# LLM campaign (GPU node; parallel runners take disjoint ranges, one monitor)
START=P16 THROUGH=P21 sbatch --export=ALL search/jobs/caller-campaign-gpu.sbatch
START=S01 THROUGH=S03 LOG=live-campaign-S.log MONITOR=0 sbatch --export=ALL search/jobs/caller-campaign-gpu.sbatch
# Queue triage and experiments
python3 search/experiment_queue.py list
python3 search/experiment_queue.py decide <ID> approve|reject --note "..."
# Date.toString experiment
sbatch experiments/campaign-queue/P03-date-tostring/run.sbatch
# Refresh this file
python3 search/build_report_evidence.py
```

## 11. File index

| What | Path |
| --- | --- |
| This summary | report/REPORT-EVIDENCE.md |
| Tables as CSV | report/data/ |
| Campaign receipts (requests, responses, assessments) | Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/<ID>/<hash>/ |
| Experiment queue with triage history | Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/experiment-queue.jsonl |
| Stock NonDex runs | Agent/results/stock-nondex-20261209{,-10seeds}/ |
| Date.toString experiment | experiments/campaign-queue/P03-date-tostring/runs/20261209T180820Z |
| Locale experiment | experiments/registry-generation/evidence/locale-campaign-1 |
| Registry entries and payloads | Agent/contracts/extensions/ |
| Paper text (Table IV) | Literature/NonDex_Detecting_Assumptions_on_Deterministic_Implementations_of_Non-deterministic_Specifications.txt |
| Coverage ground truth | NonDex.wiki/SUPPORTED-APIS.md |
