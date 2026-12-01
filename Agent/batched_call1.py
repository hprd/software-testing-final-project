#!/usr/bin/env python3
"""Batched Call 1 (prompt v15): per-batch fact extraction, then one proposal request.

The single-request Call 1 in analyze_api.py (v13) asks one response to extract every
fact, account for every passage and propose alternatives. This variant splits that:

0. Deterministic pre-accounting: passages that are only a navigation/version tag
   (@see, @since, @author, @version, @serial*) are recorded as background with a
   stated reason and are not sent to the model.
1. Batch requests: each gets the exact target method's own contract passages as
   read-only context, plus a batch of passages (default 8). It returns one row per
   batch passage with that passage's facts nested inside the row. The server-enforced
   schema makes background/unclear rows carry no facts and promise/permission rows
   carry at least one, so a row cannot contradict itself and every fact belongs to
   exactly one passage. Batches are independent and may run concurrently.
2. Deterministic merge: each fact's source is its row's passage; facts are numbered
   globally; exact duplicates within one passage (same kind and normalized statement)
   are merged and recorded. Same-statement facts from different passages are kept,
   because each is a separate citation, and are counted for review.
3. Proposal request: all merged facts plus the documentation; it returns status,
   alternatives and missing information only.

The merged result is checked by the same quotation and coverage gates as v13
(analyze_api.validate_classification). Timing is recorded per request and end to end,
so sequential and concurrent runs can be compared; see --workers.
"""
import argparse
import concurrent.futures
import datetime
import json
import os
from pathlib import Path
import re
import threading
import time
import urllib.request

import analyze_api
import contract_coverage

VERSION = 'extension-v2-docs-first-16-batched-contract-tags'
CONTRACT_TAG = re.compile(r'^\s*@(return|throws|exception)\b')
NAVIGATION_TAG = re.compile(r'^\s*@(see|since|author|version|serial|serialData|serialField)\b')
BATCH = '''This request covers ONE BATCH of the API's documentation. "context" holds the target method's own contract for
understanding only; do not account for it unless its IDs also appear in passage_table.
Return one row per passage in passage_table, in order (the output format enforces this). In each row:
- kind: promise if the passage states a requirement on the API's result or behavior; permission if it explicitly
  allows a choice; background if it explains, gives an example, describes implementation, or refers elsewhere; unclear
  if you cannot decide.
- facts: the source-backed statements from THIS passage only. A background or unclear row has an empty facts list
  (the output format enforces this); a promise or permission row has at least one fact. Most passages are
  background. An empty facts list is a normal, correct answer: never invent a fact to fill a row, and never turn an
  example, implementation note or recommendation into a fact.
- Each fact is one atomic statement with its kind and precise condition. Use guarantee for required contents,
  exclusions, ordering, empty cases, relationships, exceptions and conditions; permission for an explicitly allowed
  choice; no_guarantee for an explicitly unguaranteed property; undefined_condition for documented undefined results;
  unspecified_condition for a documented condition under which behavior is unspecified. A sentence such as
  "Returns X" or "@return X" states a guarantee. Every @throws or @exception clause is a guarantee with its condition.
  Only state what the passage itself says; do not claim an order, mutability or other property is unspecified unless
  the passage says so.
Do not propose alternative behaviors in this step.''' + '\n' + analyze_api.QUOTATION_RULES
PROPOSE = '''The facts below were extracted from the supplied documentation in earlier steps and are numbered from 1.
Using them and the documentation, decide whether the API allows alternative observable behaviors for the same valid
input and context. Return only JSON with the fields shown in output_structure:
- status: alternatives_found, none_found, or unclear.
- alternatives: possible different observable return behaviors. Describe the behavior and the same valid input,
  receiver and state in conditions; supply exactly two distinct concrete example outcomes in outcomes. List preserved
  guarantees and explain why both outcomes are allowed. If an alternative is only an inference from missing
  promises, explain that in why_allowed and leave source and quote empty; otherwise give the source ID and a short
  exact quote.
- missing_information: anything else you need to decide.
Every alternative must comply with every applicable fact. List at most 3 distinct alternatives; zero, one or two is
fine. One proposal describes one thing that may change; merge entries about the same idea. Only propose observable
changes for the same valid input and context. Do not contradict a guarantee (for example, a required exception).''' + '\n' + analyze_api.QUOTATION_RULES


def nested_fact_schema():
    text = {'type': 'string'}
    return {'type': 'object', 'additionalProperties': False, 'required': ['kind', 'promise', 'conditions', 'quote'],
            'properties': {'kind': {'enum': ['guarantee', 'permission', 'no_guarantee', 'undefined_condition', 'unspecified_condition']},
                           'promise': text, 'conditions': text, 'quote': text}}


def batch_schema(ids, contract_tags=()):
    """One row per batch passage; a row's facts are nested and must agree with its kind.

    v16: passages that are @return/@throws/@exception clauses state the contract, so their
    rows may only be promise or permission and must carry at least one fact.
    """
    text = {'type': 'string'}

    def row(ident):
        common = {'source': {'const': ident}, 'reason': text}
        empty = {'type': 'object', 'additionalProperties': False, 'required': ['source', 'kind', 'facts', 'reason'],
                 'properties': dict(common, kind={'enum': ['background', 'unclear']}, facts={'type': 'array', 'maxItems': 0})}
        branches = [] if ident in contract_tags else [empty]
        return {'anyOf': branches + [
            {'type': 'object', 'additionalProperties': False, 'required': ['source', 'kind', 'facts', 'reason'],
             'properties': dict(common, kind={'enum': ['promise', 'permission']},
                                facts={'type': 'array', 'items': nested_fact_schema(), 'minItems': 1, 'maxItems': 8})}]}
    return {'type': 'object', 'additionalProperties': False, 'required': ['passages'],
            'properties': {'passages': {'type': 'array', 'prefixItems': [row(i) for i in ids],
                                        'minItems': len(ids), 'maxItems': len(ids)}}}


BATCH_SHAPE = {'passages': [{'source': 'Passage ID from passage_table', 'kind': 'promise | permission | background | unclear',
                             'facts': [{'kind': 'guarantee | permission | no_guarantee | undefined_condition | unspecified_condition',
                                        'promise': 'What the source states', 'conditions': 'When this statement applies',
                                        'quote': 'Exact supporting text from this passage'}],
                             'reason': 'What this passage contributes, or why it is background/unclear'}]}


def proposal_schema(ids):
    full = analyze_api.classification_schema(ids)
    p = full['properties']
    return {'type': 'object', 'additionalProperties': False, 'required': ['status', 'alternatives', 'missing_information'],
            'properties': {'status': p['status'], 'alternatives': p['alternatives'], 'missing_information': p['missing_information']}}


class Client:
    def __init__(self, endpoint, model, timeout, context_window, out):
        self.endpoint, self.model, self.timeout, self.context_window, self.out = endpoint, model, timeout, context_window, out
        self.lock = threading.Lock()
        self.records = []

    def post(self, route, value=None):
        req = urllib.request.Request(self.endpoint.rstrip('/') + route, data=None if value is None else json.dumps(value).encode(),
                                     headers={'Content-Type': 'application/json'})
        with urllib.request.urlopen(req, timeout=self.timeout) as response:
            return json.load(response)

    def call(self, label, instructions, payload, schema, max_tokens):
        folder = self.out / label
        folder.mkdir(parents=True)
        messages = [{'role': 'system', 'content': analyze_api.SYSTEM},
                    {'role': 'user', 'content': instructions + '\nINPUT JSON:\n' + json.dumps(payload, ensure_ascii=False)}]
        body = {'model': self.model, 'temperature': 0, 'max_tokens': max_tokens, 'messages': messages,
                'response_format': {'type': 'json_schema', 'json_schema': {'name': label.replace('-', '_'), 'schema': schema}}}
        analyze_api.write(folder / 'request.json', body)
        record = {'label': label, 'max_tokens': max_tokens}
        rendered = self.post('/apply-template', {'messages': messages})
        tokens = self.post('/tokenize', {'content': rendered['prompt'], 'parse_special': True, 'add_special': False})
        record['prompt_tokens'] = len(tokens['tokens'])
        if record['prompt_tokens'] + max_tokens + 64 > self.context_window:
            raise ValueError(label + ': request exceeds context budget')
        record['start'] = time.time()
        raw = self.post('/v1/chat/completions', body)
        record['end'] = time.time()
        record['wall_seconds'] = round(record['end'] - record['start'], 2)
        analyze_api.write(folder / 'response.json', raw)
        choice = raw['choices'][0]
        record.update(finish_reason=choice.get('finish_reason'), usage=raw.get('usage'), timings=raw.get('timings'))
        with self.lock:
            self.records.append(record)
        if choice.get('finish_reason') != 'stop':
            raise ValueError(label + ': incomplete or truncated response')
        parsed = json.loads(re.sub(r'^```(?:json)?\s*|\s*```$', '', choice['message']['content'].strip()))
        analyze_api.write(folder / 'parsed.json', parsed)
        return parsed


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--documentation', required=True, type=Path)
    p.add_argument('--output', required=True, type=Path)
    p.add_argument('--batch-size', type=int, default=8)
    p.add_argument('--workers', type=int, default=1, help='Concurrent batch requests; match the server --parallel slots')
    p.add_argument('--server-slots', type=int, required=True, help='Recorded server --parallel value')
    p.add_argument('--endpoint', default='http://127.0.0.1:18080')
    p.add_argument('--model', default='local-coder')
    p.add_argument('--timeout', type=int, default=3600)
    p.add_argument('--context-window', type=int, default=16384)
    p.add_argument('--batch-max-tokens', type=int, default=2048)
    p.add_argument('--proposal-max-tokens', type=int, default=2048)
    a = p.parse_args()
    bundle = analyze_api.load_documentation(a.documentation)
    base = analyze_api.classification_input(bundle, analyze_api.recorded_java_version(bundle, a.documentation))
    docs = base['documentation']
    ids = [d['id'] for d in docs]
    pre = {d['id']: {'source': d['id'], 'kind': 'background', 'facts': [],
                     'reason': 'Navigation/version tag; accounted deterministically (no requirement)'}
           for d in docs if NAVIGATION_TAG.match(d['text']) and len(d['text'].splitlines()) == 1}
    model_ids = [i for i in ids if i not in pre]
    target_symbol = bundle['api']['owner'] + '.' + bundle['api']['signature']
    context = [d for d in docs if d['symbol'] == target_symbol]
    batches = [model_ids[i:i + a.batch_size] for i in range(0, len(model_ids), a.batch_size)]
    out = a.output
    out.mkdir(parents=True, exist_ok=False)
    record = {'prompt_version': VERSION, 'status': 'in_progress', 'model': a.model, 'documentation_sha256': analyze_api.sha(a.documentation),
              'runner_sha256': analyze_api.sha(Path(__file__)), 'analyzer_sha256': analyze_api.sha(Path(analyze_api.__file__)),
              'batch_size': a.batch_size, 'batches': len(batches), 'workers': a.workers, 'server_slots': a.server_slots,
              'passages': len(ids), 'deterministic_background': sorted(pre),
              'forced_contract_tags': sorted(d['id'] for d in docs if CONTRACT_TAG.match(d['text']) and d['id'] not in pre), 'loadavg_start': os.getloadavg(), 'semantic_validation': 'not_established',
              'started_utc': datetime.datetime.now(datetime.timezone.utc).isoformat()}
    analyze_api.write(out / 'result.json', record)
    client = Client(a.endpoint, a.model, a.timeout, a.context_window, out)
    try:
        analyze_api.write(out / 'server-models.json', client.post('/v1/models'))
        started = time.time()

        def run_batch(index):
            batch_ids = batches[index]
            payload = {'api': base['api'], 'java_version': base['java_version'],
                       'context': [d for d in context if d['id'] not in batch_ids],
                       'documentation': [d for d in docs if d['id'] in batch_ids], 'passage_table': batch_ids,
                       'guarantee_checklist': contract_coverage.CHECKLIST,
                       'output_structure': BATCH_SHAPE}
            tags = [d['id'] for d in payload['documentation'] if CONTRACT_TAG.match(d['text'])]
            return client.call(f'batch-{index + 1:02d}', BATCH, payload, batch_schema(batch_ids, tags), a.batch_max_tokens)

        with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as pool:
            results = list(pool.map(run_batch, range(len(batches))))
        record['batch_phase_seconds'] = round(time.time() - started, 2)
        rows = {r['source']: r for part in results for r in part['passages']}
        rows.update(pre)
        facts, coverage, merged, seen_text = [], [], [], {}
        for ident in ids:
            row = rows[ident]
            numbers, local = [], {}
            for f in row['facts']:
                key = (f['kind'], analyze_api.normalized(f['promise']).casefold())
                if key in local:
                    merged.append(dict(source=ident, promise=f['promise']))
                    continue
                facts.append(dict(kind=f['kind'], promise=f['promise'], conditions=f['conditions'], source=ident, quote=f['quote']))
                local[key] = len(facts)
                numbers.append(len(facts))
                seen_text.setdefault(key[1], set()).add(ident)
            coverage.append(dict(source=ident, kind=row['kind'], facts=numbers, reason=row['reason']))
        record['merged_exact_duplicates'] = merged
        record['same_statement_across_passages'] = {k: sorted(v) for k, v in seen_text.items() if len(v) > 1}
        proposal_start = time.time()
        proposal = client.call('proposal', PROPOSE,
                               {'api': base['api'], 'java_version': base['java_version'], 'documentation': docs,
                                'facts': [dict(number=i, **f) for i, f in enumerate(facts, 1)],
                                'limitations': base['limitations'],
                                'output_structure': {k: analyze_api.CLASSIFY_SHAPE[k] for k in ('status', 'alternatives', 'missing_information')}},
                               proposal_schema(ids), a.proposal_max_tokens)
        record['proposal_seconds'] = round(time.time() - proposal_start, 2)
        record['total_seconds'] = round(time.time() - started, 2)
        parsed = {'status': proposal['status'], 'facts': facts, 'alternatives': proposal['alternatives'],
                  'missing_information': proposal['missing_information'], 'coverage': coverage}
        record['parsed'] = parsed
        analyze_api.validate_classification(parsed, bundle, check_coverage=False)
        report = contract_coverage.report(parsed, bundle, {d['id']: d for d in docs}, analyze_api.normalized)
        analyze_api.write(out / 'coverage-check.json', report)
        analyze_api.validate_classification(parsed, bundle)
        record.update(status='classification_proposal_requires_review', schema_and_evidence_checks='passed')
    except Exception as error:
        record.update(status='error', error=str(error))
    finally:
        record['loadavg_end'] = os.getloadavg()
        record['requests'] = sorted(client.records, key=lambda r: r['label'])
        record['model_requests'] = len(client.records)
        analyze_api.write(out / 'result.json', record)
    print(json.dumps({k: record.get(k) for k in ('status', 'batches', 'workers', 'server_slots', 'batch_phase_seconds',
                                                 'proposal_seconds', 'total_seconds', 'model_requests')}))


if __name__ == '__main__':
    main()
