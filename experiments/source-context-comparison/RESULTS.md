# Source-context extraction results

Recorded November 29, 2026 (America/Chicago). Both probes ran on **Temurin 11.0.33+10**, using the source archive whose hash exactly matches the earlier classification pilot. This is an extraction experiment with a manually selected source scope and custom traversal, not an evaluation of LLM classification or a complete context-retrieval system.

## Observed outputs

| Measurement | JavaParser 3.28.2 + SymbolSolver | Spoon 10.4.2, strict mode |
| --- | --- | --- |
| Source parsing/model diagnostics in final configuration | No parse problems | Zero compiler diagnostics |
| `Hashtable.keys()` traversal | 3 source declarations | Same 3 source declarations |
| Hashtable call expressions inspected | 3: 2 with source bodies, 1 binary declaration | 4: 2 with source bodies, 2 declaration-only |
| `findFirst()` traversal | 10 source declarations | Same 10 source declarations |
| Stream call expressions inspected | 24: 14 with source bodies, 4 source declarations without bodies, 6 binary declarations | Same counts |
| Supplementary source lookups | 12 queries, 15 matching declarations | Same counts |
| Raw method/class Javadoc and source positions | Extracted | Extracted |

Counts include repeated call expressions and abstract declarations; they are not distinct runtime targets or completeness scores. Spoon also models an implicit `super()` call in the Enumerator constructor; the JavaParser adapter only visits explicit method calls and object creations. This explains its extra declaration-only call, rather than additional relevant implementation coverage. See [summary.json](evidence/summary.json) and the raw outputs for details.

### Hashtable

Both extracted this chain:

```text
Hashtable.keys()
  -> Hashtable.getEnumeration(KEYS)
      -> Collections.emptyEnumeration()   [binary declaration; source outside selected files]
      -> new Hashtable.Enumerator(type, false)
```

Both resolved the `KEYS` constant, the `count` field, and the constructor assignments to `type` and `iterator`. Both retrieved the method documentation and Hashtable class documentation, including its non-fail-fast enumeration statement.

The depth-two traversal does **not** retrieve `Enumerator.hasMoreElements()` or `nextElement()` automatically. These are called later by the consumer of the returned object, rather than directly by `keys()`. Explicit supplementary lookups retrieved both implementations in both tools. Their source shows the table/index/entry traversal relevant to reordering. A real context collector must also expand relevant object fields and their initializers; the constructor alone does not describe traversal behavior.

### Stream

Both extracted `ReferencePipeline.findFirst()`, `AbstractPipeline.evaluate(...)`, `FindOps.makeRef(...)`, and additional declarations reached through `evaluate`. Both retrieved the source of the `OP_FIND_FIRST` and `OP_FIND_ANY` fields. On this JDK those field initializers instantiate the concrete `FindOp`; they are crucial context beyond the tiny factory method.

However, ordinary static call resolution from `evaluate` reaches `TerminalOp.evaluateParallel` / `evaluateSequential`, not automatically the concrete `FindOps.FindOp` overrides. The default interface parallel implementation is not the actual concrete implementation used here. The simple traversal also records field initialization as text without recursively traversing its constructor or method references. Resolving a source declaration is therefore insufficient to establish the runtime execution path.

Explicit supplementary lookups retrieved the concrete parallel implementation in both tools, including:

```java
boolean mustFindFirst = StreamOpFlag.ORDERED.isKnown(helper.getStreamAndOpFlags());
return new FindTask<>(this, mustFindFirst, helper, spliterator).invoke();
```

The supplemental lookups also extracted `unordered()`, concrete sequential evaluation, the sink's `accept` and cancellation methods, task leaf/combination behavior, `isOrdered()`, and `isKnown(int)`. Both extracted the original `Stream.findFirst()` Javadoc stating the no-encounter-order freedom. This demonstrates extraction once the relevant declarations are requested; it does not demonstrate automatic selection of that complete set. Full contract closure and full ordering-flag provenance were not established.

## Setup and interpretation

Spoon initially rejected standalone `java.*` source files because they conflicted with the runtime's `java.base` module. Its permissive mode produced a model, but recorded 686 compiler errors in that initial setup. That output should not be treated as checked resolution. Adding the original module descriptor reduced the problem to missing packages outside the selected scope; a generated minimal `java.base` descriptor resolved it, and the final strict run has zero diagnostics. No API source was edited. This is a module-model configuration issue, not evidence that Spoon cannot analyze JDK implementations. Saved setup failures remain separate from final results.

JavaParser did not require the module descriptor to parse these files, but a successful parse is a weaker check than full compilation. Symbol resolution was tested separately on the recorded references. JavaParser's basic field probe tries resolving every name expression, including type qualifiers such as `FindOps` and `Collections`, as a value. Those failed attempts remain in the output; they do not mean the actual method calls failed. Spoon's typed field-access nodes avoided that particular adapter issue. Neither tool had an unresolved method/constructor call in the final inspected traversals; binary-only declarations still lack source bodies.

The versions and source scope are fixed development choices. There was no whole-JDK analysis, exhaustive dispatch analysis, held-out evaluation, or reliable performance benchmark. Single-process elapsed times in the raw JSON include different setup work and should not determine the choice.

## Recommendation

Both libraries are viable extraction foundations. For a small collector focused on method bodies, Javadoc, field references, and explicit delegates, **JavaParser is a reasonable first prototype choice**: its source-first resolver worked directly with this partial JDK scope. That is a judgment based on setup and the narrow outputs, not a demonstrated general accuracy advantage.

Spoon offers a useful typed source model and worked equally well on the inspected targets once its module context was configured. Prefer it if its richer model or subsequent transformations simplify implementation; retain the successful module configuration and inspect diagnostics.

The next collector work is common to either choice: include relevant field initializers, resolve concrete implementations conservatively, include behavior of returned objects and callbacks, expand applicable documentation, and impose budgets while recording omissions. These experiments support reusing parsing/resolution infrastructure. They do not remove the need for those selection policies or establish that a proposed perturbation is legal.

See [EXCERPTS.md](evidence/EXCERPTS.md) for actual extracted code and [README.md](README.md) for scope and reproduction.
