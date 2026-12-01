# Local NonDex copy

This directory is tracked directly in `hprd/software-testing-final-project`. It is not a Git submodule or a published fork, and changes to it are stored and shared through the main project.

## Provenance

- Upstream: [`TestingResearchIllinois/NonDex`](https://github.com/TestingResearchIllinois/NonDex) at commit [`f1f407ce3e026f597567e7d96ee08cb08875690f`](https://github.com/TestingResearchIllinois/NonDex/tree/f1f407ce3e026f597567e7d96ee08cb08875690f) (`2.2.5-SNAPSHOT`). The stock coverage audit in [../NonDex.wiki/SUPPORTED-APIS.md](../NonDex.wiki/SUPPORTED-APIS.md) describes this revision.
- Project changes, made while NonDex was still a submodule, on its local branch `registry-extensions`:
  - `c9bcd54`: generic external extension registry support (`nondex-common` runtime, `nondex-instrumentation` composer, Maven plugin options) and version `2.2.5-registry-SNAPSHOT`.
  - `1c5f015`: documentation ([docs/registry-extensions.md](docs/registry-extensions.md) and the README note).
- The conversion to a plain directory (November 30, 2026) preserved all 233 tracked files of `1c5f015`, blob for blob, including the two JARs upstream tracks despite its `*.jar` ignore rule. The local branch history remains under the main repository's `.git/modules/NonDex` in the original workspace; a fresh clone does not need it.

Evidence recorded before the conversion names these revisions (`c9bcd54`, `1c5f015`). The tree at `1c5f015` is the content imported here.

## Rules for changes

- Keep NonDex changes **generic**: registry loading, composition, runtime dispatch and launch wiring. Do not add per-API selectors or alternate behaviors to NonDex's source; they belong in [../Agent/contracts/extensions/REGISTRY.json](../Agent/contracts/extensions/REGISTRY.json) and its payloads.
- Keep the fork version distinct from upstream (`2.2.5-registry-SNAPSHOT`), so installing it does not overwrite stock artifacts in a shared Maven repository.
- Preserve upstream file names and the MIT [LICENSE](LICENSE). New project-written NonDex source files carry the same header (checkstyle enforces it).
- Without `-DnondexRegistry`, the stock instrumentation output must stay byte-identical to upstream. Recheck with the [coverage verifier](../NonDex.wiki/verification/README.md) after changing `nondex-common` or `nondex-instrumentation`.

To compare against upstream, fetch upstream into a scratch clone and diff its `f1f407c` tree against this directory.
