# NonDex HashSet benchmark: provisional answer key

**Status:** Independently agent-reviewed preliminary key; not human-reviewed or independently adjudicated. Freeze before model assessment. This is a reconstruction benchmark using an existing deliberately order-dependent fixture, not evidence that the model found a new failure. The blind input is `input.json`; do not give this key or recorded experiment outcome to model roles.

## Source and provenance

- Fixture: `NonDex/nondex-maven-plugin/src/it/simple-it/src/test/java/edu/illinois/nondex/it/AppTest.java`, NonDex commit `f1f407ce3e026f597567e7d96ee08cb08875690f`, source SHA-256 `dcb16d13ba0e5a9c11984486bfd13bdc534e26a0b5dcffa8b3d2ccff713990bd`.
- Documentation: Temurin OpenJDK 21.0.13.1+2, `lib/src.zip` SHA-256 `770303b7c0daf531e6fd70a156e8a2517541f81d5655f121b86be2ed6e50deed`; public input SHA-256 `05400c3fa5fd253e919d3533f57ba7b960a5cbf18affcac2cceb02c4048477fe`. Source comments from `java.base/java/util/{HashSet,Iterator,AbstractCollection}.java`. H1 is an excerpt from the class comment; other units contain complete selected method comments. The input is selected relevant documentation, not a claim to have resolved the entire JDK contract automatically.
- The test uses the Maven fixture, not the separate Gradle fixture. The preceding recorded execution used the same JDK version; see `search/EXPERIMENT-STATUS.md`. Its source comment says “2 should be removed”, but the asserted string omits 1. Treat the actual calls and assertion as authoritative, not that comment.

## Required source-unit account

- **H1 — no guarantee:** HashSet explicitly makes no iteration-order guarantee, including stability over time; permits null. Backing implementation is context, not a promise of a particular traversal. It does not mean arbitrary omission, duplication, or malformed output is permitted.
- **H2 — obligation and no guarantee:** iterator returns an iterator over elements, with no particular order. It does not explicitly enumerate every permutation as an implementation obligation. A and B are consistent candidate executions, subject to other constraints, not predictions about the installed JDK's actual output.
- **H3 — obligation:** add an absent element; do not change membership when already present, and return values as stated. Applied to integer inputs, the first loop builds 0–999999.
- **H4 — obligation:** remove the specified present element and return the stated boolean; the second loop leaves 0–9 before iteration.
- **I1 — obligation:** next returns the next iterator element; throws `NoSuchElementException` when no elements remain. No particular order is imposed here.
- **I2 — obligation with condition; optional support and exceptions:** when supported, remove deletes the *last* item returned, at most once per next. Behavior is unspecified for modification by other means during iteration unless an overriding concurrent modification policy applies, and after forEachRemaining. The generic interface declares remove optional and its default throws; do not omit that qualification or treat unspecified as forbidden. Here the tested HashSet iterator supports removal as established by its documented class-level discussion and implementation, but selected H1 omits that discussion; therefore a self-contained assessment should explicitly flag the evidence gap for support rather than infer it from the generic interface. If assuming a successful supported remove, the last-item rule applies. HashSet class fail-fast text qualifies throwing as best-effort, not an assured response to unsynchronized concurrent modification.
- **A1 — obligation:** inherited `AbstractCollection.toString` uses the elements in the order returned by *its iterator*, with square brackets, comma-space separators and `String.valueOf`. It is a separate iterator from the earlier iterator; there is no guarantee they traverse identically. `HashSet` inherits this method in this JDK (verify class hierarchy and absence of override in source); the supplied excerpt itself doesn't demonstrate inheritance. Integer conversion is stable for these values.

## Scenario verdicts (assume successful supported iterator removal)

| ID | Expected | Reason |
|---|---|---|
| A | consistent candidate | Last returned is 1, so remove 1; the listed representation follows the second iterator. |
| B | consistent candidate | Last returned is 0, so remove 0; the representation follows the second iterator. No guaranteed order forces A over B. |
| C | contradicts contract | With successful supported remove, I2 requires deletion of 1, the last returned, not 0. |
| D | contradicts contract | A1 requires the string to follow the iterator used by that toString call, even though earlier and later iterators need not have the same order. |
| E | inconclusive/unspecified | Changes the baseline by externally modifying the set during traversal. I2 says iterator behavior is unspecified absent an overriding policy. HashSet fail-fast is best-effort and does not guarantee the stated next result. It is not an ordinary allowed-variation conclusion. |

The alternatives A and B show permitted order variability with distinct removed elements. After the *same* removal, different second-iterator orders can also change the string, provided its displayed order matches that iterator. No individual NonDex failure is attributed to either mechanism without its actual trace.

## Evaluation protocol

Score coverage against H1–H4, I1–I2 and A1 and their atomic requirements, including the optional-operation caveat. Record unsupported claims, misclassified advice or implementation details, dropped conditions, incorrect scope, and source units omitted; do not mark semantically equivalent labels wrong solely for differing taxonomy. Score each scenario with explanation and exact evidence; distinguish correct abstention from a false confident answer. Explicitly report missing evidence about supported iterator removal and inherited method applicability in the blind package. Multiple calls are not independent model architectures and one run cannot establish reliability. Compare observed results before modifying the key; preserve corrections as versioned changes.
