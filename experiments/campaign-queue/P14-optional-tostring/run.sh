#!/bin/bash
# Runs the unchanged test classes (built by the 10-seed stock NonDex run) on Temurin
# 11.0.33+10: plain, with the JDK class in patch/ (--patch-module java.base), and a
# plain recheck. The patch is the JDK 11.0.33 source with one marked change; see README.md.
# Usage: run.sh TESTCLASS...   Run on a compute node.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
JH=${JAVA_HOME:-/tmp/manual-review-jdk11}
CP=$(cat $HERE/classpath.txt)
OUT=$HERE/runs/$(date -u +%Y%m%dT%H%M%SZ); mkdir -p $OUT/patched-classes
$JH/bin/javac --patch-module java.base=$HERE/patch -d $OUT/patched-classes \
  $(find $HERE/patch -name '*.java') 2> $OUT/javac.log || { cat $OUT/javac.log; exit 1; }
{
  echo "java: $($JH/bin/java -version 2>&1 | head -1)"
  find $HERE/patch $OUT/patched-classes -type f \( -name '*.java' -o -name '*.class' \) -exec sha256sum {} +
  echo "classpath:"; echo $CP | tr ':' '\n'
} > $OUT/environment.txt
for label in plain patched plain-recheck; do
  flags=(); [ $label = patched ] && flags=(--patch-module java.base=$OUT/patched-classes)
  $JH/bin/java "${flags[@]}" -cp $CP org.junit.runner.JUnitCore "$@" > $OUT/$label.log 2>&1
  echo "$label exit=$? $(grep -E '^OK|^Tests run' $OUT/$label.log | tail -1)" | tee -a $OUT/summary.txt
done
echo "results: $OUT"
