#!/usr/bin/env python3
"""Print a compact per-stage table from a run_subjects.py result.json."""
import json
import sys

r = json.load(open(sys.argv[1]))
print(r['case'], r['test'], r['candidate'], 'status=' + r['status'], 'nondex=' + (r['nondex'].get('revision') or r['nondex']['content_sha256'])[:12])
for label, stage in r['stages'].items():
    if 'executions' not in stage:
        s = stage.get('surefire', {})
        print(f"  {label:18} exit={stage['exit_code']} tests={s.get('tests')} failures={s.get('failures')} errors={s.get('errors')}")
        continue
    shuffled = [e for e in stage['executions'] if e['seed'] is not None]
    failing = [e for e in shuffled if e['surefire']['failures'] + e['surefire']['errors']]
    print(f"  {label:18} exit={stage['exit_code']} executions={len(shuffled)} failing={len(failing)}")
    for e in shuffled:
        ext = '; '.join(f"alt={v.get('alternates')}/elig={v.get('eligible')}/inv={v.get('invocations')}"
                        for v in e['extensions'].values()) or 'no extension report'
        msg = e['failures'][0]['message'][:90] if e['failures'] else ''
        print(f"     seed={e['seed']:<8} tests={e['surefire']['tests']} fail={e['surefire']['failures']+e['surefire']['errors']} "
              f"shuffles={e.get('invocations', {}).get('SHUFFLES')} {ext} {msg}")
