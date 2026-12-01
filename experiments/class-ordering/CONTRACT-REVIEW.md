# Class ordering contract review

Reviewed November 30, 2026 by the Codex coding assistant. This is an explicitly
assisted development case, not independent human adjudication or successful
automatic contract discovery. The frozen [review receipt](evidence/helper-1/contract-review.json)
binds documentation, the [19 typed facts](evidence/helper-1/contract/result.json),
original source context and the historical provisional Call 2 by hash.

## Identity and evidence

The target is `java.lang.Class.getDeclaredMethods:()[Ljava/lang/reflect/Method;`
on Temurin 11.0.33+10. The source archive SHA-256 is
`ab658c99b66fe05565e69651fd3f176ee4a65c5879e9f6cb4bed215b492072c0`.
All ten reused implementation excerpts were compared with their exact line ranges
in that archive. The target Javadoc and source are in `java.base/java/lang/Class.java`:
the method body is at lines 2303–2310 and `copyMethods` at 3387–3394.
The review supplements the earlier [source review](evidence/run-1/source-review.json).

The Javadoc states: “The elements in the returned array are not sorted and are
not in any particular order.” This is an absence of an ordering guarantee, not
permission to violate other properties. The proposal is a permutation of the
complete successful result. A permutation preserves each element and its
multiplicity, so the proposed difference is consistent with the requirements
below within the selected scope.

## Requirements and conditions

| Source requirement | Review and implementation constraint | Controls |
| --- | --- | --- |
| Include all declared methods at every access level; exclude inherited methods. | Keep original retrieval/filtering; swap array slots only. | Four access levels, declaring classes and exact method names. |
| Preserve distinct methods with equal names/parameters and different return types. | No deduplication or rebuilding of Method objects. | Compiler-generated bridge and concrete return types. |
| Exclude `<clinit>`. | Original API stays responsible for retrieval; helper cannot add entries. Constructors remain excluded by the method-result contract. | Type with static initializer and constructor; exact returned contents. |
| Return an empty array when there are no declared methods. | Preserve empty results. | Empty class and interface. |
| Return an empty array for arrays, primitives and void. | Preserve empty results for all special types. | Object/primitive arrays, all primitive classes and void. |
| No particular ordering guaranteed. | Reversal is the only selected variation; empty/singleton arrays remain unchanged. | Exact sequence comparison, including odd/even lengths and duplicate references in direct helper controls. |
| With a security manager present, throw SecurityException when the caller loader differs and the accessDeclaredMembers permission check denies access. | Retain caller-sensitive invocation and the complete member-denial branch before the hook. | Denied call preserves exception and never reaches helper, in baseline and patched modes. |
| With a security manager present, throw SecurityException when the caller loader is neither the target loader nor its ancestor and package access is denied. | Retain this separate package-denial branch and its conditions before the hook. | Isolated-loader package denial, with no helper invocation, in both modes. |

The remaining facts retain supplied security-helper statements conditionally.
Their implementations and arguments are preserved rather than replaced by the
generated helper. The coverage report accounts for all 41 supplied passages;
coverage and matching quotations alone do not establish semantic completeness.

## Concrete alternative and implementation scope

For the same interface `orderfixture.Controls.Contract`, declaring `alpha()` and
`beta()`, the complete results `[alpha, beta]` and `[beta, alpha]` have the same
required members. Their order differs. The full runtime witness also checks a
four-method class. No freedom to change receiver, class loader or type identity
is inferred.

The reviewed interception retains the original method body and `@CallerSensitive`
metadata. It invokes the helper only immediately before the successful array
return, after `copyMethods` creates a fresh array and copied reflection objects.
The cached root array is not passed to the helper. The deterministic transformer
matches the exact descriptor and requires one target method and one return hook;
an incompatible bytecode layout is an error.

The generated helper must return the same array object, preserve its exact Method
references, reverse it only when `receiver.getName()` starts with `orderfixture.`
and its length is at least two, and update the specified single-threaded diagnostic
counters. Similar names such as `orderfixturex` must remain outside the guard.
These are experiment design constraints, not additional claims about the Java API.

Reject removing private methods, collapsing bridges, changing shared caches,
moving security checks, wrapping caller-sensitive invocation, introducing extra
reflection/IO, or treating denied calls as successful empty results. Compilation
or model approval cannot establish that such changes are legal.

## Decision and gaps

Proceed with a helper-only synthesis experiment under this assistant-reviewed
scope. Reuse the historical source context and Call 2 only as attributed evidence;
the 19-fact record is a fresh review, not a new model assessment. No Call 1 failure
is relabeled as a successful automatic classification.

Acceptance requires inspection of the actual generated source, successful direct
and instrumented controls, demonstrated changed order and an unpatched recheck.
The automatic loop stops at `checks_passed_requires_source_review`; the final
source review is recorded separately. Failed attempts and one possible repair
remain unchanged evidence. Controls are independently authored from generation,
but their author is also the coding assistant; they are not independently
human-validated oracles.

Documentation closure is bounded. Native internals, class redefinition,
concurrency, resource-exhaustion equivalence, all receiver/security configurations
and additional JDKs are outside this experiment. A passing result establishes a
scoped standalone reconstruction, not general contract reasoning reliability,
new NonDex coverage, completed integration or a newly discovered subject bug.

## Transformation-only handoff

The later [transformation review receipt](evidence/transformation-1/contract-review.json)
retains the same API proposal, 19 facts and contract limitations, and changes code
ownership: the deterministic adapter owns the exact guard and counters, while
only `ClassOrderingTransformation.perturb(Method[])` is generated. The adapter and
instrumentation/control tools are pinned by hash. Generated code receives an array
without receiver context and must only reverse its sequence in place. Direct
transformation tests cover empty/singleton cases even though the adapter bypasses
them. No new Call 1/2, independent human review or broader API scope is implied.

### Paired order oracle correction

The first transformation trial exposed an invalid assumption in the old harness:
it compared a fresh JVM's incidental method order with a prior JVM's order.
The no-order guarantee prohibits treating that comparison as a validity oracle.
The corrected [paired review](evidence/transformation-1/paired-contract-review.json)
freezes an adapter enable switch and paired controls. One JVM executes the same
`Controls.order` consumer with the adapter disabled, enabled, then disabled again.
Only the middle invocation must expose the deliberate order dependency. Separate
unpatched and patched JVMs still verify guaranteed contents and security denials.
The original generated transformation is replayed unchanged; the original
inconclusive run is preserved rather than relabeled successful.
