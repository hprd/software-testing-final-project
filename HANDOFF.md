# Current status — December 12, 2026

The final report and evaluation snapshot are indexed by the [submission guide](report/SUBMISSION-GUIDE.md). Saved `report/REPORT-EVIDENCE.md` was generated December 10 at 03:57 UTC; it records 186 stock test identifiers at ten seeds and ten distinct targeted failing methods (nine excluding disputed Gson serialization). This is saved evidence, not a new experiment run. The older checkpoint notes below preserve earlier pending states and do not describe the final evaluation snapshot.

On December 12, the existing compact archive was compared byte-for-byte with its source files: all 63 files matched. Added a professor-facing submission guide, a supplemental raw-evidence ZIP, archive manifests/checksums, and `report/package_evaluation.py` for repeatable packaging. The guide states exact exclusions and maps tables to logs. Submit the report PDF and both ZIPs; both archives are small enough to track in Git. No experiments were rerun. The ZIP layout now places `Agent/` contents at the archive root (`results/...`); manifests retain original source paths. Next step: review the submission guide and deliver the packages to the professor.

The current workspace also has three untracked model-server logs in `search/jobs/`, totaling about 3.5 GB. These are preserved locally and excluded from the submission archives. Their existence does not establish current runner status. Complete campaign request/response receipts remain in `Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/`; the packages do not claim to include them all.

## Exhaustive review checkpoint — December 9, 2026

The December 10 03:23 UTC P14 wake verified 84 saved file hashes and imported
five explicit manual answers in isolated replay. The active answers for
canonical-file comparison, the missing-file URI fixture, and both charset
batches now cite the exact caller behavior. Original answers are archived.
The pinned inherited contract for `StringBuilder.append(int)` is available
for the next regular P14 screen. Six assessments and one truncated screen
await local-model replies. The model was unreachable from this session.
This wake started no runner and verified no flaky failure.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-10-p14-caller-campaign-blocker-wake-at-0323-utc).

The December 10 03:16 UTC P14 wake verified 99 saved file hashes and
imported ten existing manual answers in isolated replay. The assessment
prompt and reason retry now ask the model to check the actual inputs and
downstream assertion against the screening claim. The next P14 assessment
pass needs a fresh `File(String)` reply. The cached `Calendar.getTime()`
citation validates, and its conclusion about the formatted assertion still
needs targeted model reassessment. The local endpoint was unreachable and
remote runner status remains unverified. This wake started no campaign
runner and verified no flaky failure.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-10-p14-caller-campaign-blocker-wake-at-0316-utc).

The December 10 03:11 UTC P14 wake verified seven existing
`String.format` manual answers and imported them in isolated replay. The
caller-screen retry now locates uniquely matching fragments when a quote
departs from pinned source. Five rejected batches await fresh local-model
replies on the next regular P14 pass. Replay verified 95 original file
hashes. The loopback model was unreachable and external runner status
remains unverified. This wake started zero runners and produced zero
controlled subject runs or verified flaky failures.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-10-p14-caller-campaign-blocker-wake-at-0311-utc).

The December 10 03:06 UTC P14 wake replayed 12 rejected caller replies
against pinned AssertJ and Temurin 11.0.33+10. The retry identifies repeated
full quotes, and P14 now supplies two inherited StringBuilder method
contracts. Offline replay verified 52 original file hashes. The next regular
P14 pass needs fresh local-model replies for all 12 batches. The model was
unreachable from this session, and remote runner status could not be verified.
This wake recorded zero controlled subject runs or verified flaky failures.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-10-p14-caller-campaign-blocker-wake-at-0306-utc).

The December 10 03:01 UTC P14 wake verified 12 rejected caller replies
against pinned AssertJ source and Temurin 11.0.33+10. The retry now flags
where a quote first diverges from source and asks the model to check for test
doubles and cite visible downstream uses. Offline replay preserved 52 hashes
and kept all original replies behind the caller-assumption gate. The next
regular P14 pass needs 12 fresh local-model replies. The shared S01 log
advanced during triage. This wake started zero runners and produced zero
controlled subject runs or verified flaky failures.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-10-p14-caller-campaign-blocker-wake-at-0301-utc).

The December 10 02:56 UTC P14 wake verified ten existing `String.format`
manual answers and replayed their import. Staged linked Temurin 11.0.33+10
Javadoc for `String.format` and `System.getProperty(String)`. The next
regular P14 pass needs fresh local-model screens for rejected
`System.getProperty(String)` and `DateFormat.parse(String)` anchors. The
shared S02 log advanced during triage. This wake started zero runners and
produced zero controlled subject runs or verified flaky failures.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-10-p14-caller-campaign-blocker-wake-at-0256-utc).

The December 10 02:51 UTC P14 wake verified nine existing manual answers,
replayed their import, and staged the pinned `Collections.singletonList`
method Javadoc. Three rejected caller quotes still need fresh local-model
screens on the next regular P14 pass. The S01 log advanced during triage.
This wake started zero runners and produced zero controlled subject runs
or verified flaky failures.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-10-p14-caller-campaign-blocker-wake-at-0251-utc).

The December 10 02:45 UTC P13–P14 wake staged two anonymous-constructor
resolutions covering 149 pinned sites and the P14 `Arrays.asList` method
Javadoc. Offline replay verified 64 original hashes and imported four
existing P14 manual answers. The next regular P13–P14 passes need fresh
screens for five flagged batches and a fresh `Pattern.compile(String)`
assessment. The historical HTTP 400 has no saved response body. The S01
log advanced during triage. This wake started zero runners and produced
zero controlled subject runs or verified flaky failures.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-10-p13p14-caller-campaign-blocker-wake-at-0245-utc).

The December 10 02:40 UTC P13 wake staged pinned method contracts for
`StringBuilder.append(Object)`, `StringBuilder.toString()`, and `Map.put`.
The original `File(String,String)` reply contained a focused manual question.
The current validator recovered it, and isolated replay imported its answer
and the existing `Collection.add(Object)` answer. Replay verified 22 pinned
caller excerpts and 64 original file hashes. The next regular P13 pass needs
seven replacement screens, two screens with the newly supplied method
documentation, and a fresh `Map.clear()` assessment if its candidate is
retained. The shared S01 log advanced. This wake started zero runners and
produced zero controlled subject runs or verified flaky failures.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-10-p13-caller-campaign-blocker-wake-at-0240-utc).

The December 10 02:35 UTC P12–P13 wake staged a P12 anonymous-constructor
inventory resolution and the pinned P13 `Arrays.asList` method contract.
Recovered the P13 `Map.entrySet()` escalation from the original model
reply and saved the set-equality disposition. Offline replay verified 74
original hashes, imported six manual answers, and confirmed that five
batches still need fresh local-model screens on the next regular pass.
This wake started zero runners and produced zero controlled subject runs
or verified flaky failures.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-10-p12p13-caller-campaign-blocker-wake-at-0235-utc).

The December 10 02:30 UTC P10–P12 wake staged three anonymous-constructor
inventory resolutions and two pinned P11 method contracts. Offline replay
verified 56 original hashes and imported both existing manual answers.
The next regular passes can consume those inputs and need seven fresh
P11–P12 screens with valid caller quotes. This wake started zero runners
and produced zero controlled subject runs or verified flaky failures.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-10-p10p12-caller-campaign-blocker-wake-at-0230-utc).

The December 10 02:25 UTC P10 wake staged revision- and site-digest-bound
resolutions for six anonymous constructor groups covering 78 pinned sites.
Offline replay verified 48 original file hashes and imported three saved
`ResourceBundle.getBundle(String)` manual answers. The next regular P10
pass can apply the inventory resolutions and needs two fresh screens and one
fresh assessment for these events. S03 continued during triage. This wake
added zero controlled subject runs or verified flaky failures.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-10-p10-caller-campaign-blocker-wake-at-0225-utc).

The December 10 02:20 UTC P10 wake staged five pinned method contracts
and verified all four explicit manual review answers. Offline replay
preserved 72 receipt and aggregate hashes. The existing retry sends
the `Locale.toString()` assessment with a smaller evidence payload.
The next P10 pass still needs seven fresh screens and one fresh
assessment. The S03 runner continued, and this wake produced zero
controlled subject runs or verified flaky failures.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-10-p10-caller-campaign-blocker-wake-at-0220-utc).

The December 10 02:15 UTC P10 wake added pinned line hints for rejected
caller quotes and verified that the original eight replies still fail the
source gate. It recovered the `PrintWriter.append(CharSequence)` manual
escalation, saved its answer, and checked the existing `Class.getResource`
answer. The next regular P10 pass can import the answers and request eight
fresh screens and two fresh assessments. The S03 log advanced during
triage. This wake added zero controlled subject runs or verified flaky
failures.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-10-p10-caller-campaign-blocker-wake-at-0215-utc).

The December 10 02:09 UTC wake recovered the P10 `String.getBytes()`
assessment from its saved manual question, recorded the charset answer, and
verified the existing calendar-format answer against the pinned sources.
Isolated JDK probes exercised both environment dependencies. Ten rejected
caller quotes still need fresh local-model screens. The next regular P10
pass can retry those batches and import the recovered assessment. The S02
log advanced during the wake, which added zero controlled subject runs or
verified flaky failures.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-10-p10-caller-campaign-blocker-wake-at-0209-utc).

The December 10 02:04 UTC wake verified eight saved VRaptor answers and
replayed three rejected caller quotes plus one assessment missing a reason.
Staged the pinned `Collections.singletonList` and `singletonMap` method
Javadoc for P10. The regular P10 pass still needs three screens and one
assessment for these receipts. The S02 log advanced and this wake produced
no controlled subject runs.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-10-p10-caller-campaign-blocker-wake-at-0204-utc).

The December 10 01:59 UTC wake verified seven VRaptor manual answers and
three rejected caller quotes against pinned source. It staged exact
`Arrays.asList` and `Set.toArray` Javadoc for P10 and resolved 11
anonymous constructor sites for P09. Offline replay confirmed that the
current `URI.toString()` assessment retry sends a smaller request and
preserves the diagnostic on HTTP 400. The historical HTTP 400 cause is
unknown. The next P09–P10 pass needs one assessment and three fresh caller
screens. The existing S02 runner advanced, and this wake produced no
controlled subject runs.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-10-p09p10-caller-campaign-blocker-wake-at-0159-utc).

The December 10 01:54 UTC P08–P09 wake verified seven saved manual
answers and a newer Reader model assessment. It staged a pinned resolution
for six anonymous constructor sites and added P09's inherited
`StringBuilder.toString()` Javadoc. The monitor now rechecks queued
blockers before dispatch. Three model replies remain pending on the next
P08–P09 pass. The existing runner advanced into S02. This wake produced
no controlled subject runs.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-10-p08p09-caller-campaign-blocker-wake-at-0154-utc).

The December 10 01:49 UTC P08 wake verified two saved manual answers and
recovered one Scanner manual escalation from its saved model reply.
Added pinned inherited Javadoc for three StringBuilder methods and verified
that the campaign index loads it. Eight rejected caller quotes and
`append(int)` await fresh screens on the regular P08 pass, which will also
refresh the aggregate from the recovered Scanner assessment. Standalone
JDK probes exercised the Scanner and date questions. This wake produced
no controlled subject runs.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-10-p08-caller-campaign-blocker-wake-at-0149-utc).

The December 10 01:44 UTC P08 wake verified six existing manual answers and
replayed five rejected caller quotes. Added pinned inherited Javadoc for
`StringBuilder.append(boolean)` and verified that the next P08 pass will
rescreen the old candidate with that input. The five quote retries also
await fresh local-model replies. The active campaign logs advanced during
triage. This wake produced no controlled subject runs.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-10-p08-caller-campaign-blocker-wake-at-0144-utc).

The 22:33 UTC P08 wake verified seven saved manual answers and replayed three
caller quote errors and two assessment citation errors. The monitor now checks
for a matching pinned manual answer before queuing an assessment wake. Citation
retry feedback now covers source punctuation and downstream dependencies.
Offline checks preserved 86 input and receipt hashes. The existing runner
continued in P14. The next P08 pass still needs fresh model replies for the
five validation errors. The standalone locale probe produced no subject test
outcome. [Wake triage](PROGRESS_ALL_PROJECTS.md#december-9-p08-caller-campaign-blocker-wake-at-2233-utc).

The 22:28 UTC blocker wake staged four digest-bound P07 anonymous constructor
resolutions covering 64 sites and added exact P08 method contracts for
`singletonList` and `asList`. It recovered one explicit executor-policy
question and verified four existing P08 answers. Offline replay verified 53
original receipt hashes and confirmed that future assessment HTTP errors retain
the server diagnostic. The running campaign advanced through P14. The next
regular P07 and P08 passes can consume the new inputs and retry the outstanding
model requests. This wake recorded no controlled test outcomes.
[Blocker triage](PROGRESS_ALL_PROJECTS.md#december-9-caller-campaign-blocker-wake-at-2228-utc).

The 22:23 UTC P07 blocker wake added pinned `Map.put` method documentation,
reduced assessment prompts with duplicate class Javadoc, and recovered the
explicit `isShutdown` question and answer. Offline replay verified 67
original evidence hashes, five quote retry paths, one documentation rescreen,
three assessment paths, and the three manual handoffs. The existing runner
continued through P14. On the next P07 pass, six screens and three assessments
need fresh local-model replies. This wake produced no controlled test results.
[Blocker triage](PROGRESS_ALL_PROJECTS.md#december-9-caller-campaign-blocker-wake-at-2223-utc).

The 22:17 UTC P07 blocker wake verified eight quote retries, staged three
exact JDK method contracts, recovered the Locale constructor question and
verified two existing review answers. Offline replay verified 61 original
evidence hashes and loaded all three manual answers. The next regular P07
pass can use the supplemental contracts and retry the eight rejected screens
and the incomplete List.remove assessment. The active run advanced through
P14 during triage. This wake produced no new subject test outcomes.
[Blocker triage](PROGRESS_ALL_PROJECTS.md#december-9-caller-campaign-blocker-wake-at-2217-utc).

The 22:12 UTC P07 blocker wake staged two exact generic method contracts,
recovered and answered the saved MessageFormat applyPattern question, and
verified two existing manual answers. Offline replay checked 65 original
evidence hashes and verified six screening retry paths and three
assessment reason retries. The next normal P07 pass needs six fresh
screen replies and three assessments. The runner advanced in P14 during
triage. This wake produced no new subject test outcomes.
[Blocker triage](PROGRESS_ALL_PROJECTS.md#december-9-caller-campaign-blocker-wake-at-2212-utc).

The 22:07 UTC P07 blocker wake verified nine exact-quote retry paths and
one assessment reason retry with offline stand-ins. The validator now
preserves an explicit manual question from an otherwise incomplete reply.
The Array question was recovered and answered, and the Proxy answer was
corrected to account for both factory calls. The next normal P07 pass
needs nine fresh screen replies and one BigInteger assessment reply.
The campaign continued through P14 during triage. This wake produced no
new subject test outcomes.
[Blocker triage](PROGRESS_ALL_PROJECTS.md#december-9-caller-campaign-blocker-wake-at-2207-utc).

The 22:02 UTC blocker wake replayed 12 pending P07 screening errors against
the pinned caller source. The next P07 pass will use a shorter exact-quote
instruction on retries and inherited JDK method documentation for three
string buffer and builder overrides. Offline checks verified 49 original
evidence hashes and exercised all 12 retry routes with stand-in replies.
The running campaign was in P14. All 12 responses still need a fresh local
model pass, and this triage produced no controlled test outcomes.
[Blocker triage](PROGRESS_ALL_PROJECTS.md#december-9-caller-campaign-blocker-wake-at-2202-utc).

The manual-review sweep answered 112 marked requests across P07–P14. Each
answer is saved as a question-matched `manual-review.json` beside its original
assessment, with pinned caller and JDK source hashes. An offline replay loaded
148 matching receipts, including earlier answers, with no unanswered requests
in that snapshot. The running campaign can add requests afterward.
[Review results](PROGRESS_ALL_PROJECTS.md#manual-review-queue-sweep).


The 20,706-row inventory has **143 recorded source/contract dispositions**.
P01 ReflectASM reached 120/120 and P02 YamlBeans reached 10/115 before the
campaign rules changed. The 20,563 other rows lack a recorded review disposition.
Fresh stock NonDex runs reproduced the ReflectASM field ordering failure in two
distinct tests and the previously documented YamlBeans HashMap ordering
failure in one distinct test. A separate HotSpot explicit-GC flag comparison
reproduced the historical ReflectASM GC dependency.
[Progress](PROGRESS_ALL_PROJECTS.md) ·
[ReflectASM](search/manual-review-20261208/P01-REVIEW.md) ·
[YamlBeans](search/manual-review-20261208/P02-REVIEW.md).

The inventory run resumed from 86 saved P02 decisions and completed screening
all 105 pending selectors. P02 assessment receipts are saved, including four
response-validation errors. The compact workflow is now screening P03 and
will continue through S03. Ownerless groups remain pending inventory resolution. The 143 recorded checklist dispositions
are unchanged. The compact prompt used 630 input tokens versus 1,260 in a
fixed YamlBeans comparison and retained a source-anchored candidate.
With `--execute-experiments`, local-model screening and implementation
assessment now route evidence-backed proposals to registered NonDex controls.
The routes cover the YamlBeans HashMap comparison and two pinned Hashtable
subjects. They preserve questions for proposals that lack a fixture.

An isolated live YamlBeans validation exercised the full handoff. The local
model cited the test assertion and the HashMap ordering clause. Stock NonDex
activated in all three forks and reproduced the known test failure in two.
Plain and shuffling-disabled controls passed. The existing Hashtable registry
entry activated in the Commons Collections validation and all four tests
passed per fork. The fresh Hashtable model-generation trial stopped at the
contract-coverage gate before emitting a payload. Six fixture-backed generator
tests passed. A resumed campaign can use the audited entry by default.
[Workflow and controls](Agent/WORKFLOW.md#campaign-screening-and-manual-escalation) ·
[Stock validation receipt](Agent/results/campaign-assess-validation-9qkz3_gf/P02.assessments.json) ·
[Registry validation receipt](Agent/results/campaign-registry-validation-rNahrP/subject/result.json) ·
[Fresh generation trial](Agent/results/campaign-nondex-validation-dFvkDx/pipeline/result.json).

A live receipt monitor updates the marked section of PROGRESS_ALL_PROJECTS.md
as the compact campaign advances. It reports runner and model health, screened
and deferred selectors, assessment errors, and experiment receipt counts.
Verified failure attribution stays in the project receipts.

The 21:56 UTC blocker wake checked 12 P07 receipts while the existing runner
advanced through P14. One assessment error has a newer saved model decision.
The explicit Character constructor escalation has a verified manual
handoff. The pinned reflection path has one eligible instance field.
Offline replay verified 68 caller excerpts and exercised screen and
assessment repairs. The next regular P07 pass can retry six rejected
anchors, one truncated screen, and three assessment errors. This wake
added no live model decisions or controlled subject outcomes.
[Blocker triage](PROGRESS_ALL_PROJECTS.md#december-9-caller-campaign-blocker-wake-at-2156-utc).

The 21:51 UTC blocker wake checked 12 P07 receipts while the existing runner
continued through P14. Seven rejected anchors and one truncated screen remain
pending. Screening retries now retain both corrections after successive
anchor and length errors. The `Reader.mark(int)` assessment still needs a
valid local-model reply. Two assessment errors have newer model decisions.
The one validated manual escalation has a pinned-source answer for the
MutablePair serialization test, which depends on restored component values.
Offline replay checked the retries and the manual handoff. The next normal
P07 pass can pick up the pending screens and assessment. No controlled
subject outcomes were added.
[Blocker triage](PROGRESS_ALL_PROJECTS.md#december-9-caller-campaign-blocker-wake-at-2151-utc).

The 21:46 UTC blocker wake covered 12 P07 receipts while the existing
campaign continued through P14. Three explicit manual answers are saved
beside the model assessments. Offline replay verified provenance and tested
the focused screening retries and a new bounded reply repair for a missing
assessment reason. On the next normal P07 pass, retry five rejected anchors
and one truncated screen, and reassess the pending DateFormatSymbols
candidate. Two wake errors already have current model decisions. Standalone
Temurin probes clarified locale configuration and prefix parsing. This
wake recorded no controlled subject outcome.
[Blocker triage](PROGRESS_ALL_PROJECTS.md#december-9-caller-campaign-blocker-wake-at-2146-utc).

The 20:30 UTC blocker wake covered 12 P03/P04 incidents while the existing
runner continued into P12. Offline preflight verified pinned caller excerpts,
recovered the exact JDK 11 overloads for `Arrays.asList` and
`System.setSecurityManager`, and exercised receipt-preserving retries with
stand-in responses. Seven manual answers are saved alongside their model
receipts. On the next normal resume that visits P03 and P04, retry the
`Calendar.getTime()` assessment and the deferred `Arrays.asList` screen.
`Map.keySet()` still needs a source-anchored, order-sensitive downstream
dependency from the model. This wake added no controlled test outcomes.
[Blocker triage](PROGRESS_ALL_PROJECTS.md#december-9-caller-campaign-blocker-wake-at-2030-utc).

The 20:37 UTC P04 blocker wake found four deferred anchor errors and two
already superseded screen errors. The normal resume now includes exact-quote
retry feedback, and the P04 input includes the referenced JDK 11 temporary-file
overload. Offline checks verified the 12 pinned excerpts and exercised four
retry requests with stand-ins. Six explicit manual answers are saved beside
their assessments. A normal resume through P04 can retry the four deferred
batches. No controlled subject tests ran in this wake.
[Blocker triage](PROGRESS_ALL_PROJECTS.md#december-9-caller-campaign-blocker-wake-at-2037-utc).

The 20:42 UTC wake covered 12 P02/P04 receipts while the active campaign
continued through P13. Six explicit YamlBeans questions have pinned-source
answers saved alongside their assessments. The collector recovered the exact
`List.add(E)` Javadoc, and offline checks exercised the citation retry with
stand-in responses. The next normal P04 resume can revisit the deferred
anchors, the class-only List assessment, and the two rejected citations. No
new controlled subject outcome was recorded in this wake.
[Blocker triage](PROGRESS_ALL_PROJECTS.md#december-9-caller-campaign-blocker-wake-at-2042-utc).

The 20:48 UTC wake covered 12 P02/P04/P06 issues while the existing runner
continued into P14. The screen can now read the verified anonymous-class
resolutions for three P04 inventory groups. Four rejected source quotes
await fresh model replies. The next normal resume through P04 and P06 can
use the recovered `Set.add` and `Arrays.asList` contracts and the focused
anchor retry prompt. Two new manual answers and three retained answers are
available to assessment. Offline replay verified the inputs and preserved the
original receipts. No new controlled test outcomes were recorded.
[Blocker triage](PROGRESS_ALL_PROJECTS.md#december-9-caller-campaign-blocker-wake-at-2048-utc).

The 20:55 UTC wake covered 12 P06/P07 issues while the shared receipts showed
the existing campaign advancing in P14. The next normal resume through P06
and P07 can apply the anonymous-constructor resolution and use the recovered
P07 `Arrays.asList` contract and focused quote retry. Five batches still need
fresh model replies. Six explicit P07 manual answers were verified in offline
assessment replay. The original receipts were preserved, and this wake
recorded no new controlled subject outcomes.
[Blocker triage](PROGRESS_ALL_PROJECTS.md#december-9-caller-campaign-blocker-wake-at-2055-utc).

The 21:00 UTC wake covered 12 P07 receipts. Four rejected quotes and one
truncated reply await fresh local-model screening on the next normal pass
through P07. The length-limited batch now has a bounded retry. Six explicit
manual answers were verified through offline assessment replay. The existing
runner log kept advancing in P14 after the wake monitor crashed on a structured
diagnostic. The monitor's deduplication fix passed replay against an isolated
copy of its saved state. Resume the monitor in the campaign environment. No
new controlled subject outcomes were recorded.
[Blocker triage](PROGRESS_ALL_PROJECTS.md#december-9-caller-campaign-blocker-wake-at-2100-utc).

The December 9 P03 blocker wake exposed a caller-screen validation error on a
two-line assertion. The validator now checks contiguous pinned source lines
starting at the cited line. The saved local-model response passed offline replay
against the pinned Joda-Time blob. The live runner kept its checkpoint and is
still using the previously loaded code. On the next normal resume, retry the
deferred batch with the updated validator and applicable JUnit 3.8.2
documentation when available. The replay established an anchor match only.
[Blocker triage](PROGRESS_ALL_PROJECTS.md#december-9-p03-caller-screen-blocker).

The 16:42 UTC wake reported two more P03 batches on the same validator path.
Both saved anchors passed offline replay against pinned Joda-Time files.
The exact JUnit 3.8.2 Javadoc passages for these overloads are staged as
revision-scoped campaign input, and assessment now defers inputs with missing
contract text before source expansion. On the next normal resume, the local
model can rescreen the two deferred selectors with those passages. The live
runner continued advancing and the original receipts were preserved. No
controlled test result came from this wake.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-9-p03-caller-screen-wake-at-1642-utc).

The 16:47 UTC P03 wake reported an `Assert.fail()` quote whose first line
preceded the cited location. Offline replay confirmed the rejection. The prompt
now clarifies quote start lines and guarantees of the selected API. The exact
JUnit 3.8.2 `fail()` Javadoc and pinned caller excerpt passed offline request
preflight. The deferred batch awaits fresh local-model screening on the next
normal resume. The existing runner continued advancing.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-9-p03-caller-screen-wake-at-1647-utc).

The 17:03 UTC P03 wake reported the same multiline validator error for
`DateTime.minusDays(int)`. Offline replay matched the saved anchor to the
pinned caller and verified that the request already had the pinned method
Javadoc. On the next normal resume, the campaign retries the deferred batch
with the updated prompt and validator and reuses the successful sibling batch
if its pinned input matches. This wake produced no controlled test result.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-9-p03-caller-screen-wake-at-1703-utc).

The 17:08 UTC P03 wake reported two more multiline quote errors. Both saved
quotes matched the pinned caller source in offline replay, and both requests
already contained pinned method Javadoc. The caller screen now asks models to
quote the downstream use that demonstrates the specific dependency. Offline
retry preflight preserved both successful sibling batches. The deferred batches
await fresh local-model screening on the next normal resume.
[Wake triage](PROGRESS_ALL_PROJECTS.md#december-9-p03-caller-screen-wake-at-1708-utc).

The current review receipts reproduce three distinct stock NonDex test failures:
two ReflectASM FieldAccessTest methods and YamlBeans GenericTest.testWrite.
The separate HotSpot flag comparison reproduces the existing GC-sensitive
ReflectASM test. A focused manual pass resolved four P02 assessment errors and
the unsupported auto-anchor proposal without adding a failure.
[Escalation decisions](search/manual-review-20261208/P02-REVIEW.md#campaign-assessment-follow-up).

The census-wide `BigDecimal.toBigInteger()` group is complete for all four Jackson Core S03 sites: one production parser conversion and three test-side calls. The model correctly treated fractional-part loss as deterministic; its answer was fenced as Markdown and was manually checked against the JDK passage. No payload applies. `NumberParsingTest` passes 34/34 plain and stock NonDex FULL clean plus seeds 933178, 974622, and 1016066. See [workflow](search/API-WORKFLOW-RUN.md#december-2-census-wide-bigdecimaltobiginteger-group) and [manifest](Agent/results/exhaustive-api-inventory-20261201/workflows/bigdecimal-tobiginteger-jackson-core-s03/manifest.json). The census remains incomplete.

The census-wide `BigDecimal.toEngineeringString()` group is complete for its one Gson S02 test site. The local model read the matched JDK contract and determined the scale round-trip note does not permit multiple strings for one fixed value. No payload applies. `DefaultTypeAdaptersTest` passes 60/60 plain and stock NonDex FULL clean plus seeds 933178, 974622, and 1016066. See [workflow](search/API-WORKFLOW-RUN.md#december-2-census-wide-bigdecimaltoengineeringstring-group) and [manifest](Agent/results/exhaustive-api-inventory-20261201/workflows/bigdecimal-toengineeringstring-gson-s02/manifest.json). The 29,230-group goal remains incomplete.

The census-wide `BigDecimal.toPlainString()` group is now complete: two Jackson Core S03 sites, including one production serialization path and one test-side call. The model's candidate was corrected because negative-scale formatting is a deterministic rule for each value, not a same-input output choice. Focused tests pass 13/13 plain and stock NonDex FULL clean plus requested seeds 933178, 974622, and 1016066. No payload applies and no target flake appeared. See [workflow](search/API-WORKFLOW-RUN.md#december-2-census-wide-bigdecimaltoplainstring-group) and [manifest](Agent/results/exhaustive-api-inventory-20261201/workflows/bigdecimal-toplainstring-jackson-core-s03/manifest.json). The 29,230-group objective remains incomplete.

The Oryx P04 census group `Character.toString(char)` has one site. The local model initially confused different char inputs with different outputs; guided correction plus source review establish the fixed-char contract and no legal payload. `ALSSpeedIT` passes 1/1 plain on Java 8 and reaches the helper. Stock FULL comparison on Java 11 is blocked because Scala 2.10/Spark initialization errors before assertions; Surefire reports one error, so the plugin's “No Test Failed” phrase is disregarded. No stock flakiness verdict is available. See [workflow](search/API-WORKFLOW-RUN.md#december-2-oryx-p04-charactertostringchar-census-group) and [manifest](Agent/results/exhaustive-api-inventory-20261201/workflows/character-tostring-char-oryx-p04/manifest.json). The 29,230-group objective remains incomplete.

The P04 `Math.round(float)` group is now reviewed across both census sites in `RDFPMMLUtils`. The fixed test fixtures reach both with `1.0f`; the contract defines one result, so no payload applies. Plain Java 8 and a JAXB-adjusted disposable Java 11 copy pass `RDFPMMLUtilsTest` 5/5; stock NonDex FULL runs pass all five tests as well. The screen candidate was a documentation overcall, not nondeterminism. See [workflow](search/API-WORKFLOW-RUN.md#december-2-p04-mathroundfloat-census-group) and [manifest](Agent/results/exhaustive-api-inventory-20261201/workflows/math-round-float-oryx-p04/manifest.json). The overall census remains incomplete.

The full-census `java.util.stream.Stream.collect(Collector)` group is now traced across all six P14/S03 sites. Source and collector characteristics distinguish ordered List reductions from unordered Set reductions. No independent payload applies beyond those validated for `Collectors.toList()` and `toSet()`; P14 19/19 and S03 3/3 focused tests pass stock clean plus three FULL seeds, with S03 candidate compositions also passing. The model needed corrections on test order assertions. See [workflow](search/API-WORKFLOW-RUN.md#december-2-census-wide-streamcollectcollector-group) and [manifest](Agent/results/exhaustive-api-inventory-20261201/workflows/stream-collect-cross-cohort/manifest.json). The 29,230-group objective remains incomplete.

The full-census `java.util.stream.Collectors.toSet()` group is now traced across all three Jackson Core S03 sites. A local-model LinkedHashSet payload passed 19 controls and remains disabled; plain, stock clean/three FULL seeds, candidate-only, and candidate-plus-stock all pass the exact 3 tests. No target flake appeared, and the exact collector is distinct from the related HashSet-order family. See [workflow](search/API-WORKFLOW-RUN.md#december-2-census-wide-collectorstset-group) and [manifest](Agent/results/exhaustive-api-inventory-20261201/workflows/collectors-toset-cross-cohort/manifest.json). The 29,230-group objective remains incomplete.

The full-census `java.util.stream.Collectors.toList()` group is now traced across all three P14/S03 sites. P14's reached fixtures use ordered ArrayLists and admit no reorder; S03 collects from an unordered HashSet stream, and a same-members reverse traversal passed a direct collector control. Focused tests pass plain and stock clean plus three FULL seeds, with no target flake found. The local GPU model required manual source correction and still contradicted itself on P14; the final decision follows the pinned source and is saved with both model turns and hashes. Exact `Collectors.toList()` is not in original Table I or active stock support. See [workflow](search/API-WORKFLOW-RUN.md#december-2-census-wide-collectorstolist-group) and [manifest](Agent/results/exhaustive-api-inventory-20261201/workflows/collectors-tolist-cross-cohort/manifest.json). The 29,230-group objective remains incomplete.

The full-census `java.util.stream.Stream.toArray()` group is now traced to its sole P14 AssertJ site. `Arrays.stream(actual)` receives an array and preserves encounter order through `filter` and `toArray`, so no legal same-state reorder or payload applies. The model first misread the order-insensitive `containsOnly` test and then contradicted the ordered-stream contract; guided correction fixed both. The reached test passes 2/2 plain and stock clean plus three FULL seeds. Two later-revision Commons Lang sites remain separate cross-revision checks, not census sites. See [workflow](search/API-WORKFLOW-RUN.md#census-wide-completion-for-streamtoarray) and [manifest](Agent/results/exhaustive-api-inventory-20261201/workflows/stream-toarray-commons-lang-supplemental/manifest.json). The 29,230-group objective remains incomplete.

The supplemental Commons Lang `Stream.toArray()` screen proposal has been manually corrected. Two exact cause-chain calls use an ordered ArrayList stream, and their tests assert cause identity at positions 0 and 1. The full 76-test `ExceptionUtilsTest` passes plain and stock NonDex clean plus FULL seeds 933178, 974622, and 1016066. No legal payload applies to these receivers; this is a screen false positive, not a new finding. See [workflow](search/API-WORKFLOW-RUN.md#december-2-supplemental-commons-lang-streamtoarray-screen-correction) and [evidence](Agent/results/exhaustive-api-inventory-20261201/workflows/stream-toarray-commons-lang-supplemental/manifest.json). The 29,230-group objective remains incomplete.

The `Throwable.printStackTrace()` 26-site cross-cohort group is now contract-reviewed with the GPU local model, manually corrected against Java SE 11 wording, and has a validated standalone indentation-only payload. P03 passes 41 focused tests plain, patched, and stock-clean plus three FULL seeds. P07 passes 15 plain/patched tests; some stock seeds expose unrelated timezone-strategy NPEs. Several other project call paths remain untested or blocked by legacy build/server conditions, so no all-sites no-flake conclusion is claimed. The API is absent from original NonDex Table I and stock support, and no deterministic stack-text assertion was found. See [workflow](search/API-WORKFLOW-RUN.md#december-2-cross-cohort-throwableprintstacktrace-group) and [receipt](Agent/results/exhaustive-api-inventory-20261201/workflows/throwable-printstacktrace-cross-cohort/manifest.json). The 29,230-group objective remains substantially incomplete.

Jackson Core S03's three `java.util.Collection.stream()` call sites are now receiver-reviewed. The local model initially called all three candidates; guided corrections separated one unordered Set stream from two ordered List streams. A same-members reverse-order, non-`ORDERED` spliterator passed its controls and the three exact-output filter tests. Plain/stock filter tests pass clean and across three FULL seeds. The wider focused run has 11 location-offset failures in one parser test class, identical in clean and all seeds; they are unrelated to the List stream's preserved order. The exact method is absent from original Table I, but the underlying HashSet order family is related, so this is recorded as a path bypass rather than an independent novel behavior. See the [workflow record](search/API-WORKFLOW-RUN.md#december-2-jackson-core-javautilcollectionstream-group) and [receipt](Agent/results/exhaustive-api-inventory-20261201/workflows/collection-stream-jackson-core-s03/manifest.json).

The complete nine-site `java.util.Queue.poll()` API group is now reviewed across Oryx P04 and Commons Collections 4.4 S01. The local GPU model first overgeneralized `PriorityQueue`'s tied-minimum freedom to all queue wrappers; I corrected it by tracing runtime receivers and fixtures. The validated standalone tie payload applies to Oryx's `PriorityQueue`; Commons Collections queue tests use FIFO implementations. Oryx's two focused tests and Commons Collections' five queue suites pass plain and with stock NonDex clean plus three FULL seeds; no target flakiness was found. This API is outside original Table I and absent from stock NonDex perturbation support. The 29,230-group census remains incomplete. See the [cross-cohort workflow](search/API-WORKFLOW-RUN.md#december-2-cross-cohort-javautilqueuepoll-group) and [manifest](Agent/results/exhaustive-api-inventory-20261201/workflows/queue-poll-cross-cohort/manifest.json).

Jackson Core S03's two `String.toLowerCase()` calls in the `verifyException`
test helper are fully reviewed. The default-locale 1,401-test suite passes;
under `tr_TR`, six parser/base64 assertions fail because exception messages
with uppercase `Invalid`/`Illegal` do not match lowercase ASCII fragments after
Turkish conversion. Stock default clean plus three seeds pass, and stock
Turkish clean plus three seeds reproduce the same six failures. The API has no
same-context alternative and no payload; this is a test-helper locale defect,
not NonDex flakiness. This closes the 54-site `String.toLowerCase()` group;
the 29,230-group census is still incomplete. See [the S03 workflow record]
(search/API-WORKFLOW-RUN.md#december-2-jackson-core-s03-stringtolowercase-sites).

Objectify P20's `String.toLowerCase()` call in query operator parsing is now
reviewed. Four `QueryTests` use lowercase `in`, reach the target call and pass;
all 22 selected tests pass in default and Turkish locales and under stock
NonDex clean plus three FULL seeds. Manual model guidance corrected that
uppercase `IN` can become `ın` in Turkish, an environment-only risk not covered
by those tests. No legal same-context alternate or payload applies. The
54-site group is now 52 reviewed, with two remaining. See [the P20 workflow
record](search/API-WORKFLOW-RUN.md#december-2-objectify-p20-stringtolowercase-site).

VisualEE P05's `String.toLowerCase()` site is contract-reviewed. Its active
caller passes the fixed `.java` suffix, which has no Turkish-sensitive uppercase
`I`; checked-in tests do not invoke the call. Plain tests pass 76/76 under both
default and Turkish locales, and stock clean plus three FULL seeds pass; those
runs cannot establish behavior at the unreached site. This advances the
54-site group to 51 reviewed sites, with three remaining. See [the P05 workflow
record](search/API-WORKFLOW-RUN.md#december-2-visualee-p05-stringtolowercase-site).

SLF4J P18's `String.toLowerCase()` site in the agent level builder is now
contract-reviewed. A fixed input and default locale permit no alternate result;
the GPU model's proposed payload for uppercasing was manually corrected. A
direct builder probe found an environment-only `INFO` difference under
`tr_TR`, but none of the module's 16 tests reaches the call. Stock FULL runs
show the target remains unreached; all three seeds hit an unrelated
HashMap-backed XML ordering failure in `EventLoggerTest`, already covered by
original NonDex support. This advances the 54-site group to 50 reviewed sites,
with four remaining. See [the P18 workflow record](search/API-WORKFLOW-RUN.md#december-2-slf4j-p18-stringtolowercase-site).

JUnit P16's `String.toLowerCase()` call in timeout-message construction is
contract-reviewed and tested. The JDK contract permits no second output with
the enum name and default locale fixed. The local GPU model first confused a
locale change with a same-context alternative; after manual contract guidance
it concluded no payload is applicable. The full 948-test Java 8 baseline passes
in English. Under `tr_TR`, four exact timeout-message assertions fail with
`mıllıseconds`; an additional timing assertion also failed once. Stock NonDex
reproduced the same target locale failures in each of three seeds, while the
English target tests passed. The stock subject copy required JDK 11 compatibility
exclusions and the aggregate run had unrelated failures. This advances the
54-site `String.toLowerCase()` group to 49 reviewed sites, with five remaining.
See [the P16 workflow record](search/API-WORKFLOW-RUN.md#december-2-junit-p16-stringtolowercase-site).

# Handoff: Java API contract and perturbation research

Last updated: December 6, 2026.

The 19-site census-wide `BigDecimal.toString()` group is now fully reviewed
across S03, P09, and P20. The local GPU model's no-variation decision was
manually confirmed against Java SE 11 and callsite reachability; no legal
payload applies. S03 passes 62/62, P09's two exact BigDecimal printer tests
pass 2/2, and P20's translator test passes 1/1 plain and under stock FULL
clean plus three seeds. The full P09 printer test class separately fails its
HashSet-order assertion under stock shuffling; it is unrelated to BigDecimal
and is documented. This is a screen false positive, not a novel NonDex case.
See the [workflow receipt](search/API-WORKFLOW-RUN.md#december-2-census-wide-bigdecimaltostring-group)
and [manual review](Agent/results/exhaustive-api-inventory-20261201/workflows/bigdecimal-tostring-cross-cohort/MANUAL-REVIEW.md).
The overall 29,230-group task remains incomplete.

Last updated: December 2, 2026.

P02 YAMLBeans `String.toLowerCase()` has now passed the contract-first model
review and stock comparison. The two calls render enum names; the JDK
contract permits no same-context alternative, so no payload is applicable.
All 26 tests pass plain and stock-clean under both default and Turkish locales.
The Turkish probe changes `TokenType.DIRECTIVE` to `dırectıve`, but tests do
not assert these enum strings. Stock seed 933178 also exposes
`GenericTest#testWrite`'s known HashMap key-order assumption; seeds 974622 and
1016066 pass. That stock flake overlaps original NonDex support and is
unrelated to the target calls. P02 advances the group to 48/54 adjudicated
sites, with six remaining. See the [P02 workflow record](search/API-WORKFLOW-RUN.md).

P21 versly/wsdoc `String.toLowerCase()` has now passed the contract-first
model review and stock comparison. The API contract has no same-context
alternative, and the `.war` suffix call has no locale-sensitive suffix input;
no payload is applicable. The clean stock control and seed 974622 pass, while
seeds 933178 and 1016066 fail two `stabilitySettings` tests because they assert
HashSet trait iteration order. That known HashSet behavior overlaps the
original NonDex paper/support and is unrelated to these String calls. Under
`tr_TR`, eight baseline tests fail downstream in RAML `ConvertUtils`; they are
not NonDex failures. P21 advances the group to 46/54 model-adjudicated sites,
with eight remaining. See the [P21 workflow record](search/API-WORKFLOW-RUN.md).

P13 Handlebars `String.toLowerCase()` has now passed the contract-first model
review and stock subject comparison. The model asked about parser token labels
and non-ASCII test data; I checked the configurable delimiter path and the
exact tests, then guided corrections to its locale and reachability analysis.
The contract permits no same-context alternative, so payload generation and
validation are not applicable. Five focused classes pass 74/74 plain and
under stock NonDex clean plus three FULL seeds, in both default and Turkish
locales. Runtime assertions do not cover every call site. The local-coder
responses report about 134 generated tokens/second, and the saved server log
confirms an A100 with all 49/49 model layers offloaded. This advances the
`String.toLowerCase()` group to 44/54 fully adjudicated sites, with ten
remaining at that checkpoint. See the [P13 workflow record](search/API-WORKFLOW-RUN.md).

The Caelum VRaptor P10 `String.toLowerCase()` sites are contract-reviewed
and exercised through 36 focused tests under default/Turkish locales and stock
NonDex. The tests pass but do not cover uppercase-I sensitive inputs; a direct
project-method probe confirmed the locale-dependent outputs. The model needed
two manual corrections; no same-context payload is warranted. This advances
the unique group to 39/54 source sites reviewed, with 15 remaining. See the
[P10 workflow record](search/API-WORKFLOW-RUN.md#december-2-caelum-vraptor-p10-stringtolowercase-sites).

The geoserver-manager P12 `String.toLowerCase()` source sites are now
contract-reviewed. The local model missed three Turkish-sensitive enum values;
manual correction found `SPATIALITE`, `IMAGEMOSAIC`, and `WORLDIMAGE`. Plain and
stock runs passed 14 integration tests, but those tests return before reaching
the publisher methods because `gsmgr_resttest=false`; the subject flakiness
comparison remains inconclusive pending a live GeoServer/request fixture. No
same-context payload is justified. This advances source tracing to 32/54 sites.
See the [P12 workflow record](search/API-WORKFLOW-RUN.md#december-2-geoserver-manager-p12-stringtolowercase-sites).

The P07 Commons Lang `String.toLowerCase()` sites were traced through all
seven census rows and tested in their caller classes. The local model's locale
confusion and call-site count error were manually corrected. Default-locale
plain and stock NonDex runs passed; the Turkish locale probe consistently
failed only `StringUtilsTest#testLowerCase` in clean and seeded runs, showing an
environment-sensitive expectation rather than NonDex flakiness. No same-locale
alternate was found, so payload generation/validation are not applicable.
This advances the `String.toLowerCase()` group to 23/54 traced sites. See the
[P07 workflow record](search/API-WORKFLOW-RUN.md#december-2-commons-lang-p07-stringtolowercase-sites)
and [census decision](search/API-CENSUS.md#december-2-commons-lang-p07-stringtolowercase-sites).

The resumed exhaustive pass is **not complete**: the compiler census has
29,230 resolved API groups and current contract screens cover only subsets.
This turn manually reviewed two GPU adjudication batches (seven and eight
proposals, with some overlap with earlier decisions). It advanced a
receiver-dependent `PriorityQueue.poll()` candidate in Oryx through a
standalone Java 11 payload/control and subject test comparison. Oryx's
unchanged direct and randomized tests passed both with and without the legal
perturbation; stock NonDex passed both tests on all three seeds. The payload
is not a NonDex integration and no project assertion failed. A separate
`NumberFormat.getInstance()` environment-axis run passed 39,644 MapUtils
cases under both default and German locales and under stock NonDex. See [the latest workflow record](search/API-WORKFLOW-RUN.md#december-2-oryx-priorityqueuepoll-tied-head-case)
and [census decisions](search/API-CENSUS.md#seven-constructionqueue-groups-and-oryx-queuepoll-follow-up).

The next fixed-input GPU adjudication batch caught a model response that
omitted seven requested API rows; those were reissued singly and checked.
The separate `NumberFormat.getInstance()` locale-axis review found no
locale-fixed dependency in S01: 39,644 MapUtils tests passed under both the
default and German locales, and stock NonDex passed the clean run plus three
FULL seeds. The updated decisions and receipts are in the [census](search/API-CENSUS.md#december-2-guided-fixed-input-adjudication-batch)
and [workflow log](search/API-WORKFLOW-RUN.md#december-2-numberformatgetinstance-locale-axis-in-commons-collections).

The next 19-group JDK-screen review completed its guided contract correction:
the active `local-coder` endpoint is healthy, and its current server log
records an A100 with all 49 model layers offloaded. Nineteen single-API
correction requests passed schema checks after the first screen overcalled
state changes and paraphrases as alternatives. Manual review retained the
`Collectors.toList()` and `Collectors.toSet()` contract freedoms and traced
them through the pinned Jackson Core test. GPU-generated payloads passed
controls; both candidates activated in the subject, and plain, stock,
candidate-only, combined, and plain-recheck runs passed. The model payload
generation needed manual compiler guidance for `toSet()`. Other reviewed
methods have no same-state alternate. This advances the census but does not
complete the 29,230-group workflow. See [the batch decision table](search/API-CENSUS.md#december-2-corrected-review-of-19-remaining-jdk-screen-proposals)
and [Jackson workflow record](search/API-WORKFLOW-RUN.md#december-2-jackson-core-collector-sites-in-s03).

The site-bearing `NumberFormat.getCurrencyInstance()` group in Commons Lang
P07 was also traced and run. Its test derives expected currency text from
the current default locale; default and German plain runs, stock NonDex
clean and seeded executions in both locales, and final plain rechecks all
passed. The environment change is not a same-state API perturbation, so no
payload was generated. See [the workflow record](search/API-WORKFLOW-RUN.md#december-2-numberformatgetcurrencyinstance-in-commons-lang).

The two remaining P14 production calls to `Collectors.toList()` were also
traced and exercised. Both target test classes passed plain, stock, candidate
only, combined and plain recheck runs; the unmodifiable-list candidate
activated in both modes without failures. The old project required one
unrelated Java 11 test-source exclusion during targeted runs, restored and
hash-checked afterward. See [the P14 workflow record](search/API-WORKFLOW-RUN.md#december-2-assertj-collectorstolist-sites-in-p14).

This is the operational status document: completed work, evidence, limitations, directory meanings, immediate next work, and reproduction. [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md) contains the purpose, terminology, target workflow, design ideas, and general roadmap. [README.md](README.md) provides a short introduction and checkout/setup entry points.

### December 9 assessment rule: missing guarantees are findings

P02's `YamlWriterTest.checkWriterOutput` assessment returned
`no_legal_variation` because no contract mandated the asserted output. That
reasoning is inverted: an unguaranteed behavior the caller depends on is the
target of the campaign. The verdict was not traced through `YamlWriter`; the
excerpt held only the test helper. Its inputs are plain strings, so the
outcome may still be correct, but the reasoning could dismiss real cases.

The assessment prompt now forbids dismissing a candidate because the contract
is silent or the assertion is test-specific. `no_legal_variation` must carry a
`basis`: either a contract passage ID with an exact quote that guarantees the
needed behavior, or implementation lines from the supplied excerpt plus an
empty list of unspecified behaviors on the asserted path. A path entering
omitted code goes to `manual_review`. The validator rejects a missing or
unknown basis, a quote absent from the cited passage, lines outside the
excerpt, and a nonempty dependency list. Receipts move to `assessment-v3*`,
so the 7 saved P02 `no_legal_variation` replies, none of which has a basis,
will be reassessed on the next resume; the v2 receipts stay untouched.
Offline checks against saved P02 inputs passed 10/10.
[Validator](search/screen_caller_assumptions.py) ·
[Checks](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/assessment-basis-check/output.txt).

Limits: the validator cannot confirm that cited lines cover the whole path, so
the checkWriterOutput gap (trace stops at the test helper) is prompt-enforced
only. The local model was unreachable from the login node, so no new model
reply was produced. The running campaign process keeps the old prompt until it
is restarted.

### December 9 campaign scope and ordering

The caller screen now sends only JDK APIs to the local model. NonDex and its
registry extensions perturb JDK behavior, so a flag on a project method or a
JUnit assertion cannot lead to a NonDex experiment. Of P03's first 43 flags,
21 were Joda-Time methods and 14 were JUnit assertions. An owner counts as JDK
when its source is in the pinned JDK 11 `src.zip` and not in the project's
tracked sources. Unscreened project, library and test-framework selectors are
recorded as `out_of_scope` with no model call; `--include-non-jdk` screens them
later. Saved decisions are kept. Across the 20,563 unreviewed rows this keeps
3,474 JDK selectors and sets aside 16,205 project, 313 library and 520
test-framework selectors; 51 remain unresolved.
[Per-project counts](Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3/scope-priority-check/scope-by-project.txt).

Each project now screens JDK selectors by behavior family: iteration order (89
selectors), returned-collection mutability (70), default environment such as
locale, time zone, charset and time (370), then the other 2,945. With
`--follow-with-assessment`, a newly flagged selector is assessed at once
instead of after the whole project. Saved assessments are reused without
reading source again. The monitor reports out-of-scope rows separately from
first-pass screening.

Trade-off: a project API can reach unspecified JDK behavior internally.
P02's `YamlWriter.write`, the campaign's only real hit, is a project method that
traverses a `HashMap`. Such cases now depend on stock NonDex runs or a later
`--include-non-jdk` pass. Offline checks: a P19 dry run with no model recorded
27 out-of-scope rows and screened its 8 JDK selectors first; a scratch copy of
P02's 12 candidates exercised fresh and reused assessments without touching the
live receipts. The running runner and monitor keep the old code until restarted.

Restart, 17:21–17:24 UTC: the runner and monitor run on `c305-003` (job
3659082), not `c302-001`. Both were restarted there with their original
arguments; a second runner restart made assessment skip non-JDK candidates
too. P03 set aside 2,622 non-JDK rows; all 157 of its JDK selectors had
already been screened. The first v3 assessments of P03 JDK flags gave 6
`no_legal_variation`, 3 `manual_review`, 1 `ready_for_experiment`
(`Date.toString()`, blocked for lack of a registered route) and 1 citation
error. Two accepted `contract_guarantee` bases quote real but irrelevant text
(a `listFiles` null-return clause; a class summary), so the validator checks
quotes exist but not that they cover the needed guarantee. The runner starts
at P03, so P02's candidates have not been reassessed under v3.

P02 reassessment under v3 (all 12 candidates, `--assess --include-non-jdk`;
log `P02-reassess-v3.log`; v2 summary kept as `P02.assessments.v2-summary.json`):
4 `no_legal_variation`, 3 `manual_review`, 5 `assessment_error`, 0 ready for
experiment. Of the 7 earlier `no_legal_variation` verdicts, 4 now justify the
verdict with a basis, 2 became manual-review questions about code the excerpt
omits, and `checkWriterOutput` was rejected: the model listed "HashMap entry
traversal order in YamlWriter" as an unspecified dependency yet still chose
`no_legal_variation`. The rule check caught the contradiction; the model did
not choose `manual_review` itself. `setAutoAnchor` moved from
`ready_for_experiment` to a cited guarantee, matching the earlier manual
disposition.

17:39 UTC: the assessment prompt now has the model list
`unspecified_dependencies` before choosing. A nonempty list requires
`manual_review` (or `ready_for_experiment` with a cited open clause). If a
reply still pairs `no_legal_variation` with a listed dependency, the runner asks
once more with the contradiction stated (`assessment-v3-reconsider-*` receipts)
and, if it persists, records `manual_review` with `converted_by_validator`.
A stand-in model exercised both paths. On the live model, P02's
`checkWriterOutput` now chooses `manual_review` on the first reply, asking for
YamlWriter's implementation; `YamlWriter.write` and `setConstructorParameters`
also moved from errors to `manual_review`. The runner restarted at P04.

The blocker monitor's Codex sessions have failed on a usage limit since
17:08 UTC, and the monitor dropped each failed batch. It now requeues the
batch and waits 30 minutes before retrying. The 41 incidents from five failed
sessions were restored to the queue, which resumes at 20:30 UTC, after the
reported reset. Four `ready_for_experiment` proposals (`Date.toString()`,
`String.split`, `Path.toRealPath`, `Paths.get`) are blocked for lack of a
registered NonDex route; no new controlled run has executed.

17:50 UTC: `ready_for_experiment` proposals now go to a durable queue,
`experiment-queue.jsonl` with a readable `EXPERIMENT-QUEUE.md`, in the campaign
output directory. The monitor syncs it every tick and no longer sends
`execution_blocked` items to Codex; four such items were removed from the
review backlog. `search/experiment_queue.py` lists entries, records an
approve/reject decision with a note, and runs approved entries through the
registered `campaign_nondex` routes, marking unrouted ones `needs_route`. The
queue holds 4 entries pending triage (`Date.toString()`, `String.split`,
`Path.toRealPath`, `Paths.get`); none has a registered route. Sync, decide and
the `needs_route` path were tested on a scratch copy; the routed execution
path reuses the runner's `execute` call and has not run from the queue.

18:00 UTC queue triage (assistant, recorded in `experiment-queue.jsonl`):
`String.split` rejected (result order is specified); both `Path`/`Paths`
proposals rejected (`Path.toUri` guarantees the directory trailing slash).
Separate unqueued lead: `ConfigUtilsTest.java:76` hard-codes `file:///tmp/`,
while `Path.toUri` leaves the authority component implementation dependent.
`Date.toString()` (P03-bfffd31459) approved: `TestLocalDateTime_Basics`
asserts `GMT+02:00`, and the contract specifies `zzz` only as "the time zone".
Its route is `experiments/campaign-queue/P03-date-tostring/`: disabled registry
entry `date-tostring-offset-format-v1` (writes a custom offset as `GMT+0200`;
packaged, not yet composed or run), direct payload controls, and
`run_experiment.py` (plain, disabled, stock, isolated and combined at three
seeds, plain recheck). GPU job 3659082 reached its 3-hour limit at about
17:55 UTC with the runner in P07, so the runner, monitor and model stopped.
The experiment ran as described below (`run.sbatch`, CPU development queue).

### December 9 queue experiment: Date.toString() in Joda-Time (P03)

Queue entry P03-bfffd31459, CPU job 3659503,
[receipt](experiments/campaign-queue/P03-date-tostring/runs/20261209T180820Z/result.json).
Unchanged `TestLocalDateTime_Basics` at Joda-Time `0700250`, Temurin
11.0.33+10, registry candidate `date-tostring-offset-format-v1` (custom offset
written `GMT+0200` instead of `GMT+02:00`). Payload controls passed 57/57,
including exact invertibility and offset equality across four zones.

| Stage | Runs failing | Distinct tests failing |
| --- | ---: | --- |
| Plain baseline and recheck | 0/2 | none (62 tests) |
| Stock NonDex, disabled control | 0/1 | none (0 shuffles) |
| Stock NonDex FULL, 3 seeds | 0/3 | none (67 shuffles each) |
| Candidate isolated, 3 seeds | 2/3 | 3 |
| Candidate combined, 3 seeds | 2/3 | 3 |

The alternate was chosen 3, 0 and 1 times across the three `Date.toString()`
calls per seed. Every failure is the exact `GMT+hh:mm` assertion, and failures
match the chosen alternates one to one: `testToDate_springDST` (line 873)
failed 1/3 runs per mode, `testToDate_springDST_2Hour40Savings` (line 889) 2/3
and `testToDate_autumnDST` (line 905) 1/3. These three unchanged tests depend
on the display form of a custom-offset zone, which stock NonDex does not
perturb. Limits: legality is an assistant judgment (`zzz` "is the time zone";
`+hhmm` is the RFC 822 form), not independently reviewed; the standard 19
registry controls have not been run, so this entry is not listed in
SUPPORTED-APIS; three seeds on one JDK build; the first job (3659498) stopped
at an over-strict `Date.parse` control, which showed that `Date.parse` rejects
the JDK's own `GMT+02:00` form.

### December 9 stock NonDex across the 24 subjects

`search/run_stock_nondex.py` builds each pinned subject from a `git archive`
copy (JDK 8 `javac` forked from Maven, falling back to JDK 11 at release 8),
runs the plain suite, then stock NonDex 2.2.5-SNAPSHOT on JDK 11 (FULL mode,
clean run plus seeds 933178, 974622, 1016066). A test counts only if it passed
in the plain run and NonDex's clean run and failed in a shuffled run. Old POMs
without a Surefire declaration get Surefire 2.20 in the disposable copy
(recorded as `pom_changes`), since Maven 3.9's default Surefire rejects JUnit
4.8. Temurin 8u514 was added to `testing-tools/temurin-jdk8` (checksum
verified). Pilot fixes: NonDex was first run with `maven.test.failure.ignore`,
which hid failures from its summary; the console parser missed Surefire's
`[ERROR]` prefix; a NonDex run without a final summary is now `nondex_failed`.
Earlier pilot evidence is kept in `Agent/results/stock-nondex-20261209-pilot1/`
and `-pilot2/`.

Validated pilot: P02 flags `GenericTest#testWrite` (seeds 974622, 1016066);
P01 flags `FieldAccessTest#testIndexSetAndGet` and `#testNameSetAndGet`, plus
`ClassLoaderTest#testAutoUnloadClassloaders`, which fails in all three NonDex
runs but not the clean run and is the known GC-timing test, so instrumentation
rather than shuffling may explain it; P06 flags
`BugCLI162Test#testPrintHelpLongLines` (2 of 3 seeds), which is listed in the original paper's Table IV (`HashMap#values`). The full
run is job 3659657 (`search/jobs/stock-nondex.sbatch`, normal queue, 24 h);
results go to `Agent/results/stock-nondex-20261209/SUMMARY.md`.

Full run result (job 3659657, 6 min): 20 of 24 subjects completed and stock
NonDex flags **174 tests**: P01 3, P02 1, P03 1, P06 1, P07 72, P08 2, P09 1,
P11 1, P13 1, P14 3, P20 2, P21 2, S01 29, S02 55; zero in P12, P15, P16, P17,
P19 and S03. Per-test lists are in `SUMMARY.md`. Four subjects did not build,
so their stock baseline is missing: P04 (Scala 2.10 compiler fails on
JDK 8u514), P05 (maven-plugin-plugin 3.13.1 needs a `goalPrefix`), P10 (dead
`gmultipart` googlecode repository) and P18 (antrun 3.x rejects `tasks`).
Pinning older plugin versions in the disposable copy may fix P05 and P18. The
P01 GC caveat above still applies. These are stock-detectable tests, so any
campaign finding in the same test is not new detection unless it fails under a
different behavior.

On December 9 at 19:58 UTC the caller campaign moved from batch job 3659499,
which was cancelled, to the user's idev job 3659495 on v330-001 (A100 40 GB,
ends about 03:45 UTC). It resumed at P10. Run it with
`FORCE=1 SLURM_JOB_ID=<job> START=<P..> bash search/jobs/caller-campaign-gpu.sbatch`;
`FORCE` skips the duplicate-runner check. The model server was stopped
mid-request when the job was cancelled, so the two P10 `assessment_error`
records written at that moment (`PrintWriter.<init>(File)` and
`String.getBytes()`) are an artifact of the cancellation. `getBytes` was later
reassessed.

10-seed rerun (job 3659992, 12 min; `Agent/results/stock-nondex-20261209-10seeds/`):
`RUNS` and `OUT` are now job parameters. The driver now pins Maven 3.9's
upgraded default plugins in the disposable copy when the first compile fails:
antrun 1.8 for POMs using `<tasks>`, and a `goalPrefix` for plugin projects
whose artifactId Maven cannot derive one from. Each change is recorded in
`pom_changes`. P05 and P18 now build. 22 of 24 subjects completed, and the
total is **186** flaky tests, up from 174. The additions:
- P05 `JavaSourceInspectorTest#testSetGroupNrs`;
- P06 `OptionGroupTest#testToString` (paper Table IV);
- P18 `EventLoggerTest#testEventLogger` (paper Table IV);
- nine P07 date and time-zone tests (`FastDatePrinter`, `FastDateFormat_Printer`,
  `DateUtilsTest#testLANG799_DE_FAIL`). These are unchecked. They may come from
  default-zone or locale state that leaks between tests rather than from a
  NonDex-shuffled API.

No 3-seed result was lost. P04 (Scala 2.10) and P10 (dead repository) still do
not build.

Several paper tests are still missing:
- These fail in the plain run at our revision on JDK 11, so they are excluded:
  P05 `JPAExaminerTest`, P12 `GSLayerEncoder21Test`, P13 `TagTypeTest` and
  P19 `BulkJSONDataESSinkTest`.
- These pass in every run: P05 `JavaSourceTest`, P08 `XstreamRecordMarshallerTest`,
  P15 `CertStoreInspectorTest`, and the P19 JSON and XML utilities.
- No report matched these, which needs a check: P03 `testGetShortName`,
  P04 `TextUtilsTest`, P16 `MethodSorterTest` and P17 `testJSONStringerObject`.

The two P08 proposals in the experiment queue were triaged on December 9 and
both rejected, so no experiment was run.
- `DateFormat.parse` (`XmlRecordMapperTest:69`): the receiver is a
  `SimpleDateFormat("yyyy-MM-dd")`, and parsing follows its pattern. The
  "may not use the entire text" clause covers trailing text, and this input has
  none.
- `Scanner.useDelimiter("\\A")` (`XmlRecordReaderTest:180`): `Pattern`
  defines `\A` as the beginning of input, and `Scanner` skips the delimiter and
  then reads to the next match or the end of input. So `next()` must return the
  whole input.

The reasons are in `experiment-queue.jsonl`. Since the restart, all six queue
proposals have proven illegal except `Date.toString`.

Two more proposals were rejected later on December 9.
- P13 `Writer.append("hello")`: the argument is a `String`, whose `toString`
  returns itself.
- P14 `String.format` with only fixed text and `%n`: `Formatter` defines that
  output fully.

The monitor crashed at 21:01 UTC on a list-valued blocker key, which
stopped queue syncing. The key handling was patched at 21:02, and I
restarted the monitor on v330-001 at 21:46 UTC. The coding assistant now
watches the queue and triages proposals as they arrive. So far 8 have been
triaged: 1 confirmed (`Date.toString`) and 7 rejected.

Report evidence: `python3 search/build_report_evidence.py` writes
`report/REPORT-EVIDENCE.md` and `report/data/*.csv`. It covers subjects and
setup, the stock baseline against the paper's Table IV, the campaign funnel,
queue triage with error categories, findings beyond stock NonDex, the
Date.toString and Locale case studies, threats to validity, operations and
reproduction. It reads only saved receipts. Re-run it after the campaign
finishes.

Parallel runners began on December 9 at about 23:00 UTC: v330-001 (idev job 3659495)
runs P16–P21, and v330-014 (idev job 3660451) runs S01–S03, logging to
`live-campaign-S.log` without a monitor. The one monitor stays on v330-001.
`search/jobs/caller-campaign-gpu.sbatch` accepts THROUGH, LOG and MONITOR for
this.

**Stack-trace frame omission (P18): a new verified dependency, found during
triage.** Two proposals cited `LogRecord.getSourceMethodName()` "approximate"
inference. That reading is wrong, because slf4j-jdk14 sets the caller
explicitly. But the value it sets comes from `new Throwable().getStackTrace()`,
and that method may legally omit frames or return no frames. On unmodified
Temurin 11.0.33+10, the unchanged `org.dummy.Bug131#testBug131` and
`org.dummy.Bug139#test` fail with `-XX:-StackTraceInThrowable` and with
`-XX:MaxJavaStackTraceDepth` from 1 to 5. They pass in the plain run, at depth
6 or more, in the recheck and under stock NonDex with 10 seeds. It is not yet
a NonDex extension. See
[experiments/campaign-queue/P18-stacktrace-omission](experiments/campaign-queue/P18-stacktrace-omission/README.md).
Flaky tests beyond stock NonDex are now 6, from 3 behaviors: `Date.toString`
(3), `Locale.getAvailableLocales` (1) and `Throwable.getStackTrace` (2). The
last is environment-verified only.

Later triage, December 9–10: all rejected. The decision notes are in
`experiment-queue.jsonl`.
- P16 `Throwable.getMessage`: the message is set by project code.
- S01 `Thread.sleep` and P20 `Thread.sleep`: these fail only if the sleep
  wakes at least 50% early.
- P18 `System.setErr`: specified to reassign `System.err`.
- P20 `getSourceMethodName` null: legal, but `StringBuilder.append(null)`
  absorbs it.
- P21 `getSystemJavaCompiler` null: the test needs a JDK, so this is an
  environment prerequisite.

Totals: 20 proposals triaged; 1 approved and run, 19 rejected, 2 of them
redirected into the P18 finding.

P16–P21 finished at 23:52 UTC on v330-001. At 00:06 UTC on December 10 the
remaining work was split: v330-014 runs S01–S02 (`live-campaign-S.log`) and
v330-001 runs S03 (`live-campaign-S03.log`). The monitor stays on v330-001.

**Resume checklist (written December 10, 00:12 UTC, before moving to tmux).**
The runners run detached (`setsid nohup`) on the idev nodes and do not depend
on this session.
- S03 runs on v330-001 (idev job 3659495, ends about 03:40 UTC), logging to
  `live-campaign-S03.log`. That node also runs the monitor and model.
- S01–S02 run on v330-014 (idev job 3660451, ends about 06:50 UTC), logging to
  `live-campaign-S.log`.
- Expected finish: S03 at about 01:30–01:45 UTC, S01–S02 at about 02:00–02:30 UTC.

1. Check status:
   `squeue -u aryanag26`, then `tail -2 <O>/live-campaign-S.log <O>/live-campaign-S03.log`,
   then `for p in S01 S02 S03; do python3 -c "import json;d=json.load(open('<O>/'+'$p'+'.json'));print('$p',d['pending'],d['processed'])"; done`,
   where `<O>` is `Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3`.
2. The monitor dies when job 3659495 ends. After that, sync the queue by hand:
   `python3 search/experiment_queue.py sync`.
3. Triage: `python3 search/experiment_queue.py list --status pending_triage`,
   then `decide <ID> approve|reject --note "..."`. Add each decision's category
   to `TRIAGE_CATEGORY` in `search/build_report_evidence.py`. When the queue
   was last checked at 00:14 UTC, nothing was pending (S03 `getBytes("UTF-8")` ×2 rejected).
4. Once all three projects finish, regenerate the report evidence with
   `python3 search/build_report_evidence.py`, which writes `report/REPORT-EVIDENCE.md`.
5. Open follow-ups, not started:
   - Run the 19 standard registry controls and an independent legality review
     for `date-tostring-offset-format-v1`.
   - Optionally build a NonDex frame-omission extension for
     `Throwable.getStackTrace()` (P18).
   - Check whether the nine extra P07 date tests from the 10-seed stock run
     are real order dependencies.
   - Stock baselines for P04 and P10 are still missing.

Current totals: stock NonDex flags 186 flaky tests (10 seeds). The campaign
adds 6 tests beyond stock NonDex, from 3 behaviors: `Date.toString` (P03, 3),
`Locale.getAvailableLocales` (P07, 1) and `Throwable.getStackTrace` (P18, 2,
verified with JVM flags only). 22 proposals are triaged.

**Automated screening pass complete (December 10, 03:10 UTC); manual review is not.**
Every project in the v3 campaign (P02–P21, S01–S03) has processed all of its pending selectors.
**Correction (03:20 UTC):** 378 of 537 `manual_review` escalations are still unanswered:
P14 17, P15 4, P16 26, P18 15, P20 11, P21 1, S01 127, S02 61 and S03 116.
Answers exist only for P02–P14, from the earlier sweep. These escalations
can still produce proposals, so the 6-test total is provisional until they
are answered. 458 screen errors and 82 assessment errors also remain. P01 was
not in this campaign; its 120 rows were covered by the earlier manual review
(`search/manual-review-20261208/P01-REVIEW.md`). The campaign processed 20,563
of the 20,706 inventory rows; the other 143 rows have earlier manual
dispositions.
- S03 finished its first pass at 00:51 UTC. Retry passes at 02:15 and 02:30
  UTC converged. Its two remaining assessment errors
  (`BigDecimal.valueOf(double)` and `BigInteger.divideAndRemainder`) recur on
  every retry: in both, the model's "no legal variation" verdict cites a
  guarantee that does not match the supplied contract.
- S02 finished its first pass at about 02:24 UTC. S01–S02 retry passes ran on
  v330-014 at 02:26 and 03:02 UTC; the second found nothing new.
- Errors are retried only when a runner restarts on a project. P-project errors
  were retried only where a restart covered that project (restarts resumed at
  P07, P10 and P16), so earlier P errors may be first-attempt failures.
- The launch script `<O>/retry-s01-s02.sh` replaces `restart-s01-s02.sh`, whose
  hard-coded `kill` lines must not be rerun. When checking for a running runner
  over ssh, use `pgrep -f '[s]creen_caller_assumptions'`; the unbracketed
  pattern matches the ssh command itself.

Triage: **35 proposals, 1 legal (P03 `Date.toString`, run), 34 rejected, 0
pending.** The proposals added since 00:14 UTC were all rejected:
- S03-f0fed235db: `BigDecimal.floatValue`; the JLS narrowing conversion is specified.
- S02-990255bc07: `ParameterizedType.getActualTypeArguments`; the receiver is
  Gson project code.
- S03-0a1e64bd27: `getBytes("UTF-8")`. The input is always encodable, since the
  generator's characters stay below 0xCFFF, under the surrogate range.
- S02-63943f2760: `Locale.getVariant` case. The constructor leaves the variant
  as given, and `Locale.Builder.setVariant` says Locale variants are case
  sensitive. The screen supplied only the `getVariant()` passage.
- S03-7e03fb5b7a: `doubleToRawLongBits(3)`; the bit layout is specified.
- S02-0db10844b2: `Map.put`; the receiver is Gson `JsonObject.asMap()`, and no
  null is involved.
- S03-c643baa3fd: `new BigDecimal(0.5)`. The exact value is specified; the
  "unpredictable" note only covers inexact literals.
- S01-346e51aa62: `List.toArray()` returning an internal array. The quoted
  contract itself forbids this.
- S02-381ef8aaec: `CountDownLatch.await()` throwing InterruptedException
  without an interrupt; the contract does not allow it.

A recurring model error worth reporting: the model treats cautionary or
general-clause wording ("can be somewhat unpredictable", "can lose precision",
"unspecified if unencodable") as permission to vary, and sometimes cites the
very sentence that forbids its alternate.

Final totals are unchanged: stock NonDex flags 186 flaky tests (10 seeds). The
campaign adds **6 flaky tests beyond stock NonDex from 3 behaviors**:
- `Date.toString`: P03, 3 tests.
- `Locale.getAvailableLocales`: P07, 1 test.
- `Throwable.getStackTrace`: P18, 2 tests, verified with JVM flags only.

`report/REPORT-EVIDENCE.md` was regenerated at the end. Open follow-ups are
step 5 of the checklist above. Both idev jobs can be released; job 3659495
ends at about 03:40 UTC regardless.


**Manual review of S01–S03 escalations (December 10, 03:20–04:00 UTC).** All 304
open `manual_review` questions for S01–S03 are answered as `manual-review.json`
sidecars (exact question match plus source hashes), written by
`search/answer_manual_reviews.py` from decisions in
`search/manual-review-20261210/{S01a,S01b,S02,S03}-answers.jsonl`.
- **How the answers were made:** four parallel coding-assistant reviewers drafted
  them under `BRIEF.md`. I spot-checked them and re-verified every candidate.
- **Dispositions:**
  - specified by contract: 196
  - receiver is project code: 77
  - misidentified dependency: 12
  - caller tolerates the variation: 10
  - environment precondition: 6
  - covered by stock NonDex: 1
  - legal-variation candidate: 2 (both the same S02 test)
- **New verified finding (S02 gson):** `JavaSerializationTest#testMapIsSerializable`.
  - gson's `LinkedTreeMap` serializes as a JDK `LinkedHashMap`, which inherits
    `HashMap.writeObject`'s "emitted in no particular order" `@serialData`.
  - A JDK patch that only reverses the emitted order fails the unchanged test at
    line 47. Plain and recheck runs pass, and stock NonDex (10 seeds) never flags it.
  - Evidence: `experiments/campaign-queue/S02-linkedhashmap-serialized-order/`.
  - This is a standalone patch, not a NonDex extension.
- **Reviewed leads that are not findings:**
  - S01 `Hashtable.keys()/elements()` and `Locale.getAvailableLocales()`: the
    callers check membership only, or sort the result first.
  - HashMap fail-fast after `clear()`: the class contract says the iterator
    "will throw" in single-threaded use.
  - S03 `String.format("%d")` against concatenated digits: an environment
    precondition, triggered by a default locale with non-ASCII digits.
- **Totals now:** 7 flaky tests beyond stock NonDex, from 4 behaviors.
- **Then open:** 74 escalations in P14–P21 (answered next; see below).


**Manual review of P14–P21 escalations (December 10, 03:45–04:00 UTC).** All 71
open questions are answered (sidecars written; P14 21 incl. P15, P16–P21 50).
Every manual-review escalation in the campaign is now answered.
- **Two new verified findings,** each from a standalone JDK patch:
  - **P14 assertj:** `AutoCloseableBDDSoftAssertionsTest#should_be_able_to_catch_exceptions_thrown_by_all_proxied_methods`
    asserts the text `Optional[not empty]`, but `Optional.toString()`'s "exact
    presentation format is unspecified". Patching the format to `Optional{v}`
    fails the test. See `experiments/campaign-queue/P14-optional-tostring/`.
  - **P15 jscep:** `DefaultCertStoreInspectorTest#example` and
    `HarmonyCertStoreInspectorTest#example` assert `getSubjectDN().getName()`
    equals `CN=ca`, but the method returns "an implementation specific Principal
    object, which should not be relied upon by portable code". Returning the
    RFC 2253 canonical name (`cn=ca`) fails all 16 cases. This is a moderate case.
    See `experiments/campaign-queue/P15-subjectdn-principal/`.
  - For both: the plain and recheck runs pass, and stock NonDex never flags
    either test.
- **Weak lead, not run:** P15 `CapabilitiesTest:91` compares `MessageDigest.toString()`
  output across two instances. The documentation says only "a string
  representation" and gives no explicit permission to vary.
- **Other notes:** P20 `CollectionTests` depends on `HashSet` order, which stock
  NonDex already covers. No P18 escalation was on the stack-trace path.
- **Totals now:** 10 flaky tests beyond stock NonDex, from 6 behaviors. The report
  is regenerated with case studies D–F.
- **Remaining gaps:**
  - screen and assessment errors that recur on retry;
  - P01, which was covered only by the earlier manual review;
  - the P04 and P10 stock baselines;
  - NonDex registry extensions for the patch-only findings.

## Current checkpoint

**December 8, 2026 — documentation recovery on the replacement GPU allocation.** The prior model endpoint and temporary JDK had disappeared. The server was restarted on the available A100, returned `GPU-ACCESS-OK` through its local completion endpoint, and showed 18,964 MiB of GPU memory in use. `search/recover_project_api_docs.py` inspected all 24 pinned project checkouts and extracted 3,239 exact textual method/Javadoc matches from project-owned sources. The source manifests, hashes, per-project coverage rows and model inputs are under `Agent/results/exhaustive-api-inventory-20261201/project-source-docs-20261208/`. Their model screen is running. Exact matching remains conservative and does not resolve inherited documentation or type-spelling differences.

The VRaptor P10 POM declares `org.mortbay.jetty:servlet-api:3.0.20100224`. Its matching source archive was downloaded from Maven Central, hashed and parsed, supplying 22 additional API contract records under `dependency-docs-20261208/`. All 22 completed local-model screening in three valid batches with no-variation suggestions. Those suggestions require call-site review and establish no new failure count. Other dependencies and unmatched project APIs still need documentation recovery.

**December 8, 2026 — lookup-driven A100 campaign in progress.** The local Qwen model on Slurm allocation `3653555` reported 49/49 layers offloaded to an A100 and returned `GPU-ACCESS-OK` from a live completion. The project lookup tables yielded 20,706 project/selector pairs. Of these, 2,133 pairs across all 24 projects matched reusable exact JDK contracts and 18,573 did not. The screen input contains 800 owner/signature records, including 10 that need smaller context. The live screen is writing requests, responses and verdicts under `Agent/results/exhaustive-api-inventory-20261201/test-api-campaign-a100-3653555/`.

The fixture-backed routes found in the test-source tables were `Collectors.toList()` in Jackson Core S03 and `Hashtable.keys()` in VRaptor P10 and Commons Collections S01. Initial extension attempts stopped before model review because the pinned Java launcher could not load `libjli.so`. Those specific projects also need matching runner cases for unchanged subject comparison. **Newly attributed test failures at this checkpoint: 0, with no completed subject comparisons in this campaign.** Screen verdicts are preliminary and historical failure counts are recorded separately below. An all-project failure total remains undetermined.

A writable copy of the same Temurin JDK with ordinary executable permissions runs `java` and `javac`. The original and copied `lib/modules` hashes match, and the copied source archive contains the Hashtable and Collectors sources. The Jackson Core target retry passed fixture compiler inventory with zero compiler errors using the copied JDK. This addresses the launcher failure independently of the exact-contract coverage and subject-runner gaps.

The fresh test-source documentation pass found 118 additional exact owner/signature contracts. At the first `project-progress.csv` snapshot, 2,255 of 20,706 project/selector pairs had matched contracts, 1,074 had a screen verdict, and 9 had preliminary candidate verdicts. The screen and one-API retries run on the same A100 endpoint. The fixture-backed `Collectors.toList()` run reached seven model requests and stopped because its proposed alternatives lacked two distinct concrete outcomes. The `Hashtable.keys()` run reached four requests and stopped because the response omitted structural-modification, non-fail-fast and successive-elements contract evidence. These stops precede generation. A separate Commons Collections S01 subject case now exercises the two test classes from the lookup with the existing reviewed Hashtable candidate. The first two attempts encountered missing offline Maven plugin dependencies. The supplemental cache retry is recorded under `S01-hashtable-subject-supplemental-cache/`.

The new-contract screen completed 19 valid batches and five malformed batches, with 95 no-variation verdicts, one insufficient-evidence verdict and one preliminary candidate. The Commons Collections baseline passed 4/4, but NonDex could not resolve Surefire's `surefire-junit47:2.22.1` provider. The Jackson Core replay of the earlier reviewed collector candidate stopped during Maven project setup on `maven-scm-provider-gitexe:2.0.1` or a dependency. The VRaptor replay stopped on its `org.sonatype.oss:oss-parent:3` POM. These build errors are separate from test outcomes. All three subject cases are defined in the registry comparison runner.

After downloading the missing Surefire provider into the campaign cache, Commons Collections S01 completed the five-stage comparison. The four focused tests in `CollectionUtilsTest#addAllForEnumeration` and `EnumerationUtilsTest` passed in the plain baseline and recheck. Stock, candidate-only and combined runs recorded zero failing tests over three seeds each. The reviewed Hashtable reversal selected the alternate in two candidate-only forks and one combined fork. The receipt is `S01-hashtable-subject-provider/result.json`. The campaign has **zero newly attributed failures in its completed focused comparison** and an undetermined cohort-wide total.

**December 8, 2026 — test API lookups.** The 24 pinned census inventories now have per-project selector CSVs and call-site JSONL files under `Agent/results/exhaustive-api-inventory-20261201/test-api-lookups/`. `INDEX.csv` maps subject IDs to repositories, revisions and counts. The export verified the recorded hashes and revisions and contains 18,199 distinct selectors across projects, 245,660 resolved sites and 21,790 unresolved sites. Scope is tracked Java under top-level `test/` or module `src/test/`, including helpers and fixture sources. The source inventories use best-effort static attribution and their recorded baseline commands exited nonzero. Runtime reachability and indirect calls through production code remain open.

Rebuild from the local census inputs into a fresh directory:

```sh
python3.11 search/build_test_api_lookups.py \
  --census Agent/results/exhaustive-api-inventory-20261201/cohort-census/summary.json \
  --output Agent/results/exhaustive-api-inventory-20261201/test-api-lookups
```

Use the fully qualified `selector` and its call-site locations to prepare candidate fixtures and choose focused tests. The extension CLI still accepts its existing fixture-backed target list.

**December 6, 2026 — unattended API review and perturbation.** The `Locale.getISOCountries()` run took an exact JDK API and a pinned Commons Lang subject selection through documentation preparation, two model classification requests, one model feasibility request, automatic candidate selection, a reviewed deterministic `String[]` permutation primitive, NonDex composition, 19 controls and unchanged subject comparison without mid-run human correction or approval. The source-quote rule recorded three automatic fact-kind corrections. The candidate activated in all six isolated and six combined seeded forks. All 249 selected subject cases passed per fork, as did baseline, stock and recheck. This adds a validated disabled API extension and no new flaky-test finding in this test scope. [Evidence, limitations and replay](experiments/registry-generation/evidence/iso-countries-unattended-1/RESULTS.md)

The remaining developer-facing gap is project-wide routing. The unattended command still starts from a selected API fixture and subject case. Automate the inventory-to-target and test selection, then evaluate on an API held out from this development work. Keep this successful run and earlier model-written failures as separate receipts.

**December 6, 2026 — TimeZone available-ID ordering.** The project compiled and inventoried the unchanged Commons Lang call site, extracted the pinned Java 11 contract, ran both model review stages, and produced an executable perturbation for `TimeZone.getAvailableIDs()`. Exact stock NonDex reached zero choices on the warmed path. The disabled `timezone-available-ids-order-v1` entry passed all 19 registry controls, including the raw-offset overload bypass and a fixture with an equal prefix. The first feasibility answer pointed to a shared helper, and the first generated attempts failed or missed a duplicate-ID case. The final model source compiled unchanged after guidance. The same-context outcome gate now checks ID membership and multiplicity before expansion. [Contract review, intervention record and replay](experiments/registry-generation/evidence/timezone-available-ids-1/RESULTS.md)

The unchanged Commons Lang `FastDatePrinterTimeZonesTest` passed all 10,112 cases per fork in the baseline, stock, isolated candidate, combined candidate and recheck comparisons. Each of the six isolated and six combined seeded forks selected the alternate once. The subject sorts the IDs before consuming them. [Subject comparison and XML verification](experiments/registry-generation/evidence/timezone-available-ids-1/RESULTS.md#unchanged-subject-comparison)

That materialized-array follow-up is the unattended ISO-country run above. The TimeZone result remains an assisted development result with its own intervention record.

On the exact historical Commons Lang subject from Table III, the [GPU-backed locale order candidate](experiments/registry-generation/evidence/locale-campaign-1/RESULTS.md) passed 19 controls and failed the unchanged `testAvailableLocaleList` in 6/20 isolated and 6/20 combined NonDex executions. Stock reported 0/20 failures and the plain recheck passed. Both comparison modes failed exactly when one of the test's two `Locale.getAvailableLocales()` calls selected the alternate. The method falls outside the original paper's Table I models. The tested scope is Temurin 11.0.33+10 with the default providers. The generated candidate remains disabled.

The [GPU collector campaign](experiments/registry-generation/evidence/collector-campaign-1/RESULTS.md) completed the reviewed `Collectors.toList()` workflow on Commons IO. The local model's repaired source passed 19 registry controls. Unchanged tests recorded 69/190 isolated errors, 62/190 combined errors, and 0/190 with stock instrumentation. Every instrumented error reached the in-place sort, and 19/19 passed on both plain runs. The generated registry candidate remains disabled. [Coverage](NonDex.wiki/SUPPORTED-APIS.md#registry-extension-coverage-project-fork-not-stock-nondex)

The resumed screen found a separate `WeakHashMap.size()` dependency in the exact historical ReflectASM subject. Its GC-sensitive class-loader test failed in 3/6 clean controls and 2/6 seeded executions across two stock NonDex runs; the plugin excluded this clean-failing test from seeded failure attribution, although fresh Surefire XML records both seeded failures. A plain recheck passed. The Java contract permits weak-key counts to decrease as GC reclaims keys, while stock NonDex does not perturb this call or GC timing. See the [API census decision](search/API-CENSUS.md#reflectasm-weakhashmapsize-review) and [workflow evidence](search/API-WORKFLOW-RUN.md#december-2-reflectasm-weakhashmapsize). Raw receipts remain in the ignored results directory.

The GPU screen also surfaced `StackTraceElement.toString()` in Commons Lang. The exact JUnit test passes on the stock JDK 11, but fails when an isolated source patch emits negative line numbers in the string, a format choice permitted by the implementation-dependent API contract. Stock NonDex passed its clean controls and all three FULL seeds. A composed candidate/NonDex jar then ran the three seeds successfully through Surefire; all failed the target assertion at `-1` versus `-3` and recorded 15,359 shuffle invocations. This shows the permitted format variant exposes the test dependency with NonDex active, but does not attribute failure to a NonDex perturbation of this method. The initial model proposal was rejected and a guided correction was retained. See the [census decision](search/API-CENSUS.md#commons-lang-stacktraceelementtostring-review) and [workflow receipt](search/API-WORKFLOW-RUN.md#december-2-commons-lang-stacktraceelementtostring).

The expanded [cohort manifest](search/Evaluation-subjects.csv) pins all 21 named original-paper subjects plus Commons Collections, Gson, and Jackson Core. ActionGenerator was recovered at the exact commit through a fork. The compiler census combines all 24 inventories: 29,230 unique resolved owner/signature groups across 326,360 sites, and 27,130 unresolved sites. A fresh AssertJ inventory processed 4,880/5,137 tracked files (140,400 resolved and 539 unresolved calls); compilation failed due to an outdated Commons Lang `RandomUtils` dependency, so these results are partial and provisional. Historical, supplemental and focused JDK-contract GPU screens and one-API retries have completed; 17 retry outputs required manual rejection. Candidate adjudication and full workflow coverage across these groups remain substantially incomplete. The remaining 174 open-source subjects from the paper and the student submissions have yet to be recovered. [Campaign status and manual decisions](search/API-CENSUS.md#expanded-cohort-and-gpu-campaign)

The explicit CUDA loader path worked in the GPU-visible shell on job 3631042. The server on port 18081 reports healthy and serves `local-coder`; the resumed contract screens use this GPU endpoint. Screening responses and model errors are saved per batch for later review. The full API census, exact source/contract matching, candidate adjudication, and test execution remain in progress. [Census](search/API-CENSUS.md)

The GPU server launch on Lonestar6 job 3631042 exited before binding port 18081 because the loader could not find `libcudart.so.12`. The [TACC setup](TACC-SETUP.md#restart-on-a-new-a100-allocation) now documents the opt-in explicit loader path. The launcher reached `llama-server --version` with CUDA 12.8 and GCC 9.4 libraries. GPU offload still needs verification in the GPU-visible job shell.

The [API census](search/API-CENSUS.md) now defines the full-cohort pass for Commons Lang, Commons IO, AssertJ and Jimfs. The pinned AssertJ and Jimfs checkouts were restored, the scanner accepts nested source modules, and `search/build_api_census.py` groups erased overloads across subjects while retaining unresolved sites. Initial Jimfs counts are provisional. Inventory jobs and dependency bootstrap retries were started. The GPU endpoint on port 18081 still refused connections, so the new local-model evaluations have yet to start.

The [workflow feasibility follow-up](search/API-WORKFLOW-RUN.md#follow-up-implementation-feasibility) reproduced two stream failures with standalone Java 11 patches. An order-state guard followed by a two-element swap surfaced `testUnordered`, and forcing the sized sequential count to traverse surfaced `testPeek`. The ordered array test and plain four-test recheck passed. The report specifies the three registry subject cases and the generic hook changes needed to complete them. TCP and Unix-domain model sockets both returned `EPERM` in this session.

The [non-overlapping API workflow run](search/API-WORKFLOW-RUN.md) excluded the original paper's reflection and collection cases. It prepared five stream and collector API bundles and attempted Call 1 for each. The sandbox denied the loopback model connection before inference. Pinned stock NonDex passed all 22 selected Commons IO invocations on each of three FULL seeds. A fresh standalone collector replay again produced 7/19 sort errors, and the plain recheck passed all 22. Full generation and validation still require a reachable endpoint and target-specific fixtures and controls. The callback optimization case additionally needs a hook before traversal.

The December 1 [API assumption search](search/API-ASSUMPTION-SCOPE.md) starts with published NonDex and DexFix cases, then traces calls in the pinned Commons Lang and Commons IO sources. It identifies fixed array order after `unordered()`, version-specific callback expectations under `peek().count()`, and a second consumer that sorts a `Collectors.toList()` result in place. Reusing the standalone collector patch on unchanged Commons IO test sources produced seven errors at `PathUtils.toSortedList`; all 19 content-comparison invocations passed both plain runs. The stream cases have plain runs and source evidence. The explicitly unordered array case is a concrete candidate for a scoped stock-versus-perturbed experiment.

The untuned `java.io.File.list()` reconstruction is complete. Call 1 took two requests, recovered the five frozen contract groups and proposed the permitted ordering variation. Call 2 took one request and found a change point compatible with the pinned stock hook at the successful array return. Both stages also accepted a duplicate-count variation that conflicts with one name per directory entry. The saved Java 11 audit produced 24 choices with zero membership violations in each of three patched seeds. The first expansion attempt hit a tooling error from sibling fixtures. An isolated copy of the fixture allowed expansion using the original documentation and classification, and the replay command now isolates the fixture before preparation. [Score and evidence](experiments/registry-generation/RESULTS.md#untuned-filelist-stock-reconstruction).

For `java.nio.file.Files.list(Path)`, the third assisted branch produced `files-list-assisted-v3`. It reused the corrected contract and feasibility evidence. The assistant supplied the traversal state transitions and concrete Java guidance after the first two branches failed. The model's source compiled unchanged, passed **19/19** controls through NonDex, and is staged disabled in the project registry. A separate probe checked the exact first-pair swap, non-splitting traversal, and exception identity when close throws. Read-ahead still shifts when the synthetic second-read error becomes visible, and the tested scope is one sequential consumer of a stable default-filesystem directory. [Assisted generation and evidence](experiments/registry-generation/RESULTS.md#assisted-fileslist-generation-and-subject-comparison).

The unchanged Commons IO `IOBinaryOperatorStreamTest#testReduce` passed its plain baseline and recheck. Stock NonDex had **0/10** failures. The generated entry reproduced the expected assertion in **3/10** isolated and **3/10** combined executions. Each failure occurred when exactly one of the two listings took the alternate. The temporary A100 server was stopped. [Subject score](experiments/registry-generation/evidence/files-list-assisted-3/subject-score.json) · [Replay](experiments/registry-generation/README.md#replay-the-assisted-fileslist-subject-comparison).

The staged `hashtable-orchestrated-v1` entry has a reproduced admission blocker. A stable subclass inheriting `keys()` returned an enumeration unpatched, while the composed artifact called the subclass's throwing `size()` override before choosing a perturbation and propagated that exception. The payload also eagerly snapshots the original enumeration. Keep the entry staged and require an exact receiver guard and the subclass regression check for any revision. [Source review and probe](experiments/registry-generation/RESULTS.md#staged-hashtable-admission-review).

The pipeline now checks successful `File.list()` outcome pairs against the source-backed one-name-per-entry guarantee. The offline replay accepted the genuine permutation, flagged the duplicate-count proposal, and stopped the original classification before Call 2 without a model request. Both Call 1 runners save per-alternative diagnostics, and the downstream gate rechecks saved candidates. The original trial evidence is intact. The rule is scoped to same-directory listing membership and multiplicity. A held-out unattended evaluation and registry admission remain open. [Offline replay](Agent/tests/test_outcome_consistency.py) · [Rule and limitations](Agent/CONTEXT-PREPARATION.md#guarantee-coverage-and-duplicate-proposals).

The merged documentation work adds focused uncertainty guidance to the one-shot analyzer and preserves ten fixed-excerpt development iterations. The separate collector pilot recorded a Commons Lang failure under a manually authored JDK `Collectors.toList()` patch. The full collector model calls timed out or were truncated, and the standalone witness still needs independent contract review. [Documentation-loop results](Agent/evaluation/documentation-loop/RESULTS.md) · [Collector evidence](experiments/classifying-nondeterministic-specification/evidence/uncovered-tolist-20261201/RESULTS.md).

## Branch integration checkpoint (December 1, 2026)

The merge combines `aryan` commit `7fa7d16` and fetched `origin/main` commit `8fe84ea` in a separate checkout because the original checkout mounts `.git` read-only. Existing untracked `NonDex-pre-merge-20261201/` and `experiments/hashtable/` remain in the original checkout. The combined single-request prompt retains Aryan's conditional-guarantee and focused uncertainty instructions and main's prefilled passage table; batched analysis and the review-gated registry pipeline remain available. Historical results below describe their original revisions and were not rerun as part of this integration.

The combined workflow starts with the fixture-backed `Agent/extension_pipeline.py` for Hashtable or Files.list, optionally using batched classification. It carries eligible classification through source expansion and feasibility, pauses for review of the exact candidate, then generates and validates a registry payload. The older project inventory and standalone documentation analysis can investigate other APIs, including the collector witness, but are not automatically connected to arbitrary registry generation. See [workflow](Agent/WORKFLOW.md) and [pipeline commands](experiments/registry-generation/README.md#run-the-review-gated-pipeline).

## Pipeline checkpoint before the untuned trial

**Stopped at the user's request on December 1.** The fresh Files.list run is complete and ended at `generation_failed` after nine model requests. Call 1 incorrectly labeled six target prose rows containing guarantees as permissions. An assistant-reviewed correction retained the source-backed facts and cited the exact `DirectoryStream` ordering contract. Call 2 initially exceeded the 16K context budget at 18,685 prompt tokens. Removing the duplicate rejected classification from the inference prompt reduced it to 14,343 tokens while preserving the rejected output and its digest in the run evidence. Call 2 then passed feasibility and the digest-bound approval narrowed generation to a stable default-filesystem directory and one sequential consumer. [Pipeline and study artifacts](experiments/registry-generation/evidence/files-list-generation-1/).

Both generated responses used a package-private class, so the deterministic source gate rejected them before compilation. Both also omitted delegated close and allowed splitting despite the approved scope. The hand-written reference passed **19/19** controls with the tightened two-read and filesystem-guard assertions. Its synthetic fixture again showed that only the reordered stream surfaces a second-read error during the first `findFirst()`. This checkpoint contains no new generated Files.list subject run. The generator and batching regression suite passed nine tests, and the analyzer and contract-coverage checks passed. The temporary A100 server was stopped. [Detailed outcomes](experiments/registry-generation/RESULTS.md#bounded-fileslist-generation-and-next-trial).

This checkpoint queued the frozen `java.io.File.list()` stock reconstruction and a subsequent Files.list constrained helper or primitive-selection experiment. The current checkpoint records the later work. [Stock control replay](experiments/registry-generation/README.md#run-the-untuned-filelist-stock-control).

## Project standing

The project has a working selected-API proof of concept for unattended NonDex extensions. The pipeline connects contract extraction and proposal (Call 1), implementation feasibility (Call 2), and candidate generation. The reviewed static `String[]` primitive can supply the payload without Call 3 or a per-API probe; other behavior families may use model-written generation after approval. Deterministic tooling compiles and composes the payload, runs controls, and records subject results. Independent review gates enabling an entry.

| Evidence | What it establishes | What remains |
| --- | --- | --- |
| [Class ordering reconstruction](experiments/class-ordering/README.md) | A control for reconstructing behavior already available in stock NonDex. | Use it to benchmark reconstruction separately from adding API support. |
| [Staged Hashtable extension](experiments/registry-generation/RESULTS.md#lonestar6-resume) | A model-written payload from an assistant-reviewed contract exposed a real order dependency through the registry-enabled NonDex Maven goal. | Review the eager snapshot and subclass guard before enabling the entry. Measure how often Call 1 can supply the contract without correction. |
| [Staged Files.list extension](experiments/registry-generation/RESULTS.md#assisted-fileslist-generation-and-subject-comparison) | A model-written lazy wrapper passed the controls and exposed the expected Commons IO ordering failure through the NonDex Maven goal, with an assistant-reviewed contract and implementation guidance. | Independent review of the scoped wrapper, especially read-ahead error timing and documented thread safety. |
| [Unattended ISO-country extension](experiments/registry-generation/evidence/iso-countries-unattended-1/RESULTS.md) | A selected API fixture ran through model contract and feasibility review, deterministic payload generation, NonDex controls and unchanged subject tests without mid-run human help. | Automate API and test selection, evaluate a held-out API, and independently review admission. This subject showed no added flaky finding. |

The next research milestone is inventory-driven API and test selection followed by an independently reviewed evaluation on an API outside the tuned development cases. Record any manual corrections and effort at each stage. See the [experiment index](experiments/README.md) for the manual witnesses and model experiments.

## Presentation progress

### Hashtable demo ready

Use the saved run of `hashtable-orchestrated-v1` on the unchanged Commons Lang `StreamsTest#testOfEnumeration`. The assistant reviewed the contract after Call 1 missed required evidence and supplied approval before generation. Call 3 wrote the Java payload and size guard in one attempt. The tool compiled and composed the payload through the NonDex Maven plugin and passed **19/19 controls**. [Reviewed input](experiments/registry-generation/evidence/orchestrated-1/hashtable/reviewed-classification.json) · [Generated Java](experiments/registry-generation/evidence/orchestrated-1/hashtable/generation/attempt-1/src/java/util/HashtableKeysGeneratedOrder.java) · [Control report](experiments/registry-generation/evidence/orchestrated-1/hashtable/generation/attempt-1/validation/result.json)

| Subject stage | Expected ordering failures |
| --- | ---: |
| Plain baseline | 0/1 |
| Stock NonDex | 0/20 |
| Generated perturbation isolated | 12/20 |
| Generated perturbation with stock perturbations active | 12/20 |
| Plain recheck | 0/1 |

Each NonDex stage ran ten seeds across two Surefire configurations. All recorded failures came from the assertion at `StreamsTest.java:246`, which expected `[OneOne, TwoTwo]` and got `[TwoTwo, OneOne]`. This is one known order dependency reproduced under the generated extension. The saved log is enough for the demo. A fresh subject replay uses Java and Maven and took about 6 minutes 21 seconds across all five stages in the recorded run. [Assertion log](experiments/registry-generation/evidence/resume-1/hashtable-subject/registry-isolated.log) · [Subject results and timings](experiments/registry-generation/evidence/resume-1/hashtable-subject/result.json) · [Replay command](experiments/registry-generation/README.md#replay-the-hashtable-demo)

### Files.list preliminary result

On the same pinned development reference, Call 1 evidence coverage improved from **5/11 → 6/11 → 8/11 → 11/11** across v16–v19. The number of invalid fact quotations was **1 → 2 → 0 → 0**. The fresh v19 pipeline run completed feasibility assessment and paused before generation after **seven model requests**. Those checks measure source evidence and fact kinds. The model's ordering rationale still needs to be tied to the pinned `DirectoryStream` contract. A hand-written wrapper control showed that the first `findFirst()` can surface an I/O error from the second read. Use that observation to explain the next work on resource closure, read-ahead, and thread-safety scope before generating a new payload. [Call 1 results](experiments/registry-generation/RESULTS.md#lonestar6-resume) · [Feasibility record](experiments/registry-generation/evidence/resume-1/files-pipeline-v19/candidate-for-review.json)

### A100 profiling

| Call 1 wall time | v13 single request | v16 batched, one slot | v16 batched, four slots | Reduction within v16 |
| --- | ---: | ---: | ---: | ---: |
| Hashtable | 15.5 s | 22.0 s | 16.1 s | 27% |
| Files.list | 26.5 s | 32.7 s | 24.1 s | 26% |

The matrix ran on one A100 40 GB with one measurement per configuration and excludes server startup and model loading. Four slots reduced elapsed time for the same v16 batching strategy. The single-request v13 prompt did different work and was faster on Hashtable. The matrix measures Call 1, while the Hashtable subject timing measures the separate Java/Maven execution phase. [Full matrix](experiments/call1-batching/README.md#lonestar6-gpu-matrix-december-1-2026) · [Per-request timings](experiments/call1-batching/evidence/gpu-matrix-1/timings.json)

## Resume after restarting Lonestar6

Open the same checkout at `$WORK/software-testing-final-project` and run `git status --short --branch` and `python3.11 Agent/project_paths.py`. Use the [current checkpoint](#current-checkpoint) for task order. Keep this checkout when changing nodes. The tool bundle is in sibling `$WORK/testing-tools/`. Model weights, the CUDA build, subject checkouts and full run outputs are under the repository's ignored paths on `$WORK`. The staged Hashtable registry contains absolute paths to its payload and evidence. [Setup and artifact locations](TACC-SETUP.md).

Restart the model server for fresh model work using the [A100 restart commands](TACC-SETUP.md#restart-on-a-new-a100-allocation). To stage a run for eventual generation, use a fresh output directory and the default ten-request budget. The seven-request feasibility runs used their budget through Call 2. Generation requires approval tied to the exact candidate and evidence. [Pipeline command](experiments/registry-generation/README.md#run-the-review-gated-pipeline).

## Latest work and immediate next step


- **Commons CLI P06 `String.toLowerCase()` (December 2):** resolved both `OptionsTest#testToString` calls. The local model's first answer contradicted itself; after a guided correction, it held the default locale fixed and rejected a same-state alternative/payload. The one-test subject passed plain and stock NonDex clean plus three FULL seeds in `en` and `tr_TR`, followed by plain rechecks. Surefire confirms the Turkish fork locale. JDK 11 required Java 8 compiler flags, skipping the old Animal Sniffer check, and disabling JaCoCo 0.7; subject files and POM were unchanged. This brings traced sites in the census `String.toLowerCase()` group to 16/54 (P03, P14, P06); 38 remain. [Workflow evidence](search/API-WORKFLOW-RUN.md#december-2-commons-cli-p06-stringtolowercase-sites) · [Census record](search/API-CENSUS.md#december-2-commons-cli-p06-stringtolowercase-sites).


- **AssertJ P14 `String.toLowerCase()` (December 2):** traced all 13 P14 call sites (two production, eleven test helper calls). Directed `local-coder` to read the Java 11 locale contract with exact `SoftProxies`/`Strings` call sites and tests; corrected its inconsistent first answer (“no same-state alternate” but “payload required”) and answered its test-scope questions. Focused 26-test runs passed plain and with stock NonDex clean plus three FULL seeds in both `en` and `tr_TR`; final plain rechecks passed. Surefire XML confirms Turkish fork properties. No payload was warranted because locale changes are environment changes, not same-locale alternatives. The temporary unrelated AssertJ test-source exclusion was restored and hash-verified. This closes 13 P14 sites; the `String.toLowerCase()` group has 54 sites across 14 projects and 38 sites remain unreviewed. [Workflow evidence](search/API-WORKFLOW-RUN.md#december-2-assertj-p14-stringtolowercase-sites) · [Census decisions](search/API-CENSUS.md#december-2-assertj-p14-stringtolowercase-sites).


- **String locale-axis follow-up (December 2):** directed the local GPU model to review the Java 11 `String.toLowerCase()` contract against the exact Joda-Time P03 `ZoneInfoCompiler.parseYear` calls and `TestCompiler` fixture. The model rejected a same-locale alternative; its custom-locale caveat was checked by running the focused 7-test class in `en` and `tr_TR` and verifying Surefire's forked-JVM locale properties. Plain runs, stock NonDex clean runs, and all three stock FULL seeds passed in both locales. No payload was warranted because the contract gate found no same-environment legal perturbation. The old subject POM required a temporary focused execution POM on JDK 11; subject source and checked-in POM were unchanged. This closes only one P03 site; the census `String.toLowerCase()` group has 54 sites across 14 projects and remains open. [Workflow evidence](search/API-WORKFLOW-RUN.md#december-2-joda-time-stringtolowercase-site) · [Census disposition](search/API-CENSUS.md#december-2-joda-time-stringtolowercase-site).

- **New Commons Lang collector witness (December 1):** a source-based search identified `MethodUtils.getMatchingAccessibleMethod` sorting a `Collectors.toList()` result. A coding-assistant-authored JDK 11 unmodifiable-list variation preserved order and nulls in direct sequential/parallel controls. The unchanged `MethodUtilsTest#testInvokeMethod` passed baseline, failed at that sort with `UnsupportedOperationException`, then passed the unmodified recheck; class loading confirmed the modified collector. An earlier ClassUtils test passed under the same variation. A second manually authored unmodifiable `Collectors.toMap` variation preserved simple contents/duplicate-key controls; its targeted ClassUtils test passed baseline, perturbed, and recheck, so it found no failure in that scope. The initial offline build lacked a Rat plugin; after dependency retrieval, the same outcome was reproduced on freshly compiled JDK 11 subject binaries. After rebuilding audited stock NonDex for Java 11 in an isolated repository, two clean and six instrumented target executions passed across three seeds; the first installed-plugin attempt failed because it targeted Java 21. This is a scoped witness, not model-discovered behavior, general contract proof or NonDex integration; independent contract review is needed. [Evidence](experiments/classifying-nondeterministic-specification/evidence/uncovered-tolist-20261201/RESULTS.md). The full `toMap` LLM response reached the 4,096-token limit and was rejected: its incomplete prefix recognized unspecified mutability and duplicate-key exceptions but also labeled an implementation note a permission and supplied three rather than two outcomes. The first full `toList` call timed out; its longer retry was truncated at 4,096 tokens. The unvalidated prefix did propose modifiable versus unmodifiable lists and encounter-order preservation, but mislabeled no-guarantee statements as permissions and left missing information empty despite 16 gaps. Neither response is accepted by the workflow.

- **Main integrated; focused-review objective (December 1):** `aryan` was fast-forwarded to `origin/main` at `c6fe778` and the saved local analysis work was restored; the handoff conflict retained both histories. The original `NonDex/` submodule checkout, including its pre-existing untracked `?/` directory, is preserved at `NonDex-pre-merge-20261201/`; upstream now tracks its modified NonDex as ordinary project files. Fetch initially reported an unavailable historical submodule object, but the subsequent pull with recursive submodule fetching disabled succeeded. The v14 analyzer prompt asks for a specific unresolved passage, affected scope and reviewer question; this refinement has not yet been live evaluated and free-text validation cannot ensure a useful question. Local analysis, coverage, selection, reviewed-input, loop and pipeline tests passed. The upstream helper and transformation feedback tests passed with the local JDK and ASM 9.7; their transformation test now accepts the same tool-path overrides. The project NonDex was rebuilt on Java 11 with build tests skipped, then all 17 registry composer tests passed after adding a test-only Java-home override. Next: analyze uncovered API calls in the Commons subjects, review conditions and attempt controlled subject perturbations; report failures and inconclusive results separately.

- **Lonestar6 resume verified (December 1):** completed the staged Hashtable subject comparison. Files.list v18 and v19 passed quotation validation using numbered source spans. With the same revised pinned reference, v16/v17/v18/v19 covered 5/11, 6/11, 8/11 and 11/11 requirements. The revised reference treats `NotDirectoryException` as an optional subtype. An initial Call 2 preflight stopped because the 15,053-token prompt plus the default output allowance exceeded 16K. The same source packet and a 1,200-token allowance completed Call 2. [Evidence and scope](experiments/registry-generation/RESULTS.md#lonestar6-resume).

- **Review-gated pipeline verified (December 1):** `Agent/extension_pipeline.py` connects the two fixture-backed APIs through Call 1, source expansion, Call 2, and generation with a shared ten-request cap. Generation requires explicit approval bound to the candidate and stage artifacts. Live Files.list v16 and v17 stopped at quotation validation. Reviewed Hashtable input resumed through live assessment and generation, with a mismatched approval rejected and the accepted payload passing 19/19 real NonDex controls. The run used three model requests and left its registry staged locally. [Commands](experiments/registry-generation/README.md#run-the-review-gated-pipeline), [evidence](experiments/registry-generation/RESULTS.md#review-gated-pipeline-and-fileslist-primitive).
  - **Files.list:** the opt-in v17 target-prose profile recovered evidence for laziness but still missed or mistyped required facts. Tightened reference checks found 6/11 versus 5/11 for the v16 comparison. The hand-written first-pair swap passed 19/19 controls, including close before traversal and exception identity. The new synthetic test confirmed that lookahead can expose a second-read I/O error during `findFirst()`. The runtime scope remains a single sequential consumer on the default filesystem.
  - **Follow-up:** the Lonestar6 resume completed the fresh Commons Lang comparison and improved Files.list extraction. Files.list generation and independent review remain open.

- **Default generation design clarified (December 1):** Call 1 handles contract analysis, Call 2 assesses feasibility, and Call 3 generates the payload. Deterministic checks and one conditional repair from tool diagnostics follow. The separate Class model review labeled Call 4 remains historical. Independent review still gates enabling an entry. [Design and budget](PROJECT_OVERVIEW.md#6-control-request-counts-and-retries).

- **First live v16 matrix finished for Hashtable and Files.list (December 1):** on one Lonestar6 A100, four-slot v16 took 16.1 / 24.1 s versus 22.0 / 32.7 s for sequential v16 and 15.5 / 26.5 s for single-request v13 (Hashtable / Files.list). The 1- and 4-slot outputs passed the original structural checks. Both 2-slot outputs failed quotation checks. Every v16 run identified ordering freedom, but required facts were missing and the four-slot Files.list output proposed including self/parent links in conflict with the Javadoc. The source-pinned post-run checks found evidence for at most 2/7 Hashtable and 6/11 Files.list reference requirements. These are evidence checks, with independent reference review still pending. The gate now accepts a designated linked/inherited source symbol and an expected fact type. The coverage and analyzer checks and 8 batching/generation tests passed. [Matrix, timing, and reference reports](experiments/call1-batching/README.md#lonestar6-gpu-matrix-december-1-2026).
  - **Files.list GPU generation retry:** the explicit lazy-wrapper instructions were supplied through reviewed input. The first response reached the 3,000-token cap. The repair contained locking that the source policy rejects, along with full directory materialization and swallowed close exceptions. The run exhausted its two-request budget before compilation. No entry advanced to composition or admission. [Generation evidence and independent review topics](experiments/registry-generation/RESULTS.md#fileslist-gpu-retry).
  - **Next:** improve extraction of contract-bearing prose and distinguish required behavior from optional exceptions and read-ahead permissions. Use the new references to check the next live results. For Files.list, evaluate a bounded reorder primitive after review of its laziness, I/O timing, closure and documented thread safety. Keep staged entries disabled until independently reviewed.

- **Lonestar6 setup verified (December 1):** The `testing-tools/` bundle was copied from mario beside the repository. The Temurin 11 `lib/modules` and `lib/src.zip` hashes match `REGISTRY.json`, and all five stock NonDex JARs match their checksum manifest. Both submodules and Apache subject checkouts are at their pinned revisions, and the archived Call 1 bundles are staged under `experiments/registry-generation/build/docs-v2/`. The optional Temurin 21 tool path for older experiments is absent.
  - **Java checks:** the offline NonDex reactor installed `2.2.5-registry-SNAPSHOT` into the copied Maven repository and passed all 10 Maven plugin integration tests. All 38 tests in the registry composer, pinned companion, batched Call 1, and registry generation smoke suites passed.
  - **GPU check:** the pinned Qwen GGUF was downloaded from Hugging Face and passed SHA-256 verification. The pinned llama.cpp built on the A100 node with CUDA 12.8 and architecture 80. The upstream prebuilt web asset bundle failed validation, so the local CMake build uses `-DLLAMA_USE_PREBUILT_UI=OFF`. A loopback smoke request passed and the verbose startup log confirmed 49/49 layers on one A100 40 GB. Local evidence is under `local-llm/logs/tacc-gpu-smoke-oqw6qkvt/` (ignored by Git). The smoke server was stopped. The timing matrix and live v16 classifications remain next.

- **Batched Call 1 v14–v16, portable paths, TACC guide (December 1):** `Agent/batched_call1.py` splits Call 1 into ~8-passage extraction batches plus one proposal request.
  - Hashtable, CPU, sequential results ([experiments/call1-batching](experiments/call1-batching/README.md)):
    - `v14`: 622 s, 30 padded facts, rejected.
    - `v15` (facts nested in schema-checked rows, navigation tags handled deterministically): 311 s, gate **passed**, but by labeling five real requirements background; only 2 of the 7 reviewed facts.
    - `v16` (contract tags must carry facts): implemented and tested offline, not run live.
  - The sequential-versus-parallel timing measurement (`run_matrix.py`) has not been run; it is planned for a TACC GPU node.
  - Tool paths now resolve from `../testing-tools` or `PROJECT_TOOLS` (`Agent/project_paths.py`), and llama.cpp can be built with CUDA (`GGML_CUDA`, `BUILD_DIR`, `GPU_LAYERS`).
  - **Start here on TACC:** [TACC-SETUP.md](TACC-SETUP.md) covers what to copy, the CUDA build, running on a compute node, what to check, and the ordered next steps (GPU timing matrix, live `v16`, reference records, Files.list generation options, review).

- **First model-written registry entry works end to end; Files.list does not yet (December 1):** `Agent/generate_registry_entry.py` lets the local model write a registry entry's alternate behavior and guard. Deterministic tooling owns method resolution, stock-overlap check, gates (guard applicability, a source policy against randomness, clocks, IO, reflection, threads and recursive calls), compilation, NonDex composition and the controls, with one repair from real diagnostics. The probes were generalized to contract-level checks that assume no specific order; they still pass the hand-written entries.
  - **Call 1 changes:** relevance policy v2 (links inside returned-type docs are not expanded) and prompt `v13` (prefilled passage table plus server-enforced JSON schema). Passages fell from 56 to 34 (Hashtable) and from 87 to 44 (Files.list), every passage was accounted for, and nothing was cut off. Both still fail the coverage gate on cross-references and labeled-but-unextracted promises, so generation used assistant-reviewed inputs built from the model's `v13` output.
  - **Hashtable:** the model's first request passed all gates and 19/19 controls, with guard ≥ 2 keys and a reversal. Through `mvn nondex:nondex`, unchanged Commons Lang `StreamsTest#testOfEnumeration` failed **12/20** (isolated and combined; stock 0/20) with the expected assertion. That is identical to the hand-written entry. It is admitted to `REGISTRY.json` as `hashtable-keys-generated-v1`, disabled, `generated_controls_passed_requires_review`.
  - **Files.list:** three runs and five requests, no working payload (a cut-off loop, a no-op, eager non-closing streams, a compile error, an unchanged order). No hand-written code was substituted. Generator fixes made during the runs (v2: unusable responses use the repair; v3: only applicable guards offered, `java.io` exception types allowed) are recorded.
  - Results: [experiments/registry-generation/RESULTS.md](experiments/registry-generation/RESULTS.md). Zero hand-written payloads sent to the model; the reviews are the assistant's, not independent human review.
  - **Next:** steps 3 and 4 below (batched Call 1, then measure parallel against sequential speed); then Files.list options (explicit lazy-wrapper requirements, a reviewed lazy-reorder primitive, or a stronger model).

- **Planned next steps for Call 1 (recorded December 1, at the user's request; not yet implemented):** live Call 1 on the two new targets fell short. `Hashtable.keys()` failed the coverage gate: 56 passages, 50 accounted for, 3 facts, and "returns an enumeration of the keys" labeled a permission. `Files.list(Path)` hit the 4,096-token output limit while still accounting for unrelated linked passages. Two changes are being implemented first: (1) less irrelevant linked documentation, and (2) a prefilled passage table with schema-constrained output. If Call 1 still falls short after those, the next steps are:
  3. **Split Call 1 into batched requests:** classify passages and extract facts in batches of about 8 passages, then make one proposal request over the collected facts. Batches are independent, so they can run concurrently on a multi-slot server (`--parallel N --kv-unified-per-slot 16384`).
  4. **Measure, don't assume, that parallel execution is faster.** On identical inputs, compare: the current single-request Call 1; batched Call 1 run sequentially on 1 slot; and batched Call 1 on 2 and 4 slots. Record wall-clock time, prompt and generation tokens per second, per-request latency, machine load, and output differences, since batching can change outputs even at temperature 0. Adopt parallel slots only if the measured end-to-end time is actually lower on this shared CPU machine, and record the slot count and batch size with every run.

- **NonDex is now a tracked project directory, not a submodule (November 30):** at the user's request, `NonDex/` was imported as ordinary files from local branch `registry-extensions` (`1c5f015`). All 233 tracked files are blob-identical, including two JARs that upstream force-tracks. [NonDex/LOCAL-COPY.md](NonDex/LOCAL-COPY.md) records the upstream base `f1f407c`, the project commits `c9bcd54`/`1c5f015`, and the generic-only change rule. No fork or `.gitmodules` entry is needed; the old branch history remains in the local `.git/modules/NonDex`.
  - **Tooling:** nothing reads NonDex's Git revision any more.
    - `nondex_registry.py` and `run_subjects.py` record the project commit, a tracked-change flag and a content digest of `NonDex/`.
    - The v1 companion verifies the pinned stock JARs by hash (backed up in `../testing-tools/nondex-stock-f1f407c/`, configurable as `PROJECT_STOCK_NONDEX_JARS`), so its 13 tests run again.
    - `prepare_context.py`'s existing-support check matches NonDex source content against recorded stock-equivalent audits. This also fixes a regression: since `c9bcd54`, the check had reported coverage as unknown, because the registry change edited three audited sources.
  - **Verified on the committed tree `3a8804c`:**
    - The verifier reproduced the stock audit exactly on Java 8 and 11, with 92/92 upstream tests passing; the results are archived as `NonDex.wiki/verification/java{8,11}-registry-results.json`.
    - The Maven build and install from the plain folder succeeded with 0 checkstyle violations.
    - The `prepare_context` integration test passes (Class selector covered), as do the 17 composer tests, the 13 v1 tests, the Files.list suite (19/19) and a fresh Commons IO subject run (stock 0/10, registry isolated and combined 3/10 each).
  - **Next:** independent review of the two new entries, then LLM-produced registry entries for uncovered APIs. Nothing has been pushed.

- **NonDex now consumes the external registry; two uncovered APIs expose real order dependencies through `mvn nondex:nondex` (November 30):** at the user's direction, NonDex may change *generically* to read our registry, while per-API behaviors stay in the registry. The NonDex submodule now points at fork branch `registry-extensions`: code commit `c9bcd54` plus docs commit `1c5f015`, version `2.2.5-registry-SNAPSHOT` so the stock `2.2.5-SNAPSHOT` artifacts in the shared Maven repository stay untouched.
  - **What the fork adds:** `-DnondexRegistry` / `-DnondexRegistryCandidates`; `RegistryComposer`, which validates entries, transforms only the exact target method, generates one entry class per extension, and writes a separate content-addressed JAR so the stock JAR and MD5 cache are never touched; and `ExtensionRuntime`, which evaluates the guard, makes a seeded choice via the public shuffle on two markers, falls back to stock, and writes per-extension counters to `<execution>/extensions`.
  - **Project side:** [REGISTRY.json](Agent/contracts/extensions/REGISTRY.json) (`nondex-registry-1`) holds four disabled entries: the fixture Class entry, a Commons Lang-scoped Class variant, and new `hashtable-keys-reversal-v1` and `files-list-first-pair-swap-v1` entries whose payloads were assistant-authored from the manual witnesses. [nondex_registry.py](Agent/nondex_registry.py) packages payloads, drives NonDex's composer and runs the control suites. Design is [PROJECT_OVERVIEW §8](PROJECT_OVERVIEW.md#8-integrate-through-an-external-registry-consumed-by-nondex).

  **Verified:**
  - Without a registry, the fork's instrumentation matches stock 31/31 entries. The wiki coverage verifier reproduced the pinned audit exactly on Java 8 and 11, with all 92 upstream tests passing.
  - The Class suite passes 23/23 on NonDex's composer, with decision traces identical to v1. The Hashtable and Files.list suites pass 19/19 each, and 17 composer admission/determinism tests pass.
  - Through the real Maven goal with 10 seeds, unchanged Commons Lang `StreamsTest#testOfEnumeration` failed **12/20** executions with the Hashtable entry (stock: 0/20), and unchanged Commons IO `IOBinaryOperatorStreamTest#testReduce` failed **3/10** with the Files.list entry (stock: 0/10). Both also fail with `nondexFilter` isolated to the target API. The failures are the same assertions as the manual witnesses (`StreamsTest.java:246`, `IOBinaryOperatorStreamTest.java:102`), and baseline and recheck pass. For Files.list, failure occurred exactly when one of the two listings took the alternate.
  - The Class reconstruction activated about 85 times per execution on `MethodUtilsTest` (68 tests) with no failures.
  - Zero model calls. [Results](experiments/registry-extensions/RESULTS.md), [evidence](experiments/registry-extensions/evidence/).

  **Limits:** the payloads, guards and controls are coding-assistant authored and reviewed, with no independent human review, and all entries remain disabled. Scope is Temurin 11.0.33+10, `java.base`, focused tests, and a binary choice. The v1 companion is preserved but requires NonDex at `f1f407c`; its 13 tests pass there and skip otherwise. *(Superseded by the entry above: NonDex is now tracked directly, so no fork needs to be published.)*

  **Next:**
  1. ~~Publish the fork~~ (superseded: NonDex is tracked directly).
  2. Get independent review of the two new entries before enabling them.
  3. Update coverage claims as reviewed.
  4. Connect the LLM pipeline so that a proposal for an uncovered API produces a registry entry and payload (the transformation-only route), instead of an assistant-authored payload.


- **External registry planner/composer and staged runtime validation implemented (November 30):** `Agent/extension_registry.py` now provides deterministic `plan`, `build` and `validate` commands. It verifies disabled explicit candidates, pinned JDK/NonDex/source identities and bound contract/source/execution evidence; inspects actual stock hooks; compiles the accepted transformation unchanged; generates the guard/NonDex-choice adapter; and emits a separate augmented artifact. Class reconstruction explicitly replaces one exact stock hook. The other 30 stock artifact entries are byte-identical and traces of the other 138 Class methods are unchanged. The pinned NonDex submodule and existing artifacts remain unmodified. Zero LLM calls were made.

  **Verified:** 23 isolated runtime cases passed, including same-JVM original/reversal/original witness, contract/copy/bridge/empty controls, both security-denial branches, production-disabled and out-of-scope stock fallback, filter/range exclusion, unrelated stock field hooks, and FULL/ONE replay for three seeds with two repetitions. Two final builds from one plan produced identical JAR bytes. A later fresh plan/build/validate rerun (`build/registry-4/`) passed all 23 cases again. Its JAR differs only in the embedded plan fingerprint, because stock NonDex instrumentation writes current ZIP timestamps; entry contents are identical. All five class-ordering evidence manifests (489 entries) were rechecked against their hashes, and the 13 companion tests were rerun and passed. Thirteen admission/real-bytecode tests passed. The offline upstream common/instrumentation Maven reactor succeeded; its two instrumentation tests were skipped. All 361 prior evidence-manifest entries are unchanged. Earlier filter-prefix and security-fixture dependency-loading failures are preserved separately; both were harness corrections without model calls or payload changes.

  [Full results and limitations](experiments/class-ordering/REGISTRY-RESULTS.md), [verification](experiments/class-ordering/evidence/registry-1/verification.json), and [commands](Agent/README.md#external-registry-planner-and-composer-v1-pinned-nondex). The local final run is `experiments/class-ordering/build/registry-3/`; archived receipts, sources, validation outputs and small artifacts are in `evidence/registry-1/`. This is existing-support reconstruction under pinned Java 11, with a Class receiver guard and a single Class execution suite. The accepted payload remains the initial Qwen transformation; tooling/controls and prior source review are assistant-authored. The external entry remains disabled, selected only via `--candidate`, and automatic status is `integrated_controls_passed_requires_review` with no production admission. **Next:** review the staged artifact and build a companion launcher for a real subject test run; stock Maven NonDex goals still do not consume the registry. Then select genuinely uncovered coverage and add the necessary deterministic templates/controls. No claim of independent human review, concurrent/general-JDK validation or new API coverage.

- **External NonDex integration stage designed; no NonDex changes (November 30):** the user requested an external list of alternate behaviors with no per-API changes inside NonDex. [Integration design](PROJECT_OVERVIEW.md#8-integrate-through-an-external-registry-consumed-by-nondex) (since revised to a registry-enabled NonDex fork) now chooses a project-owned companion builder/launcher around unchanged pinned NonDex source/runtime. It consumes registry entries and reviewed payloads, builds stock instrumentation, composes new exact-signature hooks or explicit stock-hook replacement, and launches one augmented module patch. It preserves unrelated built-ins and rejects implicit double perturbation. The existing instrumenter/standard selectors are hard-coded; the stock Maven goals prepare/use their own default instrumentation path, so merely passing a registry or `nondexJarDir` is not native support. The first integration uses a companion launcher; a later separate Maven plugin or generic upstream hook can add convenience without per-API edits.

  [Disabled design-only Class entry](Agent/contracts/extensions/CLASS-ORDERING.example.json) references the actual unchanged generated transformation, standalone source review and execution hashes; integrated evidence is explicitly absent. A proposed fresh two-marker call through public `ControlNondeterminism.shuffle` would provide seeded original/alternate choices with existing mode/filter/range/counter handling. That runtime bridge, bootstrap behavior, filter attribution and counter semantics are not verified yet. The design covers conflict/disable behavior, module loading, cache identity, admission and integrated controls. **Next implementation:** a deterministic registry planner that resolves the Class target and prints its explicit stock-hook replacement, then staged artifact composition and seeded validation. No loader, builder, launcher, integrated result, new model call or new API coverage was added in this design step. NonDex submodule remains unchanged; earlier uncommitted work is preserved.

- **Deterministic guard/counters and unchanged Qwen transformation validated (November 30):** the new `--transformation-only` route generates only `ClassOrderingTransformation.perturb(Method[])`. The exact package guard, counters, enable switch and interception are deterministic, frozen tooling. The initial Qwen source passed direct transformation, adapter boundary, API contract and security controls. An old cross-JVM order recheck then exposed a harness flaw: unspecified method order was being treated as stable between JVMs. The controller unnecessarily issued a repair request; it was cancelled before a response. The original run remains `inconclusive_harness_failure`. The harness now uses one JVM for disabled baseline / enabled perturbation / disabled recheck and runs the existing `Controls.order` consumer unchanged. A replay of the original generated bytes passed all controls, with zero further model calls. Final assistant source review records `behavior_validated_for_scope`. Exactly two requests issued: one completed (7,806 prompt / 250 completion tokens, about 169 seconds server time) and one cancelled; no completed repair or edited generated code. [Results, ownership and evidence](experiments/class-ordering/QWEN-TRANSFORMATION-RESULTS.md).

  **Policy and validation:** use deterministic tooling for selection, collection, instrumentation, counters, builds, controls and budgets; reuse reviewed primitives rather than asking for reversal repeatedly. Model calls remain for unresolved contract reasoning or new implementation. Transformer and baseline failures now stop as inconclusive tooling issues, not model repair requests. Real-compiler fake-model transformation tests verify no-op rejection, one repair, deterministic adapter isolation and paired/API/security controls. Existing generation and provenance regressions pass; all 251 previous evidence hashes remain unchanged. The server was stopped. **Next:** staged seeded NonDex reconstruction with activation/disabled/replay/regression checks; the Class API is already supported, so no new coverage is claimed. This standalone, assistant-reviewed result is not completed integration, independent human validation or general contract-discovery success. Original 19 facts and prior Call 2 were reused; no new Calls 1/2 were made.

- **Contract review and helper-only bounded loop implemented; live attempt rejected (November 30):** [contract review](experiments/class-ordering/CONTRACT-REVIEW.md) freezes Java 11 fixture-only successful-return reversal with 19 typed facts, separate security-denial branches and 41 accounted passages. All ten implementation excerpts match the pinned source archive. This is assistant-reviewed development input; no independent human validation or new Call 1/2 is claimed. `Agent/helper_feedback.py` generates only the helper, compiles unchanged output, runs direct controls before deterministic instrumentation/API/security/recheck controls, and permits one repair from actual diagnostics. Automatic checks cannot bypass separate source review. The live Qwen initial and repair helpers compiled but both used the same incorrect `orderfixture` prefix, including `orderfixturex`; both were rejected by direct controls before instrumented execution. Exactly two new model requests, about 270 seconds, no code edits/reference substitution/third request. [Results and complete evidence](experiments/class-ordering/QWEN-HELPER-RESULTS.md). The generated-helper milestone remains incomplete.

  **Validation and feedback improvement:** fake-endpoint tests with real compilation/runtime cover initial compiler failure, one successful diagnostic-driven repair, direct/instrumented/security checks, wrong-behavior rejection, compile-only isolation, source tampering, frozen evidence and request-budget exhaustion. Legacy generation/coverage/reviewed-input checks passed; the 164 historical manifest entries remain unchanged. After preserving the live run, the scope diagnostic was improved to show receiver/expected/actual values and the request now quotes the exact `"orderfixture."` literal. A replay of unchanged failed output confirms the clearer diagnostic; no new live request tested that improvement. Original v1 and current v2 tooling are separately preserved. The server was stopped. **Next:** one fresh bounded run using the clarified interface/diagnostics; only accept after full controls and source review. Keep the guard/counters deterministic if this remains a distraction, and defer seeded NonDex integration until a helper passes. No new coverage is claimed.

- **Integrated Aryan's contract work with the local generation milestone (November 30):** preserved `origin/aryan` and its original commit/report, contract reasoning workflow, benchmark/probes and classification attempts 6–9. Local main now combines these with the Class reference and failed Qwen generation evidence; historical raw artifacts and runner snapshots are unchanged. Fresh classifications and newly prepared reviewed inputs require typed facts and two outcomes. `--reviewed-input` alone does not bypass that schema; explicit `--legacy-reviewed-schema` permits replay of older reviewed records while retaining quotation, coverage and provenance gates and recording the legacy policy in new outputs. The Class input preparer now emits typed facts/outcomes. All source facts are retained downstream, but only applicable guarantees impose obligations. See [contract workflow](Agent/CONTRACT-REASONING.md) and [recorded next steps](PROJECT_OVERVIEW.md#immediate-next-steps-generated-helper-with-bounded-feedback).

  **Merge validation:** analyzer/classification, coverage, reviewed-input/default-schema and explicit historical replay checks passed; generation/review provenance and budget checks passed; both benchmark/probe test files passed. Documentation-selection checks, real generated-source compiler diagnostics and the Java 11 documentation/conditional-expansion integration test passed. Fresh Class reviewed preparation passes the current schema. All 56 reference and 108 Qwen manifest entries match their original hashes, and Aryan's raw JSON/experiment evidence remains byte-identical. No new live model calls or claimed perturbation successes were added.

  **Next priority:** implement a helper-only Qwen generation mode with deterministic reviewed interception, compile unchanged output, run direct and instrumented-path controls, and allow one preserved repair using concrete diagnostics. Accept only within the reviewed scope after checks pass. The current two-file generator is retained as the historical experiment; the automatic helper loop is not implemented by this merge. Broader extraction, stronger-model and agent comparisons remain follow-ups. Aryan's analysis improvements and this implementation experiment are complementary; the milestone ordering is a deliberate prioritization. Later dated updates below supersede earlier plans; “no Call 2/perturbation” in the independent classification attempts refers only to those rejected attempts.

- **Qwen Calls 3 and 4 executed; full generated patch failed after one repair (November 30):** [Qwen results](experiments/class-ordering/QWEN-RESULTS.md) preserve four new local requests, unchanged output and isolated diagnostics. Initial generation omitted the transformer and used the wrong package prefix; its helper compiled but failed the new boundary control. The first critic falsely accepted it and omitted one guarantee row, so validation rejected that review. The single repair returned both files and fixed the helper, which compiles and passes direct controls. The generated transformer compiles but fails with `NoSuchFileException: java/lang/Class.class`; source review also finds a scalar instead of array descriptor, a latent operand-stack error, wrong output-path handling and missing hook-count checks. The final critic again accepted it, now with all 18 rows; the normal harness still failed at transformation before any patched JVM. No Qwen Java source was edited, no reference source supplied or substituted, and no second repair or NonDex integration attempted. `Agent/code_perturbation.py` now records generation/review/repair, exact source extraction, failed-response evidence, provenance and a bounded shared ledger. `run.py --generation` evaluates unchanged model files; `--compile-only` permits diagnostics without transformer/patched execution. New endpoint/real-compiler tests and the expanded reference runtime controls passed. Exact transcripts, source and logs are in `experiments/class-ordering/evidence/qwen-1`. **Next recommendation:** use deterministic reviewed instrumentation and evaluate Qwen-generated behavior helpers separately. The passing reference patch remains a reference, not evidence that Qwen generated a working full patch.

- **Reference patch and next model stage clarified (November 30):** the coding-assistant-authored Class helper/ASM hook is a reference implementation and control-harness check. Qwen Calls 1 and 2 have run; Call 2 used explicit assistant-reviewed corrections. Qwen Call 3 (code generation) and Call 4 (code review) have not run. **Next priority:** generate candidate code with Qwen from the reviewed proposal, guarantees, original documentation/source and interface requirements, withholding the reference patch. Save unchanged output, review it and run the existing controls; record any repair separately. Execution of the reference patch does not demonstrate Qwen-generated-code success. This supersedes treating generation as optional before further integration. [Pipeline breakdown](PROJECT_OVERVIEW.md#model-calls-and-execution).

- **Immediate standalone Class milestone completed (November 30):** [Class ordering reconstruction](experiments/class-ordering/RESULTS.md) now has fresh documentation preparation, an explicit assistant-reviewed ordering input with 18 facts and 41 accounted passages, implementation expansion (10 snippets / 27 gaps), and one live Qwen Call 2. It returned `eligible_for_external_review`, with 11,330 prompt / 387 completion tokens and about 341 seconds of prompt/generation time. Its answer remains high-level and lacks implementation excerpt citations/full guarantee mapping. New `--reviewed-input` options preserve the original model answer and manual corrections without relaxing current evidence gates; the normal model route is unchanged. The coding assistant authored a fixed-reversal helper and one successful-return hook in the pinned Java 11 Class implementation. The executable runner passed contents/access levels, exclusions, empty/special types, bridges, repeated-call/cache-isolation and both security-denial controls. It demonstrated the exact reversed result, the expected constructed order assertion failure and passing unmodified rechecks. Evidence and a one-command reproduction are in the experiment. Existing interface/coverage tests, new assisted-route checks and real compiler/parser integration checks passed. This is existing-support reconstruction and a standalone patch, not local-Qwen-generated code, new coverage, a subject bug or NonDex integration. **Next:** integrate this reviewed behavior with seeded choices in a staged NonDex build and verify activation/regressions; optionally measure local-Qwen generation of the small helper/adapter separately. Further prompt/model/agent experiments remain deferred.

- **Current priority: one working perturbation before broader architecture work (November 30).** The user asked to save the pipeline assessment and emphasized getting something working quickly. [Immediate working milestone](PROJECT_OVERVIEW.md#immediate-working-milestone) now specifies a Class array-ordering reconstruction using the existing model/parser, explicitly reviewed corrections when needed, implementation assessment, a small permutation helper/hook, scoped controls and a reproducible standalone demonstration before staged NonDex integration. [Pipeline assessment and alternatives](PROJECT_OVERVIEW.md#pipeline-assessment-and-alternatives) records model comparisons, extraction/verification tools, templates and a bounded agent as follow-up options. This priority supersedes treating those broader experiments as prerequisites. The optional separate guarantee-extraction call below remains deferred. This update is documentation only: no new live calls, patches, controls or NonDex support. **Next:** review/consolidate one Class ordering proposal and its guarantees, preserve any model failure/corrections separately, and exercise expansion plus live Call 2 without silently bypassing the coverage gate.
- **Ten documentation-review development iterations (December 1):** ten sequential local-model requests used seven fixed source excerpts and cumulative instructions with generic feedback. Eight returned the required object; among those, the baseline matched 6/7 provisional categories and the other seven matched 7/7, with all seven quotations verifiable. Two returned arrays and were not scored as valid. One matching response mixed a required outcome into a conditions field. This repeatedly used, coding-assistant-labeled set tests only short sentence classification, not full contract extraction or held-out reliability; JDK 21 passages came from legacy unverified documentation artifacts. [Results and raw evidence](Agent/evaluation/documentation-loop/RESULTS.md); [human-review worksheet](Agent/evaluation/documentation-loop/HUMAN-REVIEW.md). The conditional-guarantee versus explicit-choice distinction was added to the analyzer prompt (v13), A separate full-document v13 run failed the same coverage checks as v12: three passages and four required evidence groups remained unaccounted for; its saved output is [classification-10](experiments/documentation-first/evidence/classification-10/result.json). Next, independently review these labels and run full-document positive, negative and conditional controls with preserved evidence; do not treat the small-loop scores as a solution.

- **Resumed v12 Class reconstruction (November 30):** the previously interrupted return-contract prompt was rerun on the same source-pinned documentation bundle. [Attempt 9](experiments/documentation-first/evidence/classification-9/result.json) produced eight facts and one ordering alternative with two example outcomes, but failed the coverage gate: three unaccounted passages and missing evidence for the different-return-types rule and three security requirement groups. The model labeled the required different-return-types rule and the security exception as permissions; its security condition copied both branches but did not split them into independently expressed requirements. The output is not eligible for implementation expansion and no second call or perturbation was run. The reference is coding-assistant-authored and checks source evidence, not semantic entailment. Next, evaluate bounded extraction of conditional branches and negative controls, with independently reviewed expectations, rather than relying on more prompt wording alone. [PROGRESS.md](PROGRESS.md) summarizes the project for a general reader.

- **Return-focused documentation analysis, paused at user request (November 30):** `Agent/analyze_api.py` now asks for atomic source-backed facts with kinds and precise conditions, plus two distinct concrete outcomes for each proposed variation in one valid context. Schema gates reject unknown fact kinds and missing, empty, extra or identical outcomes; existing evidence/coverage gates remain. Permissions and no-guarantee statements retain their kind in the downstream fact list and are not obligations. The v11 live [Class attempt](experiments/documentation-first/evidence/classification-7/result.json) produced two outcomes but failed coverage: three unaccounted passages and four reference requirements including the security branches; it also mislabeled required facts as permissions. The final v12 prompt separates unspecified from undefined and clarifies the handoff; its [attempt 8](experiments/documentation-first/evidence/classification-8/result.json) was interrupted at the user's request before a response. Do not reuse that output directory or treat it as a result. To resume, check the local server and run `python3.11 Agent/analyze_api.py --documentation experiments/documentation-first/evidence/selection-preparation/bundles/4e63fb7351743955ccbc.json --output experiments/documentation-first/evidence/classification-9 --endpoint http://127.0.0.1:8080 --timeout 900`, using a fresh output directory. Inspect complete response, quotation/coverage report, kinds, constraints, example outcomes and reference omissions; compare with attempts 6 and 7 without claiming held-out accuracy. The Java documentation-preparation integration test passed using the pinned `/tmp/jdk-11.0.33+10` and `/tmp/codex-context-maven-cache` before the final prompt-only clarification; temporary paths may disappear. Existing local changes are uncommitted.

- **Live documentation-first v10 reconstruction (November 30):** on the exact attempt-5 Class documentation bundle, the updated first call recovered both previously missed empty-result rules and produced one ordering proposal, but its coverage gate rejected invalid `exception` passage kind, three unaccounted passages and incomplete security-condition evidence. The response quoted both branches in one long quotation without separately extracting their conditions. Eight facts, one proposal, 3,925 prompt / 3,076 completion tokens, about 469 seconds of server-reported prompt/generation. One live request; no expansion or second call. [Assessment and complete evidence](experiments/documentation-first/evidence/classification-6/ASSESSMENT.md). This is one development case with changed prompt/segmentation/gates, not a held-out improvement estimate; the separate role benchmark is not integrated. Next, test bounded extraction of the exception branches and independently review the reference before broadening.

- **Merged local contract-reasoning work with the documentation-first flow (November 30):** [Agent/CONTRACT-REASONING.md](Agent/CONTRACT-REASONING.md) directs analysis of preserved return guarantees and allowed changes; reviewer agents and the benchmark support development, not a required architecture for every future analysis. The existing [HashSet reconstruction benchmark](Agent/evaluation/nondex-hashset/RESULTS.md) used eight stateless calls to the same model; it accepted an iterator-removal contract violation and its adjudicator did not correct it. Its answer key is agent-reviewed, not human-adjudicated, and one scenario is ambiguous. The separate [extraction iterations](Agent/evaluation/nondex-hashset/EXTRACTION-ITERATIONS.md) found quotation and classification errors. The evaluation probes do not feed facts into the documentation-first flow or establish reliability. After the pull, the local probe tests and upstream analyzer, coverage, selection, pipeline, normative, orchestrator, experiment and resolution checks passed. The real documentation and context-preparation integration tests also passed with Temurin 11.0.33+10 and a temporary offline Maven cache; its source archive matched the recorded reference hash. No new live model review was performed. Next, independently review the benchmark, correct the ambiguous input in a new version, and evaluate whether source-unit and evidence gates can be integrated without bypassing the existing docs-first coverage checks.

- **User-requested follow-up priorities (November 30):** record an optional **extra LLM call only for security guarantees/facts before proposal generation**. It could focus contract extraction on promises, security/exception conditions and other behavior that cannot be violated, then pass the original documentation plus that fact record to proposal generation. This is a future experiment, not an implemented extra stage or a new live run; the current first pass still combines facts and proposals. Evaluate its omissions and cost against the current combined pass before adopting it.

- **Next work: implementation expansion and preparation for the second LLM call.** Build on `expand_implementation.py` and the implementation-assessment mode in `analyze_api.py`. Include the first call's output, especially its actual proposals, together with the complete facts/conditions, evidence, coverage and unresolved questions. Preserve that output and its provenance rather than silently regenerating or replacing proposals. Supply the original applicable documentation and actual implementation text; paths alone do not provide source to this non-agent model. All guarantees remain binding on every proposal.

  Start source selection with the exact declaring type, method signature/overload and **complete direct method implementation**. Add helpers on the result-production/return path, copying/filtering operations, relevant fields and initializers, and state/cache/flag logic that explains the proposed behavior and its conditions. Retain the full entry method so checks, exceptions and side effects are visible. Include concrete dispatch/override bodies and returned-object or callback behavior when they are necessary and resolvable; otherwise record the missing context explicitly. Prefer these dependencies over an unrestricted recursive call-tree dump. Preserve source IDs, dependency edges and inclusion/omission reasons locally, enforce depth/node/character/token budgets, and keep native boundaries explicit as previously selected. The current root-return-path heuristic is an initial aid, not a complete slice or a proven stopping rule.

  Verify that the second-call payload contains the original proposals and all guarantees alongside the signature, source/helpers and material gaps. Use the Class reconstruction fixture to inspect the selection and handoff before broadening APIs. Older incomplete first-call outputs must not silently bypass the current coverage gate; controlled test proposals can exercise expansion while a complete first-call result is obtained. This entry records the next implementation work; it does not claim a live second call, generated perturbation or NonDex integration has occurred.

- **Coverage checklist/reference gates and duplicate checks implemented (November 30):** prompt v10 (`extension-v2-docs-first-10-contract-coverage`) adds the guarantee checklist and per-passage accounting. The 11 selected Class excerpts become 41 plain-text paragraph/tag units with short IDs; no documentation text is dropped or duplicated. `coverage` maps every passage to promise/permission/background/unclear and numbered facts. Missing/repeated/unknown rows, incorrect mappings, unresolved passages and exact duplicate behaviors are rejected. Semantic paraphrase overlap still requires review. A source-pinned nine-rule Class expectation record checks fact evidence for contents, exclusions, empty cases, ordering and all security branches; it is coding-assistant-authored, not independently human validated. All facts are retained as binding `required_guarantees` in expansion and Call 2, irrespective of a proposal's shorter preserves list. Default output budget is 4,096; extraction is no longer capped at ten facts. Older results cannot silently satisfy the new protocol.

- **Coverage checks verified offline:** coverage regressions, fake-endpoint request/error/report tests, and real compiler/parser/documentation/conditional-expansion tests passed, including full guarantee propagation. A diagnostic adapted from the unchanged attempt-5 answer maps its quotes to new passage IDs and supplies optimistic background accounting; even then, the reference flags both empty-result rules, security-manager applicability and both access-denial branches. This is not a new model answer or proof of semantic interpretation. [New input preview](experiments/documentation-first/COVERAGE-INPUT.json), [control results](experiments/documentation-first/evidence/coverage-controls/historical-coverage-check.json) and [verification](experiments/documentation-first/evidence/coverage-controls/verification.json) are saved. Normalization tests also caught/fixed loss of the literal wildcard in `Class<?>`. No live request was made this turn; v10 is untested on the live model. **Next:** run the new protocol in a fresh attempt, inspect condition coverage and paraphrased duplicates, and review reference expectations independently before implementation assessment.

- **Live plain-text first-pass run completed (November 30):** attempt 5 used `extension-v2-docs-first-9-plain-text-distinct-behaviors` and the unchanged selected Class bundle (11 passages), rendered to plain text with compact metadata. It returned `alternatives_found`, four facts and two alternatives; JSON, source references and all required quotations passed. Recorded status is `classification_proposal_requires_review`, not verified. Both alternatives still describe ordering; the second adds unsupported-as-distinct class-loader/loading-time scenarios. Security and empty-result conditions were supplied but omitted from the facts, and concrete example outcome pairs were absent. Usage: 2,703 prompt / 756 completion tokens, no truncation, about 102 seconds of prompt/generation time. [Full transcript](experiments/documentation-first/TRANSCRIPT-5.md), exact request/response, runner/renderer snapshots, source map and [assessment/verification](experiments/documentation-first/RESULTS.md#live-attempt-5-plain-text-and-distinct-behavior-instructions) are saved. Source hashes match the run; all 86 saved evidence hashes were checked. Quotation/compact-input/interface/provenance/token tests and `git diff --check` passed. Five scoped first-pass live requests total; this turn made one request with no retry. No implementation expansion, live Call 2, generated behavior or NonDex change. **Next:** review/consolidate the ordering proposal and recover omitted guarantees, then evaluate negative/conditional controls before proceeding to implementation assessment; passing quote checks is not semantic validation.

- **Plain-text quotations and distinct-behavior instructions (November 30):** prompt version `extension-v2-docs-first-9-plain-text-distinct-behaviors` now gives the model rendered documentation text and requests plain-text quotes. Shared `Agent/documentation_text.py` removes HTML/comment formatting, unwraps code/literal/link presentation and decodes entities while preserving meaningful words/symbols. Original comments/hashes remain in the audit data. Instructions require distinct ideas, combine ordering variants, explicitly allow fewer than three proposals, avoid “dimensions,” and add conditional arbitrary-selection/mutability examples. Both fake LLM interfaces and focused normalization tests passed, including a regression against the unchanged saved attempt-4 answer. All five fact quotes and three alternative quotes now pass plain-text revalidation. Original live result/response remain unchanged; no new model call or implementation expansion occurred. Overlap and omitted security constraints still require review. See [revalidation](experiments/documentation-first/evidence/classification-4/revalidation-plain-text.json) and [plain-text input preview](experiments/documentation-first/PLAIN-TEXT-INPUT.json). Renderer hashes are recorded with new run receipts.

- **Four-category passage selector implemented and first pass rerun (November 30):** `Agent/documentation_selection.py` now selects source-backed target contracts, inherited requirements, needed definitions and related constraints after JavaParser extraction. Complete method/definition contracts remain intact; larger type comments are split safely, type author/release/navigation tags are excluded, and uncertain prose is conservatively retained with an explicit reason. Candidates, source ranges and decisions remain local; selector hashes invalidate extraction caches. Focused reference tests, real parser tests for all four categories/protocol conditions, original preparation checks and LLM interface tests passed. The fresh Class baseline passed: 11 selected passages, zero implementation snippets, 8,855 selected / 8,968 candidate characters, three explicit gaps. Only 113 characters were excluded; semantic applicability remains unverified.

- **Live attempt 4 outcome:** prompt v8 used 3,163 input / 1,158 output tokens, no truncation, about 160 seconds of prompt/generation time. The model identified ordering freedom in three overlapping proposals. All alternative quotes passed; two fact quotes failed due to removed `<em>`/`<p>` markup. Security-exception constraints were omitted from the facts despite being supplied. The recorded result remains an error, with no source expansion, second assessment, generated code or NonDex change. [Full transcript](experiments/documentation-first/TRANSCRIPT-4.md), [results/limitations](experiments/documentation-first/RESULTS.md#four-category-selection-and-live-attempt-4), original request/response and matching source snapshots are saved. This is a single reconstruction control and not an isolated evaluation of selection: metadata and quotation instructions also changed. **Next:** address remaining quote formatting explicitly, check omitted guarantees and duplicate proposals, and evaluate applicability/pruning against stronger reviewed controls before proceeding to implementation assessment.

- **Model input metadata trimmed (November 30):** prompt version `extension-v2-docs-first-7-compact-input` now sends only qualified `api`, recorded `java_version`, documentation (`id`, `symbol`, `role`, `text`), plain-language `limitations` and `output_structure`. Short `docN` IDs map to full audit metadata in local `source-map.json`; original bundle/hash checks remain. First-call input has no paths, hashes, reference graph, compiler fields or empty implementation array. Second-call snippets also omit extraction bookkeeping. New preparations record runtime version in provenance; older ones can use a hash-matching adjacent receipt. The offline [compact input preview](experiments/documentation-first/COMPACT-INPUT.json) retains exactly the five original documentation texts, reducing serialized JSON characters from 16,654 to 10,796 (about 35%, not a tokenizer measurement). Fake-endpoint tests passed for compact inputs, citations and source-map retention across both calls; Python compilation and `git diff --check` passed. No live model request was made. The overview now distinguishes metadata projection from the proposed contract-preserving passage selector; actual passage selection was not changed.

- **Quotation formatting synchronized (November 30):** prompt version `extension-v2-docs-first-6-quote-formatting` asks the model to omit Javadoc comment decoration and permits different whitespace. The validator ignores those same comment markers/leading stars while preserving words, punctuation, case, markup and literal content asterisks. Focused positive/negative quotation tests and both fake-endpoint interfaces passed; `git diff --check` passed. Revalidating the unchanged third response now accepts six of seven fact quotes and both ordering quotes; the abbreviated security quote still fails. A separate [revalidation record](experiments/documentation-first/evidence/classification-3/revalidation-comment-formatting.json) preserves that distinction without changing historical results or making a model call. Next live run can use the easier quotation instructions; no automatic implementation expansion follows the still-invalid saved response.

- **Live simplified-prompt reconstruction run (November 30):** prompt `extension-v2-docs-first-5-simple-output` was run once on the unchanged Class documentation bundle. The model returned `alternatives_found`, seven facts and three alternatives, recognizing unspecified ordering. Two alternatives duplicate ordering; the third describes internal representation without an established observable variation. The raw JSON parsed, but all seven fact quotes and both nonempty alternative quotes failed raw-Javadoc matching; the pipeline recorded an error and did not expand implementation context. Usage: 4,921 prompt / 1,410 completion tokens, no truncation, about 276 seconds of prompt/generation time. [Saved request, response and assessment](experiments/documentation-first/RESULTS.md#simplified-promptoutput-attempt). This is a semantic improvement on one prompted positive control, not a usable validated classification or general accuracy result. All 37 saved evidence hashes and the matching runner snapshot/documentation input were checked; `git diff --check` passed. **Next:** address quotation formatting without silently changing this response, then review duplicate/non-observable proposals against positive, negative and conditional controls.

- **Output format simplified at the user's request (November 30):** prompt version `extension-v2-docs-first-5-simple-output` requests only `status`, `facts`, `alternatives` and `missing_information` for classification. Facts state promises/conditions; alternatives state behavior/conditions, plain-language preserved promises, why allowed and supporting source/quote. Removed generated fact/candidate IDs, separate dimension fields and the evidence-kind enum. Assessment reviews use alternative numbers and plain reasons, conditions and tests. Validation and expansion routing now consume the new schema; old evidence is unchanged and old schemas require their historical runner. Fake-endpoint checks and the real compiler/parser documentation/conditional-expansion integration suite passed, along with Python compilation and `git diff --check`. No live model request has evaluated this version.

- **Prompt simplified at the user's request (November 30):** `Agent/analyze_api.py` now uses prompt version `extension-v2-docs-first-4-simple`. It defines the task in plain language, explains nondeterministic specification with unspecified array ordering, and asks what may change and what must remain. Both analysis-stage instructions are shorter; documentation-only Call 1 and source-based Call 2 remain separate. JSON/evidence validation is unchanged. The fake-endpoint interface checks and `git diff --check` passed. No new live model request was made, and earlier prompts/responses remain unchanged. Next evaluate the simpler wording in a separately recorded attempt.

- **Documentation-first stages implemented and exercised (November 30):** `prepare_context.py` now defaults to `--stage documentation`, with zero implementation excerpts. The JavaParser collector handles exact declarations, selected method/type links, generic ancestor contracts and local package definitions, while recording unresolved/deferred references. In-process parse reuse and optional source-checked persistent bundle caching avoid repeated work. Separate `expand_implementation.py` requires a candidate bound to the original documentation and checks pinned source inputs before gathering Java return-path context. `analyze_api.py` implements documentation-only Call 1 and source/constraint Call 2, with raw quotations, provenance and actual templated token-budget checks. These standalone commands are separate from the legacy coordinator. See [commands and limits](Agent/CONTEXT-PREPARATION.md).

- **Two live reconstruction classifications failed to produce a usable candidate (November 30):** the passing Class fixture yielded five Javadoc excerpts, zero implementation excerpts and three explicit gaps. Call 1 passed shape/quotation checks but returned `no_variation_identified` despite quoting unspecified order. A separately preserved attempt with a general prompt clarification again proposed no variation and failed raw quotation checks. Neither triggered implementation expansion or a live second call. The first is a semantic false negative on this known control; the second is a validation error. Coding-assistant assessments are not independent human validation. [Results and saved original prompts/responses/source snapshots](experiments/documentation-first/RESULTS.md) preserve both failures. Total live requests: two; no code generation, perturbation execution or NonDex change.

- **New stage boundaries verified (November 30):** real compiler/parser tests passed for original preparation, documentation/body isolation, generic inheritance and exact overloads, missing links, Stream Ordering package context, parse/cache reuse, path rebasing, changed-source invalidation and corruption preservation. A deliberately supplied test proposal exercised conditional return-path expansion, with native and deferred nonreturn dependencies explicit; negative classification prevented expansion. Fake-endpoint tests passed for both LLM interfaces, matching evidence/provenance and token-budget rejection. These controls establish plumbing, not classification accuracy or sufficient context. **Next work:** build independently reviewed positive/negative/conditional contract references; diagnose semantic misses separately from quotation formatting; add bounded documentation requests and an enforced shared request ledger. Run live implementation assessment only after a usable candidate, then externally review constraints before generation. General context sufficiency, source discovery/provenance, validated-extension reuse and integration remain unfinished.

- **First executable preparation milestone implemented (November 30):** `Agent/prepare_context.py` now compiles/runs an explicit Java input, inventories/group calls with javac using an explicit subject classpath, and builds bounded JavaParser source/Javadoc/helper bundles. `--check-existing-support` defaults on; `--no-check-existing-support` enables the requested reconstruction mode. The initial support matcher conservatively recognizes audited zero-argument Class array methods only; other paths remain coverage-unknown. On the chosen `Class.getDeclaredMethods()` fixture, the baseline passed: 5 call records / 3 groups, two selected call sites in one group, 13 Javadoc excerpts / 21 implementation excerpts, and 41 explicit gaps including two native boundaries. No LLM calls were made. See [usage and limits](Agent/CONTEXT-PREPARATION.md) and [saved preview/evidence](Agent/context-extractor/evidence/declared-methods/PREVIEW.md). The real preparation tests cover source integrity, support defaults/bypass, budgets and overwrite protection; pipeline regression checks also passed. **User-selected next milestone:** retain native code as an explicit gap and refine Java return-path relevance and stopping rules before adding JVM C/C++ extraction. The current bundle remains `extracted_with_gaps`, not approved for generation or connected to the LLM reviewer.

- **Six missing documentation groups rechecked (November 30):** a fresh classification preparation reproduced the passing target baseline, 636 files / 92,282 calls, 47 target calls / 21 groups, and the same six JDK-only gaps. JavaParser and strict Spoon each recovered 1/6 groups with project source alone and 6/6 after supplying the matching JUnit 5.14.4 source JAR, with no diagnostics. Direct method/class Javadoc and implementation snippets were saved and checked against source. See [documentation recheck](experiments/source-context-comparison/DOCUMENTATION-RECHECK.md). These are controlled source-supply/extraction probes, not automatic source discovery; next connect versioned project/dependency sources to the main documentation collector and review payload. No new LLM review was run, and the original quotation failure remains unresolved.

- **End-to-end extension workflow specified (November 30):** the [overview specification](PROJECT_OVERVIEW.md#extension-pipeline-specification) now defines support/cache routing, filtered source bundles, an original five-call proposal (superseded by the documentation-first four-call design), concrete prompt structure, bounded retries, contract-derived validation, staged NonDex integration and failure attribution. Covered dependencies normally contribute only necessary contract text; essential shared implementation context is retained explicitly. These are proposed design choices, not implemented generation, cache or integration capabilities. No new code or model run accompanied this documentation update.

- **JavaParser/Spoon extraction comparison completed (November 29):** both ran against the original Temurin 11.0.33+10 source archive, whose SHA-256 matches the classification pilot. The installed JDK had changed, so the original build was recovered separately. On the same 16 selected JDK source files and a generated minimal module descriptor, JavaParser 3.28.2 and Spoon 10.4.2 strict mode extracted the same 3 Hashtable and 10 stream source declarations at depth two, with no final diagnostics. Both retrieved the relevant field initializers and explicit supplementary methods, but simple call traversal did not discover returned-object behavior or concrete interface overrides. Initial Spoon module failures were preserved separately; final extraction checks and evidence hashes passed. See [comparison results](experiments/source-context-comparison/RESULTS.md). Next: use an existing parser/resolver to build context selection for fields, concrete dispatch, and returned objects; these controlled probes are not a general collector or an LLM experiment.

- **Source-context preparation planned (November 29):** the [overview plan](PROJECT_OVERVIEW.md#source-context-preparation-plan) specifies actual Javadoc and implementation excerpts in the LLM prompt, dependency selection, bounded bundles, provenance, uncertainty, and incremental evaluation. Call sites remain inventory metadata outside the default prompt. The first planned deliverable is manually reviewed reference bundles before automated extraction. That update added design documentation only. The subsequent comparison above implements controlled extraction probes, not a general collector; no new model experiment was run.

- **Classification now goes directly to per-API analysis (November 29):** removed the LLM inventory-listing request and its `--batch-size` option from `Agent/pipeline.py`; updated the classification wrapper to call the new interface. Compiler grouping, queue validation, selection/limits, review caching, optional normative gates, and evidence checks remain in place. Old list-review artifacts and the original failed pilot evidence are preserved. `test_pipeline.py`, `test_orchestrator.py`, and `test_normative_review.py` passed, along with CLI help checks and `git diff --check`. The pipeline regression checks cover direct contract requests, selection/limits, unavailable groups, cached reviews, and legacy artifact preservation. No new live model run was performed; quotation adherence, missing class facts, and inherited/interface contracts remain the next work.

- **Wiki stored directly in the main project:** `NonDex.wiki/` is now a regular tracked directory, preserving the files from local wiki commit `df3b723`. Its content is included in main-project commits and pushes; no upstream wiki publication is required. `NonDex/`, `ChaosAPI/`, and `local-llm/llama.cpp/` remain submodules. See the [local-copy provenance](NonDex.wiki/LOCAL-COPY.md).

- **Two manual order-dependency witnesses are established.** The scoped Hashtable reversal exposed the ordered assertion in unchanged Commons Lang `StreamsTest#testOfEnumeration`; the scoped Files.list first-pair swap exposed the cross-listing assertion in unchanged Commons IO `IOBinaryOperatorStreamTest#testReduce`. Both have recorded passing baselines, fixture controls, expected perturbed failures, and passing unpatched rechecks. The Hashtable perturbation results are historical records; the Files.list run has saved local evidence. Neither patch is LLM-generated or integrated into NonDex. Start with [manual perturbations](experiments/manual-perturbations/README.md).
- **Fresh stock NonDex subject runs did not flag either case.** On Java 11, the unchanged tests passed at JVM-verified seeds 933178, 974622, and 1016066. Commons Lang ran twice per seed through its Surefire configurations. The HashSet positive control passed cleanly and was flagged at all three seeds. Exact commands, source hashes, reports, counters, and the corrected seed invocation are in [NonDex test results](experiments/manual-perturbations/NONDEX-TEST-RESULTS.md). Passing these tests alone is not proof of absent API instrumentation; use the independent path analysis in the wiki.
- **The live classification pilot prepared inputs successfully but failed its staged review.** The existing infrastructure scanned 636 Commons Lang files and recorded 92,282 calls. The experiment then isolated only `testOfEnumeration` (47 calls, 21 API groups), collected JDK documentation for 15 groups, and ran contract review only on `Hashtable.keys()`. The model listed all 21 IDs and proposed ordering variability, fail-fast behavior, and omission/change of Enumeration methods. The ordering proposal matches the manual witness's behavioral dimension; the other two alternatives are invalid in the source-based assessment. Quotation validation stopped the review with `unverifiable variation quote` before the critic. Three model requests completed without timeout or token truncation. This is a provisional ordering proposal, not an accepted classification, independent human validation, or generated implementation. See [results and original responses](experiments/classifying-nondeterministic-specification/RESULTS.md).
- **NonDex coverage has one authoritative document:** [NonDex.wiki/SUPPORTED-APIS.md](NonDex.wiki/SUPPORTED-APIS.md). The pinned instrumenter's 15 target classes and 20 unique standard selectors were audited with 175 path probes across three seeds on Java 8 and 11, plus all 92 upstream tests on each JDK. A fresh Java 11 recheck also measured zero choices for both candidate API paths with an active HashSet control. Java 17/21, multi-root filesystems, and broader provider behavior were not freshly audited. Path-specific bypasses and correctness caveats remain in the wiki. `AGENTS.md` and the overview require maintaining this document when verified support or limitations change.
- **Experiments and documentation are organized for continuation.** Manual fixtures, their evidence, and the stock NonDex comparison now live under `experiments/manual-perturbations/`. The live pilot and reproducible wrapper live under `experiments/classifying-nondeterministic-specification/`. The registered adapter's fixture path and documentation links were updated; historical raw evidence retains its original bytes and absolute execution paths. The existing experiment and pipeline control tests passed after relocation; all 81 saved NonDex report hashes and 32 classification evidence hashes were checked. The overview owns design/roadmap, this handoff owns status, and [experiments/README.md](experiments/README.md) indexes the runs.
- **Next work recorded at this earlier checkpoint:** use the documentation-first reconstruction failures above to separate semantic classification errors from quotation errors. Expand reviewed controls and missing-context handling without weakening evidence gates. Preserve the earlier classification pilot and all reconstruction attempts before connecting any usable proposal to executable perturbation generation and NonDex integration. The [current checkpoint](#current-checkpoint) supersedes this work order.

The November 19 prototype and Hashtable perturbation results below were recorded in Aryan Agarwal's commit `1c7fef2`; they have not all been rerun here. The current session did rerun the Commons Lang baseline/inventory, the two Apache cases through stock NonDex on Java 11, and the new classification pilot. These fresh runs do not reproduce the historical Java 21 Hashtable patch. Check live Git status for committed versus local work.

## Existing prototype and recorded results

- Commons Lang was inventoried at revision `d58c7ed8d4d3283ee5fbd01a866ce9a10ecf80a8`. The current classification pilot reproduced 92,282 compiler-observed calls across 636 files with a passing targeted baseline; two calls were unresolved, both outside the selected method. It is a best-effort static inventory, not complete runtime coverage. Most API groups have not been analyzed.
- The overall coordinator, `Agent/pipeline.py`, can run a baseline, build an inventory and documentation queue, run staged contract analysis directly on selected API groups. It can optionally run the two-pass normative review and the one registered experiment. See [Agent/README.md](Agent/README.md) and [Agent/WORKFLOW.md](Agent/WORKFLOW.md) for commands and task boundaries.
- The two-pass prototype, `Agent/normative_review.py`, first extracts attributed normative statements from documentation chunks, then makes a separate model request to audit each statement and look for omissions. Both passes use the same model. Exact quotations and a clean structural audit do not establish correct interpretation or completeness. The optional coordinator gate can stop a flagged review; its extracted statements are not passed as verified facts to the subsequent staged reviewer.
- A manually reviewed, narrowly scoped Hashtable experiment demonstrated that the unchanged Commons Lang `StreamsTest#testOfEnumeration` depends on the order for a stable plain table with keys `One` and `Two`. The normal test and fixture controls passed; the targeted JDK patch reversed the enumeration and the assertion at `StreamsTest.java:246` failed, expecting `[OneOne, TwoTwo]` and receiving `[TwoTwo, OneOne]`. A fresh unpatched recheck also passed in the later recorded experiment. This is a scoped research witness, not a general-purpose Hashtable implementation or NonDex extension. Details and controls are in [experiments/manual-perturbations/hashtable/README.md](experiments/manual-perturbations/hashtable/README.md) and [search/EXPERIMENT-STATUS.md](search/EXPERIMENT-STATUS.md).
- Stock NonDex detected an existing deliberately order-dependent HashSet control. The current Java 11 Maven-plugin comparison independently confirmed that the two targeted Apache cases pass under stock NonDex while the HashSet control is flagged. The standalone `experiments/manual-perturbations/files-list/` fixture demonstrates a scoped order dependency in the Commons IO target without extending stock NonDex. Broader file-provider, concurrent-mutation, error-timing, and parallel behavior remain unvalidated.
- `Collectors.toList()` is a contract control: the result's mutability is unspecified, but the collector must preserve encounter order for an ordered stream. A collector returning a shuffled result for such a stream is invalid. No general `toList()` perturbation has been validated or executed here.
- Reliability is not established. In one nine-case development evaluation, only two classifications matched and five invalid scenarios were labeled candidates. A later guarded pilot matched two of three reviewed development controls, left one inconclusive, and did not run six others. These are development cases, not an independently curated held-out evaluation. See [Agent/evaluation/ITERATION-LOG.md](Agent/evaluation/ITERATION-LOG.md) and [Agent/LIVE-EVALUATION.md](Agent/LIVE-EVALUATION.md) for the exact runs and limitations.

## Remaining capability gaps

- Automatic, path-aware matching of inventoried methods against existing NonDex support.
- Reliable discovery of new permitted variations and complete applicable constraints from documentation.
- Broader behavior families beyond the reviewed `String[]` primitive, with reliable model generation and behavioral validation where a fixed primitive does not apply.
- Independent admission of a passing staged extension into the enabled registry. Generic NonDex composition and seeded execution already work for the validated selected-API case.
- A project-input run that chooses an uncovered API and relevant tests from the inventory and completes without a preselected API fixture or subject case. The selected-API unattended run is complete.
- A complete independent evaluation of accuracy, manual effort, false positives, cost, and added coverage; subsequent ChaosAPI integration.

## Repository directory guide

| Path | Meaning and role |
| --- | --- |
| `Agent/` | Research prototype for inventory, documentation preparation/resolution, LLM review, evaluation, and execution coordination. This is project-owned code, not an implemented general NonDex extension. Start with [Agent/README.md](Agent/README.md) and [Agent/WORKFLOW.md](Agent/WORKFLOW.md). |
| `Agent/src/` | Java compiler/documentation helpers used by the Python workflow. |
| `Agent/contracts/` | Small manually reviewed contract references, including Hashtable and collector controls; not a complete supported-API catalog. |
| `Agent/contracts/extensions/` | `REGISTRY.json` (`nondex-registry-1`, consumed by `NonDex/`), payload sources and compiled JARs under `payloads/`, and the historical v1 `CLASS-ORDERING.example.json`. Entries are disabled until reviewed. |
| `Agent/evaluation/` | Development cases, scoring/reporting helpers, and the [iteration record](Agent/evaluation/ITERATION-LOG.md). Classification of supplied scenarios is different from discovering and implementing new support. |
| `Agent/tests/` | Prototype tests, including mocked orchestration checks and some environment-dependent integration controls. Passing mocks does not establish LLM accuracy. |
| `Agent/results/` | Ignored generated inventories, documentation artifacts, model responses, and experiment logs. Mentioned historical results may not exist in a new clone. |
| `NonDex/` | The tool being extended, tracked directly in this repository (no longer a submodule). Upstream `f1f407ce3e026f597567e7d96ee08cb08875690f` plus generic registry support only; see [LOCAL-COPY.md](NonDex/LOCAL-COPY.md) and [registry docs](NonDex/docs/registry-extensions.md). Its active instrumentation is under `nondex-instrumentation/`; historical source files in `nondex-core/` are not an authoritative support list. |
| `NonDex.wiki/` | Project-maintained NonDex documentation copy tracked directly by the main repository. [SUPPORTED-APIS.md](NonDex.wiki/SUPPORTED-APIS.md) now contains the local audited support list, indirect paths, bypasses, and correctness caveats. Local edits do not imply changes were published upstream. |
| `NonDex.wiki/verification/` | Source-based coverage verifier, Java API probes, runtime manifests, and [coverage matrix](NonDex.wiki/verification/COVERAGE-MATRIX.md). This verifies stock-tool coverage on Java 8 and 11, not the project's LLM pipeline. |
| `experiments/` | Experiment index: [manual perturbations](experiments/manual-perturbations/README.md) and [nondeterministic-specification classification](experiments/classifying-nondeterministic-specification/README.md). |
| `experiments/classifying-nondeterministic-specification/` | Reproducible wrapper around the existing full-project inventory, method-scoped JDK documentation queue, and staged LLM review for `StreamsTest#testOfEnumeration`. Raw requests/responses and the source-based assessment are kept separate. |
| `experiments/registry-extensions/` | Control suites and real `mvn nondex:nondex` subject runs for registry entries through `NonDex/`'s registry support. Selected evidence is under `evidence/`; `build/` is ignored. |
| `experiments/manual-perturbations/hashtable/` | Standalone, manually scoped JDK bytecode patch and controls for the known Commons Lang test. Read its [README](experiments/manual-perturbations/hashtable/README.md). It is not integrated into stock NonDex. Generated `build/` files are ignored. |
| `experiments/manual-perturbations/files-list/` | Standalone scoped JDK patch for independent `Files.list(Path)` order in the unchanged Commons IO target. Includes a reproducible runner, lazy stream wrapper, controls, and selected evidence. It is not registered in `Agent/pipeline.py` or integrated into stock NonDex. Generated `build/` files are ignored. |
| `search/` | Exploratory API recommendations, test-usage evidence, source revision records, original [search task](search/SEARCH-TASK.md), and chronological experiment notes. Earlier notes can be superseded by later results. |
| `search/hashtable-witness.patch` | Earlier exploratory modification to the client test's supplied enumeration. Distinct from the later JDK patch that exercises the unchanged test. |
| `search/sources/` | Ignored external subject checkouts, such as Apache Commons projects. These are analysis inputs, not the project's own implementation. |
| `Literature/` | Reference papers and course checkpoint documents. Checkpoint PDFs describe work at their publication dates. Extracted text accompanies the reference material; treat these documents as historical sources. |
| `ChaosAPI/` | Git submodule containing the future target tool/reference implementation. General LLM-driven support generation for it has not been implemented here. |
| `local-llm/` | Scripts and documentation for local model setup and serving; `llama.cpp/` is a pinned submodule. Weights, runtime configuration, builds, and caches are ignored. See [local setup](local-llm/README.md). |

## Sharing evidence and local artifacts

Inspect live Git status before sharing work. `NonDex/` and `NonDex.wiki/` are ordinary main-project content and travel with its commits. Changes in the remaining submodules have their own history and require their commits to be available remotely. The `NonDex.wiki/` copy is ordinary main-project content and is transferred with its main-project commit.

Several important local artifacts are explicitly ignored and will **not** accompany an ordinary push:

- `Agent/results/`: inventories, prepared documentation, model responses, manifests and experiment logs.
- `search/sources/`: cloned subject projects, including Commons Lang.
- `experiments/manual-perturbations/hashtable/build/`: generated fixture build products.
- `experiments/manual-perturbations/files-list/build/`: generated patches, isolated Commons IO archives, and complete run outputs; selected shareable evidence is kept under the experiment's `evidence/` directory.
- `experiments/manual-perturbations/nondex-runs/build/`: isolated subject/control builds and complete initial/final run outputs; selected final reports are saved under `nondex-runs/evidence/`.
- `experiments/classifying-nondeterministic-specification/build/`: full project inventory, baseline/build outputs, and live model-run artifacts; selected target calls, documentation, requests/responses, source snapshots, and the failed review are saved under `evidence/run-1/`.
- `local-llm/models/`, build products, caches, logs and configuration: model weights and local runtime state.

Selected shareable evidence now exists for the Files.list witness, the stock NonDex subject comparison, and the classification pilot. Include those experiment sources and evidence with their documentation when committing; the full classification inventory is intentionally omitted and its digest is recorded. Preserve raw evidence bytes when moving files, including historical paths.

The local wiki snapshot comes from commit `df3b723`: `Supported-APIs.md` was replaced by `SUPPORTED-APIS.md`, and `verification/` contains the audit sources and results. These files are now tracked directly in the main project, without a wiki submodule pointer or an upstream wiki push. The old local wiki Git history was retained under the main repository's `.git/modules/NonDex.wiki` for recovery; recipients do not need it. The parent documentation consolidations and experiment reorganization include intentional moves and superseded documents.

The prose records summarize prior runs, but a recipient cannot independently inspect ignored raw results from the push unless selected evidence is shared separately. If sharing results, review their size and contents, include the relevant input files, logs, manifests, hashes and model responses together, and avoid blindly adding generated subject builds or model weights. The source code and tests alone do not recreate the past observations. Use `git status --short`, `git status --ignored --short` on selected paths, and `git submodule status` to review what will be transferred.

## Environment and setup

The commands below reproduce the earlier `Agent/` and Hashtable work. The newer Files.list experiment has its own [setup and runner instructions](experiments/manual-perturbations/files-list/README.md), verified separately with Java 11 and Python 3.6 or later. Do not substitute those runtime requirements into the fingerprint-pinned Hashtable runner.

Use Python 3.11, a full JDK with `javac` and `lib/src.zip`, Maven, and the subject's dependencies. The recorded Hashtable experiment used Temurin JDK `21.0.13.1+2` and Maven `3.9.9`. The registered fixture checks exact JDK modules and ASM 9.9 fingerprints as well as the subject revision and fixture files, so another JDK build or a missing dependency will stop reproduction even if its version looks similar. Maven dependencies must be available locally for the offline commands below; obtain them through the recipient's normal Maven setup. The model server is needed for model review, but not for the mocked tests or direct registered experiment.

Initialize the repository's submodules as appropriate and create a separate subject checkout. For example, from the repository root:

```sh
git submodule update --init --recursive
mkdir -p search/sources
git clone https://github.com/apache/commons-lang.git search/sources/commons-lang
git -C search/sources/commons-lang checkout --detach d58c7ed8d4d3283ee5fbd01a866ce9a10ecf80a8
```

The last command assumes this is a new checkout without local work. Export paths for the recipient's machine, replacing the placeholders:

```sh
export JAVA_HOME=/path/to/jdk-21
export HANDOFF_MAVEN=/path/to/maven/bin/mvn
export HANDOFF_MAVEN_REPO=/path/to/maven-repository
export PATH="$JAVA_HOME/bin:$PATH"
```

`local-llm/serve.sh` is the local launcher used in the original environment. It requires its own runtime and model setup; the ignored weights are not included in the repository. With that setup available, start it using `PORT=18080 local-llm/serve.sh` and check `curl -sS http://127.0.0.1:18080/health`. The prototype's default model is `local-coder` and its chat endpoint is `http://127.0.0.1:18080/v1/chat/completions`. Check `local-llm/` documentation and the script for machine-specific dependencies. The server responded successfully in the handoff author's environment; that does not establish that it is available on the recipient's machine. The current classification pilot used the existing server at `http://127.0.0.1:8080/v1/chat/completions`, model `local-coder`, and Temurin 11.0.33+10. Its wrapper defaults to port 8080; the older coordinator defaults to port 18080, so pass `--endpoint` explicitly when reusing that server. See the [pilot README](experiments/classifying-nondeterministic-specification/README.md) for its separate prepare/review commands.

## Reproduce the analysis

Run these from the repository root after warming the Maven cache and building the subject. The first command runs only the targeted test as its baseline; it does not establish that the full project test suite passes. Use fresh output paths for new runs. A baseline failure is recorded and does not automatically stop all later analysis, so inspect `baseline.log` and `summary.json` before drawing conclusions.

```sh
python3.11 Agent/run.py search/sources/commons-lang \
  --java-home "$JAVA_HOME" --maven-repo "$HANDOFF_MAVEN_REPO" \
  --output Agent/results/commons-lang \
  --baseline "$HANDOFF_MAVEN" -o -B \
  "-Dmaven.repo.local=$HANDOFF_MAVEN_REPO" \
  '-Dtest=StreamsTest#testOfEnumeration' test

python3.11 Agent/contracts_deep_dive.py \
  --inventory Agent/results/commons-lang/calls.jsonl \
  --java-home "$JAVA_HOME" --output Agent/results/contracts

python3.11 Agent/resolve_contracts.py \
  --queue Agent/results/contracts/api-queue.jsonl \
  --docs Agent/results/contracts/jdk-docs.jsonl \
  --coverage Agent/results/contracts/coverage.json \
  --output Agent/results/resolved-handoff.jsonl \
  --select 'java.util.Hashtable.keys()' \
  --select 'java.util.stream.Collectors.<T>toList()'
```

The inventory uses an approximate classpath and conventional source roots. Inspect `diagnostics.log`, unresolved calls and the source revision. Fresh documentation output records hashes; the resolver verifies the documentation artifact against the accompanying hash, which detects mismatches but is not independent authentication. It conservatively matches declarations by textual signature and may leave valid matches unresolved. It does not fully resolve inheritance, links, dependency documentation, runtime receivers or applicable contracts.

With the model server running, run the two passes for a selected API:

```sh
python3.11 Agent/normative_review.py \
  --resolved Agent/results/resolved-handoff.jsonl \
  --select 'java.util.Hashtable.keys()' \
  --output Agent/results/normative-hashtable.json
```

Inspect every extraction, quotation, condition, scope, audit, omission and error. `needs_manual_resolution` is an expected outcome when material is incomplete or flagged; `requires_human_review` does not mean the claims are correct. `--source-kind matched_method` makes a shorter but explicitly partial review. Chunk boundaries, the four-statement extraction cap, missing sources and same-model blind spots can hide requirements.

To run the overall coordinator against the prepared queue, including the optional two-pass gate:

```sh
python3.11 Agent/pipeline.py \
  --queue Agent/results/contracts/api-queue.jsonl \
  --output Agent/results/handoff-pipeline \
  --select 'java.util.Hashtable.keys()' --limit 1 \
  --normative-resolved Agent/results/resolved-handoff.jsonl \
  --normative-limit 1
```

The compiler-grouped queue routes selected eligible APIs directly to contract analysis; no LLM inventory-listing request is made. Every group remains in the manifest, including unselected APIs and unavailable documentation. The removed `--batch-size` option is no longer accepted; old `list-review/` artifacts are ignored and preserved. The subsequent extractor, variation analyst and adversarial reviewer produce proposals, not approved implementations. The experimental evidence-first scenario reviewer is separate from this coordinator.

## Reproduce the scoped perturbation

With the exact pinned subject, JDK, ASM and Maven dependencies available, run:

```sh
python3.11 Agent/experiment.py \
  --proposal hashtable-keys-two-key-reversal \
  --project search/sources/commons-lang \
  --java-home "$JAVA_HOME" --maven "$HANDOFF_MAVEN" \
  --maven-repo "$HANDOFF_MAVEN_REPO" \
  --output Agent/results/handoff-hashtable-experiment --timeout 900
```

Use a new output directory and a clean tracked subject checkout. The runner creates a clean archive, checks fingerprints, runs an unpatched baseline, fixture controls, the patched target and an unpatched recheck. It checks the fresh Surefire report and expected assertion. Read `result.json` and companion logs: an unrelated failure, missing test, failed control or baseline, timeout, or fingerprint mismatch cannot confirm the dependency. A passing test under a perturbation does not prove independence. `confirmed_scoped_order_dependency` applies only to this reviewed witness; it does not validate arbitrary generated perturbations. The same registered fixture can optionally be invoked after matching staged review through `pipeline.py --experiment`; see [Agent/README.md](Agent/README.md).

## Verification and next work

A lightweight set of mocked and local controls can be run without a model server:

```sh
for test in Agent/tests/test_normative_review.py Agent/tests/test_pipeline.py \
  Agent/tests/test_experiment.py Agent/tests/test_resolution.py \
  Agent/tests/test_orchestrator.py Agent/tests/test_review_cases_isolated.py \
  Agent/tests/test_reliability_report.py Agent/tests/test_merge_results.py \
  Agent/tests/test_isolated_review.py; do
  python3.11 "$test" || break
done
```

Some other integration tests, including `test_workflow.py` and `test_contracts.py`, contain paths configured for the original workspace and need an appropriate JDK and Maven setup. A passing mocked suite checks orchestration and gates, not model reliability or the validity of new perturbations.

Technical follow-up backlog (the ordered project roadmap is in `PROJECT_OVERVIEW.md`):

1. Commit the existing selected evidence bundles with their sources and docs, preserve failed as well as successful outcomes, and confirm setup on a second machine. Regenerate missing historical artifacts only as new, separately identified runs.
2. Improve documentation resolution for overloads, inherited and linked contracts, dependency APIs, receiver-specific behavior and project dataflow. Keep unresolved applicability visible; a matching quotation is not evidence that its interpretation follows.
3. Review the two normative passes against complete applicable contracts, including omissions, cross-chunk context, conditions and implementation notes. Develop independently reviewed positive, negative and inconclusive cases, then measure the entire fixed development set and a genuinely held-out set. Report missing cases and false positives; scenario classification does not measure discovery.
4. Trace candidate values to actual call sites and assertions. For each new API, independently review the contract and concrete use, implement a bounded adapter, verify its contract-preserving controls, and compare an unchanged subject's baseline, perturbed test and unpatched recheck. The Hashtable and Files.list witnesses provide manually scoped examples, not general generated support. Keep model proposals, human contract reviews, site candidates and experimentally confirmed findings separate.

See [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md) for the design and ordered roadmap, [Agent/WORKFLOW.md](Agent/WORKFLOW.md) for gates and [Agent/evaluation/ITERATION-LOG.md](Agent/evaluation/ITERATION-LOG.md) for the eight reliability iterations. Historical progress documents are chronological; later updates supersede earlier statements about blocked experiments.

## December 8: exhaustive manual-review tracker

The durable tracker is `search/manual-review-20261208/INDEX.csv`, with a CSV for each of 24 projects and all 20,706 entries. Fifteen entries have source/contract review dispositions; 20,691 remain, including one in review. P01 receipts cover ConstructorAccess.newInstance() and System.gc(); the latter requires perturbation/execution follow-up and is related to the previously recorded GC-sensitive ReflectASM test, not a newly confirmed failure. See `search/manual-review-20261208/P01-REVIEW.md` and `PROGRESS_ALL_PROJECTS.md`. Rebuilding the checklist preserves manual decisions.
