# Expanded Java API census and review decisions

### December 2: census-wide `BigDecimal.toString()` (index 9934)

Reviewed all 19 calls: Jackson Core S03 (17), EDN Java P09 (1), and Objectify
P20 (1). The local GPU model was prompted with the exact Java SE 11 contract
and project contexts; it concluded no same-state alternative exists. Manual
source review confirms that each fixed unscaled-value/scale pair has one
locale-independent string. Thus this screen candidate is a false positive,
with no legal payload or payload validation to perform. S03 passes 62/62 plain
and stock FULL clean/three-seed runs; P09's two target round-trip tests pass
plain/stock, while the complete printer class has a separate HashSet-order
failure; P20's target translator test passes plain/stock. No target flake was
observed. The exact method is not an original-paper entry or active stock
selector. See the [workflow](API-WORKFLOW-RUN.md#december-2-census-wide-bigdecimaltostring-group)
and [receipt](../Agent/results/exhaustive-api-inventory-20261201/workflows/bigdecimal-tostring-cross-cohort/MANUAL-REVIEW.md).

## Scope and counting rules

This document tracks the expanded cohort used to look for Java API calls whose callers depend on a result that the applicable contract does not guarantee. It is a research ledger, not a claim that every inventory group has been analyzed. [HANDOFF.md](../HANDOFF.md) remains the current status source; [NonDex.wiki/SUPPORTED-APIS.md](../NonDex.wiki/SUPPORTED-APIS.md) remains the authoritative account of stock NonDex support.

The current compiler census groups calls by resolved owner and erased method signature. It contains **29,230 unique resolved API groups**, **326,360 resolved call sites**, and **27,130 unresolved call sites** across the 21 named Table III projects from the original NonDex paper plus three supplemental Java projects. This excludes reflective and runtime-only calls. Inventory builds, input hashes, and unresolved-site records are under the ignored `Agent/results/exhaustive-api-inventory-20261201/` tree. The cohort and pinned revisions are listed in [Evaluation-subjects.csv](Evaluation-subjects.csv).

The original paper names 195 open-source subjects and 72 student submissions. The current pinned cohort covers the 21 named Table III projects and the three supplements; the remaining 174 project identities/revisions and student submissions have not been recovered. A group is not considered newly uncovered merely because one subject uses it: compare its exact API and execution path against the original paper's Table I and the current [stock NonDex support audit](../NonDex.wiki/SUPPORTED-APIS.md).

Keep these outcomes distinct:

- A contract permission is a valid alternative only while all other guarantees and the effective input/state remain fixed.
- A different locale, provider, JDK, operating system, or external state is an environment axis. It can expose a portability assumption, but it is not a same-context NonDex perturbation.
- A model proposal is not a contract finding. A standalone patch or payload does not count as stock NonDex support.
- A passing subject test does not show that the API call was reached or that no dependency exists. A test failure that also appears in the clean control is not attributed to NonDex.
- When contract analysis finds no legal same-context variation, payload generation and payload validation are not applicable. Record that gate rather than inventing a perturbation.

## Expanded cohort and inventory status

The 21 original-paper Table III checkouts are pinned in the cohort manifest. Three supplements were selected before inspecting outcomes: Commons Collections, Gson, and Jackson Core. The supplemental projects add documented collection, object-mapping, and streaming surfaces. AssertJ's Java 25 module is not fully compiled by the Java 17 inventory environment; its earlier inventory is partial/provisional. Legacy builds with missing offline dependencies and unresolved compiler ownership remain provisional.

The compiler inventory is not a contract census. JDK-source matching, inherited and project-specific contracts, runtime dispatch, call-to-assertion tracing, and test reachability are separate work. See [API-ASSUMPTION-SCOPE.md](API-ASSUMPTION-SCOPE.md) for the first source-based search and [HANDOFF.md](../HANDOFF.md#expanded-cohort-and-gpu-campaign) for recovery and build limitations.

## `java.lang.String.toLowerCase()` group: 54 sites, 14 projects

The compiler-grouped inventory has 54 syntactic call sites in 14 projects. The exact per-project distribution is:

| Subject | Sites | Status in this review |
| --- | ---: | --- |
| AssertJ P14 | 13 | All source sites traced; focused tests and stock NonDex pass under `en` and `tr_TR`. |
| geoserver-manager P12 | 9 | Contract reviewed; tests are disabled before publisher calls. Runtime attribution remains open. |
| Caelum VRaptor P10 | 7 | Contract reviewed; focused tests pass, but do not cover locale-sensitive uppercase `I` inputs. |
| Commons Lang P07 | 7 | Contract reviewed; Turkish locale deterministically exposes one English-only expected value. Stock NonDex does not cause it. |
| Handlebars P13 | 5 | Not listed in original NonDex Table I or stock coverage. Local-coder contract review found no fixed-context alternative; no payload. Plain/stock runs pass under `en` and `tr_TR`, with per-site reachability limitations documented. |
| Commons CLI P06 | 2 | Focused assertion passes under both locales and stock NonDex. |
| Joda-Time P03 | 1 | `ZoneInfoCompiler.parseYear`; focused tests pass under both locales and stock NonDex. |
| versly/wsdoc P21 | 2 | Model review found no same-context alternative. Stock exposes an unrelated HashSet-order flake; Turkish-only failures are in downstream RAML parsing. Neither result is attributed to these calls. |
| YAMLBeans P02 | 2 | Model review rejects same-context variation. Turkish changes `TokenType.DIRECTIVE` display only; no tests assert it. One stock failure is a known HashMap-order assertion, unrelated to these calls. |
| JUnit P16 | 1 | Contract reviewed; exact timeout-message assertions pass in English and fail under `tr_TR`; stock seed failures reproduce only the same locale-dependent assertions. |
| SLF4J P18 | 1 | Contract reviewed; `Builder.level` accepts normalized `info`/`debug`/`trace`. A direct locale probe exposed an environment-only uppercase `INFO` difference; no checked-in test reaches the call. |
| VisualEE P05 | 1 | Contract reviewed; active caller uses only `.java`, but checked-in tests do not reach the call. Plain and stock runs pass without establishing site flakiness. |
| Objectify P20 | 1 | Contract reviewed and reached by four lowercase `in` tests; plain and stock runs pass. Uppercase `IN` has an environment-sensitive Turkish portability risk, not a same-context alternative. |
| Jackson Core S03 | 2 | `verifyException` test helper; six diagnostic substring assertions fail under `tr_TR` because of locale-sensitive lowercasing. The same failures occur clean and under stock NonDex. |
| **Total** | **54** | **54 sites fully adjudicated; 0 remain. This closes only this one API group, not the 29,230-group census. |

This ledger corrects an earlier count: the P03 inventory contains one syntactic `String.toLowerCase()` call at `ZoneInfoCompiler.java:208`. Lines 654–655 call `parseYear`; they are callers of that one API site, not additional `toLowerCase()` sites. Earlier cumulative totals that treated P03 as two have been corrected. See the [P03 workflow receipt](Agent/results/exhaustive-api-inventory-20261201/workflows/string-tolowercase-joda-p03/manifest.json).

The Java SE contract says the no-argument overload uses the default locale. For a fixed string and fixed default locale, the reviewed contract provides no second result. Turkish `I` behavior therefore remains an environment portability issue, not a legal same-context payload. P12 and P10 show concrete caller risks for protocol/path names; P07 shows a reproducible locale-sensitive assertion. Do not turn those cross-locale differences into a NonDex perturbation.

Detailed subject records:

- [Joda-Time P03](#december-2-joda-time-stringtolowercase-site)
- [AssertJ P14](#december-2-assertj-p14-stringtolowercase-sites)
- [Commons CLI P06](#december-2-commons-cli-p06-stringtolowercase-sites)
- [Commons Lang P07](#december-2-commons-lang-p07-stringtolowercase-sites)
- [geoserver-manager P12](#december-2-geoserver-manager-p12-stringtolowercase-sites)
- [Caelum VRaptor P10](#december-2-caelum-vraptor-p10-stringtolowercase-sites)

### December 2: Joda-Time `String.toLowerCase()` site

At P03 revision `0700250167244fa2883162d44dedb64aa75b4c6f`, one call in `ZoneInfoCompiler.parseYear` lowercases the `minimum`, `maximum`, `min`, `max`, and `only` tokens before comparison. `TestCompiler#testCompile` exercises `only` and `max`, not the Turkish-sensitive `minimum` spelling. The local model rejected a same-locale alternative. Plain and stock NonDex runs passed the seven-test class in `en` and `tr_TR`; no payload was applicable. The historical POM needed a temporary Java 8 focused run on JDK 11, then was restored. Full raw receipts are under `Agent/results/exhaustive-api-inventory-20261201/workflows/string-tolowercase-joda-p03/`.

### December 2: Jackson Core S03 `String.toLowerCase()` sites

Both sites are in `JUnit5TestBase.verifyException`, a case-insensitive
exception-substring assertion. The local model's first pass correctly found no
same-context alternate but confused locale settings with nondeterminism and
misstated Turkish-I behavior; manual guidance corrected both points. The full
Jackson Core suite passes 1,401 tests (one skipped) in the default locale. In
`tr_TR`, six assertions fail in four classes because exception messages begin
with uppercase `Invalid`/`Illegal`, which lowercases with dotless `ı`, while the
expected fragments contain lowercase ASCII `i`. The helper is reached by the
failing tests. Stock NonDex full clean/default and three FULL seeds pass; its
Turkish clean and three-seed targeted runs repeat the same six failures. This
is locale-sensitive test-helper behavior, not a contract-permitted output
alternative or NonDex flakiness. `String.toLowerCase()` is not in original
Table I or stock support. Full receipts are under
`Agent/results/exhaustive-api-inventory-20261201/workflows/string-tolowercase-jackson-core-s03/`.

### December 2: Objectify P20 `String.toLowerCase()` site

`QueryImpl.translate` lowercases a textual filter operator to recognize `in`.
The local model initially misstated that uppercase ASCII I is invariant under
Turkish. Manual correction established that `IN` becomes `ın` under `tr_TR`,
while the four checked-in `QueryTests` use lowercase `in` and do reach the
call. All 22 `QueryTests` pass plain under default and Turkish locales, and
stock clean plus FULL seeds 933178, 974622, and 1016066. This is no same-context
alternative and no payload. The unsupported-by-tests risk is input portability
for uppercase `IN`, not a NonDex perturbation finding. See
`Agent/results/exhaustive-api-inventory-20261201/workflows/string-tolowercase-objectify-p20/`.

### December 2: VisualEE P05 `String.toLowerCase()` site

`FileManager.searchFiles` lowercases each filename before testing
`endsWith(extension)`. Its only active project caller passes the fixed suffix
`.java`; the other source call is commented-out legacy code. The suffix has no
Turkish-sensitive uppercase `I`, and a fixed filename/locale has one
contract-defined mapping. The model was guided to confirm that the checked-in
tests do not reach `FileManager.searchFiles` or `JavaSourceContainer.loadJavaFiles`;
`JavaSourceContainerTest` only tests add/get behavior. Plain default and Turkish
runs each pass 76 tests (one skipped). Stock NonDex clean and three FULL seeds
also pass 76 tests (one skipped), but these results cannot determine flakiness
at the unreached site. The temporary build copy adds a goal prefix/version to
modern plugin descriptor generation; the checkout is unchanged. See
`Agent/results/exhaustive-api-inventory-20261201/workflows/string-tolowercase-visualee-p05/`.

### December 2: SLF4J P18 `String.toLowerCase()` site

At `slf4j-ext/.../LogTransformer.java:127`, `Builder.level` lowercases the
Java agent's configurable level then accepts `info`, `debug`, or `trace`. The
fixed-context contract permits no second result. The local model twice needed
guidance: first it proposed uppercase normalization as a payload; then it
returned an inconsistent contract boolean. The final correction rejected
same-context variation. A same-input probe after first setting the builder to
`debug` showed `INFO` is accepted as `info` in English but rejected under
`tr_TR` (retaining `debug`). This is an environment-only configuration risk.
None of the 25 `slf4j-ext` test source files covers `Builder.level`,
`LogTransformer`, or `AgentPremain`; the 16 module tests pass in both locales
without reaching the site.

Stock NonDex FULL seeds 933178, 974622, and 1016066 all leave target tests
unreached. Each seeded P18 extension run has one unrelated
`EventLoggerTest#testEventLogger` failure: its exact XML assertion observes a
HashMap entry-order change. Clean passes 16/16. This path overlaps original
NonDex Table I and stock HashMap support, and is not a finding about
`String.toLowerCase()`. The older project requires a temporary AntRun 1.8
pin for the test build; subject sources and POM were left unchanged. See
`Agent/results/exhaustive-api-inventory-20261201/workflows/string-tolowercase-slf4j-p18/`.

### December 2: JUnit P16 `String.toLowerCase()` site

P16 uses `timeUnit.name().toLowerCase()` in `TestTimedOutException` to build
its timeout message. The fixed-context `String.toLowerCase()` contract gives
no alternate output for a fixed enum name and default locale, so no legal
NonDex payload exists. The local model initially conflated changing the locale
with same-context nondeterminism and asked about the environment locale and
suite setup. I answered those questions from the test sources (no locale
override in the checked-in tests), supplied the exact Turkish output, and
required a contract correction; the guided final response rejected payload
work. The original paper Table I and stock support audit do not cover this
String method.

The complete JUnit suite passed 948/948 on the available Java 8 runtime in the
default locale. Under `tr_TR`, it reported five errors: four message assertions
observe `mıllıseconds` instead of `milliseconds`, and one unrelated timeout
scheduling assertion also failed. The target tests are reached and compare the
message text. The stock NonDex comparison used a temporary JDK 11-compatible
copy (the old SecurityManager test sources and incompatible MaxStarter test
were excluded there; the POM and remaining source received no project-checkout
edits). Under stock NonDex the target tests passed in English and reproduced
the same locale message failures in all three FULL seeds; other JDK 11 stock
suite failures were unrelated, with the relevant target assertions unchanged.
The plugin's aggregate invocation exits nonzero on these other suite failures.
No failure is attributed to a legal same-context perturbation. Logs, model
requests/correction, runtime and copy hashes are in
`Agent/results/exhaustive-api-inventory-20261201/workflows/string-tolowercase-junit-p16/`.

### December 2: AssertJ P14 `String.toLowerCase()` sites

P14 revision `e8a696e8d08310b47e4444f92db0fc9d79e5f8cf` contributes 13 sites: two production calls in `SoftProxies` and `Strings`, plus eleven test helpers/comparators. The model initially contradicted itself about payload need; a guided correction held locale fixed and rejected payload generation. The focused 26-test set passed plain, stock NonDex, and final plain rechecks under `en` and `tr_TR`. Test inputs are ASCII and do not establish Unicode Turkish-I behavior. See `Agent/results/exhaustive-api-inventory-20261201/workflows/string-tolowercase-assertj-p14/`.

### December 2: Commons CLI P06 `String.toLowerCase()` sites

P06 revision `a0dcd6a0aa75a79bf640485b69cf076fa86b850c` has two calls in `OptionsTest#testToString`, checking rendered options for `foo` and `bar`. The fixed assertions pass under both locales and stock NonDex; the inputs do not include uppercase `I`. A model contradiction was corrected by holding locale fixed. No payload was warranted. See `Agent/results/exhaustive-api-inventory-20261201/workflows/string-tolowercase-commons-cli-p06/`.

### December 2: Commons Lang P07 `String.toLowerCase()` sites

P07 revision `fad946a1d79486c5118a596e8ac67ef7d5189070` contributes seven sites: one in `StringUtils.lowerCase`, four in `getJaroWinklerDistance`, one in `WordUtils.capitalizeFully`, and one test helper. The local model confused environment changes with same-state alternatives and overcounted the Jaro-Winkler sites; a second correction also misattributed one line. Manual source review corrected the inventory mapping.

All 155 selected tests pass in the default locale, plain and under stock NonDex. Under `tr_TR`, `StringUtilsTest#testLowerCase` fails deterministically because the fixed expected English spelling of `THING` differs from the locale result `thıng`; the same failure occurs in clean and seeded stock runs. This is a locale-sensitive test assumption, not NonDex flakiness. The other two selected test classes pass in both locales. Payload generation and validation are not applicable. See `Agent/results/exhaustive-api-inventory-20261201/workflows/string-tolowercase-commons-lang-p07/`.

### December 2: geoserver-manager P12 `String.toLowerCase()` sites

P12 revision `a4268dda604fd34f331466845ebde3a989407bc4` has nine sites in `GeoServerRESTPublisher`. A direct probe of the actual enum `toString()` methods shows `SPATIALITE`, `IMAGEMOSAIC`, and `WORLDIMAGE` produce dotless-ı spellings under Turkish locale. The model initially missed these values and incorrectly flagged `FILE`/`URL`/`EXTERNAL`; manual correction fixed the values. This remains an environment portability issue, not a same-context perturbation.

Four server-dependent test classes report 14 passes in plain and stock runs, but `gsmgr_resttest=false` makes them return before calling the publisher. The results cannot establish site flakiness. A live compatible GeoServer or request-level fixture is needed. See `Agent/results/exhaustive-api-inventory-20261201/workflows/string-tolowercase-geoserver-manager-p12/`.

### December 2: Caelum VRaptor P10 `String.toLowerCase()` sites

P10 revision `443cf0ed1debd4fefe8b3279b814cf8db38df550` has seven sites in route naming, resource parameter naming, XML naming, and string utilities. The model first requested a payload for a locale change, then incorrectly called one-character String conversions locale-insensitive. Guided corrections distinguish `String.toLowerCase()` from `Character.toLowerCase()`. A direct project-method probe confirmed `I`/acronym output changes under `tr_TR`.

The 36 focused route, path, and XML tests pass in plain runs under both locales and under stock NonDex's clean run and three FULL seeds. They use ordinary inputs without Turkish-sensitive uppercase `I`; no direct tests were found for the VRaptor `StringUtils` or `ResourceControllerInterceptor` paths. No stock flakiness was observed, but the tested inputs do not cover the locale risk. The temporary POM copies and unrelated test-source exclusion were restored and hash-checked. See `Agent/results/exhaustive-api-inventory-20261201/workflows/string-tolowercase-vraptor-p10/`.

## Other reviewed findings and candidate decisions

The census-wide `java.util.stream.Collectors.toList()` group has three sites:
two P14 AssertJ calls over ordered ArrayList fixtures and one S03 Jackson Core
call collecting from an unordered HashSet stream. The P14 executions admit no
legal reordering; the S03 path admits a same-members reverse traversal, which
passed a standalone collector control. Focused stock NonDex comparisons found
no target flake. The exact Collector factory is not in original Table I or
active stock support; HashSet traversal is only a related family. See the
[full group workflow](API-WORKFLOW-RUN.md#december-2-census-wide-collectorstolist-group)
and [evidence manifest](../Agent/results/exhaustive-api-inventory-20261201/workflows/collectors-tolist-cross-cohort/manifest.json).

The adjacent census-wide `java.util.stream.Collectors.toSet()` group has
three S03 sites. A model-generated LinkedHashSet alternative passed 19
registry controls; all three exact-output subject tests also pass with stock
NonDex clean and three FULL seeds, with no target flake. The payload remains a
disabled candidate. Exact `toSet()` is absent from Table I and stock hooks,
though unordered HashSet traversal is a related family. See the [complete
workflow](API-WORKFLOW-RUN.md#december-2-census-wide-collectorstset-group)
and [manifest](../Agent/results/exhaustive-api-inventory-20261201/workflows/collectors-toset-cross-cohort/manifest.json).

The separate `Stream.collect(Collector)` signature has six P14/S03 sites. Its
behavior is determined by source and collector characteristics; there is no
independent method payload. Legal collector-specific alternatives and all
focused stock comparisons are recorded for the `toList()` and `toSet()` API
groups above. No target flake was observed. See the [six-site workflow]
(API-WORKFLOW-RUN.md#december-2-census-wide-streamcollectcollector-group) and
[manifest](../Agent/results/exhaustive-api-inventory-20261201/workflows/stream-collect-cross-cohort/manifest.json).

The JDK contract screen also proposed `Math.round(float)`, which has two P04
sites. Both focused Oryx model paths round fixed `1.0f` values; Java SE
specifies one result, so no payload applies. `RDFPMMLUtilsTest` passes 5/5
plain and under stock NonDex FULL. Java 11 requires only a JAXB dependency
change in the disposable compatibility archive. The API is absent from exact
Table I methods and stock hooks. See [full review and
runs](API-WORKFLOW-RUN.md#december-2-p04-mathroundfloat-census-group) and
[manifest](../Agent/results/exhaustive-api-inventory-20261201/workflows/math-round-float-oryx-p04/manifest.json).

The following records come from scoped runs; they do not imply general API coverage or integration unless stated.

- `WeakHashMap.size()` in ReflectASM has a valid GC-driven state change. Its class-loader test failed in clean controls as well as seeded stock executions; stock NonDex does not perturb GC or `size()`. The result is GC-sensitive flakiness, not a NonDex-induced failure. [Decision](#reflectasm-weakhashmapsize-review) · [raw receipt](Agent/results/exhaustive-api-inventory-20261201/workflows/weak-hashmap-size-reflectasm/).
- `StackTraceElement.toString()` in Commons Lang admits implementation-dependent formatting. A manual source patch triggered an assertion under the composed candidate plus stock NonDex; stock alone passed. It was not a stock NonDex perturbation of this API. [Decision](#commons-lang-stacktraceelementtostring-review).
- `PriorityQueue.poll()` in Oryx has tied-head behavior that can vary when queue order is not otherwise constrained. The standalone perturbation and controls passed, but the unchanged subject tests did not fail; this is a scoped non-finding. [Decision](#seven-constructionqueue-groups-and-oryx-queuepoll-follow-up) · [receipt](Agent/results/exhaustive-api-inventory-20261201/workflows/priorityqueue-poll-oryx/).
- The complete nine-site `java.util.Queue.poll()` census group now spans Oryx P04 and Commons Collections S01. Only Oryx dispatches to a `PriorityQueue` where tied least identities may vary; S01 fixtures use FIFO queue implementations. The Oryx payload/control and both subjects’ stock comparisons found no failing assertion. [Cross-cohort decision](#december-2-cross-cohort-javautilqueuepoll-group) · [receipt](../Agent/results/exhaustive-api-inventory-20261201/workflows/queue-poll-cross-cohort/manifest.json).
- Jackson Core S03 has three `java.util.Collection.stream()` sites. Only the Set-backed call permits an alternate encounter order; its exact-output tests pass under a validated receiver-level alternate. The API method is absent from Table I, but the underlying unordered-HashSet traversal family is related to the paper, so this is logged as a separate stream-path bypass and not a novel behavior family. [Decision](#december-2-jackson-core-collectionstream-group) · [receipt](../Agent/results/exhaustive-api-inventory-20261201/workflows/collection-stream-jackson-core-s03/manifest.json).
- `NumberFormat` locale reviews are environment-axis checks. The P07 currency test derives expected output from the default locale; Commons Collections MapUtils passed 39,644 cases under default and German locales. Neither run identified a fixed-locale NonDex payload. [Workflow records](../HANDOFF.md#current-checkpoint).
- `Collectors.toList()`/`toSet()` in Jackson Core S03 were reviewed through the extension pipeline. Payload controls and subject runs passed; no project test failed. This confirms contract variation and payload activity, not a discovered flaky assertion. [Decision batch](#december-2-corrected-review-of-19-remaining-jdk-screen-proposals) · [workflow](#december-2-jackson-core-collector-sites-in-s03).
- The Commons IO `Collectors.toList()` in-place-sort candidate is a project-maintained registry extension; its exact status and NonDex fork scope are in [the support wiki](../NonDex.wiki/SUPPORTED-APIS.md#registry-extension-coverage-project-fork-not-stock-nondex).

## December 2 adjudication batches

### December 2: corrected review of 19 remaining JDK-screen proposals

Nineteen one-API correction requests passed response schema checks after the first screen overcalled state changes and paraphrases as alternatives. `Collectors.toList()` and `Collectors.toSet()` freedoms were retained; other candidates did not establish same-state alternatives. Manual compiler guidance was needed for the `toSet()` payload. See the saved model requests and decisions under `Agent/results/exhaustive-api-inventory-20261201/guided-candidate-adjudication-20261202/`.

### December 2: guided fixed-input adjudication batch

A later batch response omitted seven requested rows, so those rows were reissued individually and checked. Manual choices and response receipts are in the ignored result tree. This batch does not close the whole census.

### Seven construction/queue groups and Oryx `PriorityQueue.poll()` follow-up

The Oryx work evaluates a tied-head alternative through a standalone Java 11 patch/control and unchanged project tests. Plain and perturbed tests passed; stock NonDex passed three FULL seeds. No project failure was found. See the per-run evidence linked above and the corresponding workflow record.

### ReflectASM `WeakHashMap.size()` review

The weak-key count can decline when GC reclaims keys. The target class-loader test failed in clean controls and seeded runs, so the plugin excluded the clean-failing test from seeded attribution. A plain recheck passed. This is not evidence that stock NonDex perturbs `WeakHashMap.size()`.

### Commons Lang `StackTraceElement.toString()` review

The format candidate is implementation-dependent. An isolated patch and composed run exposed the assertion, but stock NonDex alone passed. The model's initial proposal was rejected and manually corrected. No stock API support claim follows.

### Expanded cohort and GPU campaign

All 21 named original-paper subjects were checked out; ActionGenerator was recovered at the exact commit through a fork. The three supplements were pinned separately. The 24-subject compiler census has the resolved/unresolved counts given above. The other 174 open-source subjects and student submissions remain outside this checkout. The local GPU server used for recent screens is the A100-backed `local-coder` endpoint; response and error receipts are saved in the ignored result tree.

## Data integrity and next work

Use `search/build_api_census.py` and `search/run_subject_inventories.py` to reproduce the static inventory. Preserve `Agent/results/` raw evidence and its hashes. Do not edit the pinned subject checkouts to make a test pass. Keep stock coverage claims in [SUPPORTED-APIS.md](../NonDex.wiki/SUPPORTED-APIS.md); standalone experiments and model proposals are not stock NonDex support.

Next: establish whether P12 can run with a compatible GeoServer fixture, then continue contract retrieval and full workflow on the remaining census groups. The current broad JDK screen still marks 13,738 historical and 6,506 supplemental groups as missing an exact contract passage; 35 historical and 17 supplemental batches need model-error recovery, and candidate adjudication remains in progress. The full 29,230-group objective remains substantially incomplete.


### December 2: cross-cohort `java.util.Queue.poll()` group

All nine source call sites from the compiler census are reviewed: one in Oryx P04 and eight in Commons Collections 4.4 S01. The GPU local model identified the legal `PriorityQueue` tied-minimum choice, but incorrectly extended the freedom to all `Queue` wrappers; manual source review corrected this receiver-dependent claim. `Queue` requires each implementation to define ordering. Oryx's `PriorityQueue` contract permits any tied least element; the validated standalone Java 11 payload keeps the same queue state and invariants while selecting another tied minimum. Commons Collections' four delegating wrappers are tested over `LinkedList` or `CircularFifoQueue`, whose FIFO paths constrain the head; no generic perturbation is valid for these fixtures.

Five concrete S01 queue suites pass 203/203 plain and under stock NonDex clean plus FULL seeds 933178, 974622, and 1016066. Oryx's `TopNConsumerTest#testTopN` and `ALSServingModelTest#testLSHEffect` pass plain, candidate and stock runs. No subject assertion failure was observed. The API is absent from original Table I and stock NonDex does not perturb `poll()`. This is a completed API-group workflow, not an integration claim. See [the detailed workflow record](API-WORKFLOW-RUN.md#december-2-cross-cohort-javautilqueuepoll-group) and [machine-readable manifest](../Agent/results/exhaustive-api-inventory-20261201/workflows/queue-poll-cross-cohort/manifest.json).


### December 2: Jackson Core `java.util.Collection.stream()` group

The census has three S03 call sites. `GeneratorFiltering890Test` streams a Set from the explicitly `UNORDERED` `Collectors.toSet()` and can legally expose the same members in another traversal order. Its three exact-output tests pass with a validated reverse-order unordered spliterator, plain and with stock NonDex clean plus three FULL seeds. The two `LocationOfError` parameter providers stream `Arrays.asList` Lists; their encounter order is required and no perturbation applies. In the focused 75-test invocation, 11 offset assertions in `LocationOfError1180Test` fail in the plain control and repeat unchanged under stock clean and all seeds; they are unrelated to the ordered stream's traversal. The filtering class passes 3/3 in all relevant runs, and `LocationOfError1173Test` passes 60/60.

`Collection.stream()` is absent as an exact method from original Table I, while the same broad unordered HashSet traversal behavior is discussed by that paper. For conservative novelty accounting, this is a distinct stream-path bypass rather than a new nondeterminism family. Stock NonDex's Java 11 audit records HashSet sequential stream/spliterator as a bypass. [Detailed workflow and model corrections](API-WORKFLOW-RUN.md#december-2-jackson-core-javautilcollectionstream-group) · [manifest](../Agent/results/exhaustive-api-inventory-20261201/workflows/collection-stream-jackson-core-s03/manifest.json).

### December 2: cross-cohort `Throwable.printStackTrace()` review

The 26 no-argument sites across P03, P07, P11, P12, P13, P16, P18, and S01 pass contract review: Java SE 11 leaves format details implementation-dependent, so a whitespace-only presentation alternate is legal while preserving exception text, frames, and cause/suppressed structure. The local GPU model's cause wording was manually qualified to match the JDK's “generally included” language. A standalone JDK 11 indentation patch passed normalized-output controls; it is not NonDex integration.

P03's 41 focused comparator tests pass plain, with the patch, and stock clean plus three FULL seeds. P07's 15 FastDateFormat tests pass plain and patched; stock seeds have unrelated timezone-strategy NPEs in up to three methods, including diagnostic stack printing, with clean/other seeded runs passing. Candidate-plus-stock composition was attempted but failed because Surefire's NonDex patch-module replaces the candidate patch, so it is not counted. P18's matching test cannot reach execution because its old Ant `<tasks>` configuration is rejected by the available Maven plugin; P12 server-gated paths, P16 history-corruption handling, P11/P13 entry points, and S01 reflection error branches lack direct reachable tests in this run. No deterministic stack-text assertion was found. Thus this is a permitted alternate, not a detected deterministic-output dependency or a completed no-flake verdict for every site. Exact decisions/evidence: `Agent/results/exhaustive-api-inventory-20261201/workflows/throwable-printstacktrace-cross-cohort/`.

### December 2: supplemental Commons Lang `Stream.toArray()` correction

The broad JDK screen's `java.util.stream.Stream.toArray()` candidate was an overcall: it conflated the Object stream signature with primitive-specialized methods. In the later Commons Lang checkout (revision `d58c7ed8d4d3283ee5fbd01a866ce9a10ecf80a8`), the two actual sites are over `ExceptionUtils.stream(Throwable)`, a sequential stream over an `ArrayList` cause-chain snapshot. The tests assert cause identity at fixed positions. Ordered streams preserve encounter order; no same-state alternate applies, so payload work is not applicable. `ExceptionUtilsTest` passes 76/76 plain and stock clean plus all three FULL seeds. Exact `Stream.toArray()` is not in original Table I; stock's separate map-backed stream traversal paths do not match these ordered ArrayList receivers. This is a screened false positive, not a candidate or coverage claim. See [the full workflow receipt](../Agent/results/exhaustive-api-inventory-20261201/workflows/stream-toarray-commons-lang-supplemental/manifest.json).

### Census-wide `Stream.toArray()` disposition

The exact `java.util.stream.Stream.toArray()` owner/signature appears once in the 29,230-group census: AssertJ P14's `AbstractObjectArrayAssert.filteredOn(Predicate)` streams a `T[]` with `Arrays.stream`, filters it, then calls `toArray`. This is an ordered array stream; no same-state reordering is legal. Its predicate test reaches the call and passes 2/2 plain and stock clean plus all three FULL seeds; `containsOnly` is order-insensitive, so the test does not itself assert order. Two later-revision Commons Lang sites were also checked as a supplemental cross-revision review and are not counted as census sites. No payload applies and no new flaky test was found. [Full evidence and model corrections](../Agent/results/exhaustive-api-inventory-20261201/workflows/stream-toarray-commons-lang-supplemental/manifest.json).


The exact `java.lang.Character.toString(char)` signature has one census site
in Oryx P04. Its argument is narrowed to `'A'`..`'Z'`; a fixed `char` has one
specified one-character string result, so no payload applies. The reached
`ALSSpeedIT` test passes plain on Java 8. Stock NonDex comparison is blocked
by a Scala 2.10/Spark initialization error in the Java 11 compatibility run;
Surefire reports one test error despite the plugin summary. This group has no
stock flakiness verdict. [Workflow](API-WORKFLOW-RUN.md#december-2-oryx-p04-charactertostringchar-census-group) ·
[manifest](../Agent/results/exhaustive-api-inventory-20261201/workflows/character-tostring-char-oryx-p04/manifest.json).


`java.math.BigDecimal.toPlainString()` has two S03 sites, a production JSON
number-format path and a test-side large-number path. The corrected local model
and JDK contract agree that the negative-scale rule is deterministic for a
fixed BigDecimal; no payload applies. Focused tests pass 13/13 plain and under
stock NonDex FULL clean plus three requested seeds. [Workflow](API-WORKFLOW-RUN.md#december-2-census-wide-bigdecimaltoplainstring-group) ·
[manifest](../Agent/results/exhaustive-api-inventory-20261201/workflows/bigdecimal-toplainstring-jackson-core-s03/manifest.json).


`java.math.BigDecimal.toEngineeringString()` has one S02 Gson test site. The
local model and JDK 11 contract agree the same-input mapping is deterministic;
the scale round-trip note does not give alternate strings. The reached class
passes 60/60 plain and stock NonDex FULL clean plus three seeds. [Workflow](API-WORKFLOW-RUN.md#december-2-census-wide-bigdecimaltoengineeringstring-group) ·
[manifest](../Agent/results/exhaustive-api-inventory-20261201/workflows/bigdecimal-toengineeringstring-gson-s02/manifest.json).


`java.math.BigDecimal.toBigInteger()` has four S03 sites. For fixed input,
discarding the fractional part produces one deterministic result; no payload
applies. The reached `NumberParsingTest` passes 34/34 plain and under stock
NonDex FULL clean plus three seeds. [Workflow](API-WORKFLOW-RUN.md#december-2-census-wide-bigdecimaltobiginteger-group) ·
[manifest](../Agent/results/exhaustive-api-inventory-20261201/workflows/bigdecimal-tobiginteger-jackson-core-s03/manifest.json).
