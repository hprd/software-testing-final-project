#!/usr/bin/env python3
"""Run stock NonDex once on each pinned subject and record flaky-test evidence.

For each project: extract the pinned commit, compile with a forked JDK 8 javac
(the subjects target Java 5-8; Maven, tests and stock NonDex 2.2.5-SNAPSHOT
run on JDK 11), run the plain test suite, then run the NonDex Maven goal
(one clean run plus seeded shuffled runs). A test counts as a stock NonDex
detection only if it passed in the plain run and in NonDex's own clean run,
and failed in at least one shuffled run. Build and tooling failures are
recorded as such, never as flaky tests.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import time
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT.parent / 'testing-tools'
MAVEN = TOOLS / 'apache-maven-3.9.9/bin/mvn'
JDK8 = TOOLS / 'temurin-jdk8'
NONDEX = 'edu.illinois:nondex-maven-plugin:2.2.5-SNAPSHOT:nondex'
SKIPS = ['-Drat.skip=true', '-Denforcer.skip=true', '-Dcheckstyle.skip=true', '-Dfindbugs.skip=true',
         '-Dspotbugs.skip=true', '-Djacoco.skip=true', '-Dmaven.javadoc.skip=true', '-Dgpg.skip=true',
         '-Danimal.sniffer.skip=true', '-Dlicense.skip=true', '-Dbnd.skip=true', '-Dpmd.skip=true',
         '-Dcobertura.skip=true', '-Dclirr.skip=true', '-Djapicmp.skip=true', '-Drevapi.skip=true',
         '-DfailIfNoTests=false', '-Dsurefire.failIfNoSpecifiedTests=false']
SETTINGS = '''<settings>
  <mirrors>
    <!-- Old subject POMs use http repositories; Maven 3.8+ blocks them by default. -->
    <mirror><id>maven-default-http-blocker</id><mirrorOf>none-blocked</mirrorOf>
      <url>http://0.0.0.0/</url></mirror>
  </mirrors>
</settings>
'''


def now():
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def mvn(work, log, args, env, timeout):
    started = time.time()
    with log.open('w') as stream:
        try:
            proc = subprocess.run([str(MAVEN), *args], cwd=work, env=env, stdout=stream,
                                  stderr=subprocess.STDOUT, timeout=timeout)
            code = proc.returncode
        except subprocess.TimeoutExpired:
            code = 'timeout'
    return dict(exit_code=code, log=log.name, seconds=round(time.time() - started))


def surefire_results(work, since):
    """Per-test outcome from surefire XML reports written after `since`."""
    outcome = {}
    for report in work.rglob('TEST-*.xml'):
        if '.nondex' in report.parts or report.stat().st_mtime < since:
            continue
        try:
            root = ET.parse(report).getroot()
        except ET.ParseError:
            continue
        for case in root.iter('testcase'):
            name = f'{case.get("classname")}#{case.get("name")}'
            if case.find('skipped') is not None:
                status = 'skipped'
            elif case.find('failure') is not None or case.find('error') is not None:
                status = 'failed'
            else:
                status = 'passed'
            if outcome.get(name) != 'failed':
                outcome[name] = status
    return outcome


def nondex_summary(text):
    """Parse every module's NonDex SUMMARY block."""
    clean_failures, seeds, shuffled = set(), [], set()
    for block in text.split('NonDex SUMMARY:')[1:]:
        block = block.split('Across all seeds:')[0]
        current = None
        for line in block.splitlines():
            seed = re.search(r'mvn nondex:nondex .*?-DnondexSeed=(-?\d+)', line)
            if seed:
                current = dict(seed=int(seed[1]), failed=[])
                seeds.append(current)
                continue
            if 'failed in the clean run' in line or 'without NonDex shuffling, the following' in line:
                current = 'clean'
                continue
            warn = re.match(r'\[WARNING\]\s+(\S+)$', line.strip())
            if warn and current == 'clean':
                clean_failures.add(warn[1])
            elif warn and isinstance(current, dict):
                current['failed'].append(warn[1])
                shuffled.add(warn[1])
            elif line.strip().endswith('*********') and isinstance(current, dict) and current['failed']:
                current = None
    return dict(clean_failures=sorted(clean_failures), seeds=seeds, shuffled_failures=sorted(shuffled),
                summaries=text.count('NonDex SUMMARY:'))


def log_runs(text):
    """Failures per NonDex execution, read from the console: the clean run, then each seed."""
    runs, current = [], None
    for line in text.splitlines():
        seed = re.match(r'^nondexSeed=(-?\d+)\s*$', line.strip())
        if seed:
            current = dict(seed=int(seed[1]), failed=set())
            runs.append(current)
            continue
        failure = re.match(r'^(?:\[ERROR\]\s+)?(\w+)\(([\w.$]+)\)\s+Time elapsed:.*<<< (FAILURE|ERROR)!',
                           line.strip())
        if failure and current is not None:
            current['failed'].add(f'{failure[2]}#{failure[1]}')
    return [dict(seed=r['seed'], failed=sorted(r['failed'])) for r in runs]


def normalize(test):
    """NonDex prints class#method or class.method; surefire XML gives class#method."""
    return test.replace('(', '#').rstrip(')') if '#' not in test else test


SUREFIRE_220 = ('<plugin><groupId>org.apache.maven.plugins</groupId>'
                '<artifactId>maven-surefire-plugin</artifactId><version>2.20</version></plugin>')


def insert_plugin(text, plugin):
    """Add a plugin declaration to the POM's build plugins (outside pluginManagement)."""
    build = re.search(r'<build>', text)
    if build:
        management = text.find('<pluginManagement>', build.end())
        plugins = text.find('<plugins>', build.end())
        end = text.find('</build>', build.end())
        if management != -1 and management < plugins < end:
            plugins = text.find('<plugins>', text.find('</pluginManagement>', management))
        if plugins != -1 and plugins < end:
            return text[:plugins + 9] + plugin + text[plugins + 9:]
        return text[:build.end()] + '<plugins>' + plugin + '</plugins>' + text[build.end():]
    return text.replace('</project>', '<build><plugins>' + plugin + '</plugins></build></project>')


def pin_surefire(pom):
    """Declare Surefire 2.20 in a disposable copy whose POM names no Surefire version.

    Maven 3.9 otherwise binds Surefire 3.x, which rejects JUnit < 4.12, and NonDex
    reuses the project's Surefire. Returns True if the POM was changed.
    """
    text = pom.read_text()
    if 'maven-surefire-plugin' in text:
        return False
    pom.write_text(insert_plugin(text, SUREFIRE_220))
    return True


def pin_legacy_plugins(pom):
    """Undo Maven 3.9 default-plugin upgrades that old POMs cannot build with.

    - maven-antrun-plugin without a version gets 3.x, which removed <tasks>: pin 1.8.
    - maven-plugin-plugin 3.x requires goalPrefix when the artifactId does not match
      the *-maven-plugin / maven-*-plugin pattern: declare it as the artifactId.
    Returns a list of the changes made (empty if none).
    """
    text, changes = pom.read_text(), []
    if '<tasks>' in text:
        pinned = re.sub(r'(<artifactId>maven-antrun-plugin</artifactId>)(?!\s*<version>)',
                        r'\1<version>1.8</version>', text)
        if pinned != text:
            text = pinned
            changes.append('maven-antrun-plugin 1.8')
    packaging = re.search(r'<packaging>\s*maven-plugin\s*</packaging>', text)
    if packaging and 'maven-plugin-plugin' not in text:
        body = re.sub(r'<parent>.*?</parent>', '', text, flags=re.S)
        artifact = re.search(r'<artifactId>([^<]+)</artifactId>', body)[1].strip()
        if not re.fullmatch(r'(.+-maven-plugin|maven-.+-plugin)', artifact):
            text = insert_plugin(text, '<plugin><groupId>org.apache.maven.plugins</groupId>'
                                 '<artifactId>maven-plugin-plugin</artifactId><version>3.13.1</version>'
                                 f'<configuration><goalPrefix>{artifact}</goalPrefix></configuration></plugin>')
            changes.append(f'maven-plugin-plugin goalPrefix={artifact}')
    if changes:
        pom.write_text(text)
    return changes


def run_project(row, args):
    ident = row['id']
    out = args.output / ident
    if (out / 'result.json').is_file() and json.loads((out / 'result.json').read_text())['status'] != 'in_progress':
        return json.loads((out / 'result.json').read_text())
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    work = out / 'src'
    work.mkdir()
    source = ROOT / 'search/sources/campaign' / ident
    git = ['git', '-c', f'safe.directory={source}', '-C', str(source)]
    archive = subprocess.run([*git, 'archive', row['commit']], stdout=subprocess.PIPE, check=True).stdout
    subprocess.run(['tar', '-x', '-C', str(work)], input=archive, check=True)
    env = dict(os.environ, JAVA_HOME=str(args.java_home), PATH=f'{args.java_home}/bin:{os.environ["PATH"]}',
               MAVEN_OPTS='-Xmx2g')
    common = ['-B', '-s', str(args.output / 'settings.xml'), f'-Dmaven.repo.local={args.repo}',
              '-Daether.syncContext.named.factory=file-lock', '-Daether.syncContext.named.nameMapper=file-gav',
              *SKIPS]
    javac8 = ['-Dmaven.compiler.fork=true', f'-Dmaven.compiler.executable={JDK8}/bin/javac']
    result = dict(project=ident, repository=row['repository'], commit=row['commit'], started=now(),
                  status='in_progress', stages={})
    save = lambda: (out / 'result.json').write_text(json.dumps(result, indent=2) + '\n')
    save()
    stages = result['stages']

    # Compile with JDK 8 javac; fall back to JDK 11 javac at source/target 8.
    stages['compile'] = mvn(work, out / 'compile.log', [*common, *javac8, '-DskipTests', 'test-compile'],
                            env, 3600)
    compile_flags = javac8
    if stages['compile']['exit_code'] != 0:
        # Old POMs broken by Maven 3.9's newer default plugins: pin them in the copy and retry.
        legacy = {str(pom.relative_to(work)): c for pom in sorted(work.rglob('pom.xml'))
                  if (c := pin_legacy_plugins(pom))}
        if legacy:
            result.setdefault('pom_changes', []).extend(f'{k}: {", ".join(v)}' for k, v in legacy.items())
            stages['compile-legacy-plugins'] = mvn(work, out / 'compile-legacy-plugins.log',
                                                   [*common, *javac8, '-DskipTests', 'test-compile'], env, 3600)
            stages['compile']['exit_code'] = stages['compile-legacy-plugins']['exit_code']
    if stages['compile']['exit_code'] != 0:
        compile_flags = ['-Dmaven.compiler.source=8', '-Dmaven.compiler.target=8']
        stages['compile-jdk11'] = mvn(work, out / 'compile-jdk11.log',
                                      [*common, *compile_flags, '-DskipTests', 'test-compile'], env, 3600)
        if stages['compile-jdk11']['exit_code'] != 0:
            result.update(status='build_failed', finished=now())
            save()
            return result
    result['compiler'] = 'jdk8-javac' if compile_flags is javac8 else 'jdk11-javac-release8'

    # Plain suite; failures are recorded, not fatal.
    since = time.time()
    stages['baseline'] = mvn(work, out / 'baseline.log',
                             [*common, *compile_flags, '-Dmaven.test.failure.ignore=true', 'test'],
                             env, args.test_timeout)
    baseline = surefire_results(work, since)
    if not baseline and 'is not supported anymore' in (out / 'baseline.log').read_text(errors='replace'):
        # Old JUnit: pin Surefire 2.20 (NonDex's own default) in every module POM lacking one.
        result.setdefault('pom_changes', []).extend(
            f'{pom.relative_to(work)}: maven-surefire-plugin 2.20' for pom in sorted(work.rglob('pom.xml'))
            if pin_surefire(pom))
        since = time.time()
        stages['baseline-surefire-2.20'] = mvn(
            work, out / 'baseline-surefire-2.20.log',
            [*common, *compile_flags, '-Dmaven.test.failure.ignore=true', 'test'], env, args.test_timeout)
        baseline = surefire_results(work, since)
    result['baseline'] = dict(tests=len(baseline),
                              passed=sum(v == 'passed' for v in baseline.values()),
                              failed=sorted(k for k, v in baseline.items() if v == 'failed'))
    if not baseline:
        result.update(status='no_test_results', finished=now())
        save()
        return result

    # Stock NonDex: one clean run plus args.runs seeded shuffled runs.
    stages['nondex'] = mvn(work, out / 'nondex.log',
                           [*common, *compile_flags,
                            '-DnondexMode=FULL', f'-DnondexRuns={args.runs}', f'-DnondexSeed={args.seed}',
                            '-fae', NONDEX], env, args.nondex_timeout)
    text = (out / 'nondex.log').read_text(errors='replace')
    summary = nondex_summary(text)
    runs = log_runs(text)
    summary['log_runs'] = runs
    # Per module NonDex runs clean first, then each seed; the clean run carries the starting
    # seed, so a starting-seed segment that does not directly follow a clean run is a clean run.
    clean_log, shuffled_log, previous = set(), set(), None
    for run in runs:
        is_clean = run['seed'] == args.seed and previous != 'clean'
        (clean_log if is_clean else shuffled_log).update(run['failed'])
        previous = 'clean' if is_clean else run['seed']
    summary['shuffled_failures'] = sorted(set(summary['shuffled_failures']) | shuffled_log)
    summary['clean_failures'] = sorted(set(summary['clean_failures']) | clean_log)
    result['nondex'] = summary
    plain_failed = set(result['baseline']['failed']) | {normalize(t) for t in summary['clean_failures']}
    passing = {k for k, v in baseline.items() if v == 'passed'}
    flaky = sorted(t for t in {normalize(x) for x in summary['shuffled_failures']} if t not in plain_failed)
    result['stock_nondex_flaky'] = flaky
    # Names NonDex reports that the plain surefire reports do not contain need a manual look.
    result['unmatched_names'] = sorted(t for t in flaky if t not in passing)
    result['excluded_failures'] = sorted({normalize(x) for x in summary['shuffled_failures']} - set(flaky))
    if summary['summaries'] == 0:
        status = 'nondex_failed'
    elif stages['nondex']['exit_code'] not in (0, 1):
        status = 'nondex_partial'
    else:
        status = 'completed'
    result.update(status=status, finished=now())
    save()
    return result


def render(args, results):
    lines = ['# Stock NonDex across the 24 pinned subjects', '',
             f'Generated {now()} by `search/run_stock_nondex.py` (stock NonDex 2.2.5-SNAPSHOT, '
             f'FULL mode, {args.runs} shuffled runs from seed {args.seed}, JDK 11 runtime).', '',
             'A flaky test here passed in the plain run and in NonDex\'s clean run, then failed in at '
             'least one shuffled run. Build or tooling failures are not flaky tests.', '',
             '| Project | Status | Compiler | Tests (plain pass) | Plain failures | Stock NonDex flaky tests |',
             '| --- | --- | --- | ---: | ---: | --- |']
    for r in results:
        b = r.get('baseline', {})
        flaky = r.get('stock_nondex_flaky')
        flaky_text = 'n/a' if flaky is None else (f'**{len(flaky)}**: ' + ', '.join(f'`{t}`' for t in flaky[:6])
                                                  + (' …' if len(flaky) > 6 else '') if flaky else '0')
        lines.append(f'| {r["project"]} | {r["status"]} | {r.get("compiler", "-")} | '
                     f'{b.get("tests", "-")} ({b.get("passed", "-")}) | {len(b.get("failed", [])) if b else "-"} | '
                     f'{flaky_text} |')
    total = sum(len(r.get('stock_nondex_flaky') or []) for r in results)
    lines += ['', f'Total stock NonDex flaky tests: **{total}** across '
              f'{sum(r["status"] == "completed" for r in results)} completed projects.', '']
    (args.output / 'SUMMARY.md').write_text('\n'.join(lines))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path,
                        default=ROOT / 'Agent/results/stock-nondex-20261209')
    parser.add_argument('--projects', nargs='*', help='Subject ids; default all 24')
    parser.add_argument('--java-home', type=Path, required=True, help='JDK 11 for Maven, tests and NonDex')
    parser.add_argument('--repo', type=Path,
                        default=ROOT / 'Agent/results/exhaustive-api-inventory-20261201/online-maven-cache')
    parser.add_argument('--jobs', type=int, default=4)
    parser.add_argument('--runs', type=int, default=3)
    parser.add_argument('--seed', type=int, default=933178)
    parser.add_argument('--test-timeout', type=int, default=3 * 3600)
    parser.add_argument('--nondex-timeout', type=int, default=8 * 3600)
    args = parser.parse_args()
    args.output = args.output.resolve()
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / 'settings.xml').write_text(SETTINGS)
    # Stock NonDex artifacts live in the project's tool repository.
    for name in ('nondex', 'nondex-annotations', 'nondex-common', 'nondex-instrumentation', 'nondex-maven-plugin'):
        source = TOOLS / 'maven-repository/edu/illinois' / name / '2.2.5-SNAPSHOT'
        target = args.repo / 'edu/illinois' / name / '2.2.5-SNAPSHOT'
        if source.is_dir() and not target.is_dir():
            shutil.copytree(source, target)
    with (ROOT / 'search/Evaluation-subjects.csv').open() as stream:
        rows = [row for row in csv.DictReader(stream) if not args.projects or row['id'] in args.projects]
    results = {}

    def work(row):
        try:
            results[row['id']] = run_project(row, args)
        except Exception as error:  # Keep the other projects going.
            results[row['id']] = dict(project=row['id'], status='driver_error', error=str(error))
            (args.output / row['id']).mkdir(parents=True, exist_ok=True)
            (args.output / row['id'] / 'result.json').write_text(json.dumps(results[row['id']], indent=2))
        print(row['id'], results[row['id']]['status'],
              len(results[row['id']].get('stock_nondex_flaky') or []), flush=True)
        render(args, [results[r['id']] for r in rows if r['id'] in results])

    with ThreadPoolExecutor(args.jobs) as pool:
        list(pool.map(work, rows))
    render(args, [results[r['id']] for r in rows])


if __name__ == '__main__':
    main()
