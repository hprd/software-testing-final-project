#!/usr/bin/env python3
"""Compile a partial Qwen helper and run direct controls without an API transformer."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'Agent'))
from code_perturbation import candidate_sources
from analyze_api import sha,write


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--generation',type=Path,required=True)
    p.add_argument('--java-home',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    a=p.parse_args();original,sources=candidate_sources(a.generation,allow_incomplete=True)
    out=a.output.resolve();out.mkdir(parents=True,exist_ok=False)
    helper=out/'src/java/lang/ClassOrderingWitness.java';helper.parent.mkdir(parents=True)
    helper.write_bytes(sources['java/lang/ClassOrderingWitness.java'].encode())
    record=dict(scope='Partial helper diagnostic only; unmodified Class, no generated transformer or full perturbation.',
                generation_sha256=sha(a.generation/'result.json'),helper_sha256=sha(helper),commands={},
                runner_sha256=sha(Path(__file__)))
    env=os.environ.copy()
    for key in ('JAVA_TOOL_OPTIONS','_JAVA_OPTIONS','JDK_JAVA_OPTIONS'):env.pop(key,None)
    def run(name,command):
        command=[str(x) for x in command]
        with (out/(name+'.log')).open('w') as log:
            result=subprocess.run(command,env=env,stdout=log,stderr=subprocess.STDOUT,timeout=60)
        record['commands'][name]=dict(argv=command,exit_code=result.returncode)
        write(out/'result.json',record)
        return result.returncode
    home=a.java_home.resolve();classes=out/'classes';patched=out/'helper-only'
    if run('compile-helper',[home/'bin/javac','--patch-module','java.base='+str(out/'src'),'-d',patched,helper]):
        raise RuntimeError('Partial helper compilation failed')
    controls=[HERE/'src/orderfixture/Controls.java',HERE/'src/orderfixture/IsolatedTarget.java',HERE/'src/orderfixturex/Outside.java']
    record['control_sources']={str(f.relative_to(HERE)):sha(f) for f in controls}
    if run('compile-controls',[home/'bin/javac','--patch-module','java.base='+str(patched),'-d',classes,*controls]):
        raise RuntimeError('Diagnostic control compilation failed')
    code=run('direct-helper-controls',[home/'bin/java','--patch-module','java.base='+str(patched),'-cp',classes,
                                      'orderfixture.Controls','controls','unmodified'])
    text=(out/'direct-helper-controls.log').read_text()
    record.update(helper_compilation='passed',direct_controls_exit_code=code,
                  observed_scope_boundary_failure=code==1 and 'package-prefix boundary violated' in text,
                  complete_generated_perturbation=False)
    write(out/'result.json',record);print(json.dumps(record,indent=2))


if __name__=='__main__':main()
