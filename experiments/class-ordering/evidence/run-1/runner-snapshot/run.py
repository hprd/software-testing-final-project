#!/usr/bin/env python3
"""Build and check a scoped Class ordering reconstruction on the pinned Java 11."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import time

HERE = Path(__file__).resolve().parent
SOURCE_SHA256 = 'ab658c99b66fe05565e69651fd3f176ee4a65c5879e9f6cb4bed215b492072c0'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--java-home', required=True, type=Path)
    p.add_argument('--asm', required=True, type=Path)
    p.add_argument('--output', required=True, type=Path)
    p.add_argument('--assessment', type=Path, help='Optional evidence link; a model verdict does not authorize execution')
    p.add_argument('--timeout', type=int, default=60)
    a = p.parse_args()
    home, asm, out = a.java_home.resolve(), a.asm.resolve(), a.output.resolve()
    if digest(home / 'lib/src.zip') != SOURCE_SHA256:
        raise ValueError('This witness requires the reviewed Temurin 11.0.33+10 source archive')
    out.mkdir(parents=True, exist_ok=False)
    env = os.environ.copy()
    for key in ('JAVA_TOOL_OPTIONS', '_JAVA_OPTIONS', 'JDK_JAVA_OPTIONS'):
        env.pop(key, None)
    result = dict(status='in_progress', experiment='class-declared-methods-ordering-reconstruction',
                  started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(), commands={},
                  implementation_author='Codex coding assistant; reviewed fixed permutation template',
                  local_model_generated_code=False, nondex_modified=False,
                  scope='Standalone return hook; orderfixture classes only; pinned Java 11; single-threaded controls',
                  limitations=['Existing-support reconstruction, not new API coverage or a NonDex integration.',
                               'Constructed order-dependent consumer, not a newly discovered subject bug.',
                               'No class redefinition, concurrent execution, resource-exhaustion or native-body validation.',
                               'Fixed reversal exercises one alternative; not seeded or exhaustive exploration.'])

    def save():
        (out / 'result.json').write_text(json.dumps(result, indent=2) + '\n')

    def run(label, argv, required=True):
        argv = [str(x) for x in argv]
        start = time.monotonic()
        with (out / (label + '.log')).open('w') as log:
            proc = subprocess.Popen(argv, env=env, cwd=out, stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
            timed_out = False
            try:
                proc.wait(timeout=a.timeout)
            except subprocess.TimeoutExpired:
                timed_out = True
                os.killpg(proc.pid, signal.SIGTERM)
                try:
                    proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    os.killpg(proc.pid, signal.SIGKILL)
                    proc.wait()
        text = (out / (label + '.log')).read_text()
        result['commands'][label] = dict(argv=argv, exit_code=proc.returncode, timed_out=timed_out,
                                         seconds=round(time.monotonic()-start, 3), log=label+'.log')
        save()
        if timed_out or (required and proc.returncode):
            raise RuntimeError(label + ' failed; inspect ' + str(out / (label + '.log')))
        return proc.returncode, text

    def java(label, patch, mode, *extra, required=True):
        return run(label, [home/'bin/java', '--patch-module', 'java.base='+str(patch),
                           '-cp', out/'classes', 'orderfixture.Controls', mode, *extra], required)

    save()
    try:
        result['jdk_source_sha256'] = SOURCE_SHA256
        result['jdk_modules_sha256'] = digest(home/'lib/modules')
        result['java_binary_sha256'] = digest(home/'bin/java')
        result['asm_sha256'] = digest(asm)
        result['runner_sha256'] = digest(Path(__file__))
        result['fixture_sources'] = {str(f.relative_to(HERE)): digest(f) for f in sorted((HERE/'src').rglob('*.java'))}
        if a.assessment:
            evidence = json.loads(a.assessment.read_text())
            result['assessment'] = dict(path=str(a.assessment.resolve()), sha256=digest(a.assessment),
                                        status=evidence.get('status'), candidate_origin=evidence.get('candidate_origin'))
        _, version = run('java-version', [home/'bin/java', '-version'])
        if '11.0.33+10' not in version:
            raise ValueError('Wrong runtime build')
        shutil.copytree(HERE/'src', out/'src')
        helpers, patched, classes, tools = [out/name for name in ('helper-only', 'patched', 'classes', 'tools')]
        run('compile-helper', [home/'bin/javac', '--patch-module', 'java.base='+str(out/'src/java'),
                               '-d', helpers, out/'src/java/lang/ClassOrderingWitness.java'])
        shutil.copytree(helpers, patched)
        run('compile-transform', [home/'bin/javac', '-cp', asm, '-d', tools, out/'src/Transform.java'])
        run('transform', [home/'bin/java', '-cp', str(tools)+os.pathsep+str(asm), 'Transform', patched])
        run('compile-controls', [home/'bin/javac', '--patch-module', 'java.base='+str(helpers), '-d', classes,
                                 out/'src/orderfixture/Controls.java', out/'src/orderfixture/IsolatedTarget.java'])
        baseline_file, perturbed_file = out/'baseline-order.txt', out/'perturbed-order.txt'
        java('baseline-snapshot', helpers, 'snapshot', baseline_file)
        java('baseline-order-test', helpers, 'order', baseline_file)
        java('baseline-controls', helpers, 'controls', 'unmodified')
        java('baseline-member-denial', helpers, 'members')
        java('baseline-package-denial', helpers, 'package', classes/'orderfixture/IsolatedTarget.class')
        java('perturbed-controls', patched, 'controls', 'patched')
        java('perturbed-member-denial', patched, 'members')
        java('perturbed-package-denial', patched, 'package', classes/'orderfixture/IsolatedTarget.class')
        java('perturbed-snapshot', patched, 'snapshot', perturbed_file)
        baseline = baseline_file.read_text().splitlines()
        perturbed = perturbed_file.read_text().splitlines()
        if len(baseline) != 4 or perturbed != list(reversed(baseline)) or perturbed == baseline:
            raise AssertionError('Hook did not produce the exact reversed method sequence')
        code, text = java('perturbed-order-test', patched, 'order', baseline_file, required=False)
        if code != 1 or 'java.lang.AssertionError: EXPECTED_ORDER_DEPENDENCY' not in text:
            raise AssertionError('Expected exact constructed order-dependent assertion failure')
        java('baseline-recheck', helpers, 'order', baseline_file)
        java('baseline-controls-recheck', helpers, 'controls', 'unmodified')
        result.update(status='confirmed_scoped_order_dependency', exact_reversal=True,
                      contract_controls='passed', both_security_branches='passed_unmodified_and_patched',
                      baseline_recheck='passed', expected_constructed_failure=True)
    except Exception as error:
        result.update(status='inconclusive', error=str(error))
        raise
    finally:
        result['artifacts'] = {str(f.relative_to(out)): digest(f) for f in sorted(out.rglob('*')) if f.is_file() and f.name != 'result.json'}
        save()
    print(json.dumps({k: result[k] for k in ('status', 'contract_controls', 'both_security_branches', 'baseline_recheck')}))


if __name__ == '__main__':
    main()
