"""Passage accounting and source-pinned reconstruction expectations, not entailment."""
from collections import Counter
import hashlib
import json
from pathlib import Path

CHECKLIST = [
    'Required contents, exclusions and relationships between results',
    'Empty results and special inputs, including arrays, primitives, void and null when documented',
    'Every documented exception, including each separate condition and branch',
    'Ordering and other explicitly permitted choices',
    'Applicable inherited, state, resource and returned-object requirements',
]
REFERENCES = Path(__file__).resolve().parent / 'contracts' / 'coverage'
FILE_LIST = 'java.io.File.list()'
FILE_LIST_MEMBERSHIP = 'one for each file or directory in the directory'


def file_list_names(example):
    """Read a concrete array outcome without changing the spelling of any name."""
    try:
        names = json.loads(example)
    except json.JSONDecodeError:
        return None
    if isinstance(names, list) and all(isinstance(name, str) for name in names):
        return names
    return None


def outcome_report(parsed, bundle, docs, normalize):
    """Check the one-per-entry invariant for two successful listings of the same directory."""
    api = bundle['api']['owner'] + '.' + bundle['api']['signature']
    checks, errors = [], []
    report = {'status': 'not_checked', 'api': api, 'checks': checks, 'errors': errors}
    if api != FILE_LIST or not parsed['alternatives']:
        return report

    sources = {source for source, doc in docs.items() if doc['symbol'] == api
               and FILE_LIST_MEMBERSHIP in normalize(doc['text'])}
    fact_numbers = [number for number, fact in enumerate(parsed['facts'], 1)
                    if fact['kind'] == 'guarantee' and fact['source'] in sources
                    and FILE_LIST_MEMBERSHIP in normalize(fact['quote'])]
    report['guarantee_fact_numbers'] = fact_numbers
    if not fact_numbers:
        errors.append('File.list() needs the source-backed one-name-per-entry guarantee before checking outcomes')
    else:
        for number, alternative in enumerate(parsed['alternatives'], 1):
            first, second = map(file_list_names, alternative['outcomes'])
            if first is None or second is None:
                detail = 'Use two JSON arrays of strings to check successful directory listings'
                status = 'requires_review'
            elif Counter(first) != Counter(second):
                detail = 'The two listings change entry membership or multiplicity for the same directory'
                status = 'contradiction'
            elif first == second:
                detail = 'The two listings have identical name order and contents'
                status = 'identical_outcomes'
            else:
                detail = 'Both listings preserve the same names and multiplicities'
                status = 'passed'
            checks.append({'alternative_number': number, 'status': status, 'detail': detail})
            if status != 'passed':
                errors.append(f'Alternative {number}: {detail}')
    report['status'] = 'blocked' if errors else 'passed'
    return report


def expectation(bundle):
    api = bundle['api']['owner'] + '.' + bundle['api']['signature']
    for path in sorted(REFERENCES.glob('*.json')):
        record = json.loads(path.read_text())
        if record['api'] == api:
            if record['jdk_source_sha256'] != bundle.get('provenance', {}).get('jdk_source_sha256'):
                return None, {'status': 'version_mismatch', 'api': api}
            return record, {'status': 'matched', 'name': path.name,
                            'sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'review': record['review']}
    return None, {'status': 'no_reference', 'api': api}


def report(parsed, bundle, docs, normalize):
    """Require accountable passages; check known controls against quoted clauses.

    A passage labeled background can still be misclassified, and a correct quote
    can be misinterpreted. Never present these checks as semantic verification.
    """
    errors, covered, unresolved, accounted_facts = [], set(), [], set()
    facts, alternatives = parsed['facts'], parsed['alternatives']
    rows = parsed.get('coverage')
    if not isinstance(rows, list):
        rows = []
        errors.append('Missing coverage array')
    for row in rows:
        if not isinstance(row, dict):
            errors.append('Invalid coverage row'); continue
        source, kind, numbers = row.get('source'), row.get('kind'), row.get('facts')
        if not isinstance(source, str) or source not in docs or source in covered:
            errors.append('Unknown or repeated coverage source'); continue
        covered.add(source)
        if kind not in ('promise', 'permission', 'background', 'unclear'):
            errors.append('Invalid coverage kind: ' + source)
        if not isinstance(row.get('reason'), str) or not row['reason'].strip():
            errors.append('Missing coverage explanation: ' + source)
        if not isinstance(numbers, list) or any(type(n) is not int or not 1 <= n <= len(facts) for n in numbers):
            errors.append('Invalid fact numbers: ' + source); continue
        if len(set(numbers)) != len(numbers):
            errors.append('Repeated fact numbers: ' + source)
        if any(facts[n-1]['source'] != source for n in numbers):
            errors.append('Fact does not cite this passage: ' + source)
        accounted_facts.update(numbers)
        if kind == 'promise' and not numbers:
            errors.append('Promise passage has no extracted fact: ' + source)
        if kind == 'permission' and not numbers and not any(a['source'] == source for a in alternatives):
            errors.append('Permission passage has no fact or quoted alternative: ' + source)
        if kind in ('background', 'unclear') and numbers:
            errors.append('Background/unclear passages must not claim extracted facts: ' + source)
        if kind == 'unclear':
            unresolved.append(source)
    missing = sorted(set(docs) - covered)
    if missing:
        errors.append('Unaccounted passages: ' + ', '.join(missing))
    if unresolved:
        errors.append('Unresolved passages require review: ' + ', '.join(unresolved))
    if accounted_facts != set(range(1,len(facts)+1)):
        errors.append('Every extracted fact must be linked in passage coverage')

    reference, identity = expectation(bundle)
    checks = []
    if reference:
        for requirement in reference['requirements']:
            symbol = requirement.get('source_symbol', reference['api'])
            target_sources = {key for key, d in docs.items() if d['symbol'] == symbol}
            spans = [normalize(s) for s in requirement['evidence']]
            available = all(any(s in normalize(docs[key]['text']) for key in target_sources) for s in spans)
            fact_kinds = requirement.get('fact_kinds')
            eligible = [f for i, f in enumerate(facts, 1) if f['source'] in target_sources and
                        (fact_kinds is None or f['kind'] in fact_kinds) and
                        any(s in normalize(f['quote']) for s in spans) and
                        any(row.get('kind') in requirement.get('allowed_kinds', ['promise']) and i in row.get('facts', [])
                            for row in rows if isinstance(row,dict) and isinstance(row.get('facts'),list))]
            quoted = available and all(any(s in normalize(f['quote']) for f in eligible) for s in spans)
            for identifier in requirement.get('required_identifiers', []):
                quoted = quoted and any(identifier in f['promise'] + ' ' + f['conditions'] for f in eligible)
            checks.append({'requirement': requirement['name'], 'expected': requirement['promise'],
                           'evidence_available': available, 'evidence_covered_by_facts': quoted})
            if not available:
                errors.append('Reference contract text missing: ' + requirement['name'])
            elif not quoted:
                errors.append('Required guarantee/condition evidence omitted: ' + requirement['name'])
    if identity['status'] == 'version_mismatch':
        errors.append('Known reconstruction reference does not match the source version')
    return {'status': 'passed' if not errors else 'incomplete', 'errors': errors,
            'unaccounted_passages': missing, 'unresolved_passages': unresolved,
            'reference': identity, 'requirements': checks,
            'semantic_validation': 'not_established', 'all_facts_bind_every_alternative': True,
            'overlap_review': 'Exact duplicates rejected separately; paraphrased overlap requires review'}
