#!/usr/bin/env python3
"""Collect the evidence for the research report into report/.

Reads only saved receipts (campaign results, stock NonDex runs, the experiment
queue and experiment run records) and writes:

  report/REPORT-EVIDENCE.md   narrative-ready numbers, tables and case studies
  report/data/*.csv           the same data in machine-readable form

Re-run at any time; the campaign sections reflect whatever has been saved so far.
Static facts that are not derivable from these receipts (paper Table IV, the
earlier Locale experiment) are cited to their source files.
"""
import csv
import glob
import json
import os
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CAMPAIGN = ROOT / 'Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3'
STOCK3 = ROOT / 'Agent/results/stock-nondex-20261209'
STOCK10 = ROOT / 'Agent/results/stock-nondex-20261209-10seeds'
DATE_RUN = ROOT / 'experiments/campaign-queue/P03-date-tostring/runs/20261209T180820Z'
LOCALE = ROOT / 'experiments/registry-generation/evidence/locale-campaign-1/RESULTS.md'
PAPER = ROOT / 'Literature/NonDex_Detecting_Assumptions_on_Deterministic_Implementations_of_Non-deterministic_Specifications.txt'
OUT = ROOT / 'report'
DATA = OUT / 'data'
IDS = [f'P{i:02d}' for i in range(1, 22)] + ['S01', 'S02', 'S03']

# Original NonDex paper (Shi et al., ICST 2016), Table IV: flaky tests per subject,
# with the failures out of 100 FULL-mode seeds and the reported cause.
# Transcribed from the paper text in Literature/. P7 and P10 rows that aggregate
# "other similar tests" are expanded into their test counts (14 and 13).
PAPER_TABLE_IV = {
    'P01': [('FieldAccessTest#testIndexSetAndGet', 48, 'Class#getDeclaredFields')],
    'P02': [('GenericTest#testWrite', 73, 'HashMap#entrySet')],
    'P03': [('TestDateTimeZone#testGetShortName', 35, 'DateFormatSymbols#getZoneStrings')],
    'P04': [('TextUtilsTest#testJSONMap', 51, 'HashMap#entrySet')],
    'P05': [('JPAExaminerTest#testFindAndSetAttributesManyT...', 8, 'Class#getDeclaredMethods'),
            ('JavaSourceTest#testGetDependenciesOfType', 12, 'Class#getDeclaredMethods')],
    'P06': [('OptionGroupTest#testToString', 42, 'HashMap#values'),
            ('BugCLI162Test#testPrintHelpLongLines', 51, 'HashMap#values')],
    'P07': [('MultilineRecursiveToStringStyleTest#boolArray', 100, 'Class#getDeclaredFields'),
            ('(14 similar tests, aggregated in the paper)', None, 'Class#getDeclaredFields'),
            ('FieldUtilsTest#testGetAllFields', 100, 'Class#getDeclaredFields'),
            ('FieldUtilsTest#testGetAllFieldsList', 100, 'Class#getDeclaredFields'),
            ('FieldUtilsTest#testGetFieldsWithAnnotation', 56, 'Class#getDeclaredFields')],
    'P08': [('GsonRecordMarshallerTest#marshal', 86, 'Class#getDeclaredFields'),
            ('JacksonRecordMarshallerTest#marshal', 87, 'Class#getDeclaredFields'),
            ('XstreamRecordMarshallerTest#marshal', 96, 'Class#getDeclaredFields')],
    'P09': [('PrinterTest#testPrettyPrinting', 69, 'HashMap#entrySet')],
    'P10': [('XStreamSerializerTest#shouldSerializeCollection', 41, 'Class#getDeclaredFields'),
            ('(13 similar tests, aggregated in the paper)', None, 'Class#getDeclaredFields')],
    'P11': [('MapUtilsTest#shouldPrettyPrintMap', 97, 'HashMap#entrySet')],
    'P12': [('GSLayerEncoder21Test#testMetadata', 84, 'HashMap#entrySet')],
    'P13': [('TagTypeTest#collectSectionAndVars', 100, 'HashMap#keySet')],
    'P14': [('Maps_format_Test#should_format_Map_containing_itself', 76, 'HashMap#entrySet')],
    'P15': [('DefaultCertStoreInspectorTest#example', 92, 'HashMap#keySet'),
            ('HarmonyCertStoreInspectorTest#example', 95, 'HashMap#keySet')],
    'P16': [('MethodSorterTest#testJvmMethodSorter', 100, 'Class#getDeclaredMethods')],
    'P17': [('TestSuite#testJSONStringerObject', 79, 'Class#getFields')],
    'P18': [('EventLoggerTest#testEventLogger', 100, 'Class#getDeclaredMethods')],
    'P19': [('BulkJSONDataESSinkTest#testGetBulkData', 49, 'HashMap#entrySet'),
            ('JSONUtilsTest#testGetElasticSearchAddDocument', 35, 'HashMap#entrySet'),
            ('XMLUtilsTest#testGetSolrAddDocument', 36, 'HashMap#entrySet')],
    'P20': [('CollectionTests#testBasicSets', 100, 'HashMap#keySet'),
            ('CollectionTests#testCustomSet', 85, 'HashMap#keySet')],
    'P21': [('JaxRSRestAnnotationProcessorTest#stabilitySettings', 71, 'HashMap#keySet'),
            ('SpringMVCRestAnnotationProcessorTest#stabilitySettings', 76, 'HashMap#keySet')],
}
PAPER_COUNTS = {'P07': 18, 'P10': 14}  # rows above that aggregate several tests

# Coding-assistant triage categories for queue proposals (see the decision notes
# in experiment-queue.jsonl). These are the assistant's judgments, not ground truth.
TRIAGE_CATEGORY = {
    'P03-bfffd31459': 'legal: format detail left unspecified ("the time zone")',
    'P04-0770cfd71b': 'illegal: behavior specified by the method contract',
    'P04-cabb9dc7f2': 'illegal: behavior specified by a related contract (Path.toUri)',
    'P04-85cbb0b5a0': 'illegal: behavior specified by a related contract (Path.toUri)',
    'P08-fb9ec05e97': 'illegal: general clause misapplied to the concrete receiver/input',
    'P08-8424452405': 'illegal: behavior specified by a related contract (Pattern, Scanner)',
    'P13-e920f84429': 'illegal: general clause misapplied to the concrete argument type',
    'P14-dff972866b': 'illegal: behavior specified by a related contract (Formatter)',
    'P14-0a97c64f60': 'illegal: caller dependency misidentified (no ordering used)',
    'S01-f69fa7a9fe': 'out of scope: receiver is project code, not the JDK',
    'S01-2d457d7868': 'out of scope: receiver is project code, not the JDK',
    'S01-55611ca9a7': 'illegal: behavior specified by a related contract (SortedMap.keySet)',
    'P16-13ec35ce4f': 'illegal: behavior specified by the method contract',
    'S01-231aa44fb1': 'implausible: timing deviation far beyond the stated timer precision (no route)',
    'P18-a166034823': 'illegal: behavior specified by the method contract',
    'P18-a6d8a36b3c': 'redirected: wrong as stated; adjacent legal variation confirmed (Throwable.getStackTrace)',
    'P18-9a798ddeb4': 'redirected: wrong as stated; adjacent legal variation confirmed (Throwable.getStackTrace)',
    'P20-ae124002d6': 'implausible: timing deviation far beyond the stated timer precision (no route)',
    'P20-ba7a149fc2': 'legal but unobservable: caller tolerates the alternate',
    'P21-348834ea5a': 'environment prerequisite, not a variation on the same platform',
    'S03-ef2161d56f': 'illegal: behavior specified by a related contract (UTF-8 charset)',
    'S03-86dcc15f82': 'illegal: behavior specified by a related contract (UTF-8 charset)',
    'S01-6cbbd5fada': 'out of scope: receiver is project code, not the JDK',
    'S01-83c8baa997': 'out of scope: receiver is project code, not the JDK',
    'S03-e9a02698ca': 'environment prerequisite, not a variation on the same platform',
    'S03-963f05f61e': 'illegal: behavior specified by the method contract',
    'S03-f0fed235db': 'illegal: behavior specified by a related contract (JLS narrowing conversion)',
    'S02-990255bc07': 'out of scope: receiver is project code, not the JDK',
    'S03-0a1e64bd27': 'illegal: behavior specified by the method contract',
    'S02-63943f2760': 'illegal: behavior specified by a related contract (Locale constructor; variant case-sensitive)',
    'S03-7e03fb5b7a': 'illegal: behavior specified by the method contract',
    'S02-0db10844b2': 'out of scope: receiver is project code, not the JDK',
    'S03-c643baa3fd': 'illegal: behavior specified by the method contract',
    'S01-346e51aa62': 'illegal: behavior specified by the method contract',
    'S02-381ef8aaec': 'illegal: behavior specified by the method contract',
}

# Findings beyond stock NonDex, with their evidence. Each also checked absent from
# both stock NonDex runs by build_beyond_stock().
BEYOND_STOCK = [
    dict(project='P03', test='org.joda.time.TestLocalDateTime_Basics#testToDate_springDST',
         api='java.util.Date.toString()', behavior='zone offset rendered GMT+hhmm instead of GMT+hh:mm',
         evidence='experiments/campaign-queue/P03-date-tostring/runs/20261209T180820Z/result.json'),
    dict(project='P03', test='org.joda.time.TestLocalDateTime_Basics#testToDate_springDST_2Hour40Savings',
         api='java.util.Date.toString()', behavior='zone offset rendered GMT+hhmm instead of GMT+hh:mm',
         evidence='experiments/campaign-queue/P03-date-tostring/runs/20261209T180820Z/result.json'),
    dict(project='P03', test='org.joda.time.TestLocalDateTime_Basics#testToDate_autumnDST',
         api='java.util.Date.toString()', behavior='zone offset rendered GMT+hhmm instead of GMT+hh:mm',
         evidence='experiments/campaign-queue/P03-date-tostring/runs/20261209T180820Z/result.json'),
    dict(project='P07', test='org.apache.commons.lang3.LocaleUtilsTest#testAvailableLocaleList',
         api='java.util.Locale.getAvailableLocales()', behavior='permuted order of the returned array',
         evidence='experiments/registry-generation/evidence/locale-campaign-1/RESULTS.md'),
    dict(project='P18', test='org.dummy.Bug131#testBug131',
         api='java.lang.Throwable.getStackTrace()', behavior='frames omitted (HotSpot -XX:-StackTraceInThrowable / MaxJavaStackTraceDepth<=5); no NonDex extension yet',
         evidence='experiments/campaign-queue/P18-stacktrace-omission/README.md'),
    dict(project='P18', test='org.dummy.Bug139#test',
         api='java.lang.Throwable.getStackTrace()', behavior='frames omitted (HotSpot -XX:-StackTraceInThrowable / MaxJavaStackTraceDepth<=5); no NonDex extension yet',
         evidence='experiments/campaign-queue/P18-stacktrace-omission/README.md'),
    dict(project='S02', test='com.google.gson.JavaSerializationTest#testMapIsSerializable',
         api='java.util.LinkedHashMap serialization (HashMap.writeObject @serialData)',
         behavior='key-value mappings emitted in non-linked order ("no particular order"); standalone JDK patch, no NonDex extension',
         evidence='experiments/campaign-queue/S02-linkedhashmap-serialized-order/README.md'),
    dict(project='P14', test='org.assertj.core.api.AutoCloseableBDDSoftAssertionsTest#should_be_able_to_catch_exceptions_thrown_by_all_proxied_methods',
         api='java.util.Optional.toString()', behavior='another presentation format (Optional{v}); standalone JDK patch, no NonDex extension',
         evidence='experiments/campaign-queue/P14-optional-tostring/README.md'),
    dict(project='P15', test='org.jscep.client.inspect.DefaultCertStoreInspectorTest#example',
         api='java.security.cert.X509Certificate.getSubjectDN()', behavior='implementation-specific Principal named in RFC 2253 canonical form; standalone JDK patch',
         evidence='experiments/campaign-queue/P15-subjectdn-principal/README.md'),
    dict(project='P15', test='org.jscep.client.inspect.HarmonyCertStoreInspectorTest#example',
         api='java.security.cert.X509Certificate.getSubjectDN()', behavior='implementation-specific Principal named in RFC 2253 canonical form; standalone JDK patch',
         evidence='experiments/campaign-queue/P15-subjectdn-principal/README.md'),
]


def manual_review_summary():
    rows = Counter()
    for path in sorted((ROOT / 'search/manual-review-20261210').glob('*-answers.jsonl')):
        if path.name.startswith('S01-S02'):
            continue  # concatenation of the per-chunk files
        for line in path.read_text().splitlines():
            if line.strip():
                answer = json.loads(line)
                rows[(answer['project'], answer['disposition'])] += 1
    if not rows:
        return ''
    projects = sorted({p for p, _ in rows})
    kinds = sorted({k for _, k in rows})
    return ('Manual-review dispositions (December 10 review):\n\n' + table(
        ['Disposition'] + projects + ['Total'],
        [[k] + [rows[(p, k)] for p in projects] + [sum(rows[(p, k)] for p in projects)] for k in kinds]))


def load(path, default=None):
    try:
        with open(path) as stream:
            return json.load(stream)
    except (OSError, ValueError):
        return default


def write_csv(name, rows, fields):
    DATA.mkdir(parents=True, exist_ok=True)
    with open(DATA / name, 'w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(rows)


def table(headers, rows):
    lines = ['| ' + ' | '.join(headers) + ' |', '| ' + ' | '.join('---' for _ in headers) + ' |']
    lines += ['| ' + ' | '.join(str(c) for c in row) + ' |' for row in rows]
    return '\n'.join(lines)


def subjects():
    with open(ROOT / 'search/Evaluation-subjects.csv') as stream:
        return {row['id']: row for row in csv.DictReader(stream)}


def stock(directory):
    out = {}
    for ident in IDS:
        result = load(directory / ident / 'result.json')
        if result:
            out[ident] = result
    return out


def short(test):
    return test.rsplit('.', 1)[-1]


def build_stock(subject_rows):
    s3, s10 = stock(STOCK3), stock(STOCK10)
    rows, tests = [], []
    for ident in IDS:
        a, b = s3.get(ident, {}), s10.get(ident, {})
        base = b.get('baseline') or {}
        rows.append(dict(
            project=ident, repository=subject_rows[ident]['repository'], commit=subject_rows[ident]['commit'],
            cohort=subject_rows[ident]['cohort'],
            status_3seeds=a.get('status', 'missing'), flaky_3seeds=len(a.get('stock_nondex_flaky') or []),
            status_10seeds=b.get('status', 'missing'), flaky_10seeds=len(b.get('stock_nondex_flaky') or []),
            compiler=b.get('compiler', ''), tests=base.get('tests', ''), plain_passed=base.get('passed', ''),
            plain_failed=len(base.get('failed') or []),
            pom_changes='; '.join(b.get('pom_changes') or []),
            paper_flaky=PAPER_COUNTS.get(ident, len(PAPER_TABLE_IV.get(ident, []))) if ident.startswith('P') else ''))
        found3 = set(a.get('stock_nondex_flaky') or [])
        for test in b.get('stock_nondex_flaky') or []:
            tests.append(dict(project=ident, test=test, in_3seed_run=test in found3))
    write_csv('stock_nondex_by_project.csv', rows, list(rows[0]))
    write_csv('stock_nondex_flaky_tests.csv', tests, ['project', 'test', 'in_3seed_run'])

    # Paper comparison, test by test where the paper names the test.
    comparison = []
    for ident, entries in PAPER_TABLE_IV.items():
        b = s10.get(ident, {})
        flaky = b.get('stock_nondex_flaky') or []
        failed = (b.get('baseline') or {}).get('failed') or []
        reports = ' '.join(glob.glob(str(STOCK10 / ident / 'src/**/surefire-reports/TEST-*.xml'), recursive=True))
        for name, failures, cause in entries:
            if name.startswith('('):
                outcome = 'aggregated in paper; see project count'
            elif b.get('status') != 'completed':
                outcome = f'not run ({b.get("status", "missing")})'
            else:
                cls, _, method = name.replace('...', '').partition('#')
                cls = cls.replace(' ', '_')
                hit = [t for t in flaky if cls in t and method.replace(' ', '_') in t]
                plain = [t for t in failed if cls in t]
                if hit:
                    outcome = 'detected by stock NonDex (10 seeds)'
                elif plain:
                    outcome = 'fails in plain run at this revision/JDK (excluded)'
                elif cls.split('_')[0] in reports:
                    outcome = 'ran and passed in all runs'
                else:
                    outcome = 'no matching test report found'
            comparison.append(dict(project=ident, paper_test=name, paper_failures_of_100=failures,
                                   paper_cause=cause, our_outcome=outcome))
    write_csv('paper_table_iv_comparison.csv', comparison, list(comparison[0]))
    return rows, comparison, s3, s10


def build_campaign():
    per_project, assessments, tokens = [], [], Counter()
    for ident in IDS:
        summary = load(CAMPAIGN / f'{ident}.json')
        dirs = [Path(d) for d in glob.glob(str(CAMPAIGN / ident / '*')) if os.path.isdir(d)]
        dispositions, converted, reconsidered, manual_answered = Counter(), 0, 0, 0
        for d in dirs:
            for name in ('response.json', 'assessment-v3-response.json'):
                usage = (load(d / name) or {}).get('usage') or {}
                tokens['prompt'] += usage.get('prompt_tokens', 0)
                tokens['completion'] += usage.get('completion_tokens', 0)
                tokens['requests'] += bool(usage)
            assessment = load(d / 'assessment-v3.json')
            if assessment is None:
                continue
            disposition = assessment.get('disposition', 'unparsed')
            dispositions[disposition] += 1
            converted += bool(assessment.get('converted_by_validator'))
            reconsidered += any(Path(p).name.startswith('assessment-v3-reconsider') for p in glob.glob(str(d / '*')))
            review = load(d / 'manual-review.json')
            manual_answered += review is not None
            selector = (load(d / 'input.json') or {}).get('selector', '')
            assessments.append(dict(project=ident, selector=selector, receipt=str(d.relative_to(ROOT)),
                                    disposition=disposition,
                                    converted_by_validator=bool(assessment.get('converted_by_validator')),
                                    manual_review_answer=(review or {}).get('disposition', ''),
                                    reason=(assessment.get('reason') or '')[:300]))
        # Errors are not saved as assessment-v3.json (they are retried); count them from
        # the project's assessment summary instead.
        latest = load(CAMPAIGN / f'{ident}.assessments.json', []) or []
        errors = sum(isinstance(a.get('result'), dict) and a['result'].get('disposition') == 'assessment_error'
                     for a in latest)
        parts = (summary or {}).get('part_counts', {})
        per_project.append(dict(
            project=ident, selectors_pending=(summary or {}).get('pending', ''),
            selectors_processed=(summary or {}).get('processed', ''),
            out_of_scope=parts.get('out_of_scope', 0), unresolved=parts.get('unresolved_selector', 0),
            screen_no_deep_dive=parts.get('no_deep_dive', 0),
            screen_implementation_candidate=parts.get('implementation_candidate', 0),
            screen_error=parts.get('screen_error', 0),
            assessed=sum(dispositions.values()),
            no_legal_variation=dispositions['no_legal_variation'], manual_review=dispositions['manual_review'],
            ready_for_experiment=dispositions['ready_for_experiment'],
            assessment_error=errors,
            converted_by_validator=converted, reconsider_retries=reconsidered,
            manual_review_answered=manual_answered))
    write_csv('campaign_funnel_by_project.csv', per_project, list(per_project[0]))
    write_csv('campaign_assessments.csv', assessments, list(assessments[0]) if assessments else ['project'])
    scope_file = CAMPAIGN / 'scope-priority-check/scope-by-project.txt'
    return per_project, assessments, tokens, scope_file.read_text() if scope_file.is_file() else ''


def build_queue():
    rows = []
    path = CAMPAIGN / 'experiment-queue.jsonl'
    for line in open(path) if path.is_file() else []:
        entry = json.loads(line)
        notes = [h.get('note', '') for h in entry.get('history', []) if h.get('note')]
        rows.append(dict(id=entry['id'], project=entry['project'], selector=entry['selector'],
                         behavior=entry.get('behavior', ''), status=entry['status'],
                         caller=f'{entry["caller"]["file"]}:{entry["caller"]["line"]}',
                         model_alternate=entry.get('alternate', ''),
                         triage_category=TRIAGE_CATEGORY.get(entry['id'], 'not yet categorized'),
                         triage_note=' | '.join(notes)))
    write_csv('experiment_queue.csv', rows, list(rows[0]) if rows else ['id'])
    return rows


def build_date_experiment():
    result = load(DATE_RUN / 'result.json') or {}
    rows = []
    for stage, data in (result.get('stages') or {}).items():
        if 'tests' not in data:
            continue
        rows.append(dict(stage=stage, tests=data['tests'], failures=data['failures'], errors=data['errors'],
                         failed=' '.join(data.get('failed') or []), shuffles=data.get('shuffles', ''),
                         extension_counters=data.get('extensions') or ''))
    write_csv('date_tostring_experiment.csv', rows, list(rows[0]) if rows else ['stage'])
    return result, rows


FINDING_ORIGIN = {'experiments/campaign-queue/P03-date-tostring': ('LLM proposal (queue, approved)', 'NonDex registry extension'), 'experiments/registry-generation/evidence/locale-campaign-1': ('earlier registry-generation campaign (model-written payload)', 'NonDex registry extension'), 'experiments/campaign-queue/P18-stacktrace-omission': ('triage of a wrong LLM proposal, redirected', 'HotSpot JVM flags'), 'experiments/campaign-queue/S02-linkedhashmap': ('LLM escalation, answered in manual review', 'standalone JDK patch'), 'experiments/campaign-queue/P14-optional-tostring': ('LLM escalation, answered in manual review', 'standalone JDK patch'), 'experiments/campaign-queue/P15-subjectdn': ('LLM escalation, answered in manual review', 'standalone JDK patch')}


def build_beyond_stock(s3, s10):
    rows = []
    for finding in BEYOND_STOCK:
        flagged = [s for s, runs in (('3 seeds', s3), ('10 seeds', s10))
                   if finding['test'] in json.dumps(runs.get(finding['project'], {}))]
        found, verified = next(v for k, v in FINDING_ORIGIN.items() if finding['evidence'].startswith(k))
        rows.append(dict(finding, found_by=found, verified_by=verified,
                         flagged_by_stock_nondex=', '.join(flagged) or 'no'))
    write_csv('beyond_stock_findings.csv', rows, list(rows[0]))
    return rows


def main():
    now = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    subject_rows = subjects()
    stock_rows, comparison, s3, s10 = build_stock(subject_rows)
    funnel, assessments, tokens, scope_text = build_campaign()
    queue = build_queue()
    date_result, date_rows = build_date_experiment()
    beyond = build_beyond_stock(s3, s10)

    total3 = sum(r['flaky_3seeds'] for r in stock_rows)
    total10 = sum(r['flaky_10seeds'] for r in stock_rows)
    built10 = sum(r['status_10seeds'] == 'completed' for r in stock_rows)
    paper_total = sum(PAPER_COUNTS.get(i, len(e)) for i, e in PAPER_TABLE_IV.items())
    ours_p = sum(r['flaky_10seeds'] for r in stock_rows if r['project'].startswith('P'))
    outcome_counts = Counter(c['our_outcome'] for c in comparison if not c['paper_test'].startswith('('))
    agg = lambda key: sum(int(r[key] or 0) for r in funnel)
    queue_status = Counter(r['status'] for r in queue)
    categories = Counter(re.sub(r'\s*\(.*\)', '', r['triage_category']) for r in queue)
    done_projects = [r['project'] for r in funnel
                     if r['selectors_pending'] != '' and r['selectors_pending'] == r['selectors_processed']]

    md = [f'# Report evidence: LLM-assisted API perturbation for NonDex', '',
          f'Generated {now} by `search/build_report_evidence.py` from saved receipts. Re-run it to refresh; '
          'campaign numbers change while screening continues. Every table has a CSV in `report/data/`.', '',
          '## Headline numbers', '',
          f'- Stock NonDex baseline (10 seeds, JDK 11): **{total10} flaky tests** in {built10}/24 subjects; '
          f'{ours_p} in P01–P21, against {paper_total} in the original paper.',
          f'- Campaign: {agg("selectors_processed")} selector records processed so far (including out-of-scope non-JDK ones), '
          f'{agg("screen_implementation_candidate")} candidate screen parts, {agg("assessed")} saved assessments, '
          f'{len(queue)} experiment proposals.',
          f'- Proposals: {queue_status.get("completed", 0) + queue_status.get("approved", 0)} legal, '
          f'{queue_status.get("rejected", 0)} rejected, {queue_status.get("pending_triage", 0)} pending.',
          f'- Beyond stock NonDex: **{len(beyond)} flaky tests** from **{len({r["api"] for r in beyond})} JDK '
          f'behaviors** that NonDex does not perturb; stock NonDex flagged none of them.',
          f'- Local-model cost: {tokens["prompt"] + tokens["completion"]:,} tokens over {tokens["requests"]:,} requests.', '',
          '## Suggested 6-page outline', '',
          '1. Introduction and motivation: wrong assumptions on unspecified behavior, NonDex\'s fixed API list (0.5 page).',
          '2. Approach: pipeline, gates and validator, registry extensions, controls (sections 3 and 5 here; 1.5 pages, one figure for the funnel).',
          '3. Evaluation setup: subjects, environment, stock baseline method (section 2 and the start of section 4; 0.5 page).',
          '4. Results: RQ1, the stock baseline vs the paper (section 4); RQ2, the campaign funnel and proposal precision (sections 5–6); RQ3, new flaky tests and case studies (section 7) (2.5 pages).',
          '5. Threats, related work and conclusion (section 8; 1 page).', '',
          '## 1. Research question and claim boundaries', '',
          'Can a local LLM, given versioned JDK contracts and the exact test call sites, find JDK API behaviors '
          'that tests wrongly assume are fixed, beyond the ones NonDex already perturbs? It does this by '
          'screening each caller assumption, checking the contract for a legal alternate, and handing '
          'proposals to NonDex as registry extensions.', '',
          'Keep these categories separate in the report:',
          '- **Model labels** (screen and assessment dispositions) are not findings.',
          '- **Triage decisions** on queue proposals are the coding assistant\'s judgment, recorded with reasons.',
          '- **Verified outcomes** are test runs with plain, disabled, stock NonDex, isolated-extension and '
          'combined controls.',
          '- **NonDex coverage claims** go only through `NonDex.wiki/SUPPORTED-APIS.md`. The extensions here '
          'are disabled registry candidates, not supported APIs.', '',
          '## 2. Subjects and setup', '',
          f'Subjects are 24 pinned Java projects: the 21 open-source projects with flaky tests in the original '
          f'NonDex paper\'s Table III (P01–P21, exact paper revisions) and three supplemental projects (S01–S03). '
          f'The list is in `search/Evaluation-subjects.csv` and `report/data/stock_nondex_by_project.csv`.', '',
          table(['ID', 'Repository', 'Commit', 'Cohort'],
                [(i, subject_rows[i]['repository'], subject_rows[i]['commit'][:10], subject_rows[i]['cohort'])
                 for i in IDS]), '',
          'Environment:',
          '- TACC Lonestar6. Model inference ran on NVIDIA A100 40 GB nodes (gpu-a100 and gpu-a100-small), '
          'and the NonDex and Maven runs on CPU nodes (normal and development queues).',
          '- Runtime JDK: Temurin 11.0.33+10. Subjects compile with Temurin 8u514 `javac`, forked from Maven, '
          'falling back to JDK 11 `javac --release 8`.',
          '- Build tool: Maven 3.9.9.',
          '- NonDex: stock 2.2.5-SNAPSHOT (upstream f1f407c); `NonDex/` adds generic registry-extension '
          'loading (`Agent/contracts/extensions/REGISTRY.json`).',
          '- Local model: Qwen3-Coder-30B served by llama.cpp (`local-llm/start-gpu-server.sh`) at temperature 0, '
          'with JSON responses.', '',
          '## 3. Pipeline', '',
          '1. **Inventory.** The pipeline resolved every JDK and library call in each pinned checkout to an '
          'owner and signature. Each project/selector pair is joined to versioned Javadoc and to bounded '
          'caller excerpts (the call line plus the assertions that use it).',
          '2. **Scope and priority.** Only JDK-owned selectors are screened. Selectors owned by project code, '
          'libraries or test frameworks are recorded as out of scope. JDK selectors are ordered by '
          'priority: iteration order, then collection mutability, then environment defaults, then everything '
          'else.',
          '3. **Caller screen.** For each call-site batch, the model must name the guarantee the caller relies '
          'on and quote the source line that shows it. The quote is checked against the pinned source. '
          'Outcomes are `no_deep_dive`, `implementation_candidate`, `screen_error` and '
          '`unresolved_selector`.',
          '4. **Assessment** of each implementation candidate, using the contract plus an implementation '
          'excerpt. The disposition is `no_legal_variation`, `manual_review` or `ready_for_experiment`. '
          'Rules enforced by a validator:',
          '   - A missing guarantee is the target, never a reason to dismiss a candidate.',
          '   - `no_legal_variation` needs a basis: a quoted contract passage, or implementation lines with '
          'no unspecified dependencies.',
          '   - Any listed unspecified dependency forces `manual_review`, after one reconsideration request '
          'to the model.',
          '5. **Experiment queue.** `ready_for_experiment` proposals go to `experiment-queue.jsonl` for '
          'triage. An approved proposal becomes a disabled registry entry and runs against the unchanged '
          'test with these controls:',
          '   - plain run and plain recheck;',
          '   - shuffling disabled;',
          '   - stock NonDex with the same seeds;',
          '   - the extension alone (isolated);',
          '   - the extension together with stock NonDex (combined);',
          '   - per-run extension activation counters.',
          '6. **Stock baseline.** Stock NonDex runs on all 24 subjects (`search/run_stock_nondex.py`) with '
          'the same seeds. A finding counts as beyond NonDex only if stock NonDex never flags that test.', '',
          'Code: `search/screen_caller_assumptions.py` (screen and assessment), `search/monitor_caller_campaign.py` '
          '(health, queue sync, blocker escalation), `search/experiment_queue.py` (queue, triage, runs) and '
          '`search/run_stock_nondex.py` (baseline).', '',
          '## 4. Stock NonDex baseline (RQ: what does existing NonDex already find?)', '',
          'Configuration: FULL mode, one clean run plus N seeded shuffled runs starting at seed 933178. A test '
          'is flaky if it passed in the plain run and in NonDex\'s clean run, then failed in at least one '
          'shuffled run.', '',
          f'- 3 seeds: **{total3}** flaky tests.',
          f'- 10 seeds: **{total10}** flaky tests across {built10}/24 subjects that built.', '',
          table(['Project', 'Tests (plain pass)', 'Plain failures', 'Flaky, 3 seeds', 'Flaky, 10 seeds',
                 'Paper Table IV', 'Status / build note'],
                [(r['project'], f'{r["tests"]} ({r["plain_passed"]})', r['plain_failed'], r['flaky_3seeds'],
                  r['flaky_10seeds'], r['paper_flaky'],
                  r['status_10seeds'] + (f'; {r["pom_changes"]}' if r['pom_changes'] else ''))
                 for r in stock_rows]), '',
          'Build notes:',
          '- P04 fails because Scala 2.10\'s compiler cannot load JDK 8u514 classes.',
          '- P10 fails because its `gmultipart` googlecode repository no longer exists.',
          '- P05 and P18 build after pinning, in a disposable copy, the Maven plugins that Maven 3.9 upgrades '
          'by default: `goalPrefix` for `maven-plugin-plugin` (P05) and antrun 1.8 (P18).',
          '- P01 needs Surefire 2.20 because its JUnit is older than 4.12.', '',
          'Per-test list: `report/data/stock_nondex_flaky_tests.csv`. Raw logs: '
          '`Agent/results/stock-nondex-20261209{,-10seeds}/<ID>/`.', '',
          '### Comparison with the original NonDex paper', '',
          f'The paper reports {paper_total} flaky tests in P01–P21 (Java 8, 10 seeds, then 100 seeds to '
          f'measure). Our stock NonDex run flags {ours_p} in P01–P21 on JDK 11 with 10 seeds. P07 accounts '
          'for most of the difference (81 here, 18 in the paper): JDK 11 reflection order exposes many more '
          'field-order tests. The nine extra P07 date and time-zone tests are unverified; they may come from '
          'default-zone state leaking between tests.', '',
          'How each test the paper names fares in our 10-seed run:', '',
          table(['Outcome', 'Paper tests'], sorted(outcome_counts.items(), key=lambda x: -x[1])), '',
          'Per test: `report/data/paper_table_iv_comparison.csv`. The table above uses heuristic name '
          'matching, so check the "no matching report" rows by hand.', '',
          '## 5. LLM campaign funnel', '',
          f'Inventory scope (all 24 projects): {scope_text.splitlines()[-2] if scope_text else "see scope-by-project.txt"}', '',
          f'Projects whose pending selectors are all processed: {", ".join(done_projects) or "none"}.', '',
          'P01 (ReflectASM) is not in this campaign: its 120 inventory rows were reviewed under the earlier '
          'manual source/contract review (`search/manual-review-20261208/P01-REVIEW.md`, 120/120) before the '
          'campaign rules changed, so the automated campaign started at P02. P02 also carries 10 earlier manual '
          'dispositions. This is why the campaign processed 20,563 of the 20,706 inventory rows (143 rows had '
          'earlier manual dispositions). Report P01 under the manual review, not the LLM funnel.', '',
          'Error retries: errors are retried only when a runner restarts on a project. S01–S03 got two dedicated '
          'retry passes; P-project errors were retried only where a runner restart covered that project (restarts '
          'resumed at P07, P10 and P16), so earlier P errors may be first-attempt failures. The S errors left after '
          'the second pass recurred on every retry: mostly citations the validator cannot '
          'match to the supplied contract (including "no legal variation" verdicts whose guarantee citation does '
          'not match), Java symbol-resolution failures in the caller tracer, truncated responses, and failed '
          'helper controls. They are tooling or validation failures, not candidates.', '',
          table(['Project', 'Pending', 'Processed', 'Out of scope', 'Screen: no deep dive', 'Screen: candidate',
                 'Screen errors', 'Assessed', 'No legal variation', 'Manual review', 'Ready for experiment',
                 'Assessment errors', 'Converted by validator', 'Manual answers'],
                [(r['project'], r['selectors_pending'], r['selectors_processed'], r['out_of_scope'],
                  r['screen_no_deep_dive'], r['screen_implementation_candidate'], r['screen_error'],
                  r['assessed'], r['no_legal_variation'], r['manual_review'], r['ready_for_experiment'],
                  r['assessment_error'], r['converted_by_validator'], r['manual_review_answered'])
                 for r in funnel]), '',
          f'Totals: {agg("screen_implementation_candidate")} screen parts became implementation candidates. '
          f'Of {agg("assessed")} assessments, {agg("no_legal_variation")} were no legal variation, '
          f'{agg("manual_review")} manual review, {agg("ready_for_experiment")} ready for experiment and '
          f'{agg("assessment_error")} errors that are retried on resume. When the model answered no legal variation while listing '
          f'unspecified dependencies, it was asked to reconsider: {agg("reconsider_retries")} times. In '
          f'{agg("converted_by_validator")} cases it kept the contradiction and the validator converted the '
          f'answer to manual review. {agg("manual_review_answered")} manual-review questions were answered from '
          'source by the coding assistant or Codex (`manual-review.json` sidecars). The December 10 review answered '
          'every remaining escalation (375 questions in P14–P21 and S01–S03; decisions in '
          '`search/manual-review-20261210/*-answers.jsonl`, brief in `BRIEF.md`). It produced three legal '
          'variations, each verified by a standalone JDK patch (section 7, case studies D–F): LinkedHashMap '
          'serialized order (S02), `Optional.toString()` format (P14) and the `getSubjectDN()` Principal name (P15). '
          'One weak lead was not run: P15 `MessageDigest.toString()`, whose documentation says only "a string '
          'representation" (no explicit permission). Earlier answers (P02–P14) added no verified failures.', '',
          manual_review_summary(), '',
          f'Model cost, from the saved response `usage` fields of first-pass screening and v3 assessment '
          f'requests (retries and reconsiderations excluded): {tokens["requests"]} requests, '
          f'{tokens["prompt"]:,} prompt tokens and {tokens["completion"]:,} completion tokens, all on the local '
          'GPU with no paid API calls.', '',
          'A "screen part" is one call-site batch of a selector, so one selector can have several parts. '
          'Per assessment: `report/data/campaign_assessments.csv`.', '',
          '## 6. Experiment queue and triage', '',
          f'Status counts: {dict(queue_status)}. Proposal precision so far: '
          f'{queue_status.get("completed", 0) + queue_status.get("approved", 0)} legal of {len(queue)} triaged.', '',
          table(['ID', 'Selector', 'Caller', 'Status', 'Triage category'],
                [(r['id'], f'`{r["selector"]}`', r['caller'].rsplit('/', 1)[-1], r['status'],
                  r['triage_category']) for r in queue]), '',
          'Rejection categories (the error analysis for the report):', '',
          table(['Category', 'Count'], sorted(categories.items(), key=lambda x: -x[1])), '',
          'The dominant model error is citing a true "may vary" clause from the general contract without '
          'checking whether it applies to the concrete receiver, argument or input in the test. It also '
          'treats behavior as unspecified when a related class\'s contract defines it, such as `Formatter`, '
          '`Pattern` or `Path.toUri`. Full decision notes: `report/data/experiment_queue.csv`.', '',
          '## 7. Findings beyond stock NonDex', '',
          table(['Project', 'Test', 'API', 'Perturbed behavior', 'Found by', 'Verified by', 'Flagged by stock NonDex?'],
                [(r['project'], short(r['test']), f'`{r["api"]}`', r['behavior'], r['found_by'], r['verified_by'],
                  r['flagged_by_stock_nondex']) for r in beyond]), '',
          'Discovery route matters for the research question. Only the P03 behavior reached '
          '`ready_for_experiment` as a model proposal and was approved as stated. P07 came from the earlier '
          'registry-generation campaign. P18 came from correcting a wrong model proposal. S02, P14 and P15 '
          'came from questions the model escalated as `manual_review` (it found the right call site and the '
          'open contract question but did not settle it). In every case the model located the call site; '
          'the legality decision and the experiment were the assistant\'s.', '',
          '### Case study A: `Date.toString()` in Joda-Time (P03)', '',
          'Contract: `Date.toString` documents its format as `EEE MMM dd HH:mm:ss zzz yyyy`, with `zzz` '
          'described only as "the time zone", which may be empty if unavailable. Temurin 11 prints a custom '
          'zone as `GMT+02:00`. `TestLocalDateTime_Basics` hard-codes that form at lines 873, 889 and 905. '
          'The alternate `GMT+0200` keeps every other field and the instant unchanged (payload controls '
          '57/57). It ran as disabled registry entry `date-tostring-offset-format-v1` through NonDex\'s '
          '`successful_reference_return_v1` hook with a two-way choice per call.', '',
          table(['Stage', 'Tests', 'Failures', 'Failed tests', 'Shuffles', 'Extension counters'],
                [(r['stage'], r['tests'], r['failures'], r['failed'] or '-', r['shuffles'] or '-',
                  r['extension_counters'] or '-') for r in date_rows]), '',
          'Every failure lines up with a run where the extension chose the alternate: 3 alternates gave '
          '3 failures, 1 gave 1 and 0 gave 0. Stock NonDex made 67 shuffles per run with no failures. '
          f'Hashes: registry `{date_result.get("registry_sha256", "")[:16]}…`, composed runtime '
          f'`{date_result.get("composed_sha256", "")[:16]}…`. Open items: the 19 standard registry controls '
          'have not been run for this entry, legality is the assistant\'s judgment, and the scope is Temurin '
          '11.0.33+10 with the default locale.', '',
          '### Case study B: `Locale.getAvailableLocales()` in Commons Lang (P07)', '',
          f'From `{LOCALE.relative_to(ROOT)}`: the model proposed a permutation of the returned array that '
          'keeps membership and multiplicity. The generated payload passed 19/19 registry controls. '
          '`LocaleUtilsTest#testAvailableLocaleList` failed in 6/20 isolated and 6/20 combined executions, '
          'each time one of its two calls selected the alternate, and in 0/20 stock executions. The plain '
          'recheck passed. This API is not among the paper\'s Table I models.', '',
          '### Case study C: stack-trace frame omission in slf4j (P18)', '',
          'The model flagged `LogRecord.getSourceMethodName()`, citing that an inferred caller "may only be '
          'approximate". That is wrong as stated: slf4j-jdk14 sets the caller explicitly, which turns off the '
          'JDK\'s inference. The value slf4j sets comes from `new Throwable().getStackTrace()`, whose contract '
          'lets a VM "omit one or more stack frames" or return a zero-length array. HotSpot does both with '
          'product flags. The unchanged `Bug131` and `Bug139` tests fail with `-XX:-StackTraceInThrowable` and '
          'with `MaxJavaStackTraceDepth` from 1 to 5 (`expected:<testBug131> but was:<log>`). They pass in the '
          'plain run, at depth 6 or more, in the recheck and under stock NonDex with 10 seeds. This finding '
          'came from triaging an incorrect model proposal and following the data flow one call further. It '
          'is verified on an unmodified JVM, but it is not yet a NonDex extension. Evidence: '
          '`experiments/campaign-queue/P18-stacktrace-omission/`.', '',
          '### Case study D: LinkedHashMap serialized order in gson (S02)', '',
          'The model escalated `ObjectInputStream.readObject()` and `Map.keySet()` in '
          '`JavaSerializationTest#testMapIsSerializable` for manual review, without proposing a variation. '
          'Manual review traced the path: gson parses `{"b":1,"c":2,"a":3}` into its `LinkedTreeMap`, whose '
          '`writeReplace()` serializes it as a JDK `LinkedHashMap`. LinkedHashMap has no serialized form of its '
          'own; it inherits `HashMap.writeObject`, whose `@serialData` says the mappings "are emitted in no '
          'particular order", and `readObject` re-inserts them in stream order. The test asserts the copy '
          'iterates `b, c, a`. A JDK 11 `LinkedHashMap` patched only to emit mappings in reverse linked order '
          '(`--patch-module java.base`) makes the unchanged test fail ("contents match, but order was wrong; '
          'expected [b, c, a] but was [a, c, b]"); plain and recheck runs pass, and stock NonDex with 10 seeds '
          'never flags it. Soft spot: one can argue LinkedHashMap\'s insertion-order contract implies order '
          'survives serialization; its documentation does not say so. Standalone patch, not a NonDex '
          'extension. Evidence: `experiments/campaign-queue/S02-linkedhashmap-serialized-order/`.', '',
          '### Case studies E and F: `Optional.toString()` (P14) and `getSubjectDN()` (P15)', '',
          'Both came from manual review of escalations, and both are documented as unportable. assertj\'s '
          '`AutoCloseableBDDSoftAssertionsTest` asserts the exact text `Optional[not empty]`, although JDK 11 says '
          'the `Optional.toString()` "presentation format is unspecified and may vary between implementations '
          'and versions"; a patch printing `Optional{not empty}` (value still present, empty still distinct) fails '
          'the test. jscep\'s `CertStoreInspectorTest#example` asserts `getSubjectDN().getName()` equals `CN=ca`, '
          'although the method "returns the subject as an implementation specific Principal object, which should '
          'not be relied upon by portable code"; a patch returning the RFC 2253 canonical name (`cn=ca`) fails all '
          '16 parameterized cases. Plain and recheck runs pass and stock NonDex never flags either. Evidence: '
          '`experiments/campaign-queue/P14-optional-tostring/`, `experiments/campaign-queue/P15-subjectdn-principal/`.', '',
          '## 8. Threats to validity and limitations', '',
          '- **Legality judgment.** Whether an alternate is allowed by the contract is decided by the '
          'assistant and the model, without independent human review.',
          '- **Single JDK.** Every result is for Temurin 11.0.33+10. The paper used Java 8, so JDK-dependent '
          'order changes the stock counts.',
          '- **Seeds.** The stock baseline uses 10 seeds; the paper used 10 to detect and 100 to measure. '
          'Low-rate flaky tests can be missed.',
          '- **Test identity.** Paper-test matching uses class and method name heuristics.',
          '- **Model coverage.** The screen sees bounded excerpts, so assumptions spread across files can be '
          'missed. Assessment and screen errors are retried, not hand-checked.',
          '- **Remaining gaps.** Screening finished for P02–P21 and S01–S03, and every manual-review escalation '
          'is answered. Screen and assessment errors that recur on retry were not hand-reviewed, and P01 was '
          'covered by the earlier manual review, so the beyond-NonDex count is still a lower bound.',
          '- **Manual review by assistant subagents.** The S01–S03 answers were drafted by four parallel '
          'coding-assistant reviewers under one written brief and spot-checked; every legal-variation '
          'candidate was re-checked against source and run. Other dispositions were not individually re-verified.',
          '- **Recall.** Recall against a ground truth is unmeasured. The paper\'s Table IV covers only '
          'NonDex-modeled APIs.',
          '- **Unverified stock additions.** The nine new P07 date tests in the stock run are unverified as '
          'order dependencies.', '',
          '## 9. Operations log (for the methods section)', '',
          '- **Campaign GPU jobs:**',
          '  - 3659082 (ended at its time limit, 17:55 UTC)',
          '  - 3659499 (c306-003, from P07)',
          '  - idev 3659495 (v330-001, P10–P21, from 19:58 UTC)',
          '  - idev 3660451 (v330-014, S01–S03, from 23:00 UTC)',
          '- **Stock NonDex jobs:**',
          '  - 3659657 (3 seeds, 6 min)',
          '  - 3659992 (10 seeds, 12 min)',
          '- **Date.toString experiment:** job 3659503.',
          '- **Incidents:**',
          '  - The model ignored the "missing guarantee" rule; fixed with a basis requirement, a validator and '
          'a reconsideration retry.',
          '  - Immediate assessment re-ran old non-JDK flags; fixed by restricting it to JDK selectors.',
          '  - Codex usage limits paused blocker review; the monitor now requeues failed batches.',
          '  - The monitor crashed on a list-valued blocker key at 21:01 UTC; patched and restarted at 21:46 '
          'UTC.',
          '  - Cancelling jobs mid-request left a few `assessment_error` records, which are retried on resume.',
          '- **Narrative history:** `PROGRESS_ALL_PROJECTS.md` and `HANDOFF.md`, December 9 sections.', '',
          '## 10. Reproduction', '',
          '```bash',
          '# Stock NonDex baseline (CPU node)',
          'RUNS=10 OUT=Agent/results/stock-nondex-20261209-10seeds JOBS=6 sbatch --export=ALL search/jobs/stock-nondex.sbatch',
          '# LLM campaign (GPU node; parallel runners take disjoint ranges, one monitor)',
          'START=P16 THROUGH=P21 sbatch --export=ALL search/jobs/caller-campaign-gpu.sbatch',
          'START=S01 THROUGH=S03 LOG=live-campaign-S.log MONITOR=0 sbatch --export=ALL search/jobs/caller-campaign-gpu.sbatch',
          '# Queue triage and experiments',
          'python3 search/experiment_queue.py list',
          'python3 search/experiment_queue.py decide <ID> approve|reject --note "..."',
          '# Date.toString experiment',
          'sbatch experiments/campaign-queue/P03-date-tostring/run.sbatch',
          '# Refresh this file',
          'python3 search/build_report_evidence.py',
          '```', '',
          '## 11. File index', '',
          table(['What', 'Path'], [
              ('This summary', 'report/REPORT-EVIDENCE.md'),
              ('Tables as CSV', 'report/data/'),
              ('Campaign receipts (requests, responses, assessments)', str(CAMPAIGN.relative_to(ROOT)) + '/<ID>/<hash>/'),
              ('Experiment queue with triage history', str(CAMPAIGN.relative_to(ROOT)) + '/experiment-queue.jsonl'),
              ('Stock NonDex runs', 'Agent/results/stock-nondex-20261209{,-10seeds}/'),
              ('Date.toString experiment', str(DATE_RUN.relative_to(ROOT))),
              ('Locale experiment', str(LOCALE.parent.relative_to(ROOT))),
              ('Registry entries and payloads', 'Agent/contracts/extensions/'),
              ('Paper text (Table IV)', str(PAPER.relative_to(ROOT))),
              ('Coverage ground truth', 'NonDex.wiki/SUPPORTED-APIS.md'),
          ]), '']
    OUT.mkdir(exist_ok=True)
    (OUT / 'REPORT-EVIDENCE.md').write_text('\n'.join(md))
    print(OUT / 'REPORT-EVIDENCE.md')


if __name__ == '__main__':
    main()
