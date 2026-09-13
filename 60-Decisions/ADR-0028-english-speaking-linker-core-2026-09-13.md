# ADR-0028 — Add a bounded English speaking/linker mechanism branch

**Status:** accepted for the owner-requested additive study scope

**Date:** 2026-09-13

**Owner:** Hiệp

## Context

The historical English audit identified sentence-boundary, parallel-structure
and discourse-linker issues in the owner's speaking material. The review-only
packet preserved 21 correction records, but its mechanism records were not
runtime study cards and its ordinary words/phrases must remain item-level
review. Sol's narrow review identified five non-lexeme mechanisms that add
distinct value without creating a connector list.

Official Cambridge Grammar pages were checked for clause/sentence structure,
punctuation, finite/non-finite forms, coordination, reason/result,
contrasting conjunctions, discourse-marker functions and whole-sentence
relative clauses. The exact URLs, sections, supported claims and scope limits
are recorded in
`content/sources/english-speaking-linker-official-sources-v1.json`.

## Decision

1. Add exactly five source-linked, non-lexeme mechanism cards in two
   collections under the existing `core-en-module-06` and
   `core-en-module-07` nodes: sentence boundary, parallel structure,
   reason/result direction, stance versus proposition relation, and
   reference-back to a whole prior proposition.
2. Apply the owner's non-lexeme standing policy through the exact additive
   approval record. The source packet stays `review`; runtime projection marks
   only these five stable IDs as published. No historical source packet or
   approval manifest is rewritten.
3. Add eight technical glossary supports as comprehension scaffolding. They
   are not English vocabulary approval and are not separate review events.
4. Add four item-level lexeme records—`spend time with`, `worry`, `consider
   yourself` and `see yourself as`—to a separate review-only queue. All remain
   unpublished until Hiệp decides each item individually.
5. Bind all five mechanisms to official source IDs and the Human attachment
   only as observed-need evidence. Do not claim speaking fluency,
   pronunciation, naturalness or mastery from cards and static gates.

## Assumptions, objections and alternatives

- “Speaking coverage” means a learner can choose and explain a bounded
  structural move; it does not mean a live assessor has validated production.
- The main objection is that examples contain ordinary English words and
  linkers. The target remains the mechanism; examples do not grant lexeme
  approval, and the four newly surfaced items are kept in a separate queue.
- A second objection is that sentence boundaries in speech are not identical
  to punctuation in writing. The packet states that boundary is a
  self-checking approximation and keeps the spoken feedback boundary open.
- Alternatives rejected: publish the entire 21-record speaking packet (would
  blur mechanism and lexeme authority), add a large connector catalogue
  (would create breadth without retrieval structure), or force the packet into
  a new graph root (would duplicate the existing English DAG).

## Cost, privacy and authorization

- **Cost:** USD 0; local files and official public references only.
- **Privacy:** the raw private attachment remains outside the repository; only
  its hash and concise derived issue IDs are stored. No learner events or
  cloud data are read or changed.
- **Authorization:** Hiệp's explicit expansion request and standing policy
  authorize this exact non-lexeme mechanism scope. They do not authorize
  individual lexeme approval, deployment, UI changes or cloud activation.

## Focused gate and cumulative gates

- `content.english-speaking-linker-extension-contract` validates the packet,
  exact approval fingerprint, official source sections, eight glossary terms,
  the separate four-item queue and closed publication boundaries.
- `content.effective-card-quality-contract` validates the composed runtime for
  one-question structure, provenance, glossary resolution, DAG integrity and
  collection partitioning.
- The cumulative smoke run must include every older required gate and the
  browser contract. A green local result does not prove live speaking ability.

## Rollback

Remove or revert only the additive speaking/linker packet, approval, glossary,
queue, source registry, runtime module, matrix delta and this decision/evidence
checkpoint. Preserve the historical speaking packet, 15-item queue, old
English approvals, raw source boundary and learner state.

## Evidence

- `content/drafts/english-speaking-linker-v1-2026-09-13.json`
- `content/reviews/english-speaking-linker-standing-approval-2026-09-13.json`
- `content/revisions/english-speaking-linker-glossary-v1-2026-09-13.json`
- `content/reviews/common-vocabulary-item-review-speaking-v1-2026-09-13.json`
- `content/sources/english-speaking-linker-official-sources-v1.json`
- `content/reviews/speaking-production-corrections-v1.json` (observed need only)

## Verification record

- Focused receipt `20260913T093040Z-3b2b7a07` passes
  `content.english-speaking-linker-extension-contract`.
- The effective-card audit records 339 cards, 43 nodes, 54 edges and 39
  collections with zero blockers and zero corrections; the 207 warnings remain
  semantic-review signals with documented rationales.
- Unit tests pass 66/66, the production build passes, browser contract tests
  pass 19/19, and cumulative receipt `20260913T093820Z-fb912276` passes all 28
  enabled smoke gates.
