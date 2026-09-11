# Luna content completion — checkpoint evidence — 2026-09-11

## Project contract

- Beneficiary: Hiệp and Hoàng.
- Accepted outcome: make the existing first-principles learning system easier
  for a fresh AI to continue safely, then close the highest-value English,
  Web Systems and AI-agent content gaps without inventing authority.
- Scope: repository memory, effective content, source-backed curriculum
  planning and review-stage research. Runtime study mode, UI, learner data,
  deployment and cloud activation are explicitly out of scope.
- Protected invariants: one open-recall question per card; attempt before
  reveal; only `Nhớ`/`Quên`; shared content separated from learner state; raw
  packets and approval manifests immutable; true lexemes require item-level
  Human approval; all changes additive and versioned.
- Safe rollback: revert only the commit for the applicable checkpoint. No
  learner data, source packet or approval manifest is changed by this
  programme.

## Inputs and authority boundary

- Repository authority: `START_HERE.md`, its complete read order,
  `40-State/CURRENT_STATE.md`, and the gate registry.
- Owner-supplied attachment was read as input and not copied into the
  repository. SHA-256: `B7A870796B3B1B1BAF83ABB544F4150E2173CDDF346DDAA659B16AB40942CB03`.
- CLOVER route: `CLOVER/START_HERE.md` → Vault owner
  `00-AI-Resource-Vault-v2/START_HERE.md`; only the required authority,
  state, system-model and operating-rule files were read. The Vault remains a
  candidate-only advisory surface; it granted no Project, network, install,
  publication or promotion authority.
- CLOVER consultation receipts: `q:ebb352c40d1f76bd` (ambiguous tied
  candidates), `q:9518db35c463d3e0` (candidate purposeful/reversible method),
  and `q:4b73e30b8365fe9d` (candidate bounded retry/externalized-state method).
  The first retry of the last query hit a Windows cp1252 console encoding
  error; rerunning with UTF-8 produced the receipt. The Vault working tree was
  observed dirty and unverified; no CLOVER file was changed.
- Decision: do not adopt CLOVER's Project Standard or create a new skill. The
  existing Twogether entry route and gate runner already cover the purpose;
  the distinct gap was a small deterministic authoring-memory boundary check.

## Stage 1 — memory and AI-readiness

### Observed gap

The repository already had the cold-start rubric and strong one-question
authoring rules, but no deterministic gate checked their agreement with
`START_HERE.md`, the single volatile-state owner, and the active handoff. The
active stable documents also repeated temporary mode or count facts.

### Changes

- Added `tools/check_authoring_memory.py`, an actionable check for required
  routing files/links, authoring phrases, the `CURRENT_STATE.md` owner,
  stable-boundary volatile count/mode duplication and active-handoff routing.
- Added required smoke gate `foundation.authoring-memory-contract`.
- Added the acceptance test to the `START_HERE.md` read order.
- Replaced duplicated active mode/count/status prose in the stable product,
  algorithm, architecture, graph, collection, source-status and style docs
  with owner links or durable boundary language.
- Simplified the active next-AI handoff so changing totals, modes, approvals,
  latest receipts and blockers are read from `CURRENT_STATE.md`.

### Honest cold-start result

The deterministic repository audit passes. This Luna session received the
expanded execution prompt and therefore is not a blind fresh-subject test; no
model capability score or field-comprehension claim is made. A genuinely fresh
model comparison still requires a separately authorized isolated evaluation.

### Stage 1 verification

- Baseline before edits: smoke receipt
  `20260911T133146Z-56f27520`, 17/17 pass.
- Focused gate: `foundation.authoring-memory-contract`, receipts
  `20260911T133949Z-dca8132a` and final post-update
  `20260911T134032Z-226f1f80`, pass.
- The first post-commit smoke run `20260911T134052Z-809afa29` correctly
  caught one documentation-interface regression: a required zero-cost
  invariant was split across a Markdown line break. The handoff was repaired
  without weakening the gate. Deployment focused receipt
  `20260911T134231Z-cbf55133` and final cumulative smoke receipt
  `20260911T134231Z-be0cca38` pass all 18 gates on the same artifact.

## Stage 2 — effective runtime-card audit

### Composition boundary

The audit composes the cards after the exact owner approvals and the existing
runtime revisions, then mirrors the built-in node/edge/collection boundary. It
does not read browser-local learner/workspace edits, alter learner state, or
mutate raw packets and approval manifests. The machine report records the
runtime mirror files and current packet fingerprints.

### Observed issue and additive correction

The immutable Empower packet listed each card's owning node as one of its own
prerequisites. That violates the project rule that a card must not list its
own node as a prerequisite and would make the relation semantically circular.
The packet remains byte-identical. The additive revision
`content/revisions/empower-a2-graph-boundary-v1.json` targets the exact stable
81-card Empower scope and removes only the owning node from each effective
runtime prerequisite list; genuine cross-node references remain. The runtime
boundary applies that revision in `src/empowerCurriculum.ts`, with a focused
unit assertion.

### Final deterministic result

- Effective built-in runtime: 270 cards, 31 nodes, 39 edges and 27
  collections; 379 glossary IDs resolve.
- Blockers: 0. Corrections/unresolved pair findings: 0. The explicit graph
  prerequisite subgraph is acyclic, collections partition every card exactly
  once, approval fingerprints for Empower and Web Systems match, and the Web
  no-true-lexeme boundary remains explicit.
- Review-only warnings: 198. They are retained with rationales in the machine
  report: 74 bilingual token-overlap signals, 40 compact-answer length signals,
  16 unquoted multi-question-mark signals, 67 joined-task heuristic signals,
  and one historical English approval whose manifest predates a byte-SHA field.
  No automatic shortening or mass prompt rewrite was performed. Quoted example
  punctuation and URL query delimiters are excluded from the question-mark
  heuristic.

### Stage 2 verification

- Focused gate `content.effective-card-quality-contract`: receipts
  `20260911T140347Z-ef6d3b1d` and final artifact receipt
  `20260911T140858Z-e3831a4b`, pass.
- Focused runtime unit tests: `npm test -- --run
  src/empowerCurriculum.test.ts --reporter=verbose`, 4/4 pass; glossary
  contract: `npm test -- --run src/glossary.test.ts --reporter=verbose`, 3/3
  pass.
- Production build: `npm run build`, pass. The existing chunk-size advisory is
  unchanged and is not a Stage 2 content failure.
- Cumulative smoke after the final Stage 2 audit-packet change: receipt
  `20260911T140907Z-8dfbb17d`, all 19 enabled smoke gates pass, including the
  production-preview browser contract. The earlier same-checkpoint smoke
  receipt `20260911T140625Z-e8847378` also passed before the final packet-only
  rendering refinement.
- Machine-readable findings:
  `50-Evidence/effective-card-quality-report-2026-09-11.json`.
- Human review packet:
  `50-Evidence/effective-card-quality-review-2026-09-11.md`.

## Stage 3/4 — English coverage, speaking corrections and vocabulary queue

### Changes

- Added `50-Evidence/english-coverage-matrix-2026-09-11.json` plus its
  human-readable review. It audits 25 required topics against the effective
  English Core/Empower evidence and classifies them as trunk, major branch,
  course-exam layer, or later branch. The honest result is 14 covered, 10
  partial, and 1 not covered; reported speech remains later work. The matrix
  uses only the Empower packet's page/scope map for the copy-restricted
  176-page PDF and does not reproduce the book.
- Added the derived, review-only
  `content/reviews/speaking-production-corrections-v1.json`. It has 21
  original teaching records covering 28 issue labels across country, jobs and
  personality. It stores the Human attachment hash and no raw private text;
  4 records remain linked to true-lexeme review.
- Added the compact, ordered
  `content/reviews/common-vocabulary-item-review-2026-09-11.json` and its
  item-by-item Markdown surface. It contains 15 true lexemes with IPA/source
  metadata, examples, patterns, proposed DAG placement and `review` status.
  Every item remains `approved_by_hiep: null` and `published: false`; the
  queue is not imported by runtime code.
- Added `tools/check_english_stage3.py` and required smoke gate
  `content.english-stage3-contract` for topic completeness, page/card evidence,
  one-question records, DAG nodes, source hashes and the publication boundary.

### Verification

- Stage 3/4 focused receipt: `20260911T143114Z-3d1ce6c8`, pass.
- Stage 3/4 cumulative smoke receipt: `20260911T143150Z-6f2227d9`, all 20
  enabled smoke gates pass, including the browser contract.
- Regression unit suite: `npm test`, 54/54 tests pass across 19 files.
- Production build: `npm run build`, pass. The existing large-chunk advisory
  remains unchanged and is not a Stage 3 content failure.
- No runtime card, node, collection, learner state, UI, source packet or
  approval manifest changed in this checkpoint.
- The remaining English work is deliberately not “all English”: equality and
  broader verb-pattern coverage are partial, pronunciation/production need
  live feedback, and reported speech is not covered.

## Stage 5 — Web Systems readiness and six-lab plan

### Changes

- Added `50-Evidence/web-systems-readiness-matrix-2026-09-11.json` and its
  human-readable review. It binds the 100-card Web packet, its approval and
  source-registry fingerprints, the Bootstrap 5.3/Express 5/current React/
  native Mongo driver boundaries, and fresh official documentation checks.
- The matrix covers 11 areas: one is covered at mechanism level and ten are
  partial because executable evidence is still needed. It explicitly calls
  out semantic forms/accessibility, async cancellation, validation/authz,
  database safety/performance, observability and generated-diff review.
- Added the separate plan-only
  `50-Evidence/web-systems-lab-plan-2026-09-11.json` and Markdown surface.
  Six local synthetic-data labs span browser, React, Express, MongoDB,
  vertical integration and Cursor-generated diff review. Every lab has at
  least five acceptance tests and five review checks; all have
  `implemented: false` and are excluded from runtime.
- No Web card, glossary item, packet, approval manifest, UI, learner data,
  cloud setting or deployment changed in this checkpoint.

### Stage 5 verification

- Focused gate `content.web-systems-readiness-contract`: receipt
  `20260911T144647Z-56ac7768`, pass.
- The focused checker recomputes the immutable Web packet shape as 100 cards,
  20 nodes, 25 edges and 9 collections, matches all row evidence to stable
  card IDs and official sources, and validates the six-lab linkage.
- Readiness result: guided labs can begin locally; confident approval of
  Cursor-generated code is not yet supported because Lab 6 and the other
  failure/observability evidence are not implemented.
- Cumulative smoke receipt `20260911T144840Z-8dd6a4db` passes all 21 enabled
  gates, including the production-preview browser contract.

## Stage 6 — AI-agent source comparison and review graph

### Changes

- Added `50-Evidence/ai-agent-source-comparison-2026-09-11.json` and its
  human-readable adoption summary. It compares the required official
  Microsoft, Anthropic, OpenAI, Model Context Protocol and OWASP sources by
  goals, prerequisites, mechanism model, labs, evaluation, safety, freshness,
  reuse boundary and Twogether adoption boundary. OpenAI observations are
  restricted to official OpenAI documentation domains.
- Added the candidate-only resource review
  `content/reviews/ai-agent-resource-adoption-review-2026-09-11.json` and its
  Markdown surface. All five candidates remain `candidate_not_adopted`;
  `10-Resources/RESOURCE_ADOPTIONS.json` is unchanged and no framework,
  provider, credential or live service was added.
- Added the review-stage
  `content/reviews/ai-agent-curriculum-graph-v1-2026-09-11.json` and its
  Markdown surface. It contains 12 mechanism nodes, 22 explicitly reasoned
  edges (12 prerequisites and 10 secondary/application relations) and six
  variable-size review collections. It attaches to the existing common-system
  learning lens without claiming a false universal material root.
- Added `50-Evidence/ai-agent-lab-plan-2026-09-11.json` and its Markdown
  surface. Ten local synthetic labs cover the deterministic baseline, bounded
  loop, schemas, state/memory, retrieval/citations, evaluation, recovery,
  Human approval, injection containment and explicit final permissions. All
  remain plan-only, credential-free and excluded from runtime.
- Added `tools/check_ai_agent_stage6.py` and required smoke gate
  `content.ai-agent-research-contract`. It protects official-source domains,
  candidate-only adoption, node/edge consistency, DAG acyclicity, collection
  partition, lab boundaries and secret hygiene.

### Verification

- Final focused receipt `20260911T151046Z-0264d723` passes
  `content.ai-agent-research-contract`: five official sources, 12 review
  nodes, 22 edges, six collections, ten plan-only labs and zero new
  adoptions.
- Runtime cards, runtime nodes/collections, UI, learner data, source packets,
  approval manifests, cloud settings and deployment were not changed.
- AI-agent cards remain unpublished until resource decisions, lab evidence and
  a later learner-content review are complete.

## Stage 7 — final graph validation, regression and handoff

### Verification

- The AI-agent review checker passes with five official sources, 12 review
  nodes, 22 edges (12 prerequisite), six collections, ten plan-only labs and
  zero new resource adoptions.
- The effective runtime audit passes with 270 cards, 31 nodes, 39 edges and
  27 collections; it reports 0 blockers, 0 unresolved corrections and retains
  198 review-only heuristic warnings with their rationales.
- `npm test` passes 54/54 tests across 19 files.
- `npm run build` passes with 278 transformed modules. The existing Vite
  large-chunk advisory remains unchanged.
- Final cumulative smoke receipt `20260911T151100Z-6656aca3` passes all 22
  enabled gates, including the production-preview browser contract.
- No runtime card/node/collection, UI, learner data, source packet, approval
  manifest, cloud setting or deployment changed in Stage 6/7. The five AI
  resources remain candidate-only and the ten AI labs remain unimplemented.

### Completion boundary

The bounded Luna programme is complete at a valid review/evidence checkpoint.
The next action is Human review of the five candidate resources and the
review-stage graph; implementation, adoption and AI-agent card publication
remain separate authorized work. The existing 15 true-lexeme queue also
remains item-level review, and the six Web labs remain plan-only.

## Next checkpoint

If Hiệp authorizes continuation, review candidate resources and select one
bounded local lab. Keep all AI-agent artifacts review-only until that decision,
and keep the Web plan separate from published cards and the English matrix and
item-review queue intact.
