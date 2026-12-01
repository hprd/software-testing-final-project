import importlib.util
import pathlib
import unittest

spec=importlib.util.spec_from_file_location('loop',pathlib.Path(__file__).with_name('run_loop.py'))
loop=importlib.util.module_from_spec(spec);spec.loader.exec_module(loop)

class ScoreTests(unittest.TestCase):
 def test_missing_duplicates_and_quotes_are_reported(self):
  cases=[{'id':'a','text':'The result is always empty.','reference_kind':'guarantee'}, {'id':'b','text':'Order is not guaranteed.','reference_kind':'no_guarantee'}]
  out=loop.assess({'items':[{'id':'a','kind':'guarantee','quote':'invented quote','conditions':'when applicable'},{'id':'b','kind':'no_guarantee','quote':'Order is not guaranteed.','conditions':'always'},{'id':'b','kind':'no_guarantee','quote':'Order is not guaranteed.','conditions':'always'}]},cases)
  self.assertEqual(1,out['matches']);self.assertEqual(0,out['quote_valid']);self.assertEqual(['b'],out['missing'])
 def test_invalid_schema_cannot_look_complete(self):
  out=loop.assess({},[{'id':'a','text':'text','reference_kind':'guarantee'}])
  self.assertEqual('invalid_schema',out['status']);self.assertEqual(['a'],out['missing'])

if __name__=='__main__':unittest.main()
