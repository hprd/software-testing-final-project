# Documentation-first results

Recorded November 30, 2026. The documentation collector works on the selected control. The simplified prompt/output format elicits the known ordering freedom. The latest live attempt passes JSON and plain-text quotation checks, but still duplicates ordering ideas and omits supplied guarantees; semantic review is required. Implementation expansion and the second-call interface are implemented and tested with supplied controls, but no live implementation assessment or generated perturbation has followed.

## Preparation

The unperturbed `DeclaredMethodsFixture` passed on Temurin **11.0.33+10**. It makes two calls to `Class.getDeclaredMethods()`, grouped into one analysis target. The complete inventory contains five records and three groups. Existing-support checks were disabled deliberately.

The input to the first three model calls was exactly [this documentation bundle](evidence/preparation/bundles/4e63fb7351743955ccbc.json): five Javadoc excerpts, 8,968 characters, zero implementation excerpts and three explicit gaps. The excerpts cover the target method, Class type contract and selected linked security/classloader documentation. The collector recorded nine parsed-unit cache hits and seven misses. Original gaps were an ambiguous permission-method link, a reference depth limit and unverified contract selection. This is not complete contract closure.

The source archive SHA-256 is `ab658c99b66fe05565e69651fd3f176ee4a65c5879e9f6cb4bed215b492072c0`. The bundle SHA-256 is `85f8a934898c78c394e20666d5d25a34216f45f221a64c212ea9e6d01868fecd`. The saved collector/wrapper snapshots match their original manifest hashes. Later collector changes were not retroactively applied to either prompt.

## Five live classifications

All five requests used the configured local **Qwen3-Coder-30B-A3B-Instruct Q4_K_M** model, alias `local-coder`, temperature zero, 16,384-token context and 2,800-token output limit. The model had no filesystem tools. No response was token-truncated.

| Attempt | Prompt / completion tokens | Checks | Observed proposal |
| --- | --- | --- | --- |
| [1](evidence/classification-1/result.json), prompt v1 | 4,859 / 1,637 | Shape and quotations passed | `no_variation_identified`, despite quoting the explicit unspecified-order passage |
| [2](evidence/classification-2/result.json), prompt v2 | 4,945 / 1,432 | Quotation validation failed | Raw parsed response again proposed no variation; it is an error, not an accepted negative |
| [3](evidence/classification-3/result.json), prompt v5, simpler instructions/output | 4,921 / 1,410 | Quotation validation failed | `alternatives_found`: ordering freedom identified, with duplicate and unsupported extra proposals |
| [4](evidence/classification-4/result.json), prompt v8, selected contracts/compact metadata | 3,163 / 1,158 | Two fact quotations failed; all alternative quotations passed | `alternatives_found`: three overlapping ordering proposals |
| [5](evidence/classification-5/result.json), prompt v9, plain text/distinct-behavior instructions | 2,703 / 756 | JSON and all required quotation checks passed | `alternatives_found`: two overlapping ordering proposals; review required |

Attempt 2 added a general clarification: unspecified properties can differ while positive guarantees remain preserved; no observed randomness, run-to-run difference or implementation/cache knowledge is required to recognize an explicit specification freedom. It did not supply a reference candidate or expected answer. Both original requests and responses are preserved. The runner subsequently gained stricter expansion provenance checks; the historical runner snapshots preserve v1/v2 exactly.

The source-based coding-assistant assessment is that attempt 1 missed the known ordering opportunity: the documentation explicitly leaves element order unspecified. That is a false negative on this one reconstruction control. It also introduced an incorrect ancestor-loader qualification into one security-condition claim despite quoting valid text. Matching quotations therefore does not establish correct interpretation. These assessments are not independent human validation and cannot establish overall accuracy.

Attempt 2 omitted raw comment-line stars/markup in several quotations and joined exception text using ellipses. The runner rejected those quotations without weakening its matching rule. Its invalid parsed response must not route into implementation expansion.

Total live model requests: **five**. Attempts 1–3 took about 4.5–4.8 minutes each; attempt 4 took about 160 seconds and attempt 5 about 102 seconds in recorded prompt evaluation/generation. Attempts 3–5 were explicitly requested after changes; no automatic retry was used to seek a passing answer. No live Call 2, code-generation/review request, NonDex modification or executable perturbation resulted.

## Simplified prompt/output attempt

Attempt 3 used `extension-v2-docs-first-5-simple-output` and exactly the same documentation bundle. The output contained seven facts and three alternatives. The model now recognized that the returned Method array can have different orders. It stated that required declared methods must remain present while inherited methods and the class initializer remain excluded.

The first two alternatives substantially duplicate the same ordering freedom. The second adds an unnecessary condition about whether the implementation enforces consistency. The third describes different internal storage/indexing without demonstrating an observable alternative through the API; it is not established as a useful perturbation dimension. The response also omitted the requested concrete pair of example outcomes.

All seven fact quotations and both nonempty alternative quotations fail the unchanged raw-Javadoc matching check. For example, the ordering quote removes the comment-line star between “any” and “particular”; other quotes also remove markup, reword or abbreviate source text. The runner correctly recorded `status: error` while preserving the raw parsed `alternatives_found` answer. No source expansion or second-call analysis followed.

This is an improvement in recognizing the known freedom on this one positive control, not a validated classification. The prompt now includes an array-ordering example, and both wording and schema changed together; the comparison cannot establish general accuracy or attribute the change to either factor alone. See the [raw response](evidence/classification-3/response.txt), [request](evidence/classification-3/request.json) and [separately attributed assessment](evidence/classification-3/assessment.json). This request used 4,921 prompt tokens and 1,410 completion tokens, with about 276 seconds in recorded prompt evaluation/generation.

## Later quotation-formatting revalidation

At the user's request, validator/prompt version `extension-v2-docs-first-6-quote-formatting` now ignores Javadoc comment delimiters, leading comment-line stars and whitespace when comparing quotes. It still requires original words, case, punctuation and HTML/Javadoc markup. The prompt states those same rules and asks for short continuous passages with comment decoration omitted.

Rechecking the **unchanged** third response accepts six of seven fact quotes and both nonempty ordering-alternative quotes. Fact 7, the abbreviated security-exception quotation, still fails. The overall response remains invalid; there was no new model call, replacement historical result or implementation expansion. See the separate [revalidation record](evidence/classification-3/revalidation-comment-formatting.json). Focused tests accept comment/whitespace cleanup while rejecting changed words, punctuation, case, removed markup, removed literal asterisks and inserted ellipses.

## Four-category selection and live attempt 4

The selector is now executable in `Agent/documentation_selection.py`, after JavaParser candidate extraction. It labels target contracts, inherited requirements, needed definitions and related constraints. Target/inherited method contracts and anchored definitions remain whole. Type comments are split on source-aligned paragraph/heading/tag boundaries without splitting lists, tables or preformatted text. Type author/release/navigation metadata is excluded, while unclassified type prose is explicitly retained as a conservative fallback. Keyword signals do not establish applicability. Full candidates and selection decisions remain local; the compact model payload exposes only selected text/category and short source IDs. Cache identity includes the selector source hash.

The fresh [Class preparation](evidence/selection-preparation/manifest.json) passed the baseline and produced 11 selected passages from five extracted comments: one target contract and ten related-constraint blocks. This target has no matching inherited method contract or separately selected definition; other fixtures exercise those categories. Selected text is 8,855 characters versus 8,968 candidate characters: only 113 characters were removed. The complete target comment is byte-for-byte unchanged. The three existing unresolved/depth/contract-selection gaps remain explicit. This is structural selection with conservative retention, not general semantic pruning or complete contract closure.

Real compiler/parser checks passed for generic inherited requirements, a linked definition, conditional type constraints, Stream Ordering context and returned-interface exhaustion rules. Focused reference tests additionally check complete method exceptions, list boundaries, excluded metadata, uncertain-prose retention and exact source slices. The fixture expectations were authored/reviewed by the coding assistant, not an independent human reviewer. Original preparation and fake-endpoint interface checks also passed; see [verification](evidence/selection-verification.json).

As requested, one live first-pass request used this selected bundle and the compact input/updated quotation rules. It returned `alternatives_found`, five facts and three alternatives. All alternatives concern ordering: the first two overlap substantially; the third specializes the same freedom to same-name/parameter methods with different return types. The third's citation supports content requirements rather than directly supporting ordering freedom. Security-exception conditions were present in the input but omitted from the extracted facts/preserved promises, and concrete pairs of example outcomes were not provided.

Three fact quotations and all three alternative quotations pass. Fact 3 omits `<em>` markup around “not”; fact 4 joins two paragraphs while omitting intervening `<p>` markup. The active validator already ignores comment decoration/whitespace, but these changes violate the explicit markup/continuous-passage rules. The response therefore remains `status: error`; no second call or implementation expansion followed. Raw response/result were not rewritten or retried.

The request used 3,163 prompt tokens and 1,158 completion tokens, with no truncation. Recorded prompt evaluation/generation totaled about 160 seconds. Compared with attempt 3, prompt length fell about 36%; compact metadata, quotation instructions and passage selection changed together, so this is not an isolated causal comparison. See the [full transcript](TRANSCRIPT-4.md), [request](evidence/classification-4/request.json), [answer](evidence/classification-4/response.txt) and [assessment](evidence/classification-4/assessment.json).

## Later plain-text revalidation and prompt changes

At the user's request, version `extension-v2-docs-first-9-plain-text-distinct-behaviors` compares rendered documentation text rather than formatting. `documentation_text.py` strips HTML/comment decoration, unwraps Javadoc code/literal presentation, displays link labels and decodes entities. It preserves meaningful wording, punctuation, case and literal symbols; the model now receives this same readable text instead of having to strip formatting itself. Full original evidence is retained.

The unchanged attempt-4 answer now passes schema and **all five fact / three alternative quotation checks**. The [separate revalidation](evidence/classification-4/revalidation-plain-text.json) does not rewrite the historical failed result or establish correct/complete interpretation. Duplicate ordering ideas and omitted security conditions remain review issues. Focused tests accept the reported em/p formatting differences but reject changed words, removed negations, removed literal symbols and inserted ellipses; the saved answer is also a regression fixture.

The prompt also explicitly requires different ideas for each proposal, merges ordering variants, permits fewer than three proposals and gives conditional matching-element-selection and collection-mutability examples alongside ordering. Attempt 5 below tests these instructions. The earlier [input preview](PLAIN-TEXT-INPUT.json) shows rendered documentation; the preview itself is not a model run.

## Live attempt 5: plain text and distinct-behavior instructions

As requested, one first-pass call used `extension-v2-docs-first-9-plain-text-distinct-behaviors` on the unchanged selected Class bundle. All 11 passages were rendered as plain text before sending, with the compact input and instructions to merge ordering variants and avoid filling three slots. No implementation code or paths/hashes were sent. The original source text/provenance remain in the input bundle and local source map. Exact runner/renderer snapshots match recorded hashes.

The runner completed with `classification_proposal_requires_review`: valid JSON, allowed fields/statuses, source references and all required plain-text quotations passed. The model returned four facts and two alternatives with `alternatives_found`. Four fact quotes and the first alternative's explicit quote passed; the second alternative uses the allowed empty source/quote fields and explains its inference.

Both alternatives still concern ordering. One covers invocation/implementation variation; the other adds class-loader/loading-time scenarios. Those scenarios do not establish a distinct same-input freedom, and class/type identity assumptions need review. The response did not supply the requested concrete pair of example outcomes. Security-exception conditions and explicit empty-array cases were present in the input but omitted from the extracted facts. This is a successful workflow/quotation check, not complete or independently validated contract analysis. The instruction to avoid repeated ideas was not fully followed; two proposals should not be counted as two discovered freedoms.

The request used **2,703 prompt tokens and 756 completion tokens**, without truncation, with about **102 seconds** of recorded prompt evaluation/generation. Prompt size fell about 15% from attempt 4 and about 45% from attempt 3. Different inputs/instructions changed together; this positive control cannot establish general accuracy or isolate causes.

[Full transcript](TRANSCRIPT-5.md), [request](evidence/classification-5/request.json), [answer](evidence/classification-5/response.txt), [result](evidence/classification-5/result.json), [source-based assessment](evidence/classification-5/assessment.json), and [verification](evidence/classification-5/verification.json) are saved separately. The assessment is by the coding assistant, not an independent human. No automatic retry, implementation expansion, second assessment, code generation or NonDex change followed.

## Offline coverage protocol controls (no sixth live call)

Prompt v10 adds the guarantee checklist and accounting for every paragraph/tag unit. A source-pinned Class reference requires evidence for nine promise/permission groups, including all empty-result and security branches. The profile is source-checked by the coding assistant, not an independently reviewed gold standard; quoted clauses do not prove a model's claims or conditions are correct. A separate positive control supplied directly by test code passes these checks.

An offline diagnostic adapts the unchanged attempt-5 fact/alternative quotations to the new passage IDs. It supplies optimistic background accounting for unmatched passages solely to isolate the reference check; those background labels are not model judgments or accepted semantic classifications. The reference still detects five omissions: no-declared-method empty arrays, array/primitive/void empty arrays, security-manager applicability, declared-member access denial and package access denial. Original live results and responses remain unchanged. [Diagnostic](evidence/coverage-controls/historical-adapted-diagnostic.json), [coverage report](evidence/coverage-controls/historical-coverage-check.json), [positive-control report](evidence/coverage-controls/positive-coverage-check.json), [verification](evidence/coverage-controls/verification.json), [new input preview](COVERAGE-INPUT.json).

Tests passed for paragraph accounting, unknown/repeated/missing rows, exact duplicate behavior rejection, unresolved coverage, reference omissions and both exception branches. Fake-endpoint tests check persisted failed reports and complete guarantee propagation to Call 2. Real compiler/parser tests verify documentation preparation and gated expansion still work and carry all facts. New passage IDs/coverage are required for new runs; older accepted-proposal artifacts cannot bypass them. No live request has evaluated v10 and no implementation assessment or generation occurred. The first-pass count remains five.

## Additional collector and stage checks

Subsequent real-parser tests establish the following bounded behavior:

- Documentation bundles contain comments and no implementation bodies. An implementation-only sentinel in the project fixture stays absent.
- Generic ancestor contracts are recovered with substituted parameter types; a different overload is not substituted. Missing references remain explicit and navigation references are recorded separately from selected excerpts.
- `Stream.findFirst()` includes the local package Ordering definition. The [saved bundle](evidence/stream-definition/13903898c2b80555d538.json) includes four documentation excerpts and no implementation. See the directory for the actual API ID if reproducing on changed inventory inputs.
- Persistent bundle-cache hits skip backend extraction and rebase source origins; source changes miss the cache. Corrupt entries are preserved and rejected.
- An explicitly supplied **test proposal**, not an LLM discovery, triggers separate implementation gathering. Root return-path selection retains the entry method and follows copying/result helpers; root nonreturn helper bodies and native boundaries remain explicit gaps. Negative classification stops before creating an expansion output directory.
- Fake-endpoint tests check docs-only Call 1, original-documentation/source Call 2, source-ID mapping, expansion provenance, exact quotes and token-budget rejection. They are interface checks, not model accuracy evidence.

The return-path heuristic is not a general backward slice. The collector's reference and inheritance policies are not a complete Javadoc implementation. Neither cache reuse nor passing interface tests establishes sufficient evidence for every API.

## Next work

Build a small independently reviewed documentation reference set containing positive, negative and conditional cases. Plain-text quotation checks now pass on the latest live control; prioritize omitted guarantees, overlapping alternatives, same-input conditions and inference quality. Evaluate changes in fresh attempts while preserving these failures. Implement bounded documentation-context requests and an enforced shared request ledger before broad automated runs. Once a usable candidate is available, run implementation assessment with the native gap retained, then externally review the constraints before code generation. General source provenance, context sufficiency and NonDex integration remain unfinished.
