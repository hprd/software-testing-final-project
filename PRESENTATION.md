# Extending NonDex with LLM-assisted Java API perturbations

**15 minutes total.** The eight main slides target **11:30**, leaving **30 seconds** for transitions and **3:00** for questions. Use saved logs for the demos and keep the backup slides for Q&A.

## Slide production brief

- Build eight main slides in 16:9, followed by three backup slides. Use each numbered heading as its slide title, omitting the number and timestamp. Use the document title as slide 1's title and its numbered heading as the takeaway directly below it.
- Use the **On slide** text and the display labels under **Figure/layout**. When a figure already presents a bullet's content, use the figure as the slide copy. Keep timestamps, speaker notes, and construction directions offscreen. Put source links in speaker notes. On the two demo slides, include the specified source location in the assertion panel.
- Use the formatting from the prompted slideshow format.
- Build from the figures and data below. The demo panels are static excerpts, and the GPU chart uses the supplied measurements.

## 1. Two extensions exposed order assumptions · 0:00–1:00

**On slide**

- **Goal:** Extend NonDex to exercise behaviors that Java specifications permit.
- **Result:** Two model-written perturbations exposed order assumptions in unchanged Apache tests.
- **Current scope:** Reviewed contracts, guided generation, and staged registry entries.

**Figure/layout.** Under the title and takeaway, use the three bullets as a short left column. On the right, draw three boxes in a row or column labeled `Same input` → `Different permitted order` → `Order-sensitive assertion fails`. The first two boxes share a connector through a small label `NonDex seeded choice`. Use this as a conceptual figure and save the actual assertions for slides 4 and 5.

**Speaker notes.** A test can pass consistently on one JDK while relying on an order the API never promises. NonDex can expose that dependency by selecting another permitted result. We are testing how much of the work of adding a new perturbation can be automated. In this prototype, the model proposes behaviors and writes Java, while the test harness checks and executes the candidate. [Project goal and current status](HANDOFF.md#project-standing)

## 2. How we chose the two APIs · 1:00–2:15

**On slide**

- **5,047 Java test-source files** across Commons Lang, Commons IO, AssertJ, and Jimfs.
- **Nine prioritized leads or API families.** Two had concrete order-sensitive assertions and went through the assisted extension workflow.
- Stock NonDex at `f1f407c` lacks active hooks for **`Hashtable.keys()`** and **`java.nio.file.Files.list(Path)`**.

**Figure/layout.** Convert the first two bullets to a left-to-right search diagram. Use three boxes labeled `5,047 Java test-source files`, `9 prioritized leads or API families`, and `2 assisted extension cases`. Put `Commons Lang · Commons IO · AssertJ · Jimfs` under the first box. Label the arrows `Search source and inspect usage` and `Check the contract and stock hooks`. Put the two method names beneath the last box. Use equal-sized boxes because the labels have different units. Keep the stock-revision claim beneath the figure.

**Speaker notes.** We used keyword searches to locate API use, read the relevant Java contracts, inspected how tests consumed the results, and checked the pinned NonDex instrumentation. The file count describes the search corpus. The other seven entries are exploratory leads, with coverage and test applicability still to verify. Name the full `Files.list(Path)` API because stock NonDex already shuffles the array returned by `java.io.File.list()`. [Search method and leads](search/NONDEX-TEST-GUIDED-SEARCH.md#search-scope-and-reproducibility) · [Pinned coverage audit](NonDex.wiki/SUPPORTED-APIS.md)

## 3. The model proposes, the tools validate · 2:15–4:15

**On slide**

```text
Pinned Javadoc → 1. Contract + proposal → 2. Feasibility → Review
→ 3. Java payload + guard → Compile → Compose → Controls → Subject runs
```

- **Model:** What may vary, where it can change, and what code implements it.
- **Tools:** Source and outcome checks, exact hook, seeded choice, compilation, and validation.
- **Bound:** At most one diagnostics-driven repair per generation branch.

**Figure/layout.** Replace the text schematic with an editable two-row flowchart. In the first row, draw `Pinned Javadoc` → `Call 1 · Contract + proposal` → `Call 2 · Feasibility` → `Approve exact candidate`. From approval, continue on the second row with `Call 3 · Java payload + guard` → `Compile + compose` → `Controls` → `Subject runs`. Use teal outlines on the three model boxes and amber on approval. Draw one dashed arrow labeled `One repair from diagnostics` from `Compile + compose` and `Controls` back to Call 3. Print `Local Qwen3-Coder-30B-A3B · 16K context` as a short footer. Use the three bullets below the flow or as a right-hand legend.

**Speaker notes.** Call 1 uses the API's Javadoc and linked contract evidence to identify guarantees and propose two outcomes for the same input. Call 2 adds implementation context and identifies a feasible hook, guard, and tests. Approval binds the reviewed scope to the exact candidate. Call 3 writes the alternate behavior and suggests a guard. NonDex owns the successful-return hook and chooses between the original result and the alternate using its seeded exploration. We used local Qwen3-Coder-30B-A3B with a 16K context. [Pipeline and review gates](experiments/registry-generation/README.md#run-the-review-gated-pipeline)

## 4. Hashtable demo · 4:15–5:45

**On slide**

- `keys()` returns an eager snapshot in reverse enumeration order when selected.
- Commons Lang expected `[OneOne, TwoTwo]` and received `[TwoTwo, OneOne]`.
- **Assistance:** Corrected incomplete contract evidence → approved scope → first generated payload passed.

**Figure/layout.** On the left, draw two rows of key tiles. `Original enumeration` has `One`, `Two`. `Generated alternate` has `Two`, `One`. Connect corresponding keys with crossed arrows and label the operation `Eager snapshot + reversal`. On the right, use the following two-line excerpt, with the source location below it. Keep the assistance sequence as a single strip along the bottom. The excerpt takes the place of the equivalent assertion bullet.

```text
Expected  [OneOne, TwoTwo]
Observed  [TwoTwo, OneOne]
StreamsTest.java:246
```

**Speaker notes.** Show the saved assertion at `StreamsTest.java:246`. The table has the same keys. The test maps them to strings and compares the resulting list in a fixed order. Say that the 19 controls passed for the staged experiment. If asked about enabling it, the size guard can call an overridden `size()` on a subclass and introduce an exception into `keys()`. [Saved assertion](experiments/registry-generation/evidence/resume-1/hashtable-subject/registry-isolated.log) · [Guard review](experiments/registry-generation/RESULTS.md#staged-hashtable-admission-review)

## 5. Files.list demo · 5:45–7:15

**On slide**

- Lazy swap: `[A, B, C, D]` → `[B, A, C, D]`. Close delegates to the original stream.
- Commons IO compares the first entries from two listings. Exactly one alternate caused the observed mismatch.
- **Assistance:** Corrected contract → compile and source-policy failures → concrete Java and traversal guidance → passing model output.

**Figure/layout.** On the left show two rows of entry tiles. `Original stream` reads `A · B · C · D`. `Alternate stream` emits `B · A · C · D`. Connect the first two positions with crossed arrows under `Read up to two on first advance` and draw straight arrows for C and D under `Forward the rest`. Put `Close wrapper → close original stream` under the rows. On the right show the abbreviated saved mismatch below. The filenames are real and the shared directory prefix is omitted. Keep the assistance sequence along the bottom.

```text
Expected from first listing   .gitattributes
Observed from second listing  SECURITY.md
IOBinaryOperatorStreamTest.java:102
```

**Speaker notes.** Show the saved assertion at `IOBinaryOperatorStreamTest.java:102`. The final model output compiled unchanged. It passed 19 controls and a separate scope probe. The wrapper can read two entries during the first advance, so a failure on the second read can surface during the first `findFirst()`. The tested scope was one sequential consumer of a stable directory on the default filesystem. [Saved assertion](experiments/registry-generation/evidence/files-list-assisted-3/subject-comparison/registry-isolated.log) · [Generation and validation](experiments/registry-generation/RESULTS.md#assisted-fileslist-generation-and-subject-comparison)

## 6. Attributing the failures · 7:15–8:45

**On slide**

| Expected assertion failures per execution | Stock | Extension isolated | Extension + stock |
| --- | ---: | ---: | ---: |
| Commons Lang `testOfEnumeration` | 0/20 | 12/20 | 12/20 |
| Commons IO `testReduce` | 0/10 | 3/10 | 3/10 |

Both plain baselines and rechecks passed. Both generated candidates remain staged and disabled by default.

**Figure/layout.** Render the table as the central visual, with large numerator/denominator text. Keep the stock column slate and the two extension columns teal. Use the visible test names as row labels. Above the table show the protocol strip `Plain baseline → Stock → Extension isolated → Extension + stock → Plain recheck`. Below it add `19/19 controls per generated payload` and `10 seeds per NonDex stage · 2 Surefire configurations for Lang · 1 for IO`. Keep the baseline and staging sentence below the figure.

**Speaker notes.** Each NonDex stage used ten seeds. Commons Lang ran two Surefire configurations, giving it twenty executions per stage. Commons IO ran one. The isolated runs filtered to the target API. The combined runs kept stock perturbations active too. These are execution counts for two selected assertions. The main result is that both expected dependencies appeared under the extensions and neither appeared in the stock comparison. [Hashtable runs](HANDOFF.md#hashtable-demo-ready) · [Files.list runs](experiments/registry-generation/evidence/files-list-assisted-3/subject-score.json)

## 7. What still needs work · 8:45–10:00

**On slide**

- **Correctness:** A `java.io.File.list()` reconstruction proposed dropping duplicates. Its examples violated the one-name-per-entry guarantee.
- **Response:** The new outcome check blocks that saved proposal before feasibility.
- **Performance:** Four A100 slots reduced v16 Call 1 wall time by **27%** for Hashtable and **26%** for Files.list for the same workloads.

**Figure/layout.** Split the slide into `Outcome check` and `Call 1 on one A100`. On the left, use two example rows from the stock `java.io.File.list()` reconstruction. Label `[a, b] → [b, a]` as `Same names and counts`. Label `[a, a] → [a]` as `Changed count · blocked before Call 2`. These are abbreviated outcome examples, with the second row illustrating the rejected proposal. On the right use paired horizontal bars labeled `1 slot` and `4 slots` on a common linear 0–40 second scale. Values are `22.0` and `16.1 s` for Hashtable and `32.7` and `24.1 s` for Files.list. Label the reductions `27%` and `26%`. Caption `Same v16 workload · one measurement per configuration · excludes model loading`.

**Speaker notes.** The duplicate-removal proposal passed the old structural checks, and the model later marked it eligible. The offline replay now catches the changed counts and recognizes the valid permutation. That check covers the specific listing invariant. The GPU figures are one measurement per configuration and cover only Call 1. Full Java/Maven subject comparisons took **6:21** for Hashtable and **4:49** for Files.list. [Stock reconstruction and regression](experiments/registry-generation/RESULTS.md#untuned-filelist-stock-reconstruction) · [A100 timing](HANDOFF.md#a100-profiling)

## 8. Next evaluation · 10:00–11:30

**On slide**

1. Freeze an independently reviewed API and expected behavior before inference.
2. Compare reviewed primitive selection and a reasoning model under the same checks.
3. Track successful unattended runs, false positives, and manual corrections by stage.

**Figure/layout.** Use the three numbered statements as the content of three stacked, connected cards headed `Freeze the case`, `Compare approaches`, and `Measure outcomes`. Below the cards print the closing takeaway `Two guided extensions ran through NonDex. Next, measure how much guidance can be removed.`

**Speaker notes.** Start with an API outside the tuned cases and establish its stock coverage before calling it a new extension. We already piloted selection from a fixed menu for Files.list. It chose the existing first-pair swap even when we removed the approval text that named it. Next we want to measure whether that approach or a reasoning model reduces corrections while preserving behavior. Close with one sentence: guided generation got two new perturbations into real NonDex runs, and the next experiment measures how far that workflow can go without intervention. [Primitive-selection pilot](experiments/registry-generation/RESULTS.md#fileslist-primitive-selection) · [Evaluation plan](PROJECT_OVERVIEW.md#evaluation)

**11:30–12:00:** Transition buffer. **12:00–15:00:** Questions.

## Backup slides for questions

### Same directory, different return types

**On slide**

| | `java.io.File.list()` | `java.nio.file.Files.list(Path)` |
| --- | --- | --- |
| Call | Instance method on a `File` | Static method taking a `Path` |
| Result | Eager `String[]` of entry names, such as `"a.txt"` | Lazy `Stream<Path>` of entries resolved against the input, such as `dir/a.txt` |
| Lifecycle | All names are available at return | Opens the directory at call time. Reads entries on traversal. Close the stream to close the directory. |
| I/O errors | Returns `null` for I/O failure or a non-directory | `IOException` on open failure, `UncheckedIOException` on later directory access |
| Pinned stock NonDex | Selected array-return hook shuffles the array | Separate return path with no stock hook |

**Figure/layout.** Use the table across the upper two-thirds. Under it draw two paths. Upper row `File.list() → String[] → stock shuffle at return`. Lower row `Files.list(Path) → DirectoryStream → Stream<Path> → traversal + close`. Mark the last step with a separate teal annotation `Project extension wraps the returned stream`. There is no connector between the paths.

**Speaker notes.** Both APIs can list the same directory, and clients should allow their order to vary. In the pinned JDK, `File.list()` calls `normalizedList()` and returns an already materialized array. NonDex explicitly lists `java/io/File.list` in its class-and-method selector and inserts a call to the array shuffle immediately before the reference return. The shuffle keeps `null`, empty, and singleton results unchanged. The pinned `Files.list(Path)` implementation opens a provider-backed `DirectoryStream` and adapts its iterator to a stream with a close handler. The iterator has unspecified order, and this call path bypasses the legacy File hook. Shuffling all its entries before returning would eagerly consume the stream and alter behavior. The staged extension wraps the stream and applies the bounded first-pair swap to the validated default-filesystem sequential case. [Java 11 File.list contract](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/io/File.html#list()) · [Java 11 Files.list contract](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/nio/file/Files.html#list(java.nio.file.Path)) · [NonDex selector and return hook](NonDex/nondex-instrumentation/src/main/java/edu/illinois/nondex/instr/ClassVisitorShufflingAdder.java) · [Coverage audit](NonDex.wiki/SUPPORTED-APIS.md)

### A100 Call 1 wall time

**On slide**

| API | v13 single request | v16 batched, one slot | v16 batched, four slots |
| --- | ---: | ---: | ---: |
| Hashtable | 15.5 s | 22.0 s | 16.1 s |
| Files.list | 26.5 s | 32.7 s | 24.1 s |

The v16 comparison holds the batching strategy fixed. The v13 prompt did different work. All timings exclude model loading. [Full matrix and caveats](experiments/call1-batching/README.md#lonestar6-gpu-matrix-december-1-2026)

**Figure/layout.** Group three bars per API on one 0–40 second scale with values printed on the bars. Label v13 separately as `Different prompt and workload`. Keep the common caveats below the chart and the source link in the presenter notes.

### Reproduction and scope

**On slide**

- The Maven goal selects a staged entry with `-DnondexRegistry` and `-DnondexRegistryCandidates`. The isolated run also supplies an API-specific `-DnondexFilter`. Both comparisons use the pinned Temurin 11.0.33+10 toolchain. [Hashtable replay](experiments/registry-generation/README.md#replay-the-hashtable-demo) · [Files.list replay](experiments/registry-generation/README.md#replay-the-assisted-fileslist-subject-comparison)
- `Class.getDeclaredMethods()` and `java.io.File.list()` are stock reconstruction controls. The manual JDK patches were earlier witnesses. The two main demos used model-written payloads composed by the project's registry-enabled NonDex. [Experiment index](experiments/README.md)
- Files.list's successful generation branch reused seven upstream model requests and added one generation request. The two preceding assisted branches each used two generation requests. Use the intervention timeline to describe manual effort. Review time is unmeasured. [Assisted generation history](experiments/registry-generation/RESULTS.md#assisted-fileslist-generation-and-subject-comparison)

**Figure/layout.** Use three stacked blocks labeled `Run configuration`, `Earlier controls`, and `Assisted generation effort`. Put one bullet in each and render the Maven flags in monospace. Keep the links in presenter notes.
