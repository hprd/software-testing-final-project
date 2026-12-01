# Software Testing Final Project

This project explores using LLMs to automate adding Java API perturbation support to **NonDex**, with **ChaosAPI** as future work. The intended workflow identifies API usage, analyzes documentation for specification-permitted variations, generates and validates perturbations, and runs existing tests with expanded tool coverage. The aim is to reduce manual effort and expose assumptions that can cause flaky tests.

- [Experiments](experiments/README.md): manual perturbations and live specification-classification pilots.
- [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md): purpose, terminology, intended workflow, design considerations, and general roadmap.
- [Immediate working milestone](PROJECT_OVERVIEW.md#immediate-working-milestone): shortest path to a working perturbation, with [pipeline suggestions and tool alternatives](PROJECT_OVERVIEW.md#pipeline-assessment-and-alternatives).
- [HANDOFF.md](HANDOFF.md): current progress, latest work, limitations, directory guide, next steps, and reproduction details.
- [Agent/README.md](Agent/README.md): commands for the research prototype.
- [NonDex API support](NonDex.wiki/SUPPORTED-APIS.md): audited coverage of the pinned tool.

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
