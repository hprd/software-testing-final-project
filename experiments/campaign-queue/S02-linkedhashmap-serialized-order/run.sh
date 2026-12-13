#!/bin/bash
# Lead from the S02 manual review (receipts 9d75f15f129d4864a2f5, 97813d83671668b66c6f).
# gson's LinkedTreeMap.writeReplace() serializes a parsed JSON object as a JDK
# LinkedHashMap. LinkedHashMap inherits HashMap's serialized form, whose @serialData
# says the key-value mappings "are emitted in no particular order"; readObject
# re-inserts them in stream order, which becomes the copy's iteration order.
# The patch (patch/LinkedHashMap.java, JDK 11.0.33 source plus a 4-line change)
# emits the mappings in reverse linked order. Runs the unchanged
# com.google.gson.JavaSerializationTest (S02 at the pinned commit, classes built by
# the 10-seed stock NonDex run): plain, patched, plain recheck. Run on a compute node.
set -u
ROOT=/work/11161/hprasad/ls6/software-testing-final-project
HERE=$ROOT/experiments/campaign-queue/S02-linkedhashmap-serialized-order
JH=${JAVA_HOME:-/tmp/manual-review-jdk11}
CP=$(cat $HERE/classpath.txt)
OUT=$HERE/runs/$(date -u +%Y%m%dT%H%M%SZ); mkdir -p $OUT/patched-classes
$JH/bin/javac --patch-module java.base=$HERE/patch -d $OUT/patched-classes \
  $HERE/patch/LinkedHashMap.java 2> $OUT/javac.log || { cat $OUT/javac.log; exit 1; }
{
  echo "java: $($JH/bin/java -version 2>&1 | head -1)"
  echo "subject: google/gson 828a97be0f8d58108b140b77df8dc76b657f4a87"
  sha256sum $HERE/patch/LinkedHashMap.java $OUT/patched-classes/java/util/LinkedHashMap.class
  sha256sum $(echo $CP | tr ':' '\n' | head -2 | sed 's#$#/com/google/gson/JavaSerializationTest.class#;2s#JavaSerializationTest#internal/LinkedTreeMap#')
} > $OUT/environment.txt
run() {  # label, jvm flags...
  label=$1; shift
  $JH/bin/java "$@" -cp $CP org.junit.runner.JUnitCore com.google.gson.JavaSerializationTest > $OUT/$label.log 2>&1
  echo "$label exit=$? $(grep -E '^OK|^Tests run' $OUT/$label.log | tail -1)" | tee -a $OUT/summary.txt
}
run plain
run patched --patch-module java.base=$OUT/patched-classes
run plain-recheck
echo "results: $OUT"
