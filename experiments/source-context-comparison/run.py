#!/usr/bin/env python3
"""Run both probes under the recovered pinned JDK; build dependencies beforehand."""
import argparse, hashlib, json, os, pathlib, subprocess
HERE=pathlib.Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--java-home',required=True,type=pathlib.Path);p.add_argument('--output',required=True,type=pathlib.Path);a=p.parse_args()
subprocess.run(['python3.11',str(HERE/'prepare.py'),str(a.java_home/'lib/src.zip'),str(a.output)],check=True)
cp=str(HERE/'target/classes')+os.pathsep+(HERE/'target/classpath.txt').read_text().strip()
manifest={'java_version':subprocess.run([str(a.java_home/'bin/java'),'-version'],capture_output=True,text=True,check=True).stderr,'runs':[], 'harness_sha256':hashlib.sha256((HERE/'src/main/java/ContextProbe.java').read_bytes()).hexdigest()}
for tool in ['javaparser','spoon']:
    cmd=[str(a.java_home/'bin/java'),'-Xmx3g','-cp',cp,'ContextProbe',tool,str(a.output/'sources'),str(a.output/(tool+'.json'))]
    with (a.output/(tool+'.log')).open('w') as log:r=subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT)
    manifest['runs'].append({'tool':tool,'command':cmd,'exit_code':r.returncode})
    print(tool,r.returncode,flush=True)
for path in [HERE/'pom.xml',HERE/'target/classpath.txt']:
    manifest[path.name+'_sha256']=hashlib.sha256(path.read_bytes()).hexdigest()
manifest['dependency_jars']=[{'name':pathlib.Path(x).name,'sha256':hashlib.sha256(pathlib.Path(x).read_bytes()).hexdigest()} for x in cp.split(os.pathsep)[1:]]
(a.output/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
if any(r['exit_code'] for r in manifest['runs']):raise SystemExit(1)
