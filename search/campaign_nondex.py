"""Route model-proposed variations to pinned, controlled NonDex experiments."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile

from screen_api_contracts import dump
from project_paths import ROOT, STOCK_NONDEX_JARS

EXTENSION_PIPELINE = ROOT / 'Agent/extension_pipeline.py'
SUBJECT_RUNNER = ROOT / 'experiments/registry-extensions/run_subjects.py'
STOCK_JAR = STOCK_NONDEX_JARS / 'nondex-instrumentation-2.2.5-SNAPSHOT.jar'
JUNIT_SHA = 'a2aa2c3bb2b72da76c3e6a71531f1eefdc350494819baf2b1d80d7146e020f9e'
SEEDS = (933178, 974622, 1016066)
YAML_TEST = 'test/com/esotericsoftware/yamlbeans/GenericTest.java'
# Exact project, selector, behavior, and test source bindings. Model prose never
# supplies commands, paths, regular expressions, or registry IDs.
ROUTES = {
    ('P02', 'com.esotericsoftware.yamlbeans.YamlWriter.write(java.lang.Object)', 'hashmap_iteration_order'):
        dict(kind='stock', source=YAML_TEST, lines=(43, 52)),
    ('P10', 'java.util.Hashtable.keys()', 'hashtable_key_enumeration_order'):
        dict(kind='registry', source='vraptor-core/src/test/java/br/com/caelum/vraptor/http/VRaptorRequestTest.java',
             case='vraptor-hashtable-keys'),
    ('S01', 'java.util.Hashtable.keys()', 'hashtable_key_enumeration_order'):
        dict(kind='registry', source='src/test/java/org/apache/commons/collections4/CollectionUtilsTest.java',
             case='collections-hashtable-keys'),
}
REVISIONS = {'P02': '2ccfbd9d57d21e821fcfa118c5ac197d5faab8df',
             'P10': '443cf0ed1debd4fefe8b3279b814cf8db38df550',
             'S01': 'cab58b3a8093a2f6b84f12783a3fb358747310f7'}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(out, label, argv, env=None):
    path = out / f'{label}.log'
    with path.open('w') as log:
        proc = subprocess.run(list(map(str, argv)), stdout=log, stderr=subprocess.STDOUT,
                              cwd=ROOT, env=env, timeout=1800)
    return dict(command=list(map(str, argv)), exit_code=proc.returncode,
                log=path.name, sha256=sha(path))


def stock_yamlbeans(out, java_home, junit):
    """Compile pinned sources and vary only HashMap traversal in GenericTest."""
    if not junit.is_file() or sha(junit) != JUNIT_SHA:
        raise ValueError('Supply the stock JUnit 4.8.2 jar with --junit-jar')
    revision = REVISIONS['P02']
    source = ROOT / 'search/sources/campaign/P02'
    git = ['git', '-c', f'safe.directory={source}', '-C', str(source)]
    names = subprocess.check_output([*git, 'ls-tree', '-r', '--name-only', revision, '--', 'src'],
                                    text=True).splitlines()
    sources = []
    for name in [*(n for n in names if n.endswith('.java')), YAML_TEST]:
        target = out / 'source' / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(subprocess.check_output([*git, 'show', f'{revision}:{name}']))
        sources.append(target)
    classes = out / 'classes'
    classes.mkdir()
    java, javac = java_home / 'bin/java', java_home / 'bin/javac'
    patch = out / 'instrumented.jar'
    stages = {}
    result = dict(status='in_progress', revision=revision, test='GenericTest#testWrite',
                  junit_sha256=sha(junit), stock_jar_sha256=sha(STOCK_JAR), stages=stages)
    result_path = out / 'subject-result.json'
    def stage(label, command):
        row = stages[label] = run(out, label, command)
        dump(result_path, result)
        return row
    try:
        if stage('compile', [javac, '-source', '8', '-target', '8', '-cp', junit,
                             '-d', classes, *sources])['exit_code']:
            raise ValueError('Pinned subject compilation failed')
        if stage('instrument', [java, '-jar', STOCK_JAR, patch])['exit_code']:
            raise ValueError('Stock NonDex instrumentation failed')
        with ZipFile(patch) as jar:
            if 'java/util/HashMap$HashIterator$HashIteratorShuffler.class' not in jar.namelist():
                raise ValueError('Instrumented HashMap helper is missing')
        result['instrumented_sha256'] = sha(patch)
        test = ['-cp', os.pathsep.join(map(str, [classes, junit])),
                'org.junit.runner.JUnitCore', 'com.esotericsoftware.yamlbeans.GenericTest']
        patch_args = ['--patch-module', 'java.base=' + os.pathsep.join(map(str, [patch, STOCK_JAR])),
                      '--add-exports', 'java.base/edu.illinois.nondex.shuffling=ALL-UNNAMED',
                      '--add-exports', 'java.base/edu.illinois.nondex.common=ALL-UNNAMED',
                      '-DnondexMode=FULL', f'-DnondexDir={out / "nondex"}']
        labels = [('baseline', None, None), ('disabled', SEEDS[0], '(?!)'),
                  *((f'stock-{seed}', seed, r'.*java\.util\.HashMap\$HashIterator.*') for seed in SEEDS),
                  ('recheck', None, None)]
        for label, seed, scope in labels:
            flags = [] if seed is None else [*patch_args, f'-DnondexSeed={seed}',
                                              f'-DnondexFilter={scope}', f'-DnondexExecid={label}']
            row = stage(label, [java, *flags, *test])
            log = (out / row['log']).read_text()
            row['two_tests_reported'] = bool(re.search(r'OK \(2 tests\)|Tests run: 2,', log))
            row['target_failure'] = bool(re.search(r'^1\) testWrite\(com\.esotericsoftware\.yamlbeans\.GenericTest\)',
                                                   log, re.M)
                                         and 'Tests run: 2,  Failures: 1' in log
                                         and 'ComparisonFailure' in log and 'stringMap' in log)
            if seed is not None:
                counter = (out / 'nondex' / label / 'invocations').read_text()
                match = re.search(r'SHUFFLES:(\d+)', counter)
                if not match:
                    raise ValueError(f'Missing shuffle count for {label}')
                row['shuffles'] = int(match[1])
        controls = [stages[name] for name in ('baseline', 'disabled', 'recheck')]
        seeded = [stages[f'stock-{seed}'] for seed in SEEDS]
        if (any(row['exit_code'] or not row['two_tests_reported'] for row in controls)
                or stages['disabled']['shuffles'] != 0
                or any(not row['two_tests_reported'] or not row['shuffles'] for row in seeded)
                or any(row['exit_code'] and not row['target_failure'] for row in seeded)):
            raise ValueError('A control, activation counter, or test outcome needs review')
        result.update(status='completed_requires_attribution_review',
                      target_failure_forks=sum(row['target_failure'] for row in seeded))
    except (OSError, ValueError, TypeError, subprocess.SubprocessError) as error:
        result.update(status='execution_blocked', reason=str(error))
    dump(result_path, result)
    return result


def registry_controls(subject, entry):
    stages = json.loads(subject.read_text())['stages']
    for label in ('baseline', 'recheck'):
        stage = stages[label]
        counts = stage['surefire']
        if stage['exit_code'] or counts['tests'] <= counts['skipped'] or stage['failures']:
            raise ValueError(f'{label} did not pass with fresh test reports')
    for label in ('stock', 'registry-isolated', 'registry-combined'):
        forks = stages[label]['executions']
        if len(forks) != len(SEEDS) or any(f['surefire']['tests'] <= f['surefire']['skipped'] for f in forks):
            raise ValueError(f'{label} lacks fresh reports for the seeded forks')
        clean_reports = [ET.parse(path).getroot() for path in
                         (subject.parent / f'{label}-nondex').glob('clean_*/TEST-*.xml')]
        if (not any(int(report.get('tests', 0)) > int(report.get('skipped', 0)) for report in clean_reports)
                or any(int(report.get(key, 0)) for report in clean_reports for key in ('failures', 'errors'))):
            raise ValueError(f'{label} lacks passing clean-fork results')
        if label != 'stock' and not any(f['extensions'].get(entry, {}).get('alternates', 0) > 0 for f in forks):
            raise ValueError(f'{label} did not activate the alternate')


def execute(data, screening, assessment, receipt, args):
    """Run only a registered, applicable experiment after the model assessment."""
    proposal = assessment['experiment']
    key = data['project'], data['selector'], proposal['behavior']
    route = ROUTES.get(key)
    anchor = screening['anchor']
    if (route is None or data['revision'] != REVISIONS.get(data['project'])
            or anchor['file'] != route['source']
            or ('lines' in route and not route['lines'][0] <= anchor['line'] <= route['lines'][1])):
        return dict(status='execution_blocked',
                    manual_question='Which controlled NonDex fixture covers this exact selector, '
                                    'behavior, pinned revision and cited test?',
                    proposed_experiment=proposal)
    generate = args.generate_new_payloads and route['kind'] == 'registry'
    key_data = dict(assessment=assessment, generate=generate, java_home=str(args.java_home.resolve()))
    digest = hashlib.sha256(json.dumps(key_data, sort_keys=True).encode()).hexdigest()[:16]
    out = receipt / 'experiments' / digest
    out.mkdir(parents=True, exist_ok=True)
    result_file = out / 'result.json'
    if result_file.is_file():
        return json.loads(result_file.read_text())
    attempt = out / 'attempt'
    suffix = 0
    while attempt.exists():
        suffix += 1
        attempt = out / f'attempt-{suffix}'
    attempt.mkdir()
    dump(attempt / 'handoff.json', dict(project=data['project'], revision=data['revision'],
                                       selector=data['selector'], caller_anchor=anchor,
                                       assessment=assessment, route=route))
    result = {}
    try:
        if route['kind'] == 'stock':
            result = stock_yamlbeans(attempt, args.java_home, args.junit_jar)
            result = dict(status=result['status'], subject_receipt=str(attempt / 'subject-result.json'),
                          target_failure_forks=result.get('target_failure_forks'), reason=result.get('reason'))
        elif generate:
            pipeline = attempt / 'pipeline'
            env = dict(os.environ, PROJECT_JAVA_HOME=str(args.java_home.resolve()))
            row = run(attempt, 'extension-pipeline', [sys.executable, EXTENSION_PIPELINE,
                      '--target', data['selector'], '--entry-id', 'campaign-' + digest,
                      '--unattended', '--model-generation', '--batched', '--grounded-quotes',
                      '--assessment-max-output-tokens', '1600', '--subject-case', route['case'],
                      '--campaign-handoff', attempt / 'handoff.json',
                      '--java-home', args.java_home, '--endpoint', args.endpoint,
                      '--model', args.model, '--output', pipeline], env)
            path = pipeline / 'result.json'
            status = json.loads(path.read_text())['status'] if path.is_file() else 'execution_blocked'
            subject = pipeline / 'subject/result.json'
            result = dict(status=('completed_requires_attribution_review' if
                                  row['exit_code'] == 0 and subject.is_file()
                                  and status == 'unattended_candidate_exercised_requires_review'
                                  else 'execution_blocked'),
                          pipeline_status=status, pipeline_receipt=str(path) if path.is_file() else None,
                          subject_receipt=str(subject) if subject.is_file() else None, command=row)
        else:
            subject_dir = attempt / 'subject'
            env = dict(os.environ, PROJECT_JAVA_HOME=str(args.java_home.resolve()))
            row = run(attempt, 'subject-runner', [sys.executable, SUBJECT_RUNNER, '--case', route['case'],
                      '--candidate', 'hashtable-keys-reversal-v1', '--runs', '3', '--output', subject_dir], env)
            subject = subject_dir / 'result.json'
            status = json.loads(subject.read_text())['status'] if subject.is_file() else 'execution_blocked'
            result = dict(status=status if row['exit_code'] == 0 else 'execution_blocked',
                          subject_receipt=str(subject) if subject.is_file() else None, command=row)
        if result['status'] == 'completed_requires_attribution_review' and route['kind'] == 'registry':
            registry_controls(subject, 'campaign-' + digest if generate else 'hashtable-keys-reversal-v1')
    except (OSError, ValueError, KeyError, ET.ParseError, subprocess.SubprocessError) as error:
        result.update(status='execution_blocked', reason=str(error))
    if result['status'] == 'completed_requires_attribution_review':
        dump(result_file, result)
    else:
        result['manual_question'] = 'What dependency or control prevented the registered experiment from completing?'
    dump(attempt / 'execution-result.json', result)
    return result
