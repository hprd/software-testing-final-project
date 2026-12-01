#!/usr/bin/env python3
"""Deterministic, staged external registry planner/composer for pinned NonDex.

No model calls; no upstream edits; no automatic production admission. First
template: concrete instance, zero-argument, reference-array successful returns.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import zipfile

ROOT=Path(__file__).resolve().parents[1]
TOOLS=Path(__file__).resolve().parent/'extensions'
VERSION='external-nondex-composer-1'
DEFAULT_HOME=Path('/misc/scratch/hkp423/testing-tools/source-context-comparison/jdk-11.0.33+10')
REPO=Path('/misc/scratch/hkp423/testing-tools/maven-repository')
DEFAULT_ASM=REPO/'org/ow2/asm'
# v1 is bound to the stock NonDex f1f407c build. NonDex/ is now a tracked project copy that
# includes generic registry support, so the pinned stock JARs are kept separately and
# identified by hash instead of by a submodule revision.
STOCK_JARS=Path('/misc/scratch/hkp423/testing-tools/nondex-stock-f1f407c')
DEFAULT_INSTR=STOCK_JARS/'nondex-instrumentation-2.2.5-SNAPSHOT.jar'
DEFAULT_RUNTIME=STOCK_JARS/'nondex-common-2.2.5-SNAPSHOT.jar'
PINNED_STOCK_SHA256={'instrumenter':'f2a06c75c69c402970de0cc4872a621714c214c7a2abf0f761a82705221123a0',
                     'runtime':'8ca02d4e75ae5df05b75ef46942693e5d804109432966fe371846fce0502b0b8'}


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(p,v): Path(p).write_text(json.dumps(v,indent=2,sort_keys=True)+'\n')
def read(p): return json.loads(Path(p).read_text())
def identity(p): return dict(path=str(Path(p).resolve()),sha256=sha(p))
def verify(row):
    p=Path(row['path'])
    if not p.is_file() or sha(p)!=row['sha256']: raise ValueError('Artifact changed: '+str(p))
    return p


def run(out,label,args,timeout=120):
    args=list(map(str,args));env=os.environ.copy()
    for key in ('JAVA_TOOL_OPTIONS','_JAVA_OPTIONS','JDK_JAVA_OPTIONS'):env.pop(key,None)
    path=out/(label+'.log')
    with path.open('w') as stream:
        proc=subprocess.Popen(args,cwd=out,env=env,stdout=stream,stderr=subprocess.STDOUT,start_new_session=True)
        try: proc.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid,signal.SIGKILL);proc.wait()
            raise RuntimeError(label+' timed out: '+str(path))
    if proc.returncode: raise RuntimeError(label+' failed: '+str(path))
    return path.read_text()


def asm_jars(directory):
    return [directory/name/'9.9'/(name+'-9.9.jar') for name in ('asm','asm-tree','asm-util','asm-analysis')]


def prepare_tools(home,asm,out):
    jars=asm_jars(asm);out.mkdir(parents=True,exist_ok=True)
    source=out/'RegistryInstrumenter.java';shutil.copyfile(TOOLS/'RegistryInstrumenter.java',source)
    cp=os.pathsep.join(map(str,jars))
    run(out,'compile-registry-tool',[home/'bin/javac','-cp',cp,'-d',out/'classes',source])
    return os.pathsep.join([str(out/'classes'),cp]),jars


def probe(home,cp,stock,e,out,label):
    t=e['target']
    text=run(out,label,[home/'bin/java','-cp',cp,'RegistryInstrumenter','inspect',stock,t['owner'],t['name'],t['descriptor']])
    return json.loads(text.strip().splitlines()[-1])


def resolve_registry(path,home,candidates):
    r=read(path)
    if r.get('schema_version')!='external-nondex-registry-design-1': raise ValueError('Unsupported registry schema')
    if r.get('nondex_revision')!='f1f407ce3e026f597567e7d96ee08cb08875690f': raise ValueError('NonDex revision mismatch')
    compat=r['compatibility']
    for suffix,key in [('lib/modules','modules_sha256'),('lib/src.zip','source_archive_sha256')]:
        if sha(home/suffix)!=compat[key]:raise ValueError('JDK identity mismatch: '+suffix)
    if compat['supported_modules']!=['java.base']:raise ValueError('Only java.base supported')
    all_entries=r['entries'];ids=[e['id'] for e in all_entries]
    if len(ids)!=len(set(ids)):raise ValueError('Duplicate extension ID')
    if not candidates or set(candidates)-set(ids):raise ValueError('Select existing staged entries with --candidate')
    selected=[];targets=set();helpers={}
    for e in all_entries:
        if e['id'] not in candidates:continue
        if e.get('enabled') is not False or e.get('validation_state')!='standalone_validated_not_integrated':
            raise ValueError('This first composer supports explicitly staged, disabled, standalone-validated entries only')
        t=e['target'];b=e['behavior'];g=e['guard'];h=e['hook'];conflict=e['stock_conflict']
        if t['module']!='java.base' or t['invocation']!='instance':raise ValueError('Unsupported target module/invocation')
        if t['owner']!='java/lang/Class':raise ValueError('The v1 receiver-name guard requires java.lang.Class targets')
        if not re.fullmatch(r'[A-Za-z_$][A-Za-z0-9_$/]*',t['owner']) or not re.fullmatch(r'[A-Za-z_$][A-Za-z0-9_$]*',t['name']):
            raise ValueError('Invalid target owner/name')
        if not re.fullmatch(r'\(\)\[L[A-Za-z0-9_$/]+;',t['descriptor']):raise ValueError('Only zero-argument reference-array methods supported in v1')
        target=(t['owner'],t['name'],t['descriptor'])
        if target in targets:raise ValueError('Conflicting entries for one method')
        targets.add(target)
        ret=t['descriptor'][2:]
        if b['kind']!='java_static_result_transform' or b['descriptor']!='('+ret+')'+ret:raise ValueError('Helper signature mismatch')
        if not re.fullmatch(r'[A-Za-z_$][A-Za-z0-9_$/]*',b['owner']) or not re.fullmatch(r'[A-Za-z_$][A-Za-z0-9_$]*',b['name']):raise ValueError('Invalid helper owner/name')
        if not re.fullmatch(r'(?:[A-Za-z_$][A-Za-z0-9_$]*\.)+',g['receiver_name_prefix']):raise ValueError('Prefix must be a dotted package boundary')
        if type(g['minimum_result_length']) is not int or g['minimum_result_length']<2:raise ValueError('Invalid result-size guard')
        if h['template']!='successful_reference_array_return_v1' or h['expected_target_methods']!=1 or h['expected_return_hooks']!=1:
            raise ValueError('Unsupported hook template/count')
        if e['choice']!={'adapter':'nondex_two_marker_permutation_v1','outcomes':['original','alternate']}:raise ValueError('Unsupported choice adapter')
        if conflict['policy'] not in ('add_uncovered','replace_exact_stock_hook'):raise ValueError('Unsupported conflict policy')
        if conflict['when_disabled_or_outside_guard']!='stock':raise ValueError('Unsupported stock fallback policy')
        expected=dict(owner='edu/illinois/nondex/shuffling/ControlNondeterminism',name='shuffle',descriptor='([Ljava/lang/Object;)[Ljava/lang/Object;')
        if conflict['policy']=='replace_exact_stock_hook' and (conflict['expected_callee']!=expected or conflict['expected_matches']!=1):
            raise ValueError('Unsupported replacement pattern/count')
        artifacts={}
        for name,row in [('source',b['source']),*[(k,v) for k,v in e['evidence'].items() if isinstance(v,dict)]]:
            p=(path.parent/row['path']).resolve();verify(dict(path=str(p),sha256=row['sha256']));artifacts[name]=identity(p)
        sr=read(artifacts['source_review']['path']);cr=read(artifacts['contract_review']['path']);execution=read(artifacts['standalone_execution']['path'])
        if (sr['status']!='behavior_validated_for_scope' or sr['transformation_sha256']!=artifacts['source']['sha256'] or
            sr['frozen_contract_review_sha256']!=artifacts['contract_review']['sha256'] or
            sr['replay_execution_sha256']!=artifacts['standalone_execution']['sha256'] or
            execution['status']!='confirmed_scoped_order_dependency' or
            execution['generated_helper_sha256']!=artifacts['source']['sha256']):raise ValueError('Unbound standalone review/execution evidence')
        if cr['api']!=t['owner'].replace('/','.')+'.'+t['name']+'()':raise ValueError('Contract target mismatch')
        if cr['jdk_source_sha256']!=compat['source_archive_sha256']:raise ValueError('Contract JDK mismatch')
        if b['owner'] in helpers and helpers[b['owner']]!=artifacts['source']['sha256']:raise ValueError('Helper binary name collision')
        helpers[b['owner']]=artifacts['source']['sha256']
        adapter='edu/illinois/nondex/extensions/runtime/E'+hashlib.sha256(e['id'].encode()).hexdigest()[:16]
        selected.append(dict(entry=e,artifacts=artifacts,adapter=adapter))
    return r,selected


def plan(a):
    out=a.output.resolve();out.mkdir(parents=True,exist_ok=False);home=a.java_home.resolve()
    try:
        for key,jar in (('instrumenter',a.instrumenter),('runtime',a.runtime)):
            if sha(jar)!=PINNED_STOCK_SHA256[key]:raise ValueError('Not the pinned stock NonDex '+key+' JAR: '+str(jar))
        registry,selected=resolve_registry(a.registry.resolve(),home,a.candidate)
        cp,jars=prepare_tools(home,a.asm_dir.resolve(),out/'tool')
        run(out,'stock-instrumentation',[home/'bin/java','-cp',os.pathsep.join(map(str,[a.instrumenter.resolve(),a.runtime.resolve()])),
            'edu.illinois.nondex.instr.Main',out/'stock.jar'])
        for index,item in enumerate(selected):
            facts=probe(home,cp,out/'stock.jar',item['entry'],out,'inspect-'+str(index))
            if facts['returns']!=1:raise ValueError('Unsupported return shape')
            policy=item['entry']['stock_conflict']['policy']
            if policy=='add_uncovered' and facts['all_nondex_calls']!=0:raise ValueError('Stock overlap: explicit replacement required')
            if policy=='replace_exact_stock_hook' and (facts['stock_hooks']!=1 or facts['all_nondex_calls']!=1):raise ValueError('Expected exact stock hook absent/ambiguous')
            item['inspection']=facts
        result=dict(status='staged_plan_ready',protocol=VERSION,registry=identity(a.registry),java_home=str(home),
            inputs=dict(instrumenter=identity(a.instrumenter),runtime=identity(a.runtime),modules=identity(home/'lib/modules'),
                sources=identity(home/'lib/src.zip'),java=identity(home/'bin/java'),javac=identity(home/'bin/javac'),
                python_tool=identity(Path(__file__)),java_tool=identity(TOOLS/'RegistryInstrumenter.java')),
            asm=[identity(p) for p in jars],stock=identity(out/'stock.jar'),selected=selected,production_admission=False,
            nondex_revision=registry['nondex_revision'],model_requests=0)
        result['fingerprint']=hashlib.sha256(json.dumps(result,sort_keys=True).encode()).hexdigest();write(out/'result.json',result)
        print(json.dumps(dict(status=result['status'],entries=[dict(id=i['entry']['id'],operation=i['entry']['stock_conflict']['policy']) for i in selected],fingerprint=result['fingerprint'])))
    except Exception as error:
        write(out/'result.json',dict(status='failed',error=str(error),model_requests=0));raise


def adapter_source(item):
    e=item['entry'];ret=e['target']['descriptor'][2:];typ=ret[2:-1].replace('/','.')+'[]'
    b=e['behavior'];owner=b['owner'].replace('/','.');prefix=json.dumps(e['guard']['receiver_name_prefix']);minimum=e['guard']['minimum_result_length']
    name=item['adapter'].rsplit('/',1)[1]
    fallback='return edu.illinois.nondex.shuffling.ControlNondeterminism.shuffle(result);' if e['stock_conflict']['policy']=='replace_exact_stock_hook' else 'return result;'
    return f'''package edu.illinois.nondex.extensions.runtime;
public final class {name} {{
 public static boolean enabled=true;
 // Fixture-only controls are separate from production disable/stock fallback.
 public static int fixtureMode=0;
 public static long eligible, choices, alternates, fallback;
 public static {typ} apply({typ} result, Class<?> receiver) {{
  if (!enabled || result==null || result.length<{minimum} || !receiver.getName().startsWith({prefix})) {{
   fallback++; {fallback}
  }}
  eligible++;
  if (fixtureMode==1) return result;
  if (fixtureMode==2) {{ alternates++; return {owner}.{b['name']}(result); }}
  Boolean[] markers={{Boolean.FALSE,Boolean.TRUE}};
  edu.illinois.nondex.shuffling.ControlNondeterminism.shuffle(markers);
  choices++;
  if (markers[0].booleanValue()) {{ alternates++; return {owner}.{b['name']}(result); }}
  return result;
 }}
}}
'''


def build(a):
    original=read(a.plan)
    if original['status']!='staged_plan_ready':raise ValueError('Completed staged plan required')
    expected=original['fingerprint'];check=dict(original);check.pop('fingerprint')
    if hashlib.sha256(json.dumps(check,sort_keys=True).encode()).hexdigest()!=expected:raise ValueError('Plan fingerprint mismatch')
    for row in [original['registry'],original['stock'],*original['inputs'].values(),*original['asm']]:verify(row)
    for item in original['selected']:
        for row in item['artifacts'].values():verify(row)
    out=a.output.resolve();out.mkdir(parents=True,exist_ok=False);home=Path(original['java_home'])
    result=dict(status='in_progress',plan=identity(a.plan),fingerprint=expected,model_requests=0,production_admission=False,entries=[])
    write(out/'result.json',result)
    try:
        cp,_=prepare_tools(home,Path(original['asm'][0]['path']).parents[2],out/'tool')
        stock=Path(original['stock']['path']);entries={}
        with zipfile.ZipFile(stock) as z:
            for name in z.namelist():
                if name in entries:raise ValueError('Duplicate stock ZIP entry')
                entries[name]=z.read(name)
        original_entries=dict(entries);changed=set();compiled=out/'compiled'
        for index,item in enumerate(original['selected']):
            e=item['entry'];b=e['behavior'];source=out/'source'/Path(b['owner']+'.java');source.parent.mkdir(parents=True,exist_ok=True)
            source.write_bytes(verify(item['artifacts']['source']).read_bytes())
            if sha(source)!=b['source']['sha256']:raise ValueError('Source changed during copy')
            adapter=out/'source'/Path(item['adapter']+'.java');adapter.parent.mkdir(parents=True,exist_ok=True);adapter.write_text(adapter_source(item))
            run(out,'compile-payload-'+str(index),[home/'bin/javac','--patch-module','java.base='+str(out/'source')+os.pathsep+original['inputs']['runtime']['path'],
                '-d',compiled,source,adapter])
            run(out,'verify-helper-'+str(index),[home/'bin/java','-cp',cp,'RegistryInstrumenter','helper',compiled/(b['owner']+'.class'),b['owner'],b['name'],b['descriptor']])
            intermediate=out/('input-'+str(index)+'.jar')
            zip_write(intermediate,entries)
            t=e['target'];target=out/('target-'+str(index)+'.class')
            text=run(out,'compose-'+str(index),[home/'bin/java','-cp',cp,'RegistryInstrumenter','compose',intermediate,t['owner'],t['name'],t['descriptor'],
                e['stock_conflict']['policy'],item['adapter'],e['hook']['expected_return_hooks'],target])
            entry=t['owner']+'.class';entries[entry]=target.read_bytes();changed.add(entry)
            result['entries'].append(dict(id=e['id'],adapter=item['adapter'],entry=e,source_sha256=sha(source),adapter_source_sha256=sha(adapter),
                inspection=json.loads(text.strip().splitlines()[-1])))
        allowed={i['entry']['behavior']['owner']+'.class' for i in original['selected']}|{i['adapter']+'.class' for i in original['selected']}
        actual={str(p.relative_to(compiled)) for p in compiled.rglob('*.class')}
        if actual!=allowed:raise ValueError('Unexpected generated class files')
        for name in sorted(actual):
            payload=(compiled/name).read_bytes()
            if name in entries and entries[name]!=payload:raise ValueError('Class collision: '+name)
            entries[name]=payload
        for name,data in original_entries.items():
            if name not in changed and entries[name]!=data:raise ValueError('Untargeted stock entry changed')
        result['untouched_stock_entries']=len(original_entries)-len(changed)
        result['stock']=identity(stock);result['runtime']=original['inputs']['runtime'];result['java_home']=str(home)
        result['class_manifest']={name:hashlib.sha256(data).hexdigest() for name,data in sorted(entries.items())}
        entries['META-INF/external-nondex.json']=json.dumps(dict(fingerprint=expected,entries=result['entries']),sort_keys=True).encode()
        zip_write(out/'augmented.jar',entries)
        result.update(status='staged_artifact_ready_requires_validation',artifact=identity(out/'augmented.jar'))
    except Exception as error:
        result.update(status='failed',error=str(error));raise
    finally:write(out/'result.json',result)
    print(json.dumps(dict(status=result['status'],artifact=result['artifact'],untouched_stock_entries=result['untouched_stock_entries'])))


def zip_write(path,entries):
    with zipfile.ZipFile(path,'w',compression=zipfile.ZIP_DEFLATED) as z:
        for name,data in sorted(entries.items()):
            info=zipfile.ZipInfo(name,date_time=(1980,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;z.writestr(info,data)


def validate(a):
    build_record=read(a.build)
    if build_record['status']!='staged_artifact_ready_requires_validation' or len(build_record['entries'])!=1:
        raise ValueError('The current control suite validates one staged Class extension at a time')
    artifact=verify(build_record['artifact']);runtime=verify(build_record['runtime']);stock=verify(build_record['stock'])
    item=build_record['entries'][0];entry=item['entry']
    if entry['target']!={'module':'java.base','owner':'java/lang/Class','name':'getDeclaredMethods','descriptor':'()[Ljava/lang/reflect/Method;','invocation':'instance'}:
        raise ValueError('Only Class reconstruction controls are currently registered')
    out=a.output.resolve();out.mkdir(parents=True,exist_ok=False);home=Path(build_record['java_home'])
    result=dict(status='in_progress',build=identity(a.build),artifact=identity(artifact),runtime=identity(runtime),
        validator=identity(Path(__file__)),probe_template=identity(TOOLS/'RegistryProbe.java.template'),
        model_requests=0,production_admission=False,commands={},decisions={},limitations=[
            'Staged Class reconstruction, not new API coverage or stock Maven-plugin integration.',
            'Single-threaded pinned Java 11 fixture controls; no broad subject/other-JDK validation.',
            'Seed replay is conditional on the same opportunity trace, not identical reflection order across JVMs.'])
    write(out/'result.json',result)
    try:
        name=item['adapter'].split('/')[-1]
        source=out/'source/orderfixture/RegistryProbe.java';source.parent.mkdir(parents=True)
        text=(TOOLS/'RegistryProbe.java.template').read_text().replace('@ADAPTER@',item['adapter'].replace('/','.')).replace('@SHORT@',name)
        source.write_text(text)
        isolated=out/'source/orderfixture/IsolatedTarget.java'
        shutil.copyfile(ROOT/'experiments/class-ordering/src/orderfixture/IsolatedTarget.java',isolated)
        classes=out/'classes';patch=os.pathsep.join(map(str,[artifact,runtime]))
        exports=['--add-exports','java.base/edu.illinois.nondex.common=ALL-UNNAMED',
            '--add-exports','java.base/edu.illinois.nondex.shuffling=ALL-UNNAMED',
            '--add-exports','java.base/edu.illinois.nondex.extensions.runtime=ALL-UNNAMED']
        run(out,'compile-probe',[home/'bin/javac','--patch-module','java.base='+patch,*exports,'-d',classes,source,isolated])
        compiled=Path(a.build).resolve().parent/'compiled'
        cases=[('plain','plain','FULL',933178,'NONE',False,'plain'),
               ('stock','stock','FULL',933178,r'java\.base/java\.lang\.Class\.getDeclaredMethods.*',False,'stock'),
               ('paired','paired','FULL',933178,r'java\.base/java\.lang\.Class\.getDeclaredMethods.*',False,'augmented'),
               ('members','members','FULL',933178,'.*',False,'augmented'),
               ('package','package','FULL',933178,'.*',False,'augmented'),
               ('disabled','disabled','FULL',933178,r'java\.base/java\.lang\.Class\.getDeclaredMethods.*',False,'augmented'),
               ('outside','outside','FULL',933178,r'java\.base/java\.lang\.Class\.getDeclaredMethods.*',False,'augmented'),
               ('filter-excluded','seeded','FULL',933178,'NONE',True,'augmented'),
               ('range-excluded','seeded','FULL',933178,r'java\.base/java\.lang\.Class\.getDeclaredMethods.*',True,'augmented'),
               ('stock-builtins','builtins','FULL',933178,r'java\.base/java\.lang\.Class\.getDeclaredFields.*',False,'stock'),
               ('augmented-builtins','builtins','FULL',933178,r'java\.base/java\.lang\.Class\.getDeclaredFields.*',False,'augmented')]
        for mode in ('FULL','ONE'):
            for seed in (933178,974622,1016066):
                for repeat in (1,2):cases.append((mode+'-'+str(seed)+'-'+str(repeat),'seeded',mode,seed,r'java\.base/java\.lang\.Class\.getDeclaredMethods.*',False,'augmented'))
        for label,operation,mode,seed,filter_value,excluded,variant in cases:
            folder=out/label;folder.mkdir()
            paths={'augmented':[artifact,runtime],'stock':[stock,compiled,runtime],'plain':[compiled,runtime]}[variant]
            argv=[home/'bin/java','-Xverify:all','--patch-module','java.base='+os.pathsep.join(map(str,paths)),*exports,
                '-DnondexMode='+mode,'-DnondexSeed='+str(seed),'-DnondexFilter='+filter_value,
                '-DnondexStart='+('9223372036854775807' if label=='range-excluded' else '0'),
                '-DnondexDir='+str(folder),'-DnondexExecid=run','-DnondexLogging=OFF',
                '-Dprobe.excluded='+str(excluded).lower(),'-cp',classes,'orderfixture.RegistryProbe',operation]
            if operation=='package':argv.append(classes/'orderfixture/IsolatedTarget.class')
            result['commands'][label]=dict(argv=list(map(str,argv)),exit_code=None,log=label+'.log')
            write(out/'result.json',result)
            output=run(out,label,argv,timeout=60)
            result['commands'][label]['exit_code']=0
            if label.startswith(('FULL-','ONE-')):
                match=re.search(r'decisions=([01]{24})',output)
                if not match:raise ValueError('Missing actual choice trace')
                result['decisions'][label]=match[1]
            write(out/'result.json',result)
        for mode in ('FULL','ONE'):
            for seed in (933178,974622,1016066):
                if result['decisions'][f'{mode}-{seed}-1']!=result['decisions'][f'{mode}-{seed}-2']:
                    raise ValueError('Seed replay differed for the controlled call trace')
        if not any('1' in value for key,value in result['decisions'].items() if key.startswith('FULL-')):
            raise ValueError('No seeded payload activation observed')
        result.update(status='integrated_controls_passed_requires_review',same_jvm_order_witness='passed',
            security_branches='both passed with hook_delta=0',stock_fallback='disabled and out-of-scope passed',
            unchanged_builtins='stock and augmented probes passed',seed_replay='FULL/ONE, three seeds, two repetitions passed')
    except Exception as error:
        result.update(status='failed',error=str(error));raise
    finally:
        result['artifacts']={str(p.relative_to(out)):sha(p) for p in sorted(out.rglob('*')) if p.is_file() and p.name!='result.json'}
        write(out/'result.json',result)
    print(json.dumps(dict(status=result['status'],cases=len(result['commands']),model_requests=0)))


def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='stage',required=True)
    q=sub.add_parser('plan');q.add_argument('--registry',type=Path,required=True);q.add_argument('--candidate',action='append',required=True)
    q.add_argument('--java-home',type=Path,default=DEFAULT_HOME);q.add_argument('--instrumenter',type=Path,default=DEFAULT_INSTR)
    q.add_argument('--runtime',type=Path,default=DEFAULT_RUNTIME);q.add_argument('--asm-dir',type=Path,default=DEFAULT_ASM)
    q.add_argument('--output',type=Path,required=True)
    q=sub.add_parser('build');q.add_argument('--plan',type=Path,required=True);q.add_argument('--output',type=Path,required=True)
    q=sub.add_parser('validate');q.add_argument('--build',type=Path,required=True);q.add_argument('--output',type=Path,required=True)
    a=p.parse_args();dict(plan=plan,build=build,validate=validate)[a.stage](a)


if __name__=='__main__':main()
