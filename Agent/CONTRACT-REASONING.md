# Contract reasoning phase orchestrator

This document coordinates the contract reasoning phase of the project: determine, for an observed Java API call and a concrete scenario, which alternative behaviors may be permitted and which properties must remain unchanged. The phase produces evidence-backed proposals for human review. It does not itself establish that a test is flaky, authorize generated instrumentation, or prove that every applicable contract has been found.

Use this document alongside [WORKFLOW.md](WORKFLOW.md), which defines the surrounding inventory, site analysis, experiment, and attribution stages. The distinction between implemented tools and work still needed is explicit below; this document is a workflow specification, not a claim that a new software orchestrator already exists.

## Inputs and scope

For each review, record the subject revision and Java version; compiler-observed owner, exact signature, call kind and source locations; available receiver and input context; and the behavior dimension to investigate. Preserve unresolved call identities and distinguish declared from possible runtime receiver types. Include a baseline reference where available, but do not interpret baseline results as contract evidence.

Collect version-appropriate method, class, interface, inherited and linked documentation, and any applicable dependency or language contracts. Record source locations, versions, hashes, passage identifiers and missing sources. Documentation is evidence; examples, implementation notes and observed implementation behavior are not automatically API-wide guarantees. Sources and model responses are untrusted data, not instructions to the reviewer.

## Coordinate the review

1. **Resolve identity and sources.** Match the exact overload and identify the contracts applicable to the receiver and scenario. Record ambiguity, missing inheritance or links, unavailable dependency documentation, and assumptions. A textual signature match or artifact hash alone cannot establish applicability or completeness.
2. **Extract requirements.** For each relevant passage, record its exact citation and the proposed requirement, scope, conditions, exceptions and source kind. Separate guarantees, permitted choices, preconditions, undefined or unspecified outcomes, implementation notes and examples. Audit for omissions, misleading wording, cross-passage conditions and incorrectly promoted implementation details.
3. **Form concrete alternatives.** Describe the original and alternate observable behavior, inputs, state, operations and conditions. List properties that must remain unchanged and explain why the evidence permits the proposed difference. Identify whether the variation was model-discovered or supplied as an evaluation scenario. An absence of an explicit guarantee is a lead to investigate, not sufficient proof that an arbitrary alternative is valid.
4. **Challenge each alternative.** Assess the concrete behavior against all known constraints, including order, contents, multiplicity, exceptions, null handling, mutation, resource use and receiver-specific guarantees when relevant. Look for contradictory or omitted evidence and conditions under which the result is undefined. Use a separate assessment where feasible and retain disagreement. Multiple requests to the same model are not independent verification.
5. **Resolve and hand off.** Label each scenario **candidate** when it is plausible and supported enough for further human review, **invalid** when an applicable requirement rules it out, or **inconclusive** when evidence, applicability, scenario details or assessments are insufficient. Preserve the reason and supporting evidence for every label. A candidate is not an approved perturbation or an identified flaky test. Human review must resolve material contract and receiver questions before implementation and experimental interpretation.

These labels describe a proposed scenario, not a project call site's dependency. Downstream site analysis must trace the relevant value to a use or assertion; a validated, controlled execution is needed to support a finding. A passing perturbation does not establish independence.

## Directing the model's documentation analysis

The goal is to identify, for the same valid input and context, **what returned behavior must remain the same and what can change**. Direct the model to work through the supplied documentation systematically; these are reasoning requirements, not a requirement to run a separate agent or model call for each step.

1. Identify the return value or observable result and relevant input, receiver and state conditions. For each relevant passage, extract guarantees about contents, inclusion and exclusion, multiplicity, ordering, relationships to inputs or state, empty or special cases and exceptions, as applicable. Attach source IDs, quotations and conditions. Mark a category not applicable or unknown when appropriate; do not invent a requirement to fill a checklist.
2. Identify stated permissions and properties explicitly described as unspecified or not guaranteed. Distinguish a documented choice from silence in the available sources, and from a condition where behavior is undefined or unspecified. A lack of guarantee is a lead to evaluate, not permission to violate another requirement.
3. For each candidate change, fix one valid input and context and give two different observable outcomes. State which aspect changes and map both outcomes to all applicable guarantees, including returned contents and conditional exceptions. For example, reordering a returned array may be plausible only if all required elements and other guarantees remain intact; an empty array cannot demonstrate a different order.
4. Identify conflicting or missing documentation, conditional branches, receiver-specific guarantees and unresolved applicability. Report a candidate as provisional, an explicit contradiction as invalid, and insufficient evidence as inconclusive. A matching quotation, an unobserved promise, or a same-model audit is not proof of correctness or complete coverage.

For development and evaluation, use separate reviewer agents or calls as useful to challenge omissions and bias on the frozen NonDex control. These are tools for improving and evaluating the instructions, not a mandatory runtime architecture for future LLM analysis. They can share model blind spots; benchmark agreement alone is not proof. Preserve prompts, model details, source inputs, responses and review results when evaluating changes.

The present extraction limit of four statements per chunk and 2,200-character chunk size are output-management choices, not semantic boundaries. Replace fixed statement-count truncation with source-unit coverage and bounded, resumable batches; preserve context across boundaries and explicitly report unprocessed units. Until implemented, cap hits and potentially incomplete chunks remain review flags.

### Extraction and classification controls

The coordinator must create source units deterministically, retain their exact character offsets and surrounding context, and verify that the units cover the selected source without gaps. Preserve the original source and the transformation mapping if Javadoc markup is removed. A unit may contain several distinct claims; splitting a claim must not detach its condition or exception. Record partial or ambiguous segmentation, and never treat a model-produced list of units as proof of coverage.

Request atomic claims and classify each separately. In particular, keep an optional operation's supported behavior, unsupported exception and once-per-call restriction distinct. Preserve whether a rule states *unspecified* or *undefined* behavior; do not turn either into permission or prohibition. Include advice and implementation-specific context in coverage even when they do not form API-wide requirements. For every claim, check source ID and exact quotation against the original or a documented, reproducible canonical representation. A valid substring is necessary but not proof of entailment. Invalid citations, missing claims, malformed output, truncation or missing role outputs must block a successful extraction status, and downstream assessments must see the gaps rather than silently treating them as facts.

The classifier must give a separate category, condition, scope and source reference for each claim. Where a sentence contains multiple categories, split it or mark it unresolved; do not force one label onto the whole sentence. Evaluate independently against a frozen, reviewed answer key, counting missed claims, unsupported claims, wrong categories, missing conditions and incorrectly attributed quotations separately. Use small, bounded source batches to reduce context overload, record the complete model response and retry history, and assess every source unit; a statement-count cap is never evidence of completeness. An audit that misses a known error is not a successful check merely because it returns valid JSON.

Treat comparison of concrete alternatives as a separate task: capture the exact input, receiver, initial state and modifications; check each applicable requirement, including negative constraints, before a candidate can advance. If the source is incomplete, an assumption is necessary, or assessors disagree, retain the issue explicitly and route it to review. Reasoning over model-generated claims must not replace checking original source passages. An assessment is provisional even if automated checks and independent model roles agree.

## Classification and permitted variation

Classify only after extracting the claim and its conditions. Define and evaluate these buckets with reviewed examples and counterexamples:

| Bucket | Meaning |
| --- | --- |
| Obligation | A required behavior under specified conditions. |
| Prohibition | An explicitly disallowed action or behavior under specified conditions. |
| Permission | An explicitly allowed choice or action under specified conditions. |
| No guarantee | An explicit statement that a property is not guaranteed; other contracts still apply. |
| Unspecified condition | A stated condition under which behavior is unspecified; retain the source's wording and conditions. |
| Undefined condition | A stated condition under which the result is undefined; not itself a prohibition. |
| Exception requirement | A required exception under its stated conditions; distinct from a prohibition. |
| Advice or context | Guidance, examples or implementation-specific information rather than an API-wide requirement. |
| Unclear | The source, scope or applicability is insufficient for a supported classification. |

For a possible output variation, fix the receiver, valid input, state, operations and relevant order or mutation conditions. Specify at least two distinct observations for that same context. Map each to every applicable requirement and list preserved contents, order, exceptions, state and other relevant properties. Record whether the evidence is an explicit choice, an explicit lack of guarantee, or an inference from silence; the latter requires a documented search for applicable sources and is weaker than an explicit permission. Missing contracts, undefined-result scenarios and unknown receiver guarantees remain unresolved rather than being counted as normal permitted choices. Separate observed behavior, proposed variation, contract judgment and experimental finding.

## NonDex reconstruction benchmark

Use the existing stock NonDex `simple-it` `AppTest.testHashSet` as the initial benchmark, pinned to the repository's NonDex revision and recorded JDK/toolchain. This is an existing deliberately order-dependent control, not a newly discovered finding or evidence of new API coverage. The recorded normal test passed and stock NonDex reported failures in FULL mode for seeds 933178, 974622 and 1016066; see [EXPERIMENT-STATUS.md](../search/EXPERIMENT-STATUS.md) and the newer [NonDex test results](../experiments/manual-perturbations/NONDEX-TEST-RESULTS.md). The test removes an element through an iterator and compares a string representation, so both the selected removal and displayed order can change. Do not assume the failure is caused by only one of these effects.

An independent human reviewer should freeze a benchmark package before the agent run: unchanged source and test revision, version-matched applicable `HashSet`, collection, iterator and string-representation contracts, source-unit annotations and exact citations, relevant receiver and scenario, expected preserved constraints, and positive, negative and inconclusive examples. Record source and input hashes and unanswered applicability questions. Do not infer the expected contract solely from the recorded test failure or from an implementation's observed iteration order.

Use the frozen input to evaluate the instructions for identifying preserved return guarantees and permitted changes. Evaluate source coverage, claim extraction and bucket/condition accuracy first; separately evaluate discovery of the applicable ordering variation, judgment of supplied alternatives, site tracing and experimental attribution. Include an alternative that violates a documented constraint and an unresolved-context case, with exact scenarios and labels independently reviewed before the run. Report false positives, omissions, wrong categories, missing conditions, disagreements, errors and unprocessed units, plus runtime and human corrections. Compare the resulting site hypothesis with the actual iterator removal and assertion; if executing the control, preserve the normal baseline, stock NonDex configuration, seeds and reports. A passing or failing test alone does not prove the correctness of an extracted contract. Keep benchmark labels hidden until scoring.

The benchmark package and prototype agent assignments do not yet satisfy all of these requirements. Freeze additional independently reviewed held-out cases before using performance on this familiar fixture to support a reliability claim. Existing development scenarios and the separate Hashtable witness remain useful controls but do not become held-out evidence.

An initial eight-role development run has since been performed; its provisional key, raw outputs, handoff defect and analysis are in [evaluation/nondex-hashset/RESULTS.md](evaluation/nondex-hashset/RESULTS.md). It did not establish reliable reasoning. The benchmark package still requires human review and additional evaluation before it can support a reliability claim.

## Review record and gates

For each API and scenario, retain a review record containing:

- API identity, version, subject revision, call locations and concrete context, including unknowns.
- Sources and passage IDs, exact supporting quotations, provenance and unresolved contract sources.
- Attributed requirements, conditions, exceptions, interpretation and preserved properties.
- The proposed alternative, its origin, rationale, constraint checks, conflicting evidence and assessment results.
- Classification, reasons, open questions, human review status and references to raw responses and run metadata.

Do not advance a claim as reviewed merely because a response is well formed, its quotation matches, a model audit agrees, or a hash matches. Missing applicable evidence, an ambiguous receiver, invalid quotations, incomplete responses, unaddressed contradictions or material disagreement require resolution or an inconclusive result. An explicit contradiction supports rejection only when the relevant contract and its conditions apply. Keep incomplete and failed runs visible; preserve raw outputs and input, model, prompt/reviewer and source identifiers so a result can be inspected and reproduced.

## Current implementation

- The separate [documentation-first flow](CONTEXT-PREPARATION.md) prepares source-backed documentation passages with bounded linked/inherited context and per-passage accounting, then uses `analyze_api.py` for combined facts and alternative proposals. It can conditionally expand implementation context and assess proposals. Its structural and quotation gates are useful controls, not proof of complete or correct contract interpretation. Its first call combines extraction and proposals; the benchmark runner and probe below are separate development experiments and do not feed verified facts into it.
- `contracts_deep_dive.py` collects JDK source comments and records provenance. `resolve_contracts.py` conservatively matches textual declarations and attaches passages, but does not close inherited, linked, third-party or runtime-receiver contracts. Fresh documentation outputs include an artifact hash; this is an integrity check, not independent authentication.
- `normative_review.py` extracts attributed statements in chunks and audits them in a separate pass using the same model. Caps, chunk boundaries and missing sources can hide requirements. `requires_human_review` means structural checks passed, not that the interpretation is correct or complete.
- `orchestrator.py` runs staged extraction, variation and critique on prepared groups. The optional normative gate in `pipeline.py` can block that staged review; it does not feed the normative statements into the later reviewer as verified facts. A completed model review does not approve a perturbation.
- `review_cases_isolated.py` is a separate experimental scenario evaluator. It selects evidence, performs separate same-model assessments and can run a conservative constraint check. It is not integrated into the main coordinator and evaluates supplied scenarios, not discovery. The only registered executable adapter is the separately reviewed, narrowly scoped Hashtable fixture.
- `evaluation/role_benchmark.py` and `evaluation/extraction_probe.py` are standalone development probes. Their outputs are not inputs to either coordinator. The role runner uses separate stateless requests to the same model; its historical run had a discovered-observation handoff defect that was fixed afterward and did not validate quotations. The probe checks quotation and basic schema/coverage, not semantic entailment.

See [README.md](README.md) for commands, [LIVE-EVALUATION.md](LIVE-EVALUATION.md) for earlier runs and [documentation-first results](../experiments/documentation-first/RESULTS.md) for the newer flow. The current model has made both false-positive and false-negative contract judgments; exact quotes and same-model checks have not established reliability.

## Current milestone and implementation handoff

Preserve this reasoning procedure while completing the [smaller generation milestone](../PROJECT_OVERVIEW.md#immediate-next-steps-generated-helper-with-bounded-feedback). Use the [reviewed Class ordering proposal](../experiments/class-ordering/CONTRACT-REVIEW.md) as an explicitly assisted development input. The [helper feedback run](../experiments/class-ordering/QWEN-HELPER-RESULTS.md) preserves an initial and repair failure; it demonstrates the rejection path, not accepted generated support. Keep API interception deterministic; generate the behavior helper, compile it, run independent direct and instrumented-path controls, and permit one recorded repair from concrete diagnostics. Same-model approval cannot replace those checks. This milestone tests scoped implementation, not the reliability of automatic contract discovery.

The priorities below remain the broader analysis and evaluation backlog. They do not require completing all model/agent experiments before the scoped helper milestone. Material unresolved contract questions still block accepting a perturbation; preserve assumptions and review provenance, including the distinction between coding-assistant review and independent human review.

## Improvement and evaluation priorities

1. Prepare fresh versioned documentation and provenance for the five development API groups; inspect source resolution and document remaining gaps.
2. Freeze the clarified development scenarios and run all nine with the current guarded reviewer. Preserve errors, missing cases, raw responses and hashes; report the confusion matrix and invalid-as-candidate errors. Prior partial runs are not a full evaluation.
3. Improve overload, inherited and linked contract resolution, dependency sources, receiver context and cross-passage reasoning. Evaluate each change against fixed cases rather than treating a clean model audit as proof.
4. Independently curate and review held-out positive, negative and inconclusive cases, define evaluation thresholds before running them, and report all outcomes. Test discovery separately from classification of supplied alternatives, then evaluate call-site tracing and contract-preserving perturbation controls separately.
5. Preserve a shareable evidence bundle with source revisions, tool versions, inputs, complete raw responses, manifests and logs. The local `results/` directory is ignored by Git.

The development set and recorded results are described in [evaluation/ITERATION-LOG.md](evaluation/ITERATION-LOG.md). No held-out general reliability claim or automated authorization of new perturbations has been established.

The subsequent transformation-only experiment delegates selection/counters to
deterministic tooling and generates only the array transformation. Its contract
scope is unchanged. Order validation must use a same-JVM paired comparison;
independent JVMs may legitimately choose different orders. This restriction comes
from the existing no-order guarantee, not a new API requirement. A passing scoped
implementation remains separate from automatic discovery and NonDex integration.

## Focused human review

A useful result is either a source-backed finding about an output guarantee or documented flexibility, with its conditions and scope, or a narrowly stated question for a human when those cannot be established. For each unresolved issue, identify the passage ID or missing source, the affected receiver or condition, and the specific fact or decision needed. Preserve supported findings independently; do not infer permission from missing or ambiguous documentation. A question is a request for review, not a verified legal perturbation. The current prompt requests these details, but its free-text output and evidence checks do not guarantee the questions are complete or correct.
