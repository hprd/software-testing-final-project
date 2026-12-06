"""Offline regressions for source-backed string-array permutation checks."""
import copy
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'Agent'))
import analyze_api
import batched_call1

EVIDENCE = ROOT / 'experiments/registry-generation/evidence/file-list-stock-reconstruction-1'
DOCUMENT = EVIDENCE / 'preparation/2d552bacb316ea40a288.json'
CLASSIFICATION = EVIDENCE / 'classification/result.json'
TIME_ZONE_EVIDENCE = EVIDENCE.parent / 'timezone-available-ids-1'


def read_json(path):
    return json.loads(path.read_text())


class FileListOutcomeTest(unittest.TestCase):
    def setUp(self):
        self.bundle = analyze_api.load_documentation(DOCUMENT)
        self.parsed = read_json(CLASSIFICATION)['parsed']

    def test_saved_false_positive_is_blocked_before_assessment(self):
        analyze_api.validate_classification(self.parsed, self.bundle, check_coverage=False)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / 'assessment'
            args = ['analyze_api', '--documentation', str(DOCUMENT), '--output', str(out),
                    '--implementation', str(EVIDENCE / 'expansion/implementation.json'),
                    '--classification', str(CLASSIFICATION)]
            with patch.object(sys, 'argv', args), patch.object(analyze_api.urllib.request, 'urlopen') as endpoint:
                with self.assertRaisesRegex(ValueError, 'Alternative 2: .*membership or multiplicity'):
                    analyze_api.main()
            endpoint.assert_not_called()
            self.assertFalse(out.exists())

    def test_batched_replay_writes_per_alternative_diagnostics(self):
        def saved_response(client, label, *args):
            response = read_json(EVIDENCE / 'classification' / label / 'response.json')
            return json.loads(response['choices'][0]['message']['content'])

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / 'call1'
            args = ['batched_call1', '--grounded-quotes', '--server-slots', '1',
                    '--documentation', str(DOCUMENT), '--output', str(out)]
            with patch.object(sys, 'argv', args), patch.object(batched_call1.Client, 'post', return_value={}), \
                    patch.object(batched_call1.Client, 'call', autospec=True, side_effect=saved_response):
                batched_call1.main()
            self.assertEqual(read_json(out / 'coverage-check.json')['status'], 'passed')
            result = read_json(out / 'result.json')
            self.assertEqual(result['status'], 'error')
            self.assertEqual(result['parsed'], self.parsed)
            report = read_json(out / 'outcome-check.json')
            self.assertEqual(report['status'], 'blocked')
            self.assertIn(3, report['guarantee_fact_numbers'])
            self.assertEqual([(row['alternative_number'], row['status']) for row in report['checks']],
                             [(1, 'passed'), (2, 'contradiction')])

    def test_single_request_classification_writes_the_same_check(self):
        def endpoint(request, timeout):
            if request.full_url.endswith('/apply-template'):
                payload = {'prompt': 'prompt'}
            elif request.full_url.endswith('/tokenize'):
                payload = {'tokens': [1, 2]}
            elif request.full_url.endswith('/v1/chat/completions'):
                payload = {'choices': [{'finish_reason': 'stop',
                                         'message': {'content': json.dumps(self.parsed)}}]}
            else:
                payload = {'data': []}
            return io.BytesIO(json.dumps(payload).encode())

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / 'call1'
            args = ['analyze_api', '--documentation', str(DOCUMENT), '--output', str(out)]
            with patch.object(sys, 'argv', args), patch.object(analyze_api.urllib.request, 'urlopen', endpoint):
                with self.assertRaisesRegex(ValueError, 'Alternative 2: .*membership or multiplicity'):
                    analyze_api.main()
            self.assertEqual(read_json(out / 'result.json')['parsed'], self.parsed)
            self.assertEqual(read_json(out / 'outcome-check.json')['status'], 'blocked')

    def test_ordering_and_literal_name_spelling_are_preserved(self):
        self.parsed['alternatives'].pop()
        analyze_api.validate_classification(self.parsed, self.bundle)
        self.parsed['alternatives'][0]['outcomes'] = ['["A","a"]', '["a","A"]']
        analyze_api.validate_classification(self.parsed, self.bundle)

    def test_membership_changes_and_unverifiable_examples(self):
        self.parsed['alternatives'].pop()
        for examples, error in (
                (['["a","b"]', '["a","c"]'], 'membership or multiplicity'),
                (['["a","a","b"]', '["a","b","b"]'], 'membership or multiplicity'),
                (['["a","b"]', '[ "a", "b" ]'], 'identical name order'),
                (['["a","b"]', '[a,b]'], 'JSON arrays of strings'),
                (['["a","b"]', '[1,2]'], 'JSON arrays of strings'),
                (['["a","b"]', 'null'], 'JSON arrays of strings')):
            with self.subTest(examples=examples):
                self.parsed['alternatives'][0]['outcomes'] = examples
                with self.assertRaisesRegex(ValueError, error):
                    analyze_api.validate_classification(self.parsed, self.bundle)

    def test_membership_guarantee_must_be_extracted(self):
        proposal = copy.deepcopy(self.parsed)
        proposal['alternatives'].pop()
        proposal['facts'][2]['kind'] = 'permission'
        with self.assertRaisesRegex(ValueError, 'source-backed one-name-per-entry guarantee'):
            analyze_api.validate_classification(proposal, self.bundle)


class TimeZoneOutcomeTest(unittest.TestCase):
    def setUp(self):
        document = TIME_ZONE_EVIDENCE / 'preparation/d800ae87c575969f0175.json'
        self.bundle = analyze_api.load_documentation(document)
        self.parsed = read_json(TIME_ZONE_EVIDENCE / 'classification/result.json')['parsed']

    def test_original_permutation_passes_current_gate(self):
        analyze_api.validate_classification(self.parsed, self.bundle)

    def test_rejects_id_substitution_even_when_the_array_length_matches(self):
        self.parsed['alternatives'][0]['outcomes'][1] = '["Europe/Paris","America/Los_Angeles","America/New_York"]'
        with self.assertRaisesRegex(ValueError, 'ID membership or multiplicity'):
            analyze_api.validate_classification(self.parsed, self.bundle)


if __name__ == '__main__':
    unittest.main()
