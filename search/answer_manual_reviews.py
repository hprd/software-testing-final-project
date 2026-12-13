"""List unanswered manual_review escalations and write answers as manual-review.json sidecars.

  digest PROJECT [--selector S]   print each unanswered request: receipt, selector, caller anchor, question
  write ANSWERS.jsonl             write one sidecar per answer line

An answer line is {"project", "receipt", "disposition", "reason", "evidence": ["path:lines", ...]}.
Evidence paths starting with java.base/ (or another JDK module) are hashed from the pinned JDK src.zip;
other paths are hashed from the project's pinned commit in search/sources/campaign/<project>.
The sidecar copies the assessment's manual_question verbatim, so the pipeline only accepts it for
that exact question. Existing sidecars are never overwritten.
"""
import argparse, csv, hashlib, json, subprocess, sys
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'Agent'))
import project_paths  # noqa: E402

OUT = ROOT / 'Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3'
JDK_MODULES = ('java.base/', 'java.logging/', 'java.sql/', 'java.desktop/', 'java.xml/', 'java.compiler/')


def commit(project):
    with (ROOT / 'search/Evaluation-subjects.csv').open() as stream:
        return next(row['commit'] for row in csv.DictReader(stream) if row['id'] == project)


def pending(project):
    for task in json.loads((OUT / f'{project}.assessments.json').read_text()):
        result = task.get('result') or {}
        if result.get('disposition') != 'manual_review' or task.get('manual_disposition'):
            continue
        receipt = Path(task['screening_receipt'])
        if (ROOT / receipt / 'manual-review.json').exists():
            continue
        yield task, result, json.loads((ROOT / receipt / 'result.json').read_text())


def digest(args):
    for task, result, screen in pending(args.project):
        if args.selector and args.selector not in task['selector']:
            continue
        anchor = screen.get('anchor') or {}
        quote = ' | '.join(line.strip() for line in anchor.get('quote', '').splitlines())
        print(f"## {Path(task['screening_receipt']).name}  {task['selector']}")
        print(f"   at {anchor.get('file')}:{anchor.get('line')}  `{quote[:260]}`")
        print(f"   needs: {screen.get('required_guarantee', '')[:260]}")
        print(f"   Q: {result.get('manual_question', '')[:400]}")


def write(args):
    jdk = ZipFile(Path(project_paths.JAVA_HOME) / 'lib/src.zip')
    release = 'Temurin 11.0.33+10'
    written = 0
    for line in Path(args.answers).read_text().splitlines():
        if not line.strip():
            continue
        answer = json.loads(line)
        project = answer['project']
        receipt = OUT / project / answer['receipt']
        sidecar = receipt / 'manual-review.json'
        if sidecar.exists():
            continue
        assessment = json.loads((receipt / 'assessment-v3.json').read_text())
        if assessment.get('disposition') != 'manual_review':
            raise SystemExit(f'{receipt}: not a manual_review assessment')
        rev = commit(project)
        hashes = {}
        for item in answer['evidence']:
            path = item.rsplit(':', 1)[0]
            if path in hashes:
                continue
            if path.startswith(JDK_MODULES):
                data = jdk.read(path)
            elif path.startswith(('NonDex.wiki/', 'experiments/', 'Agent/', 'search/')):
                data = (ROOT / path).read_bytes()  # this repository's own documents
            else:
                source = ROOT / 'search/sources/campaign' / project
                data = subprocess.check_output(['git', '-c', f'safe.directory={source}', '-C', str(source),
                                                'show', f'{rev}:{path}'])
            hashes[path] = hashlib.sha256(data).hexdigest()
        screen = json.loads((receipt / 'result.json').read_text())
        sidecar.write_text(json.dumps(dict(
            project=project, selector=answer.get('selector') or screen.get('selector'),
            subject_revision=rev, manual_question=assessment['manual_question'],
            disposition=answer['disposition'], reason=answer['reason'],
            source_evidence=answer['evidence'], source_sha256=hashes, jdk_release=release,
            answered_by='coding assistant (Claude), December 10, 2026'), indent=1) + '\n')
        written += 1
    print(f'wrote {written} sidecars')


parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sub = parser.add_subparsers(dest='cmd', required=True)
d = sub.add_parser('digest'); d.add_argument('project'); d.add_argument('--selector')
w = sub.add_parser('write'); w.add_argument('answers')
args = parser.parse_args()
{'digest': digest, 'write': write}[args.cmd](args)
