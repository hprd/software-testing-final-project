"""Real compiler checks: generated-source selection never falls back to the reference."""
import sys as _sys, pathlib as _pathlib; _sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parents[1])); import project_paths  # noqa: E402
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile

ROOT=Path(__file__).resolve().parents[2]
JAVA=Path(os.environ.get('CONTEXT_TEST_JAVA_HOME',str(project_paths.JAVA_HOME)))
ASM=Path(os.environ.get('CONTEXT_TEST_ASM',str(project_paths.ASM_JAR)))
digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
helper='''package java.lang;
public final class ClassOrderingWitness {
 public static long calls, reversals;
 public static java.lang.reflect.Method[] reverse(java.lang.reflect.Method[] result, Class<?> receiver) { return result; }
}
'''
transform='public final class Transform { public static void main(String[] args) { throw new AssertionError("MUST_NOT_EXECUTE"); } }\n'

with tempfile.TemporaryDirectory() as temporary:
    temp=Path(temporary)
    def candidate(name,helper_text):
        directory=temp/name;(directory/'src/java/lang').mkdir(parents=True)
        files={'java/lang/ClassOrderingWitness.java':helper_text,'Transform.java':transform}
        for filename,content in files.items():(directory/'src'/filename).write_text(content)
        parsed=dict(files=[dict(path=k,content=v) for k,v in files.items()],explanation='Fake test input only.',unresolved=[])
        content=json.dumps(parsed)
        (directory/'parsed.json').write_text(content)
        (directory/'response.txt').write_text(content)
        (directory/'response.json').write_text(json.dumps({'choices':[{'finish_reason':'stop','message':{'content':content}}]}))
        (directory/'result.json').write_text(json.dumps(dict(stage='code_generation',status='generated_requires_review',model='fake-test',generated_files={k:digest(directory/'src'/k) for k in files})))
        return directory
    def run(directory,output,*extra):
        return subprocess.run(['python3.11',str(ROOT/'experiments/class-ordering/run.py'),
            '--java-home',str(JAVA),'--asm',str(ASM),'--generation',str(directory),'--output',str(output),*extra],
            stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    bad=candidate('invalid','QWEN_COMPILER_FAILURE_SENTINEL\n')
    failed=run(bad,temp/'failed','--compile-only')
    assert failed.returncode!=0
    receipt=json.loads((temp/'failed/result.json').read_text())
    assert receipt['local_model_generated_code'] and receipt['reference_source_used'] is False
    assert receipt['commands']['compile-helper']['exit_code']!=0 and 'transform' not in receipt['commands']
    assert (temp/'failed/src/java/lang/ClassOrderingWitness.java').read_text()=='QWEN_COMPILER_FAILURE_SENTINEL\n'
    valid=candidate('valid',helper)
    compiled=run(valid,temp/'compiled','--compile-only')
    assert compiled.returncode==0,compiled.stdout
    receipt=json.loads((temp/'compiled/result.json').read_text())
    assert receipt['status']=='compiled_without_execution' and 'transform' not in receipt['commands']
    assert receipt['fixture_sources']['src/Transform.java']==digest(valid/'src/Transform.java')
    rejected=run(valid,temp/'no-review')
    assert rejected.returncode!=0 and not (temp/'no-review').exists()
    (valid/'src/Transform.java').write_text(transform+' ')
    tampered=run(valid,temp/'tampered','--compile-only')
    assert tampered.returncode!=0 and not (temp/'tampered').exists()

print('PASS: real generated-source compile failures preserved, no reference fallback, compile-only does not execute code, review gate and source tamper rejection')
