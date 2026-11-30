"""Reviewed miniature reference contracts for conservative passage selection."""
import copy
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from documentation_selection import select_documentation

target='''/** Returns all values, in unspecified order.
 * @return all values, including duplicates
 * @throws IllegalStateException if closed
 * @since 1.0
 */'''
type_doc='''/** General background that might contain an unrecognized requirement.
 * <p>Implementations must preserve value identity.
 * <p>Only when the input is non-null does this requirement apply.
 * <ul>
 * <li>Keep duplicates.
 * <p>Do not break the list into unrelated fragments.
 * </li></ul>
 * @author Example Author
 *   continued author information
 * @see Other#navigation()
 * @since 1.0
 */'''
inherited='''/** Preserve the identical reference, even for null inputs. */'''
definition='''/** Ordering means the relative position of values. */'''
parts=[]
for i,(text,role) in enumerate(((target,'method'),(type_doc,'declaring_type'),(inherited,'inherited_method'),(definition,'definition'))):
 parts.append({'id':str(i),'text':text,'contract_role':role,'start_line':100,'end_line':100+len(text.split('\n'))-1})
original=copy.deepcopy(parts)
bundle={'documentation':parts,'budget':{'included_chars':sum(len(p['text']) for p in parts)}}
result=select_documentation(bundle)
selected=result['documentation']; joined='\n'.join(p['text'] for p in selected)
assert next(p for p in selected if p['category']=='target_contract')['text']==target
assert next(p for p in selected if p['category']=='inherited_requirements')['text']==inherited
assert next(p for p in selected if p['category']=='needed_definitions')['text']==definition
for required in ('preserve value identity','Only when the input is non-null','Keep duplicates','General background','@throws','@since 1.0'):
 assert required in joined, required
assert 'Example Author' not in joined and 'Other#navigation' not in joined
assert any('Uncertain type-prose' in p['selection_reason'] for p in selected)
assert any('Keep duplicates' in p['text'] and 'Do not break the list' in p['text'] for p in selected)
assert result['documentation_candidates']==original
for part in selected:
 source=next(p for p in original if p['id']==part['candidate_id'])
 assert part['text']=='\n'.join(source['text'].split('\n')[part['start_line']-100:part['end_line']-99])
assert {p['category'] for p in selected}=={'target_contract','inherited_requirements','needed_definitions','related_constraints'}
assert any(x['selection']=='excluded' for x in result['selection_decisions'])
assert result['budget']['included_chars']<=result['budget']['candidate_chars']
print('PASS: full target/inherited contracts, definitions, conditional type constraints, list boundaries, uncertain-prose fallback, metadata exclusion and original source ranges')
