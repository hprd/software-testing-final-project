#!/usr/bin/env python3
"""Admission and determinism tests for the registry composer in the NonDex fork.

Runs the fork's real ComposeMain against the real stock instrumentation and
tampered copies of REGISTRY.json. Requires the built fork JARs and the pinned
Java 11 runtime (see Agent/nondex_registry.py); no model calls.
"""
import copy
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from nondex_registry import INSTR, RUNTIME  # noqa: E402
from extension_registry import DEFAULT_HOME  # noqa: E402

DEFAULT_HOME = Path(os.environ.get('CONTEXT_TEST_JAVA_HOME', str(DEFAULT_HOME)))

REGISTRY = Path(__file__).resolve().parents[1] / 'contracts/extensions/REGISTRY.json'
CP = os.pathsep.join(map(str, [INSTR, RUNTIME]))


def java(*args):
    env = {k: v for k, v in os.environ.items() if k not in ('JAVA_TOOL_OPTIONS', '_JAVA_OPTIONS', 'JDK_JAVA_OPTIONS')}
    return subprocess.run([str(DEFAULT_HOME / 'bin/java'), '-cp', CP, *map(str, args)], env=env,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=300)


class ComposerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix='nondex-registry-test-'))
        cls.stock = cls.tmp / 'stock.jar'
        result = java('edu.illinois.nondex.instr.Main', cls.stock)
        assert result.returncode == 0, result.stdout
        cls.base = json.loads(REGISTRY.read_text())

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp)

    def compose(self, registry, candidates, name):
        folder = self.tmp / name
        folder.mkdir()
        path = folder / 'REGISTRY.json'
        # Keep payload paths resolvable: copy payload JARs alongside.
        shutil.copytree(REGISTRY.parent / 'payloads', folder / 'payloads', ignore=shutil.ignore_patterns('src'))
        path.write_text(json.dumps(registry))
        return java('edu.illinois.nondex.instr.registry.ComposeMain', path, self.stock, folder / 'out', ','.join(candidates))

    def entry(self, registry, entry_id):
        return next(e for e in registry['entries'] if e['id'] == entry_id)

    def assertRejected(self, mutate, candidates, needle, name):
        registry = copy.deepcopy(self.base)
        mutate(registry)
        result = self.compose(registry, candidates, name)
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn(needle, result.stdout)

    def test_composes_new_entries_and_preserves_stock(self):
        result = self.compose(self.base, ['hashtable-keys-reversal-v1', 'files-list-first-pair-swap-v1'], 'ok')
        self.assertEqual(result.returncode, 0, result.stdout)
        out = Path(result.stdout.strip().splitlines()[-1])
        manifest = json.loads((out / 'manifest.json').read_text())
        self.assertEqual(manifest['untouched_stock_entries'], 31)
        with zipfile.ZipFile(self.stock) as stock, zipfile.ZipFile(out / 'nondex-instr.jar') as composed:
            for name in stock.namelist():
                self.assertEqual(stock.read(name), composed.read(name), name)
            names = set(composed.namelist())
        self.assertIn('java/util/Hashtable.class', names)
        self.assertIn('java/nio/file/Files.class', names)
        self.assertIn('java/util/HashtableKeysOrder.class', names)

    def test_deterministic_and_reused(self):
        first = self.compose(self.base, ['hashtable-keys-reversal-v1'], 'det-a')
        second = self.compose(self.base, ['hashtable-keys-reversal-v1'], 'det-b')
        a = Path(first.stdout.strip().splitlines()[-1]) / 'nondex-instr.jar'
        b = Path(second.stdout.strip().splitlines()[-1]) / 'nondex-instr.jar'
        self.assertEqual(a.parent.name, b.parent.name)
        self.assertEqual(hashlib.sha256(a.read_bytes()).hexdigest(), hashlib.sha256(b.read_bytes()).hexdigest())
        again = java('edu.illinois.nondex.instr.registry.ComposeMain', a.parents[2] / 'REGISTRY.json', self.stock,
                     a.parents[1], 'hashtable-keys-reversal-v1')
        self.assertEqual(again.returncode, 0, again.stdout)
        self.assertIn('Reusing composed registry instrumentation', again.stdout)

    def test_disabled_entries_need_explicit_candidate(self):
        result = self.compose(self.base, [], 'none')
        self.assertEqual(result.returncode, 0, result.stdout)
        manifest = json.loads((Path(result.stdout.strip().splitlines()[-1]) / 'manifest.json').read_text())
        self.assertEqual(manifest['entries'], [])

    def test_rejects_unknown_candidate(self):
        self.assertRejected(lambda r: None, ['missing-entry'], 'Unknown registry candidates', 'unknown')

    def test_rejects_schema(self):
        self.assertRejected(lambda r: r.update(schema_version='external-nondex-registry-design-1'),
                            [], 'Unsupported registry schema', 'schema')

    def test_rejects_jdk_mismatch(self):
        self.assertRejected(lambda r: r['compatibility'].update(modules_sha256='0' * 64), [],
                            'compatibility mismatch', 'jdk')

    def test_rejects_payload_hash_mismatch(self):
        def mutate(r):
            self.entry(r, 'hashtable-keys-reversal-v1')['behavior']['artifact']['sha256'] = '0' * 64
        self.assertRejected(mutate, ['hashtable-keys-reversal-v1'], 'payload artifact hash mismatch', 'payload')

    def test_rejects_wrong_overload(self):
        def mutate(r):
            self.entry(r, 'hashtable-keys-reversal-v1')['target']['descriptor'] = '()Ljava/util/Set;'
        self.assertRejected(mutate, ['hashtable-keys-reversal-v1'], 'payload must be a static transform', 'overload')

    def test_rejects_missing_method(self):
        def mutate(r):
            e = self.entry(r, 'hashtable-keys-reversal-v1')
            e['target']['name'] = 'keysMissing'
        self.assertRejected(mutate, ['hashtable-keys-reversal-v1'], 'exact target method count 0', 'missing')

    def test_rejects_wrong_return_count(self):
        def mutate(r):
            self.entry(r, 'hashtable-keys-reversal-v1')['hook']['expected_return_hooks'] = 2
        self.assertRejected(mutate, ['hashtable-keys-reversal-v1'], 'return-hook count', 'returns')

    def test_rejects_wrong_invocation_kind(self):
        def mutate(r):
            self.entry(r, 'files-list-first-pair-swap-v1')['target']['invocation'] = 'instance'
        self.assertRejected(mutate, ['files-list-first-pair-swap-v1'], 'declared invocation kind', 'invocation')

    def test_rejects_unknown_guard(self):
        def mutate(r):
            self.entry(r, 'hashtable-keys-reversal-v1')['guard']['caller_test_name'] = 'StreamsTest'
        self.assertRejected(mutate, ['hashtable-keys-reversal-v1'], 'unknown guard', 'guard')

    def test_rejects_implicit_stock_overlap(self):
        def mutate(r):
            self.entry(r, 'class-declared-methods-reversal-v1')['stock_conflict']['policy'] = 'add_uncovered'
        self.assertRejected(mutate, ['class-declared-methods-reversal-v1'], 'stock overlap requires explicit', 'overlap')

    def test_rejects_replacement_without_stock_hook(self):
        def mutate(r):
            self.entry(r, 'hashtable-keys-reversal-v1')['stock_conflict']['policy'] = 'replace_exact_stock_hook'
        self.assertRejected(mutate, ['hashtable-keys-reversal-v1'], 'stock replacement requires a reference-array', 'replace')

    def test_rejects_two_entries_for_one_method(self):
        self.assertRejected(lambda r: None, ['class-declared-methods-reversal-v1',
                                             'class-declared-methods-reversal-commons-lang-v1'],
                            'one extension per exact method', 'conflict')

    def test_rejects_prefix_without_package_boundary(self):
        def mutate(r):
            self.entry(r, 'class-declared-methods-reversal-v1')['guard']['receiver_name_prefix'] = 'orderfixture'
        self.assertRejected(mutate, ['class-declared-methods-reversal-v1'], 'package boundary', 'prefix')

    def test_rejects_payload_colliding_with_jdk(self):
        registry = copy.deepcopy(self.base)
        b = self.entry(registry, 'hashtable-keys-reversal-v1')['behavior']
        folder = self.tmp / 'collision'
        folder.mkdir()
        original = REGISTRY.parent / b['artifact']['path']
        tampered = folder / 'tampered.jar'
        with zipfile.ZipFile(original) as src, zipfile.ZipFile(tampered, 'w') as dst:
            for name in src.namelist():
                dst.writestr(name, src.read(name))
            dst.writestr('java/util/Collections.class', src.read('java/util/HashtableKeysOrder.class'))
        b['artifact'] = dict(path='tampered.jar', sha256=hashlib.sha256(tampered.read_bytes()).hexdigest())
        path = folder / 'REGISTRY.json'
        path.write_text(json.dumps(registry))
        result = java('edu.illinois.nondex.instr.registry.ComposeMain', path, self.stock, folder / 'out',
                      'hashtable-keys-reversal-v1')
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn('payload entry collides', result.stdout)


if __name__ == '__main__':
    unittest.main()
