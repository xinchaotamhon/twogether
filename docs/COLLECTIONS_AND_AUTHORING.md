# Collections, streak, graph growth, and AI authoring

## Runtime and publication boundary

The active study mode, published card totals, collection counts and approval
status are volatile facts owned by `40-State/CURRENT_STATE.md`. This document
keeps the durable collection, authoring and learner-boundary contracts; the
current map and card surface may be a reversible implementation state.

## Domain contract

`src/collections.ts` owns collection-scoped due selection, run-plan snapshots, honest completion, and prerequisite cycle detection. `src/streak.ts` converts a qualified run into at most one event per learner/local date and derives current/best streak. `src/localWorkspace.ts` persists P0 workspace data separately from FSRS review state. `src/contentPacket.ts` defines `twogether.card-packet.v1`; validation rejects missing provenance or private raw content and import forces `draft`.

## How a learner uses it

In durable FSRS mode, after selecting Hiệp or Hoàng, the learner chooses a deck from its tree node. The queue is fixed for that run, so editing a deck cannot silently change the denominator mid-session. An attempt is required before reveal, and only `Nhớ` and `Quên` are visible outcomes. Completing the finite run updates the streak once for that local day; a second deck the same day does not add another day.

The durable `Tiến độ` view may expose the streak when that path is explicitly
active; its current visibility is owned by `40-State/CURRENT_STATE.md`. `Thẻ`
remains available for authoring. It is a compact searchable, filterable and
paginated catalogue: each row shows only the prompt and metadata, while full
content and publish/archive actions appear only after `Sửa`. It can create/edit
a draft, publish it with an explicit local-human action, archive it without
deleting history, and import/export an AI packet. The packet is content-only:
it never carries learner progress, private notes, or review events.

The same view exposes approved, variable-size collections from each published
content packet. The old fixtures may remain hidden without deleting their
history. Editing a built-in card creates a local revision and never mutates an
immutable approved packet or resets review state. Current collection identities
and totals belong in `40-State/CURRENT_STATE.md` and the relevant manifests.

Published cards use their matching transfer task/answer and glossary
references directly. Older support packets remain provenance only; do not
restore them as a duplicate preview layer or treat visibility as approval for
future changes. `model_answer` is the compact recall target, normally one or
two short sentences or exact keywords; teaching depth belongs in
`explanation`, while important technical terms stay intact and receive
glossary help.

The map is a botanical presentation of the global DAG. It draws one calm, bottom-root primary skeleton so branches visibly split upward. Each node chooses one legitimate `part_of` or `prerequisite` memory anchor; all other semantic relations remain in data, the accessible table and the node's on-demand `Liên kết học thêm` panel instead of becoming a dashed/solid web. A draft node may attach to an existing node with `part_of` or `prerequisite`; prerequisite cycles are rejected before the addition is stored. The lazy React Flow viewport provides pan/zoom/fit without owning node position as domain truth.

Only a true new word or multiword expression—where the retrieval target is its form, sense, pronunciation or ordinary use—requires advance item review. A source heading does not make a mechanism card a vocabulary card. Non-lexeme knowledge may publish under Hiệp's standing policy after provenance, schema and regression checks. Historical cards are welcome when they teach a causal chain (earlier constraint → change → mechanism → trade-off → present consequence), not detached name/date trivia.

## P1 boundary

Do not infer production authorization from the picker. When cloud sync is requested, add collections/membership, revision workflow, run/qualification events, cycle-safe mutation RPCs, roles, and negative two-account RLS tests as an additive Supabase migration. Keep the zero-dollar constraint and preserve local export as rollback.
