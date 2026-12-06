# Documentation-first context preparation

The standalone commands below implement the first two analysis stages of the [extension design](../PROJECT_OVERVIEW.md#extension-pipeline-specification). They are separate from the legacy `pipeline.py` coordinator. They do not generate perturbations or install support in NonDex.

The sequence is:

1. Compile the explicit input and inventory/group its API calls with javac.
2. Filter existing support, unless reconstruction mode disables that filter.
3. Collect **documentation only** for each selected API.
4. Make a documentation-only classification request.
5. For a structurally valid candidate, gather implementation context separately.
6. Make an implementation-assessment request containing original documentation, the classification and actual source excerpts.

Each command requires a new output directory. Errors preserve available logs and responses. A completed preparation or matching quotation is not contract verification.

## Prepare documentation

From the project root, adjust paths for your machine:

```sh
python3.11 Agent/prepare_context.py \
  --source Agent/tests/context-fixture/DeclaredMethodsFixture.java \
  --java-home /path/to/jdk-11.0.33+10 \
  --maven /path/to/maven/bin/mvn \
  --maven-repo /path/to/maven-repository \
  --offline \
  --stage documentation \
  --cache-dir Agent/build/context-cache \
  --output Agent/results/docs-first/new-preparation \
  --select 'java.lang.Class.getDeclaredMethods()' \
  --no-check-existing-support \
  --main-class DeclaredMethodsFixture
```

`documentation` is the default stage. The tested JDK is expected at `../testing-tools/source-context-comparison/jdk-11.0.33+10`, relative to the repository root (override with `PROJECT_TOOLS` or `PROJECT_JAVA_HOME`; see `Agent/project_paths.py`). The command requires Python 3.11 and Java 11. `--offline` requires the JavaParser 3.28.2/Gson dependencies to be populated in the selected Maven repository. Build with Maven against `Agent/context-extractor/pom.xml` using `compile dependency:build-classpath -Dmdep.outputFile=target/classpath.txt`.

`--check-existing-support` defaults **on**. Reconstruction uses `--no-check-existing-support`; compiler inventory still runs. The initial matcher skips only recorded, directly instrumented, zero-argument `java.lang.Class` array methods on the exact audited JDK/source scope after checking the NonDex revision, source hashes and probe evidence. It reads [wiki verification evidence](../NonDex.wiki/SUPPORTED-APIS.md). Other methods, paths, dimensions and mismatched runtimes remain `coverage_unknown`. General coverage matching and reuse of validated extensions remain future work.

### Inputs and evidence

- Repeat `--source` for explicit Java files. `--source-root` supplies roots for dependency resolution without adding every file to the inventory. Input parents are the default; specify package roots for packaged projects.
- `--classpath-file` supplies the actual platform-separated subject classpath. The Maven repository builds the extractor; it does not supply arbitrary subject dependencies.
- The selected JDK's `lib/src.zip` supplies source. `--source-archive` adds matching dependency source JARs/ZIPs. Automatic source discovery/download is not implemented.
- `--select` matches the exact compiler-derived `owner.method(erasedParameterTypes)`. Unselected calls remain inventoried. Repeated calls share a contract group; call expressions/counts stay outside the default model prompt.
- `--main-class` runs an unperturbed baseline. Without it, validation covers compilation only. Compilation or attribution failure stops preparation.

Outputs include `calls.jsonl`, `groups.json`, `bundles/<api-id>.json`, backend requests, logs and `manifest.json`. Excerpts contain actual raw text, source origin/range, hashes and selection reasons. `preparation_complete` means orchestration finished. It does not establish sufficient context.

### Documentation selection

`ApiDocumentation.java` resolves the exact method, prioritizes its raw comment and declaring-type comment, and collects matching ancestor contracts with generic parameter substitution. It preserves original `inheritDoc` passages instead of fabricating a merged quotation. Inline method links are resolved conservatively; missing and ambiguous references remain explicit. Navigation (`@see`) and type-wide links are recorded without recursively crawling all of them.

The initial policy includes local `package-info.java` sections for selected HTML anchors, plus an explicit stream terminology rule for the Ordering section when a stream method mentions encounter order. Returned interface contracts are considered; at most eight declared interface methods are included automatically. Since relevance policy v2 (December 1, 2026), links found *inside* the returned type's documentation (its type comment and member comments) are recorded with the reason "Link inside returned-type documentation" but not expanded. Links in the target method's own or inherited contract are still followed. On the Hashtable.keys() and Files.list(Path) fixtures this removed out-of-scope members such as `JarFile.entries()`, `Iterator.remove()`, `Collection.stream()` and the primitive streams, reducing model passages from 56 to 34 and from 87 to 44. These are initial relevance rules, not a general doclet or proven complete contract closure. External specifications, unsupported links, larger protocols and budgets remain visible in reference/selection records or gaps.

Documentation bundles contain `implementation: []`. JavaParser necessarily parses source files to locate comments; this stage does not traverse implementation dependencies or put method bodies in Call 1. Native implementation gaps arise later, during source expansion.

### Four-category passage selection

After JavaParser extraction, `documentation_selection.py` selects source-backed passages for Call 1. Every selected passage has one category: `target_contract`, `inherited_requirements`, `needed_definitions` or `related_constraints`. The compact model input exposes that category as its role.

Target/inherited method contracts and selected anchored definitions remain whole, including conditions and exception clauses. Larger type comments are split on line-aligned paragraphs, headings and block tags, without splitting inside lists, tables or preformatted blocks. Type-level author, release/version and navigation tags are excluded; target-method tags are retained. Possible constraint blocks are retained with their qualifiers. Unclassified type prose is also retained with an explicit uncertain-applicability reason; keywords do not establish semantic applicability. This first selector is deliberately conservative and may retain background text.

The full extracted candidates remain in `documentation_candidates`, and local selection decisions include source ranges, categories, inclusion/exclusion reasons and original candidate IDs. Selected excerpts have source-checked hashes/ranges. The selector hash participates in cache identity and provenance. Existing parser reference/inheritance discovery remains bounded; selection cannot recover a contract that the extractor never found or already omitted for a budget. Complete applicability remains unverified.

### Extraction caching

Within one backend process, parsed compilation units are reused. Optional `--cache-dir` also reuses completed bundles across runs, keyed by target, stage, policy/budgets, source trees, runtime release, extractor sources/dependencies and actual binary classpath. A hit avoids the Java extraction invocation; baseline, inventory and backend build still run. Documentation and implementation have separate cache keys. Cross-process AST reuse is not implemented, so a later source expansion may parse files again.

Cached excerpts are rebased to the new extraction roots and checked against actual source bytes, ranges and hashes. Changed sources miss the cache. Corrupt entries are reported and preserved; fresh extraction runs without overwriting them. These caches contain extraction evidence, not approved behavior or reusable perturbation code.

## Call 1: classify from documentation

```sh
python3.11 Agent/analyze_api.py \
  --documentation Agent/results/docs-first/new-preparation/bundles/4e63fb7351743955ccbc.json \
  --output Agent/results/docs-first/new-classification
```

The default local endpoint is `http://127.0.0.1:8080`, alias `local-coder`. The request contains our instructions/schema and six input fields: `api` (one qualified method signature), `java_version`, `documentation`, `limitations`, `guarantee_checklist` and `output_structure`. Each documentation entry contains only a short ID (`doc1`, `doc2`, ...), symbol, role and unchanged text. Internal stages, source paths/ranges/hashes, reference graphs and empty implementation arrays are excluded. Important gaps become plain-language limitations. The runner saves the full source metadata behind each short citation in a local `source-map.json`; the full input bundle and hash checks remain in use. Java version comes from recorded provenance or a hash-matching adjacent preparation receipt; otherwise it is reported unknown, not inferred from a pathname. It excludes input call sites and implementation bodies. Documentation text in the request is rendered as plain text; original comments and hashes remain unchanged in the local source map. The response has five fields: `status` (`alternatives_found`, `none_found` or `unclear`), `facts`, `alternatives`, `missing_information` and `coverage`. Each fact identifies a source statement, its kind and its conditions. Each alternative describes a possible behavior, its conditions, two outcomes, guarantees it preserves in plain language and why it is allowed. Facts and alternatives carry `source` documentation IDs and exact `quote` text; an inferred alternative leaves both empty and explains the inference in `why_allowed`. There are no model-generated fact/candidate IDs or separate dimension/behavior pairs. The runner checks shape and source quotations; whether a plain-language preserved promise correctly covers the contract requires external review.

The current prompt (`extension-v2-docs-first-14-focused-review-prefilled` in `analyze_api.py`) uses a plain-language role, defines a nondeterministic specification as permitting different valid results for the same input, and gives unspecified array order as an example. The first-call instructions ask what can change, under which conditions, and which guarantees remain. The second-call instructions ask where and how an alternative could be attempted and checked. The simpler schema is used by validation and the expansion handoff. The prompt explicitly requests different ideas rather than repeated variants of ordering, accepts zero/one/two proposals, and gives conditional examples of ordering, arbitrary matching-element selection and result mutability. There is no requirement to fill three slots. The earlier compact metadata preview (v7) retained the five original passages unchanged. Version v8 applies the four-category selector described above. Its live Class run identified ordering freedom again; all three alternative quotes passed, but two fact quotes failed because markup was omitted. No implementation expansion followed. Later plain-text revalidation passes all its quotations; semantic issues remain. See the experiment results for the unedited response. The second-call response uses numbered alternatives, plain reasons, change points, conditions, tests and missing information. A live run with the previous simple-output version identified the known ordering freedom but failed the then-strict quotation validation; it also duplicated ordering proposals and suggested internal representation without an observable difference. Earlier attempts remain preserved.

The runner persists exact requests, responses, server metadata, actual templated prompt/token counts and checks. It checks the 16K context budget before inference, rejects truncation, and checks IDs/shape and quotations against raw Javadoc after rendering documentation and quotes as plain text with the same renderer. HTML formatting tags, comment decoration, code/literal wrappers and whitespace are ignored; HTML entities are decoded and Javadoc links use their visible label (or target if unlabeled). The model is given this rendered text to copy. Words, case, punctuation and meaningful literal symbols such as `<clinit>`, `List<T>` and multiplication stars must still match a continuous plain-text passage. Paraphrases, omitted words and inserted ellipses fail. Original excerpts and hashes are never changed. The saved third response now passes six fact quotes and both ordering quotes, but its abbreviated security quote still fails; this revalidation made no model request and did not replace the historical result. Successful structure/evidence checks still leave `semantic_validation: not_established` and require review. A negative classification is not proof of determinism.

See the [recorded reconstruction attempts](../experiments/documentation-first/RESULTS.md). An earlier live first pass (attempt 5, prompt v9) returned `alternatives_found` and passed JSON/source/plain-text quotation checks. It still produced two overlapping ordering proposals, omitted supplied security and empty-result guarantees, and gave no concrete pair of example outcomes. Status remains `classification_proposal_requires_review`; that uncorrected answer is not eligible for current expansion. A separately attributed reviewed development input subsequently exercised Call 2; see the Class experiment. Earlier failed attempts and subsequent revalidations are preserved.

### Prefilled passage table and constrained output (prompt v13)

Prompt `extension-v2-docs-first-13-prefilled-coverage` adds `passage_table`, the ordered list of every model passage ID. It also sends a JSON schema through the server's `response_format`; llama.cpp compiles it into a decoding grammar. The schema:
- requires every response field;
- limits fact sources to real passage IDs and fact kinds to the five allowed values;
- requires exactly two outcomes per alternative;
- forces `coverage` to contain exactly one row per passage, in table order, with that ID fixed.

A passage can no longer be silently skipped. The schema cannot make labels correct, tie facts to the right passages, or validate quotations; the quotation and coverage gates below still decide acceptance. `--unconstrained-output` sends the same prompt without the schema, for comparison. This llama.cpp build rejects `"items": false`, so the tuple length is fixed with `minItems`/`maxItems` instead.

### Batched Call 1 (prompt v16)

`batched_call1.py` keeps the bundle and gates but changes how the answer is produced:
- **Deterministic accounting:** passages that are only a navigation or version tag (`@see`, `@since`, `@author`, `@version`, `@serial*`) are marked background, with a recorded reason.
- **Batches:** the rest go to the model in batches of about 8. The target method's own contract is supplied as read-only context.
- **Schema rules:** each row's facts are nested inside it. Background and unclear rows must be empty, and promise and permission rows must carry at least one fact. `@return`, `@throws` and `@exception` rows can only be promise or permission.
- **Merge:** each fact's source is set to its row's passage. Exact duplicates within a passage are merged and recorded; the same statement from different passages is kept and counted for review.
- **Proposal:** a final request proposes alternatives from the merged facts.

This removes self-contradictory rows by construction. It cannot detect requirements labeled background; that needs a reference record.

## Guarantee coverage and duplicate proposals

The current return-contract schema adds a `kind` to each extracted fact (`guarantee`, `permission`, `no_guarantee`, `undefined_condition` or `unspecified_condition`) and asks for atomic, attributed statements with applicable conditions. Each candidate must supply two distinct nonempty `outcomes` for the same valid input and context. The validator rejects missing/unknown kinds and missing, empty or textually identical outcome pairs, in addition to the existing quotation and passage-accounting checks. These structural checks do not prove that the facts are complete, that outcomes are actually different for the same input, or that either satisfies the contract. All facts remain in the downstream `required_guarantees` list as provisional source statements requiring human interpretation, including permissions and absence-of-guarantee statements; their `kind` must be retained when interpreting that list. Prior-schema results cannot pass the current expansion gate merely by having passed an older review.

The [first completed live v12 control](../experiments/documentation-first/evidence/classification-9/result.json) supplied two outcomes but failed coverage and mislabeled a required return property and a conditional exception as permissions. The [coverage report](../experiments/documentation-first/evidence/classification-9/coverage-check.json) records three missing passages and four unsatisfied reference groups. This is one development case, not evidence of general reliability; the result did not advance to implementation assessment.

Prompt v10 adds a short checklist for contents/exclusions, empty and special inputs, exceptions with every condition branch, ordering, inherited/state/resource/protocol guarantees. It asks for all required facts rather than capping extraction at ten, and defines one proposal as one thing that may change. Different calls/JVMs/loaders or special cases of ordering belong in one proposal. Exact duplicate behavior text (ignoring whitespace and case) is rejected; paraphrased semantic overlap still requires review. No automatic semantic deduplication or extra model call is introduced.

The runner splits supplied raw documentation into paragraph/tag units before rendering. Lists/tables/preformatted blocks remain together, so exception branches retain context. Units use short IDs such as `doc1.p8`; selected source text is not duplicated and raw evidence remains intact. For the saved Class bundle, 11 selected excerpts become 41 model passages. The local source map records original evidence and passage line ranges.

The new `coverage` output contains one row for every supplied passage:

```json
{"source":"doc1.p8","kind":"promise","facts":[7],"reason":"Security exception and its conditions"}
```

Kinds are `promise`, `permission`, `background` or `unclear`; fact numbers count from 1. Promise passages need facts citing that passage. Permission passages need a fact or quoted alternative. Background needs an explanation, and unclear passages block progression for review. Every fact must be accounted for. Missing, repeated or unknown source rows, wrong fact numbers and unresolved passages are rejected and recorded in `coverage-check.json`. Accounting does not prove that a passage was correctly classified or interpreted.

`contract_coverage.py` also loads local version-pinned reconstruction references. [The Class reference](contracts/coverage/CLASS-DECLARED-METHODS.json) checks nine sets of required source evidence, including both empty-result cases, security-manager applicability and the distinct declared-member/package-denial branches. Required evidence must appear in facts attached to appropriate coverage rows; merely mentioning SecurityException or quoting the ordering sentence is insufficient. The reference is coding-assistant-authored/source-checked, not independently human validated, and is not included as an answer in the model prompt. A version mismatch blocks that known control; unknown APIs have passage checks but no reviewed reference. Evidence coverage is not semantic entailment.

After coverage passes, both Call 1 runners write `outcome-check.json`. The string-array permutation check covers the exact zero-argument `java.io.File.list()` and `java.util.TimeZone.getAvailableIDs()` methods. It requires an extracted guarantee citing the target Javadoc's one-name-per-entry or all-supported-IDs clause. Represent each successful example as a JSON array of strings inside the outcome field. Each pair must contain the same strings with the same counts and a different order. A contradiction or unverifiable example stops the classification and preserves the original proposal. Expansion and assessment recheck saved classifications against the rule. Other APIs report `not_checked` for outcome consistency. Passing establishes the illustrated invariant for the given examples. [Offline replay](tests/test_outcome_consistency.py).

The output budget now defaults to 4,096 tokens to accommodate coverage; the actual rendered prompt/context-budget check remains. A 64-fact defensive parser limit replaces the old ten-fact cap. A subsequent [live v10 attempt](../experiments/documentation-first/evidence/classification-6/ASSESSMENT.md) recovered both empty-result rules but failed passage accounting and security-branch coverage. Older successful results lacking passage coverage must not silently pass the new expansion gate; historical evidence is unchanged. The [new input preview](../experiments/documentation-first/COVERAGE-INPUT.json) is offline only.

Every alternative must satisfy all applicable guarantees. Separate expansion saves the full fact list as `required_guarantees`, and Call 2 receives it once (relocated from the classification facts field). This list also contains permissions and no-guarantee statements, which are not obligations; retain each fact's kind. An alternative's abbreviated `preserves` list cannot narrow the requirements.

## Gather implementation, then Call 2

For a valid candidate record bound to the exact preparation:

```sh
python3.11 Agent/expand_implementation.py \
  --preparation Agent/results/docs-first/new-preparation \
  --classification Agent/results/docs-first/new-classification/result.json \
  --java-home /path/to/jdk-11.0.33+10 \
  --output Agent/results/docs-first/new-expansion

python3.11 Agent/analyze_api.py \
  --documentation Agent/results/docs-first/new-preparation/bundles/4e63fb7351743955ccbc.json \
  --classification Agent/results/docs-first/new-classification/result.json \
  --implementation Agent/results/docs-first/new-expansion/implementation.json \
  --output Agent/results/docs-first/new-assessment
```

With several prepared APIs, select one using `--api-id`. The expander checks original inputs, archive/extracted-source integrity and binary dependencies. Initially it rejects additional project source files outside the explicitly pinned input set and unfingerprinted binary directories; broaden that provenance support before applying it to general projects. It does not require external design approval merely to gather research evidence.

The initial source policy retains the full entry method but expands only its return-expression calls/fields at depth zero; other root dependencies are recorded as deferred. Helpers below those calls are expanded mechanically within budgets. This supports investigating interception after normal execution, preserving the original security checks. It is a root-level heuristic, **not** a backward program slice or demonstrated completeness rule. `getDeclaredMethods()` includes `copyMethods`, `privateGetDeclaredMethods`, associated state and explicit native boundaries. Native C/C++ remains deliberately absent.

Call 2 receives original documentation/constraints, source snippets, helper documentation and implementation gaps. It must assess every candidate, map guarantees to source, and return `reject`, `needs_context` or `eligible_for_external_review`. The runner binds expansion to the original documentation and classification hashes. No verdict authorizes code generation or claims verification. The [Class working milestone](../experiments/class-ordering/RESULTS.md) now includes one live Call 2 on an explicitly assistant-reviewed development input and a separately assistant-authored standalone patch. Its high-level favorable judgment did not map all guarantees to source or cite implementation excerpt IDs; the source review and runtime checks are recorded separately. This does not repair or replace the historical first-pass answers.

Both expansion and assessment accept `--reviewed-input` for a record with status `reviewed_development_input`, bound to the exact documentation and carrying reviewer, scope, corrections and a hash-checked original classification. The option is required for this assisted route. Quotation, coverage, source-version and known-reference checks still run. New reviewed records must also satisfy the current typed-fact/two-outcome schema. For replay of the immutable older Class reviewed evidence only, add `--legacy-reviewed-schema` alongside `--reviewed-input`; it disables only the added kind/outcome shape checks, retains quotation/coverage/provenance gates and labels new outputs as legacy replay. It cannot be used for ordinary model classifications. Fresh `prepare_reviewed.py` output uses the current schema and needs no legacy flag. Assessment sends the corrected proposal, full guarantees and correction summary. The original model classification stays in the local evidence, and the result records its digest and `candidate_origin`. This is a development input, not model-only success or independent human validation. See [preparation and commands](../experiments/class-ordering/README.md#reproduce-the-assisted-analysis).

For standalone extraction research, `prepare_context.py --stage implementation` retains the earlier eager mode. Add `--return-path-only` to use the new heuristic. This explicit mode bypasses classification and must not be described as a model-approved expansion.

## Default generation and validation

After feasibility assessment, the model-written route uses Call 3 to generate a payload and guard. Tooling checks, compiles, composes and exercises the candidate. Actionable failure diagnostics can trigger one repair, with the same checks rerun on the revised payload. The scoped extension entry point also supports unattended generation for the reviewed static `String[]` permutation primitive. This route requires a source-backed all-elements fact and two same-membership, different-order outcomes. It made three narrow source-quote kind corrections in the [ISO-country run](../experiments/registry-generation/evidence/iso-countries-unattended-1/RESULTS.md). Those corrections repair labels on matched passages; they are no general proof that the extracted contract is complete. Independent review gates enabling a passing entry. [Registry commands](README.md#model-written-registry-entries), [default design](../PROJECT_OVERVIEW.md#model-calls-and-execution).

## Calls 3 and 4 for the scoped Class experiment

These are historical replay commands. `code_perturbation.py` uses separate code-generation and model-review requests for the reviewed Class ordering case and fixed helper/transformer interfaces. It verifies the documentation/classification/implementation/assessment identity chain and supplies original documentation, every retained guarantee, the selected proposal, source excerpts, gaps, provisional Call 2 result and interface requirements. The reference helper, reference transformer and control sources are withheld.

Using the retained Class inputs from the project root:

```sh
python3.11 Agent/code_perturbation.py --stage generate \
  --documentation experiments/class-ordering/evidence/run-1/preparation/bundles/4e63fb7351743955ccbc.json \
  --classification experiments/class-ordering/evidence/run-1/reviewed/result.json --reviewed-input --legacy-reviewed-schema \
  --implementation experiments/class-ordering/evidence/run-1/expansion/implementation.json \
  --assessment experiments/class-ordering/evidence/run-1/assessment/result.json \
  --output experiments/class-ordering/build/new-generation \
  --ledger experiments/class-ordering/build/new-model-requests.json

python3.11 Agent/code_perturbation.py --stage review \
  --generation experiments/class-ordering/build/new-generation \
  --output experiments/class-ordering/build/new-review \
  --ledger experiments/class-ordering/build/new-model-requests.json
```

These examples expect a local server on port 18081; `--endpoint` overrides it. The runner preserves exact requests, actual templated token counts, model metadata, raw responses (including truncated output), parsed results, source bytes and runner snapshots. It extracts exactly two named files without formatting or repairs. A review rejects changed source and requires a row for every guarantee; response validation does not establish that those judgments are correct. Calls 3 and 4 use the same model. The single-process experiment ledger counts the prior Call 2 plus every new inference attempt against ten requests; it is not a concurrent multi-process scheduler or a ledger for unrelated historical runs.

After reviewing the actual files, run the independent controls with the candidate:

```sh
python3.11 experiments/class-ordering/run.py \
  --java-home ../testing-tools/source-context-comparison/jdk-11.0.33+10 \
  --asm ../testing-tools/maven-repository/org/ow2/asm/asm/9.9/asm-9.9.jar \
  --generation experiments/class-ordering/build/new-generation \
  --code-review experiments/class-ordering/build/new-review/result.json \
  --output experiments/class-ordering/build/new-generated-execution
```

The generated-source route copies only independent controls from the fixture and uses the unchanged Qwen helper/transformer. It never falls back to reference code. Without `--generation`, the runner retains its reference mode. `--compile-only` permits diagnostic compilation without running the transformer or a patched JVM, including when a review rejects the candidate. Full generated execution requires an accepting Call 4 receipt bound to that exact generation, plus external source inspection; model acceptance alone is not validation. All work occurs in new output directories. Compiler/runtime failures and any repair remain separate recorded outcomes.

An incomplete response remains a failed generation. Call 4 can review its preserved partial files without making it executable. One repair request may use that original output and the recorded review as feedback; it must return both complete files in a new directory. The ledger blocks a second repair. Successful extraction of a repaired candidate does not erase the first failure.

## Budgets and verification

Defaults are depth 2, 24 declarations and 24,000 documentation characters (80,000 for implementation). `--max-depth`, `--max-nodes` and `--max-chars` control them. Excluded text has recorded gaps rather than silent truncation. Character limits do not establish tokenizer fit; the LLM runner checks its actual rendered request separately.

Run the real compiler/parser tests:

```sh
export CONTEXT_TEST_JAVA_HOME=/path/to/jdk-11.0.33+10
export CONTEXT_TEST_MAVEN=/path/to/maven/bin/mvn
export CONTEXT_TEST_MAVEN_REPO=/path/to/maven-repository
python3.11 Agent/tests/test_prepare_context.py
python3.11 Agent/tests/test_documentation.py
python3.11 Agent/tests/test_documentation_selection.py
python3.11 Agent/tests/test_analyze_api.py
python3.11 Agent/tests/test_contract_coverage.py
```

The checks cover grouping, support defaults/bypass, source integrity, helper/native boundaries, docs/body isolation, inherited generic contracts, exact overloads, linked/package definitions, cache hit/rebasing/invalidation/corruption, conditional expansion, request separation, provenance/quotation gates and token-budget rejection. Model responses in interface tests are deterministic fakes, not evidence of classification accuracy.

The legacy coordinator remains separate from these stages. Automated context-request fulfillment, independently reviewed reference suites and validated implementation caching remain open. The registry generator enforces one initial generation request and at most one repair. The [scoped extension entry point](../experiments/registry-generation/README.md#run-the-review-gated-pipeline) supplies the shared pipeline ledger.
