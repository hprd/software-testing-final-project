#!/usr/bin/env python3
"""Fake-endpoint tests for batched Call 1 pre-accounting, merge and coverage."""
import http.server
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'Agent'))
import analyze_api  # noqa: E402

BUNDLES = sorted((ROOT / 'experiments/registry-generation/evidence/docs-v2/hashtable/bundles').glob('*.json'))


class Fake(http.server.BaseHTTPRequestHandler):
    seen = []

    def log_message(self, *args):
        pass

    def reply(self, value):
        data = json.dumps(value).encode()
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        self.reply({'data': [{'id': 'fake'}]})

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        if self.path == '/apply-template':
            return self.reply({'prompt': 'x'})
        if self.path == '/tokenize':
            return self.reply({'tokens': [1] * 500})
        payload = json.loads(body['messages'][1]['content'].split('INPUT JSON:\n', 1)[1])
        Fake.seen.append(payload)
        if 'passage_table' in payload:
            rows = []
            for d in payload['documentation']:
                if d['id'] == 'doc1.p2':
                    fact = dict(kind='guarantee', promise='keys() returns the keys', conditions='always',
                                quote='an enumeration of the keys in this hashtable.')
                    rows.append(dict(source=d['id'], kind='promise', facts=[fact, dict(fact)], reason='return tag'))
                else:
                    rows.append(dict(source=d['id'], kind='background', facts=[], reason='no requirement'))
            content = {'passages': rows}
        else:
            content = {'status': 'alternatives_found', 'missing_information': [], 'alternatives': [dict(
                behavior='key order differs', conditions='same unmodified table with two keys', outcomes=['[a, b]', '[b, a]'],
                preserves=['every key once'], why_allowed='no order is promised', source='', quote='')]}
        self.reply({'choices': [{'message': {'content': json.dumps(content)}, 'finish_reason': 'stop'}],
                    'usage': {'prompt_tokens': 500, 'completion_tokens': 50}, 'timings': {}})


@unittest.skipUnless(BUNDLES, 'trimmed Hashtable documentation bundle not available')
class BatchedTest(unittest.TestCase):
    def test_merge_and_gate(self):
        server = http.server.HTTPServer(('127.0.0.1', 0), Fake)
        self.addCleanup(server.server_close)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / 'run'
            proc = subprocess.run(['python3.11', str(ROOT / 'Agent/batched_call1.py'), '--documentation', str(BUNDLES[0]),
                                   '--output', str(out), '--workers', '2', '--server-slots', '2',
                                   '--endpoint', f'http://127.0.0.1:{server.server_port}'],
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=600)
            server.shutdown()
            record = json.loads((out / 'result.json').read_text())
        self.assertEqual(record['status'], 'error', proc.stdout)
        self.assertIn('Required guarantee/condition evidence omitted: all_dictionary_keys', record['error'])
        parsed = record['parsed']
        bundle = analyze_api.load_documentation(BUNDLES[0])
        ids = [d['id'] for d in analyze_api.model_documents(bundle['documentation'])]
        self.assertEqual([r['source'] for r in parsed['coverage']], ids)
        sent = {i for p in Fake.seen if 'passage_table' in p for i in p['passage_table']}
        for tag in record['deterministic_background']:
            self.assertNotIn(tag, sent, 'navigation tag was sent to the model')
        self.assertIn('doc1.p3', record['deterministic_background'])
        self.assertEqual(len(parsed['facts']), 1)
        self.assertEqual(parsed['facts'][0]['source'], 'doc1.p2')
        self.assertEqual(len(record['merged_exact_duplicates']), 1)
        row = next(r for r in parsed['coverage'] if r['source'] == 'doc1.p2')
        self.assertEqual(row['facts'], [1])
        self.assertEqual(record['model_requests'], record['batches'] + 1)


class SchemaTest(unittest.TestCase):
    def test_contract_tag_rows_must_carry_facts(self):
        import batched_call1
        schema = batched_call1.batch_schema(['doc1.p2', 'doc2'], ['doc1.p2'])
        tag_row, prose_row = schema['properties']['passages']['prefixItems']
        self.assertEqual([b['properties']['kind']['enum'] for b in tag_row['anyOf']], [['promise', 'permission']])
        self.assertEqual(tag_row['anyOf'][0]['properties']['facts']['minItems'], 1)
        self.assertEqual(len(prose_row['anyOf']), 2)

    def test_grounded_quotes_use_passage_local_source_spans(self):
        import batched_call1
        text = 'Returns a Stream.\nThe directory is closed by closing the stream.'
        sentences, spans = batched_call1.source_spans(text)
        self.assertEqual(sentences, ['Returns a Stream.', 'The directory is closed by closing the stream.'])
        self.assertEqual(spans['1-2'], analyze_api.normalized(text))
        _, exception = batched_call1.source_spans(
            '@throws NotDirectoryException if the file is not a directory (optional specific exception)')
        schema = batched_call1.batch_schema(['prose', 'tag'], ['tag'], {'prose': spans, 'tag': exception})
        rows = schema['properties']['passages']['prefixItems']
        quote_ids = [row['anyOf'][-1]['properties']['facts']['items']['properties']['quote']['enum']
                     for row in rows]
        self.assertEqual(quote_ids, [['1', '2', '1-2'], ['1']])


if __name__ == '__main__':
    unittest.main()
