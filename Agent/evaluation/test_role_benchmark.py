import importlib.util
import pathlib
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('role_benchmark', pathlib.Path(__file__).with_name('role_benchmark.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class IsolationTests(unittest.TestCase):
 def test_assessment_sees_only_scenario_not_discovery_verdict(self):
  calls = {}
  def fake(endpoint, model, role, data, timeout):
   calls[role] = data
   parsed = {'alternatives':[{'id':'discovered','observation':'b','observations':['a','b'],'rationale':'secret rationale','verdict':'candidate'}]} if role == 'discovery' else {}
   return {'role':role,'status':'complete_unvalidated','parsed':parsed}
  data = {'api_identity':{},'scenario':{},'sources':[], 'supplied_alternatives':[{'id':'supplied','description':'change','expected':'candidate','rationale':'secret'}]}
  # Expected labels are rejected anywhere in the blind input.
  with tempfile.TemporaryDirectory() as d, patch.object(m, 'request', fake):
   with self.assertRaises(ValueError): m.run(data,'endpoint','model',1,pathlib.Path(d)/'out.json')
   del data['supplied_alternatives'][0]['expected']
   result=m.run(data,'endpoint','model',1,pathlib.Path(d)/'out.json')
  self.assertEqual(len(result['roles']),8)
  self.assertEqual(calls['assessment']['alternatives'],[{'id':'supplied','description':'change'},{'id':'discovered','observation':'b','observations':['a','b']}])
  self.assertNotIn('discovery',calls['assessment'])
  self.assertIn('discovery',calls['adjudication']['role_outputs'])

 def test_role_error_is_retained_and_reported(self):
  def fake(endpoint, model, role, data, timeout):
   if role == 'coverage': return {'role':role,'status':'error','error':'bad response','raw_response':'broken'}
   return {'role':role,'status':'complete_unvalidated','parsed':{}}
  data = {'api_identity':{},'scenario':{},'sources':[], 'supplied_alternatives':[]}
  with tempfile.TemporaryDirectory() as d, patch.object(m, 'request', fake):
   path=pathlib.Path(d)/'out.json'
   result=m.run(data,'endpoint','model',1,path)
   import json
   saved=json.loads(path.read_text())
  self.assertEqual(result['status'],'incomplete_requires_human_review')
  self.assertEqual(saved['roles'][1]['raw_response'],'broken')
  self.assertEqual(saved['roles'][1]['error'],'bad response')

if __name__ == '__main__': unittest.main()
