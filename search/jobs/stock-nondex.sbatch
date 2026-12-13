#!/bin/bash
#SBATCH -J stock-nondex
#SBATCH -p normal
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -t 24:00:00
#SBATCH -A CCR26073
#SBATCH -o search/jobs/stock-nondex-%j.log
# Stock NonDex on the pinned subjects. PROJECTS limits the set (default all 24);
# RUNS sets the shuffled runs (default 3) and OUT the output directory.
set -uo pipefail
cd /work/11161/hprasad/ls6/software-testing-final-project
JDK=/tmp/stock-nondex-jdk11
rm -rf "$JDK"; cp -r /work/11161/hprasad/ls6/testing-tools/source-context-comparison/jdk-11.0.33+10 "$JDK"; chmod -R g-s "$JDK"
python3.11 -u search/run_stock_nondex.py --java-home "$JDK" --jobs "${JOBS:-6}" --runs "${RUNS:-3}" ${OUT:+--output $OUT} ${PROJECTS:+--projects $PROJECTS}
