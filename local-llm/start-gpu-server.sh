#!/usr/bin/env bash
# Start the repository's local coding model with CUDA offload enabled.
set -euo pipefail

script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd -- "$script_dir/.." && pwd)"
cd "$repo_root"

export BUILD_DIR="${BUILD_DIR:-build-cuda}"
export GPU_LAYERS="${GPU_LAYERS:-99}"
export PORT="${PORT:-18080}"

# Under Slurm CUDA_VISIBLE_DEVICES may contain a GPU UUID or index. llama.cpp
# should see the first GPU allocated to this job; default to device 0 otherwise.
if [[ -n "${CUDA_VISIBLE_DEVICES:-}" ]]; then
  export CUDA_VISIBLE_DEVICES="${CUDA_VISIBLE_DEVICES%%,*}"
else
  export CUDA_VISIBLE_DEVICES=0
fi

server="$script_dir/$BUILD_DIR/bin/llama-server"
model="$script_dir/models/Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf"
[[ -x "$server" ]] || { echo "CUDA llama-server missing: $server (build with GGML_CUDA=ON BUILD_DIR=build-cuda ./local-llm/build.sh)" >&2; exit 2; }
[[ -s "$model" ]] || { echo "Model weights missing: $model" >&2; exit 2; }
command -v nvidia-smi >/dev/null || { echo "nvidia-smi is unavailable; run this on a GPU node." >&2; exit 2; }
nvidia-smi -L || { echo "No accessible NVIDIA GPU." >&2; exit 2; }

if [[ -z "${LLAMA_LOADER_LIBRARY_PATH:-}" && -d /opt/apps/cuda/12.8/lib64 && -d /opt/apps/gcc/9.4.0/lib64 ]]; then
  export LLAMA_LOADER_LIBRARY_PATH="/opt/apps/cuda/12.8/lib64:/opt/apps/gcc/9.4.0/lib64:$(dirname "$server")"
fi

echo "Starting local-coder on GPU ${CUDA_VISIBLE_DEVICES}, port ${PORT}; Ctrl-C stops it."
echo "After startup, verify: curl -fsS http://127.0.0.1:${PORT}/health"
exec "$script_dir/serve.sh" --verbose
