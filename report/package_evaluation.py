"""Package saved evaluation evidence; does not run or regenerate experiments."""
from pathlib import Path
import hashlib
import json
import os
import zipfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'report'

def digest(data):
    return hashlib.sha256(data).hexdigest()

# Preserve the existing compact package's selection, refreshing its contents.
compact = OUT / 'evaluation-data-results.zip'
with zipfile.ZipFile(compact) as archive:
    compact_names = [n for n in archive.namelist() if not n.endswith('/') and n != 'EVIDENCE-MANIFEST.json']
    compact_sources = [('Agent/' + n if n.startswith('results/') else n)
                       for n in compact_names]

raw = set()
for name in ('stock-nondex-20261209', 'stock-nondex-20261209-10seeds'):
    base = ROOT / 'Agent/results' / name
    raw.update(p for p in base.glob('*/*.log') if p.is_file())
for name in ('experiments/campaign-queue',
             'experiments/registry-generation/evidence/locale-campaign-1',
             'search/manual-review-20261210'):
    for directory, dirs, files in os.walk(ROOT / name):
        # Omit subject checkouts/builds; keep payload source and patch source.
        dirs[:] = [d for d in dirs if d not in {'.git', 'target', 'build', 'classes', '__pycache__', 'work', 'checkout', 'subject'}]
        for name in files:
            p = Path(directory) / name
            if p.suffix.lower() in {'.log', '.json', '.jsonl', '.xml', '.md', '.txt', '.csv', '.java', '.py', '.sh', '.sbatch', '.patch', '.diff'}:
                raw.add(p)
raw.add(OUT / 'SUBMISSION-GUIDE.md')

def package(path, files):
    temporary = path.with_suffix('.tmp')
    manifest = []
    with zipfile.ZipFile(temporary, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for p in sorted(files):
            data = p.read_bytes()
            name = p.relative_to(ROOT).as_posix()
            source = name
            if name.startswith('Agent/'):
                name = name.removeprefix('Agent/')
            archive.writestr(name, data)
            manifest.append({'path': name, 'source_path': source,
                             'bytes': len(data), 'sha256': digest(data)})
        archive.writestr('EVIDENCE-MANIFEST.json', json.dumps(manifest, indent=2) + '\n')
    with zipfile.ZipFile(temporary) as archive:
        assert archive.testzip() is None
    temporary.replace(path)
    return {'path': path.relative_to(ROOT).as_posix(), 'bytes': path.stat().st_size,
            'sha256': digest(path.read_bytes()), 'evidence_files': len(manifest)}

results = [package(compact, {ROOT / n for n in compact_sources} | {OUT / 'SUBMISSION-GUIDE.md'}),
           package(OUT / 'evaluation-raw-evidence.zip', raw)]
(OUT / 'EVALUATION-ARCHIVES.json').write_text(json.dumps(results, indent=2) + '\n')
print(json.dumps(results, indent=2))
