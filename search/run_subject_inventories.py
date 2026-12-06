#!/usr/bin/env python3
"""Scan selected pinned subjects, retaining build and compiler failures."""
import argparse
import csv
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'Agent'))
from project_paths import JAVA_HOME, MAVEN, MAVEN_REPO


def run_subject(row, sources, output, timeout):
    ident = row['id']
    source = (sources / ident).resolve()
    result = output / ident
    if (result / 'summary.json').is_file():
        return 'inventory_already_recorded'
    env = dict(os.environ, GIT_OPTIONAL_LOCKS='0')
    git = ['git', '-c', f'safe.directory={source}', '-C', str(source)]
    with (output / f'{ident}.log').open('a') as log:
        if not source.is_dir():
            log.write('Checkout is unavailable.\n')
            return 'checkout_unavailable'
        revision = subprocess.run([*git, 'rev-parse', 'HEAD'], env=env, capture_output=True, text=True)
        if revision.returncode or revision.stdout.strip() != row['commit']:
            log.write(f'Checkout revision mismatch: {revision.stdout}{revision.stderr}\n')
            return 'revision_mismatch'
        modules = sorted({str(p.parent.relative_to(source)) for p in source.rglob('pom.xml')})
        module_args = [arg for module in modules for arg in ('--module-root', module)]
        baseline = [str(MAVEN), '-o', '-B', f'-Dmaven.repo.local={MAVEN_REPO}',
                    '-Drat.skip=true', '-DskipTests', 'test-compile']
        if not (source / 'pom.xml').is_file():
            baseline = ['/bin/false']
            log.write('Root Maven POM unavailable. Inventory will use source-only attribution.\n')
        cmd = [sys.executable, str(ROOT / 'Agent/run.py'), str(source), '--tracked-java', *module_args,
               '--java-home', str(JAVA_HOME), '--maven-repo', str(MAVEN_REPO), '--output', str(result),
               '--baseline', *baseline]
        # Add the selected checkout to inherited Git command configuration.
        index = int(env.get('GIT_CONFIG_COUNT', '0'))
        env.update({f'GIT_CONFIG_KEY_{index}': 'safe.directory',
                    f'GIT_CONFIG_VALUE_{index}': str(source), 'GIT_CONFIG_COUNT': str(index + 1)})
        try:
            scanned = subprocess.run(cmd, stdout=log, stderr=log, env=env, timeout=timeout)
        except subprocess.TimeoutExpired:
            log.write(f'Inventory timed out after {timeout} seconds.\n')
            return 'inventory_timeout'
        return 'inventory_recorded' if not scanned.returncode else 'inventory_incomplete'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', type=Path, default=ROOT / 'search/Evaluation-subjects.csv')
    parser.add_argument('--sources', type=Path, default=ROOT / 'search/sources/campaign')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--id', action='append', help='Limit this invocation to specified subject IDs.')
    parser.add_argument('--timeout', type=int, default=2400)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    with args.manifest.open(newline='') as stream:
        for row in csv.DictReader(stream):
            if not args.id or row['id'] in args.id:
                print(row['id'], run_subject(row, args.sources, args.output, args.timeout), flush=True)


if __name__ == '__main__':
    main()
