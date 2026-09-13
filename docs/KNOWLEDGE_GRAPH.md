# Knowledge Map and Prerequisite DAG

## Why a DAG, not a strict tree

A strict tree forces every concept to have exactly one parent. English and principle knowledge often reuse foundations, so the data model uses a directed acyclic graph (DAG) and the UI renders a comfortable tree-like map for a selected root. A card may belong to one primary node while referencing several prerequisite or related nodes.

The graph is a navigation and sequencing aid, not an ontological claim. Cycles are rejected for `prerequisite` edges; non-prerequisite relations may be many-to-many.

## Root-first completeness contract

Before adding a requested subject, audit the same six questions recorded in
`50-Evidence/common-principles-coverage-2026-09-13.json`: representation,
transformation, state/identity/time, boundary/contract,
constraints/trade-offs, and feedback/evidence. Objective and uncertainty are
cross-cutting questions inside those lenses, not a reason to invent a fake
universal school-subject prerequisite.

“Complete” means that the subject has a named observable root, legitimate major
branches, mechanism/boundary/transfer evidence, provenance and an explicit
partial/unproven boundary. It never means that a card count, a plan-only lab or
one successful example proves fluency, contest readiness or agent safety.

Use one visual `primary_anchor` for a domain and retain the other honest links
as `applies_to` or other typed relations. A subject may share a lens with
another subject without becoming its prerequisite. Future AIs must complete
the root/branch coverage matrix and focused gate before writing leaf cards.

## Node model

- `root`: the learner’s north-star domain (for example, “English” or “Principles”).
- `trunk`: foundational mechanism or vocabulary.
- `branch`: a coherent subdomain.
- `leaf`: a concrete application or production skill.

Each node has a stable ID, title, short purpose, epistemic status, source references, and a Human maintainer. A node’s progress is derived from its cards, not manually typed as a confidence claim.

## Edge types

- `prerequisite`: learn A before B; must remain acyclic.
- `part_of`: taxonomy/navigation only.
- `contrasts_with`: common confusion to test.
- `applies_to`: transfer context.
- `example_of`: concrete instantiation.

## Principle learning ladder

For every principle worth retaining, author at least one card at each applicable rung:

```text
principle -> mechanism -> boundary/counterexample -> novel transfer
```

“I remember the sentence” is weaker than “I can explain the mechanism and choose it in a new situation.” A branch can show `introduced`, `in repair`, `stable`, or `transfer-tested`; it should not unlock only because a learner clicked through every card.

## Unlock and progress rules

- A node is recommended when its prerequisites are introduced or when the learner explicitly chooses to preview it.
- A prerequisite is considered durable only when its due cards have healthy predicted recall and at least one transfer card has been attempted; exact thresholds are configuration, not universal truth.
- Never hide the full map behind a game lock. Show why a branch is recommended and allow deliberate preview.
- Render the active path on mobile as a vertical map; provide a keyboard-accessible list/table alternative for the same graph.

## Universal-root tree presentation (P0)

The data model remains a DAG: a concept may have several legitimate prerequisites, and the exact edge list is still available in the accessible table. The runtime map adds a virtual UI-only root named `Hiểu để dự đoán và hành động`, then a reusable system trunk with principle branches for representation, transformation, state/identity/time, boundaries/contracts, constraints/trade-offs and feedback/evidence. Subjects attach below the principle that gives them the clearest first memory anchor; additional honest relations remain inspectable cross-links.

Actual nodes are grouped by their existing kind, then projected into deterministic centered layers. A lazy-loaded React Flow viewport renders the projection with drag-to-pan, wheel/pinch zoom and `+`/`−`/fit controls; desktop also has a minimap, while phone hides it so it cannot cover the root or bottom navigation. Phones start close enough for a central node to be readable/tappable and use `Vừa màn hình` for the whole-tree overview. Cards cannot be dragged, connected, or deleted on the canvas. A node owning a collection is a real button: activating it opens the flashcard loop in an overlay while the tree stays in place. Extra collections sharing a knowledge root receive virtual collection nodes so no deck becomes unreachable.

React Flow is presentation only. Stable node/edge IDs, multi-parent relations, cycle rejection, progress calculation, and the exact accessible table remain project-owned. The virtual root and shared-principle framework aggregate the whole collection and are never learning cards. Framework nodes are presentation-owned and deterministic; content nodes/cards remain provenance-owned. A heavier automatic layout engine is deferred until observed overlap or crossing problems justify its cost.

## Map-first home and upward growth

The default home projection places the virtual universal root at the bottom and grows upward: **mục tiêu hiểu → mô hình hệ thống → nguyên lý chung → miền áp dụng → cơ chế → lá/bộ học**. There is no separate study page or multi-collection focus list: one node starts one real collection, and the flashcard panel can be closed without losing the map position. The number of cards in a collection is not fixed.

As of ADR-0022, the renderer chooses one deterministic incoming `part_of` or `prerequisite` relation as the node's **primary memory anchor**. All primary anchors use one calm solid botanical line; parents are centered over descendant leaves so a branch visibly forks instead of becoming a horizontal strip. The line means “this idea grows from this anchor on the memory tree”, not that the DAG has only one semantic edge type.

Every non-selected legitimate relation remains in the data and accessible table. It is hidden from the default canvas to prevent a web of dashed/solid lines; pressing `i` on a node opens `Liên kết học thêm` and names the actual relation (`nền nên học trước`, `mọc từ`, `đối chiếu`, `áp dụng`). Adding or moving a legitimate edge may therefore reflow the presentation without changing card IDs or learner history.

Coursebook-derived usage cards can sit as the studyable leaf `Từ vựng trong
ngữ cảnh` beneath `Lexicon as a Network`; a source heading does not by itself
make a card a true-lexeme review item. Current publication totals and review
status are owned by `40-State/CURRENT_STATE.md` and the exact manifests.

Web Systems is one end-to-end domain, not seven disconnected technology roots. Its graph follows browser/representation → JavaScript/state/event → HTTP boundary → Node/Express → MongoDB → response/rendered feedback. React, CSS, Bootstrap and MongoDB keep their own branches, while integration nodes depend on several of them. Physics may later connect as another application of modeling, constraints and evidence; it is not declared as a prerequisite of language or software.
