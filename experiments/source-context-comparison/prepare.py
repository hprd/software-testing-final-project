#!/usr/bin/env python3
"""Extract a declared, identical source scope for the two context probes."""
import argparse, hashlib, json, pathlib, zipfile
FILES = ['module-info.java'] + ['java/util/' + x + '.java' for x in ['Hashtable', 'Dictionary', 'Enumeration']]
FILES += ['java/util/stream/' + x + '.java' for x in ['Stream', 'BaseStream', 'ReferencePipeline', 'AbstractPipeline', 'PipelineHelper', 'FindOps', 'StreamOpFlag', 'TerminalOp', 'TerminalSink', 'Sink', 'AbstractShortCircuitTask', 'AbstractTask', 'StreamShape']]
EXPECTED = 'ab658c99b66fe05565e69651fd3f176ee4a65c5879e9f6cb4bed215b492072c0'
p = argparse.ArgumentParser(); p.add_argument('archive', type=pathlib.Path); p.add_argument('output', type=pathlib.Path); a = p.parse_args()
digest = hashlib.sha256(a.archive.read_bytes()).hexdigest()
if digest != EXPECTED: raise SystemExit('Source archive does not match the recorded pilot JDK')
a.output.mkdir(parents=True, exist_ok=False)
manifest = {'module_descriptor': 'Generated minimal java.base descriptor for partial-source analysis; API sources are unmodified', 'source_archive_sha256': digest, 'scope': 'Manually selected source files, not the entire JDK', 'files': []}
with zipfile.ZipFile(a.archive) as z:
    for name in FILES:
        data = b'module java.base {}\n' if name == 'module-info.java' else z.read('java.base/' + name); dest = a.output/'sources'/name
        dest.parent.mkdir(parents=True, exist_ok=True); dest.write_bytes(data)
        manifest['files'].append({'archive_entry': None if name == 'module-info.java' else 'java.base/'+name, 'generated_file': name if name == 'module-info.java' else None, 'sha256': hashlib.sha256(data).hexdigest()})
(a.output/'inputs.json').write_text(json.dumps(manifest, indent=2)+'\n')
