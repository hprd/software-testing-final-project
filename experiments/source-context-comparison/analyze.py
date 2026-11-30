#!/usr/bin/env python3
"""Check observed extraction against the reference cases and summarize raw outputs."""
import argparse, collections, json, pathlib
p=argparse.ArgumentParser();p.add_argument('run',type=pathlib.Path);a=p.parse_args()
summary={}; excerpts=['# Extracted reference excerpts\n\nThese are JavaParser source slices from the pinned JDK, selected for inspection. Spoon raw slices are in `spoon.json`. Supplementary lookups are explicitly selected by the harness, not discovered by call traversal.\n']
for tool in ['javaparser','spoon']:
 j=json.loads((a.run/(tool+'.json')).read_text());assert 'fatal_error' not in j
 assert not j.get('parse_problems') and not j.get('diagnostics')
 assert j['runtime']=='11.0.33+10'
 rows=[]
 for root in j['roots']:
  methods=root['result']['methods'];calls=[c for m in methods for c in m['calls']]
  assert not root['result']['queued_after_node_cap'];assert not any(c['resolution']=='unresolved' for c in calls)
  rows.append({'target':root['target'],'method_or_constructor_declarations':len(methods),'call_expressions':len(calls),
    'call_resolution':dict(collections.Counter(c['resolution'] for c in calls)),
    'source_targets_with_body':sum(c.get('has_body') is True for c in calls),
    'source_targets_without_body':sum(c.get('has_body') is False for c in calls),
    'field_reference_attempt_errors':sum('error' in f for m in methods for f in m['fields'])})
  texts=[m['source']['text'] for m in methods];joined='\n'.join(texts)
  if 'Hashtable' in root['target']:
   docs=root['javadoc']; docs=docs[0] if isinstance(docs,list) else docs
   cls=root['class_javadoc']; cls=cls[0] if isinstance(cls,list) else cls
   assert 'undefined' in docs['text'] and '<em>not</em> fail-fast' in cls['text']
   assert len(methods)==3 and 'getEnumeration(KEYS)' in joined and 'new Enumerator<>' in joined
   assert not any('nextElement()' in t for t in texts)
  else:
   assert len(methods)==10 and 'FindOps.makeRef(true)' in joined
   assert not any('boolean mustFindFirst = StreamOpFlag.ORDERED.isKnown' in t for t in texts)
   fields='\n'.join(f.get('source',{}).get('text','') for m in methods for f in m['fields'] if f.get('source'))
   assert 'OP_FIND_FIRST' in fields and 'new FindOp<>(true' in fields
  if tool=='javaparser':
   excerpts.append('## '+root['target']+'\n')
   for m in methods[:3]:excerpts.append('`'+m['source']['file']+'`\n\n```java\n'+m['source']['text']+'\n```\n')
 lookups=j['explicit_supplementary_lookups']
 assert all(len(x['matches'])==(4 if x['lookup']==['FindOps.java','accept'] else 1) for x in lookups),[(x['lookup'],len(x['matches'])) for x in lookups]
 docs=next(x for x in lookups if x['lookup']==['Stream.java','findFirst'])['matches'][0]['javadoc']
 if isinstance(docs,list):docs=docs[0]
 assert 'no encounter order, then any element may be returned.' in docs['text']
 parallel=next(x for x in lookups if x['lookup']==['FindOps.java','evaluateParallel'])['matches'][0]['source']['text']
 assert 'StreamOpFlag.ORDERED.isKnown(helper.getStreamAndOpFlags())' in parallel
 if tool=='javaparser':
  for x in lookups:
   for match in x['matches']:
    excerpts.append('## Explicit lookup: '+'#'.join(x['lookup'])+'\n\n```java\n'+match['source']['text']+'\n```\n')
 summary[tool]={'tool':j['tool'],'elapsed_ms':j['elapsed_ms'],'roots':rows,'supplementary_lookup_queries':len(lookups),'supplementary_matches':sum(len(x['matches']) for x in lookups),'diagnostics':0}
(a.run/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
(a.run/'EXCERPTS.md').write_text('\n'.join(excerpts))
print(json.dumps(summary,indent=2))
