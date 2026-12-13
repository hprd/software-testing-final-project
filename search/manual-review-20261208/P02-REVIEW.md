# P02 review receipts

Pinned YamlBeans revision `2ccfbd9d57d21e821fcfa118c5ac197d5faab8df`.

## Fixture calls and HashMap traversal

Reviewed ten selectors. P02.csv gives the exact inventory sites and dispositions.
BooleanTest sets both primitive and boxed defaults from false to true and compares
the deserialized bean by value. Its constructor and setters have fixed behavior.
The anonymous YamlWriterTest scalar serializer is instantiated and registered for
File, then read and written during a round trip. The applicable config Javadoc,
serializer registration and both dispatch loops were inspected. The round trip
checks File equality for the fixed path. Only the source review covers this
serializer fixture.

GenericTest creates two HashMaps and two ArrayLists. Its read check uses map
equality and list sequence equality. The write check at GenericTest.java:51
compares complete YAML text. The YamlWriter map branch emits each entry's key
and corresponding value in entry-set iteration order. The bean property path
uses a TreeSet and the sequence path preserves list order. NEVER suppresses
class-name tags through YamlWriter's explicit condition. It offers no map
ordering guarantee. The JDK 11 HashMap class Javadoc permits changes in
iteration order. The other three inventoried HashMap constructors populate
maps compared by equality or key lookup in YamlWriterTest.

A fresh Temurin 11.0.33+10 build compiled unchanged production sources plus
GenericTest and BooleanTest with Java 8 source and target flags. Plain baseline,
disabled shuffling and final plain recheck each pass 3/3. Stock FULL seeds
933178, 974622 and 1016066 filtered to HashMap iterator frames each select 16
shuffles across the process and fail only GenericTest.testWrite. Each failing
diff reverses at least the stringMap key order with the same key/value pairs.
This confirms the previously documented stock HashMap ordering dependency in
the focused suite. No new NonDex coverage was required. The count is one
distinct failing test in three of nine seeded test executions. Initial
instrumented launches had an invalid command argument and were corrected
before collecting these results.

[Fresh commands, logs, counts and digests](P02-maps/).
[Historical comparison](../../search/API-WORKFLOW-RUN.md).

## Campaign assessment follow-up

Reviewed the four rejected model assessments and the anchor proposal whose
execution had no registered route. The original model responses and validation
decisions remain in the campaign receipts. These dispositions apply to the
escalated sites and proposals.

| Selector or proposal | Resolution |
| --- | --- |
| `YamlConfig.ReadConfig.setConstructorParameters` | YamlReaderTest.testConstructorArgs supplies names x and y in the intended constructor-argument positions. YamlConfig selects the constructor using the type array. Beans and DeferredConstruction then bind each name to its slot and pass the positional values to that constructor. Swapping names would change the requested configuration. It does not establish a legal same-input variation. |
| `YamlWriter.getConfig` | The class-tag test mutates the configuration obtained from the writer and uses that same tag in the reader. The writer directly returns its active config and reads it later during serialization. The model's proposed detached copy has no supporting contract citation. The documentation gap does not justify an experiment. |
| `YamlWriter.write` | The failed model response omitted a valid alternate and cited a declaration instead of the delegated contract. The focused GenericTest receipt resolves the question. YamlWriter emits both fixed HashMap entries in traversal order, whose contract permits reordering. Controlled stock runs already reproduce the same test failure. |
| `YamlWriterTest.roundTrip` with null type | YamlReader.read(Class) explicitly documents null as the untyped read path and type inference handles it. Substituting a non-null type changes the input. No legal failure variation was established. |
| `YamlConfig.WriteConfig.setAutoAnchor` | The test creates and closes a writer in each round trip. With anchoring enabled it expects alias identity. With anchoring disabled it expects separate deserialized instances. These are explicit settings and the output buffer is flushed before switching. The proposed internal update reordering establishes no legal alternate at either site, so no NonDex route is warranted for this proposal. |

There are three distinct tests reproduced under stock NonDex in the current
review receipts. P02 contributes one of these, GenericTest.testWrite. The
failed model assessments and the unsupported proposal add zero tests to that
count. ReflectASM's previously documented GC-sensitive test has its own
HotSpot flag comparison.
