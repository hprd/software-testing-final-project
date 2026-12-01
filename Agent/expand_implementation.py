#!/usr/bin/env python3
"""Conditionally expand Java source for a structurally valid documentation candidate."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import zipfile
import hashlib
from prepare_context import BACKEND, digest, write, validate_excerpts
from analyze_api import load_documentation, load_candidate


def verify_sources(preparation, manifest, config):
    for item in manifest['sources']:
        if digest(Path(item['path'])) != item['sha256']: raise ValueError('Input source changed since classification preparation')
    known = {Path(x['path']).resolve():x['sha256'] for x in manifest['sources']}
    for root_name in config['source_roots']:
        root=Path(root_name).resolve()
        if root.is_relative_to((preparation/'source-archives').resolve()):
            relative=root.relative_to((preparation/'source-archives').resolve());index=int(relative.parts[0]);item=manifest['source_archives'][index]
            archive=Path(item['path'])
            if digest(archive)!=item['sha256']:raise ValueError('Source archive changed')
            prefix='/'.join(relative.parts[1:]);prefix=prefix+'/' if prefix else ''
            with zipfile.ZipFile(archive) as z:
                expected={n[len(prefix):]:hashlib.sha256(z.read(n)).hexdigest() for n in z.namelist() if n.startswith(prefix) and n.endswith('.java')}
            actual={str(p.relative_to(root)):digest(p) for p in root.rglob('*.java')}
            if actual!=expected:raise ValueError('Extracted source tree differs from versioned archive')
        else:
            for path in root.rglob('*.java'):
                if path.resolve() not in known or digest(path)!=known[path.resolve()]:
                    raise ValueError('Additional/unpinned project source; prepare explicit inputs before expansion: '+str(path))
    for item in manifest['classpath']:
        if item['sha256'] is None:raise ValueError('Unfingerprinted binary directory; revalidation support needed before expansion')
        if digest(Path(item['path']))!=item['sha256']:raise ValueError('Dependency binary changed')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--preparation',required=True,type=Path);p.add_argument('--classification',required=True,type=Path)
    p.add_argument('--java-home',required=True,type=Path);p.add_argument('--output',required=True,type=Path)
    p.add_argument('--reviewed-input',action='store_true',help='Explicit assisted-development input; retain all evidence gates')
    p.add_argument('--legacy-reviewed-schema',action='store_true',help='Explicit historical reviewed-input replay only')
    p.add_argument('--api-id');p.add_argument('--max-depth',type=int,default=2);p.add_argument('--max-nodes',type=int,default=24);p.add_argument('--max-chars',type=int,default=80000)
    a=p.parse_args();prep=a.preparation.resolve();manifest=json.loads((prep/'manifest.json').read_text())
    if manifest.get('status')!='preparation_complete' or manifest['settings'].get('stage')!='documentation':raise ValueError('Completed documentation preparation required')
    choices=[b for b in manifest['bundles'] if a.api_id is None or Path(b['bundle']).stem==a.api_id]
    if len(choices)!=1:raise ValueError('Select exactly one API with --api-id')
    document=prep/choices[0]['bundle'];bundle=load_documentation(document)
    result=load_candidate(a.classification,document,bundle,a.reviewed_input,a.legacy_reviewed_schema)
    if result['parsed']['status']!='alternatives_found':raise ValueError('No candidate; implementation gathering skipped')
    config=json.loads((prep/(bundle['api']['id']+'.request.json')).read_text())
    verify_sources(prep,manifest,config)
    java=a.java_home.resolve();
    if digest(java/'lib/src.zip')!=manifest['source_archives'][0]['sha256']:raise ValueError('JDK source mismatch')
    a.output.mkdir(parents=True,exist_ok=False)
    env=os.environ.copy();env['JAVA_HOME']=str(java);env['PATH']=str(java/'bin')+os.pathsep+env.get('PATH','')
    for key in ('JAVA_TOOL_OPTIONS','_JAVA_OPTIONS','JDK_JAVA_OPTIONS','MAVEN_OPTS'):env.pop(key,None)
    build=next(c['argv'] for c in manifest['commands'] if c['stage']=='build-backend')
    with (a.output/'build.log').open('w') as log:subprocess.run(build,env=env,stdout=log,stderr=subprocess.STDOUT,check=True)
    config.update(stage='implementation',return_path_only=True,max_depth=a.max_depth,max_nodes=a.max_nodes,max_chars=a.max_chars)
    write(a.output/'request.json',config)
    cp=str(BACKEND/'target/classes')+os.pathsep+(BACKEND/'target/classpath.txt').read_text().strip()
    with (a.output/'expansion.log').open('w') as log:
        subprocess.run([str(java/'bin/java'),'-Xmx2g','-cp',cp,'ApiContext',str(a.output/'request.json'),str(a.output/'implementation.json')],env=env,stdout=log,stderr=subprocess.STDOUT,check=True)
    expanded=json.loads((a.output/'implementation.json').read_text());validate_excerpts(expanded,[Path(x) for x in config['source_roots']])
    expanded['provenance']={'documentation_sha256':digest(document),'classification_sha256':digest(a.classification),
                            'backend_sources':{x.name:digest(x) for x in (BACKEND/'src/main/java').glob('*.java')},
                            'scope':'Research expansion after provisional classification; not external contract approval'}
    expanded['required_guarantees']=result['parsed']['facts']
    if a.reviewed_input:
        expanded['provenance']['candidate_origin']='reviewed_development_input'
        expanded['provenance']['candidate_schema']='legacy_reviewed_replay' if a.legacy_reviewed_schema else 'typed_facts_two_outcomes'
    write(a.output/'implementation.json',expanded)
    write(a.output/'manifest.json',{'status':'implementation_context_prepared','api':bundle['api'],'classification_sha256':digest(a.classification),
                                  'documentation_sha256':digest(document),'implementation_sha256':digest(a.output/'implementation.json'),
                                  'implementation_excerpts':len(expanded['implementation']),'gaps':len(expanded['gaps']),'llm_requests':0})
    print(json.dumps({'status':'implementation_context_prepared','implementation_excerpts':len(expanded['implementation']),'gaps':len(expanded['gaps'])}))

if __name__=='__main__':main()
