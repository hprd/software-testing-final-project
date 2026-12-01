"""Explicit reviewed-input routing retains coverage, provenance and original answers."""
import copy
import io
import json
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import analyze_api as m


with tempfile.TemporaryDirectory() as temporary:
    root = Path(temporary)
    text = 'Returns all values in any order.'
    part = dict(id='d', kind='javadoc', symbol='Example.f()', text=text,
                sha256=m.hashlib.sha256(text.encode()).hexdigest())
    bundle = dict(stage='documentation', api=dict(id='a', owner='Example', signature='f()'),
                  documentation=[part], implementation=[], gaps=[])
    document = root/'documentation.json';m.write(document, bundle)
    parsed = dict(status='alternatives_found', facts=[dict(kind='guarantee', promise='Return every value.', conditions='Successful call.',
                  source='doc1', quote=text)], alternatives=[dict(outcomes=['[A,B]', '[B,A]'], behavior='[A,B] or [B,A]', conditions='Two values.',
                  preserves=['Every value'], why_allowed='Order unspecified.', source='doc1', quote=text)],
                  missing_information=[], coverage=[dict(source='doc1', kind='promise', facts=[1], reason='Return contract.')])
    original = root/'original.json'
    m.write(original, dict(stage='classification', prompt_version='extension-v2-docs-first-9-plain-text-distinct-behaviors', parsed=dict(status='none_found', facts=[], alternatives=[])))
    candidate = root/'reviewed.json'
    record = dict(status='reviewed_development_input', documentation_sha256=m.sha(document), parsed=parsed,
                  development_review=dict(reviewer='Test reviewer', scope='Explicit test development input.',
                  corrections=['Recover explicitly documented ordering freedom.'], original_classification='original.json',
                  original_classification_sha256=m.sha(original)))
    m.write(candidate, record)

    def rejected(record_value, flag=True):
        m.write(candidate, record_value)
        try:
            m.load_candidate(candidate, document, bundle, flag)
        except ValueError:
            return
        raise AssertionError('Invalid development input accepted')

    rejected(record, flag=False)
    assert m.load_candidate(candidate, document, bundle, True) == record
    legacy = copy.deepcopy(record)
    legacy['parsed']['facts'][0].pop('kind')
    legacy['parsed']['alternatives'][0].pop('outcomes')
    rejected(legacy)  # Reviewed inputs also require the current schema by default.
    m.write(candidate, legacy)
    assert m.load_candidate(candidate, document, bundle, True, True) == legacy
    try: m.load_candidate(candidate, document, bundle, False, True)
    except ValueError: pass
    else: raise AssertionError('Legacy replay without reviewed input accepted')
    saved_original = original.read_bytes()
    updated = json.loads(saved_original)
    updated['prompt_version'] = m.VERSION
    m.write(original, updated)
    legacy['development_review']['original_classification_sha256'] = m.sha(original)
    m.write(candidate, legacy)
    try: m.load_candidate(candidate, document, bundle, True, True)
    except ValueError: pass
    else: raise AssertionError('Current model evidence accepted as historical replay')
    original.write_bytes(saved_original)
    legacy['development_review']['original_classification_sha256'] = m.sha(original)
    legacy['parsed']['coverage'] = []
    m.write(candidate, legacy)
    try: m.load_candidate(candidate, document, bundle, True, True)
    except ValueError: pass
    else: raise AssertionError('Legacy replay bypassed coverage')
    bad = copy.deepcopy(record);bad['parsed']['coverage'] = [];rejected(bad)
    bad = copy.deepcopy(record);bad['documentation_sha256'] = 'wrong';rejected(bad)
    bad = copy.deepcopy(record);bad['development_review']['corrections'] = [];rejected(bad)
    m.write(candidate, record)
    original.write_text(original.read_text()+' ')
    rejected(record)
    record['development_review']['original_classification_sha256'] = m.sha(original)
    m.write(candidate, record)
    source = 'return values;'
    implementation = dict(stage='implementation', api=bundle['api'], implementation=[dict(id='s1', text=source,
                          sha256=m.hashlib.sha256(source.encode()).hexdigest())], gaps=[],
                          provenance=dict(documentation_sha256=m.sha(document), classification_sha256=m.sha(candidate)))
    m.write(root/'implementation.json', implementation)

    def endpoint(request, timeout):
        if request.full_url.endswith('/v1/models'):
            answer = {'data': [{'id': 'fake'}]}
        elif request.full_url.endswith('/apply-template'):
            answer = {'prompt': 'test prompt'}
        elif request.full_url.endswith('/tokenize'):
            answer = {'tokens': [1, 2]}
        else:
            body = json.loads(request.data)
            payload = json.loads(body['messages'][1]['content'].split('INPUT JSON:\n')[1])
            assert 'original_model_classification' not in payload
            assert payload['development_review']['corrections'] == record['development_review']['corrections']
            assert payload['required_guarantees'] == parsed['facts']
            answer = {'choices': [{'finish_reason': 'stop', 'message': {'content': json.dumps(dict(
                reviews=[dict(alternative_number=1, decision='needs_context', reason='Test-only judgment.',
                              change_point='s1 return', conditions=[], tests=['membership'])], missing_information=[]))}}]}
        return io.BytesIO(json.dumps(answer).encode())

    argv = ['analyze_api', '--documentation', str(document), '--classification', str(candidate),
            '--implementation', str(root/'implementation.json'), '--reviewed-input', '--output', str(root/'assessment')]
    with patch.object(sys, 'argv', argv), patch.object(m.urllib.request, 'urlopen', endpoint):
        m.main()
    saved = json.loads((root/'assessment/result.json').read_text())
    assert saved['candidate_origin'] == 'reviewed_development_input'
    assert saved['original_classification_sha256'] == m.sha(original)
    assert saved['status'] == 'implementation_assessment_requires_review'

print('PASS: explicit reviewed routing, unchanged quotation/coverage gates, original-answer integrity and full assessment attribution')
