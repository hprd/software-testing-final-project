# Documentation coverage recheck

Recorded November 30, 2026 (America/Chicago). This reruns preparation of the classification experiment and uses both parser adapters to investigate its six missing-documentation groups. It does not rerun LLM classification or claim that the production collector has been replaced.

## Results

The fresh unchanged `StreamsTest#testOfEnumeration` baseline passed. The original preparation pipeline again scanned 636 files and recorded 92,282 calls, with two unresolved records outside the target method. The selected method again contained 47 resolved calls across 21 API groups. Its JDK-only documentation collector again supplied 15 groups and left the same six unavailable.

| Source input | JavaParser 3.28.2 | Spoon 10.4.2, strict mode |
| --- | --- | --- |
| Project source only, plus the actual test runtime binary classpath | 1 of the six groups documented | 1 of the six groups documented |
| Project source plus matching JUnit source, with the same binary classpath | All 6 groups documented | All 6 groups documented |

Both configurations had zero recorded parser/model diagnostics. Matching selected exactly one declaration per recovered group, keeping primitive and Object overloads distinct. Both extracted original method Javadoc, class Javadoc, and implementation source with source locations. Source slices were checked against the supplied files.

The recovered groups are:

1. `Streams.<E>of(java.util.Enumeration<E>)` from Commons Lang revision `d58c7ed8d4d3283ee5fbd01a866ce9a10ecf80a8`.
2. `Assertions.assertEquals(int,int)`.
3. `Assertions.assertEquals(java.lang.Object,java.lang.Object)`.
4. `Assertions.assertEquals(long,long)`.
5. `Assertions.assertFalse(boolean)`.
6. `Assertions.assertTrue(boolean)`.

The five assertion groups come from **JUnit Jupiter API 5.14.4**, established from both the original and fresh target test runtime classpaths. Its binary was cached, but its source JAR was absent before this recheck. The matching source JAR was explicitly retrieved from Maven Central. The Commons Lang source was already present in the pinned subject checkout.

## What this establishes

The six gaps were limitations of the original JDK-only source lookup, not evidence that these methods lack documentation. Both tools can extract the direct documentation when the versioned sources are supplied. Changing parsers alone does not discover or download missing sources: the project-only control still leaves all five JUnit groups missing despite their compiled signatures being available.

A general collector therefore needs a source-resolution layer: use the subject checkout for project methods, identify actual dependency versions from the build, obtain corresponding source artifacts, and route owner/signature lookups into those sources. This probe supplies the two source files explicitly and uses generic erasure only for these six known target signatures; it is not a general dependency resolver or a complete applicable-contract collector.

The 15 JDK groups were retained as the original collector's output; the new probe covers the six gaps. Together these inputs provide direct documentation for all 21 groups in this method, but the supplementary results have **not** been wired into `Agent/contracts_deep_dive.py` or the staged review payload. The default preparation still reports its six gaps. Complete inherited/interface/linked contracts and relevant helper implementation context remain separate work.

No LLM requests were made. This recheck does not resolve the original `Hashtable.keys()` quotation error or show improved classification accuracy. The original failed run remains unchanged.

## Evidence

- [Summary](evidence/documentation-recheck/summary.json) and [readable extracted Javadoc/source](evidence/documentation-recheck/EXCERPTS.md).
- Raw enriched [JavaParser output](evidence/documentation-recheck/project-and-junit-javaparser.json) and [Spoon output](evidence/documentation-recheck/project-and-junit-spoon.json).
- Project-only [JavaParser control](evidence/documentation-recheck/project-only-javaparser.json) and [Spoon control](evidence/documentation-recheck/project-only-spoon.json).
- [Fresh baseline report](evidence/documentation-recheck/fresh-baseline-test.xml), [inventory summary](evidence/documentation-recheck/fresh-inventory-summary.json), and [JDK-only queue](evidence/documentation-recheck/fresh-jdk-api-queue.jsonl).
- [Source provenance/hashes](evidence/documentation-recheck/inputs.json), [probe provenance](evidence/documentation-recheck/provenance.json), [source snapshots](evidence/documentation-recheck/sources/), [licenses](evidence/documentation-recheck/licenses/), and [artifact manifest](evidence/documentation-recheck/evidence-manifest.json). The full inventory is omitted with its digest recorded.

## Reproduce

First run the classification wrapper's `prepare` command in a fresh directory as described in its [README](../classifying-nondeterministic-specification/README.md), using the original Temurin 11.0.33+10 build and pinned Commons Lang revision. Build the parser probes using the [comparison setup](README.md#reproduce). Obtain `org.junit.jupiter:junit-jupiter-api:5.14.4:jar:sources` and keep its source JAR unchanged.

Then, from the project root:

```sh
python3.11 experiments/source-context-comparison/recheck_documentation.py \
  --prepared experiments/classifying-nondeterministic-specification/build/new-preparation \
  --project search/sources/commons-lang \
  --java-home /path/to/jdk-11.0.33+10 \
  --junit-sources /path/to/junit-jupiter-api-5.14.4-sources.jar \
  --output experiments/source-context-comparison/build/new-documentation-recheck
```

Use fresh directories. The runner checks source version, the fresh preparation's six target groups, subject cleanliness, passing baseline, matching binary dependency version, per-group match counts, diagnostics, and source slices. It preserves missing-documentation controls alongside successful extractions. It does not invoke a model or mutate the main documentation queue.
