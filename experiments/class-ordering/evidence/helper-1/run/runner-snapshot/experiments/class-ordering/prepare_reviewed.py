#!/usr/bin/env python3
"""Prepare the explicitly assistant-reviewed Class ordering development input."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'Agent'))
from analyze_api import load_documentation, model_documents, sha, validate_classification
import contract_coverage
from analyze_api import normalized


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--preparation', required=True, type=Path)
    p.add_argument('--output', required=True, type=Path)
    a = p.parse_args()
    document = a.preparation / 'bundles/4e63fb7351743955ccbc.json'
    bundle = load_documentation(document)
    historical = ROOT / 'experiments/documentation-first/evidence'
    original_doc = historical / 'selection-preparation/bundles/4e63fb7351743955ccbc.json'
    docs = model_documents(bundle['documentation'])
    if docs != model_documents(load_documentation(original_doc)['documentation']):
        raise ValueError('Documentation changed; review this case again before using it')
    a.output.mkdir(parents=True, exist_ok=False)
    original = historical / 'classification-5/result.json'
    (a.output / 'original-classification.json').write_bytes(original.read_bytes())
    promises = [
        ('All declared methods at every access level are included; inherited methods are excluded.', 'A successful call on a class or interface.'),
        ('Include each declared method even when names and parameter types coincide but return types differ.', 'The type declares such methods, including compiler-generated bridges.'),
        ('Do not return a Method for <clinit>.', 'The type has a class initialization method.'),
        ('Return an empty array.', 'The represented class or interface has no declared methods.'),
        ('Return an empty array.', 'The represented type is an array, primitive or void.'),
        ('No particular order is guaranteed; preserve the other result requirements.', 'A successful result; a visible reversal requires at least two distinct methods.'),
        ('Return the array of declared Method objects.', 'Successful completion.'),
        ('Preserve SecurityException and both caller-loader/accessDeclaredMembers and caller-loader/package-denial branches.',
         'A security manager is present and either complete condition branch in the quotation holds. Keep the original caller-sensitive invocation and checks.'),
    ]
    facts, coverage = [], []
    for doc in docs:
        ident = doc['id']
        target = ident in {'doc1.p' + str(i) for i in range(1, 9)}
        helper = ident in {'doc9.p1', 'doc9.p3', 'doc9.p4', 'doc9.p5', 'doc9.p7', 'doc9.p8',
                           'doc10.p1', 'doc10.p2', 'doc10.p4', 'doc10.p5'}
        if target or helper:
            promise, conditions = promises[int(ident.split('.p')[1]) - 1] if target else (
                doc['text'], 'When this documented security helper is invoked; preserve original checks and their arguments without replacing or moving them.')
            first_fact = len(facts) + 1
            if ident == 'doc1.p8':
                branches = [
                    ('Throw SecurityException when declared-member access is denied.',
                     'A security manager is present; the caller class loader differs from the target class loader; checkPermission with RuntimePermission("accessDeclaredMembers") denies access.'),
                    ('Throw SecurityException when package access is denied.',
                     'A security manager is present; the caller class loader is neither the same as nor an ancestor of the target class loader; checkPackageAccess denies access to the target package.'),
                ]
                for promise, conditions in branches:
                    facts.append(dict(kind='guarantee', promise=promise, conditions=conditions, source=ident, quote=doc['text']))
            else:
                facts.append(dict(kind='no_guarantee' if ident == 'doc1.p6' else 'guarantee', promise=promise, conditions=conditions, source=ident, quote=doc['text']))
            coverage.append(dict(source=ident, kind='permission' if ident == 'doc1.p6' else 'promise',
                                 facts=list(range(first_fact, len(facts)+1)), reason='Assistant-reviewed target rule or conditional security-helper requirement.'))
        else:
            reason = ('General Class definitions/examples and type parameter; the change only permutes an already returned array.'
                      if ident in {'doc2','doc3','doc4','doc5','doc6','doc7','doc8'} else
                      'The platform-class-loader getter is not replaced or introduced by this perturbation; its own result/access contract remains untouched.'
                      if ident.startswith('doc11') else
                      'Navigation/release/parameter metadata or class-loading background; no additional target-result permission inferred.')
            coverage.append(dict(source=ident, kind='background', facts=[], reason=reason))
    order = next(d for d in docs if d['id'] == 'doc1.p6')
    parsed = dict(status='alternatives_found', facts=facts, coverage=coverage,
        alternatives=[dict(
            outcomes=['[alpha, beta]', '[beta, alpha]'],
            behavior='For the same Class and a successful result containing methods alpha and beta, return [alpha, beta] or [beta, alpha] by reversing the complete returned array.',
            conditions='After the original getDeclaredMethods invocation completes successfully; only reorder its caller-owned result, preserving every Method object and multiplicity. Leave empty and singleton results unchanged.',
            preserves=['All declared methods and access levels, including bridges and distinct return types',
                       'Inherited methods, constructors and <clinit> remain excluded',
                       'Empty-result rules, caller/security checks, exceptions and shared internal caches',
                       'All extracted guarantees apply; no class-loader/type-identity change is proposed'],
            why_allowed='The target contract explicitly leaves array order unspecified. A permutation preserves every result element; no new type-identity or independent class-loader freedom is asserted.',
            source=order['id'], quote=order['text'])],
        missing_information=['Documentation linkage is bounded rather than complete. Review the exact Java return/copy path and caller-sensitive security checks before implementing the hook; native bodies remain outside this experiment.'])
    validate_classification(parsed, bundle)
    record = dict(status='reviewed_development_input', stage='classification', documentation_sha256=sha(document),
                  parsed=parsed, model_requests=0, semantic_validation='assistant_reviewed_for_scoped_development_not_independent_human_validation',
                  development_review=dict(reviewer='Codex coding assistant',
                      scope='Pinned Class.getDeclaredMethods array-ordering reconstruction. Explicit manual assistance; not automatic discovery.',
                      original_classification='original-classification.json', original_classification_sha256=sha(original),
                      original_documentation_sha256=sha(original_doc),
                      corrections=['Merge the two overlapping ordering proposals and remove class-loader/loading-time identity claims.',
                                   'Add explicit no-declared-method and array/primitive/void empty-result guarantees.',
                                   'Extract each security-manager exception branch as a separate atomic guarantee; retain supplied helper constraints conditionally.',
                                   'Rebind quotations to current paragraph IDs after verifying identical documentation text; explain background passage applicability.',
                                   'Supply a concrete two-outcome example and require preservation of original invocation, exceptions and cache isolation.']))
    (a.output / 'result.json').write_text(json.dumps(record, indent=2) + '\n')
    report = contract_coverage.report(parsed, bundle, {d['id']: d for d in docs}, normalized)
    (a.output / 'coverage-check.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({'status': record['status'], 'facts': len(facts), 'coverage': report['status'], 'model_requests': 0}))


if __name__ == '__main__':
    main()
