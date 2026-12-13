#!/bin/bash
#SBATCH -J p03-date-tostring
#SBATCH -p development
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -t 00:45:00
#SBATCH -A CCR26073
#SBATCH -o experiments/campaign-queue/P03-date-tostring/slurm-%j.log
# Controlled comparison for queue entry P03-bfffd31459. CPU only; no model calls.
set -euo pipefail
cd /work/11161/hprasad/ls6/software-testing-final-project
JDK=/tmp/manual-review-jdk11
if ! "$JDK/bin/java" -version >/dev/null 2>&1; then
  rm -rf "$JDK"
  cp -r /work/11161/hprasad/ls6/testing-tools/source-context-comparison/jdk-11.0.33+10 "$JDK"
  chmod -R g-s "$JDK"
fi
python3.11 experiments/campaign-queue/P03-date-tostring/run_experiment.py --java-home "$JDK"
