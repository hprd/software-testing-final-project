#!/usr/bin/env python3
"""Controlled comparison for campaign queue entry P03-bfffd31459.

Joda-Time TestLocalDateTime_Basics (pinned 0700250) asserts the exact string
"Mon Apr 02 01:00:00 GMT+02:00 2007" from java.util.Date.toString(). The
registry candidate date-tostring-offset-format-v1 may write the same zone as
GMT+0200. Stages: payload controls, plain baseline, disabled NonDex, stock
NonDex, candidate isolated, candidate combined (three seeds each), plain recheck.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT / 'Agent')]
from nondex_registry import RUNTIME  # noqa: E402

REVISION = '0700250167244fa2883162d44dedb64aa75b4c6f'
SUBJECT = ROOT / 'search/sources/campaign/P03'
TEST_SOURCE = 'src/test/java/org/joda/time/TestLocalDateTime_Basics.java'
TEST_CLASS = 'org.joda.time.TestLocalDateTime_Basics'
TARGET_TEST = 'testToDate_springDST'
JUNIT = ROOT / 'Agent/results/exhaustive-api-inventory-20261201/online-maven-cache/junit/junit/3.8.2/junit-3.8.2.jar'
REGISTRY = ROOT / 'Agent/contracts/extensions/REGISTRY.json'
ENTRY = 'date-tostring-offset-format-v1'
SEEDS = (933178, 974622, 1016066)
ISOLATE = r'.*java\.util\.Date\.toString.*'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def run(out, label, argv, timeout=900):
    log = out / f'{label}.log'
    with log.open('w') as stream:
        proc = subprocess.run(list(map(str, argv)), stdout=stream, stderr=subprocess.STDOUT,
                              cwd=out, timeout=timeout)
    return dict(command=list(map(str, argv)), exit_code=proc.returncode, log=log.name, sha256=sha(log))


def junit_outcome(text):
    ok = re.search(r'^OK \((\d+) tests?\)', text, re.M)
    if ok:
        return dict(tests=int(ok[1]), failures=0, errors=0, failed=[])
    counts = re.search(r'Tests run: (\d+),\s+Failures: (\d+),\s+Errors: (\d+)', text)
    failed = re.findall(r'^\d+\) (\w+)\(' + re.escape(TEST_CLASS) + r'\)', text, re.M)
    if not counts:
        return dict(tests=0, failures=0, errors=0, failed=failed, unparsed=True)
    return dict(tests=int(counts[1]), failures=int(counts[2]), errors=int(counts[3]), failed=failed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--java-home', type=Path, required=True)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    home = args.java_home.resolve()
    java, javac = home / 'bin/java', home / 'bin/javac'
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    out = (args.output or HERE / 'runs' / stamp).resolve()
    out.mkdir(parents=True)
    result = dict(status='in_progress', queue_entry='P03-bfffd31459', revision=REVISION,
                  test=f'{TEST_CLASS}#{TARGET_TEST}', entry=ENTRY, seeds=SEEDS, java_home=str(home),
                  junit_sha256=sha(JUNIT), registry_sha256=sha(REGISTRY), stages={})
    stages = result['stages']

    def save():
        (out / 'result.json').write_text(json.dumps(result, indent=2) + '\n')

    try:
        # 1. Compose stock instrumentation plus the disabled candidate with the fork's composer.
        compose = out / 'compose'
        row = run(out, 'compose', [sys.executable, ROOT / 'Agent/nondex_registry.py', 'compose',
                                   '--registry', REGISTRY, '--candidate', ENTRY,
                                   '--java-home', home, '--output', compose])
        stages['compose'] = row
        record = json.loads((compose / 'result.json').read_text())
        if row['exit_code'] or record['status'] != 'composed_requires_validation':
            raise RuntimeError('Composition failed')
        stock_jar, composed_jar = Path(record['stock']['path']), Path(record['artifact']['path'])
        result.update(stock_sha256=sha(stock_jar), composed_sha256=sha(composed_jar),
                      runtime_sha256=sha(RUNTIME))
        payload = REGISTRY.parent / 'payloads' / f'{ENTRY}.jar'

        # 2. Direct payload controls on a java.base patched with only the payload.
        controls = out / 'controls-classes'
        controls.mkdir()
        stages['controls-compile'] = run(out, 'controls-compile', [javac, '-d', controls,
                                         HERE / 'controls/DateFormatControls.java'])
        stages['controls'] = run(out, 'controls', [java, '--patch-module', f'java.base={payload}',
                                 '-cp', controls, 'DateFormatControls'])
        if stages['controls']['exit_code'] or stages['controls-compile']['exit_code']:
            raise RuntimeError('Payload controls failed')

        # 3. Compile the pinned test against the pinned build.
        git = ['git', '-c', f'safe.directory={SUBJECT}', '-C', SUBJECT]
        if subprocess.check_output([*git, 'rev-parse', 'HEAD'], text=True).strip() != REVISION:
            raise RuntimeError('Subject checkout is not at the pinned revision')
        source = out / 'test-src' / TEST_SOURCE
        source.parent.mkdir(parents=True)
        source.write_bytes(subprocess.check_output([*git, 'show', f'{REVISION}:{TEST_SOURCE}']))
        main_classes, test_classes = SUBJECT / 'target/classes', SUBJECT / 'target/test-classes'
        fresh = out / 'test-classes'
        fresh.mkdir()
        stages['test-compile'] = run(out, 'test-compile', [
            javac, '--release', '8', '-nowarn', '-cp',
            os.pathsep.join(map(str, [main_classes, test_classes, JUNIT])), '-d', fresh, source])
        if stages['test-compile']['exit_code']:
            raise RuntimeError('Test compilation failed')
        result['test_class_sha256'] = sha(fresh / 'org/joda/time/TestLocalDateTime_Basics.class')
        classpath = os.pathsep.join(map(str, [fresh, main_classes, test_classes, JUNIT]))

        def subject(label, jar=None, seed=None, nondex_filter=None):
            flags = []
            if jar is not None:
                flags = ['--patch-module', f'java.base={jar}{os.pathsep}{RUNTIME}',
                         '--add-exports', 'java.base/edu.illinois.nondex.common=ALL-UNNAMED',
                         '--add-exports', 'java.base/edu.illinois.nondex.shuffling=ALL-UNNAMED',
                         '-DnondexMode=FULL', f'-DnondexSeed={seed}', f'-DnondexDir={out / "nondex"}',
                         f'-DnondexExecid={label}', '-DnondexLogging=OFF']
                if nondex_filter:
                    flags.append(f'-DnondexFilter={nondex_filter}')
            row = run(out, label, [java, *flags, '-cp', classpath, 'junit.textui.TestRunner', TEST_CLASS])
            row.update(junit_outcome((out / row['log']).read_text()))
            row['target_failure'] = TARGET_TEST in row['failed']
            if jar is not None:
                counters = out / 'nondex' / label
                invocations = counters / 'invocations'
                text = invocations.read_text() if invocations.is_file() else ''
                match = re.search(r'SHUFFLES:(\d+)', text)
                row['shuffles'] = int(match[1]) if match else None
                extensions = counters / 'extensions'
                row['extensions'] = extensions.read_text().strip() if extensions.is_file() else None
            stages[label] = row
            save()
            print(label, {k: row.get(k) for k in ('tests', 'failures', 'errors', 'failed', 'shuffles')},
                  flush=True)
            return row

        subject('baseline')
        subject('disabled', stock_jar, SEEDS[0], '(?!)')
        for seed in SEEDS:
            subject(f'stock-{seed}', stock_jar, seed)
        for seed in SEEDS:
            subject(f'isolated-{seed}', composed_jar, seed, ISOLATE)
        for seed in SEEDS:
            subject(f'combined-{seed}', composed_jar, seed)
        subject('recheck')

        plain = [stages['baseline'], stages['recheck']]
        if any(r['exit_code'] or r['failures'] or r['errors'] or not r['tests'] for r in plain):
            raise RuntimeError('A plain control did not pass')
        if stages['disabled']['shuffles'] not in (0, None) or stages['disabled']['failures']:
            raise RuntimeError('The disabled control shuffled or failed')
        summary = {}
        for group in ('stock', 'isolated', 'combined'):
            rows = [stages[f'{group}-{seed}'] for seed in SEEDS]
            summary[group] = dict(
                target_failures=sum(r['target_failure'] for r in rows),
                other_failures=sorted({t for r in rows for t in r['failed'] if t != TARGET_TEST}),
                runs=len(rows))
        result.update(status='completed_requires_attribution_review', summary=summary)
    except Exception as error:  # Record the stage that stopped the run.
        result.update(status='execution_blocked', reason=f'{type(error).__name__}: {error}')
    save()
    print(json.dumps(dict(status=result['status'], output=str(out), summary=result.get('summary'),
                          reason=result.get('reason')), indent=2))


if __name__ == '__main__':
    main()
