# Next AI Handoff

Continue from the repository, not chat memory. Read `START_HERE.md` and its full order first. Hiệp owns the project; Hoàng is the second learner.

## Current baseline

- ADR-0022 is active and retains ADR-0021's session-mode boundary. The default `VITE_STUDY_MODE=session` must not initialize Supabase, call FSRS, write durable reviews/runs or calculate/show streak. Only wrong-card IDs live in learner/deck-scoped `sessionStorage`; refresh in one tab survives and closing the tab clears them.
- Do not delete the dormant durable code or history. `VITE_STUDY_MODE=fsrs` explicitly restores it later; cloud still needs an additive seed/migration for all 81 approved Empower cards, owner activation, plus real two-profile RLS/conflict tests. The existing prepared seed is the older 89-Core checkpoint.
- Home is one full-screen bottom-root tree. The renderer draws only one solid primary botanical skeleton; secondary DAG relations remain in data/the accessible table and appear on demand through `Liên kết học thêm`, not as dashed canvas clutter. Phones intentionally open closer around the central trunk for tappable nodes; preserve unobstructed zoom controls and the `Vừa màn hình` route to the complete overview.
- Activating a studyable node opens a centered, fixed-height flip card above a darkened/blurred map. Preserve previous/next, swipe/drag, arbitrary range jump and shuffle. There is no separate `Tiếp tục` page, sidebar, checkbox list, scrollable card or black toast.
- The mandatory boundary remains prompt → `Đã thử` → reveal → only `Nhớ`/`Quên`. The back face has `Đáp án & vì sao` plus `Tình huống mới` with a worked answer.
- Read `docs/CONTENT_STYLE_HIEP_HOANG.md` before touching content. `model_answer` is a compact recall seed; keep precise clickable terminology and move depth to `explanation`. Do not display `Dễ nhầm`, but do not erase its source field.
- A transfer prompt must use a genuinely different analogous situation. Thirty audited Core failures are corrected by `content/revisions/english-core-transfer-novelty-v3.json`; Empower has one paired directions correction. These apply to base cards before workspace edits, never as a historical support overlay on the current study card.
- `content/revisions/empower-a2-glossary-v1.json` covers all 238 declared source terms; `english-core-terminology-v1.json` adds 33 Core labels. Preserve exact glossary resolution and whole-word boundaries.
- English Core v2 remains exactly 89 owner-approved cards. Both fingerprinted Empower manifests jointly publish all 81 source cards; the later one lists the exact seven Vocabulary Focus IDs Hiệp approved. Total current English study content is 170 cards and zero pending true lexemes.
- The immutable Empower packet and both approval manifests are inseparable provenance. Never rewrite its original review records or misdescribe the source chapter title as the future lexeme-review policy.
- `content/revisions/concise-model-answers-v1.json` supplies 41 owner-directed compact Core answers. Apply it at the base-card boundary before local edits; do not shorten mechanically or remove technical keywords.
- `Thẻ` is one compact searchable/filterable/paginated catalogue. Do not reintroduce full answer/transfer previews into each row; full content and destructive actions appear only after `Sửa`.
- Notifications remain off. The zero-cost personal deployment constraint remains absolute. Do not spend money or enable paid Supabase/Cloudflare features without a new explicit owner decision.

## Next bounded work

1. Let Hiệp deploy and study the 170 cards; capture concrete wording/content failures from real use.
2. Put only future true word/phrase lexeme records into advance item review; source-linked non-lexeme knowledge follows Hiệp's standing policy and project gates.
3. Reactivate durable FSRS/Supabase/streak only after a new explicit Hiệp request; then apply `supabase/README.md` and complete the remote security gates.
4. Expand pronunciation, vocabulary, comparison and causal history as connected branches based on real learning need. Build React later as a separate domain branch with authoritative sources.

## Do not do

- Do not turn session judgments into permanent progress, claim cross-device persistence, or clear old local/cloud history.
- Do not revert to the horizontal module strip, dashed/solid overlay web, a right-side study panel, a scrollable card, a separate study page or a visible misconception block.
- Do not remove technical terms to make cards easier; attach compact glossary help.
- Do not detach transfer answers from their exact new prompts or call repeated scenarios “transfer.”
- Do not silently publish a future true lexeme, spend money, request notification permission on load, expose environment values or weaken learner isolation.
