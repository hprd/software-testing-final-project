"""Admission and real-bytecode rejection checks for external composition."""
import argparse
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import extension_registry as registry
import subprocess

PINNED=registry.read(registry.ROOT/'Agent/contracts/extensions/CLASS-ORDERING.example.json')['nondex_revision']
HEAD=subprocess.check_output(['git','-C',str(registry.ROOT/'NonDex'),'rev-parse','HEAD'],text=True).strip()
# The v1 companion is deliberately bound to unchanged pinned NonDex. The project
# submodule now points at the registry-enabled fork; check out the pinned revision
# in NonDex/ to rerun this historical suite (see Agent/README.md).
requires_pinned=unittest.skipUnless(HEAD==PINNED,'v1 companion requires NonDex at '+PINNED[:7]+', found '+HEAD[:7])


@requires_pinned
class RegistryAdmissionTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder=Path(self.tmp.name)
        original=registry.ROOT/'Agent/contracts/extensions/CLASS-ORDERING.example.json'
        self.record=registry.read(original)
        entry=self.record['entries'][0]
        for row in [entry['behavior']['source'],*[v for v in entry['evidence'].values() if isinstance(v,dict)]]:
            row['path']=str((original.parent/row['path']).resolve())

    def resolve(self):
        path=self.folder/'registry.json';registry.write(path,self.record)
        return registry.resolve_registry(path,registry.DEFAULT_HOME,[self.record['entries'][0]['id']])

    def test_reviewed_disabled_entry_resolves(self):
        _,entries=self.resolve()
        self.assertEqual(len(entries),1)
        self.assertEqual(entries[0]['artifacts']['source']['sha256'],self.record['entries'][0]['behavior']['source']['sha256'])

    def test_rejects_stale_source(self):
        self.record['entries'][0]['behavior']['source']['sha256']='0'*64
        with self.assertRaisesRegex(ValueError,'Artifact changed'):self.resolve()

    def test_rejects_hash_valid_but_unbound_review(self):
        entry=self.record['entries'][0];row=entry['evidence']['source_review']
        review=registry.read(row['path']);review['transformation_sha256']='0'*64
        path=self.folder/'review.json';registry.write(path,review)
        row.update(registry.identity(path))
        with self.assertRaisesRegex(ValueError,'Unbound'):self.resolve()

    def test_rejects_implicit_production_admission(self):
        self.record['entries'][0]['enabled']=True
        with self.assertRaisesRegex(ValueError,'staged'):self.resolve()

    def test_rejects_prefix_without_package_boundary(self):
        self.record['entries'][0]['guard']['receiver_name_prefix']='orderfixture'
        with self.assertRaisesRegex(ValueError,'package boundary'):self.resolve()

    def test_rejects_wrong_helper_signature(self):
        self.record['entries'][0]['behavior']['descriptor']='()V'
        with self.assertRaisesRegex(ValueError,'signature'):self.resolve()

    def test_rejects_receiver_type_without_guard_template(self):
        self.record['entries'][0]['target']['owner']='java/io/File'
        with self.assertRaisesRegex(ValueError,'receiver-name guard'):self.resolve()

    def test_rejects_duplicate_id(self):
        self.record['entries'].append(copy.deepcopy(self.record['entries'][0]))
        with self.assertRaisesRegex(ValueError,'Duplicate'):self.resolve()

    def test_rejects_tampered_plan(self):
        path=self.folder/'plan.json'
        registry.write(path,dict(status='staged_plan_ready',fingerprint='0'*64))
        with self.assertRaisesRegex(ValueError,'fingerprint'):
            registry.build(argparse.Namespace(plan=path,output=self.folder/'build'))


@requires_pinned
class BytecodeCompositionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory();cls.out=Path(cls.tmp.name)
        cls.cp,_=registry.prepare_tools(registry.DEFAULT_HOME,registry.DEFAULT_ASM,cls.out/'tool')
        cls.stock=cls.out/'stock.jar'
        registry.run(cls.out,'stock',[registry.DEFAULT_HOME/'bin/java','-cp',str(registry.DEFAULT_INSTR)+':'+str(registry.DEFAULT_RUNTIME),
            'edu.illinois.nondex.instr.Main',cls.stock])

    @classmethod
    def tearDownClass(cls):cls.tmp.cleanup()

    def compose(self,policy,count=1,descriptor='()[Ljava/lang/reflect/Method;'):
        return registry.run(self.out,self._testMethodName,[registry.DEFAULT_HOME/'bin/java','-cp',self.cp,
            'RegistryInstrumenter','compose',self.stock,'java/lang/Class','getDeclaredMethods',descriptor,
            policy,'edu/illinois/nondex/extensions/runtime/TestAdapter',str(count),self.out/(self._testMethodName+'.class')])

    def test_exact_replacement_preserves_other_methods(self):
        result=json.loads(self.compose('replace_exact_stock_hook').strip().splitlines()[-1])
        self.assertEqual(result['extension_hooks'],1)
        self.assertEqual(result['remaining_stock_hooks'],0)
        self.assertGreater(result['unrelated_methods_verified'],100)

    def test_uncovered_policy_rejects_stock_overlap(self):
        with self.assertRaises(RuntimeError):self.compose('add_uncovered')
        self.assertIn('Stock overlap',(self.out/(self._testMethodName+'.log')).read_text())

    def test_hook_count_mismatch_is_rejected(self):
        with self.assertRaises(RuntimeError):self.compose('replace_exact_stock_hook',2)
        self.assertIn('Return-hook count mismatch',(self.out/(self._testMethodName+'.log')).read_text())

    def test_wrong_overload_is_rejected(self):
        with self.assertRaises(RuntimeError):self.compose('replace_exact_stock_hook',descriptor='()[Ljava/lang/Object;')
        self.assertIn('Exact target method count: 0',(self.out/(self._testMethodName+'.log')).read_text())


if __name__=='__main__':unittest.main()
