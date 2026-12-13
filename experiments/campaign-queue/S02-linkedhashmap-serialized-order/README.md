# S02 gson: LinkedHashMap serialized entry order

Lead from the December 10 manual review of S02 escalations (receipts
`9d75f15f129d4864a2f5` `ObjectInputStream.readObject()` and `97813d83671668b66c6f`
`Map.keySet()`, both in `JavaSerializationTest.testMapIsSerializable`).

## Caller and contract

- `gson.fromJson("{\"b\":1,\"c\":2,\"a\":3}", Map<String,Integer>)` returns gson's
  `LinkedTreeMap`. Its `writeReplace()` (`LinkedTreeMap.java:671-672`) serializes it as
  `new LinkedHashMap<>(this)`, so the test's round trip yields a JDK `LinkedHashMap`.
- `LinkedHashMap` has no serialized form of its own; it inherits `HashMap.writeObject`,
  whose `@serialData` reads: "The key-value mappings are emitted in no particular order."
  `readObject` re-inserts the mappings in stream order, which becomes the copy's
  insertion (iteration) order. JDK 11 happens to emit them in linked order
  (`LinkedHashMap.internalWriteEntries`, lines 330-335).
- The test asserts `serialized.keySet()` is exactly `b, c, a` in order
  (`JavaSerializationTest.java:47`). The map-equality check on line 45 tolerates any order.

## Variation and result

`patch/LinkedHashMap.java` is the JDK 11.0.33 source with `internalWriteEntries` walking
`tail → before` (reverse linked order). Nothing else changes. `run.sh` compiles it with
`--patch-module java.base` and runs the unchanged test class built by the 10-seed stock
NonDex run, on Temurin 11.0.33+10 (v330-014, run `runs/20261210T033854Z/`).

| Configuration | Result |
| --- | --- |
| plain | OK (3 tests) |
| patched serialized order | 1 failure: `testMapIsSerializable`, "contents match, but order was wrong; expected [b, c, a] but was [a, c, b]" at line 47 |
| plain recheck | OK (3 tests) |

Stock NonDex (10 seeds) did not flag this test; NonDex has no hook on HashMap or
LinkedHashMap serialization (`NonDex.wiki/SUPPORTED-APIS.md`).

## Limits

- Standalone JDK patch, not a NonDex integration; not listed in SUPPORTED-APIS.md.
- Legality rests on the inherited `@serialData` "no particular order" clause. A reader
  could argue LinkedHashMap's insertion-order class contract implies order survives
  serialization; the LinkedHashMap documentation does not say so, and its serialized form is
  the HashMap one. Report this as the soft spot.
- Reversal is one legal order among many; any non-linked order fails the same assertion.
