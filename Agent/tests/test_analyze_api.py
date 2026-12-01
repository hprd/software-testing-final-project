"""Evidence gates and request isolation using a deterministic fake endpoint."""
import copy
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
spec=importlib.util.spec_from_file_location('analyze_api',ROOT/'analyze_api.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
text='Returns {@code X} in any order.'
doc={'id':'d1','symbol':'Example.f()','contract_role':'method','text':text,
     'sha256':hashlib.sha256(text.encode()).hexdigest(),'kind':'javadoc','source_root':'/audit-only/source','start_line':2}
bundle={'stage':'documentation','api':{'id':'a','owner':'Example','signature':'f()'},'documentation':[doc],'implementation':[], 'reference_edges':[{'audit_only':'not model context'}], 'gaps':[],
        'provenance':{'java_version':'Temurin 11.0.33+10','input_source_hashes':['audit-only-hash']}}
parsed={'status':'alternatives_found',
        'facts':[{'kind':'guarantee','promise':'returns X','conditions':'all valid inputs','source':'doc1','quote':text}],
        'alternatives':[{'behavior':'one order or another order','conditions':'valid input','outcomes':['[X,Y]','[Y,X]'],'preserves':['returns X'],
                         'why_allowed':'order freedom','source':'doc1','quote':text}], 'missing_information':[],
        'coverage':[{'source':'doc1','kind':'promise','facts':[1],'reason':'States the result contract'}]}
parsed['facts'].append({'kind':'no_guarantee','promise':'No order is promised','conditions':'All valid inputs','source':'doc1','quote':'in any order.'})
parsed['coverage'][0]['facts']=[1,2]
m.validate_classification(parsed,bundle)
for kind in ('guarantee','permission','no_guarantee','undefined_condition','unspecified_condition'):
 sample=copy.deepcopy(parsed);sample['facts'][0]['kind']=kind
 m.validate_classification(sample,bundle)  # Structural acceptance is not semantic endorsement.
for change in ['quote','source','preserves','status','fact_kind','missing_outcomes','same_outcomes','extra_outcome','empty_outcome']:
 bad=copy.deepcopy(parsed)
 if change=='quote':bad['facts'][0]['quote']='Returns X in a fixed order.'
 elif change=='source':bad['alternatives'][0]['source']='invented'
 elif change=='preserves':bad['alternatives'][0]['preserves']=[]
 elif change=='status':bad['status']='none_found'
 elif change=='fact_kind':bad['facts'][0]['kind']='invented'
 elif change=='missing_outcomes':bad['alternatives'][0].pop('outcomes')
 elif change=='same_outcomes':bad['alternatives'][0]['outcomes']=['same',' SAME ']
 elif change=='extra_outcome':bad['alternatives'][0]['outcomes']=['a','b','c']
 else:bad['alternatives'][0]['outcomes']=['a','']
 try:m.validate_classification(bad,bundle)
 except ValueError:pass
 else:raise AssertionError(change+' was not rejected')
for status in ('none_found','unclear'):
 m.validate_classification({'status':status,'facts':[],'alternatives':[],'missing_information':[],
                            'coverage':[{'source':'doc1','kind':'background','facts':[],'reason':'Test-only passage accounting'}]},bundle)
inference=copy.deepcopy(parsed)
inference['alternatives'][0].update(source='',quote='',why_allowed='Inference requiring review')
m.validate_classification(inference,bundle)

# Plain text ignores markup/decoration; words and literal symbols stay meaningful.
raw='''/**
 * The returned values have
 * no particular order. Use {@code 2 * count}.
 */'''
quote='The returned values have no particular order. Use {@code 2 * count}.'
sources={'d':{'text':raw}}
for allowed in (quote, raw, 'The returned values\n have   no particular order. Use 2 * count.'):
 m.check_quote({'excerpt_id':'d','quote':allowed},sources)
for forbidden in (quote.replace('no particular','a fixed'), quote.replace('2 * count','2 count'),
                  quote.replace('values have no','values ... no'),
                  quote.replace('Use','use'), quote.replace('order.','order!')):
 try:m.check_quote({'excerpt_id':'d','quote':forbidden},sources)
 except ValueError:pass
 else:raise AssertionError('Changed quotation accepted: '+forbidden)
assert m.normalized('/** One-line documentation. */')=='One-line documentation.'
assert 'Zero, one or two alternatives is completely fine' in m.CLASSIFY
assert 'A required outcome remains a guarantee when it applies only under an if-condition' in m.CLASSIFY
assert 'dimension' not in (m.SYSTEM+m.CLASSIFY+m.ASSESS).lower()
formatted='''/** The result does <em>not</em> change.
 * <p>Use {@code List<T>} &amp; {@literal <clinit>}.
 * <p>See {@link Example#f() the method}. Keep 2 * count.
 */'''
plain='The result does not change. Use List<T> & <clinit>. See the method. Keep 2 * count.'
m.check_quote({'excerpt_id':'d','quote':plain},{'d':{'text':formatted}})
assert m.normalized(formatted)==plain
assert m.normalized('Keep <mark>all</mark> values.<style>x{color:red}</style><script>alert(1)</script>')=='Keep all values.'
assert m.normalized('First&nbsp;value &#38; second value.')=='First value & second value.'
assert m.normalized('Use {@code Class<?>}.')==m.normalized('Use Class<?>.')=='Use Class<?>.'
for changed in (plain.replace('not change','change'),plain.replace('List<T>','List'),plain.replace('2 * count','2 count')):
 try:m.check_quote({'excerpt_id':'d','quote':changed},{'d':{'text':formatted}})
 except ValueError:pass
 else:raise AssertionError('Meaningful text removed: '+changed)

# Regression: the actual latest response's em/p formatting must not reject it.
evidence=ROOT.parent/'experiments/documentation-first/evidence'
saved=json.loads((evidence/'classification-4/result.json').read_text())['parsed']
saved_bundle=json.loads((evidence/'selection-preparation/bundles/4e63fb7351743955ccbc.json').read_text())
m.validate_classification(saved,saved_bundle,check_coverage=False,require_current_schema=False)
try:m.validate_classification(saved,saved_bundle,check_coverage=False)
except ValueError:pass
else:raise AssertionError('Historical facts without current kind/outcome fields passed the live gate')

with tempfile.TemporaryDirectory() as tmp:
 tmp=Path(tmp);path=tmp/'documentation.json';path.write_text(json.dumps(bundle))
 calls=[]
 def endpoint(req,timeout):
  route=req.full_url;calls.append(route)
  if route.endswith('/v1/models'):answer={'data':[{'id':'fake'}]}
  elif route.endswith('/apply-template'):answer={'prompt':'Rendered prompt'}
  elif route.endswith('/tokenize'):answer={'tokens':[1,2,3]}
  else:
   request=json.loads(req.data);payload=json.loads(request['messages'][1]['content'].split('INPUT JSON:\n')[1])
   assert all(set(p)=={'id','symbol','role','text'} for p in payload['documentation'])
   assert payload['documentation'][0]['text']=='Returns X in any order.'
   assert not {'stage','environment','reference_edges','gaps'} & payload.keys()
   assert payload['api']=='Example.f()'
   if 'classification' not in payload:
    assert 'implementation' not in payload
    reply=parsed
   else:
    assert payload['implementation'][0]['id']=='s1' and payload['classification']=={k:v for k,v in parsed.items() if k!='facts'}
    assert payload['required_guarantees']==parsed['facts']
    assert payload['implementation_documentation']==m.model_documents([doc], 'helper_doc')
    reply={'reviews':[{'alternative_number':1,'decision':'needs_context','reason':'Native gap at s1',
                       'change_point':'return','conditions':[],'tests':['multiset']}], 'missing_information':['native']}
   answer={'choices':[{'finish_reason':'stop','message':{'content':json.dumps(reply)}}]}
  return io.BytesIO(json.dumps(answer).encode())
 argv=['analyze_api','--documentation',str(path),'--output',str(tmp/'good')]
 with patch.object(sys,'argv',argv),patch.object(m.urllib.request,'urlopen',endpoint):m.main()
 result=json.loads((tmp/'good/result.json').read_text());assert result['status']=='classification_proposal_requires_review' and result['semantic_validation']=='not_established'
 assert json.loads((tmp/'good/source-map.json').read_text())['doc1']==doc
 request=json.loads((tmp/'good/request.json').read_text())
 assert '/audit-only/source' not in request['messages'][1]['content'] and 'audit-only-hash' not in request['messages'][1]['content']
 assert m.recorded_java_version(bundle,path)=='Temurin 11.0.33+10'
 def without_coverage(req,timeout):
  answer=json.load(endpoint(req,timeout))
  if req.full_url.endswith('/v1/chat/completions'):
   invalid=json.loads(answer['choices'][0]['message']['content']);invalid.pop('coverage')
   answer['choices'][0]['message']['content']=json.dumps(invalid)
  return io.BytesIO(json.dumps(answer).encode())
 with patch.object(sys,'argv',argv[:-1]+[str(tmp/'missing-coverage')]),patch.object(m.urllib.request,'urlopen',without_coverage):
  try:m.main()
  except ValueError:pass
  else:raise AssertionError('Missing coverage accepted')
 assert json.loads((tmp/'missing-coverage/result.json').read_text())['status']=='error'
 assert json.loads((tmp/'missing-coverage/coverage-check.json').read_text())['status']=='incomplete'
 calls.clear()
 with patch.object(sys,'argv',argv[:-1]+[str(tmp/'too-small'),'--context-window','100']),patch.object(m.urllib.request,'urlopen',endpoint):
  try:m.main()
  except ValueError:pass
  else:raise AssertionError('Token budget not enforced')
 assert not any(c.endswith('/v1/chat/completions') for c in calls)
 assert json.loads((tmp/'too-small/result.json').read_text())['status']=='error'
 source='return result;'
 implementation={'stage':'implementation','api':bundle['api'],'implementation':[{'id':'s1','text':source,'sha256':hashlib.sha256(source.encode()).hexdigest()}],
                 'documentation':[doc],'gaps':[{'kind':'native_boundary'}],
                 'provenance':{'documentation_sha256':m.sha(path),'classification_sha256':m.sha(tmp/'good/result.json')}}
 implpath=tmp/'implementation.json';implpath.write_text(json.dumps(implementation))
 assess=argv[:-1]+[str(tmp/'assessment'),'--implementation',str(implpath),'--classification',str(tmp/'good/result.json')]
 with patch.object(sys,'argv',assess),patch.object(m.urllib.request,'urlopen',endpoint):m.main()
 checked=json.loads((tmp/'assessment/result.json').read_text());assert checked['status']=='implementation_assessment_requires_review'
 assert checked['parsed']['reviews'][0]['decision']=='needs_context'
 implementation['provenance']['classification_sha256']='wrong';implpath.write_text(json.dumps(implementation));calls.clear()
 with patch.object(sys,'argv',assess),patch.object(m.urllib.request,'urlopen',endpoint):
  try:m.main()
  except ValueError:pass
  else:raise AssertionError('Mismatched expansion accepted')
 assert calls==[]
print('PASS: plain-text quotations/rendering, meaningful-word/symbol checks, compact inputs, distinct-behavior instructions, source/provenance gates, both LLM interfaces and token budget')
