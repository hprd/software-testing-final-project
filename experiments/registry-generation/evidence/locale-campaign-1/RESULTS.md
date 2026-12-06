# GPU-backed available-locales extension

The subject is the original paper's Commons Lang revision,
`fad946a1d79486c5118a596e8ac67ef7d5189070`. Its unchanged
`LocaleUtilsTest#testAvailableLocaleList` compares the ordered list
cached from one call to `Locale.getAvailableLocales()` against another
call. The original NonDex paper modeled several `java.text` locale
lookup methods. Table I does not include `java.util.Locale.getAvailableLocales()`.
Table IV is a partial list of reported failures, so it cannot establish
whether the authors ever observed this test. [Original paper](https://www.cs.cornell.edu/~legunsen/pubs/ShiETAL16NonDex.pdf#page=5)

On Temurin 11.0.33+10, the pinned stock NonDex probe observed zero
choices and one order in 24 warmed calls on each of three seeds. The
runtime returned 748 locales and one occurrence of `Locale.US`, at
index 369, identical by reference to the constant. This is the tested
default-provider scope.

## Model and review

1. The A100-hosted local model proposed an array permutation and varying
   the installed providers. The contract coverage check also flagged a
   missing return fact. The review retained permutation for a fixed
   provider inventory, corrected the fact classification, and restored
   the installed-locale array guarantee. The rejected response was
   retained and bound to the reviewed input by hash.
2. The first implementation-assessment packet exceeded the configured
   context window. The narrower expansion used two implementation
   excerpts and disclosed seven source gaps. The model identified a safe
   successful-return hook after the JDK clones the internally cached
   array.
3. The assistant asked the model to preserve membership and multiplicity
   and leave the seeded choice to NonDex. The generated payload clones
   the returned array and swaps the US locale with its first entry. It
   uses the `Locale.US` constant for that entry. The default-provider
   check establishes that the constant was the original array object in
   this run. Other providers and JDKs have not been validated. The model
   source compiled unchanged and passed 19/19 registry controls.

## Comparison

The first subject attempt lacked the historical Surefire JUnit47 provider.
After fetching version 2.18.1 to an isolated Maven cache, the unchanged
test ran through the registry-enabled `2.2.5-registry-SNAPSHOT` Maven
goal. The Maven command uses Java 8 source and target options on JDK 11
and skips the obsolete Animal Sniffer signature lookup. The test and
production sources remained pinned. The ten seeds each ran under two
Surefire configurations.

| Stage | Result |
| --- | --- |
| Plain baseline | 1/1 passed |
| Project NonDex plugin, stock instrumentation | 20/20 passed |
| Candidate isolated | 6/20 failed |
| Candidate combined with stock | 6/20 failed |
| Plain recheck | 1/1 passed |

All failures occurred at the expected comparison at
`LocaleUtilsTest.java:335`. Each run observed two eligible factory calls.
In both instrumented stages, the test failed in all six executions with
exactly one alternate and passed in all 14 executions with zero or two
alternates. This ties the failure to inconsistent ordering across the
two calls. The candidate is disabled and was selected explicitly for
this run.

## Evidence

- [Original Call 1](locale-call1/result.json) and [reviewed input](reviewed-classification.json)
- [Call 2](call2.json) and [generation guidance](generation-input.json)
- [Generation receipt](generation.json) and [model source](LocaleGetAvailableLocalesGeneratedOrder.java)
- [Controls](validation.json), [stock probe](locale-stock-probe.log),
  [locale reference identity](locale-identity.log) and [subject runs](subject.json)

The receipts preserve their original paths and hashes. Full requests,
responses, Surefire reports and comparison logs are in the ignored local
run directory `Agent/results/exhaustive-api-inventory-20261201/`.
