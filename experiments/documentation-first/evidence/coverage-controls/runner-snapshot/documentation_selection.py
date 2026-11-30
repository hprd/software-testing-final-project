"""Conservative source-preserving selection of four documentation categories.

Structural selection is automated. Applicability of unclassified type prose is
not: retain it as an explicit fallback rather than discard possible guarantees.
"""
import copy
import hashlib
import re

VERSION = 'four-contract-categories-1'
CATEGORIES = ('target_contract', 'inherited_requirements', 'needed_definitions', 'related_constraints')
_CONSTRAINT = re.compile(r'\b(must|shall|required|guarantee\w*|only|unless|always|never|unspecified|order\w*|if)\b', re.I)
_BOUNDARY = re.compile(r'^\s*(?:<p\b|<h[1-6]\b|@[A-Za-z])', re.I)
_CONTAINER = re.compile(r'<(/?)(ul|ol|dl|pre|table|blockquote)\b[^>]*>', re.I)
_NAVIGATION = re.compile(r'^@(author|since|version|see)\b')


def content(line):
    line = re.sub(r'^\s*/\*\*', '', line)
    line = re.sub(r'^\s*\*(?:[ \t]|$)', '', line)
    return re.sub(r'\*/\s*$', '', line).strip()


def blocks(text):
    """Line-aligned blocks; never split inside lists, preformatted text or tables."""
    lines = text.split('\n')
    start, depth = 0, 0
    for i, line in enumerate(lines):
        clean = content(line)
        if i > start and depth == 0 and _BOUNDARY.match(clean):
            yield start, i, '\n'.join(lines[start:i])
            start = i
        for tag in _CONTAINER.finditer(clean):
            depth = max(0, depth + (-1 if tag.group(1) else 1))
    yield start, len(lines), '\n'.join(lines[start:])


def category(part):
    role = part.get('contract_role', '')
    if role == 'method':
        return 'target_contract'
    if role == 'inherited_method' or 'Ancestor type contract' in part.get('reason', ''):
        return 'inherited_requirements'
    if role in ('definition', 'linked_type'):
        return 'needed_definitions'
    return 'related_constraints'


def select_documentation(bundle):
    candidates = copy.deepcopy(bundle['documentation'])
    selected, decisions = [], []
    for part in candidates:
        cat = category(part)
        role = part.get('contract_role', '')
        # Method contracts and anchored definitions are indivisible evidence.
        split_type = role in ('declaring_type', 'linked_type', 'return_protocol')
        choices = list(blocks(part['text'])) if split_type else [(0, len(part['text'].split('\n')), part['text'])]
        for begin, end, text in choices:
            plain = '\n'.join(content(line) for line in text.split('\n')).strip()
            navigation = split_type and bool(_NAVIGATION.match(plain))
            fallback = split_type and not navigation and not _CONSTRAINT.search(plain)
            reason = ('Type navigation/release/author metadata; method contracts are never filtered this way'
                      if navigation else 'Retained whole method contract or referenced definition' if not split_type
                      else 'Potential type/protocol constraint; retain complete block and qualifiers' if not fallback
                      else 'Uncertain type-prose applicability: retain conservatively, not a confirmed requirement')
            decision = {'candidate_id': part['id'], 'category': cat, 'start_line': part['start_line'] + begin,
                        'end_line': part['start_line'] + end - 1, 'selection': 'excluded' if navigation else 'selected',
                        'reason': reason, 'applicability': 'unverified' if split_type else 'structural'}
            if not navigation:
                row = dict(part, text=text, start_line=decision['start_line'], end_line=decision['end_line'],
                           category=cat, selection_reason=reason, applicability=decision['applicability'],
                           candidate_id=part['id'], sha256=hashlib.sha256(text.encode()).hexdigest())
                if text != part['text']:
                    row['id'] = hashlib.sha256((part['id'] + ':' + str(begin) + ':' + str(end) + ':' + row['sha256']).encode()).hexdigest()[:24]
                decision['excerpt_id'] = row['id']
                selected.append(row)
            decisions.append(decision)
    bundle['documentation_candidates'] = candidates
    bundle['documentation'] = selected
    bundle.setdefault('selection_decisions', []).extend(decisions)
    bundle['selection_policy'] = {'version': VERSION, 'categories': list(CATEGORIES),
                                  'uncertain_type_prose': 'retained', 'complete_applicability': False}
    bundle['budget']['candidate_chars'] = bundle['budget']['included_chars']
    bundle['budget']['included_chars'] = sum(len(p['text']) for p in selected)
    return bundle
