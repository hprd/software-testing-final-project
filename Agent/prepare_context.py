#!/usr/bin/env python3
"""Prepare compiler inventories and bounded JavaParser source bundles; no LLM calls."""
import argparse
import collections
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import zipfile
import documentation_selection

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BACKEND = HERE / 'context-extractor'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n')


def group_calls(calls):
    grouped = {}
    for call in calls:
        key = (call['owner'], call['signature'], call['kind'])
        if not call['resolved']:
            key += (call['file'], call['line'], call['expression'])
        if key not in grouped:
            ident = hashlib.sha256(json.dumps(key).encode()).hexdigest()[:20]
            grouped[key] = {k: call.get(k) for k in ('owner', 'signature', 'kind', 'method_name', 'parameter_types')}
            grouped[key].update(id=ident, resolved=call['resolved'], call_count=0, call_sites=[])
        row = grouped[key]
        row['call_count'] += 1
        row['call_sites'].append({k: call[k] for k in ('file', 'line', 'expression')})
    return list(grouped.values())


def support_decision(group, java_version, source_hash, enabled=True):
    """Conservative initial filter: audited zero-argument Class array methods only."""
    if not enabled:
        return {'status': 'bypassed_for_reconstruction', 'skip': False}
    unknown = {'status': 'coverage_unknown', 'skip': False,
               'reason': 'Initial matcher only recognizes audited zero-argument java.lang.Class array selectors; other paths remain unassessed.'}
    if (group.get('owner') != 'java.lang.Class' or group.get('parameter_types') != []
            or group.get('kind') not in ('method_invocation', 'method_reference')):
        return unknown
    audit_file = ROOT / 'NonDex.wiki/verification/java11-results.json'
    audit = json.loads(audit_file.read_text())
    recorded = json.loads((ROOT / 'experiments/classifying-nondeterministic-specification/evidence/run-1/documentation/coverage.json').read_text())
    if source_hash != recorded['jdk_source_sha256'] or 'build 11.0.33+10' not in java_version:
        return dict(unknown, reason='Runtime/source archive does not match the audited JDK scope.')
    sources_audit = matching_sources_audit(audit)
    if sources_audit is None:
        return dict(unknown, reason='NonDex instrumentation sources match no recorded stock-equivalent audit.')
    name = group['method_name']
    selector = 'java/lang/Class.' + name
    direct = audit['direct_hook_methods'].get('java/lang/Class.class', [])
    if selector not in audit['standard_selectors'] or not any(re.search(r'\b' + re.escape(name) + r'\(\)', s) for s in direct):
        return unknown
    probes = [v.get('Class.' + name + '()') for k, v in audit['runs'].items() if k.startswith('patched-')]
    if not probes or not all(p and p['choices'] > 0 and p['membership_violations'] == 0 for p in probes):
        return unknown
    return {'status': 'covered_for_audited_scope', 'skip': True, 'dimension': 'permutation',
            'evidence': str(audit_file.relative_to(ROOT)), 'evidence_sha256': digest(audit_file),
            'nondex_sources_audit': str(sources_audit.relative_to(ROOT)), 'nondex_sources_audit_sha256': digest(sources_audit),
            'scope': 'Recorded direct Class array path on the exact audited JDK; additional dimensions unassessed.'}


STOCK_AUDIT_KEYS = ('registered_classes', 'standard_selectors', 'direct_hook_methods', 'runs')
SOURCE_AUDITS = ('NonDex.wiki/verification/java11-results.json', 'NonDex.wiki/verification/java11-registry-results.json')


def matching_sources_audit(stock):
    """Return the recorded audit whose compiled sources equal the current NonDex/ copy.

    NonDex/ is a tracked project copy (NonDex/LOCAL-COPY.md), not a submodule, so its
    identity is its source content. Besides the original stock audit, a rerun of the same
    verifier on the registry-enabled sources counts only if its stock coverage fields are
    identical to the stock audit's.
    """
    current = {str(p.relative_to(ROOT / 'NonDex')) for module in ('nondex-common', 'nondex-instrumentation')
               for p in (ROOT / 'NonDex' / module / 'src/main/java').rglob('*.java')}
    for name in SOURCE_AUDITS:
        path = ROOT / name
        if not path.is_file():
            continue
        recorded = json.loads(path.read_text())
        sources = recorded['compiled_sources_sha256']
        if (set(sources) == current and all(digest(ROOT / 'NonDex' / p) == h for p, h in sources.items())
                and all(recorded[k] == stock[k] for k in STOCK_AUDIT_KEYS)):
            return path
    return None


def extract_archive(archive, destination, owners):
    """Unpack relevant JDK modules, or a supplied dependency source archive."""
    roots = []
    with zipfile.ZipFile(archive) as z:
        names = set(z.namelist())
        is_jdk = 'java.base/module-info.java' in names
        modules = {'java.base'} if owners and is_jdk else set()
        if is_jdk:
            for owner in owners:
                parts = owner.split('.')
                for end in range(len(parts), 1, -1):
                    suffix = '/'.join(parts[:end]) + '.java'
                    modules.update(n.split('/')[0] for n in names if n.endswith('/' + suffix))
            roots = [destination / m for m in sorted(modules)]
        else:
            roots = [destination]
        for entry in z.infolist():
            if not entry.filename.endswith('.java'):
                continue
            relative = PurePosixPath(entry.filename)
            if relative.is_absolute() or '..' in relative.parts:
                raise ValueError('Unsafe source archive entry: ' + entry.filename)
            if is_jdk and relative.parts[0] not in modules:
                continue
            file = destination.joinpath(*relative.parts)
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_bytes(z.read(entry))
    return roots


def tree_digest(root, suffix):
    entries = [(str(p.relative_to(root)), digest(p)) for p in sorted(root.rglob('*' + suffix)) if p.is_file()]
    return hashlib.sha256(json.dumps(entries).encode()).hexdigest()


def validate_excerpts(bundle, roots):
    for part in bundle.get('documentation', []) + bundle.get('implementation', []) + bundle.get('documentation_candidates', []):
        idx = part['source_root_index']
        if not isinstance(idx, int) or not 0 <= idx < len(roots):
            raise ValueError('Invalid excerpt origin')
        path = (roots[idx] / part['file']).resolve(strict=True)
        if not path.is_relative_to(roots[idx].resolve()):
            raise ValueError('Excerpt outside source roots')
        lines = path.read_text().splitlines()
        text = '\n'.join(lines[part['start_line'] - 1:part['end_line']])
        if text != part['text'] or hashlib.sha256(text.encode()).hexdigest() != part['sha256']:
            raise ValueError('Excerpt/source integrity mismatch')
        part['source_root'] = str(roots[idx])


def cache_fingerprint(config, roots, java, backend_hash, jars):
    value = {k: config[k] for k in ('stage', 'target', 'max_depth', 'max_nodes', 'max_chars')}
    value['return_path_only'] = config.get('return_path_only', False)
    if config['stage'] == 'documentation':
        value['documentation_selector'] = digest(Path(documentation_selection.__file__))
    value.update(source_trees=[tree_digest(r, '.java') for r in roots], runtime_release=digest(java / 'release'),
                 backend=backend_hash, jars=jars,
                 classpath=[digest(Path(x)) if Path(x).is_file() else tree_digest(Path(x), '.class') for x in config['classpath']])
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def load_cached(path, roots):
    cached = json.loads(path.read_text())
    serialized = json.dumps(cached['bundle'], sort_keys=True).encode()
    if hashlib.sha256(serialized).hexdigest() != cached['bundle_sha256']:
        raise ValueError('Cache payload hash mismatch')
    old_roots = cached['source_roots']
    def rebase(value, key=None):
        if key == 'text':
            return value
        if isinstance(value, dict):
            return {k: rebase(v, k) for k, v in value.items()}
        if isinstance(value, list):
            return [rebase(v) for v in value]
        if isinstance(value, str):
            for old, new in zip(old_roots, roots):
                value = value.replace(old, str(new))
        return value
    bundle = rebase(cached['bundle'])
    validate_excerpts(bundle, roots)
    return bundle


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source', type=Path, action='append', required=True, help='Input Java file; repeat for multiple files')
    p.add_argument('--source-root', type=Path, action='append', default=[], help='Project source root for dependency resolution')
    p.add_argument('--source-archive', type=Path, action='append', default=[], help='Explicit matching dependency source JAR/ZIP; no automatic downloading')
    p.add_argument('--classpath-file', type=Path, help='Explicit build classpath, one platform-separated line; defaults to no external dependencies')
    p.add_argument('--java-home', type=Path, required=True)
    p.add_argument('--maven', type=Path, default=Path('mvn'))
    p.add_argument('--maven-repo', type=Path)
    p.add_argument('--offline', action='store_true', help='Require backend dependencies to be cached')
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--stage', choices=['documentation', 'implementation'], default='documentation')
    p.add_argument('--return-path-only', action='store_true', help='Implementation mode: defer non-return entry-point dependency bodies')
    p.add_argument('--cache-dir', type=Path, help='Validated extraction cache; no model verdicts are cached here')
    p.add_argument('--select', action='append', default=[], help='Exact owner.method(erased parameter types), repeatable')
    p.add_argument('--check-existing-support', action=argparse.BooleanOptionalAction, default=True)
    p.add_argument('--main-class', help='Compile and run the input as an unperturbed baseline; without this only compilation is checked')
    p.add_argument('--max-depth', type=int, default=2)
    p.add_argument('--max-nodes', type=int, default=24)
    p.add_argument('--max-chars', type=int, help='Character cap; default 24000 for documentation, 80000 for implementation')
    a = p.parse_args(argv)
    if a.max_chars is None:
        a.max_chars = 24000 if a.stage == 'documentation' else 80000
    if a.max_depth < 0 or a.max_nodes < 1 or a.max_chars < 1:
        p.error('Depth must be nonnegative; node and character limits must be positive')
    sources = [x.resolve(strict=True) for x in a.source]
    roots = list(dict.fromkeys([x.resolve(strict=True) for x in a.source_root] or [x.parent for x in sources]))
    java = a.java_home.resolve(strict=True)
    src_zip = java / 'lib/src.zip'
    source_hash = digest(src_zip)
    cp = a.classpath_file.read_text().strip().split(os.pathsep) if a.classpath_file else []
    cp = [str(Path(x).resolve(strict=True)) for x in cp if x]
    archives = [src_zip] + [x.resolve(strict=True) for x in a.source_archive]
    out = a.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    env = os.environ.copy()
    env['JAVA_HOME'] = str(java)
    env['PATH'] = str(java / 'bin') + os.pathsep + env.get('PATH', '')
    for key in ('JAVA_TOOL_OPTIONS', '_JAVA_OPTIONS', 'JDK_JAVA_OPTIONS', 'MAVEN_OPTS'):
        env.pop(key, None)
    manifest = {'schema_version': 1, 'status': 'in_progress', 'llm_requests': 0,
                'wrapper_sha256': digest(Path(__file__)), 'scanner_sha256': digest(HERE / 'src/Inventory.java'),
                'settings': {'stage': a.stage, 'check_existing_support': a.check_existing_support, 'select': a.select,
                             'max_depth': a.max_depth, 'max_nodes': a.max_nodes, 'max_chars': a.max_chars},
                'sources': [{'path': str(x), 'sha256': digest(x)} for x in sources],
                'source_archives': [{'path': str(x), 'sha256': digest(x)} for x in archives],
                'classpath': [{'path': x, 'sha256': digest(Path(x)) if Path(x).is_file() else None} for x in cp],
                'limitations': ['Static inventory and bounded source context are not complete runtime coverage.',
                                 'No automatic dependency source downloads or validated implementation cache.',
                                 'Linked/inherited contract and dispatch closure remain unverified.',
                                 'No semantic acceptance or LLM-ready token-budget claim.']}
    write(out / 'manifest.json', manifest)
    def run(label, command, check=True):
        r = subprocess.run(list(map(str, command)), env=env, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        (out / (label + '.stdout.log')).write_text(r.stdout)
        (out / (label + '.stderr.log')).write_text(r.stderr)
        manifest.setdefault('commands', []).append({'stage': label, 'argv': list(map(str, command)), 'exit_code': r.returncode})
        write(out / 'manifest.json', manifest)
        if check and r.returncode:
            raise RuntimeError(label + ' failed; see saved logs')
        return r
    try:
        version = run('java-version', [java / 'bin/java', '-version']).stderr
        manifest['java_version'] = version
        if 'version "11.' not in version:
            raise ValueError('This first backend milestone supports Java 11 source/runtime only')
        baseline = out / 'baseline-classes'; baseline.mkdir()
        run('compile-input', [java / 'bin/javac', '-proc:none', '-d', baseline, '-classpath', os.pathsep.join(cp),
                              '-sourcepath', os.pathsep.join(map(str, roots)), *sources])
        if a.main_class:
            run('baseline', [java / 'bin/java', '-cp', os.pathsep.join([str(baseline)] + cp), a.main_class])
        manifest['baseline'] = 'passed' if a.main_class else 'compilation_only'
        scanner = out / 'scanner-classes'; scanner.mkdir()
        run('compile-scanner', [java / 'bin/javac', '-d', scanner, HERE / 'src/Inventory.java'])
        (out / 'input-files.txt').write_text('\n'.join(map(str, sources)) + '\n')
        r = run('inventory', [java / 'bin/java', '-cp', scanner, 'Inventory', out / 'input-files.txt',
                             os.pathsep.join([str(baseline)] + cp), os.pathsep.join(map(str, roots))])
        calls = [json.loads(line) for line in r.stdout.splitlines() if line.strip()]
        (out / 'calls.jsonl').write_text(''.join(json.dumps(x) + '\n' for x in calls))
        if re.search(r'compiler_errors=[1-9]', r.stderr):
            raise RuntimeError('Compiler attribution errors; see inventory diagnostics')
        groups = group_calls(calls)
        for g in groups:
            name = str(g['owner']) + '.' + str(g['method_name']) + '(' + ','.join(g['parameter_types'] or []) + ')'
            g['canonical_name'] = name
            g['routing'] = (support_decision(g, version, source_hash, a.check_existing_support)
                            if g['resolved'] else {'status': 'unresolved', 'skip': False})
            g['selected'] = (not a.select or name in a.select) and g['resolved'] and not g['routing']['skip']
        write(out / 'groups.json', groups)
        missing = set(a.select) - {g['canonical_name'] for g in groups}
        if missing:
            raise ValueError('Selected APIs not found in inventory: ' + ', '.join(sorted(missing)))
        selected = [g for g in groups if g['selected']]
        context_roots = roots[:]
        for i, archive in enumerate(archives):
            context_roots += extract_archive(archive, out / 'source-archives' / str(i), [g['owner'] for g in selected])
        if selected:
            build = [a.maven, '-B', '-ntp'] + (['-o'] if a.offline else [])
            if a.maven_repo:
                build += ['-Dmaven.repo.local=' + str(a.maven_repo.resolve())]
            build += ['-f', BACKEND / 'pom.xml', 'compile', 'org.apache.maven.plugins:maven-dependency-plugin:3.8.1:build-classpath', '-Dmdep.outputFile=target/classpath.txt']
            run('build-backend', build)
            backend_cp = str(BACKEND / 'target/classes') + os.pathsep + (BACKEND / 'target/classpath.txt').read_text().strip()
            manifest['backend_jars'] = [{'name': Path(x).name, 'sha256': digest(Path(x))} for x in backend_cp.split(os.pathsep)[1:]]
            manifest['backend_sources'] = {x.name: digest(x) for x in sorted((BACKEND / 'src/main/java').glob('*.java'))}
            manifest['backend_source_sha256'] = hashlib.sha256(json.dumps(manifest['backend_sources'], sort_keys=True).encode()).hexdigest()
        bundles = out / 'bundles'; bundles.mkdir()
        outcomes = []
        for g in selected:
            target = {k: g[k] for k in ('id', 'owner', 'signature', 'kind', 'method_name', 'parameter_types')}
            config = dict(return_path_only=a.return_path_only, stage=a.stage, target=target, source_roots=list(map(str, context_roots)), classpath=cp,
                          max_depth=a.max_depth, max_nodes=a.max_nodes, max_chars=a.max_chars)
            request = out / (g['id'] + '.request.json'); write(request, config)
            dest = bundles / (g['id'] + '.json')
            cached_path = None
            cache_status = 'disabled'
            if a.cache_dir:
                a.cache_dir.mkdir(parents=True, exist_ok=True)
                key = cache_fingerprint(config, context_roots, java, manifest['backend_source_sha256'], manifest['backend_jars'])
                cached_path = a.cache_dir / (key + '.json')
                if cached_path.exists():
                    try:
                        bundle = load_cached(cached_path, context_roots)
                        if bundle.get('api') != target or bundle.get('stage') != a.stage:
                            raise ValueError('Cache target/stage mismatch')
                        cache_status = 'hit'
                    except (ValueError, KeyError, TypeError, OSError) as error:
                        cache_status = 'invalid_preserved'
                        manifest.setdefault('cache_errors', []).append(str(error))
                else:
                    cache_status = 'miss'
            if cache_status != 'hit':
                run('context-' + g['id'], [java / 'bin/java', '-Xmx2g', '-cp', backend_cp, 'ApiContext', request, dest])
                bundle = json.loads(dest.read_text())
                if a.stage == 'documentation':
                    bundle = documentation_selection.select_documentation(bundle)
                validate_excerpts(bundle, context_roots)
                if cached_path is not None and not cached_path.exists():
                    write(cached_path, {'source_roots': list(map(str, context_roots)), 'bundle': bundle,
                                        'bundle_sha256': hashlib.sha256(json.dumps(bundle, sort_keys=True).encode()).hexdigest()})
            if a.stage == 'documentation' and bundle.get('implementation'):
                raise ValueError('Documentation stage unexpectedly included implementation')
            bundle['cache'] = {'status': cache_status}

            bundle['provenance'] = {'java_version': manifest['java_version'], 'jdk_source_sha256': source_hash, 'input_source_hashes': manifest['sources'],
                                    'source_archive_hashes': manifest['source_archives'], 'backend_source_sha256': manifest['backend_source_sha256']}
            if a.stage == 'documentation':
                bundle['provenance']['documentation_selector_sha256'] = digest(Path(documentation_selection.__file__))
                manifest['documentation_selector_sha256'] = bundle['provenance']['documentation_selector_sha256']
            write(dest, bundle)
            outcomes.append({'api': g['canonical_name'], 'bundle': str(dest.relative_to(out)), 'status': bundle['status'],
                             'stage': a.stage, 'cache': cache_status, 'documentation_excerpts': len(bundle['documentation']), 'implementation_excerpts': len(bundle['implementation']), 'gaps': len(bundle['gaps'])})
        manifest.update(status='preparation_complete', calls=len(calls), groups=len(groups), bundles=outcomes,
                        group_statuses=dict(collections.Counter(g['routing']['status'] for g in groups)))
        print(json.dumps({'calls': len(calls), 'groups': len(groups), 'bundles': outcomes, 'llm_requests': 0}, indent=2))
    except Exception as e:
        manifest.update(status='error', error=str(e))
        raise
    finally:
        manifest['artifacts'] = {str(f.relative_to(out)): digest(f) for f in out.rglob('*')
                                 if f.is_file() and f.suffix in ('.json', '.jsonl', '.log') and f.name != 'manifest.json'}
        write(out / 'manifest.json', manifest)


if __name__ == '__main__':
    main()
