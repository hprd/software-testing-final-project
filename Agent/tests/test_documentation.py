"""Integration checks for docs-only extraction, inheritance, references and cache validity."""
import sys as _sys, pathlib as _pathlib; _sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parents[1])); import project_paths  # noqa: E402
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
JAVA = os.environ.get('CONTEXT_TEST_JAVA_HOME', str(project_paths.JAVA_HOME))
common = ['python3.11', str(ROOT/'prepare_context.py'), '--java-home', JAVA, '--offline', '--no-check-existing-support',
          '--maven', os.environ.get('CONTEXT_TEST_MAVEN', str(project_paths.MAVEN))]
common += ['--maven-repo', os.environ.get('CONTEXT_TEST_MAVEN_REPO', str(project_paths.MAVEN_REPO))]
with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp);cache = tmp/'cache'
    def run(name, source, selected, *extra):
        out=tmp/name
        subprocess.run(common+['--source',str(source),'--select',selected,'--output',str(out),'--cache-dir',str(cache),*extra],check=True,stdout=subprocess.DEVNULL)
        manifest=json.loads((out/'manifest.json').read_text());assert manifest['settings']['stage']=='documentation'
        return json.loads((out/manifest['bundles'][0]['bundle']).read_text()),manifest
    fixture=ROOT/'tests/context-fixture/DeclaredMethodsFixture.java'
    first,manifest=run('first',fixture,'java.lang.Class.getDeclaredMethods()','--main-class','DeclaredMethodsFixture')
    assert first['implementation']==[] and first['stage']=='documentation' and first['cache']['status']=='miss'
    assert all(x['kind']=='javadoc' for x in first['documentation'])
    assert 'not sorted' in '\n'.join(x['text'] for x in first['documentation'])
    assert 'privateGetDeclaredMethods' not in json.dumps(first)
    assert not any(g['kind']=='native_boundary' for g in first['gaps'])
    assert first['reference_edges'] and first['parse_cache']['hits']>0
    assert first['selection_policy']['version']=='four-contract-categories-1'
    assert any(p['category']=='target_contract' for p in first['documentation'])
    assert first['documentation_candidates']
    # A supplied test proposal exercises expansion routing, not model discovery.
    import sys
    sys.path.insert(0, str(ROOT))
    from analyze_api import validate_classification
    document=tmp/'first'/manifest['bundles'][0]['bundle']
    method=next(x for x in first['documentation'] if x['contract_role']=='method')
    from test_contract_coverage import supplied_proposal
    proposal=supplied_proposal(first)
    validate_classification(proposal,first)
    classification=tmp/'test-classification.json'
    record={'status':'classification_proposal_requires_review','documentation_sha256':hashlib.sha256(document.read_bytes()).hexdigest(),
            'parsed':proposal,'origin':'test-supplied; not an LLM result'}
    classification.write_text(json.dumps(record))
    expand=['python3.11',str(ROOT/'expand_implementation.py'),'--preparation',str(tmp/'first'),
            '--classification',str(classification),'--java-home',JAVA]
    subprocess.run(expand+['--output',str(tmp/'expanded')],check=True,stdout=subprocess.DEVNULL)
    expanded=json.loads((tmp/'expanded/implementation.json').read_text())
    code='\n'.join(x['text'] for x in expanded['implementation'])
    assert expanded['stage']=='implementation' and expanded['selection_policy']=='root_return_path'
    assert 'copyMethods' in code and 'privateGetDeclaredMethods' in code
    assert any(x['kind']=='native_boundary' for x in expanded['gaps'])
    assert any(x['kind']=='root_nonreturn_dependency_deferred' for x in expanded['gaps'])
    assert not expanded['approved_for_generation']
    assert expanded['required_guarantees']==proposal['facts']
    record['parsed']=dict(proposal,status='none_found',alternatives=[])
    classification.write_text(json.dumps(record))
    rejected=subprocess.run(expand+['--output',str(tmp/'rejected')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    assert rejected.returncode and not (tmp/'rejected').exists()
    again,reused=run('again',fixture,'java.lang.Class.getDeclaredMethods()')
    assert again['cache']['status']=='hit'
    assert not any(c['stage'].startswith('context-') for c in reused['commands'])
    assert [x['id'] for x in first['documentation']]==[x['id'] for x in again['documentation']]
    for part in again['documentation']:
        assert '/again/' in part['source_root']
        lines=(Path(part['source_root'])/part['file']).read_text().splitlines()
        assert '\n'.join(lines[part['start_line']-1:part['end_line']])==part['text']
    # Corrupt a cached payload: it must be preserved and not trusted.
    caches=list(cache.glob('*.json'));assert len(caches)==1
    original=caches[0].read_bytes();bad=json.loads(original);bad['bundle']['documentation'][0]['text']='fabricated'
    caches[0].write_text(json.dumps(bad));corrupt=caches[0].read_bytes()
    fresh,corruption=run('corruption',fixture,'java.lang.Class.getDeclaredMethods()')
    assert fresh['cache']['status']=='invalid_preserved' and caches[0].read_bytes()==corrupt
    assert corruption['cache_errors']
    # Source modification invalidates the extraction cache, even if the target API is the same.
    project=tmp/'project/src';project.mkdir(parents=True)
    source=project/'Changed.java';source.write_text('class Changed { void f(){ Changed.class.getDeclaredMethods(); } }')
    changed,_=run('changed1',source,'java.lang.Class.getDeclaredMethods()')
    source.write_text(source.read_text()+'\n// changed source identity\n')
    changed2,_=run('changed2',source,'java.lang.Class.getDeclaredMethods()')
    assert changed['cache']['status']==changed2['cache']['status']=='miss'
    inherited,inherit_manifest=run('inherited',ROOT/'tests/docs-fixture/docsfixture/DocsInput.java','docsfixture.Base.echo(java.lang.String)',
                                '--source-root',str(ROOT/'tests/docs-fixture'),'--main-class','docsfixture.DocsInput')
    text='\n'.join(x['text'] for x in inherited['documentation'])
    assert 'identical argument reference' in text and 'IMPLEMENTATION_SECRET' not in text and 'distinct overload' not in text
    assert 'All implementations must preserve argument identity' in text and 'This includes null arguments' in text
    assert 'EXCLUDED_AUTHOR_METADATA' not in text and 'EXCLUDED_DEFINITION_AUTHOR' not in text
    assert {p['category'] for p in inherited['documentation']}=={'target_contract','inherited_requirements','needed_definitions','related_constraints'}
    for part in inherited['documentation']:
        lines=(Path(part['source_root'])/part['file']).read_text().splitlines()
        assert '\n'.join(lines[part['start_line']-1:part['end_line']])==part['text']
    assert any(e['kind']=='inherited_contract' and e['resolution']=='resolved' for e in inherited['reference_edges'])
    assert not any(g['kind']=='inheritDoc_unresolved' for g in inherited['gaps'])
    assert any(e['reference']=='MissingContract#rule()' and e['resolution']=='unresolved' for e in inherited['reference_edges'])
    assert any(e['kind']=='see_also' and e['selection']=='excluded' for e in inherited['reference_edges'])
    stream,_=run('stream',ROOT/'tests/docs-fixture/docsfixture/StreamInput.java','java.util.stream.Stream.findFirst()',
                 '--source-root',str(ROOT/'tests/docs-fixture'),'--main-class','docsfixture.StreamInput')
    definitions=[x for x in stream['documentation'] if x['contract_role']=='definition']
    assert any('encounter order' in x['text'] and x['symbol'].endswith('#Ordering') for x in definitions)
    assert any(e['kind']=='term_definition' and e['resolution']=='resolved' for e in stream['reference_edges'])
    assert stream['implementation']==[]
    assert any(p['category']=='needed_definitions' for p in stream['documentation'])
    protocol,_=run('protocol',ROOT/'tests/docs-fixture/docsfixture/ProtocolInput.java','docsfixture.ProtocolInput.open()',
                   '--source-root',str(ROOT/'tests/docs-fixture'),'--main-class','docsfixture.ProtocolInput')
    protocol_text='\n'.join(p['text'] for p in protocol['documentation'])
    assert 'NoSuchElementException when exhausted' in protocol_text
    assert any(p['contract_role']=='return_protocol_method' and p['category']=='related_constraints' for p in protocol['documentation'])
print('PASS: docs-only isolation, conditional return-path expansion, native/deferred gaps, negative classification gate, linked references, generic inheritance, overloads, cache reuse/invalidation and corruption preservation')
