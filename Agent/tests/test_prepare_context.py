"""Real preparation checks: inventory grouping, support bypass, and source integrity."""
import sys as _sys, pathlib as _pathlib; _sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parents[1])); import project_paths  # noqa: E402
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
spec = importlib.util.spec_from_file_location('prepare_context', ROOT / 'prepare_context.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
JAVA = Path(os.environ.get('CONTEXT_TEST_JAVA_HOME', str(project_paths.JAVA_HOME)))
MAVEN = os.environ.get('CONTEXT_TEST_MAVEN', str(project_paths.MAVEN))
REPO = os.environ.get('CONTEXT_TEST_MAVEN_REPO', str(project_paths.MAVEN_REPO))

# Repeated resolved calls share a group; unresolved calls retain their identities.
base = dict(owner='Example', signature='f()', kind='method_invocation', method_name='f',
            parameter_types=[], resolved=True, file='Input.java', line=1, expression='a.f()')
a = dict(base, line=2)
u = dict(base, owner=None, signature=None, method_name=None, parameter_types=None, resolved=False)
g = m.group_calls([base, a, u, dict(u, expression='Missing.other()')])
assert len(g) == 3 and g[0]['call_count'] == 2
assert not m.support_decision({}, '', '', enabled=False)['skip']
assert m.support_decision({'owner':'Unknown'}, '', '')['status'] == 'coverage_unknown'

common = ['python3.11', str(ROOT / 'prepare_context.py'), '--source', str(ROOT / 'tests/context-fixture/DeclaredMethodsFixture.java'),
          '--java-home', str(JAVA), '--maven', MAVEN, '--offline', '--select', 'java.lang.Class.getDeclaredMethods()',
          '--main-class', 'DeclaredMethodsFixture', '--stage', 'implementation']
if REPO: common += ['--maven-repo', REPO]
with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    def run(name, *options):
        out = tmp / name
        subprocess.run(common + ['--output', str(out), *options], check=True, stdout=subprocess.DEVNULL)
        return out, json.loads((out / 'manifest.json').read_text())
    out, manifest = run('reconstruct', '--no-check-existing-support')
    assert manifest['baseline'] == 'passed' and manifest['llm_requests'] == 0
    groups = json.loads((out / 'groups.json').read_text())
    group = next(g for g in groups if g['canonical_name'] == 'java.lang.Class.getDeclaredMethods()')
    assert group['call_count'] == 2 and group['routing']['status'] == 'bypassed_for_reconstruction'
    assert len(manifest['bundles']) == 1
    bundle = json.loads((out / manifest['bundles'][0]['bundle']).read_text())
    docs = '\n'.join(x['text'] for x in bundle['documentation'])
    code = '\n'.join(x['text'] for x in bundle['implementation'])
    assert 'not sorted' in docs and 'getDeclaredMethods()' in code
    assert 'privateGetDeclaredMethods' in code and 'copyMethods' in code
    assert bundle['status'] == 'extracted_with_gaps' and not bundle['approved_for_generation']
    assert any(g['kind'] == 'native_boundary' for g in bundle['gaps'])
    assert 'call_sites' not in bundle['api']
    import hashlib
    for part in bundle['documentation'] + bundle['implementation']:
        path = Path(part['source_root']) / part['file']
        lines = path.read_text().splitlines()
        assert '\n'.join(lines[part['start_line']-1:part['end_line']]) == part['text']
        assert hashlib.sha256(part['text'].encode()).hexdigest() == part['sha256']
    _, checked = run('default-check')
    assert checked['settings']['check_existing_support'] is True and not checked['bundles']
    assert checked['group_statuses']['covered_for_audited_scope'] == 1
    limited, limited_manifest = run('limited', '--no-check-existing-support', '--max-chars', '100')
    limited_bundle = json.loads((limited / limited_manifest['bundles'][0]['bundle']).read_text())
    assert limited_bundle['status'] == 'context_unavailable'
    assert limited_bundle['budget']['included_chars'] <= 100
    assert any(g['kind'] == 'character_budget' for g in limited_bundle['gaps'])
    before = (limited / 'manifest.json').read_bytes()
    failed = subprocess.run(common + ['--output', str(limited)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    assert failed.returncode and (limited / 'manifest.json').read_bytes() == before
print('PASS: grouped calls, exact target, direct source/docs/helpers, native gaps, excerpt integrity, support default/bypass, budget, and overwrite protection')
