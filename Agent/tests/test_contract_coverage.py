"""Coverage regressions using pinned source and supplied expected facts, no LLM."""
import copy
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import analyze_api as m
import contract_coverage

ROOT=Path(__file__).resolve().parents[1]
evidence=ROOT.parent/'experiments/documentation-first/evidence'
bundle=json.loads((evidence/'selection-preparation/bundles/4e63fb7351743955ccbc.json').read_text())


def supplied_proposal(bundle):
    docs=m.model_documents(bundle['documentation'])
    facts, coverage=[],[]
    for doc in docs:
        background=doc['text'].startswith(('@see','@since','@author','@jls','@version'))
        if not background:
            facts.append({'kind':'guarantee','promise':doc['text'],'conditions':'All conditions in the quoted passage apply',
                          'source':doc['id'],'quote':doc['text']})
        coverage.append({'source':doc['id'],'kind':'background' if background else 'promise',
                         'facts':[] if background else [len(facts)],
                         'reason':'Explicitly supplied test evidence; not an LLM classification'})
    order=next(d for d in docs if 'not in any' in m.normalized(d['text']))
    return {'status':'alternatives_found','facts':facts,'coverage':coverage,
            'alternatives':[{'behavior':'Method order may be A,B or B,A','conditions':'Two distinguishable methods','outcomes':['[A, B]','[B, A]'],
                             'preserves':['Every extracted guarantee remains binding'],
                             'why_allowed':'Ordering unspecified','source':order['id'],
                             'quote':'The elements in the returned array are not sorted and are not in any particular order.'}],
            'missing_information':[]}


def check_registry_references():
    registry_experiment = ROOT.parent / 'experiments' / 'registry-generation'
    for api in ('hashtable', 'files-list'):
        bundle_path, = (registry_experiment / 'evidence' / 'docs-v2' / api / 'bundles').glob('*.json')
        api_bundle = json.loads(bundle_path.read_text())
        docs = {d['id']: d for d in m.model_documents(api_bundle['documentation'])}
        reviewed = json.loads((registry_experiment / 'reviewed' / f'{api}.json').read_text())
        facts = copy.deepcopy(reviewed['facts'])
        for fact in facts:
            fact['quote'] = docs[fact['source']]['text']
        rows = []
        for source in docs:
            numbers = [i for i, fact in enumerate(facts, 1) if fact['source'] == source]
            rows.append({'source': source, 'kind': 'promise' if numbers else 'background',
                         'facts': numbers, 'reason': 'Supplied reference control'})
        proposal = dict(reviewed, facts=facts, coverage=rows)
        report = contract_coverage.report(proposal, api_bundle, docs, m.normalized)
        if api == 'hashtable':
            assert report['status'] == 'passed', report
            facts[-1]['kind'] = 'permission'
            docs['doc9.p1']['symbol'] = 'java.util.Hashtable.keys()'
            report = contract_coverage.report(proposal, api_bundle, docs, m.normalized)
            assert 'Reference contract text missing: all_dictionary_keys' in report['errors']
            assert 'Required guarantee/condition evidence omitted: exhaustion_exception' in report['errors']
        else:
            exception = next(fact for fact in facts if fact['source'] == 'doc1.p10')
            omission = 'Required guarantee/condition evidence omitted: optional_not_directory_exception'
            # The historical review labeled the optional subtype a guarantee.
            assert report['errors'] == [omission], report
            exception['kind'] = 'permission'
            assert contract_coverage.report(proposal, api_bundle, docs, m.normalized)['status'] == 'passed'
            exception['promise'] = 'NotDirectoryException is thrown when the path is not a directory'
            report = contract_coverage.report(proposal, api_bundle, docs, m.normalized)
            assert omission in report['errors']


if __name__=='__main__':
    good=supplied_proposal(bundle);m.validate_classification(good,bundle)
    docs={d['id']:d for d in m.model_documents(bundle['documentation'])}
    for i, original in enumerate(bundle['documentation'],1):
        key='doc'+str(i)
        pieces=[d['text'] for d in docs.values() if d['id']==key or d['id'].startswith(key+'.p')]
        assert m.normalized(' '.join(pieces))==m.normalized(original['text'])
    assert sum(d['symbol']==bundle['api']['owner']+'.'+bundle['api']['signature'] for d in docs.values())>1
    report=contract_coverage.report(good,bundle,docs,m.normalized)
    assert report['status']=='passed' and len(report['requirements'])==9
    assert report['semantic_validation']=='not_established'
    for phrase, expected in [('class or interface with no','no_declared_methods'),
                             ('array type, a primitive','array_primitive_void'),
                             ('@throws  SecurityException','security_manager_condition')]:
        bad=copy.deepcopy(good)
        # Labeling a requirement as background must not bypass the known control.
        wanted=next(d['id'] for d in docs.values() if m.normalized(phrase) in m.normalized(d['text']))
        row=next(r for r in bad['coverage'] if r['source']==wanted);row.update(kind='background',facts=[])
        result=contract_coverage.report(bad,bundle,docs,m.normalized)
        assert any(expected in error for error in result['errors']),result
    bad=copy.deepcopy(good)
    security=next(f for f in bad['facts'] if '@throws' in f['quote'] and 'accessDeclaredMembers' in f['quote'])
    security['quote']="the caller's class loader is not the same as the class loader of this class"
    m.validate_classification(bad,bundle,check_coverage=False)
    result=contract_coverage.report(bad,bundle,docs,m.normalized)
    assert any('package_access_denied' in x for x in result['errors'])
    for variant in ('missing_row','duplicate','unknown','unclear','duplicate_behavior'):
        bad=copy.deepcopy(good)
        if variant=='missing_row':bad['coverage'].pop()
        elif variant=='duplicate':bad['coverage'].append(copy.deepcopy(bad['coverage'][0]))
        elif variant=='unknown':bad['coverage'][0]['source']='invented'
        elif variant=='unclear':bad['coverage'][0].update(kind='unclear',facts=[]);bad['missing_information']=['Need clarification']
        else:bad['alternatives'].append(copy.deepcopy(bad['alternatives'][0]))
        try:m.validate_classification(bad,bundle)
        except ValueError:pass
        else:raise AssertionError(variant+' passed')
    # Latest actual model output is still valid old-schema evidence, but cannot
    # satisfy the new coverage protocol by being silently reused.
    historical=json.loads((evidence/'classification-5/result.json').read_text())['parsed']
    m.validate_classification(historical,bundle,check_coverage=False,require_current_schema=False)
    result=contract_coverage.report(historical,bundle,docs,m.normalized)
    assert result['status']=='incomplete' and 'Missing coverage array' in result['errors']
    check_registry_references()
    print('PASS: passage accounting, pinned nine-rule Class evidence, security branches, empty cases, unresolved/duplicate rejection and historical reuse gate; no semantic verification claimed')
