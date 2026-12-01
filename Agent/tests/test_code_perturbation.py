"""Generation/review provenance, immutable extraction and budget controls; no live model."""
import io
import json
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'Agent'))
import code_perturbation as m

EVIDENCE = ROOT/'experiments/class-ordering/evidence/run-1'
inputs = [
    '--documentation',str(EVIDENCE/'preparation/bundles/4e63fb7351743955ccbc.json'),
    '--classification',str(EVIDENCE/'reviewed/result.json'),'--reviewed-input','--legacy-reviewed-schema',
    '--implementation',str(EVIDENCE/'expansion/implementation.json'),
    '--assessment',str(EVIDENCE/'assessment/result.json'),
]
reply = dict(files=[dict(path=name,content='// test-only bytes, deliberately no implementation\n') for name in m.FILES],
             explanation='Test extraction only; not compilable Java.',unresolved=[])
for paths in (['../escape.java',m.FILES[1]],[m.FILES[0],m.FILES[0]]):
    bad=dict(reply,files=[dict(path=name,content='x') for name in paths])
    try:m.files_from_response(bad)
    except ValueError:pass
    else:raise AssertionError('Unsafe/duplicate path accepted')

with tempfile.TemporaryDirectory() as tmp:
    tmp=Path(tmp); ledger=tmp/'ledger.json'; inference=[]
    truncate=False
    force_accept_incomplete=False
    def endpoint(request,timeout):
        if request.full_url.endswith('/v1/models'):answer={'data':[{'id':'fake'}]}
        elif request.full_url.endswith('/apply-template'):answer={'prompt':'test prompt'}
        elif request.full_url.endswith('/tokenize'):answer={'tokens':[1,2,3]}
        else:
            inference.append(request.full_url)
            body=json.loads(request.data)
            text=body['messages'][1]['content']
            payload=json.loads(text.split('INPUT JSON:\n')[1])
            assert len(payload['required_guarantees'])==18
            assert 'Assistant-authored scoped reconstruction helper' not in text
            assert 'EXPECTED_ORDER_DEPENDENCY' not in text
            if 'candidate_files' in payload:
                assert 'repair' not in payload
                assert all(f['content']==reply['files'][0]['content'] for f in payload['candidate_files'])
                result=dict(decision='accept_for_execution' if payload['candidate_complete'] or force_accept_incomplete else 'reject',reason='Fake test judgment.',issues=[],missing_information=[],
                    guarantee_checks=[dict(guarantee_number=i,verdict='preserved',reason='Test-only evidence.') for i in range(1,19)])
            else:
                result=reply
                assert payload['call_2_assessment']['reviews'][0]['decision']=='eligible_for_external_review'
            answer={'choices':[{'finish_reason':'length' if truncate else 'stop','message':{'content':json.dumps(result)}}]}
        return io.BytesIO(json.dumps(answer).encode())

    def run(args):
        with patch.object(sys,'argv',['code_perturbation',*args,'--ledger',str(ledger)]),patch.object(m.urllib.request,'urlopen',endpoint):
            m.main()

    generation=tmp/'generation'
    run(['--stage','generate',*inputs,'--output',str(generation)])
    receipt,sources=m.candidate_sources(generation)
    assert receipt['reference_source_supplied'] is False and receipt['model_requests']==1
    for name,source in sources.items():assert (generation/'src'/name).read_bytes()==source.encode()
    first=generation/'src'/m.FILES[0];original=first.read_bytes();first.write_bytes(original+b' ')
    try:m.candidate_sources(generation)
    except ValueError:pass
    else:raise AssertionError('Edited generated code accepted')
    first.write_bytes(original)
    run(['--stage','review','--generation',str(generation),'--output',str(tmp/'review')])
    saved=json.loads((tmp/'review/result.json').read_text())
    assert saved['decision']=='accept_for_execution' and saved['input_artifacts']['generation']==m.sha(generation/'result.json')
    assert len(json.loads(ledger.read_text())['requests'])==2
    partial=tmp/'partial';partial.mkdir()
    partial_reply=dict(reply,files=reply['files'][:1]);content=json.dumps(partial_reply)
    m.write(partial/'parsed.json',partial_reply)
    (partial/'response.txt').write_text(content)
    m.write(partial/'response.json',{'choices':[{'finish_reason':'stop','message':{'content':content}}]})
    (partial/'input.json').write_bytes((generation/'input.json').read_bytes())
    m.write(partial/'result.json',dict(receipt,status='error'))
    assert len(m.candidate_sources(partial,allow_incomplete=True)[1])==1
    run(['--stage','review','--generation',str(partial),'--output',str(tmp/'partial-review')])
    assert json.loads((tmp/'partial-review/result.json').read_text())['decision']=='reject'
    force_accept_incomplete=True
    try:run(['--stage','review','--generation',str(partial),'--output',str(tmp/'bad-review')])
    except ValueError:pass
    else:raise AssertionError('Incomplete implementation accepted because a model approved it')
    force_accept_incomplete=False
    failed_feedback=json.loads((tmp/'partial-review/result.json').read_text())
    failed_feedback.update(status='error',error='Recorded synthetic review validation error')
    m.write(tmp/'partial-review/result.json',failed_feedback)
    repair=['--stage','generate',*inputs,'--repair-of',str(partial),'--feedback',str(tmp/'partial-review/result.json')]
    run([*repair,'--output',str(tmp/'repair')])
    assert json.loads((tmp/'repair/result.json').read_text())['attempt_kind']=='repair'
    run(['--stage','review','--generation',str(tmp/'repair'),'--output',str(tmp/'repair-review')])
    before=len(inference)
    try:run([*repair,'--output',str(tmp/'second-repair')])
    except ValueError:pass
    else:raise AssertionError('Second repair was allowed')
    assert len(inference)==before
    bad_review=json.loads((tmp/'review/parsed.json').read_text())
    bad_review['guarantee_checks'][0]['guarantee_number']=2
    try:m.check_review(bad_review,18)
    except ValueError:pass
    else:raise AssertionError('Duplicate guarantee accounting accepted')
    truncate=True
    try:run(['--stage','generate',*inputs,'--output',str(tmp/'truncated')])
    except ValueError:pass
    else:raise AssertionError('Truncated answer accepted')
    assert (tmp/'truncated/response.txt').exists() and not (tmp/'truncated/src').exists()
    budget=json.loads(ledger.read_text());budget['requests']*=3
    m.write(ledger,budget);before=len(inference)
    try:run(['--stage','generate',*inputs,'--output',str(tmp/'budget')])
    except ValueError:pass
    else:raise AssertionError('Shared request budget exceeded')
    assert len(inference)==before

print('PASS: generation/review interfaces, withheld reference/control source, exact extraction, tamper/path rejection, guarantee accounting, truncation preservation and shared budget')
