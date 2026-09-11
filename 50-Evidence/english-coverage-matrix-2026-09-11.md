# English coverage matrix — 2026-09-11

## Outcome

This checkpoint audits the effective English Core + Empower A2 layer before
adding breadth. It separates a reusable mechanism from a course-evidenced A2
exam target and from a later branch. It does not claim all-English coverage,
fluency, pronunciation mastery, or exam performance.

The exact machine-readable matrix is
`50-Evidence/english-coverage-matrix-2026-09-11.json`. The effective-runtime
snapshot used for this audit was the 270-card, 31-node, 39-edge, 27-collection
artifact reported by Stage 2; current volatile counts remain owned by
`40-State/CURRENT_STATE.md`.

## Evidence boundary

- English Core evidence: `content/drafts/english-core-beginner-revision-v2.json`
  and its graph packet `content/drafts/core-curriculum-drafts-v2.json`.
- Empower evidence: the immutable, review-status packet
  `content/drafts/empower-a2-coursebook-final-review-v1.json`, where every
  cited card carries its own PDF page list and paraphrased scope.
- Source PDF: `D:/book/English/CourseBook/D_Empower_2nd_A2_Students_Book.pdf`,
  SHA-256
  `a2c3fb113bdd9368bc6b9687e2b4cad61b64226dc773a6fdf4fa60f0f24d3d93`, 176
  pages, copy restricted. The PDF was used only through the packet's lawful
  page/scope map and limited visual spot checks; no page, exercise, answer key,
  or long passage was reproduced.
- The source map is course evidence, not a claim that every page belongs in a
  flashcard. The course exam-priority notes are retained in the packet's unit
  metadata and are used only to order gaps.

## Coverage decisions

| Topic | Layer | Status | What the current artifact can support | Important boundary / next move |
|---|---|---|---|---|
| Clause roles and word order | trunk | covered | Build and inspect a basic clause from roles | Not a complete syntax inventory |
| be, have, and do | major branch | covered | Reuse support work across statements, questions, negation, progressive, perfect and possession | No complete dialect/register survey |
| Lexical vs auxiliary verbs | trunk | covered | Find the finite carrier and content-bearing verb | Advanced auxiliary diagnostics remain later |
| Finite vs non-finite forms | trunk | covered | Track tense/agreement or modal support in a verb chain | Full non-finite inventory remains later |
| Agreement | major branch | covered | Predict common present-tense agreement and auxiliary marking | Complex-subject attraction is not claimed |
| Negation and questions | major branch | covered | Choose inversion, do-support, or direct auxiliary placement | Embedded and advanced question design remain open |
| Present, past, future meaning | major branch | covered | Choose a construction from intended time and situation | Not a twelve-tense promise |
| Simple, progressive, perfect aspect | major branch | covered | Contrast whole event, ongoing viewpoint and reference-point connection | Other combinations need evidence |
| Modality | major branch | covered | Separate possibility, ability, advice and necessity from time/aspect | Not the full modal system |
| Nouns and pronouns | major branch | covered | Track reference through noun phrases and pronouns | Deixis, gender and all noun types are not covered |
| Articles and determiners | major branch | covered | Choose reference packaging from countability and listener knowledge | Register-wide article use remains open |
| Countability and quantifiers | exam layer | covered | Choose countable unit, substance, quantifier and container | Lexical variation needs observed examples |
| Adjectives and adverbs | major branch | partial | Describe/complete a noun or clause and place common adverbs | Formation, scope and register are thin |
| Comparative, superlative and equality | exam layer | partial | Compare two items or select a group extreme; course pages evidence form choices | Equality/inequality and changing degree are missing |
| Prepositions | exam layer | partial | Use high-frequency time/place relations and patterns | Collocational choice is not complete |
| Coordination and subordination | major branch | partial | Put clauses side by side or encode reason/time/content dependency | Full subordination and punctuation remain later |
| Relative clauses | major branch | partial | Modify a noun and contrast identifying/supplementary information | No course evidence or broad production sample yet |
| Conditionals | later branch | partial | Recognize present remoteness in one hypothetical | Other conditional systems are not current foundation |
| Passive voice | major branch | covered | Repackage an event from agent-first or patient-first perspective | Not every tense/register variant |
| Reported speech | later branch | not covered | No current effective teaching mechanism | Needs source-backed need before publication |
| Gerund and infinitive patterns | exam layer | partial | Notice a few course-backed verb-pattern choices | No general verb-pattern catalogue |
| Information structure | major branch | covered | Use reference, active/passive, focus and end position to preserve an anchor | Live discourse still needs feedback |
| Pronunciation and listening | major branch | partial | Predict segmentation, prominence, weak forms, linking and intonation | No licensed audio or external intelligibility feedback |
| Production | major branch | partial | Assemble and self-check a short answer | No assessor, timed exam or proof of speaking ability |
| Discourse linkers and repair | exam layer | partial | Choose a linker/repair move from the relation between ideas | Observed errors need bounded correction, not a linker dump |

## Highest-value conclusions

1. The P0 exam layer is already strong for be, present simple/do-support,
   past simple, present continuous, present perfect, modality, countability,
   comparison form, and common information exchange. These conclusions are
   grounded in the Empower unit map and representative card IDs in the JSON.
2. The most actionable gaps are equality/inequality, a small number of
   production-backed adjective/adverb and preposition contrasts, and spoken
   production feedback. They do not justify adding a large grammar deck.
3. Relative clauses and conditionals have honest partial Core footholds;
   reported speech has no current foothold and remains a later branch.
4. The derived correction packet
   `content/reviews/speaking-production-corrections-v1.json` covers the
   country/jobs/personality error families from the Human input without
   storing the private source text. It is review-only in this checkpoint.
5. The common-vocabulary packet is
   `content/reviews/common-vocabulary-item-review-2026-09-11.json`.
   Fifteen true lexemes are individually reviewable there and none is
   published or imported into the runtime.

## Verification and rollback

- Focused gate: `content.english-stage3-contract`, run after the JSON packets
  and registry entry were added.
- The gate checks every required topic, every card/page evidence reference,
  the Human attachment hash, one-question prompts, node placement, and the
  unpublished lexeme boundary.
- Rollback is the single Stage 3 commit. It removes only these dated audit and
  review artifacts plus the focused gate; it does not touch source packets,
  approval manifests, learner data, UI, cloud state, or deployment.
