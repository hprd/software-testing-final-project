#!/usr/bin/env python3
"""Focused blind extraction probe for the frozen NonDex documentation excerpts."""
import argparse
import hashlib
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import orchestrator

PROMPT = ('Extract atomic statements from every supplied source. Return one JSON object '
 'with {"statements":[{"source_id":"...","claim":"...","category":"obligation|prohibition|permission|no_guarantee|unspecified_condition|exception_requirement|advice_or_context|unclear",'
 '"condition":"...","quote":"exact substring"}],"unprocessed_source_ids":[],"unknowns":[]}. '
 'A source may contain multiple statements. Separate an optional operation, its required behavior if supported, '
 'its conditions and its exceptions. An @throws clause describes an exception requirement under a condition, not a prohibition. Preserve unspecified versus undefined. '
 'Treat implementation details as context. Quote exact text from the supplied canonical source including Javadoc tags. '
 'Do not infer missing guarantees or propose alternatives. List any source you cannot fully process.')
CATEGORIES = {'obligation','prohibition','permission','no_guarantee','unspecified_condition','exception_requirement','advice_or_context','unclear'}

def canonicalize(text):
    """Strip only comment line prefixes; map every retained character to its original offset."""
    chars=[]; offsets=[]; start=0
    for line in text.splitlines(keepends=True):
        m=re.match(r'\s*\*(?: ?)',line)
        skip=m.end() if m else 0
        for i in range(skip,len(line)):
            chars.append(line[i]); offsets.append(start+i)
        start+=len(line)
    return ''.join(chars),offsets

def validate(parsed, sources):
    errors=[]
    rows=parsed.get('statements')
    if not isinstance(rows,list): return ['statements must be a list']
    byid={s['id']:s['text'] for s in sources}
    if len(byid)!=len(sources): errors.append('duplicate source ID')
    referenced=set()
    norm=lambda s: re.sub(r'\s+',' ',s).strip()
    for i,row in enumerate(rows):
        if not isinstance(row,dict): errors.append(f'statement {i}: not an object'); continue
        sid=row.get('source_id'); quote=row.get('quote')
        if sid not in byid: errors.append(f'statement {i}: unknown source'); continue
        referenced.add(sid)
        if not isinstance(quote,str) or len(norm(quote))<8 or norm(quote) not in norm(byid[sid]): errors.append(f'statement {i}: invalid quotation')
        if row.get('category') not in CATEGORIES: errors.append(f'statement {i}: invalid category')
        if not isinstance(row.get('claim'),str) or not row['claim'].strip() or not isinstance(row.get('condition'),str): errors.append(f'statement {i}: invalid claim or condition')
    unprocessed=parsed.get('unprocessed_source_ids'); unknowns=parsed.get('unknowns')
    if not isinstance(unprocessed,list) or any(x not in byid for x in unprocessed): errors.append('invalid unprocessed source IDs')
    elif unprocessed: errors.append('source IDs explicitly unprocessed: '+', '.join(unprocessed))
    if not isinstance(unknowns,list): errors.append('unknowns must be a list')
    missing=set(byid)-referenced
    if missing: errors.append('sources without statements: '+', '.join(sorted(missing)))
    return errors

def main():
    p=argparse.ArgumentParser();p.add_argument('--input',type=pathlib.Path,required=True);p.add_argument('--output',type=pathlib.Path,required=True);p.add_argument('--endpoint',default='http://127.0.0.1:8080/v1/chat/completions');p.add_argument('--model',default='local-coder');p.add_argument('--timeout',type=int,default=600);a=p.parse_args()
    if a.output.exists(): p.error('output exists')
    data=json.loads(a.input.read_text()); sources=[s for s in data['sources'] if s['id'] in {'H1','H2','I2'}]
    if {s['id'] for s in sources}!={'H1','H2','I2'}: p.error('required sources missing')
    originals=sources
    sources=[]; transformations={}
    for source in originals:
        canonical,offsets=canonicalize(source['text'])
        sources.append({**source,'text':canonical})
        transformations[source['id']]={'canonical_text':canonical,'original_offsets':offsets}
    result={'input_sha256':hashlib.sha256(a.input.read_bytes()).hexdigest(),'source_ids':[s['id'] for s in sources], 'transformations':transformations,'prompt':PROMPT,'model':a.model,'endpoint':a.endpoint,'status':'in_progress'}
    try:
        response=orchestrator.ask(a.endpoint,a.model,PROMPT,{'sources':sources},a.timeout)
        result['response']=response;result['validation_errors']=validate(response['parsed'],sources)
        result['status']='needs_manual_review' if not result['validation_errors'] else 'invalid_requires_review'
    except (ValueError,TypeError,KeyError,OSError) as e:
        result.update(status='error',error=str(e))
    orchestrator.atomic_write(a.output,result);print(result['status']);return 0 if result['status']=='needs_manual_review' else 1
if __name__=='__main__':raise SystemExit(main())
