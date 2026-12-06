#!/usr/bin/env bash
set -euo pipefail
source "$(dirname -- "${BASH_SOURCE[0]}")/env.sh"
server="$LLM_ROOT/${BUILD_DIR:-build}/bin/llama-server"
launch=("$server")
if [[ -n "${LLAMA_LOADER_LIBRARY_PATH:-}" ]]; then
  launch=(/lib64/ld-linux-x86-64.so.2 --library-path "$LLAMA_LOADER_LIBRARY_PATH" "$server")
fi
exec "${launch[@]}" \
  --model "$LLM_ROOT/models/Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf" \
  --alias local-coder --host 127.0.0.1 --port "${PORT:-8080}" \
  --ctx-size "${CONTEXT:-16384}" --parallel "${PARALLEL:-1}" \
  --threads "${THREADS:-16}" --threads-batch "${THREADS_BATCH:-32}" \
  --n-gpu-layers "${GPU_LAYERS:-0}" --jinja --temp 0.7 --top-p 0.8 --top-k 20 --min-p 0 "$@"
