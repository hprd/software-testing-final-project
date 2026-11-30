#!/usr/bin/env python3
"""Compare direct docs extraction for the six originally unavailable API groups."""
import argparse,hashlib,json,pathlib,shutil,subprocess,xml.etree.ElementTree as ET,zipfile
HERE=pathlib.Path(__file__).resolve().parent
PROJECT=HERE.parents[1]
p=argparse.ArgumentParser();p.add_argument('--prepared',required=True,type=pathlib.Path);p.add_argument('--project',required=True,type=pathlib.Path);p.add_argument('--java-home',required=True,type=pathlib.Path);p.add_argument('--junit-sources',required=True,type=pathlib.Path);p.add_argument('--output',required=True,type=pathlib.Path);a=p.parse_args()
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,obj):path.write_text(json.dumps(obj,indent=2)+'\n')
assert sha(a.java_home/'lib/src.zip')=='ab658c99b66fe05565e69651fd3f176ee4a65c5879e9f6cb4bed215b492072c0'
provenance=json.loads((a.prepared/'provenance.json').read_text())
assert provenance['subject_revision']=='d58c7ed8d4d3283ee5fbd01a866ce9a10ecf80a8'
assert subprocess.check_output(['git','-C',str(a.project),'rev-parse','HEAD'],text=True).strip()==provenance['subject_revision']
assert not subprocess.check_output(['git','-C',str(a.project),'status','--porcelain','--untracked-files=no'],text=True).strip()
queue=[json.loads(l) for l in (a.prepared/'documentation/api-queue.jsonl').read_text().splitlines()]
missing=[r for r in queue if r['status']=='documentation_unavailable'];assert len(missing)==6 and len(queue)==21
old=[json.loads(l) for l in (PROJECT/'experiments/classifying-nondeterministic-specification/evidence/run-1/documentation/api-queue.jsonl').read_text().splitlines()]
assert {(r['owner'],r['signature']) for r in missing}=={(r['owner'],r['signature']) for r in old if r['status']=='documentation_unavailable'}
suite=ET.parse(a.prepared/'baseline-test.xml').getroot();assert suite.get('tests')=='1' and all(suite.get(k)=='0' for k in ['errors','failures','skipped'])
props={x.get('name'):x.get('value') for x in suite.findall('./properties/property')}
classpath=props['java.class.path'];paths=classpath.split(':');assert all(pathlib.Path(x).exists() for x in paths)
junit=[pathlib.Path(x) for x in paths if pathlib.Path(x).name=='junit-jupiter-api-5.14.4.jar'];assert len(junit)==1
assert a.junit_sources.name=='junit-jupiter-api-5.14.4-sources.jar'
a.output.mkdir(parents=True,exist_ok=False)
write(a.output/'targets.json',missing);(a.output/'subject-classpath.txt').write_text(classpath)
stream='org/apache/commons/lang3/stream/Streams.java';assertions='org/junit/jupiter/api/Assertions.java'
inputs={'project_revision':provenance['subject_revision'],'jdk_source_sha256':sha(a.java_home/'lib/src.zip'),'junit_coordinates':'org.junit.jupiter:junit-jupiter-api:5.14.4','junit_binary_sha256':sha(junit[0]),'junit_sources_sha256':sha(a.junit_sources),'original_source_jar_was_absent':True,'source_jar_origin':'Maven Central, explicitly retrieved before this probe','files':[]}
results={}
probe_cp=str(HERE/'target/classes')+':'+(HERE/'target/classpath.txt').read_text().strip()
for scope in ['project-only','project-and-junit']:
 root=a.output/scope/'sources';dest=root/stream;dest.parent.mkdir(parents=True);source=a.project/'src/main/java'/stream;shutil.copyfile(source,dest)
 if scope=='project-and-junit':
  with zipfile.ZipFile(a.junit_sources) as z:
   dest=root/assertions;dest.parent.mkdir(parents=True);dest.write_bytes(z.read(assertions))
 for source in sorted(root.rglob('*.java')):inputs['files'].append({'scope':scope,'path':str(source.relative_to(a.output)),'sha256':sha(source)})
 for tool in ['javaparser','spoon']:
  output=a.output/(scope+'-'+tool+'.json')
  cmd=[str(a.java_home/'bin/java'),'-Xmx3g','-cp',probe_cp,'DocumentationProbe',tool,str(root),str(a.output/'targets.json'),str(a.output/'subject-classpath.txt'),str(output)]
  with output.with_suffix('.log').open('w') as log:subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT,check=True)
  data=json.loads(output.read_text());count=sum(r['status']=='documentation_extracted' for r in data['results']);results[scope+'-'+tool]={'extracted':count,'total':6,'diagnostics':len(data['diagnostics'])}
  expected=1 if scope=='project-only' else 6;assert count==expected,results
  assert not data['diagnostics'],data['diagnostics']
  assert all(r['match_count']<=1 for r in data['results'])
  for r in data['results']:
   for m in r['matches']:
    docs=m['javadoc'];docs=docs if isinstance(docs,list) else [docs]
    for part in [m['source']]+docs:
     assert part and 'error' not in part
     text=(root/part['file']).read_text();region='\n'.join(text.splitlines()[part['start_line']-1:part['end_line']]);assert part['text'] in region
  print(scope,tool,count,'/ 6',flush=True)
write(a.output/'inputs.json',inputs)
write(a.output/'summary.json',{'scope':'Direct method/class source documentation; no LLM review or dependency closure','fresh_legacy_collector':{'groups':21,'documented':15,'unavailable':6},'probes':results})
write(a.output/'provenance.json',{'prepared_run':str(a.prepared),'preparation':provenance,'harness_sha256':sha(HERE/'src/main/java/DocumentationProbe.java'),'runner_sha256':sha(pathlib.Path(__file__)),'parser_jar_hashes':{pathlib.Path(x).name:sha(pathlib.Path(x)) for x in probe_cp.split(':')[1:]}})
