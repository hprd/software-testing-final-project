# JavaParser and Spoon source-context comparison

This controlled experiment compares source extraction and static reference resolution for `Hashtable.keys()` and `Stream.findFirst()` using the exact JDK source archive recorded by the classification pilot. It does not run an LLM, generate perturbations, or extend NonDex.

Start with [RESULTS.md](RESULTS.md), the readable [extracted excerpts](evidence/EXCERPTS.md), and the raw [JavaParser](evidence/javaparser.json) and [Spoon](evidence/spoon.json) outputs.

For the six project/JUnit documentation gaps in the original classification pilot, see the separate [documentation coverage recheck](DOCUMENTATION-RECHECK.md). It includes a fresh preparation run and project-only versus project-plus-JUnit-source controls.

## Scope and configuration

- Temurin **11.0.33+10**, source archive SHA-256 `ab658c99b66fe05565e69651fd3f176ee4a65c5879e9f6cb4bed215b492072c0`.
- JavaParser + SymbolSolver **3.28.2** and Spoon **10.4.2**, pinned in [pom.xml](pom.xml). Spoon 10 was selected to run on Java 11; this is not a comparison of every release or configuration.
- Both receive the same **16 manually selected, unmodified JDK source files**, listed in `prepare.py` and [inputs.json](evidence/inputs.json). The selection deliberately includes the known relevant helpers. Discovery of those files is not an experimental result.
- A **generated minimal `module java.base {}` descriptor** supplies module identity for this partial source model. It replaces only module metadata for analysis; API implementation and documentation bytes are unchanged. The original descriptor exports packages outside this selected scope. JavaParser and Spoon both receive the same generated descriptor.
- JavaParser uses a source-first `JavaParserTypeSolver` and a runtime `ReflectionTypeSolver` fallback. Spoon uses strict `noClasspath=false`, Java 11 compliance, and the pinned runtime classes. A resolved binary declaration is not counted as retrieved source.
- Each root follows method and constructor references to depth two, with a cap of 40 visited declarations; fields are recorded separately. This custom traversal does not expand dynamic dispatch, method references, field initializers, or every method of a returned object.
- Twelve explicitly selected supplementary method-name queries return 15 declarations. `FindOps.accept` returns four reference/primitive variants, showing why exact owner and signature filtering matters. Supplementary lookups are separate from automatic call traversal.

`ContextProbe.java` is a custom adapter over each library. The JSON format and traversal policy belong to this experiment, not an out-of-the-box product feature. Source text is read from original files using parser positions, rather than pretty-printed ASTs. JavaParser excerpts include whole source lines; Spoon uses exact character spans, sometimes including attached comments. Their spans need not be identical.

## Reproduce

Use Python 3.11, Maven 3.9.9, and the original Temurin JDK. The installed Java 11 path had been updated to 11.0.33.1+1, so the recorded build was recovered into `/misc/scratch/hkp423/testing-tools/source-context-comparison/jdk-11.0.33+10`. `prepare.py` refuses a mismatched source archive. On another machine, obtain that build from [the Temurin release](https://github.com/adoptium/temurin11-binaries/releases/tag/jdk-11.0.33%2B10), then set `JAVA_HOME` to its location.

From this experiment directory:

```sh
export JAVA_HOME=/path/to/jdk-11.0.33+10
export PATH="$JAVA_HOME/bin:$PATH"
mvn -B -ntp compile dependency:build-classpath -Dmdep.outputFile=target/classpath.txt
python3.11 run.py --java-home "$JAVA_HOME" --output build/new-run
python3.11 analyze.py build/new-run
```

Use a fresh output directory. Dependencies require network access on the first build; an appropriate populated Maven cache supports offline use. The local run used `-Dmaven.repo.local=/misc/scratch/hkp423/testing-tools/maven-repository`.

`run.py` records commands, runtime, library JAR hashes, and harness hash. `analyze.py` checks the observed chains, documentation, field initialization, explicit ordering branch, and absence of diagnostics; it writes `summary.json` and `EXCERPTS.md`. These checks validate this extraction experiment, not all symbol resolution or contract interpretation.

The selected final evidence is copied from ignored `build/final-with-docs/`. Earlier setup trials remain in ignored build directories; selected initial module failures are retained under [setup-attempts](evidence/setup-attempts/). The evidence manifest records current source/script and evidence hashes. JDK excerpts are attributed to OpenJDK/Temurin and distributed with [license](evidence/JDK-LICENSE.txt), [additional information](evidence/JDK-ADDITIONAL-LICENSE-INFO.txt), and [assembly exception](evidence/JDK-ASSEMBLY-EXCEPTION.txt).
