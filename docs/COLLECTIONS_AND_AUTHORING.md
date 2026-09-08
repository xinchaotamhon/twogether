# Collections, streak, graph growth, and AI authoring

## Active temporary behavior — 2026-09-08

The map is now the only study entry surface. Activating a studyable branch opens one centered flip card over the dimmed tree. The learner can move backward/forward, drag/swipe, jump by range and shuffle. Only forgotten card IDs are kept in learner/deck-scoped `sessionStorage`; current builds do not schedule FSRS, qualify runs or show streak/progress. The durable behavior below remains implemented behind `VITE_STUDY_MODE=fsrs`.

English currently contains 89 Core cards and all 81 source-linked Empower cards in published study: 170 cards total. Hiệp approved the first 74 by fingerprinted scope and later approved the exact seven `coursebook-a2-vocab-*` IDs. Those seven teach usage mechanisms even though their source heading is `Vocabulary Focus`; they are not a pending new-word queue.

Web Systems Generative Core v1 adds nine independently selectable collections totaling 100 source-linked non-lexeme cards. Its immutable packet stays `review`; runtime publication comes only from the exact fingerprinted owner/standing-policy manifest. Built-in study therefore contains 270 cards in 27 collections.

## Domain contract

`src/collections.ts` owns collection-scoped due selection, run-plan snapshots, honest completion, and prerequisite cycle detection. `src/streak.ts` converts a qualified run into at most one event per learner/local date and derives current/best streak. `src/localWorkspace.ts` persists P0 workspace data separately from FSRS review state. `src/contentPacket.ts` defines `twogether.card-packet.v1`; validation rejects missing provenance or private raw content and import forces `draft`.

## How a learner uses it

In durable FSRS mode, after selecting Hiệp or Hoàng, the learner chooses a deck from its tree node. The queue is fixed for that run, so editing a deck cannot silently change the denominator mid-session. An attempt is required before reveal, and only `Nhớ` and `Quên` are visible outcomes. Completing the finite run updates the streak once for that local day; a second deck the same day does not add another day.

The durable `Tiến độ` view shows the streak; it is hidden in current session mode. `Thẻ` remains available for authoring. It is a compact searchable, filterable and paginated catalogue: each row shows only the prompt and metadata, while full content and publish/archive actions appear only after `Sửa`. It can create/edit a draft, publish it with an explicit local-human action, archive it without deleting history, and import/export an AI packet. The packet is content-only: it never carries learner progress, private notes, or review events.

The same view exposes English Generative Core v2 as ten approved, variable-size slices containing the exact 89 approved cards, eight Empower branches containing 81 approved cards, and nine Web Systems branches containing 100 approved cards. The old 12 fixtures remain hidden without deleting their history. Editing a built-in card creates a local revision and never mutates an immutable approved packet or resets review state.

Published cards use their matching transfer task/answer and glossary references directly. The older 80-record support packet remains provenance only; do not restore it as a duplicate preview layer or treat visibility as approval for future changes. `model_answer` is the compact recall target, normally one or two short sentences or exact keywords; teaching depth belongs in `explanation`, while important technical terms stay intact and receive glossary help.

The map is a botanical presentation of the global DAG. It draws one calm, bottom-root primary skeleton so branches visibly split upward. Each node chooses one legitimate `part_of` or `prerequisite` memory anchor; all other semantic relations remain in data, the accessible table and the node's on-demand `Liên kết học thêm` panel instead of becoming a dashed/solid web. A draft node may attach to an existing node with `part_of` or `prerequisite`; prerequisite cycles are rejected before the addition is stored. The lazy React Flow viewport provides pan/zoom/fit without owning node position as domain truth.

Only a true new word or multiword expression—where the retrieval target is its form, sense, pronunciation or ordinary use—requires advance item review. A source heading does not make a mechanism card a vocabulary card. Non-lexeme knowledge may publish under Hiệp's standing policy after provenance, schema and regression checks. Historical cards are welcome when they teach a causal chain (earlier constraint → change → mechanism → trade-off → present consequence), not detached name/date trivia.

## P1 boundary

Do not infer production authorization from the picker. When cloud sync is requested, add collections/membership, revision workflow, run/qualification events, cycle-safe mutation RPCs, roles, and negative two-account RLS tests as an additive Supabase migration. Keep the zero-dollar constraint and preserve local export as rollback.
