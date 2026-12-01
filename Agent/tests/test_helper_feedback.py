"""Real compile/repair/execution loop with a fake model; no live inference."""
import sys as _sys, pathlib as _pathlib; _sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parents[1])); import project_paths  # noqa: E402
import copy
import io
import json
import os
from pathlib import Path
import sys
import subprocess
import tempfile
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'Agent'))
import helper_feedback as m

JAVA=Path(os.environ.get('CONTEXT_TEST_JAVA_HOME',str(project_paths.JAVA_HOME)))
ASM=Path(os.environ.get('CONTEXT_TEST_ASM',str(project_paths.ASM_JAR)))
REVIEW=ROOT/'experiments/class-ordering/evidence/helper-1/contract-review.json'
VALID='''package java.lang;
import java.lang.reflect.Method;
public final class ClassOrderingWitness {
 public static long calls, reversals;
 public static Method[] reverse(Method[] result, Class<?> receiver) {
  ++calls;
  if (receiver.getName().startsWith("orderfixture.") && result.length > 1) {
   ++reversals;
   for (int left=0, right=result.length-1; left<right; ++left, --right) {
    Method saved=result[left]; result[left]=result[right]; result[right]=saved;
   }
  }
  return result;
 }
}
'''

with tempfile.TemporaryDirectory() as temporary:
    temp=Path(temporary);inferences=[]
    def endpoint(request,timeout):
        if request.full_url.endswith('/v1/models'):answer=dict(data=[dict(id='fake-test')])
        elif request.full_url.endswith('/apply-template'):answer=dict(prompt='test prompt')
        elif request.full_url.endswith('/tokenize'):answer=dict(tokens=[1,2])
        else:
            body=json.loads(request.data);text=body['messages'][1]['content']
            payload=json.loads(text.split('INPUT JSON:\n')[1])
            assert len(payload['required_guarantees'])==19
            assert len(payload['interfaces']['files'])==1
            assert 'EXPECTED_ORDER_DEPENDENCY' not in text
            assert 'class DirectControls' not in text and 'ClassWriter' not in text
            if inferences:
                assert 'error:' in payload['repair']['execution_feedback']['logs']['compile-helper']
                assert payload['repair']['previous_response']
            source='this is deliberately invalid Java;' if not inferences else VALID
            inferences.append(payload)
            parsed=dict(files=[dict(path=m.HELPER,content=source)],explanation='Fake test implementation.',unresolved=[])
            answer=dict(choices=[dict(finish_reason='stop',message=dict(content=json.dumps(parsed)))])
        return io.BytesIO(json.dumps(answer).encode())
    out=temp/'loop'
    argv=['helper_feedback','--contract-review',str(REVIEW),'--java-home',str(JAVA),
          '--asm',str(ASM),'--output',str(out),'--model','fake-test']
    with patch.object(sys,'argv',argv),patch.object(m.urllib.request,'urlopen',endpoint):
        assert m.main()==0
    result=json.loads((out/'result.json').read_text())
    assert result['status']=='checks_passed_requires_source_review' and result['accepted_attempt']=='repair'
    assert len(result['attempts'])==2 and result['model_requests']==2
    assert not result['attempts'][0]['passed'] and result['attempts'][1]['passed']
    execution=json.loads((out/'repair-execution/result.json').read_text())
    assert execution['reference_helper_used'] is False and execution['deterministic_transformer_used'] is True
    assert execution['both_security_branches']=='passed_unmodified_and_patched'
    assert execution['commands']['direct-helper-controls']['exit_code']==0
    receipt,source=m.candidate(out/'repair');assert source==VALID.encode()
    path=out/'repair/src'/m.HELPER;path.write_bytes(source+b' ')
    try:m.candidate(out/'repair')
    except ValueError:pass
    else:raise AssertionError('Edited helper accepted')
    # A compiling helper with the wrong behavior must fail before instrumentation.
    noop=temp/'noop';(noop/'src/java/lang').mkdir(parents=True)
    wrong=VALID.replace('receiver.getName().startsWith("orderfixture.")', 'false')
    parsed=dict(files=[dict(path=m.HELPER,content=wrong)],explanation='Synthetic wrong-behavior control.',unresolved=[])
    raw=json.dumps(parsed)
    m.write(noop/'parsed.json',parsed)
    m.write(noop/'response.json',dict(choices=[dict(finish_reason='stop',message=dict(content=raw))]))
    (noop/'response.txt').write_text(raw)
    (noop/'input.json').write_bytes((out/'repair/input.json').read_bytes())
    (noop/'src'/m.HELPER).write_bytes(wrong.encode())
    m.write(noop/'result.json',dict(receipt,helper_sha256=m.sha(noop/'src'/m.HELPER)))
    passed,feedback=m.execute(noop,temp/'noop-execution',JAVA,ASM)
    assert not passed and 'reversal counter mismatch' in feedback['logs']['direct-helper-controls']
    assert 'transform' not in feedback['commands']
    compiled=temp/'compile-only'
    subprocess.run([sys.executable,str(ROOT/'experiments/class-ordering/run.py'),'--helper-generation',str(noop),
        '--java-home',str(JAVA),'--asm',str(ASM),'--output',str(compiled),'--compile-only'],check=True,stdout=subprocess.DEVNULL)
    record=json.loads((compiled/'result.json').read_text())
    assert record['status']=='compiled_without_execution' and 'direct-helper-controls' not in record['commands']
    with patch.object(m.urllib.request,'urlopen',endpoint):
        blocked=m.generate(inferences[0],out/'third','http://fake','fake-test',out/'model-requests.json',repair=True)
    assert blocked['model_requests']==0 and blocked['status']=='error' and len(inferences)==2
    bad=copy.deepcopy(json.loads(REVIEW.read_text()))
    for row in bad['artifacts'].values(): row['path']=str((REVIEW.parent/row['path']).resolve())
    bad['artifacts']['classification']['sha256']='wrong'
    m.write(temp/'bad-review.json',bad)
    try:m.load_inputs(temp/'bad-review.json')
    except ValueError:pass
    else:raise AssertionError('Changed frozen review accepted')
    # A deterministic transformer failure is not a request to repair the helper.
    tooling=temp/'tooling-failure'
    def valid_endpoint(request,timeout):
        if request.full_url.endswith('/v1/chat/completions'):
            parsed=dict(files=[dict(path=m.HELPER,content=VALID)],explanation='Fake valid helper.',unresolved=[])
            answer=dict(choices=[dict(finish_reason='stop',message=dict(content=json.dumps(parsed)))])
            return io.BytesIO(json.dumps(answer).encode())
        return endpoint(request,timeout)
    for failed_command in ('transform','baseline-recheck'):
        tooling=temp/failed_command
        tooling_argv=argv.copy();tooling_argv[tooling_argv.index('--output')+1]=str(tooling)
        with patch.object(sys,'argv',tooling_argv), \
             patch.object(m.urllib.request,'urlopen',valid_endpoint), \
             patch.object(m,'execute',return_value=(False,dict(status='inconclusive',commands={failed_command:dict(exit_code=1)}))):
            assert m.main()==1
        record=json.loads((tooling/'result.json').read_text())
        assert record['status']=='inconclusive_tooling_failure' and record['model_requests']==1

print('PASS: real initial compile failure, log-driven single repair, direct/instrumented/security controls, exact source preservation, review boundary and exhausted budget')
