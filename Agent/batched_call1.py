#!/usr/bin/env python3
"""Batched Call 1: per-batch fact extraction, then one proposal request.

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
import model_request_budget

VERSION = 'extension-v2-docs-first-16-batched-contract-tags'
TARGET_PROSE_VERSION = 'extension-v2-docs-first-17-batched-target-prose'
GROUNDED_VERSION = 'extension-v2-docs-first-19-batched-source-spans'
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
  A statement that the result does not contain a category of values is an exclusion guarantee.
Do not propose alternative behaviors in this step.''' + '\n' + analyze_api.QUOTATION_RULES
TARGET_PROSE = '''
The forced_contract_prose list identifies prose passages in the target method's own Javadoc.
Read each sentence for guarantees and conditional permissions. Extract separate facts for contents,
how each result relates to the input, exclusions, and resource or exception behavior when stated.
Use promise for a row containing any required behavior, even if that row also states a permission.
For an exception marked optional, preserve the qualifier in the claim and quote. Do not make
the optional exception mandatory. For a condition that permits a result, do not require that result.
Keep an exception's trigger and its scope together, including any provider or access-check condition.
'''
GROUNDED = '''
Read every row in forced_contract_prose sentence by sentence. Account for required
result contents, input-output relationships, exclusions, resource behavior, and errors.
The documentation rows contain numbered source sentences in sentences. For each fact,
set quote to the sentence number (for example "1") or two adjacent sentence numbers
(for example "1-2"). Cite the sentence containing the fact and include its antecedent
or condition if needed. Restate what the clause refers to explicitly.

Classify each fact by what it says, independently of the row's kind. For example,
"The reader is thread safe but may skip stale records" yields two facts citing the
same sentence: a guarantee of thread safety and a permission to skip stale records.
"At end of input the reader returns no records. Buffered records may still be returned"
yields a guarantee for the end of input and a permission for the buffered records.
Use a permission any time the claimed behavior is an allowed choice, including
"may (or may not)". State the scope of that choice in the fact.

For a throws tag marked "(optional specific exception)", use a permission whose
claim starts "The provider may optionally throw", names the exception, and states
the trigger. A separate general error requirement still applies where documented.
Use promise for a row that has a guarantee, even if it also has a permission.
'''
GROUNDED_PROPOSE = '''
Give two concrete observations for the same input and receiver, including the same
specific values and state. For example, use the same input elements in both orders.
When an alternative follows from the absence of an order or other promise, leave
source and quote empty. A sentence that describes contents alone does not explicitly
permit different orders.
'''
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
changes for the same valid input and context. Do not contradict a guarantee (for example, a required exception).
Java arrays are mutable objects. Do not propose an unmodifiable array or element assignment throwing
UnsupportedOperationException. Write concrete string-array outcomes as JSON arrays of strings.''' + '\n' + analyze_api.QUOTATION_RULES


def source_spans(text):
    sentences = re.split(r'(?<=[.!?])\s+(?=[A-Z])', analyze_api.normalized(text))
    quotes = {str(i): sentence for i, sentence in enumerate(sentences, 1)}
    quotes.update({f'{i}-{i + 1}': ' '.join(pair)
                   for i, pair in enumerate(zip(sentences, sentences[1:]), 1)})
    return sentences, quotes


def nested_fact_schema(quote_ids=None):
    text = {'type': 'string'}
    return {'type': 'object', 'additionalProperties': False, 'required': ['kind', 'promise', 'conditions', 'quote'],
            'properties': {'kind': {'enum': ['guarantee', 'permission', 'no_guarantee', 'undefined_condition', 'unspecified_condition']},
                           'promise': text, 'conditions': text,
                           'quote': text if quote_ids is None else {'enum': list(quote_ids)}}}


def batch_schema(ids, contract_tags=(), quotes=None):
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
                                facts={'type': 'array', 'items': nested_fact_schema(quotes[ident] if quotes is not None else None),
                                       'minItems': 1, 'maxItems': 8})}]}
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
    def __init__(self, endpoint, model, timeout, context_window, out, request_ledger=None):
        self.endpoint, self.model, self.timeout, self.context_window, self.out = endpoint, model, timeout, context_window, out
        self.lock = threading.Lock()
        self.records = []
        self.request_ledger = request_ledger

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
        model_request_budget.reserve(self.request_ledger, 'classification', folder / 'request.json')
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
    p.add_argument('--request-ledger', type=Path)
    p.add_argument('--target-prose', action='store_true', help='Require facts from direct target-method prose')
    p.add_argument('--grounded-quotes', action='store_true', help='Select citations from numbered source sentences')
    a = p.parse_args()
    if a.grounded_quotes:
        a.target_prose = True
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
    forced_prose = {d['id'] for d in context if not d['text'].lstrip().startswith('@')} if a.target_prose else set()
    batches = [model_ids[i:i + a.batch_size] for i in range(0, len(model_ids), a.batch_size)]
    out = a.output
    out.mkdir(parents=True, exist_ok=False)
    version = GROUNDED_VERSION if a.grounded_quotes else TARGET_PROSE_VERSION if a.target_prose else VERSION
    record = {'stage': 'classification', 'prompt_version': version,
              'status': 'in_progress', 'model': a.model, 'documentation_sha256': analyze_api.sha(a.documentation),
              'runner_sha256': analyze_api.sha(Path(__file__)), 'analyzer_sha256': analyze_api.sha(Path(analyze_api.__file__)),
              'coverage_checker_sha256': analyze_api.sha(Path(contract_coverage.__file__)),
              'batch_size': a.batch_size, 'batches': len(batches), 'workers': a.workers, 'server_slots': a.server_slots,
              'passages': len(ids), 'deterministic_background': sorted(pre),
              'forced_contract_tags': sorted(d['id'] for d in docs if CONTRACT_TAG.match(d['text']) and d['id'] not in pre), 'loadavg_start': os.getloadavg(), 'semantic_validation': 'not_established',
              'started_utc': datetime.datetime.now(datetime.timezone.utc).isoformat()}
    if a.target_prose:
        record['forced_contract_prose'] = sorted(forced_prose)
    analyze_api.write(out / 'result.json', record)
    client = Client(a.endpoint, a.model, a.timeout, a.context_window, out, a.request_ledger)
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
            required = [d['id'] for d in payload['documentation']
                        if CONTRACT_TAG.match(d['text']) or d['id'] in forced_prose]
            instructions = BATCH
            if a.target_prose:
                payload['forced_contract_prose'] = [ident for ident in batch_ids if ident in forced_prose]
            if a.target_prose and not a.grounded_quotes:
                instructions += TARGET_PROSE
            quotes = None
            if a.grounded_quotes:
                quotes = {}
                numbered = []
                for document in payload['documentation']:
                    passage = dict(document)
                    sentences, quotes[passage['id']] = source_spans(passage.pop('text'))
                    numbered.append(dict(passage, sentences=dict(enumerate(sentences, 1))))
                payload['documentation'] = numbered
                instructions = instructions.replace(
                    'Every @throws or @exception clause is a guarantee with its condition.',
                    'Extract each @throws or @exception clause with its condition.')
                instructions += GROUNDED
                fact_shape, = BATCH_SHAPE['passages'][0]['facts']
                row_shape, = BATCH_SHAPE['passages']
                payload['output_structure'] = {'passages': [
                    dict(row_shape, facts=[dict(fact_shape, quote='Sentence number or adjacent range from this passage')])]}
            result = client.call(f'batch-{index + 1:02d}', instructions, payload,
                                 batch_schema(batch_ids, required, quotes), a.batch_max_tokens)
            if quotes is not None:
                for row in result['passages']:
                    for fact in row['facts']:
                        fact['quote'] = quotes[row['source']][fact['quote']]
            return result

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
        corrections = []
        for fact in facts:
            if re.search(r'\bdoes not (?:contain|return)\b|\bcan be retrieved from\b', fact['quote'], re.I):
                if fact['kind'] != 'guarantee':
                    corrections.append(dict(source=fact['source'], quote=fact['quote'],
                                            original_kind=fact['kind'], corrected_kind='guarantee'))
                    fact['kind'] = 'guarantee'
        corrected_sources = {item['source'] for item in corrections}
        for row in coverage:
            if row['source'] in corrected_sources:
                row['kind'] = 'promise'
        record['deterministic_fact_corrections'] = corrections
        proposal_start = time.time()
        proposal = client.call('proposal', PROPOSE + (GROUNDED_PROPOSE if a.grounded_quotes else ''),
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
        analyze_api.validate_classification(parsed, bundle, report_dir=out)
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
