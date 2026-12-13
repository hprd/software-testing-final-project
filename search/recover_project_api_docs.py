#!/usr/bin/env python3
"""Recover project-owned API Javadoc from the pinned cohort source trees."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'Agent'))
from resolve_contracts import signature_parts, passage


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--java-home', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    build = args.output / 'classes'
    build.mkdir()
    subprocess.run([str(args.java_home / 'bin/javac'), '-d', str(build),
                    str(ROOT / 'Agent/src/Docs.java')], check=True)
    census = ROOT / 'Agent/results/exhaustive-api-inventory-20261201'
    with (ROOT / 'search/Evaluation-subjects.csv').open() as stream:
        subjects = list(csv.DictReader(stream))
    with (args.output / 'resolved.jsonl').open('w') as output, (args.output / 'coverage.csv').open('w') as coverage:
        writer = csv.writer(coverage)
        writer.writerow(['project', 'selector', 'status', 'source', 'sha256'])
        for subject in subjects:
            ident = subject['id']
            source = ROOT / 'search/sources/campaign' / ident
            revision = subprocess.check_output(
                ['git', '-c', f'safe.directory={source}', '-C', str(source), 'rev-parse', 'HEAD'],
                text=True).strip()
            if revision != subject['commit']:
                raise ValueError(f'Revision mismatch for {ident}')
            tracked = subprocess.check_output(
                ['git', '-c', f'safe.directory={source}', '-C', str(source), 'ls-files', '*.java'],
                text=True).splitlines()
            with (census / f'test-api-lookups/{ident}.csv').open() as stream:
                selectors = [row['selector'] for row in csv.DictReader(stream)]
            owners = {s[:s.index('(')].rsplit('.', 1)[0] for s in selectors}
            paths = {}
            for owner in owners:
                candidates = [source / name for name in tracked
                              if name.endswith('/' + owner.replace('.', '/') + '.java')]
                if len(candidates) == 1:
                    paths[owner] = candidates[0]
            manifest = args.output / f'{ident}.manifest'
            manifest.write_text(''.join(f'{owner}\t{path}\n' for owner, path in sorted(paths.items())))
            run = subprocess.run([str(args.java_home / 'bin/java'), '-cp', str(build),
                                  'Docs', str(manifest)], capture_output=True, text=True, check=True)
            (args.output / f'{ident}.docs.jsonl').write_text(run.stdout)
            (args.output / f'{ident}.diagnostics.log').write_text(run.stderr)
            docs = {}
            for line in run.stdout.splitlines():
                row = json.loads(line)
                docs.setdefault(row['owner'], []).append(row)
            matched = 0
            for selector in selectors:
                owner, name = selector[:selector.index('(')].rsplit('.', 1)
                signature = name + selector[selector.index('('):]
                target = signature_parts(signature)
                methods = [r for r in docs.get(owner, []) if r['kind'] == 'method'
                           and signature_parts(r['declaration'], True) == target]
                path = paths.get(owner)
                digest = hashlib.sha256(path.read_bytes()).hexdigest() if path else ''
                status = 'source_missing'
                if path:
                    status = 'method_or_documentation_unresolved'
                if len(methods) == 1 and methods[0]['doc']:
                    status = 'source_signature_match'
                    matched += 1
                    location = {'repository': subject['repository'], 'revision': revision,
                                'source_entry': str(path.relative_to(source))}
                    passages = [passage(owner, 'matched_method', methods[0]['doc'],
                                        location, methods[0]['declaration'])]
                    for row in docs[owner]:
                        if row['kind'] == 'class' and row['doc']:
                            passages.append(passage(owner, 'declaring_class', row['doc'], location,
                                                    row['declaration']))
                    output.write(json.dumps(dict(
                        api_id=hashlib.sha256((ident + selector + digest).encode()).hexdigest()[:20],
                        project=ident, selector=selector, owner=owner, signature=signature,
                        kind='method_invocation', jdk_source_sha256=digest,
                        source_scope='pinned_project_source', resolution=status, passages=passages,
                        source=location)) + '\n')
                writer.writerow([ident, selector, status, str(path or ''), digest])
            output.flush()
            coverage.flush()
            print(ident, 'source owners', len(paths), 'documented methods', matched, flush=True)


if __name__ == '__main__':
    main()
