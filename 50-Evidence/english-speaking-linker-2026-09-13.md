# English speaking/linker checkpoint — 2026-09-13

## Outcome

This additive checkpoint composes exactly five bounded English speaking/linker
mechanism cards in two existing English collections. It improves retrieval for
sentence boundaries, parallel structure, reason/result direction, stance versus
discourse relation, and reference-back to a whole prior proposition. It does
not claim full-English coverage, naturalness, pronunciation, fluency or live
speaking mastery.

The packet remains a review-stage source artifact. Runtime publication is the
projection authorized by the exact additive standing-policy record; the source
packet and all historical approval manifests remain unchanged.

## Source and transformation boundary

- Derived packet: `content/drafts/english-speaking-linker-v1-2026-09-13.json`
- Packet SHA-256: `24234123272E336DECD40160F5D0C92009CB1FD8689FA436BC72ADA4807B7066`
- Approval: `content/reviews/english-speaking-linker-standing-approval-2026-09-13.json`
- Source registry: `content/sources/english-speaking-linker-official-sources-v1.json`
- Technical glossary scaffold: `content/revisions/english-speaking-linker-glossary-v1-2026-09-13.json`
- Observed-need source: the 21-record review-only packet plus the private attachment hash `B7A870796B3B1B1BAF83ABB544F4150E2173CDDF346DDAA659B16AB40942CB03`; raw attachment text remains outside the repository.
- The source map records official Cambridge Grammar pages for [clauses and sentences](https://dictionary.cambridge.org/grammar/british-grammar/clauses-and-sentences), [punctuation](https://dictionary.cambridge.org/grammar/british-grammar/punctuation), [finite and non-finite clauses](https://dictionary.cambridge.org/grammar/british-grammar/clauses-finite-and), [adding conjunctions](https://dictionary.cambridge.org/grammar/british-grammar/conjunctions-adding), [causes/results](https://dictionary.cambridge.org/grammar/british-grammar/purpose), [contrasting conjunctions](https://dictionary.cambridge.org/grammar/british-grammar/conjunctions-contrasting), [discourse markers](https://dictionary.cambridge.org/grammar/british-grammar/discourse-) and [relative clauses referring to a whole sentence](https://dictionary.cambridge.org/grammar/british-grammar/relative-clauses-referring-to-a-whole-sentence). The packet paraphrases mechanisms; it does not copy source exercises, answers or long passages.

## Effective scope

- `english-speaking-clause-boundary-01`
- `english-speaking-parallel-01`
- `english-speaking-linker-reason-result-01`
- `english-speaking-linker-stance-relation-01`
- `english-speaking-linker-reference-back-01`
- Collections: `collection-english-speaking-clause-control`, `collection-english-speaking-discourse-relations`
- Existing graph nodes reused: `core-en-module-06`, `core-en-module-07`; no new node, prerequisite edge or cross-domain prerequisite was invented.
- Runtime snapshot after composition: 339 cards, 43 nodes, 54 edges, 39 collections; effective quality audit has 0 blockers, 0 corrections and 207 documented semantic-review warnings.

## Lexeme boundary

The four surfaced words/phrases are additive review records only:
`spend time with`, `worry`, `consider yourself`, and `see yourself as`.
They are in `content/reviews/common-vocabulary-item-review-speaking-v1-2026-09-13.json`,
with `approved_by_hiep: null`, `published: false`, and runtime exclusion. A
linker or ordinary word used in a mechanism example is not thereby approved.
The historical 15-item queue and the historical 21-record speaking packet were
checked byte-for-byte and were not rewritten.

## Root-first reconciliation

`50-Evidence/english-speaking-linker-matrix-delta-2026-09-13.json` keeps the
English rows honest: coordination/subordination, relative clauses, discourse
linkers/repair and production remain `partial`. The cards provide bounded
structural retrieval and self-repair; they do not turn static content into a
live speaking assessment. The six common principle lenses remain the shared
interpretive mapping, while English keeps its existing representation anchor.
The current runtime reconciliation is recorded in
`50-Evidence/common-principles-coverage-english-speaking-runtime-delta-2026-09-13.json`.

## Verification

- Focused receipt `20260913T093040Z-3b2b7a07` passes `content.english-speaking-linker-extension-contract`.
- `tools/audit_effective_cards.py` passes with 339 effective cards, 0 blockers and 0 corrections.
- Unit suite passes 66/66, production build passes, browser contract passes 19/19, and cumulative receipt `20260913T093820Z-fb912276` passes all 28 enabled smoke gates.
- No UI, learner state, Supabase, FSRS, streak, notification, cloud setting, deployment, dependency, raw packet or old approval manifest changed.

## Rollback

Revert only the additive speaking/linker module, runtime spreads/version pointer,
packet, source/glossary/evidence deltas, review-only queue and this ADR/evidence
checkpoint. Preserve the historical English matrix, historical speaking packet,
15-item queue, existing approvals and learner data.
