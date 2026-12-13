#!/usr/bin/env python3
"""Build per-subject test call lookups from a pinned compiler census."""

import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path


def is_test_source(filename):
    parts = Path(filename).parts[:-1]
    return parts[:1] == ('test',) or any(
        parts[index:index + 2] == ('src', 'test') for index in range(len(parts))
    )


def build_project(project, source, expected_hash, output):
    inventory = json.loads(source.with_name('summary.json').read_text())
    if inventory['git_revision'] != project['commit']:
        raise ValueError(f"Revision mismatch for {project['id']}: {source}")
    by_api = defaultdict(list)
    unresolved = []
    files = set()
    digest = hashlib.sha256()
    with source.open('rb') as stream:
        for raw in stream:
            digest.update(raw)
            call = json.loads(raw)
            if not is_test_source(call['file']):
                continue
            files.add(call['file'])
            site = {key: call[key] for key in ('file', 'line', 'kind', 'expression')}
            if not call['resolved']:
                unresolved.append(site)
                continue
            selector = '{}.{}({})'.format(
                call['owner'], call['method_name'], ','.join(call['parameter_types'])
            )
            by_api[selector].append(site)
    if digest.hexdigest() != expected_hash:
        raise ValueError(f'Census input hash mismatch: {source}')

    project_id = project['id']
    with (output / f'{project_id}.csv').open('w', newline='') as stream:
        columns = ('selector', 'sites', 'files', 'method_invocations', 'constructors',
                   'method_references', 'example_file', 'example_line')
        writer = csv.DictWriter(stream, fieldnames=columns)
        writer.writeheader()
        for selector, sites in sorted(by_api.items()):
            counts = Counter(site['kind'] for site in sites)
            example = sites[0]
            writer.writerow(dict(
                selector=selector, sites=len(sites), files=len({site['file'] for site in sites}),
                method_invocations=counts['method_invocation'], constructors=counts['constructor'],
                method_references=counts['method_reference'], example_file=example['file'],
                example_line=example['line'],
            ))
    with (output / f'{project_id}.sites.jsonl').open('w') as stream:
        for selector, sites in sorted(by_api.items()):
            for site in sites:
                stream.write(json.dumps(dict(selector=selector, **site)) + '\n')
        for site in unresolved:
            stream.write(json.dumps(dict(selector=None, **site)) + '\n')

    return dict(
        subject=project_id, repository=project['repository'], commit=project['commit'],
        inventory=str(source), sha256=expected_hash,
        baseline_exit_code=inventory['baseline_exit_code'], test_files_with_calls=len(files),
        unique_selectors=len(by_api), resolved_sites=sum(map(len, by_api.values())),
        unresolved_sites=len(unresolved),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--census', type=Path, required=True, help='Census summary.json')
    parser.add_argument('--subjects', type=Path,
                        default=Path(__file__).with_name('Evaluation-subjects.csv'))
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    inputs = json.loads(args.census.read_text())['inputs']
    with args.subjects.open(newline='') as stream:
        projects = {row['id']: row for row in csv.DictReader(stream)}
    if inputs.keys() != projects.keys():
        parser.error('Census and subject manifest must contain the same subject IDs')

    args.output.mkdir(parents=True, exist_ok=False)
    summaries = [
        build_project(project, Path(inputs[subject]['path']), inputs[subject]['sha256'], args.output)
        for subject, project in projects.items()
    ]
    with (args.output / 'INDEX.csv').open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=tuple(summaries[0]))
        writer.writeheader()
        writer.writerows(summaries)


if __name__ == '__main__':
    main()
