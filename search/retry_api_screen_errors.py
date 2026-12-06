#!/usr/bin/env python3
"""Retry failed contract-screen batches as one-API requests, preserving originals."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from screen_api_contracts import screen


def current_batch_paths(source):
    """Yield only receipts belonging to the queue revision in queue.json."""
    queue_file = source / 'queue.json'
    if not queue_file.is_file():
        raise FileNotFoundError(f'No queue.json in {source}')
    rows = json.loads(queue_file.read_text())
    queue, current, chars = [], [], 0
    for row in rows:
        if row.get('status') != 'queued':
            continue
        item = {key: row[key] for key in ('id', 'owner', 'signature', 'passages')}
        size = len(json.dumps(item))
        if size > 16000:
            continue
        if current and (len(current) == 8 or chars + size > 16000):
            queue.append(current)
            current, chars = [], 0
        current.append(item)
        chars += size
    if current:
        queue.append(current)
    for batch in queue:
        key = hashlib.sha256(json.dumps(batch, sort_keys=True).encode()).hexdigest()[:20]
        yield source / key / 'result.json'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', action='append', type=Path, required=True,
                        help='A completed or partially completed screen output directory.')
    parser.add_argument('--output', type=Path, required=True,
                        help='New directory for one-API retry receipts.')
    parser.add_argument('--endpoint', default='http://127.0.0.1:18081')
    parser.add_argument('--model', default='local-coder')
    parser.add_argument('--timeout', type=int, default=180)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    records = []
    for source in args.input:
        for result_path in current_batch_paths(source):
            if not result_path.is_file():
                continue
            original = json.loads(result_path.read_text())
            if original.get('status') != 'model_error':
                continue
            request_path = result_path.parent / 'request.json'
            if not request_path.is_file():
                continue
            request = json.loads(request_path.read_text())
            batch = json.loads(request['messages'][1]['content'])
            for item in batch:
                source_id = hashlib.sha256(
                    f'{source.resolve()}:{result_path.parent.name}:{item["id"]}'.encode()
                ).hexdigest()[:20]
                destination = args.output / source.name / result_path.parent.name / source_id
                retried = screen([item], destination, args.endpoint, args.model, args.timeout)
                records.append(dict(source=str(source), original_batch=result_path.parent.name,
                                    api_id=item['id'], retry_id=source_id,
                                    status=retried['status'], result=retried.get('results', []),
                                    error=retried.get('error')))
                print(source.name, result_path.parent.name, item['id'],
                      retried['status'], flush=True)
    summary = dict(retried_rows=len(records),
                   screened=sum(row['status'] == 'screened' for row in records),
                   model_errors=sum(row['status'] == 'model_error' for row in records),
                   rows=records)
    temp = args.output / 'summary.tmp'
    temp.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n')
    temp.replace(args.output / 'summary.json')


if __name__ == '__main__':
    main()
