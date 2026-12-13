#!/bin/bash
#SBATCH -J caller-campaign
#SBATCH -p gpu-a100
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -t 03:00:00
#SBATCH -A CCR26073
#SBATCH -o search/jobs/caller-campaign-%j.log
# Local model, caller-screen runner and blocker monitor for the API campaign.
# The runner resumes from saved decisions; START sets the first project.
# Also runs inside an idev session: FORCE=1 SLURM_JOB_ID=<idev job> bash this-file
# Parallel runners: give each a disjoint START..THROUGH range and its own LOG;
# set MONITOR=0 on all but one (projects write to separate directories).
set -uo pipefail
cd /work/11161/hprasad/ls6/software-testing-final-project
START=${START:-P07}
THROUGH=${THROUGH:-S03}
LOG=${LOG:-live-campaign.log}
MONITOR=${MONITOR:-1}
O=Agent/results/exhaustive-api-inventory-20261201/caller-screen-20261209-v3
JDK=/tmp/manual-review-jdk11
export PATH="$HOME/.local/bin:$PATH"

# Refuse to start a second runner: another session may already be screening.
if [ -z "${FORCE:-}" ] && [ -f $O/$LOG ] && [ $(( $(date +%s) - $(stat -c %Y $O/$LOG) )) -lt 300 ]; then
  echo "campaign log updated in the last 5 minutes; another runner is active. Exiting."
  exit 0
fi

if ! "$JDK/bin/java" -version >/dev/null 2>&1; then
  rm -rf "$JDK"
  cp -r /work/11161/hprasad/ls6/testing-tools/source-context-comparison/jdk-11.0.33+10 "$JDK"
  chmod -R g-s "$JDK"
fi

local-llm/start-gpu-server.sh > "search/jobs/model-$SLURM_JOB_ID.log" 2>&1 &
MODEL=$!
for i in $(seq 120); do
  curl -fsS http://127.0.0.1:18080/health 2>/dev/null | grep -q '"ok"' && break
  sleep 5
done
curl -fsS http://127.0.0.1:18080/health || { echo "model did not become healthy"; kill $MODEL; exit 1; }
echo

echo "=== job $SLURM_JOB_ID on $(hostname) $(date -u +%FT%TZ): resume from $START ===" >> $O/$LOG
/usr/bin/python3.11 -u search/screen_caller_assumptions.py --start-project "$START" --through-project "$THROUGH" \
  --follow-with-assessment --execute-experiments --java-home "$JDK" --output $O >> $O/$LOG 2>&1 &
RUNNER=$!
if [ "$MONITOR" = 1 ]; then
  echo $RUNNER > $O/runner.pid
  /usr/bin/python3.11 -u search/monitor_caller_campaign.py --output $O --interval 30 --wake-on-blocker \
    >> $O/monitor.log 2>&1 &
  echo $! > $O/monitor.pid
fi

wait $RUNNER
echo "runner exited $? at $(date -u +%FT%TZ)"
sleep 120   # let the monitor publish the final counts
[ "$MONITOR" = 1 ] && kill "$(cat $O/monitor.pid)" 2>/dev/null
kill $MODEL 2>/dev/null
