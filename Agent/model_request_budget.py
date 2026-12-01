"""Reserve a shared model request before sending it, including failed requests."""
import fcntl
import hashlib
import json


def reserve(path, stage, request_file):
    if path is None:
        return
    with path.with_suffix('.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        state = json.loads(path.read_text())
        if len(state['requests']) >= state['budget']:
            raise ValueError('Shared model request budget exhausted')
        state['requests'].append({
            'stage': stage,
            'request': str(request_file.resolve()),
            'sha256': hashlib.sha256(request_file.read_bytes()).hexdigest(),
        })
        temporary = path.with_suffix('.tmp')
        temporary.write_text(json.dumps(state, indent=2) + '\n')
        temporary.replace(path)
