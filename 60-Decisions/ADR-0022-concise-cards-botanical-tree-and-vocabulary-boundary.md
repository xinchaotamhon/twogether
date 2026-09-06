# ADR-0022 — Concise cards, botanical tree, compact library, and true-lexeme review

- Status: accepted
- Date: 2026-09-06
- Decision owner: Hiệp
- Scope: content wording, Empower publication, knowledge-map presentation, card-management surface, future history content

## Context

Hiệp clarified that only actual new words/phrases require advance item review. The seven pending Empower records were grouped under a source chapter named `Vocabulary Focus`, but they teach connected mechanisms such as verb-form slots, collocation choice, countability, time prepositions and number grouping. Hiệp explicitly approved all seven.

The current answer layer is often too long to retrieve as a flashcard. The map also draws selected and secondary DAG relations with different solid/dashed styles, producing a network that does not read as one memory tree. The card library renders too much content at once, making a future edit hard to find. Hiệp also values historical questions when they explain why a field developed as it did.

## Decision

1. Preserve the immutable 81-card Empower packet and the earlier 74-card scope manifest. Add a second fingerprinted manifest containing the exact seven approved IDs. Runtime now derives all 81 Empower cards as published; together with 89 English Core cards, the built-in English total is 170.
2. Reserve advance item-by-item review for a true lexeme record whose retrieval target is a new word/multiword expression's form, sense, pronunciation or ordinary use. A source chapter title is not a content type. Source-linked non-lexeme knowledge may publish under Hiệp's standing policy after provenance, schema and regression gates.
3. Treat `model_answer` as a compact recall seed: direct, clear and normally one or two short sentences or exact keywords. Preserve technical vocabulary and link glossary help. Keep derivation and teaching depth in `explanation`. Apply the versioned 41-card concise-answer revision at the base-card boundary, before local Human edits.
4. Render one bottom-root botanical skeleton. Each node chooses one deterministic primary memory anchor from legitimate `part_of`/`prerequisite` input; all visible skeleton edges share one solid branch style. Other DAG relations remain stored and accessible through the hidden semantic table and the on-demand `Liên kết học thêm` panel. The visual edge means “grows from this memory anchor”, not that semantic edge types were erased.
5. Replace the expanded library with one searchable, collection/status-filterable and paginated catalogue. A row renders only its question and compact metadata. Answer, explanation, transfer content, publication and archive actions enter the DOM only after `Sửa`; management/import/export remain collapsed by default.
6. Allow history as a linked causal lens inside any subject: earlier problem/constraint → change → mechanism → trade-off → present consequence. Avoid detached name/date trivia and require authoritative field sources.

## Assumptions and objections

- The existing seven IDs are approved exactly as written; future true lexemes are not pre-approved.
- Session mode remains the active default. This decision does not reactivate Supabase, FSRS or streak.
- A strict taxonomy-only tree was considered, but the current source graph has only a few `part_of` edges and would flatten or orphan meaningful branches. A single legitimate prerequisite may therefore serve as a presentation anchor while its real type remains inspectable.
- A third-party automatic layout library was considered but adds cost and complexity without evidence that the deterministic tree layout fails at the current scale.
- A hard global word limit was rejected. It could delete necessary worked examples. Length remains a review signal; the accepted revision is deterministically bounded, while content quality is judged semantically.

## Cost, authorization, and privacy

No paid service, new account, notification permission or secret is introduced. Hiệp authorized publication of the exact seven cards and the standing non-lexeme review boundary in the conversation recorded by this decision. Shared content remains separate from learner history.

## Gates

- Exact source hash, ordered seven-ID approval and 81-card publication check.
- Runtime check for 170 non-empty English answers and the 41-card concise revision.
- Layout checks for one primary parent, retained secondary relations and upward branching.
- Browser checks for no dashed prerequisite edge on the main canvas, on-demand relation details, a 170-card compact catalogue, no answer content before `Sửa`, and seven studyable Vocabulary Focus cards.
- Existing unit, build, PWA, session-mode, glossary, transfer and cumulative smoke gates remain required.

## Rollback

Revert the runtime/UI revision and this ADR's implementation commit. Do not modify the immutable source packet, either approval manifest, local workspace revisions, FSRS history or Supabase events. If an answer revision is unsuitable, supersede only that card's override or create a local Human edit with the same stable ID.

## Evidence

See `50-Evidence/concise-library-botanical-tree-2026-09-06.md`.
