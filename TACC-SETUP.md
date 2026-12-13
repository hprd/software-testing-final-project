> For saved evaluation results and professor submission packages, see [SUBMISSION-GUIDE.md](report/SUBMISSION-GUIDE.md). The setup and historical next-step notes below are not a current campaign status report; use [HANDOFF.md](HANDOFF.md) for status.

# Running this project on TACC

Goal: run the local model on a GPU so model requests take seconds instead of the 5–15 minutes they take on the shared `mario` CPU. The Java parts (Maven, NonDex, controls, subject tests) run on CPU either way and are already fast.

Check TACC's current user guides for exact queue names, module names and storage policies; they change. Names below are examples to verify.

## Restart on a new A100 allocation

Reuse the existing checkout on `$WORK`. Start with the [current handoff checkpoint](HANDOFF.md#current-checkpoint). For model work, run the following from the repository root on the new GPU compute node:

```sh
python3.11 Agent/project_paths.py
nvidia-smi -L
test -x local-llm/build-cuda/bin/llama-server
test -s local-llm/models/Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf
module load cuda/12.8
mkdir -p local-llm/logs
tacc_restart_gpus=${CUDA_VISIBLE_DEVICES:-0}
CUDA_VISIBLE_DEVICES="${tacc_restart_gpus%%,*}" BUILD_DIR=build-cuda GPU_LAYERS=99 PORT=18080 \
  local-llm/serve.sh --verbose > "local-llm/logs/serve-gpu-${SLURM_JOB_ID}.log" 2>&1 &
```

Once the model loads, run `curl -fsS http://127.0.0.1:18080/health` on that node and check the log for `offloaded 49/49 layers to GPU`. The example selects the first GPU in Slurm's visibility list, or device 0 when no list is set. This uses one slot with a 16K context, matching the review-gated pipeline's batched option. Rebuild only if the existing binary is missing or incompatible. The working CUDA build used architecture 80 and `-DLLAMA_USE_PREBUILT_UI=OFF`.

If the launch exits with code 127 and reports a missing `libcudart.so.12`,
set `LLAMA_LOADER_LIBRARY_PATH` on the launch command. This passes the
CUDA, GCC and llama.cpp library directories directly to the Linux loader.
For the current Lonestar6 build, use
`LLAMA_LOADER_LIBRARY_PATH="/opt/apps/cuda/12.8/lib64:/opt/apps/gcc/9.4.0/lib64:$PWD/local-llm/build-cuda/bin"`.

## 1. Choose the system

| System | CPU / GPU | Fit |
| --- | --- | --- |
| Lonestar6 GPU nodes | x86-64 AMD + NVIDIA A100 40 GB | **Recommended.** The 18 GB model fits on one A100, and the x86 Temurin JDK 11.0.33+10 matches the pinned JDK, so every recorded hash check still applies. |
| Vista | ARM (Grace) + NVIDIA H100/GH200 | Fast GPU, but the CPU is ARM, so an x86 JDK will not run. The registry pins the JDK's `lib/modules` hash (`compatibility.modules_sha256` in `Agent/contracts/extensions/REGISTRY.json`); an ARM JDK has a different hash, and NonDex composition will refuse. Use Vista only to serve the model, or deliberately re-pin and revalidate the JDK. |

## 2. Copy what Git does not contain

Work under `$WORK` or `$SCRATCH`, not `$HOME`, which has a small quota. `$SCRATCH` may be purged, so keep originals elsewhere. Lay files out like this:

```text
$WORK/project/software-testing-final-project/   git clone (see below)
$WORK/project/testing-tools/                     copied from mario:/misc/scratch/hkp423/testing-tools/
    source-context-comparison/jdk-11.0.33+10/    Temurin 11.0.33+10 x64, including lib/src.zip
    apache-maven-3.9.9/
    maven-repository/                            about 232 MB; must include edu/illinois/*/2.2.5-registry-SNAPSHOT
    nondex-stock-f1f407c/                        only needed for the v1 companion; checked by SHA256SUMS
```

- **Repository:** `git clone https://github.com/hprd/software-testing-final-project.git`, then `git submodule update --init --recursive` (ChaosAPI and `local-llm/llama.cpp`). `NonDex/` is ordinary tracked content.
- **Model weights:** `local-llm/models/Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf` (about 18 GB). Copy it from `mario` (`scp`, or Globus for large files) or download the pinned revision in `local-llm/README.md`. Verify `sha256sum` equals `f6050b4da22869aa3fb9d94bb3314e9fc5a027d4741c1f97761c387d6b2b2335`.
- **Subject checkouts** (ignored by Git): `search/sources/commons-lang` at `d58c7ed8d4d3283ee5fbd01a866ce9a10ecf80a8` and `search/sources/commons-io` at `0c640aef74c65292ef313596f58c48b1b121e1e7`. Clone them and check out those commits.
- **Internet access:** compute nodes may have none. Everything runs offline (`mvn -o`) if `maven-repository/` holds the subjects' dependencies, which the copy from `mario` does.

If `testing-tools/` is not next to the repository, set `PROJECT_TOOLS=/path/to/testing-tools`, or the per-tool variables in [README.md](README.md#tool-locations). Then check:

```sh
python3.11 Agent/project_paths.py        # every line should say ok (temurin-jdk21 is optional)
```

Use Python 3.11 or newer (`module spider python`).

## 3. Build on a GPU compute node

Login nodes are for editing and copying. Build and run on a compute node, either interactively (`idev -p <gpu-queue> -N 1 -n 1 -t 02:00:00` on Lonestar6) or with `sbatch` (template below).

```sh
module load gcc cuda cmake               # find exact names with: module spider cuda
cd local-llm
GGML_CUDA=ON BUILD_DIR=build-cuda ./build.sh
```

- `GGML_NATIVE=ON` tunes for the build node's CPU, so build on the same node type you run on.
- If CMake cannot detect the GPU, add `-DCMAKE_CUDA_ARCHITECTURES=80` (A100) or `90` (H100) to `build.sh`.
- A failed CUDA build usually means the `cuda` module or a compatible `gcc` is not loaded.

Install the registry-enabled NonDex into the copied Maven repository once (Java parts, CPU):

```sh
export JAVA_HOME=$(python3.11 -c "import sys;sys.path.insert(0,'Agent');import project_paths as p;print(p.JAVA_HOME)")
export PATH=$JAVA_HOME/bin:$PATH
(cd NonDex && ../../testing-tools/apache-maven-3.9.9/bin/mvn -o -B -Dmaven.repo.local=$PWD/../../testing-tools/maven-repository \
  -DskipTests -Drat.skip=true -Dmaven.javadoc.skip=true -pl nondex-maven-plugin -am install)
```

## 4. Run the model server and check the GPU is used

```sh
cd local-llm
BUILD_DIR=build-cuda GPU_LAYERS=99 PORT=18080 ./serve.sh > logs/serve-gpu.log 2>&1 &
curl -s http://127.0.0.1:18080/health        # {"status":"ok"} once loaded
```

Check:
- `logs/serve-gpu.log` names the CUDA device and reports all layers offloaded to the GPU ("offloaded N/N layers").
- `nvidia-smi` shows about 20 GB in use by `llama-server`.
- In each response's `timings`, `predicted_per_second` should be around 100 tokens/s rather than 5–10. Prompt processing should be in the thousands of tokens/s.
- Keep `CONTEXT=16384` (the default) so runs stay comparable with the CPU runs. For several slots, use `PARALLEL=N CONTEXT=$((16384*N))`.
- The server listens on 127.0.0.1, so run the pipeline on the same node. From elsewhere, use an SSH tunnel.

Every run records the model and server identity. **Also record the hardware** (node type, GPU, CUDA version) with results. GPU and CPU outputs can differ slightly even at temperature 0, so do not compare GPU and CPU runs as if only one thing changed.

## 5. Smoke tests, in order

```sh
python3.11 Agent/project_paths.py
python3.11 -m unittest Agent.tests.test_nondex_registry Agent.tests.test_extension_registry   # Java/NonDex only
python3.11 -m unittest Agent.tests.test_batched_call1 Agent.tests.test_generate_registry_entry  # fake model, real controls
```

`test_batched_call1` and `test_generate_registry_entry` need the prepared documentation bundles. The bundles live under the ignored `experiments/registry-generation/build/docs-v2/`. Archived copies are in `experiments/registry-generation/evidence/docs-v2/`; copy them to the build path, or regenerate them with the `prepare_context.py` commands in [experiments/registry-generation/README.md](experiments/registry-generation/README.md).

## 6. sbatch template

```sh
#!/bin/bash
#SBATCH -J call1-gpu
#SBATCH -p gpu-a100          # verify the queue name
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -t 04:00:00
#SBATCH -A <your-allocation>
module load gcc cuda
cd $WORK/project/software-testing-final-project
(cd local-llm && BUILD_DIR=build-cuda GPU_LAYERS=99 PORT=18080 ./serve.sh > logs/serve-gpu.log 2>&1 &)
until curl -s http://127.0.0.1:18080/health | grep -q ok; do sleep 5; done
nvidia-smi > experiments/call1-batching/build/nvidia-smi.txt
BUILD_DIR=build-cuda GPU_LAYERS=99 python3.11 experiments/call1-batching/run_matrix.py \
  --output experiments/call1-batching/build/gpu-matrix-1
```

`run_matrix.py` restarts the server through `serve.sh` and passes the environment through, so `BUILD_DIR` and `GPU_LAYERS` carry over to each restart.

## Next steps

Use the [current handoff checkpoint](HANDOFF.md#current-checkpoint) for the active work order. The selected-API [unattended ISO-country run](experiments/registry-generation/evidence/iso-countries-unattended-1/RESULTS.md#replay) succeeded with the existing Qwen3-Coder-30B-A3B-Instruct Q4_K_M model on an A100; no larger weight download was needed. Its replay command uses port 18083, so point it at the port chosen for `serve.sh` on the current allocation. The next workflow task is inventory-to-target and subject selection, then a held-out evaluation. The first GPU matrix measured a speedup with four slots for batched Call 1. Repeat latency measurements before choosing a default slot count. New behavior families need suitable controls; the static `String[]` family already has a generic probe. [GPU matrix](experiments/call1-batching/README.md#lonestar6-gpu-matrix-december-1-2026).
