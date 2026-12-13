#!/usr/bin/env python3
"""Run unchanged subject tests through the registry-enabled NonDex Maven plugin.

Per case, from a fresh `git archive` of the pinned subject:

1. ``baseline``: plain ``mvn test`` for the selected test.
2. ``stock``: the NonDex fork with no registry (stock perturbations only).
3. ``registry-isolated``: the fork with one registry candidate and ``nondexFilter``
   matching only the extension's API frame, so only the new dimension explores.
4. ``registry-combined``: the same candidate with stock perturbations active.
5. ``recheck``: plain ``mvn test`` again.

Each NonDex execution's seed, invocation counters, per-extension counters and
fresh Surefire XML are recorded. No model calls; NonDex chooses its default seed
sequence (no ``nondexSeed`` user property, see NONDEX-TEST-RESULTS.md).
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tarfile
import time
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'Agent'))
from nondex_registry import nondex_identity  # noqa: E402
from project_paths import JAVA_HOME, MAVEN, MAVEN_REPO as REPO  # noqa: E402
REGISTRY = ROOT / 'Agent/contracts/extensions/REGISTRY.json'
PLUGIN = 'edu.illinois:nondex-maven-plugin:2.2.5-registry-SNAPSHOT:nondex'
CASES = {
    'vraptor-hashtable-keys': dict(
        subject='search/sources/campaign/P10', revision='443cf0ed1debd4fefe8b3279b814cf8db38df550',
        module='vraptor-core', test='VRaptorRequestTest', candidate='hashtable-keys-reversal-v1',
        java8_build_compatibility=True,
        filter='java.base/java.util.Hashtable.keys.*'),
    'jackson-collector-list': dict(
        subject='search/sources/campaign/S03', revision='a6f49caedcb398efe14c06c4e9abf6e672c412f5',
        test='GeneratorFiltering890Test', candidate='collectors-tolist-mutability-v1',
        filter='java.base/java.util.stream.Collectors.toList.*'),
    'collections-hashtable-keys': dict(
        subject='search/sources/campaign/S01', revision='cab58b3a8093a2f6b84f12783a3fb358747310f7',
        test='CollectionUtilsTest#addAllForEnumeration,EnumerationUtilsTest',
        candidate='hashtable-keys-reversal-v1',
        filter='java.base/java.util.Hashtable.keys.*'),
    'lang-iso-countries': dict(
        subject='search/sources/commons-lang', revision='d58c7ed8d4d3283ee5fbd01a866ce9a10ecf80a8',
        test='LocaleUtilsTest#testToLocaleGetIso3Country', candidate='locale-iso-countries-order-v1',
        filter='java.base/java.util.Locale.getISOCountries.*'),
    'lang-timezone-ids': dict(
        subject='search/sources/commons-lang', revision='d58c7ed8d4d3283ee5fbd01a866ce9a10ecf80a8',
        test='FastDatePrinterTimeZonesTest', candidate='timezone-available-ids-order-v1',
        filter='java.base/java.util.TimeZone.getAvailableIDs.*'),
    'lang2016-available-locales': dict(
        subject='search/sources/campaign/P07', revision='fad946a1d79486c5118a596e8ac67ef7d5189070',
        test='LocaleUtilsTest#testAvailableLocaleList', candidate='locale-available-order-v1',
        filter='java.base/java.util.Locale.getAvailableLocales.*',
        maven_args=['-Danimal.sniffer.skip=true', '-Dmaven.compiler.source=8', '-Dmaven.compiler.target=8']),
    'io-collector-list': dict(subject='search/sources/commons-io', revision='0c640aef74c65292ef313596f58c48b1b121e1e7',
                              test='PathUtilsContentEqualsTest', candidate='collectors-tolist-mutability-v1',
                              filter='java.base/java.util.stream.Collectors.toList.*'),
    'lang-class': dict(subject='search/sources/commons-lang', revision='d58c7ed8d4d3283ee5fbd01a866ce9a10ecf80a8',
                       test='MethodUtilsTest', candidate='class-declared-methods-reversal-commons-lang-v1',
                       filter='java.base/java.lang.Class.getDeclaredMethods.*'),
    'lang-hashtable': dict(subject='search/sources/commons-lang', revision='d58c7ed8d4d3283ee5fbd01a866ce9a10ecf80a8',
                           test='StreamsTest#testOfEnumeration', candidate='hashtable-keys-reversal-v1',
                           filter='java.base/java.util.Hashtable.keys.*'),
    'io-files': dict(subject='search/sources/commons-io', revision='0c640aef74c65292ef313596f58c48b1b121e1e7',
                     test='IOBinaryOperatorStreamTest#testReduce', candidate='files-list-first-pair-swap-v1',
                     filter='java.base/java.nio.file.Files.list.*'),
}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write(path, value):
    Path(path).write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')


def mvn(out, label, cwd, args, timeout):
    env = os.environ.copy()
    for key in ('JDK_JAVA_OPTIONS', 'JAVA_TOOL_OPTIONS', '_JAVA_OPTIONS', 'MAVEN_OPTS', 'MAVEN_ARGS'):
        env.pop(key, None)
    env['JAVA_HOME'] = str(JAVA_HOME)
    env['PATH'] = str(JAVA_HOME / 'bin') + os.pathsep + env['PATH']
    argv = [str(MAVEN), '-o', '-B', '-Dmaven.repo.local=' + str(REPO), '-Drat.skip=true',
            '-Dsurefire.rerunFailingTestsCount=0', *args]
    log = out / (label + '.log')
    start = time.time()
    with log.open('w') as stream:
        proc = subprocess.run(argv, cwd=cwd, env=env, stdout=stream, stderr=subprocess.STDOUT, timeout=timeout)
    return dict(argv=argv, cwd=str(cwd), exit_code=proc.returncode, seconds=round(time.time() - start, 2),
                log=log.name, log_sha256=sha(log))


def surefire(directory):
    totals = dict(tests=0, failures=0, errors=0, skipped=0)
    failures = []
    for xml in sorted(Path(directory).glob('TEST-*.xml')):
        root = ET.parse(xml).getroot()
        for key in totals:
            totals[key] += int(root.get(key, 0))
        for case in root.iter('testcase'):
            for kind in ('failure', 'error'):
                node = case.find(kind)
                if node is not None:
                    failures.append(dict(test=case.get('classname') + '#' + case.get('name'), kind=kind,
                                         message=(node.get('message') or '')[:500]))
    return totals, failures


def executions(nondex_dir):
    rows = []
    for config in sorted(Path(nondex_dir).glob('*/config')):
        folder = config.parent
        text = config.read_text()
        row = dict(execution_id=folder.name, seed=None, filter=None)
        match = re.search(r'nondexSeed=(\d+)', text)
        if match:
            row['seed'] = int(match[1])
        match = re.search(r'nondexFilter=(\S+)', text)
        if match:
            row['filter'] = match[1]
        inv = folder / 'invocations'
        if inv.exists():
            row['invocations'] = dict(re.findall(r'(COUNT|SHUFFLES):(\d+)', inv.read_text()))
        ext = folder / 'extensions'
        row['extensions'] = {}
        if ext.exists():
            for line in ext.read_text().splitlines():
                parts = line.split()
                counters = row['extensions'].setdefault(parts[0], {})
                for item in parts[1:]:
                    key, value = item.split('=')
                    counters[key] = counters.get(key, 0) + int(value)
        row['surefire'], row['failures'] = surefire(folder)
        rows.append(row)
    return rows


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--case', choices=sorted(CASES), required=True)
    p.add_argument('--runs', type=int, default=10)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--timeout', type=int, default=3600)
    p.add_argument('--registry', type=Path, default=REGISTRY, help='Registry file (default: the project REGISTRY.json)')
    p.add_argument('--candidate', help="Override the case's registry candidate, e.g. a generated entry for the same target")
    a = p.parse_args()
    case = dict(CASES[a.case])
    if a.candidate:
        case['candidate'] = a.candidate
    registry_file = a.registry.resolve()
    out = a.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    source = ROOT / case['subject']
    git = ['git', '-c', f'safe.directory={source}', '-C', str(source)]
    if subprocess.check_output([*git, 'rev-parse', 'HEAD'], text=True).strip() != case['revision']:
        raise SystemExit('Subject checkout is not at the pinned revision')
    result = dict(case=a.case, **case, runs=a.runs, status='in_progress', model_requests=0,
                  registry=dict(path=str(registry_file), sha256=sha(registry_file)),
                  nondex=nondex_identity(),
                  plugin=PLUGIN, java_home=str(JAVA_HOME), stages={})
    write(out / 'result.json', result)
    archive = out / 'subject.tar'
    with archive.open('wb') as stream:
        subprocess.run([*git, 'archive', '--format=tar', case['revision']], stdout=stream, check=True)
    result['subject_archive_sha256'] = sha(archive)
    subject = out / 'subject'
    with tarfile.open(archive) as tar:
        tar.extractall(subject)
    if case.get('java8_build_compatibility'):
        pom = subject / 'pom.xml'
        original = pom.read_text()
        before = sha(pom)
        updated = original.replace('<source>1.5</source>', '<source>1.8</source>').replace(
            '<target>1.5</target>', '<target>1.8</target><testExcludes>'
            '<testExclude>**/ArrayAccessorTest.java</testExclude></testExcludes>')
        if updated == original:
            raise ValueError('Expected legacy compiler configuration was absent')
        pom.write_text(updated)
        result['build_compatibility'] = dict(
            pom=str(pom), original_sha256=before, updated_sha256=sha(pom),
            reason='Java 8 source/target on JDK 11; exclude unrelated ambiguous JMock test compilation',
            excluded_test_source='**/ArrayAccessorTest.java')
    subject = subject / case.get('module', '.')
    test = '-Dtest=' + case['test']
    nondex_args = ['-DnondexRuns=' + str(a.runs), '-DnondexRunsWithoutShuffling=1', '-DnondexLogging=INFO']
    registry_args = ['-DnondexRegistry=' + str(registry_file), '-DnondexRegistryCandidates=' + case['candidate']]
    stages = [('baseline', [test, 'test']),
              ('stock', [test, *nondex_args, PLUGIN]),
              ('registry-isolated', [test, *nondex_args, *registry_args, '-DnondexFilter=' + case['filter'], PLUGIN]),
              ('registry-combined', [test, *nondex_args, *registry_args, PLUGIN]),
              ('recheck', [test, 'test'])]
    try:
        for label, args in stages:
            for stale in (subject / '.nondex', subject / 'target/surefire-reports'):
                if stale.exists():
                    shutil.rmtree(stale)
            row = mvn(out, label, subject, [*case.get('maven_args', []), *args], a.timeout)
            if label in ('baseline', 'recheck'):
                row['surefire'], row['failures'] = surefire(subject / 'target/surefire-reports')
            else:
                row['executions'] = executions(subject / '.nondex')
                registry_dirs = sorted((subject / '.nondex/registry').glob('*/manifest.json'))
                row['composed'] = [json.loads(m.read_text()) for m in registry_dirs]
                shutil.copytree(subject / '.nondex', out / (label + '-nondex'),
                                ignore=shutil.ignore_patterns('*.jar'))
            result['stages'][label] = row
            write(out / 'result.json', result)
        result['status'] = 'completed_requires_attribution_review'
    except Exception as error:
        result.update(status='failed', error=repr(error))
        raise
    finally:
        write(out / 'result.json', result)
    print(json.dumps(summary(result), indent=1))


def summary(result):
    rows = {}
    for label, stage in result['stages'].items():
        if 'executions' in stage:
            rows[label] = dict(exit=stage['exit_code'], executions=[
                dict(seed=e['seed'], failures=e['surefire']['failures'] + e['surefire']['errors'],
                     extension={k: (v.get('alternates'), v.get('eligible')) for k, v in e['extensions'].items()})
                for e in stage['executions']])
        else:
            rows[label] = dict(exit=stage['exit_code'], surefire=stage.get('surefire'))
    return dict(case=result['case'], status=result['status'], stages=rows)


if __name__ == '__main__':
    main()
