#!/usr/bin/env python3
"""Fake-endpoint tests for generate_registry_entry.py with real compilation, NonDex
composition and the Hashtable control suite. No live model requests.

Requires the built NonDex/ JARs, the pinned Java 11 JDK and a prepared Hashtable
documentation bundle (GENERATION_TEST_BUNDLE, default: the registry-generation build).
"""
import http.server
import json
import os
import shutil
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import generate_registry_entry as g  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
BUNDLE = Path(os.environ.get('GENERATION_TEST_BUNDLE', next(iter(sorted(
    (ROOT / 'experiments/registry-generation/build/docs/hashtable/bundles').glob('*.json'))), '')))
TARGET = 'java/util/Hashtable.keys()Ljava/util/Enumeration;'

GOOD = '''package java.util;
public final class HashtableKeysGeneratedOrder {
    private HashtableKeysGeneratedOrder() { }
    public static Enumeration perturb(Enumeration original) {
        ArrayList<Object> keys = new ArrayList<>();
        while (original.hasMoreElements()) keys.add(original.nextElement());
        Collections.rotate(keys, 1);
        return Collections.enumeration(keys);
    }
}
'''
NOOP = GOOD.replace('Collections.rotate(keys, 1);', '')
RANDOM = GOOD.replace('Collections.rotate(keys, 1);', 'Collections.shuffle(keys, new Random(7));')


def response(source, guard=None):
    return json.dumps(dict(alternative='rotated key order', preserved_guarantees=['all keys once (fact 1)'],
                           guard=guard if guard is not None else {'context_exact_class': 'java.util.Hashtable'},
                           guard_reasons={}, java_source=source, unresolved=[]))


class Fake(http.server.BaseHTTPRequestHandler):
    replies = []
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
            self.reply({'prompt': 'x'})
        elif self.path == '/tokenize':
            self.reply({'tokens': [1] * 100})
        else:
            Fake.seen.append(body)
            content = Fake.replies.pop(0)
            finish = 'stop'
            if isinstance(content, tuple):
                content, finish = content
            self.reply({'choices': [{'message': {'content': content}, 'finish_reason': finish}], 'usage': {'completion_tokens': 3000}})


@unittest.skipUnless(BUNDLE.is_file(), 'prepared Hashtable documentation bundle not available')
class GeneratorTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = http.server.HTTPServer(('127.0.0.1', 0), Fake)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.endpoint = f'http://127.0.0.1:{cls.server.server_port}'
        cls.tmp = Path(tempfile.mkdtemp(prefix='generate-entry-test-'))
        cls.classification = cls.tmp / 'classification.json'
        cls.classification.write_text(json.dumps(dict(
            status='alternatives_found',
            facts=[dict(kind='obligation', promise='The enumeration returns every key once', condition='always',
                        evidence=[dict(source='doc1', quote='Returns an enumeration of the keys in this hashtable.')])],
            alternatives=[dict(behavior='The keys are enumerated in a different order', conditions='two or more keys',
                               preserves=['every key once'], why_allowed='No order is promised', outcomes=['[a, b]', '[b, a]'])])))

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        shutil.rmtree(cls.tmp)

    def run_generator(self, name, replies):
        Fake.replies = list(replies)
        Fake.seen = []
        out = self.tmp / name
        proc = subprocess.run(['python3.11', str(ROOT / 'Agent/generate_registry_entry.py'), 'run', '--target', TARGET,
                               '--documentation', str(BUNDLE), '--classification', str(self.classification), '--reviewed',
                               '--entry-id', 'hashtable-keys-test-v1', '--endpoint', self.endpoint, '--model', 'fake',
                               '--output', str(out)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=1800)
        return json.loads((out / 'result.json').read_text()), proc.stdout

    def test_correct_payload_passes_controls_with_one_request(self):
        result, log = self.run_generator('good', [response(GOOD)])
        self.assertEqual(result['status'], 'generated_controls_passed_requires_review', log)
        self.assertEqual(result['model_requests'], 1)
        self.assertFalse(result['hand_written_payload_supplied'])
        sent = json.loads(Fake.seen[0]['messages'][1]['content'].split('INPUT JSON:\n', 1)[1])
        self.assertNotIn('HashtableKeysOrder', json.dumps(sent), 'hand-written payload leaked into the request')
        self.assertEqual(sent['interface']['class'], 'HashtableKeysGeneratedOrder')

    def test_policy_rejects_randomness_then_repairs(self):
        result, log = self.run_generator('random', [response(RANDOM), response(GOOD)])
        first, second = result['attempts']
        self.assertEqual(first['outcome'], 'rejected_by_gates', log)
        self.assertTrue(any('randomness' in p for p in first['problems']))
        self.assertIn('randomness', json.loads(Fake.seen[1]['messages'][1]['content'].split('INPUT JSON:\n', 1)[1])['repair']['diagnostics'])
        self.assertEqual(second['outcome'], 'controls_passed')
        self.assertEqual(result['model_requests'], 2)

    def test_noop_payload_fails_independent_controls_and_budget_stops(self):
        result, log = self.run_generator('noop', [response(NOOP), response(NOOP)])
        self.assertEqual(result['status'], 'generation_failed', log)
        self.assertEqual([a['outcome'] for a in result['attempts']], ['controls_failed', 'controls_failed'])
        self.assertIn('different order', result['attempts'][0]['diagnostics'])
        self.assertEqual(result['model_requests'], 2)

    def test_truncated_response_uses_the_repair(self):
        looping = '{"java_source": "package java.util;\\n' + '// same plan again\\n' * 60
        result, log = self.run_generator('truncated', [(looping, 'length'), response(GOOD)])
        first, second = result['attempts']
        self.assertEqual(first['outcome'], 'response_unusable', log)
        self.assertIn('repeating', first['diagnostics'])
        self.assertEqual(second['outcome'], 'controls_passed')
        self.assertEqual(result['model_requests'], 2)

    def test_gate_rejects_inapplicable_guard(self):
        parsed = json.loads(response(GOOD, {'context_default_filesystem': True, 'caller_test': 'x'}))
        facts = dict(owner='java/util/Hashtable', name='keys', invocation='instance', return_descriptor='Ljava/util/Enumeration;',
                     guard_context_type='java.util.Hashtable')
        _, _, problems = g.check_response(parsed, facts, 'java/util', 'HashtableKeysGeneratedOrder')
        self.assertTrue(any('unknown guard' in p for p in problems))
        self.assertTrue(any('java.nio.file.Path context' in p for p in problems))

    def test_gate_rejects_recursive_target_call(self):
        parsed = json.loads(response(GOOD.replace('Collections.rotate(keys, 1);', 'new Hashtable<>().keys();')))
        facts = dict(owner='java/util/Hashtable', name='keys', invocation='instance', return_descriptor='Ljava/util/Enumeration;',
                     guard_context_type='java.util.Hashtable')
        _, _, problems = g.check_response(parsed, facts, 'java/util', 'HashtableKeysGeneratedOrder')
        self.assertTrue(any('intercepted API' in p for p in problems))


if __name__ == '__main__':
    unittest.main()
