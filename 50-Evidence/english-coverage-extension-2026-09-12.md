# Additive English coverage extension — 2026-09-12

## Outcome

The owner-requested Stage 3 continuation is complete for one bounded,
source-linked non-lexeme slice. A separate review packet and standing-policy
decision record add 16 stable English mechanism cards in four collections:

- comparison: equality/inequality, comparison set, and bounded degree modifiers;
- reported speech: direct/indirect statements, bounded backshift, still-true
  information, and indirect yes/no questions;
- verb patterns: modal + base, enjoy + `-ing`, want + `to`-infinitive, and the
  bounded stop contrast;
- form contrast: adjective position, frequency-adverb position, and time
  prepositions `at/in/on`.

The additive matrix delta changes the five affected rows to 17 covered, 8
partial and 0 not covered. The historical base matrix remains unchanged and
there is still no full-English, fluency, pronunciation or speaking-mastery
claim.

## Authority and provenance

- Packet: `content/drafts/english-coverage-extension-v1.json`
- Approval/decision: `content/reviews/english-coverage-extension-standing-approval-2026-09-12.json`
- Source registry: `content/sources/english-coverage-extension-official-sources-v1.json`
- Decision record: `60-Decisions/ADR-0025-english-coverage-extension.md`
- Base matrix: `50-Evidence/english-coverage-matrix-2026-09-11.json` (retained
  as the historical audit)
- Packet SHA-256 recorded by the decision: `C27C128030EBD4CFF595AB97064AB7C9FAD8696BA8F8C355C4605F797B2BAC9F`

The source map records the official references used for mechanism synthesis:

- [Cambridge — Reported speech](https://dictionary.cambridge.org/us/grammar/british-grammar/reporting-verbs)
- [Cambridge — Reported speech: indirect speech](https://dictionary.cambridge.org/uk/grammar/british-grammar/reported-speech-indirect-speech)
- [Cambridge — As … as](https://dictionary.cambridge.org/grammar/british-grammar/as-as)
- [Cambridge — Comparative and superlative adjectives](https://dictionary.cambridge.org/grammar/british-grammar/comparative-and-superlative)
- [Cambridge — Comparison: adjectives](https://dictionary.cambridge.org/uk/grammar/british-grammar/comparison-adjectives-bigger-biggest-more-interesting)
- [Cambridge — Adjective phrases: position](https://dictionary.cambridge.org/grammar/british-grammar/opposites)
- [Cambridge — Adverbs and adverb phrases: position](https://dictionary.cambridge.org/us/grammar/british-grammar/adverbs-and-adverb-phrases-position%26lang%3Den)
- [British Council — Verbs followed by -ing or infinitive](https://learnenglish.britishcouncil.org/free-resources/grammar/a1-a2/verbs-followed-ing-or-infinitive)
- [British Council — Verbs followed by -ing or infinitive to change meaning](https://learnenglish.britishcouncil.org/free-resources/grammar/b1-b2/verbs-followed-ing-or-infinitive-change-meaning)
- [British Council — Prepositions of time: at, in and on](https://learnenglish.britishcouncil.org/grammar/a1-a2-grammar/prepositions-of-time-at-in-on)

The cards are original concise teaching records. No source exercise, answer
key, long passage, private chat, credential or raw source packet is stored.

## Publication and graph boundary

- Exactly 16 card IDs are composed by `src/englishCoverageExtension.ts` and
  appended to the existing local runtime.
- The extension adds four collections and reuses existing nodes
  `core-en-module-02`, `core-en-module-05` and `core-en-module-07`.
- No new graph node or edge is introduced; the prerequisite graph remains a
  DAG.
- The four glossary support records are technical mechanism help, not ordinary
  vocabulary queue items.
- `true_lexemes_published: false`, `vocabulary_queue_changed: false`,
  `learner_data_touched: false`, `ui_changed: false` and
  `deploy_or_cloud_changed: false` remain enforced by the packet checker.
- The 15 true-lexeme records remain in
  `content/reviews/common-vocabulary-item-review-2026-09-11.json` for
  item-level Hiệp review. No new lexeme was self-published.

## Verification

- Focused contract: `python tools/check_english_coverage_extension.py` passed.
- Focused gate receipt: `20260912T122358Z-142e3e07` passed
  `content.english-coverage-extension-contract`.
- Effective audit: `50-Evidence/effective-card-quality-report-2026-09-12.json`
  reports 286 cards, 31 nodes, 39 edges and 31 collections with 0 blockers and
  0 corrections. Its 199 warnings remain review-only triage inherited from
  the composed catalogue.
- Unit suite: 63/63 tests passed across 21 files.
- Vitest discovery now excludes only the Web lab `.test.mjs` files that use
  Node's native test runner; the lab runner still executes those contracts
  independently, so the ordinary unit command is green without weakening lab
  coverage.
- Production build: passed; 282 modules transformed. The existing chunk-size
  advisory remains informational.
- Browser contract: 19/19 passed, including 360×640 and 1366×768 card-fit,
  migration, glossary, PWA, learner-isolation and attempt-before-reveal paths.
- Cumulative smoke receipt: `20260912T122626Z-4095b223` passed all 25 enabled
  smoke gates.

## What remains intentionally partial

Relative clauses, conditionals, pronunciation/listening, information-structure
feedback and production assessment are not silently promoted by this packet.
They need a distinct observed need and evidence-backed, versioned decision.
The extension also does not establish exam readiness, naturalness, spoken
intelligibility, timed coding ability or long-term mastery.

## Rollback

Remove the extension imports/composition module and restore the prior content
version string, leaving the dated packet and evidence as historical records.
Re-run the previous smoke suite and confirm the historical 270-card effective
composition. No learner data needs to be cleared or rewritten.
