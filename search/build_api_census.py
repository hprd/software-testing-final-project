#!/usr/bin/env python3
"""Index compiler-resolved Java overloads across subject call inventories."""
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path


def inventory(project, source, groups, unresolved):
    digest = hashlib.sha256()
    counts = Counter()
    with source.open('rb') as stream:
        for raw in stream:
            digest.update(raw)
            call = json.loads(raw)
            if not call['resolved']:
                unresolved.write(json.dumps(dict(project=project, **call)) + '\n')
                counts['unresolved_sites'] += 1
                continue
            key = call['owner'], call['method_name'], tuple(call['parameter_types'])
            lookup = f'{key[0]}.{key[1]}({",".join(key[2])})'
            row = groups.setdefault(key, dict(
                selector=lookup, owner=key[0], method=key[1], erased_parameters=key[2],
                signatures=set(), projects=Counter(), kinds=Counter(), examples={},
            ))
            row['signatures'].add(call['signature'])
            row['projects'][project] += 1
            row['kinds'][call['kind']] += 1
            row['examples'].setdefault(project, {field: call[field] for field in (
                'file', 'line', 'kind', 'expression',
            )})
            counts['resolved_sites'] += 1
    return dict(path=str(source), sha256=digest.hexdigest(), **counts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', nargs=2, action='append', required=True, metavar=('SUBJECT', 'CALLS_JSONL'))
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if len({name for name, _ in args.input}) != len(args.input):
        parser.error('Each subject must have exactly one inventory')
    args.output.mkdir(parents=True, exist_ok=False)
    groups, inputs = {}, {}
    with (args.output / 'unresolved.jsonl').open('w') as unresolved:
        for name, source in args.input:
            inputs[name] = inventory(name, Path(source), groups, unresolved)
    with (args.output / 'apis.jsonl').open('w') as output:
        for _, row in sorted(groups.items()):
            row['signatures'] = sorted(row['signatures'])
            output.write(json.dumps(row, sort_keys=True) + '\n')
    summary = dict(
        inputs=inputs,
        unique_resolved_apis=len(groups),
        unique_per_project={
            name: sum(name in row['projects'] for row in groups.values())
            for name in inputs
        },
    )
    (args.output / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
