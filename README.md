# Software Testing Final Project

This project explores using LLMs to automate adding Java API perturbation support to **NonDex**, with **ChaosAPI** as future work. The intended workflow identifies API usage, analyzes documentation for specification-permitted variations, generates and validates perturbations, and runs existing tests with expanded tool coverage. The aim is to reduce manual effort and expose assumptions that can cause flaky tests.

The prototype has completed one unattended run from a selected API fixture through an active, validated NonDex extension and unchanged subject tests. [Run evidence](experiments/registry-generation/evidence/iso-countries-unattended-1/RESULTS.md). Project-wide API and test selection remains open.

- [Project overview](PROJECT_OVERVIEW.md) covers the research goal, pipeline design, and roadmap.
- [Current progress and handoff](HANDOFF.md#project-standing) records what the prototype has demonstrated and what remains.
- [Experiments](experiments/README.md) indexes the manual witnesses, reconstruction controls, and model-generated registry work.
- [Agent/README.md](Agent/README.md): commands for the research prototype.
- [TACC-SETUP.md](TACC-SETUP.md): running on a TACC GPU node, plus the current next steps.
- [NonDex API support](NonDex.wiki/SUPPORTED-APIS.md): audited coverage of the pinned tool.

## Evaluation data and logs

**For professor submission:** use the [submission guide](report/SUBMISSION-GUIDE.md), which maps every evaluation table to its raw evidence and explains both ZIPs.

Start at [REPORT-EVIDENCE.md](report/REPORT-EVIDENCE.md) for the report's claims, data files, and evaluation setup. The principal evaluation tables are in `report/data/` (CSV); the archived bundle is `report/evaluation-data-results.zip`. Raw subject test logs are under `Agent/results/stock-nondex-20261209/` and `Agent/results/stock-nondex-20261209-10seeds/`. Model and scheduler logs are under `search/jobs/` (large, local/ignored artifacts). Campaign receipts and per-run evidence are linked from [HANDOFF.md](HANDOFF.md) and the relevant experiment READMEs. Treat these as distinct: CSV summaries are derived data, receipts are campaign evidence, and `.log` files are raw operational output.

## Clone the project

Clone the repository with its submodules:

```bash
git clone --recurse-submodules https://github.com/hprd/software-testing-final-project.git
cd software-testing-final-project
```

This also downloads `ChaosAPI` and `local-llm/llama.cpp` at the commits recorded by this repository.
The project's modified NonDex (`NonDex/`, see [LOCAL-COPY.md](NonDex/LOCAL-COPY.md)) and the NonDex wiki copy (`NonDex.wiki/`) are tracked directly and included in a normal clone; neither needs a separate fork or wiki push.

If you already cloned the project and the submodule folders are empty, run
this from the project root:

```bash
git submodule update --init --recursive
```

## Tool locations

Paths inside the repository are relative to its root. External tools are expected in one folder,
`testing-tools/`, next to the checkout:

```text
<parent>/software-testing-final-project/      this repository
<parent>/testing-tools/
    source-context-comparison/jdk-11.0.33+10/  pinned Temurin JDK 11
    apache-maven-3.9.9/                         Maven
    maven-repository/                           offline Maven repository
    nondex-stock-f1f407c/                       pinned stock NonDex JARs (v1 companion only)
```

To use other locations, set `PROJECT_TOOLS` (the whole folder) or individual variables
(`PROJECT_JAVA_HOME`, `PROJECT_MAVEN`, `PROJECT_MAVEN_REPO`, `PROJECT_STOCK_NONDEX_JARS`,
`PROJECT_JAVA21_HOME`). `python3.11 Agent/project_paths.py` prints the resolved paths and whether
each exists. The local model's weights and build live under `local-llm/` (see its README).

## Pull project updates

From the project root:

```bash
git pull
git submodule update --init --recursive
```

The second command checks out each submodule at the commit recorded by the
updated parent repository. It does not automatically select the latest upstream
version.

## Keep the tested llama.cpp version

The project pins `local-llm/llama.cpp` to the tested commit
`972d2313bc0bf0a45f634f77d95c9fb03aeab12c`. A detached HEAD inside a submodule
is normal. Use the commands above to reproduce the recorded versions; avoid
`git submodule update --remote` or pulling inside the submodule unless you
intend to change its version.

To inspect the recorded submodule commits:

```bash
git submodule status --recursive
```

Model weights, compiled binaries, caches, logs, and local runtime settings are
ignored by Git and are not downloaded by cloning the project. See the
[local LLM setup instructions](local-llm/README.md) for model provenance,
build instructions, and usage.
