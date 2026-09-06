# Concise answers, compact library, and botanical tree — 2026-09-06

## Owner decisions captured

Hiệp explicitly approved all seven existing `coursebook-a2-vocab-*` cards for immediate study and clarified that only **true new words or phrases** require advance item review going forward. He also directed that model answers be clear, simple and short enough to retrieve, while retaining precise technical terms; the card library must stay compact until `Sửa` is pressed; the map must read as one branching tree; and historical cards are useful when they explain a causal development rather than isolated trivia.

ADR-0022 records assumptions, objections, authorization, cost, gates and rollback. The immutable Empower packet was not rewritten. Its SHA-256 remains `d6488abe34c4416e32ca1cd3ce9a16e97765d22a8cbdc5e31349c4dcf41e1af5`; the exact seven-ID approval is `content/reviews/empower-a2-vocabulary-focus-owner-approval-2026-09-05.json`.

## Resulting artifact

- Runtime now publishes 89 English Core cards plus all 81 Empower A2 cards: **170 studyable cards**, with zero pending true-lexeme records.
- `content/revisions/concise-model-answers-v1.json` supplies 41 targeted answer replacements without mutating either source packet. Across all 170 resulting answers, a reproducible whitespace-word audit changed mean/median/p90/max from `39.7/39/53/73` to `33.6/33/44/47`; no answer remains above 55 words. Thirteen remain above 45 because their prompt needs a worked contrast or production answer. This is a review signal, not a mechanical word cap.
- The main map draws one bottom-root, solid botanical skeleton. One legitimate `part_of` or `prerequisite` becomes each node's visual memory anchor. Every other DAG relation remains in source data, the screen-reader table and the node's on-demand `Liên kết học thêm` panel.
- On phones, the first view is intentionally closer to the central root/trunk so nodes are tappable; `Vừa màn hình` restores the whole-tree overview. Zoom controls are kept above the bottom navigation and the obstructing phone minimap is hidden.
- `Thẻ` is one 170-card catalogue with search, collection/status filters and pagination. Rows contain only question plus compact metadata. Answer, explanation, transfer content, publishing and archival enter the UI only after `Sửa`; management/import/export is collapsed by default.
- The durable authoring rules were updated in `docs/CONTENT_STYLE_HIEP_HOANG.md`, `docs/CONTENT_AUTHORING.md`, `docs/KNOWLEDGE_GRAPH.md`, `docs/COLLECTIONS_AND_AUTHORING.md`, the expansion roadmap, current state and next-AI handoff.

Two fresh, independent audits informed the change: a concise-answer audit produced the versioned 41-card patch and identified multi-focus prompts that should not be shortened mechanically; a tree/library UX audit identified the dashed/solid relation web and always-expanded card bodies as the primary comprehension problems. Final integration and verification remained with the main agent.

## Verification

- Unit suite: **16 files, 44/44 tests passed** after the final phone-map adjustment.
- Production build: passed; 272 modules transformed.
- Playwright against installed Chrome: **19/19 browser tests passed**, including 360×640 and 1366×768 longest-content fit, phone no-page-scroll, readable/tappable initial phone node, unobstructed zoom controls, 170-card compact catalogue, exact seven-card publication, attempt-before-reveal and session repair behavior.
- Focused contracts passed: published English Core, 81-card Empower publication, concise-answer revision, app artifact and session-study boundaries.
- Dependency audit: **0 vulnerabilities**.
- Final cumulative smoke receipt: **`20260906T025257Z-fdc0669f` — 16/16 passed**. Its browser log records the 19/19 run on the updated gate registry.
- Manual screenshot inspection used Chrome at 1440×900 and 390×844. It caught the too-distant first phone view and controls/minimap collision that the earlier assertions missed; both were corrected before the final receipt.

An intermediate smoke run failed because one checker still expected service-worker cache `v3` after the intentional `v4` bump. The checker was updated to the real publication invariant and the complete suite was rerun green. An intermediate phone content-fit test then exposed an offscreen branch after the closer default zoom; it now exercises the real `Vừa màn hình` path instead of force-clicking an invisible node.

## Honest boundary and rollback

The active default remains session-only. This evidence does **not** claim live Supabase sync, FSRS scheduling, streak, cross-device persistence or language mastery. The dormant cloud seed still represents the older 89-Core checkpoint and needs an additive 81-card migration plus real two-profile RLS tests before cloud reactivation.

Rollback by reverting the implementation commit; do not alter immutable source/review packets, local Human revisions, old FSRS state or Supabase events. Individual wording failures found during study should supersede only that card's answer override or become a local edit with the same stable ID.
