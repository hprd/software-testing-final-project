import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from extraction_probe import canonicalize, validate

class ProbeTests(unittest.TestCase):
 def test_canonical_mapping_is_reversible_for_retained_characters(self):
  original='/**\n * Alpha\n * Beta\n */'
  clean,offsets=canonicalize(original)
  self.assertEqual(clean,''.join(original[i] for i in offsets))
  self.assertIn('Alpha\nBeta',clean)
 def test_checks_quotes_and_coverage(self):
  sources=[{'id':'a','text':'This is the exact source.'},{'id':'b','text':'A second source is here.'}]
  response={'statements':[{'source_id':'a','quote':'This is the exact source.','category':'obligation','claim':'a claim','condition':''}], 'unprocessed_source_ids':[],'unknowns':[]}
  self.assertIn('sources without statements: b',validate(response,sources))
  response['statements'].append({'source_id':'b','quote':'invented quote','category':'obligation','claim':'claim','condition':''})
  self.assertIn('statement 1: invalid quotation',validate(response,sources))
  response['statements'][1]['quote']='A second source is here.'
  self.assertEqual([],validate(response,sources))

if __name__=='__main__':unittest.main()
