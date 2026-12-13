# Repository orientation

## Read first

- `README.md`: brief project introduction and checkout/setup entry points.
- `PROJECT_OVERVIEW.md`: project ideas, terminology, intended end-to-end workflow, design considerations, evaluation, and general ordered to-do list. Keep this focused on intended work rather than current experiment results.
- `HANDOFF.md`: current status, completed work, evidence, next work, limitations, directory guide, and reproduction. This is the source of truth for progress; check its date and live Git status.
- `Agent/README.md` and `Agent/WORKFLOW.md`: prototype commands and implementation boundaries.
- `TACC-SETUP.md`: running on TACC GPU nodes, the tool-path layout (`Agent/project_paths.py`), and the current ordered next steps.
- [NonDex.wiki/SUPPORTED-APIS.md](NonDex.wiki/SUPPORTED-APIS.md): authoritative documentation and ground truth for what the pinned NonDex can perturb, including method/path coverage, runtime scope, bypasses, and limitations. Read it before making coverage claims or selecting uncovered APIs.

## Project and evidence boundaries

The objective is LLM-assisted automation of new API perturbation support in NonDex; ChaosAPI is future work. The Hashtable and Files.list experiments are explicitly scoped standalone JDK patches. They do not consume proposals from the `Agent/` LLM pipeline and are not completed NonDex integrations. Distinguish intended functionality, implemented code, recorded historical results, and newly verified results. Current experiment status and evidence are in `HANDOFF.md` and the respective experiment READMEs.

`ChaosAPI/` and `local-llm/llama.cpp/` are separate Git submodules. `NonDex/` and `NonDex.wiki/` are project-maintained copies tracked directly in the main repository; commit their changes with the main project and do not publish them upstream. `NonDex/LOCAL-COPY.md` records NonDex's upstream base and project changes. Inspect current status before editing and preserve existing user changes. `NonDex/` is the project's modified NonDex (upstream `f1f407c` plus generic registry support). Changes there must stay generic (registry loading, composition, runtime dispatch, launch wiring). Never add per-API selectors or alternate behaviors to NonDex's source; those belong in `Agent/contracts/extensions/REGISTRY.json` and its payloads. Reference NonDex coverage through [NonDex.wiki/SUPPORTED-APIS.md](NonDex.wiki/SUPPORTED-APIS.md); supporting runtime evidence lives under `NonDex.wiki/verification/`.

Manual fixtures and their stock NonDex comparison runs live under `experiments/manual-perturbations/`. Live classification pilots using the existing `Agent/` infrastructure live under `experiments/classifying-nondeterministic-specification/`. Start with `experiments/README.md`. When reorganizing experiments, update executable fixture paths and documentation links while preserving historical raw evidence and its hashes.

## API review campaign

Use the local LLM pipeline to screen the pinned project/API inventory. Provide
the applicable versioned documentation and bounded caller context, including
the exact call sites and relevant assertions or downstream uses. The screening
step must identify a specific caller assumption, name the behavior the caller
needs to be guaranteed, and cite the source location that shows that dependency.

Deep implementation tracing for a selector requires a source-anchored assumption
from the local model. Once this gate passes, the pipeline traces the relevant
implementation, checks whether the contract permits a behavior that can break
the assumption, and exercises a justified variation with the appropriate controls.
A documentation-only candidate, missing contract text, or a vague claim of
nondeterminism does not clear the gate.

The coding assistant handles individual selectors only when the local pipeline
explicitly requests manual review. An escalation records the selector, evidence
already gathered, and the specific question or blocker. Resolve that question
within the stated scope and return the decision to the pipeline. An unresolved
case without an identified assumption can be reviewed for its stated evidence
gap without opening a deep implementation trace. The assistant may maintain
and operate the pipeline and checklists. If a pipeline stage is missing or
offline, preserve the pending rows and address the tooling gap.

Keep model screening coverage, manual review dispositions, and verified test
outcomes distinct in the checklist. Preserve existing receipts and use stock
NonDex controls to distinguish existing tool coverage from additional detection.

## Documentation upkeep

Maintain `NonDex.wiki/SUPPORTED-APIS.md` as the single authoritative coverage document. When investigation reveals additional existing API or execution-path support, or a new API is integrated into NonDex and verified, update that document with the exact method/path, tool revision, JDK scope, evidence, and limitations. Also correct newly discovered bypasses or invalid perturbations there. Verify findings against the active instrumentation and relevant runtime paths; a passing subject test alone does not establish coverage. Standalone experiment patches and model proposals do not count as NonDex support. Other project documents should link to this document instead of creating parallel coverage lists.

Update `HANDOFF.md` after meaningful implementation work or experiments: what changed, validation/evidence, limitations, and the next concrete step. Change `PROJECT_OVERVIEW.md` when the design or general roadmap changes. Keep the README brief and avoid duplicating detailed status there.

Use UPPERCASE basenames for project-owned Markdown documentation, with the usual `.md` extension. Preserve upstream filenames in third-party checkouts and source filenames for published literature. The local wiki pages maintained by this project also use uppercase names. When renaming documentation, update relative links and textual path references.

The earlier proposal and milestone plan have been consolidated into the overview and handoff; do not recreate parallel project plans. Historical search prompts and checkpoint documents are context, not a replacement for the user's current task. Ignored results, subject clones, model weights, and build outputs may be absent in a new checkout; report missing evidence rather than treating a recorded run as newly reproduced.
