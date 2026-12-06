
## December 2: census-wide `BigDecimal.toString()` group

This closes census index 9934: all 19 sites across Jackson Core S03 (17),
EDN Java P09 (1), and Objectify P20 (1). The Java SE 11 contract gives each
fixed unscaled-value/scale pair one unique locale-independent string. The
local GPU model read the contract and project contexts and returned
`no_variation_found`; its raw request/response are archived. Manual review
confirmed the claim and traced the production/test call paths. No legal
perturbation exists, so payload generation/validation are not applicable.

S03's six focused classes pass 62/62 plain and stock FULL clean plus seeds
933178, 974622, and 1016066. P09's two BigDecimal round-trip methods pass 2/2
plain and all stock runs. A diagnostic run of the complete `PrinterTest`
class does fail its unrelated `testPrettyPrinting` HashSet-order assertion
under all three stock seeds; that behavior is separate from this API group.
P20's exact `testAddedConversion2` passes 1/1 plain and all stock runs. No
target flake was found. Exact `BigDecimal.toString()` is not an original-paper
entry or active stock selector. Full callsite accounting, model decision,
commands, revisions, and raw logs are in the [manual review](../Agent/results/exhaustive-api-inventory-20261201/workflows/bigdecimal-tostring-cross-cohort/MANUAL-REVIEW.md)
and [manifest](../Agent/results/exhaustive-api-inventory-20261201/workflows/bigdecimal-tostring-cross-cohort/manifest.json).

## December 2: Commons Lang P07 `String.toLowerCase()` sites
## December 2: Commons Lang P07 `String.toLowerCase()` sites

At P07 revision `fad946a1d79486c5118a596e8ac67ef7d5189070`, the compiler
inventory contains seven calls: one in `StringUtils.lowerCase(String)`, four
in `getJaroWinklerDistance`, one in `WordUtils.capitalizeFully`, and one in
the test-only `LowerCaseFormat.format`. Exact source lines and statements are
recorded in the workflow manifest. The Java 11 contract uses the default
locale; holding input and locale fixed yields no legal alternate. The local
model initially treated a locale change as a same-state alternate. I guided a
correction, answered its three questions from the exact tests, and it returned
`same_state_alternate=false` and `payload_required=false`. Payload generation
and validation are not applicable after that contract gate.

A count correction was also required: the first prompt incorrectly claimed
five calls in Jaro-Winkler; there are four at lines 7200, 7201, 7203, and 7204.
The model correction returned the right count but misattributed line 5714 to
Jaro-Winkler. Manual review of source and compiler inventory assigns line 5714
to `StringUtils.lowerCase(String)`. The verdict is unchanged.

| Stage | Default locale (`en`) | Turkish locale (`tr_TR`) |
| --- | ---: | ---: |
| Plain focused classes | 155/155 passed | 154 passed; `StringUtilsTest#testLowerCase` failed at line 230 |
| Stock NonDex executions | 8 runs, 155/155 each | 8 runs; same one test failed in all runs |

The eight stock executions per locale comprise two clean runs and six FULL
runs, with each seed (933178, 974622, 1016066) repeated twice by the plugin
configuration. Pinned `f1f407c` stock JARs were hash-verified. For `tr_TR`,
Surefire reports the expected `foo test thıng` versus `foo test thing` at the
same assertion in clean and seeded runs; NonDex's summary excludes it from
seeded failure attribution because the clean test already fails. This is a
locale-sensitive assertion, not a flaky test under stock NonDex. `WordUtilsTest`
and `ExtendedMessageFormatTest` passed in both locales; the tested
Jaro-Winkler examples passed in both locales.

The historical offline Maven cache is read-only and lacked old Maven and
Surefire artifacts. I copied it to `/tmp/commons-lang-p07-m2-copy` and let
Maven Central populate only that temporary copy; the checked-in POM and source
files were unchanged. The legacy Surefire method-selector syntax failed in
the runner before test execution, so I ran the complete three caller classes.
There was no payload to validate and no patch requiring a plain recheck.

The initial/correction model requests, exact site list, stock and plain logs,
execution IDs, hashes, and manifest are under
`Agent/results/exhaustive-api-inventory-20261201/workflows/string-tolowercase-commons-lang-p07/`.
This closes P07 only. The unique `String.toLowerCase()` census group now has
23/54 sites traced, with 31 remaining.

## December 2: geoserver-manager P12 `String.toLowerCase()` sites

At P12 revision `a4268dda604fd34f331466845ebde3a989407bc4`, the compiler
inventory finds nine calls in `GeoServerRESTPublisher.java`. The no-argument
JDK method uses the process default locale. With locale and enum name fixed,
no legal alternate is identified; payload generation and validation are not
applicable.

The local model first identified the wrong Turkish-sensitive enum names. I
corrected it with the exact values: `SPATIALITE`, `IMAGEMOSAIC`, and
`WORLDIMAGE` contain uppercase `I`; `FILE`, `URL`, and `EXTERNAL` do not. The
model then retained the fixed-context contract verdict. A direct probe of the
actual P12 enum methods produced `spatialite`, `imagemosaic`, and `worldimage`
under English locale and `spatıalıte`, `ımagemosaıc`, and
`worldımage` under Turkish locale. This is locale portability behavior,
not a same-state perturbation.

The focused publisher test classes report 14 passing tests plain and under
stock NonDex's clean run and FULL seeds 933178, 974622, and 1016066. However,
`GeoserverRESTTest` defaults `gsmgr_resttest` to false. These test methods
return before calling the publisher code, while JUnit counts them as passed.
The stock comparison therefore does not exercise the nine sites and cannot
establish a project flakiness result. A live compatible GeoServer or an
existing request-level fixture is needed to close that reachability gap. No
claim of “not flaky” is made.

P12's original offline build cache was read-only and lacked Maven dependencies;
a writable copy at `/tmp/commons-lang-p07-m2-copy` was used, and Java 1.8
compiler properties were supplied for the JDK 11 run. Project sources and POM
were unchanged. The first offline stock attempt lacked Surefire 3.2.5; the
Maven Central retry completed the clean and three seeded test runs.

The two local-model requests and correction, nine inventory rows, enum locale
probe, plain/stock receipts, source hashes and stock artifact hashes are in
`Agent/results/exhaustive-api-inventory-20261201/workflows/string-tolowercase-geoserver-manager-p12/`.
This leaves 22 of the 54 source sites in the unique API group to trace; P12's
project-test reachability also remains open.

## December 2: Caelum VRaptor P10 `String.toLowerCase()` sites

The seven compiler sites at P10 revision `443cf0ed1debd4fefe8b3279b814cf8db38df550`
are in `PathAnnotationRoutesParser`, `ResourceControllerInterceptor`,
`DefaultXMLConfiguration`, VRaptor `StringUtils`, and `DefaultPathResolver`.
Java SE 11 specifies that no-argument `String.toLowerCase()` uses the default
locale. Under identical input and locale no alternate result is documented;
locale changes are environment changes, so no NonDex payload is warranted.

The initial local-model response wrongly counted a locale change as
same-context variation and requested a payload. I directed a correction and
answered its follow-up with the route fixture names and separate-JVM locale
method. The next response fixed the verdict but incorrectly called
one-character String conversions locale-insensitive. A further guided
correction acknowledged the source distinction: `String.toLowerCase("I")`
remains locale-sensitive, while `Character.toLowerCase(char)` is
locale-independent. The model questions were answered from exact source: route
fixtures do not start with `I`, there is no locale override in the cited
methods, and `-Duser.language=tr -Duser.country=TR` can establish the separate
environment probe.

| Stage | Default locale (`en`) | Turkish locale (`tr_TR`) |
| --- | ---: | ---: |
| Plain focused classes | 36/36 passed | 36/36 passed |
| Stock NonDex | 36/36 clean; 36/36 on each FULL seed 933178, 974622, 1016066 | Not run; target cases do not exercise sensitive inputs |
| Direct project-method probe | `i`, `urli`, `i` | `ı`, `urlı`, `ı` |

The test classes are `PathAnnotationRoutesParserTest`,
`DefaultPathResolverTest`, and `DefaultXMLConfigurationTest`. Route/path tests
use controller names not beginning with uppercase I. The XML tests use
`CamelCaseValue` and `C`; no direct tests were found for `ResourceControllerInterceptor`
or VRaptor `StringUtils`. Thus these runs show no stock NonDex flakiness in
the tested inputs, but do not establish behavior for the sensitive site inputs.
The API contract gate has no legal same-context payload to validate.

The legacy POM targets Java 1.5, which JDK 11 cannot compile. A first attempt
with CLI compiler properties failed because the POM hardcodes the version; a
temporary copy of the P10 parent/module POMs raised it to 1.8. An unrelated
`ArrayAccessorTest.java` fails test compilation under modern javac due to an
ambiguous JMock overload, so the temporary POM excluded only that test source;
its SHA-256 was checked, and both temporary POMs were removed after each run.
The checked-in project sources and POMs remain unchanged.

The model requests/corrections, locale probe, plain and stock reports, exact
seven source rows and hashes are in
`Agent/results/exhaustive-api-inventory-20261201/workflows/string-tolowercase-vraptor-p10/`.
Together with P12, source sites reviewed now total 39/54; 15 remain.

## December 2: Handlebars P13 `String.toLowerCase()` sites

At P13 revision `83dd013af44b9300f92a261fc116c4436ad92d58`, five census sites
were traced: `HbsServer` normalizes `os.name`; `PrecompileHelper` lowercases
the enum-name list in its invalid-wrapper diagnostic; `StringHelpers.lower`
lowercases user values; `HbsErrorStrategy` lowercases parser token labels; and
the test-only Issue 289 helper lowercases its value. Java SE 11 documents the
no-argument method as using the default locale and recommends `Locale.ROOT`
for locale-independent strings. Manual analysis finds no legal alternate for
fixed input, default locale, runtime, and state. Locale and operating-system
changes are environment axes, so no same-context perturbation or payload is
warranted. The model reviewed the versioned contract, exact sites, and test
evidence. It asked whether parser display names can contain locale-sensitive
characters and whether the lower helper has non-ASCII tests. Manual source
tracing showed that most token labels are ASCII, but `HbsErrorStrategy` also
embeds configurable delimiters, which can contain uppercase `I`; the cited
helper test uses only ASCII. A further correction separated call execution
from output assertion. The final model response had no open questions and
retained `same_context_alternate=false` and `payload_required=false`.
The API is absent from Table I of the original NonDex paper (printed page 81)
and from the pinned stock support audit, so this group does not overlap the
original paper's enumerated methods.

Focused tests (`StringHelpersTest`, `Issue289`, `PrecompileHelperTest`,
`ParsingErrorTest`, and `HbsParserTest`) passed 74/74 plain and in stock NonDex's
clean run plus FULL seeds 933178, 974622, and 1016066. The same 74 tests passed
plain and stock under `tr_TR`. The stock plugin JAR was hash-verified against
the saved `f1f407c` artifact set. The tests assert the built-in lowercase
helper on ASCII text; Issue 289 asserts compilation output rather than the
helper's rendered result; valid wrapper tests do not take the invalid-wrapper
diagnostic branch; and no HbsServer test was found. `ParsingErrorTest` exercises
`HbsErrorStrategy`'s formatting and `displayNames()` path, but asserts the
exception type rather than the formatted token-label text.
Thus passing tests do not prove every site was reached or checked. No stock
NonDex flakiness was observed for this focused suite.

The JDK contract is documented in the [Java SE 11 String API](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/lang/String.html#toLowerCase()). The exact model prompts and corrections, focused logs, Surefire XML, source and
stock-tool hashes, and the A100 server log are in
`Agent/results/exhaustive-api-inventory-20261201/workflows/string-tolowercase-handlebars-p13/`.
This advances the unique group to 44/54 fully adjudicated sites, with ten
remaining. The preceding totals are historical checkpoints within this review.

## December 2: versly/wsdoc P21 `String.toLowerCase()` sites

At P21 revision `89480c5d2aa9375ab34505d0534d22b47f082a99`, two calls were
traced. `AnnotationProcessor.java:631` lowercases the first character of a
JavaBean getter to form a JSON property name; `getInnard()` therefore has an
environment-sensitive spelling under Turkish locale. The annotation-processor
tests process a fixture containing this getter but only assert that a
recursion marker is absent; they do not assert `innard` versus `ınnard`.
`RestDocAssembler.java:51` lowercases an input before testing the final
`.war` suffix. Locale-sensitive characters before the suffix do not alter
that predicate, and `.WAR` itself contains no Turkish-sensitive `I`. No test
invokes the `main` input-dispatch branch.

The local model asked whether the property spelling and WAR branch are tested.
I answered from `AbstractRestAnnotationProcessorTest` and corrected its first
follow-up, which called locale switching a same-context alternative. The final
review says `same_context_alternate=false` and `payload_required=false`; there
is no legal payload to validate. It also correctly separated the site-specific
environment risk from the fixed-locale contract decision.

The project needs Java 8 compiler settings on the available JDK 11. I built a
temporary copy with only the POM source/target changed from 1.6 to 1.8; the
pinned checkout stayed unchanged. The two TestNG classes ran 47 tests plain,
and a plain recheck also passed 47/47. Stock NonDex's clean control passed
47/47. FULL seed 933178 failed both `stabilitySettings` tests (45/47), 974622
passed 47/47, and 1016066 failed the same two tests (45/47). This confirms a
stock-revealed project flake, but source tracing attributes it to an unrelated
HashSet iteration: `AnnotationProcessor` builds the trait `HashSet`,
`RestDocumentation` serializes it through iteration, and tests assert the
order of `traits.get(0)`/`get(1)`. This HashSet behavior is described by the
original paper's Table I discussion of HashMap-backed sets and is covered by
the stock support audit. It is not caused by either `String.toLowerCase()`
site and is not a new finding.

The plain `tr_TR` run passed 39/47 and failed eight tests in downstream RAML
parsing with `ParamType.İNTEGER`/`ParamType.STRİNG` errors from
`org.raml.parser.utils.ConvertUtils`. These are environment/dependency
failures, not stock NonDex failures and not attributed to the target calls.
The stock Turkish run was omitted because its plain control already fails in
that dependency; the default-locale stock comparison is complete.

`String.toLowerCase()` is absent from original NonDex Table I (printed page
81) and [SUPPORTED-APIS.md](../NonDex.wiki/SUPPORTED-APIS.md). The exact model
questions and corrections, all run logs, TestNG/NonDex reports, source hashes,
and tool hashes are under
`Agent/results/exhaustive-api-inventory-20261201/workflows/string-tolowercase-wsdoc-p21/`.
The API group now has 46/54 sites fully adjudicated, with eight remaining.

## December 2: YAMLBeans P02 `String.toLowerCase()` sites

At P02 revision `2ccfbd9d57d21e821fcfa118c5ac197d5faab8df`, the two calls are
in `EventType.toString()` and `TokenType.toString()`. Both lowercase
`Enum.name()` and replace underscores with spaces. No legal same-context
alternate exists when enum name, default locale, runtime, and state are fixed.
The model initially proposed `Locale.ROOT` as an alternate; I guided it to
distinguish a recommended source change from a result permitted by the current
method contract. It confirmed no payload is required. The questions about
string assertions and Turkish locale setup were answered from the tests: there
are no exact enum-string assertions and no locale setup in the checked-in tests.

A direct JDK 11 probe gives `TokenType.DIRECTIVE.toString()` as `directive` in
the default locale and `dırectıve` in `tr_TR`; `EventType.DOCUMENT_START` is
`document start` in both. The 26-test suite passes plain and under stock
NonDex's clean run, and passes plain in both locales. These tests do not assert
the diagnostic strings.

The stock run fails only on FULL seed 933178: `GenericTest#testWrite` emits
the `stringMap` keys `b`, then `a`, while its fixture expects `a`, then `b`.
Seeds 974622 and 1016066 pass. `GenericTest` uses `HashMap`, and `YamlWriter`
iterates `Map.entrySet()`. This is a known HashMap iteration-order flake covered
by original NonDex Table I/stock support; it is not caused by either enum
`toString()` call and is not a new finding.

The project pins Java 1.5. In a temporary copy, I set the compiler level to
1.8 for the available JDK 11 and added an explicit `Object` cast to one
`println` expression that javac 11 found ambiguous. The checkout and test
source were unchanged; original and temporary hashes are saved. The API is
absent from original Table I (printed pp. 81–82) and the stock coverage audit.
Model requests/corrections, locale probe, test and NonDex reports, and hashes
are under
`Agent/results/exhaustive-api-inventory-20261201/workflows/string-tolowercase-yamlbeans-p02/`.
The group now has 48/54 sites fully adjudicated, with six remaining.



### December 2: JUnit P16 `String.toLowerCase()` site

The JUnit call formats `TimeUnit` in `TestTimedOutException`. I sent the exact
source, Java SE contract, and timeout assertions to the local `local-coder`
endpoint. Its first response correctly said no fixed-context alternative but
incorrectly requested a payload for changing locales. I guided it to separate
locale as an environment axis, answered its questions from the checked-in
tests, and corrected the Turkish spelling to `mıllıseconds`; the final guided
response concluded no payload is applicable. The call is not in original
NonDex Table I or the stock coverage audit.

On Java 8, all 948 JUnit tests passed in the default locale. With `tr_TR`, the
full suite reported five errors: four assertions on the timeout message and an
unrelated timing-sensitive assertion. Stock NonDex's English target tests pass
under all three standard FULL seeds. Its Turkish target test results repeat
the same three timeout-message assertions in `TimeoutTest` and two in
`FailOnTimeoutTest` on clean plus each seed; one additional timing failure can
occur. The complete stock suite has unrelated Java 11 compatibility and test
failures, so its aggregate goal exits nonzero; target reports are separately
recorded. Stock runs used a disposable JDK 11 copy, because the stock plugin
requires Java 11 while the untouched historical subject builds cleanly on
Java 8. The copy excludes the Java-8-only SecurityManager test support and
MaxStarter test, and adds JUnit 4.12 to let the old NonDex plugin identify a
JUnit provider. Source/POM hashes are preserved. No fixed-locale API payload
was generated or validated. Detailed evidence and model exchange:
`Agent/results/exhaustive-api-inventory-20261201/workflows/string-tolowercase-junit-p16/`.
The `String.toLowerCase()` group now has 49/54 adjudicated sites, with five
remaining.


### December 2: SLF4J P18 `String.toLowerCase()` site

The site is `LogTransformer.Builder.level(String)`, which receives the agent's
level option, lowercases it and accepts only `info`, `debug`, or `trace`. The
local model first mistook normalization of uppercase input for a legal alternate
result, then emitted an inconsistent boolean in its first guided revision. A
final consistency correction states that the contract allows no same-context
alternate and no payload. It also has no checked-in call-path test: all 16
`slf4j-ext` tests pass in both locales without invoking `Builder.level`. A
direct probe calls the exact builder method: after setting `debug`, input
`INFO` stores `info` in English and is rejected under `tr_TR`, retaining
`debug`. This is locale portability only.

Stock NonDex FULL seeds 933178, 974622 and 1016066 do not reach the target API.
Each seeded SLF4J extension run fails `EventLoggerTest#testEventLogger` on
its exact XML comparison because HashMap entries serialize in a different
order; clean is 16/16. This unrelated flake overlaps original Table I and stock
HashMap coverage. The stock run used a disposable P18 copy with only an AntRun
1.8 pin to support its legacy tasks configuration. Main subject files were not
changed. Receipts and response corrections are in
`Agent/results/exhaustive-api-inventory-20261201/workflows/string-tolowercase-slf4j-p18/`.
The `String.toLowerCase()` group now has 50/54 reviewed sites, with four
remaining.


### December 2: VisualEE P05 `String.toLowerCase()` site

`FileManager.searchFiles` lowercases filename strings before checking a suffix.
Manual caller review found only one active extension, `.java`; line 73 is a
commented legacy call. The suffix has no Turkish-sensitive uppercase `I`, and
there is no contract-permitted second result for a fixed input and locale. The
local model confirmed this after being given the exact active caller and test
source results. None of the 18 P05 test files calls `loadJavaFiles` or
`FileManager.searchFiles`; `JavaSourceContainerTest` only tests add/get. Plain
default and Turkish runs each pass 76 tests with one skipped. Stock clean and
three FULL seeds also pass 76 tests with one skipped, but the API site remains
unreached so this cannot establish site-level flakiness. The disposable build
copy pins the Maven plugin goal prefix required by modern plugin tooling. The
checkout remains unchanged. Receipts are under
`Agent/results/exhaustive-api-inventory-20261201/workflows/string-tolowercase-visualee-p05/`.
The `String.toLowerCase()` group now has 51/54 adjudicated sites, with three
remaining.


### December 2: Objectify P20 `String.toLowerCase()` site

`QueryImpl.translate` calls no-argument `String.toLowerCase()` to recognize the
`in` operator. The model first claimed uppercase `I` is invariant under
Turkish; manual guidance corrected this (`IN` becomes `ın`). Actual checked-in
tests pass lowercase `in` and reach the target. All 22 `QueryTests` pass under
plain default and `tr_TR` runs. Stock NonDex clean and FULL seeds 933178,
974622 and 1016066 each pass all 22. Uppercase `IN` is not in these tests, so
its locale portability risk remains untested. Locale differences are not a
same-context alternate and no payload is applicable. Raw reports and model
corrections are in
`Agent/results/exhaustive-api-inventory-20261201/workflows/string-tolowercase-objectify-p20/`.
The `String.toLowerCase()` group now has 52/54 adjudicated sites, with two
remaining.


### December 2: Jackson Core S03 `String.toLowerCase()` sites

The two calls are in `JUnit5TestBase.verifyException`, which lowercases an
exception message and each expected fragment to implement case-insensitive
substring matching. The local GPU model required guidance to keep environment
locale separate from contract permission and correct its Turkish-I mapping. No
same-context alternative is allowed, so payload generation/validation do not
apply. The full 1,401-test suite passes in the default locale (one skipped).
Under `tr_TR`, six tests fail across NonStandardParserFeaturesTest (two),
Base64CodecTest (one), AsyncNonStdNumberHandlingTest (two), and
Base64BinaryParsingTest (one): uppercase `Invalid`/`Illegal` diagnostics
lowercase to dotless-I forms and fail to match lowercase ASCII expected
fragments. The exact helper is reached. Stock default clean plus three FULL
seeds pass the full suite; stock Turkish clean plus three seeds repeat the same
six failures in the selected test classes. No failure is caused by stock
NonDex perturbation. The API is absent from the original paper's Table I and
stock support. Detailed prompts, reports and hashes are in
`Agent/results/exhaustive-api-inventory-20261201/workflows/string-tolowercase-jackson-core-s03/`.
This closes all 54 sites in the `String.toLowerCase()` group; the larger census
of 29,230 API groups remains incomplete.

### December 2: cross-cohort `java.util.Queue.poll()` group

The census contains nine syntactic sites across Oryx P04 and Commons Collections 4.4 S01. I directed the GPU-backed `local-coder` to evaluate fixed-state alternatives and project-specific receivers. It correctly recognized the `PriorityQueue` tied-minimum contract, but overgeneralized that freedom to every `Queue` wrapper and misstated some source/test paths. Manual source tracing corrected both: `Queue` implementations define their own ordering; only Oryx's `TopNConsumer` receiver is a `PriorityQueue`, while the Commons Collections queue fixtures use `LinkedList` or `CircularFifoQueue`. The wrappers delegate directly, and their fixtures preserve FIFO behavior.

The Java SE 11 `Queue` contract says every implementation specifies its ordering and `poll()` removes its head (or returns `null` when empty). `PriorityQueue` explicitly allows arbitrary choice among tied least elements. The standalone Java 11 payload already recorded in `priorityqueue-poll-oryx/` selects a different tied minimum while preserving membership, size, minimum ordering, continued heap operation, and empty behavior. That payload is not a NonDex extension. No generic perturbation is justified for Commons Collections' fixed FIFO receiver paths.

Commons Collections S01 was archived at exact revision `cab58b3a8093a2f6b84f12783a3fb358747310f7` into `/tmp` to isolate existing checkout evidence. Under Temurin 11.0.33+10, the five concrete queue suites (`CircularFifoQueueTest`, `PredicatedQueueTest`, `SynchronizedQueueTest`, `TransformedQueueTest`, `UnmodifiableQueueTest`) passed 203/203 plain and 203/203 under stock NonDex's clean control and FULL seeds 933178, 974622, and 1016066. The Oryx direct `TopNConsumerTest#testTopN` and randomized `ALSServingModelTest#testLSHEffect` results are in the linked Oryx receipt; both passed plain/candidate and stock clean/seeds. No target subject test flakiness was found.

This exact API group does not overlap original NonDex Table I. Stock NonDex's support audit covers `PriorityQueue` iterator and array/string paths but excludes `poll()`. Full model inputs/responses, manual corrections, commands/results, hashes, and the combined site manifest are in `../Agent/results/exhaustive-api-inventory-20261201/workflows/queue-poll-cross-cohort/manifest.json`.

### December 2: Jackson Core `java.util.Collection.stream()` group

The compiler census has three S03 sites at revision `a6f49caedcb398efe14c06c4e9abf6e672c412f5`: `GeneratorFiltering890Test.java:33`, `LocationOfError1180Test.java:161`, and `LocationOfError1173Test.java:256`. The local model initially treated all three as candidate order variation. Manual contract/source review, followed by two guided model corrections, narrowed legal variation to the first site. It streams a `Set<String>` produced by `Stream.of(...).collect(Collectors.toSet())`; Java SE 11 documents that collector as `UNORDERED`, and the `Set` abstraction has no general encounter-order guarantee. The other two sites stream fixed `Arrays.asList`-backed Lists; the List encounter order is preserved by these streams, so an order-changing payload would be illegal there.

For the Set-backed site, the validated standalone alternate uses the same members in reverse traversal order through a `Spliterator` that advertises `DISTINCT`, `SIZED`, and `SUBSIZED`, but not `ORDERED`. Its controls confirmed membership equality, changed order, the absent `ORDERED` characteristic, and unchanged List stream order. In a disposable copy of the exact Jackson Core revision, I passed this alternate Set to the unchanged `OrTokenFilter.create` logic. All three exact-output tests in `GeneratorFiltering890Test` passed; the OR-filter result does not depend on delegate order for these cases. The alternate is a test fixture, not a JDK or NonDex patch.

The unchanged `GeneratorFiltering890Test` passes 3/3 plain and under stock NonDex clean plus FULL seeds 933178, 974622, and 1016066. The alternate-receiver version also passes 3/3 plain and with stock NonDex clean plus all three seeds. A wider selected invocation of all three related test classes runs 75 tests but has 11 location-offset assertion failures in `LocationOfError1180Test` in plain control, stock clean, and every stock seed. They report byte/character/column offsets, arise from that parser test fixture's expectations, and are stable across clean/seed runs; the exact stream receiver is an ordered List. They are not attributed to this API group's order permission. `LocationOfError1173Test` passes 60/60 and the filtering class passes 3/3. The earlier full-suite Jackson evidence is retained with the `String.toLowerCase()` workflow.

The exact `Collection.stream()` method does not appear in original NonDex Table I. However, the paper's underlying unordered HashSet/HashMap iteration family is related and the paper says it does not count related APIs such as `HashSet.iterator()` separately. I therefore record this as a distinct stream traversal bypass, not an independent new nondeterminism family. The current stock support audit also records `HashSet` sequential stream/spliterator as a Java 11 bypass; stock NonDex did not perturb this target path. See [the detailed manifest and raw model/test evidence](../Agent/results/exhaustive-api-inventory-20261201/workflows/collection-stream-jackson-core-s03/manifest.json).

### December 2: cross-cohort `Throwable.printStackTrace()` group

The 29,230-group compiler census has 26 no-argument `Throwable.printStackTrace()` sites in P03, P07, P11, P12, P13, P16, P18, and S01. Exact project revisions and line contexts are frozen in the group receipt. The GPU-backed `local-coder` correctly identified implementation-dependent formatting and a whitespace-only alternate. I manually corrected its description of causes: Java SE 11 says an initialized cause's backtrace should generally be included, so the payload and controls preserve cause/suppressed output observed on this runtime without turning that qualified wording into a strict universal guarantee.

A standalone Temurin 11.0.33+10 patch changes only indentation prefixes on the no-argument overload. Its control probe confirms that the first line, frame entries, causes, suppressed exceptions, and common-frame elision content remain identical after normalizing the changed indentation. The PrintStream and PrintWriter overloads are unchanged. This validates a legal format-axis perturbation; it is not a NonDex integration and it does not establish that any project asserts on that format.

P03's exact `TestDateTimeComparator` class passes 41/41 plain, with the patch, and under stock NonDex clean plus FULL seeds 933178, 974622, and 1016066. The legacy POM was changed only in its disposable archive from Java 5 to Java 8 compiler source/target for JDK 11 compatibility. P07's `FastDateFormatTest` passes 15/15 plain and with the candidate patch; stock runs expose unrelated `FastDateParser.TimeZoneStrategy` NullPointerExceptions in three test methods on some seeds (clean and other seeds pass). Those runs exercise a diagnostic print path, but the failures arise before/independently of formatting assertions. A candidate-plus-stock run was attempted but is invalid evidence because NonDex's Surefire `--patch-module` replaces the candidate patch path; the fork then terminates, so no combined result is claimed.

The remaining project review is source- and reachability-qualified. P11 and P13 sites are example/server diagnostics without direct checked-in tests found. P12's REST tests are gated and return before the relevant server paths when `gsmgr_resttest=false`; the image-mosaic catch prints and then fails. P16's `MaxHistory` corruption branch has no checked-in direct test found; a nearby JUnit test calls a different PrintWriter overload. P18's `MessageFormatterTest` has a throwing-`toString()` case that reaches the exact method, but the legacy reactor cannot run under the available Maven: `maven-antrun-plugin` 3.1.0 rejects the old `<tasks>` syntax, and a skip-property retry does not bypass it. The P18 stock run consequently did not execute tests. S01's earlier queue suites pass but do not force the `BulkTest` reflection-construction error branches. No output-text assertions were found at the reviewed call sites.

The method is absent from original NonDex Table I and stock coverage; it does not overlap an original paper API case. The current result is therefore a contract-valid candidate with no discovered deterministic-output assertion, not evidence of a missed flaky subject test. The remaining per-site reachability gaps are retained rather than labeled “not flaky.” Full model requests, response, source contexts, candidate source/patch/probes, subject logs, manual decisions, and hashes are in [the manifest](../Agent/results/exhaustive-api-inventory-20261201/workflows/throwable-printstacktrace-cross-cohort/manifest.json). The overall 29,230-group census is still substantially incomplete.

### December 2: supplemental Commons Lang `Stream.toArray()` screen correction

A JDK documentation screen initially flagged `java.util.stream.Stream.toArray()` because it conflated the Object Stream method with the separate primitive-stream `toArray()` methods. Guided review corrected the overload/owner distinction. The two actual sites are in the later, separately pinned Commons Lang revision `d58c7ed8d4d3283ee5fbd01a866ce9a10ecf80a8` (`ExceptionUtilsTest#testStream_jdkNoCause` and `#testStream_nested`), not in the historical P07 checkout. `ExceptionUtils.stream(Throwable)` snapshots the cause chain into an `ArrayList` in input-then-cause order and returns that list's sequential ordered stream. Java SE 11 says ordered stream results conform to encounter order, and specifically illustrates that ordered `toArray()` retains element order. The two tests assert object identity at array positions 0 and 1. Manual answers to the model's questions confirm that adding `unordered()` would alter this caller's behavior and break those assertions; no legal same-state alternate exists for these exact receivers.

The full 76-test `ExceptionUtilsTest` passes plain and in the stock NonDex clean control plus FULL seeds 933178, 974622, and 1016066. The exact method is absent from original NonDex Table I. The current stock audit has separate `stream().toArray()` paths for unordered map-backed views, but those do not describe this ordered ArrayList stream. No payload was generated or validated because the contract gate rejects a perturbation for these callers. This is a screen false positive, not a new API finding. Original screen/correction responses, source hashes, exact commands, stock JAR hashes, and raw test logs are in [the receipt](../Agent/results/exhaustive-api-inventory-20261201/workflows/stream-toarray-commons-lang-supplemental/manifest.json). The source revision is a later Commons Lang checkout already used by the exploratory supplemental search, not the original-paper P07 revision.

#### Census-wide completion for `Stream.toArray()`

### December 2: census-wide `Collectors.toList()` group

The compiler census has exactly three `java.util.stream.Collectors.toList()`
sites: two in AssertJ P14 (`AbstractIterableAssert.java:1017` and `:1453`) and
one in Jackson Core S03 (`GeneratorFiltering890Test.java:33`). I ran the
contract prompt through the local `local-coder` endpoint and followed its
source questions with a guided correction. The first answer incorrectly
treated encounter order as an environment axis and overclaimed overlap with
original NonDex. The correction distinguished the Set and List paths, but
contradicted itself about P14; I resolved that by tracing the pinned tests.

P14's two reached tests initialize `employees` with AssertJ's `newArrayList`,
so `actual.spliterator()` is ordered. The extraction and filtering pipelines
preserve that encounter order. The fact that `containsOnly` ignores order does
not make a reorder legal at an ordered stream. No order payload applies to
these two site executions.

S03's `jsonPointers` is a `Set<String>` constructed with
`Stream.of(...).collect(Collectors.toSet())`. `Stream.of` is sequential unless
made parallel; `toSet()` is `UNORDERED`, and this fixture's resulting HashSet
has an unordered spliterator. A reverse-order traversal of the same elements
can therefore reach the exact `Collectors.toList()` call in another permitted
order. A standalone Java 11 control collected the original and reverse
traversals through the unchanged `Collectors.toList()`, confirmed equal
membership and multiplicity, confirmed the alternate spliterator lacks
`ORDERED`, and confirmed an ordered `Stream.of` control retains its order. It
is a validated witness, not a NonDex or JDK integration.

The AssertJ focused tests (`IterableAssert_extracting_Test` and
`IterableAssert_filteredOn_predicate_Test`) pass 19/19 plain and under stock
NonDex clean plus FULL seeds 933178, 974622, and 1016066. Jackson Core's exact
`GeneratorFiltering890Test` passes 3/3 plain and stock clean plus those three
FULL seeds. No target failure was found. This does not establish the absence
of order assumptions in every dynamic invocation of the broader AssertJ API.

Exact `Collectors.toList()` is absent from original NonDex Table I and the
active stock support audit. The unordered HashSet traversal is a related
collection-iteration family, but stock NonDex does not directly perturb this
Collector factory. The full census record, two GPU model responses, manual
correction, payload control, source/run hashes, and limits are in
[`collectors-tolist-cross-cohort/manifest.json`](../Agent/results/exhaustive-api-inventory-20261201/workflows/collectors-tolist-cross-cohort/manifest.json).
This closes only this API group; the 29,230-group objective remains
incomplete.

### December 2: census-wide `Collectors.toSet()` group

The census has three exact `java.util.stream.Collectors.toSet()` sites in
Jackson Core S03's `GeneratorFiltering890Test` (lines 80, 103, and 126). The
first collects one pointer; the other two collect two distinct pointers. The
Java SE 11 contract requires collecting into a Set, but makes no promise about
its concrete type and explicitly marks this collector `UNORDERED`. For fixed
inputs, another conforming Set implementation may expose a different iteration
order while retaining every unique member. The single-element site cannot
show an order change.

The local GPU model identified legal type/order variation but initially
asserted that the exact-output tests were independent without sufficient
evidence. Its guided correction used illustrative values rather than the
source literals and gave a faulty paper-overlap rationale. I manually checked
the exact call chain: each Set is consumed by `OrTokenFilter.create`, whose
delegates produce the test's JSON output. A model-generated LinkedHashSet
collector payload passed 19 NonDex registry controls, preserving members and
Set semantics. It remains a disabled candidate and is not active stock NonDex
support.

`GeneratorFiltering890Test` passes 3/3 plain, stock clean plus FULL seeds
933178, 974622, and 1016066, candidate-only clean plus those seeds, and
candidate-plus-stock clean plus those seeds. No target failure appeared for
these three inputs. This is limited evidence for the fixed tests, not all Set
consumers. Exact `Collectors.toSet()` is absent from original Table I and the
stock API hooks; HashSet iteration is a related family. See the [group
manifest](../Agent/results/exhaustive-api-inventory-20261201/workflows/collectors-toset-cross-cohort/manifest.json)
and [manual review](../Agent/results/exhaustive-api-inventory-20261201/workflows/collectors-toset-cross-cohort/MANUAL-REVIEW.md).
This closes only this census group.

### December 2: P04 `Math.round(float)` census group

The two P04 sites are `RDFPMMLUtils.java:194` (categorical score-distribution
counts) and `:199` (numeric terminal-node counts). `RDFPMMLUtilsTest` reaches
the first from `testReadClassification` and the second from `testReadRegression`;
both pinned fixtures round `1.0f`. They do not cover ties or range edges, but
those missing examples do not permit a second result for the same float. Java
SE 11 specifies the closest integer, ties toward positive infinity, and
explicit NaN/infinity/range results. Changed PMML counts are changed inputs.
The local model asked for the fixture values, then accepted the source-backed
answer. No legal payload applies.

The plain `RDFPMMLUtilsTest` passes 5/5 on Java 8 in the exact P04 checkout.
Oryx's historical POM cannot compile on Java 11 as-is because JAXB was in the
JDK 8 runtime and was removed from JDK 11. I used an archive of the exact P04
revision in `/tmp`, added only JAXB API/runtime dependencies to that disposable
copy, and confirmed the plain class passes 5/5 there. Stock NonDex FULL runs
initiated with 933178, 974622, and 1016066 also pass all five tests. This exact
method is absent from original Table I and stock support; no target flake was
observed. The checkout and POM were not modified. See the [manual
review](../Agent/results/exhaustive-api-inventory-20261201/workflows/math-round-float-oryx-p04/MANUAL-REVIEW.md),
[compatibility patch](../Agent/results/exhaustive-api-inventory-20261201/workflows/math-round-float-oryx-p04/jdk11-compatibility.patch),
and [evidence manifest](../Agent/results/exhaustive-api-inventory-20261201/workflows/math-round-float-oryx-p04/manifest.json).
This closes only these two census sites.

### December 2: census-wide `Stream.collect(Collector)` group

This resolved-signature group has six sites: two P14 AssertJ reductions with
`Collectors.toList()` and four S03 Jackson reductions (one `toList`, three
`toSet`). `Stream.collect` performs reduction using its supplied Collector;
order permission therefore depends on both source characteristics and
collector characteristics. The two P14 test paths have ordered ArrayList
sources. Their `containsOnly` assertions do not require order, but the ordered
stream reduction still preserves encounter order. S03 line 33 collects a List
from an unordered HashSet stream; lines 80/103/126 use the explicitly
`UNORDERED` `toSet()` collector over ordered `Stream.of` sources. The Set
members must remain unique; a one-member input cannot vary in order.

No extra payload targets `Stream.collect` independently of its Collector.
The legal changes have already been validated through the distinct
`Collectors.toList()` and `Collectors.toSet()` groups: a reverse non-ORDERED
source passed through unchanged `toList()`, and the local-model-generated
LinkedHashSet `toSet()` payload passed 19 controls. These witnesses and their
limits remain in the linked per-factory receipts; they are not integrations
of `Stream.collect` support.

The P14 19-test focus and S03's three exact-output tests pass plain and stock
clean plus FULL seeds 933178, 974622, and 1016066. S03 also passes candidate
and candidate-plus-stock clean and seeded runs. No target flake was found in
these fixed invocations. `Stream.collect(Collector)` is not an exact original
Table I entry; the underlying HashSet traversal is a related family. See the
[six-site manifest](../Agent/results/exhaustive-api-inventory-20261201/workflows/stream-collect-cross-cohort/manifest.json)
and [manual review](../Agent/results/exhaustive-api-inventory-20261201/workflows/stream-collect-cross-cohort/MANUAL-REVIEW.md).
This closes only this census group.

A later cross-check against the authoritative full `cohort-census/apis.jsonl` established the actual 29,230-census membership for the exact `java.util.stream.Stream.toArray()` signature: one site, in AssertJ P14 (`AbstractObjectArrayAssert.java:1148`, revision `e8a696e8d08310b47e4444f92db0fc9d79e5f8cf`). The two Commons Lang calls above are from a later checkout of an already studied project and are supplementary, not part of the 29,230-site denominator. P14 statically imports `java.util.Arrays.stream`; `actual` is a `T[]`, so the receiver is ordered, then `filter` preserves encounter order. Thus no legal same-state reorder exists at the only census site.

The GPU model initially overstated the test's order assertion: `containsOnly(yoda, obiwan)` checks membership without requiring order. After I corrected it, the model gave one contradictory answer, so I supplied a final targeted correction grounded in the Java SE 11 ordered-stream example. Its final answer correctly rejects reordering. `ObjectArrayAssert_filteredOn_predicate_Test` passes 2/2 plain and under stock NonDex clean plus FULL seeds 933178, 974622, and 1016066. The matching-predicate test reaches the call; the null-predicate case returns before it. No output-order assertion is demonstrated, but no order perturbation is contract-legal for this receiver either. Payload generation and validation are therefore not applicable.

The disposable P14 archive required casts in two unrelated `assertThat` test fixtures to compile on JDK 11, and `-Djacoco.skip=true` because its JaCoCo 0.7.4 agent crashes on this JDK; the target source and target test were unchanged. Both initial build failures and the successful plain/stock logs are preserved in `p14-subject-runs/`. This exact Stream.toArray method is absent from original Table I; stock's map-backed stream paths do not describe the array-backed P14 call. Census membership, model correction history, source hashes, stock artifact hashes, and commands are in [the manifest](../Agent/results/exhaustive-api-inventory-20261201/workflows/stream-toarray-commons-lang-supplemental/manifest.json). The screen candidate is closed as a false positive for the concrete census receiver.


### December 2: Oryx P04 `Character.toString(char)` census group

The exact method has one census site (group index 9313) in
`ALSUtilsTest.java:52`; the expression narrows each input to `'A'` through
`'Z'`. For any fixed `char`, the API returns the one-character string
containing that character. The model initially mixed different inputs with
multiple outputs and incorrectly called the helper self-tested. Guided review
corrected the contract; source review found the helper is reached by fixture
generators and `ALSSpeedIT`, but not by `ALSUtilsTest`'s own test methods. No
same-input alternate or payload applies.

`ALSSpeedIT#testALSSpeed` passes 1/1 on Java 8 and reaches the helper. The
stock NonDex attempt on a Java 11 compatibility archive is blocked: clean and
seeded FULL runs error during Scala 2.10/Spark startup with
`ExceptionInInitializerError` before output assertions. Surefire reports one
test error; the plugin's “No Test Failed” summary is not a pass. There is no
stock flakiness verdict. The method is absent from original Table I and active
stock API selectors. See the [manual review](../Agent/results/exhaustive-api-inventory-20261201/workflows/character-tostring-char-oryx-p04/MANUAL-REVIEW.md)
and [manifest](../Agent/results/exhaustive-api-inventory-20261201/workflows/character-tostring-char-oryx-p04/manifest.json).


### December 2: census-wide `BigDecimal.toPlainString()` group

The census has two S03 sites at Jackson Core revision
`a6f49caedcb398efe14c06c4e9abf6e672c412f5`: the production call in
`GeneratorBase._asString` when `WRITE_BIGDECIMAL_AS_PLAIN` is set, and a
test-side call in `NumberParsingTest#biggerThanFloatHandling`. The JDK method
contract specifies the exact no-exponent representation for a fixed
unscaled-value/scale pair, including negative-scale trailing zeros and sign.
The screen confused results for different BigDecimal states with alternative
results for one fixed instance. The local model's guided same-state correction
returned no variation; manual review confirmed it. No payload applies.

The focused `GeneratorFeaturesTest` plus
`NumberParsingTest#biggerThanFloatHandling` pass 13/13 plain on Java 11. The
first test covers negative scale (`1E+2` becomes `100`) and string serialization;
the direct test-side site checks generated decimal text and parser round-trip.
Stock NonDex 2.2.5-SNAPSHOT FULL clean and seeded runs pass all 13 tests for
requested seeds 933178, 974622, and 1016066. No target failure appeared. Exact
method is absent from original Table I and active stock support. No legal
payload or extension was created. See the [manual review](../Agent/results/exhaustive-api-inventory-20261201/workflows/bigdecimal-toplainstring-jackson-core-s03/MANUAL-REVIEW.md)
and [manifest](../Agent/results/exhaustive-api-inventory-20261201/workflows/bigdecimal-toplainstring-jackson-core-s03/manifest.json).


### December 2: census-wide `BigDecimal.toEngineeringString()` group

Gson S02 has one census site (group index 9931) in
`DefaultTypeAdaptersTest.ClassWithBigDecimal.getExpectedJson()`. Its fixture
uses `new BigDecimal("-122.01e-21")` and supplies the expected engineering
notation JSON to deserialization. Java SE specifies the exponent adjustment
and zero-scale representation. Its round-trip note permits loss of the
unscaled-value/scale pair, not multiple output strings for one fixed value.
The local model read the exact method passage, returned `no_variation_found`,
and reported no outstanding questions; manual source review confirmed. No
legal payload applies.

The focused `DefaultTypeAdaptersTest` passes 60/60 plain on Temurin 17. Stock
NonDex FULL passes 60/60 in the clean run and seeds 933178, 974622, and
1016066. No target failure appeared. Exact method is absent from original
Table I and active stock support. See the [manual review](../Agent/results/exhaustive-api-inventory-20261201/workflows/bigdecimal-toengineeringstring-gson-s02/MANUAL-REVIEW.md)
and [manifest](../Agent/results/exhaustive-api-inventory-20261201/workflows/bigdecimal-toengineeringstring-gson-s02/manifest.json).


### December 2: census-wide `BigDecimal.toBigInteger()` group

Jackson Core S03 has four sites (group index 9930): one production parser
conversion and three test-side conversions in `NumberParsingTest`. Java SE
11 specifies that `toBigInteger()` discards fractional parts; precision loss
is deterministic for a fixed value and is not output nondeterminism. The local
model returned `no_variation_found` with no questions; it used a Markdown code
fence despite a JSON-only instruction, so I reviewed the content against the
exact method passage and source. No payload applies.

`NumberParsingTest` passes 34/34 plain and stock NonDex FULL clean plus seeds
933178, 974622, and 1016066. The class reaches production conversion and the
three direct test sites; no target failure appeared. Exact method is absent
from original Table I and stock support. The tests do not exhaust every
fractional input. See the [manual review](../Agent/results/exhaustive-api-inventory-20261201/workflows/bigdecimal-tobiginteger-jackson-core-s03/MANUAL-REVIEW.md)
and [manifest](../Agent/results/exhaustive-api-inventory-20261201/workflows/bigdecimal-tobiginteger-jackson-core-s03/manifest.json).
