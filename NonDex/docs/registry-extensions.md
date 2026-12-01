# External extension registry

This project copy of NonDex (`2.2.5-registry-SNAPSHOT`; see [../LOCAL-COPY.md](../LOCAL-COPY.md)) lets NonDex
perturb additional JDK methods described in an **external registry file**,
without adding those APIs to NonDex's source. NonDex contains only the generic
mechanism; each API's alternate behavior is a precompiled payload referenced by
the registry.

## Usage

```sh
mvn edu.illinois:nondex-maven-plugin:2.2.5-registry-SNAPSHOT:nondex \
  -DnondexRegistry=/path/to/REGISTRY.json \
  -DnondexRegistryCandidates=entry-id-1,entry-id-2
```

- `nondexRegistry`: a `nondex-registry-1` JSON file. Without it, the plugin
  behaves exactly like stock NonDex.
- `nondexRegistryCandidates`: ids of `"enabled": false` entries to stage for
  this run. Entries with `"enabled": true` are always composed.

All other options (`nondexSeed`, `nondexMode`, `nondexFilter`, `nondexStart`/`End`,
`nondexRuns`, debug goals) apply to registry choices the same way they apply to
built-in perturbations. To isolate a registry entry from stock perturbations,
set `nondexFilter` to its API frame, for example
`-DnondexFilter=java.base/java.util.Hashtable.keys.*`.

## What happens

1. The plugin builds stock `.nondex/nondex-instr.jar` as usual (unchanged, including its MD5 cache).
2. `RegistryComposer` validates the selected entries and writes a separate
   content-addressed `.nondex/registry/<digest>/nondex-instr.jar` plus `manifest.json`.
   The digest covers the composer version, registry bytes, stock entries,
   target class bytes and payload JARs; identical inputs reuse the same output.
3. The test JVM patches `java.base` with the composed JAR instead of the stock one.
4. At each successful return of a target method, `ExtensionRuntime.apply` checks the
   entry's guard. If eligible, it makes a seeded original/alternate choice through the
   public `ControlNondeterminism.shuffle` on a fresh two-element marker array, so the
   seed, mode, filter, range and exploration counters are NonDex's own. Otherwise it
   returns the original result, or calls the replaced stock shuffle.
5. Per-extension counters are appended to `<nondexDir>/<executionId>/extensions`.

## Entry format

```json
{
  "id": "hashtable-keys-reversal-v1",
  "enabled": false,
  "target": {"module": "java.base", "owner": "java/util/Hashtable", "name": "keys",
             "descriptor": "()Ljava/util/Enumeration;", "invocation": "instance"},
  "hook": {"template": "successful_reference_return_v1", "expected_return_hooks": 1},
  "guard": {"context_exact_class": "java.util.Hashtable", "context_minimum_size": 2},
  "behavior": {"owner": "java/util/HashtableKeysOrder", "name": "perturb",
               "descriptor": "(Ljava/util/Enumeration;)Ljava/util/Enumeration;",
               "artifact": {"path": "payloads/hashtable-keys-reversal-v1.jar", "sha256": "..."}},
  "choice": {"adapter": "nondex_two_marker_v1"},
  "stock_conflict": {"policy": "add_uncovered"}
}
```

Unknown fields (such as evidence or review records) are ignored by NonDex.
Paths are resolved against the registry file's directory.

| Field | Accepted values |
| --- | --- |
| `target` | `java.base` owner, exact name and JVM descriptor; `instance` or `static`. Must return a reference or a one-dimensional reference array. |
| `hook.template` | `successful_reference_return_v1`: transform the result before each `areturn`. `expected_return_hooks` must equal the number of returns. |
| `guard` | Any of `receiver_name_prefix` (Class receivers; must end with `.`), `minimum_result_length` (array results), `context_exact_class`, `context_minimum_size` (Map/Collection context), `context_default_filesystem` (Path context). The context is the receiver, or the first reference argument of a static method. Unknown keys are rejected. |
| `behavior` | A `public static` method with descriptor `(R)R`, where `R` is the target's return type, in a payload JAR whose SHA-256 must match. Payload classes may not collide with JDK, stock or NonDex classes. |
| `stock_conflict.policy` | `add_uncovered`: the target method must contain no NonDex call. `replace_exact_stock_hook`: the method must contain exactly the stock `shuffle(Object[])`/`checkcast`/`areturn` pattern, which is replaced; disabled or out-of-guard calls then run the stock shuffle. |
| `compatibility.modules_sha256` | Optional. If present, must equal the SHA-256 of the build JDK's `lib/modules`. |

At most one entry per exact method. Composition fails, and no output is used, on any
mismatch: a wrong descriptor or overload, a different return count, a hash
mismatch, an unknown guard, implicit overlap with stock instrumentation, or
changes to unrelated methods.

## Outside Maven

```sh
java -cp nondex-instrumentation.jar:nondex-common.jar \
  edu.illinois.nondex.instr.registry.ComposeMain REGISTRY.json stock-nondex-instr.jar out/ [candidates]
```

## Limits

- Java 9+ (`jrt:` runtime images) and `java.base` targets only; the Gradle plugin is not wired.
- The choice is binary (original or the payload's alternate), not a full permutation.
- Payload correctness and contract legality are the registry owner's responsibility;
  NonDex verifies identity, shape and wiring only.
