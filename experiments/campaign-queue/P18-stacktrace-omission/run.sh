#!/bin/bash
# Lead from queue entries P18-a6d8a36b3c / P18-9a798ddeb4 (redirected).
# slf4j-jdk14's JDK14LoggerAdapter.fillCallerData takes the caller's method name
# from new Throwable().getStackTrace(). Throwable.getStackTrace() permits a VM to
# "omit one or more stack frames", and in the extreme case return a zero-length
# array. HotSpot exposes both through product flags, so the alternates run on a
# real, unmodified JVM: -XX:-StackTraceInThrowable (no frames) and
# -XX:MaxJavaStackTraceDepth=N (deepest frames omitted).
# Runs the unchanged log4j-over-slf4j Bug131 and Bug139 tests (P18 at the pinned
# commit, classes built by the 10-seed stock NonDex run). Run on a compute node.
set -u
ROOT=/work/11161/hprasad/ls6/software-testing-final-project
HERE=$ROOT/experiments/campaign-queue/P18-stacktrace-omission
SRC=$ROOT/Agent/results/stock-nondex-20261209-10seeds/P18/src
JAVA=${JAVA_HOME:-/tmp/manual-review-jdk11}/bin/java
JUNIT=$(ls $ROOT/Agent/results/exhaustive-api-inventory-20261201/online-maven-cache/junit/junit/3.8.1/junit-3.8.1.jar)
CP=$SRC/log4j-over-slf4j/target/test-classes:$SRC/log4j-over-slf4j/target/classes:$SRC/slf4j-api/target/classes:$SRC/slf4j-jdk14/target/classes:$JUNIT
OUT=$HERE/runs/$(date -u +%Y%m%dT%H%M%SZ); mkdir -p $OUT
{
  echo "java: $($JAVA -version 2>&1 | head -1)"
  echo "commit: $(python3 -c "import json;print(json.load(open('$SRC/../result.json'))['commit'])")"
  echo "classpath sha256:"; for c in Bug131 Bug139; do sha256sum $SRC/log4j-over-slf4j/target/test-classes/org/dummy/$c.class; done
  sha256sum $SRC/slf4j-jdk14/target/classes/org/slf4j/impl/JDK14LoggerAdapter.class $JUNIT
} > $OUT/environment.txt
run() {  # label, jvm flags...
  label=$1; shift
  for t in org.dummy.Bug131 org.dummy.Bug139; do
    $JAVA "$@" -cp $CP junit.textui.TestRunner $t > $OUT/$label-$t.log 2>&1
    echo "$label $t exit=$? $(grep -E '^OK|^Tests run' $OUT/$label-$t.log | tail -1)" | tee -a $OUT/summary.txt
  done
}
run plain
run no-frames -XX:-StackTraceInThrowable
for d in 1 2 3 4 5 6 8 10 12 16; do run depth-$d -XX:MaxJavaStackTraceDepth=$d; done
run plain-recheck
echo "results: $OUT"
