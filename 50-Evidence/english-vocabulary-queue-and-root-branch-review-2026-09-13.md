# English vocabulary queue and root/branch review — 2026-09-13

## Outcome and scope

This checkpoint repairs discovery of existing item-level English vocabulary
reviews and records a bounded root/major-branch audit. It adds no lexemes or
study cards, changes no approval decision, and does not deploy or push.

- Base commit: `5e3455f` (`fix: publish Cloudflare assets with browser MIME types`).
- Baseline cumulative smoke: `20260913T145753Z-e86b2185`, 30/30 pass.
- Before the fix, `Thẻ` hard-coded `0 từ mới thực sự chờ duyệt` and omitted both
  review packets from the searchable card list. The underlying immutable
  packets already contained 15 + 4 = 19 records; every record was still
  `review`, `approved_by_hiep: null`, and `published: false`.
- The library now composes those packets as a separate, read-only review list
  when the status filter is `Chờ duyệt`. It does not convert them to `Card`,
  add them to collections or the study map, export them as study cards, or
  provide an approval/publish action. Full item-level evidence remains in the
  two source review packets.
- The Empower gate previously required a literal zero. That stale assertion
  was replaced with checks for a computed queue count and review-only packet
  boundary; its Windows output is now explicitly UTF-8 so a failed assertion
  remains readable.

## Root and major-branch assessment

- The common root is sound when understood as a reusable learning/system lens:
  represent intent, inspect transformation and state, identify contracts and
  constraints, then use evidence to predict or act. Objective and uncertainty
  are cross-cutting questions. This is not a claim that English, Web Systems,
  and AI share one material cause or that one subject is a prerequisite of
  another.
- The typed attachment is consistent with that boundary: English uses a
  representation anchor, Web uses a contract/boundary anchor, and AI Agent
  uses a transformation anchor; the other lenses are cross-domain relations,
  while real learning dependencies stay in each domain DAG. The
  `content.common-principles-coverage` gate validates the source/runtime
  reconciliation and typed-boundary contract.
- English has a useful generative trunk and ten major modules, from
  meaning-to-clause and verb architecture through reference, clause expansion,
  information flow, sound/listening, lexicon, and production. The bounded
  25-topic audit currently reports 17 covered, 8 partial, and 0 not covered
  after additive extensions. Partial areas still include pronunciation and
  listening, live production, discourse linker choice, clause joining,
  prepositions, relative clauses, adjective/adverb use, and conditionals.
  Therefore the backbone is organized, but English is not complete or fluent.
- Current 19 lexemes came from observed country/jobs/personality speaking
  needs. They are not a broad high-frequency vocabulary curriculum, and none
  is studyable until Hiệp decides item by item. The earlier small queue size
  was a scope choice, not proof that this learner already knows enough words.
- The same honesty applies to other large branches: Web Systems has 110 cards
  but its 11-area readiness matrix remains 1 covered / 10 partial; AI Agent
  Core has 48 source-linked mechanism cards across 12 nodes but does not prove
  agent-building or safety competence.
- A fresh Sol critique was explicitly requested and dispatched, but the
  reviewer stopped with a model usage-limit error. This checkpoint does not
  claim independent Sol approval; the above assessment is based on repository
  decisions, matrices, source/runtime deltas and passing gates.

## Verification

- `python tools/check_coursebook_review.py` — pass; still validates all 81
  immutable Empower cards and exact approvals, and now guards the dynamic
  lexeme-review boundary.
- `npm test` — 24 files, 69/69 tests pass.
- Focused browser scenario for the review queue — 1/1 pass; verifies 19 rows
  across 18 + 1 pagination, without promoting any item.
- Full cumulative smoke receipt: `20260913T151407Z-c3817842`, 30/30 pass,
  including the 19-test browser contract and root-first gate.
- An intermediate run `20260913T151144Z-1c177328` failed only because the
  Empower gate still asserted the obsolete hard-coded zero; the gate was
  updated to assert the new dynamic invariant and the cumulative run then
  passed. No source packet, old approval, learner data, cloud setting or
  deployment was changed.

## Next bounded work

Create a separate, source-backed and leverage-ordered review packet for the
learner's broader high-frequency everyday vocabulary and useful sentence
linkers. Keep every true lexeme individually review-only; do not infer
approval from a grammar mechanism or an example. Only after that should the
partial English branches be expanded from observed production needs and
checked against their existing coverage matrix.

Rollback this checkpoint by reverting its code/test/docs commit. Preserve the
two immutable vocabulary packets, all approval manifests, the current English
tree and learner history.
