# Java API assumption search

December 1, 2026. This exploratory search starts with projects where NonDex
reported implementation-dependent failures, then uses the available Commons IO
checkout to look for additional behavior families. Each local finding identifies
the API, the consumer of its result or side effect, and the assumption that
would fail under a specification-permitted alternative.

The follow-up [workflow run](API-WORKFLOW-RUN.md) records the original-paper
exclusions, per-API preparation results, and the fresh stock comparison.

## Scope and selection

- **Original NonDex study.** Tables III and IV provide 21 positive projects
  from 195 evaluated and a partial list of their 60 detected tests. We used the
  published Commons Lang cases to anchor the local search and selected published
  examples with different use patterns as comparison cases. The study used a
  historical NonDex implementation. [2016 study, Tables III–IV and Figure 5](https://www.cs.cornell.edu/~legunsen/pubs/ShiETAL16NonDex.pdf#page=5)
- **Later NonDex study.** DexFix ran NonDex on 200 projects and reported 275
  tests with a specific root cause. We inspected the worked examples in
  Section III for production-code, assertion, and dependency-level assumptions.
  [DexFix, Sections III and V](https://mir.cs.illinois.edu/marinov/publications/ZhangETAL21DexFix.pdf#page=2)
- **Local source review.** We verified the checkout commits for Commons Lang
  (`d58c7ed8d4d3283ee5fbd01a866ce9a10ecf80a8`, a later revision of a
  study project) and Commons IO (`0c640aef74c65292ef313596f58c48b1b121e1e7`,
  a supplemental project already used in this repo). We searched
  `src/main/java` and `src/test/java` for reflection, collectors, stream
  ordering/short-circuiting/callbacks, and directory traversal, then read
  matching tests and followed selected calls into their implementations.
  AssertJ and Jimfs were in the earlier manifest but had no local source
  checkout for this pass. The pinned iDoFT entry is a follow-on index.
  [Revision manifest](Source-revisions.json) · [Earlier search](NONDEX-TEST-GUIDED-SEARCH.md)
- **Evidence boundary.** This is a targeted source review plus selected
  published results. The search has no prevalence denominator across the
  studies and provides no held-out accuracy estimate. The pinned
  [NonDex coverage audit](../NonDex.wiki/SUPPORTED-APIS.md) is the coverage
  authority. Source checks for candidate stream and collector paths used the
  pinned instrumentation and the Java 11 API documentation.

## Local findings and scope for new API work

| Subject and call site | Observed assumption and contract boundary | Evidence |
| --- | --- | --- |
| Commons Lang `FieldUtilsTest#testGetAllFieldsList` | The test compares the ordered list from `Number.class.getDeclaredFields()` with a list built from a separate call in `FieldUtils.getAllFieldsList`. Independent permutations of the same fields can break the list equality. The sibling `testGetAllFields` sorts both arrays, and the later comparison for `Integer` uses sets. | Source-reviewed on the pinned checkout. Original NonDex reported this test at historical revision `fad946a1`. Existing stock hook. [Test](https://github.com/apache/commons-lang/blob/d58c7ed8d4d3283ee5fbd01a866ce9a10ecf80a8/src/test/java/org/apache/commons/lang3/reflect/FieldUtilsTest.java#L148-L174) · [Implementation](https://github.com/apache/commons-lang/blob/d58c7ed8d4d3283ee5fbd01a866ce9a10ecf80a8/src/main/java/org/apache/commons/lang3/reflect/FieldUtils.java#L75-L80) · [Java contract](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/lang/Class.html#getDeclaredFields()) |
| Commons Lang `CompareToBuilder.reflectionCompare` | The first unequal included field in the `getDeclaredFields()` array decides the comparison. For two objects where one field compares less and another greater, changing field order can change the sign. The library explicitly documents using reflection order. A test or caller that needs a portable field priority must establish that priority independently. | Production source example. No existing failing test identified in this pass. Existing stock hook. [Documented behavior](https://github.com/apache/commons-lang/blob/d58c7ed8d4d3283ee5fbd01a866ce9a10ecf80a8/src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java#L100-L109) · [Loop](https://github.com/apache/commons-lang/blob/d58c7ed8d4d3283ee5fbd01a866ce9a10ecf80a8/src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java#L200-L214) |
| Commons IO `IOStreamTest#testUnordered` | Both the JDK sanity check and the Commons IO wrapper assert exactly `[A, B]` after `unordered().toArray()`. The wrapper delegates to the JDK. The pipeline has no defined encounter order after `unordered()`, so `[B, A]` preserves the two elements and would fail both assertions. An ordered stream without this operation is a useful control. | Two assertion sites in one test method, one behavior family. The pinned stock audit and source provide no hook for this exact stream path. [Test](https://github.com/apache/commons-io/blob/0c640aef74c65292ef313596f58c48b1b121e1e7/src/test/java/org/apache/commons/io/function/IOStreamTest.java#L620-L625) · [Delegate](https://github.com/apache/commons-io/blob/0c640aef74c65292ef313596f58c48b1b121e1e7/src/main/java/org/apache/commons/io/function/IOBaseStream.java#L126-L134) · [Java contract](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/util/stream/package-summary.html#Ordering) |
| Commons IO `IOStreamTest#testPeek` and `#testSkip` | `peek(...).count()` is expected to leave the callback's reference unchanged on Java 11 and later. `skip(1).peek(...).count()` expects traversal and callback exceptions on Java 11–16 and elision on Java 17 and later. Java SE 11 permits an implementation to skip traversal when it can compute the count directly. It can also traverse a pipeline whose count it could have optimized. The Java 11 assertions characterize OpenJDK behavior and would fail on a conforming implementation that makes a different optimization choice. Preserve the count and treat callback execution and its exceptions as separate observations. | Two test methods, one optimization family. The pinned stock audit and source provide no hook for this path. [Test](https://github.com/apache/commons-io/blob/0c640aef74c65292ef313596f58c48b1b121e1e7/src/test/java/org/apache/commons/io/function/IOStreamTest.java#L512-L579) · [Java SE 11 count contract and API note](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/util/stream/Stream.html#count()) |
| Commons IO `PathUtils.contentEquals(FileSystem, FileSystem)` | It collects each root iterable into a list and sorts that list in place. A result from `Collectors.toList()` can preserve membership and encounter order while rejecting sorting. Distinct Jimfs and ZIP filesystem comparisons exercise the caller. This extends the existing Commons Lang collector witness to a second consumer and project. | Source-reviewed production candidate. [Collector and sort](https://github.com/apache/commons-io/blob/0c640aef74c65292ef313596f58c48b1b121e1e7/src/main/java/org/apache/commons/io/file/PathUtils.java#L1906-L1945) · [Caller](https://github.com/apache/commons-io/blob/0c640aef74c65292ef313596f58c48b1b121e1e7/src/main/java/org/apache/commons/io/file/PathUtils.java#L378-L392) · [Tests](https://github.com/apache/commons-io/blob/0c640aef74c65292ef313596f58c48b1b121e1e7/src/test/java/org/apache/commons/io/file/PathUtilsContentEqualsTest.java#L188-L229) · [Java contract](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/util/stream/Collectors.html#toList()) |

Reviewed controls include `IOStreamTest#testFindAny`, which checks presence
and absence without picking a winner when two elements match, and Commons
Lang's sorted reflection-array comparison described above. These illustrate
why API spellings and occurrence counts alone are insufficient. Some Commons IO
NIO tests use singleton or mocked directory streams, so those calls do not by
themselves demonstrate reliance on traversal order.

## Local execution evidence

On Temurin 11.0.33+10 and Maven 3.9.9, an offline build of the pinned
Commons IO sources passed all 19 invocations of `PathUtilsContentEqualsTest`
and `IOStreamTest#testUnordered`. With the existing standalone JDK patch
making `Collectors.toList()` return an unmodifiable result, **7 of 19**
content-comparison invocations errored. Each raised
`UnsupportedOperationException` at `PathUtils.toSortedList:1942`
through `PathUtils.contentEquals:382`. The affected invocations were three
Jimfs-versus-Jimfs, three Jimfs-versus-ZIP, and one ZIP-versus-ZIP. The
unpatched recheck passed all 19 again plus the three stream tests
`testPeek`, `testSkip`, and `testUnordered`. This is an additional
standalone collector witness with unchanged subject Java sources. There
was no stock NonDex comparison in this run.

To replay, build the pinned Commons IO checkout in a scratch directory with
Maven `-o -B -Drat.skip=true -Dtest=PathUtilsContentEqualsTest test` using
the project's Maven cache. Compile the [existing collector patch source](../experiments/classifying-nondeterministic-specification/evidence/uncovered-tolist-20261201/patch/src/java/util/stream/Collectors.java)
with Java 11 `javac --patch-module java.base=<source-root> -d <patch-classes> <source-file>`.
On the already compiled subject, run `-Dtest=PathUtilsContentEqualsTest surefire:test`
with `--patch-module java.base=<patch-classes>` in the Surefire fork JVM
arguments. For the direct Surefire invocation, replace the scratch POM's
`@{argLine}` placeholder with that option. Remove the placeholder for the
plain direct recheck, since the direct goal skips the lifecycle step that
normally populates it. The first direct attempt left the placeholder literal
and failed before executing tests.

A separate Java 11 probe compared a sized single-element stream and an
unknown-size stream yielding the same element. Both returned a count of one.
`peek` ran zero times for the former and once for the latter. This
illustrates callback elision across source shapes. The Commons IO stream tests
have only a plain local run so far.

## Published NonDex comparison cases

These are selected historical cases from the studies. We inspected the
published explanations and did not rerun the historical checkouts. Use the
study revisions and fix links when deciding whether a case remains on a later
revision.

| Project and test | API-dependent observation | Published evidence |
| --- | --- | --- |
| Commons CLI `OptionGroupTest#testToString`, `a0dcd6a0` | `HashMap.values()` iteration feeds the option display. The test accepts either order but can compare two independently rendered strings and assume they agree. | [NonDex, Figure 5](https://www.cs.cornell.edu/~legunsen/pubs/ShiETAL16NonDex.pdf#page=7) |
| ReflectASM `FieldAccessTest#testIndexSetAndGet`, `455f612e` | Index-based field access depends on enumeration of `Class.getDeclaredFields()`. The study reports failures in FULL mode only. This is a candidate control for repeated-call consistency, with cause attribution at the paper's level. | [NonDex, Tables III–IV](https://www.cs.cornell.edu/~legunsen/pubs/ShiETAL16NonDex.pdf#page=6) |
| Hadoop `TestMetricsSystemImpl#testInitFirstVerifyCallBacks` | Reflection enumeration propagates into a metrics list whose first element is asserted. Sorting fields by name stabilized the order in the reported rerun. | [DexFix, Section III-A](https://mir.cs.illinois.edu/marinov/publications/ZhangETAL21DexFix.pdf#page=3) · [Upstream fix](https://github.com/apache/hadoop/pull/1868) |
| Quarkus `CompilerFlagsTest#defaulting` | Multiple `HashSet` traversal sites feed the order-sensitive compiler flags output. The paper traces distinct allocations in production and test code. | [DexFix, Section III-B](https://mir.cs.illinois.edu/marinov/publications/ZhangETAL21DexFix.pdf#page=3) · [Upstream change](https://github.com/quarkusio/quarkus/pull/6839) |
| Graylog `V20161215163900_MoveIndexSetDefaultConfigTest#upgrade`, `87d63f6` | A dependency creates the unordered `HashSet`. The subject asserts the output with AssertJ's order-sensitive `containsExactly`. | [DexFix, Section III-D and Table II](https://mir.cs.illinois.edu/marinov/publications/ZhangETAL21DexFix.pdf#page=4) · [Upstream fix](https://github.com/Graylog2/graylog2-server/pull/8087) |

## Reproduce the source search

From the project root, with the pinned subjects in `search/sources/`:

```sh
rg -n 'getDeclared(Fields|Methods)\(|getMethods\(|getFields\(|Collectors\.to(List|Set|Map)\(' \
  search/sources/{commons-lang,commons-io}/src/{main,test}/java
rg -n '\.(unordered|findAny|peek|walk|listFiles|newDirectoryStream)\(' \
  search/sources/{commons-lang,commons-io}/src/{main,test}/java
rg -n 'testUnordered|testPeek|testSkip|testGetAllFieldsList|toSortedList|testContentEqualsFileSystems' \
  search/sources/{commons-lang,commons-io}/src/{main,test}/java
```

The small, finite `unordered().toArray()` testcase is a candidate for a
new stock-versus-perturbed experiment. A useful scoped alternate would change
only the permutation of an explicitly unordered result and retain the ordered
case as a control. The `peek().count()` cases provide a different behavior
family, where the count stays constant while callback execution varies. These
exploratory cases can serve as development controls. An independently selected
cohort remains open under the [subject-selection protocol](SUBJECT-SELECTION-PROTOCOL.md).
