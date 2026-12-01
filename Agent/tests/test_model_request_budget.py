import concurrent.futures
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import model_request_budget


class ModelRequestBudgetTest(unittest.TestCase):
    def test_concurrent_reservations_share_the_same_cap(self):
        with tempfile.TemporaryDirectory() as folder:
            ledger = Path(folder) / 'ledger.json'
            ledger.write_text(json.dumps({'budget': 3, 'requests': []}))
            request = Path(folder) / 'request.json'
            request.write_text('{"model":"local-coder"}')

            def attempt(index):
                try:
                    model_request_budget.reserve(ledger, f'batch-{index}', request)
                except ValueError as error:
                    self.assertIn('budget exhausted', str(error))
                    return False
                return True

            with concurrent.futures.ThreadPoolExecutor(max_workers=8) as executor:
                self.assertEqual(sum(executor.map(attempt, range(8))), 3)
            entries = json.loads(ledger.read_text())['requests']
            self.assertEqual(len({entry['stage'] for entry in entries}), 3)
            self.assertEqual({entry['sha256'] for entry in entries},
                             {hashlib.sha256(request.read_bytes()).hexdigest()})


if __name__ == '__main__':
    unittest.main()
