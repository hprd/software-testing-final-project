#!/usr/bin/env python3
"""Measure single-request Call 1 (v13) against batched Call 1 (v14) on 1, 2 and 4 server slots.

For each slot count, restarts only this project's llama-server on port 18080 with
PARALLEL=N and 16K context per slot, then runs both APIs:
  slots=1: single v13 (analyze_api.py) and batched with 1 worker (sequential)
  slots=2: batched with 2 workers;  slots=4: batched with 4 workers
Every run uses a fresh output directory and records wall time, machine load before and
after, and the run's own per-request timings. A summary is written to matrix.json.
The machine is shared, so load is recorded but cannot be controlled.
"""
import argparse
import json
import os
from pathlib import Path
import signal
import subprocess
import time
import urllib.request

ROOT = Path(__file__).resolve().parents[2]
LLM = ROOT / 'local-llm'
PORT = 18080
DOCS = {k: next((ROOT / f'experiments/registry-generation/build/docs-v2/{k}/bundles').glob('*.json'))
        for k in ('hashtable', 'files-list')}


def server_pids():
    out = subprocess.run(['pgrep', '-u', str(os.getuid()), '-f', f'llama-server.*--port {PORT}'],
                         stdout=subprocess.PIPE, text=True).stdout.split()
    return [int(p) for p in out]


def healthy():
    try:
        with urllib.request.urlopen(f'http://127.0.0.1:{PORT}/health', timeout=5) as r:
            return json.load(r).get('status') == 'ok'
    except Exception:
        return False


def restart(slots, log_dir):
    for pid in server_pids():
        os.kill(pid, signal.SIGTERM)
    for _ in range(120):
        if not server_pids():
            break
        time.sleep(1)
    env = dict(os.environ, PORT=str(PORT), PARALLEL=str(slots), CONTEXT=str(16384 * slots))
    log = open(log_dir / f'serve-p{slots}.log', 'w')
    subprocess.Popen([str(LLM / 'serve.sh')], cwd=LLM, env=env, stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
    for _ in range(600):
        if healthy():
            return
        time.sleep(2)
    raise RuntimeError('server did not become healthy')


def run(cmd, out_dir, label, summary):
    start, load = time.time(), os.getloadavg()
    proc = subprocess.run(cmd, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    row = dict(label=label, wall_seconds=round(time.time() - start, 1), loadavg_start=load, loadavg_end=os.getloadavg(),
               exit_code=proc.returncode, stdout_tail=proc.stdout[-600:])
    result = out_dir / 'result.json'
    if result.exists():
        r = json.loads(result.read_text())
        row.update(status=r.get('status'), error=(r.get('error') or '')[:300],
                   batch_phase_seconds=r.get('batch_phase_seconds'), proposal_seconds=r.get('proposal_seconds'),
                   model_requests=r.get('model_requests'))
    summary.append(row)
    print(json.dumps(row), flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--slots', type=int, nargs='+', default=[1, 2, 4])
    a = p.parse_args()
    out = a.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    summary = []
    try:
        for slots in a.slots:
            restart(slots, out)
            for api, docs in DOCS.items():
                if slots == 1:
                    d = out / f'single-v13-{api}'
                    run(['python3.11', 'Agent/analyze_api.py', '--documentation', str(docs), '--output', str(d),
                         '--endpoint', f'http://127.0.0.1:{PORT}', '--timeout', '3600'], d, f'single-v13 {api} slots=1', summary)
                d = out / f'batched-w{slots}-{api}'
                run(['python3.11', 'Agent/batched_call1.py', '--documentation', str(docs), '--output', str(d),
                     '--workers', str(slots), '--server-slots', str(slots)], d, f'batched w={slots} {api} slots={slots}', summary)
                (out / 'matrix.json').write_text(json.dumps(summary, indent=2) + '\n')
    finally:
        (out / 'matrix.json').write_text(json.dumps(summary, indent=2) + '\n')
        restart(1, out)  # leave the default single-slot server running


if __name__ == '__main__':
    main()
