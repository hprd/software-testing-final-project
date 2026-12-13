# P18 stack-trace frame omission (slf4j log4j-over-slf4j Bug131, Bug139)

The model flagged `LogRecord.getSourceMethodName()` in two queue entries
(`P18-a6d8a36b3c`, `P18-9a798ddeb4`). As stated, those proposals do not hold.
slf4j-jdk14's `JDK14LoggerAdapter.fillCallerData` (lines 593–620 at commit
`52fcbbe`) sets the source class and method explicitly, which turns off the
JDK's own caller inference. So `getSourceMethodName()` returns the value that
was set, and the "approximate inference" clause does not apply.

The value that is set comes from `new Throwable().getStackTrace()`.
`Throwable.getStackTrace()` (Java SE 11) states: "Some virtual machines may,
under some circumstances, omit one or more stack frames from the stack trace.
In the extreme case, a virtual machine that has no stack trace information
concerning this throwable is permitted to return a zero-length array from this
method." HotSpot implements both cases with product flags:

- `-XX:-StackTraceInThrowable` returns no frames.
- `-XX:MaxJavaStackTraceDepth=N` omits frames beyond depth N.

Because a real, unmodified JVM produces these alternates, they are legal.

`run.sh` runs the unchanged tests, built at the pinned commit by the 10-seed
stock NonDex run, on Temurin 11.0.33+10 on a compute node.

| Configuration | Bug131 | Bug139 |
| --- | --- | --- |
| plain | pass | pass |
| `-XX:-StackTraceInThrowable` | **fail** (`expected:<testBug131> but was:<log>`) | **fail** |
| `MaxJavaStackTraceDepth` = 1–5 | **fail** | **fail** (e.g. `expected:<test> but was:<fillCallerData>`) |
| `MaxJavaStackTraceDepth` = 6, 8, 10, 12, 16 | pass | pass |
| plain recheck | pass | pass |
| stock NonDex, 10 seeds (`Agent/results/stock-nondex-20261209-10seeds/P18`) | pass | pass |

When frames are missing, `fillCallerData` finds no caller and JUL infers one
itself (`log`), or it picks a wrong frame (`log`, `fillCallerData`). Both tests
assert the exact caller method name, so they depend on a complete stack trace
in this call chain. Logs and hashes are in `runs/20261209T233736Z/`.

Limits:
- This is an environment-level variation that a JVM flag reproduces. It is
  not a NonDex extension: no registry entry or payload exists yet, and
  frame omission is not listed in `NonDex.wiki/SUPPORTED-APIS.md`.
- A seeded NonDex route would perturb the array returned by
  `Throwable.getStackTrace()` by dropping frames. It would need controls for
  the many other callers, such as JUnit and Surefire trace filtering.
- Legality rests on the quoted Javadoc and the HotSpot flags. The threshold
  (depth 6) is specific to this call chain and JDK build.
