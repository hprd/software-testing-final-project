#!/usr/bin/env python3
"""Prepare, assess, and stage a NonDex extension for a target with existing controls."""
import argparse
import fcntl
import json
from pathlib import Path
import shutil
import subprocess
import sys

import analyze_api
from project_paths import JAVA_HOME, MAVEN, MAVEN_REPO, ROOT

AGENT = Path(__file__).resolve().parent
FIXTURES = ROOT / 'experiments/registry-generation/fixtures'
TARGETS = {
    'java.util.Locale.getISOCountries()': (
        'IsoCountriesFixture', 'java/util/Locale.getISOCountries()[Ljava/lang/String;'),
    'java.util.stream.Collectors.toList()': (
        'CollectorListFixture', 'java/util/stream/Collectors.toList()Ljava/util/stream/Collector;'),
    'java.util.Hashtable.keys()': ('HashtableKeysFixture', 'java/util/Hashtable.keys()Ljava/util/Enumeration;'),
    'java.nio.file.Files.list(java.nio.file.Path)': (
        'FilesListFixture', 'java/nio/file/Files.list(Ljava/nio/file/Path;)Ljava/util/stream/Stream;'),
}
MODEL_GENERATION_TARGETS = {'java.util.Hashtable.keys()'}
SUBJECT_TARGETS = {
    'vraptor-hashtable-keys': 'java.util.Hashtable.keys()',
    'collections-hashtable-keys': 'java.util.Hashtable.keys()',
}


def read(path):
    return json.loads(path.read_text())


def receipt(path):
    return {'path': str(path.resolve()), 'sha256': analyze_api.sha(path)}


def run_stage(out, label, script, *args):
    with (out / (label + '.log')).open('x') as log:
        return subprocess.run([sys.executable, str(AGENT / script), *map(str, args)],
                              cwd=ROOT, stdout=log, stderr=subprocess.STDOUT).returncode


def review_candidate(out, settings, document, classification, alternative):
    bundle = analyze_api.load_documentation(document)
    previous = analyze_api.load_candidate(classification, document, bundle,
                                         classification != out / 'classification/result.json')
    parsed = previous['parsed']
    api = bundle['api']
    selector = f"{api['owner']}.{api['method_name']}({','.join(api['parameter_types'])})"
    if selector != settings['target']:
        raise ValueError('Documentation does not match the selected target')
    expansion = out / 'expansion/implementation.json'
    assessment = out / 'assessment/result.json'
    expanded, assessed = read(expansion), read(assessment)
    if (assessed.get('status') != 'implementation_assessment_requires_review'
            or assessed.get('documentation_sha256') != analyze_api.sha(document)
            or assessed.get('implementation_sha256') != analyze_api.sha(expansion)
            or assessed.get('classification_sha256') != analyze_api.sha(classification)):
        raise ValueError('Assessment status or upstream evidence mismatch')
    analyze_api.validate_assessment(assessed['parsed'], parsed, expanded)
    selected = next((r for r in assessed['parsed']['reviews'] if r['alternative_number'] == alternative), None)
    if selected is None or selected['decision'] != 'eligible_for_external_review':
        raise ValueError('Selected alternative did not pass feasibility assessment')
    return {
        'target': settings['target'],
        'entry_id': settings['entry_id'],
        'alternative_number': alternative,
        'selected_alternative': parsed['alternatives'][alternative - 1],
        'feasibility': selected,
        'documentation': receipt(document),
        'classification': receipt(classification),
        'implementation': receipt(expansion),
        'assessment': receipt(assessment),
    }


def execute(a, out):
    ledger = out / 'model-requests.json'
    settings_path = out / 'settings.json'
    original = out / 'classification/result.json'
    if a.approval or a.reviewed_classification:
        settings = read(settings_path)
        if settings['target'] != a.target:
            raise ValueError('Resume target differs from the original run')
    else:
        settings = dict(target=a.target, entry_id=a.entry_id, alternative=a.alternative,
                        endpoint=a.endpoint, model=a.model, java_home=str(a.java_home.resolve()),
                        assessment_max_output_tokens=a.assessment_max_output_tokens)
        analyze_api.write(settings_path, settings)
        analyze_api.write(ledger, {'budget': a.budget, 'requests': []})
        fixture, _ = TARGETS[a.target]
        source = out / 'fixture' / (fixture + '.java')
        source.parent.mkdir()
        shutil.copyfile(FIXTURES / source.name, source)
        if run_stage(out, 'preparation', 'prepare_context.py', '--source', source,
                     '--select', a.target, '--main-class', fixture, '--java-home', settings['java_home'],
                     '--maven', a.maven.resolve(), '--maven-repo', a.maven_repo.resolve(), '--offline',
                     '--max-chars', 8000,
                     '--output', out / 'preparation'):
            return 'preparation_failed', 'See preparation.log'

    preparation = out / 'preparation'
    item, = read(preparation / 'manifest.json')['bundles']
    document = preparation / item['bundle']
    model_args = ('--endpoint', settings['endpoint'], '--model', settings['model'], '--request-ledger', ledger)
    analysis_args = ('--documentation', document, *model_args)
    candidate_path = out / 'candidate-for-review.json'
    if a.approval:
        proposed = read(candidate_path)
        classification = Path(proposed['classification']['path'])
        verified = review_candidate(out, settings, document, classification, settings['alternative'])
        approval = read(a.approval)
        analyze_api.require_text(approval, ('reviewer', 'scope'))
        if verified != proposed or approval.get('candidate_sha256') != analyze_api.sha(candidate_path):
            raise ValueError('Approval does not match the exact candidate and source evidence')
        if (out / 'generation').exists() or (out / 'generation.log').exists():
            raise ValueError('Generation already attempted for this run')
        analyze_api.write(out / 'approval.json', approval)
        original_input = read(classification)
        parsed = dict(original_input['parsed'], implementation_assessment=verified['feasibility'],
                      generation_review={'reviewer': approval['reviewer'], 'scope': approval['scope'],
                                         'classification_origin': original_input['status']})
        generation_input = out / 'generation-input.json'
        analyze_api.write(generation_input, parsed)
        rc = run_stage(out, 'generation', 'generate_registry_entry.py', 'run',
                       '--target', TARGETS[a.target][1], '--entry-id', settings['entry_id'],
                       '--documentation', document, '--classification', generation_input, '--reviewed',
                       '--alternative', settings['alternative'], '--java-home', settings['java_home'],
                       '--output', out / 'generation', *model_args)
        generation = out / 'generation/result.json'
        if rc or not generation.is_file():
            return 'generation_error', 'See generation.log'
        result = read(generation)
        return result['status'], str(generation)

    if a.reviewed_classification:
        classification = a.reviewed_classification.resolve()
        review = read(classification)['development_review']
        if (classification.parent / review['original_classification']).resolve() != original:
            raise ValueError('Reviewed classification must cite this run’s original classification')
        reviewed_args = ('--reviewed-input',)
    else:
        classification = original
        reviewed_args = ()
        command = 'batched_call1.py' if a.batched else 'analyze_api.py'
        batch_args = ('--server-slots', 1) if a.batched else ()
        if a.target_prose:
            batch_args += ('--target-prose',)
        if a.grounded_quotes:
            batch_args += ('--grounded-quotes',)
        run_stage(out, 'classification', command, *analysis_args, *batch_args, '--output', original.parent)
        if not original.is_file():
            return 'classification_error', 'See classification.log'
        classified = read(original)
        if classified['status'] != 'classification_proposal_requires_review':
            return 'classification_stopped', classified.get('error') or classified['status']

    bundle = analyze_api.load_documentation(document)
    previous = analyze_api.load_candidate(classification, document, bundle, bool(reviewed_args))
    if previous['parsed']['status'] != 'alternatives_found':
        return 'no_candidate', previous['parsed']['status']
    if run_stage(out, 'expansion', 'expand_implementation.py', '--preparation', preparation,
                 '--classification', classification, '--java-home', settings['java_home'],
                 '--max-chars', 8000, '--max-nodes', 8,
                 '--output', out / 'expansion', *reviewed_args):
        return 'expansion_stopped', 'See expansion.log'
    if run_stage(out, 'assessment', 'analyze_api.py', *analysis_args, '--classification', classification,
                 '--implementation', out / 'expansion/implementation.json', '--output', out / 'assessment',
                 '--max-output-tokens', settings.get('assessment_max_output_tokens', 4096),
                 *reviewed_args):
        return 'assessment_stopped', 'See assessment.log'
    try:
        candidate = review_candidate(out, settings, document, classification, settings['alternative'])
    except ValueError as error:
        return 'assessment_stopped', str(error)
    analyze_api.write(candidate_path, candidate)
    if a.unattended:
        if reviewed_args:
            raise ValueError('Unattended run requires the original model classification')
        generation = out / 'generation'
        classification_input = classification
        generation_args = ('--primitive', a.primitive)
        if a.model_generation:
            parsed = dict(previous['parsed'], implementation_assessment=candidate['feasibility'],
                          generation_review={'reviewer': 'automated fixture and feasibility gates',
                                             'scope': 'Reorder the same Hashtable keys for exact Hashtable '
                                                      'receivers with no concurrent mutation.',
                                             'classification_origin': 'local_model'},
                          required_guard={'context_exact_class': 'java.util.Hashtable'})
            if a.campaign_handoff:
                handoff = read(a.campaign_handoff)
                if (handoff['selector'] != a.target
                        or handoff['assessment']['experiment']['behavior'] != 'hashtable_key_enumeration_order'):
                    raise ValueError('Campaign handoff does not match the generation target and behavior')
                parsed['campaign_context'] = {
                    'caller_anchor': handoff['caller_anchor'],
                    'assessed_experiment': handoff['assessment']['experiment'],
                    'handoff': receipt(a.campaign_handoff),
                }
            classification_input = out / 'generation-input.json'
            analyze_api.write(classification_input, parsed)
            generation_args = ()
        if run_stage(out, 'generation', 'generate_registry_entry.py', 'run',
                     '--target', TARGETS[a.target][1], '--entry-id', settings['entry_id'],
                     '--documentation', document, '--classification', classification_input,
                     *generation_args,
                     '--alternative', settings['alternative'], '--java-home', settings['java_home'],
                     '--output', generation, *model_args):
            return 'generation_error', 'See generation.log'
        generated = read(generation / 'result.json')
        if generated['status'] != 'generated_controls_passed_requires_review':
            return generated['status'], str(generation / 'result.json')
        if a.subject_case:
            registry = Path(generated['generated_registry']['path'])
            subject = out / 'subject'
            if run_stage(out, 'subject', '../experiments/registry-extensions/run_subjects.py',
                         '--case', a.subject_case, '--runs', a.subject_runs,
                         '--registry', registry, '--candidate', settings['entry_id'],
                         '--output', subject):
                return 'subject_error', 'See subject.log'
            if read(subject / 'result.json')['status'] != 'completed_requires_attribution_review':
                return 'subject_error', str(subject / 'result.json')
        return 'unattended_candidate_exercised_requires_review', str(generation / 'result.json')
    return 'awaiting_generation_review', f'{candidate_path} (SHA-256 {analyze_api.sha(candidate_path)})'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--target', choices=TARGETS, required=True, metavar='API',
                        help='Supported selectors: ' + ', '.join(TARGETS))
    parser.add_argument('--output', type=Path, required=True)
    resume = parser.add_mutually_exclusive_group()
    resume.add_argument('--reviewed-classification', type=Path, help='Resume a run with a bound contract correction')
    resume.add_argument('--approval', type=Path, help='Resume generation with reviewer, scope and candidate_sha256')
    parser.add_argument('--batched', action='store_true', help='Use sequential batches against a one-slot server')
    parser.add_argument('--unattended', action='store_true', help='Generate and exercise a passing candidate without a review pause')
    parser.add_argument('--primitive', choices=['string-array-permutation'], help='Reviewed behavior primitive for unattended generation')
    parser.add_argument('--model-generation', action='store_true',
                        help='Use bounded local generation for an existing controlled Hashtable target')
    parser.add_argument('--campaign-handoff', type=Path,
                        help='Provide the validated caller and experiment evidence to model generation')
    parser.add_argument('--subject-case', help='Unchanged subject case to exercise after registry controls pass')
    parser.add_argument('--subject-runs', type=int, default=3)
    parser.add_argument('--target-prose', action='store_true', help='Use experimental batched target-prose extraction')
    parser.add_argument('--grounded-quotes', action='store_true', help='Use batched extraction with numbered source citations')
    parser.add_argument('--assessment-max-output-tokens', type=int, default=4096,
                        help='Call 2 output allowance inside the server context window')
    parser.add_argument('--entry-id', default='extension-pipeline-candidate')
    parser.add_argument('--alternative', type=int, choices=(1, 2, 3), default=1)
    parser.add_argument('--budget', type=int, choices=range(1, 11), default=10)
    parser.add_argument('--java-home', type=Path, default=JAVA_HOME)
    parser.add_argument('--maven', type=Path, default=MAVEN)
    parser.add_argument('--maven-repo', type=Path, default=MAVEN_REPO)
    parser.add_argument('--endpoint', default='http://127.0.0.1:18080')
    parser.add_argument('--model', default='local-coder')
    a = parser.parse_args()
    if a.target_prose and not a.batched:
        parser.error('--target-prose requires --batched')
    if a.grounded_quotes and not a.batched:
        parser.error('--grounded-quotes requires --batched')
    if a.assessment_max_output_tokens < 1:
        parser.error('--assessment-max-output-tokens must be positive')
    if a.subject_case and not a.unattended:
        parser.error('--subject-case requires --unattended')
    if a.model_generation and (not a.unattended or a.primitive or a.target not in MODEL_GENERATION_TARGETS
                               or SUBJECT_TARGETS.get(a.subject_case) != a.target):
        parser.error('--model-generation requires an unattended Hashtable run with a matching pinned subject case')
    if a.campaign_handoff and not a.model_generation:
        parser.error('--campaign-handoff requires --model-generation')
    if a.unattended and not (a.primitive or a.model_generation):
        parser.error('--unattended requires a reviewed primitive or supported model generation')
    out = a.output.resolve()
    if a.approval or a.reviewed_classification:
        if not (out / 'settings.json').is_file():
            parser.error('Resume requires an existing run')
    else:
        try:
            out.mkdir(parents=True, exist_ok=False)
        except FileExistsError:
            parser.error('Choose a fresh output directory for a new run')
    with (out / '.pipeline.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            parser.error('This pipeline run is already active')
        try:
            status, detail = execute(a, out)
        except (OSError, ValueError, KeyError) as error:
            status, detail = 'pipeline_error', str(error)
        ledger = out / 'model-requests.json'
        result = dict(status=status, detail=detail, model_requests=len(read(ledger)['requests']) if ledger.is_file() else 0)
        if ledger.is_file():
            analyze_api.write(out / 'result.json', result)
    print(json.dumps(result))
    return int(status in ('pipeline_error', 'preparation_failed', 'classification_error', 'generation_error'))


if __name__ == '__main__':
    sys.exit(main())
