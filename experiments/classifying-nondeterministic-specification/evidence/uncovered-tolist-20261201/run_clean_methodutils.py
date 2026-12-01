from pathlib import Path
import hashlib, json, os, shutil, subprocess, time
root=Path(__file__).resolve().parents[4]
subject=Path('/tmp/commons-lang-tolist-stock-control-20261201')
out=Path(__file__).resolve().parent/'methodutils-clean-build'
out.mkdir(exist_ok=True)
patch=out.parent/'patch/classes'
java=Path('/tmp/jdk-11.0.33+10')
maven=Path('/misc/scratch/aab5473/testing-tools/apache-maven-3.9.9/bin/mvn')
repo=Path('/misc/scratch/aab5473/testing-tools/maven-repository')
env=os.environ.copy();env['JAVA_HOME']=str(java);env['PATH']=str(java/'bin')+os.pathsep+env['PATH']
for name in ('JAVA_TOOL_OPTIONS','JDK_JAVA_OPTIONS','_JAVA_OPTIONS','MAVEN_OPTS','MAVEN_ARGS'):env.pop(name,None)
base=[str(maven),'-o','-B',f'-Dmaven.repo.local={repo}','-Dtest=MethodUtilsTest#testInvokeMethod']
results=[]
for name,patched in [('baseline',False),('perturbed',True),('recheck',False)]:
    command=base+([f'-DextraArgs=--patch-module=java.base={patch} -Xlog:class+load=info:file=/tmp/contract-tolist-methodutils-clean-classes.log'] if patched else [])+['org.apache.maven.plugins:maven-surefire-plugin:3.6.1:test']
    start=time.time();run=subprocess.run(command,cwd=subject,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=600)
    (out/(name+'.log')).write_text(run.stdout)
    report=subject/'target/surefire-reports/TEST-org.apache.commons.lang3.reflect.MethodUtilsTest.xml'
    fresh=report.exists() and report.stat().st_mtime >= start
    if fresh:shutil.copy2(report,out/(name+'-report.xml'))
    results.append(dict(name=name,command=command,exit_code=run.returncode,report_fresh=fresh,elapsed_seconds=round(time.time()-start,2)))
    (out/'subject-results.json').write_text(json.dumps(results,indent=2)+'\n')
    if run.returncode and not patched:break
