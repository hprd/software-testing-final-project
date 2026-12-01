"""Generated transformation failure/repair with real deterministic adapter/API controls."""
import io
import json
import os
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'Agent'))
import helper_feedback as m

JAVA=Path(os.environ.get('CONTEXT_TEST_JAVA_HOME','/misc/scratch/hkp423/testing-tools/source-context-comparison/jdk-11.0.33+10'))
ASM=Path(os.environ.get('CONTEXT_TEST_ASM','/misc/scratch/hkp423/testing-tools/maven-repository/org/ow2/asm/asm/9.9/asm-9.9.jar'))
REVIEW=ROOT/'experiments/class-ordering/evidence/transformation-1/paired-contract-review.json'
VALID='''package java.lang;
import java.lang.reflect.Method;
public final class ClassOrderingTransformation {
 public static Method[] perturb(Method[] result) {
  for (int a=0,b=result.length-1; a<b; a++,b--) {
   Method held=result[a]; result[a]=result[b]; result[b]=held;
  }
  return result;
 }
}
'''
WRONG='''package java.lang;
public final class ClassOrderingTransformation {
 public static java.lang.reflect.Method[] perturb(java.lang.reflect.Method[] result) { return result; }
}
'''

with tempfile.TemporaryDirectory() as temporary:
    root=Path(temporary);out=root/'loop';calls=[]
    def endpoint(request,timeout):
        if request.full_url.endswith('/v1/models'):answer=dict(data=[dict(id='fake')])
        elif request.full_url.endswith('/apply-template'):answer=dict(prompt='test prompt')
        elif request.full_url.endswith('/tokenize'):answer=dict(tokens=[1])
        else:
            body=json.loads(request.data)
            payload=json.loads(body['messages'][1]['content'].split('INPUT JSON:\n')[1])
            assert payload['generation_target']==m.TRANSFORMATION
            interface=payload['interfaces']['files'][0]
            assert interface['path']==m.TRANSFORMATION and len(payload['interfaces']['files'])==1
            assert 'ClassOrderingWitness.java' not in json.dumps(interface)
            if calls:
                assert 'failed reversal at length=2' in payload['repair']['execution_feedback']['logs']['direct-transformation-controls']
            parsed=dict(files=[dict(path=m.TRANSFORMATION,content=VALID if calls else WRONG)],
                        explanation='Synthetic transformation only.',unresolved=[])
            calls.append(payload)
            answer=dict(choices=[dict(finish_reason='stop',message=dict(content=json.dumps(parsed)))])
        return io.BytesIO(json.dumps(answer).encode())
    argv=['helper_feedback','--contract-review',str(REVIEW),'--java-home',str(JAVA),
          '--asm',str(ASM),'--output',str(out),'--transformation-only']
    with patch.object(sys,'argv',argv),patch.object(m.urllib.request,'urlopen',endpoint):
        assert m.main()==0
    summary=json.loads((out/'result.json').read_text())
    assert summary['model_requests']==2 and summary['accepted_attempt']=='repair'
    assert summary['status']=='checks_passed_requires_source_review' and summary['deterministic_guard_and_counters']
    initial=json.loads((out/'initial-execution/result.json').read_text())
    assert 'transform' not in initial['commands'] and initial['commands']['direct-transformation-controls']['exit_code']==1
    executed=json.loads((out/'repair-execution/result.json').read_text())
    assert executed['status']=='confirmed_scoped_order_dependency' and executed['deterministic_guard_and_counters']
    assert executed['both_security_branches']=='passed_unmodified_and_patched' and executed['baseline_recheck']=='passed'
    assert executed['order_comparison_scope'].startswith('same JVM')
    assert 'same-jvm-order-witness' in executed['commands'] and 'baseline-order-test' not in executed['commands']
    assert 'SAME_JVM_BASELINE_PERTURBATION_RECHECK_PASSED' in (out/'repair-execution/same-jvm-order-witness.log').read_text()
    assert (out/'repair-execution/src/java/lang/ClassOrderingWitness.java').read_bytes()==(
        ROOT/'experiments/class-ordering/src-deterministic/java/lang/ClassOrderingWitness.java').read_bytes()
    assert (out/'repair-execution/src/java/lang/ClassOrderingTransformation.java').read_bytes()==VALID.encode()
    for name in ['direct-transformation-controls','direct-helper-controls','perturbed-controls']:
        assert executed['commands'][name]['exit_code']==0
    assert len(calls)==2
print('PASS: transformation-only interface, wrong kernel rejection before instrumentation, diagnostic-driven single repair, deterministic scope/counters, API/security/recheck controls')
