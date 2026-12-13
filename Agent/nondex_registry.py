#!/usr/bin/env python3
"""Drive the registry support built into the project's NonDex fork.

NonDex (branch ``registry-extensions``) owns only the generic mechanism: it reads
``nondex-registry-1`` files, composes selected entries with stock instrumentation,
and dispatches seeded choices at runtime. This script owns the project side:

* ``package``: compile an entry's reviewed payload sources into a deterministic JAR
  and record its hash in the registry.
* ``compose``: build stock instrumentation with the fork and call NonDex's own
  composer (``ComposeMain``), recording identities.
* ``validate-class``: rerun the 23-case Class reconstruction suite against the
  NonDex-composed artifact.
* ``validate-entry``: run the Hashtable / Files.list control suites.

No model calls. The earlier v1 companion (``extension_registry.py``) and its
evidence are preserved unchanged as the pinned-NonDex route.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import zipfile

from extension_registry import DEFAULT_HOME, ROOT, TOOLS, identity, read, run, sha, write

VERSION = 'nondex-registry-driver-1'
NONDEX = ROOT / 'NonDex'
FORK_VERSION = '2.2.5-registry-SNAPSHOT'
INSTR = NONDEX / 'nondex-instrumentation/target' / f'nondex-instrumentation-{FORK_VERSION}.jar'
RUNTIME = NONDEX / 'nondex-common/target' / f'nondex-common-{FORK_VERSION}.jar'
EXPORTS = ['--add-exports', 'java.base/edu.illinois.nondex.common=ALL-UNNAMED',
           '--add-exports', 'java.base/edu.illinois.nondex.shuffling=ALL-UNNAMED',
           '--add-exports', 'java.base/edu.illinois.nondex.extensions=ALL-UNNAMED']
CLASS_TARGET = {'module': 'java.base', 'owner': 'java/lang/Class', 'name': 'getDeclaredMethods',
                'descriptor': '()[Ljava/lang/reflect/Method;', 'invocation': 'instance'}


UPSTREAM_BASE = 'f1f407ce3e026f597567e7d96ee08cb08875690f'


def nondex_identity():
    """Identify the tracked NonDex project copy (NonDex/LOCAL-COPY.md).

    NonDex is no longer a submodule, so its identity is the main-project commit,
    whether NonDex/ has uncommitted tracked changes, and a digest over the
    working-tree content of every tracked NonDex file.
    """
    def out(*args):
        return subprocess.check_output(['git', '-c', f'safe.directory={ROOT}', '-C', str(ROOT), *args], text=True)
    digest = hashlib.sha256()
    for name in sorted(out('ls-files', '-z', '--', 'NonDex').split('\0')):
        if not name:
            continue
        path = ROOT / name
        data = os.readlink(path).encode() if path.is_symlink() else path.read_bytes()
        digest.update(name.encode() + b'\0' + hashlib.sha256(data).digest())
    return dict(kind='tracked_project_copy', upstream_base=UPSTREAM_BASE, project_commit=out('rev-parse', 'HEAD').strip(),
                tracked_changes=bool(out('status', '--porcelain', '--untracked-files=no', '--', 'NonDex').strip()),
                content_sha256=digest.hexdigest())


def entry_of(registry, entry_id):
    for e in registry['entries']:
        if e['id'] == entry_id:
            return e
    raise ValueError('Unknown registry entry: ' + entry_id)


def zip_write(path, entries):
    with zipfile.ZipFile(path, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for name, data in sorted(entries.items()):
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, data)


def package(a):
    path = a.registry.resolve()
    registry = read(path)
    e = entry_of(registry, a.entry)
    b = e['behavior']
    home = a.java_home.resolve()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        roots, files = [], []
        for row in b['sources']:
            src = (path.parent / row['path']).resolve()
            digest = sha(src)
            if row.get('sha256') not in (None, digest):
                raise ValueError('Reviewed payload source changed: ' + str(src))
            row['sha256'] = digest
            text = src.read_text()
            pkg = re.search(r'^package\s+([\w.]+);', text, re.M)[1]
            root = src.parents[len(pkg.split('.'))]
            roots.append(str(root))
            files.append(src)
        classes = tmp / 'classes'
        run(tmp, 'javac', [home / 'bin/javac', '-Xlint:-options', '--patch-module',
                           'java.base=' + os.pathsep.join(sorted(set(roots))), '-d', classes, *files])
        built = {str(p.relative_to(classes)): p.read_bytes() for p in sorted(classes.rglob('*.class'))}
        if b['owner'] + '.class' not in built:
            raise ValueError('Payload owner not produced: ' + b['owner'])
        out = (path.parent / b['artifact']['path']).resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        zip_write(out, built)
    b['artifact']['sha256'] = sha(out)
    path.write_text(json.dumps(registry, indent=2) + '\n')
    print(json.dumps(dict(entry=a.entry, artifact=str(out), sha256=b['artifact']['sha256'], classes=sorted(built))))


def compose(a):
    out = a.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    home = a.java_home.resolve()
    result = dict(status='in_progress', driver=VERSION, registry=identity(a.registry), candidates=a.candidate or [],
                  nondex=nondex_identity(), instrumenter=identity(INSTR), runtime=identity(RUNTIME),
                  java_home=str(home), model_requests=0, production_admission=False)
    write(out / 'result.json', result)
    try:
        cp = os.pathsep.join(map(str, [INSTR, RUNTIME]))
        (out / 'stock').mkdir()
        run(out, 'stock-instrumentation', [home / 'bin/java', '-cp', cp, 'edu.illinois.nondex.instr.Main',
                                            out / 'stock/nondex-instr.jar'], timeout=300)
        text = run(out, 'compose', [home / 'bin/java', '-cp', cp, 'edu.illinois.nondex.instr.registry.ComposeMain',
                                     a.registry.resolve(), out / 'stock/nondex-instr.jar', out / 'registry',
                                     ','.join(a.candidate or [])], timeout=300)
        composed = Path(text.strip().splitlines()[-1])
        manifest = read(composed / 'manifest.json')
        result.update(status='composed_requires_validation', stock=identity(out / 'stock/nondex-instr.jar'),
                      artifact=identity(composed / 'nondex-instr.jar'), manifest=manifest)
    except Exception as error:
        result.update(status='failed', error=str(error))
        raise
    finally:
        write(out / 'result.json', result)
    print(json.dumps(dict(status=result['status'], artifact=result['artifact'],
                          entries=[e['id'] for e in result['manifest']['entries']])))


def payload_jar(record, entry_id):
    registry_path = Path(record['registry']['path'])
    b = entry_of(read(registry_path), entry_id)['behavior']
    jar = (registry_path.parent / b['artifact']['path']).resolve()
    if sha(jar) != b['artifact']['sha256']:
        raise ValueError('Payload artifact changed: ' + str(jar))
    return jar


def load_record(path):
    record = read(path)
    if record['status'] != 'composed_requires_validation':
        raise ValueError('Composed record required')
    for key in ('artifact', 'stock', 'runtime'):
        if sha(record[key]['path']) != record[key]['sha256']:
            raise ValueError('Artifact changed: ' + record[key]['path'])
    return record


def java_case(out, home, patch, classes, label, main_args, props, timeout=120):
    folder = out / label
    folder.mkdir()
    argv = [home / 'bin/java', '-Xverify:all', '--patch-module', 'java.base=' + os.pathsep.join(map(str, patch)),
            *EXPORTS, *[f'-D{k}={v}' for k, v in props.items()],
            '-DnondexDir=' + str(folder), '-DnondexExecid=run', '-DnondexLogging=OFF',
            '-Djava.io.tmpdir=' + str(folder), '-cp', classes, *main_args]
    output = run(out, label, argv, timeout=timeout)
    return dict(argv=list(map(str, argv)), exit_code=0, log=label + '.log'), output


def validate_class(a):
    record = load_record(a.compose)
    ids = [e['id'] for e in record['manifest']['entries']]
    if ids != [a.entry]:
        raise ValueError('Compose exactly the Class entry under validation, got ' + str(ids))
    entry = entry_of(read(record['registry']['path']), a.entry)
    if entry['target'] != CLASS_TARGET or entry['guard'].get('receiver_name_prefix') != 'orderfixture.':
        raise ValueError('The Class suite validates the orderfixture-scoped Class entry')
    artifact, runtime, stock = (Path(record[k]['path']) for k in ('artifact', 'runtime', 'stock'))
    payload = payload_jar(record, a.entry)
    home = Path(record['java_home'])
    out = a.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    result = dict(status='in_progress', driver=VERSION, compose=identity(a.compose), artifact=identity(artifact),
                  runtime=identity(runtime), payload=identity(payload), probe_template=identity(TOOLS / 'RegistryProbe.java.template'),
                  nondex=nondex_identity(), model_requests=0, production_admission=False, commands={}, decisions={},
                  limitations=['Class reconstruction of existing stock support, now composed by NonDex itself.',
                               'Single-threaded pinned Java 11 fixture controls.',
                               'Seed replay is conditional on the same opportunity trace.'])
    write(out / 'result.json', result)
    try:
        source = out / 'source/orderfixture/RegistryProbe.java'
        source.parent.mkdir(parents=True)
        text = (TOOLS / 'RegistryProbe.java.template').read_text()
        text = text.replace('import @ADAPTER@;', 'import edu.illinois.nondex.extensions.ExtensionEntry;\n'
                            'import edu.illinois.nondex.extensions.ExtensionRuntime;')
        # Stock-only variants have no composed entry; an inert local entry keeps the
        # "fallback consumed no external choice" assertions meaningful (all deltas zero).
        accessor = ('    static ExtensionEntry entryCache;\n'
                    '    static ExtensionEntry entry() {\n'
                    '        if (entryCache != null) return entryCache;\n'
                    '        try { entryCache = ExtensionRuntime.find("%s"); }\n'
                    '        catch (IllegalArgumentException notComposed) {\n'
                    '            entryCache = new ExtensionEntry("inert-stock-control", false, null, -1, null, -1, false) {\n'
                    '                protected Object alternate(Object original) { throw new AssertionError("inert"); }\n'
                    '            };\n'
                    '        }\n'
                    '        return entryCache;\n'
                    '    }\n') % a.entry
        marker = 'public final class RegistryProbe {\n'
        if marker not in text:
            raise ValueError('Probe template layout changed')
        text = text.replace(marker, marker + accessor).replace('@SHORT@', 'entry()')
        source.write_text(text)
        isolated = out / 'source/orderfixture/IsolatedTarget.java'
        shutil.copyfile(ROOT / 'experiments/class-ordering/src/orderfixture/IsolatedTarget.java', isolated)
        classes = out / 'classes'
        run(out, 'compile-probe', [home / 'bin/javac', '--patch-module', 'java.base=' + os.pathsep.join(map(str, [artifact, runtime])),
                                   *EXPORTS, '-d', classes, source, isolated])
        flt = r'java\.base/java\.lang\.Class\.getDeclaredMethods.*'
        cases = [('plain', 'plain', 'FULL', 933178, 'NONE', False, 'plain'),
                 ('stock', 'stock', 'FULL', 933178, flt, False, 'stock'),
                 ('paired', 'paired', 'FULL', 933178, flt, False, 'augmented'),
                 ('members', 'members', 'FULL', 933178, '.*', False, 'augmented'),
                 ('package', 'package', 'FULL', 933178, '.*', False, 'augmented'),
                 ('disabled', 'disabled', 'FULL', 933178, flt, False, 'augmented'),
                 ('outside', 'outside', 'FULL', 933178, flt, False, 'augmented'),
                 ('filter-excluded', 'seeded', 'FULL', 933178, 'NONE', True, 'augmented'),
                 ('range-excluded', 'seeded', 'FULL', 933178, flt, True, 'augmented'),
                 ('stock-builtins', 'builtins', 'FULL', 933178, r'java\.base/java\.lang\.Class\.getDeclaredFields.*', False, 'stock'),
                 ('augmented-builtins', 'builtins', 'FULL', 933178, r'java\.base/java\.lang\.Class\.getDeclaredFields.*', False, 'augmented')]
        for mode in ('FULL', 'ONE'):
            for seed in (933178, 974622, 1016066):
                for repeat in (1, 2):
                    cases.append((f'{mode}-{seed}-{repeat}', 'seeded', mode, seed, flt, False, 'augmented'))
        for label, operation, mode, seed, filter_value, excluded, variant in cases:
            patch = {'augmented': [artifact, runtime], 'stock': [stock, payload, runtime], 'plain': [payload, runtime]}[variant]
            args = ['orderfixture.RegistryProbe', operation]
            if operation == 'package':
                args.append(classes / 'orderfixture/IsolatedTarget.class')
            props = {'nondexMode': mode, 'nondexSeed': seed, 'nondexFilter': filter_value,
                     'nondexStart': '9223372036854775807' if label == 'range-excluded' else '0',
                     'probe.excluded': str(excluded).lower()}
            result['commands'][label] = dict(argv=None, exit_code=None, log=label + '.log')
            write(out / 'result.json', result)
            result['commands'][label], output = java_case(out, home, patch, classes, label, args, props, timeout=60)
            if label.startswith(('FULL-', 'ONE-')):
                match = re.search(r'decisions=([01]{24})', output)
                if not match:
                    raise ValueError('Missing actual choice trace')
                result['decisions'][label] = match[1]
            write(out / 'result.json', result)
        for mode in ('FULL', 'ONE'):
            for seed in (933178, 974622, 1016066):
                if result['decisions'][f'{mode}-{seed}-1'] != result['decisions'][f'{mode}-{seed}-2']:
                    raise ValueError('Seed replay differed for the controlled call trace')
        if not any('1' in v for k, v in result['decisions'].items() if k.startswith('FULL-')):
            raise ValueError('No seeded payload activation observed')
        result.update(status='nondex_registry_controls_passed_requires_review', same_jvm_order_witness='passed',
                      security_branches='both passed with hook_delta=0', stock_fallback='disabled and out-of-scope passed',
                      unchanged_builtins='stock and augmented probes passed', seed_replay='FULL/ONE, three seeds, two repetitions passed')
    except Exception as error:
        result.update(status='failed', error=str(error))
        raise
    finally:
        result['artifacts'] = {str(p.relative_to(out)): sha(p) for p in sorted(out.rglob('*'))
                               if p.is_file() and p.name != 'result.json'}
        write(out / 'result.json', result)
    print(json.dumps(dict(status=result['status'], cases=len(result['commands']), model_requests=0)))


# Control suites are keyed by target, not entry id, so a generated entry for the same
# API runs the same contract-level controls as a hand-written one. The probes receive the
# payload owner and the entry's declared guard; they assume no specific alternate order.
TARGET_SUITES = {
    ('java/util/TimeZone', 'getAvailableIDs', '()[Ljava/lang/String;'):
        ('TimeZoneIdsProbe', r'java\.base/java\.util\.TimeZone\.getAvailableIDs.*'),
    ('java/util/Locale', 'getAvailableLocales', '()[Ljava/util/Locale;'):
        ('AvailableLocalesProbe', r'java\.base/java\.util\.Locale\.getAvailableLocales.*'),
    ('java/util/stream/Collectors', 'toList', '()Ljava/util/stream/Collector;'):
        ('CollectorListProbe', r'java\.base/java\.util\.stream\.Collectors\.toList.*'),
    ('java/util/stream/Collectors', 'toSet', '()Ljava/util/stream/Collector;'):
        ('CollectorSetProbe', r'java\.base/java\.util\.stream\.Collectors\.toSet.*'),
    ('java/util/Hashtable', 'keys', '()Ljava/util/Enumeration;'):
        ('HashtableProbe', r'java\.base/java\.util\.Hashtable\.keys.*'),
    ('java/nio/file/Files', 'list', '(Ljava/nio/file/Path;)Ljava/util/stream/Stream;'):
        ('FilesListProbe', r'java\.base/java\.nio\.file\.Files\.list.*'),
}


def suite_for(entry):
    t = entry['target']
    key = (t['owner'], t['name'], t['descriptor'])
    if key not in TARGET_SUITES:
        if t['invocation'] == 'static' and t['descriptor'] == '()[Ljava/lang/String;':
            return ('StringArrayReturnProbe',
                    r'java\.base/' + re.escape(t['owner'].replace('/', '.')) + r'\.' + re.escape(t['name']) + r'.*')
        raise ValueError('No control suite for target: ' + '.'.join(key[:2]))
    return TARGET_SUITES[key]


def validate_entry(a):
    record = load_record(a.compose)
    ids = [e['id'] for e in record['manifest']['entries']]
    if a.entry not in ids:
        raise ValueError('Entry not composed: ' + a.entry)
    entry = entry_of(read(record['registry']['path']), a.entry)
    probe, flt = suite_for(entry)
    entry_props = {'probe.entry': a.entry, 'probe.payload': entry['behavior']['owner'].replace('/', '.')}
    entry_props['probe.target.owner'] = entry['target']['owner'].replace('/', '.')
    entry_props['probe.target.name'] = entry['target']['name']
    for key, value in entry.get('guard', {}).items():
        entry_props['probe.guard.' + key] = str(value).lower() if isinstance(value, bool) else value
    artifact, runtime = Path(record['artifact']['path']), Path(record['runtime']['path'])
    payload = payload_jar(record, a.entry)
    home = Path(record['java_home'])
    out = a.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    source = TOOLS / 'probes' / (probe + '.java')
    result = dict(status='in_progress', driver=VERSION, entry=a.entry, compose=identity(a.compose),
                  artifact=identity(artifact), runtime=identity(runtime), payload=identity(payload),
                  probe=identity(source), nondex=nondex_identity(), model_requests=0, production_admission=False,
                  commands={}, decisions={})
    write(out / 'result.json', result)
    try:
        classes = out / 'classes'
        run(out, 'compile-probe', [home / 'bin/javac', '--patch-module', 'java.base=' + os.pathsep.join(map(str, [artifact, runtime])),
                                   *EXPORTS, '-d', classes, source])
        main = 'registryprobe.' + probe
        cases = [('contracts', ['contracts'], 'FULL', 933178, flt, '0'),
                 ('paired', ['paired'], 'FULL', 933178, flt, '0'),
                 ('bypass', ['bypass'], 'FULL', 933178, flt, '0'),
                 ('disabled', ['disabled'], 'FULL', 933178, flt, '0'),
                 ('filter-excluded', ['seeded', 'excluded'], 'FULL', 933178, 'NONE', '0'),
                 ('range-excluded', ['seeded', 'excluded'], 'FULL', 933178, flt, '9223372036854775807'),
                 ('plain-contracts', ['contracts', 'plain'], 'FULL', 933178, 'NONE', '0', 'plain')]
        for mode in ('FULL', 'ONE'):
            for seed in (933178, 974622, 1016066):
                for repeat in (1, 2):
                    cases.append((f'{mode}-{seed}-{repeat}', ['seeded', 'included'], mode, seed, flt, '0'))
        for case in cases:
            label, args, mode, seed, filter_value, start = case[:6]
            patch = [payload, runtime] if len(case) > 6 else [artifact, runtime]
            props = {'nondexMode': mode, 'nondexSeed': seed, 'nondexFilter': filter_value, 'nondexStart': start,
                     **entry_props}
            result['commands'][label], output = java_case(out, home, patch, classes, label, [main, *args], props)
            if label.startswith(('FULL-', 'ONE-')):
                match = re.search(r'decisions=([01]+)', output)
                if not match:
                    raise ValueError('Missing actual choice trace')
                result['decisions'][label] = match[1]
            write(out / 'result.json', result)
        for mode in ('FULL', 'ONE'):
            for seed in (933178, 974622, 1016066):
                if result['decisions'][f'{mode}-{seed}-1'] != result['decisions'][f'{mode}-{seed}-2']:
                    raise ValueError('Seed replay differed for the controlled call trace')
        if not any('1' in v for k, v in result['decisions'].items() if k.startswith('FULL-')):
            raise ValueError('No seeded payload activation observed')
        if not any('0' in v for k, v in result['decisions'].items() if k.startswith('FULL-')):
            raise ValueError('No seeded original outcome observed')
        result.update(status='nondex_registry_controls_passed_requires_review')
    except Exception as error:
        result.update(status='failed', error=str(error))
        raise
    finally:
        result['artifacts'] = {str(p.relative_to(out)): sha(p) for p in sorted(out.rglob('*'))
                               if p.is_file() and p.name != 'result.json'}
        write(out / 'result.json', result)
    print(json.dumps(dict(status=result['status'], cases=len(result['commands']), model_requests=0)))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='stage', required=True)
    q = sub.add_parser('package')
    q.add_argument('--registry', type=Path, required=True)
    q.add_argument('--entry', required=True)
    q.add_argument('--java-home', type=Path, default=DEFAULT_HOME)
    q = sub.add_parser('compose')
    q.add_argument('--registry', type=Path, required=True)
    q.add_argument('--candidate', action='append')
    q.add_argument('--java-home', type=Path, default=DEFAULT_HOME)
    q.add_argument('--output', type=Path, required=True)
    for name in ('validate-class', 'validate-entry'):
        q = sub.add_parser(name)
        q.add_argument('--compose', type=Path, required=True)
        q.add_argument('--entry', required=True)
        q.add_argument('--output', type=Path, required=True)
    a = p.parse_args()
    {'package': package, 'compose': compose, 'validate-class': validate_class, 'validate-entry': validate_entry}[a.stage](a)


if __name__ == '__main__':
    main()
