---
last_verified: 2026-09-06
verified_by: Codex concise-content, catalogue and botanical-tree integration
status: active — session-only study; durable cloud path dormant
---

# Current State

## Active product behavior

- Twogether remains a phone-first React/TypeScript/Vite PWA for Hiệp and Hoàng. The mandatory learning boundary is open recall → `Đã thử` → reveal → only `Nhớ`/`Quên`.
- The deployment now defaults to `VITE_STUDY_MODE=session`. It does not initialize Supabase, call FSRS, persist review/run events, calculate streak or show `Tiến độ`. Existing local/cloud history and the durable implementation remain untouched behind `VITE_STUDY_MODE=fsrs`.
- `Quên` adds a card ID to `twogether.session.forgotten.<learner>.<collection>`; `Nhớ` removes it. At the end of a pass, `Ôn lại … câu Quên` starts a finite repair pass containing only those IDs. This is `sessionStorage`: refresh in the same tab survives, closing the tab/window clears it, and nothing follows another device.
- The tree is the full-screen home. One solid botanical skeleton grows upward from the bottom root; the default canvas no longer mixes solid and dashed relation overlays. The complete DAG remains in data/the accessible table, and a node's `i` button opens its actual `Liên kết học thêm`. Phones start close enough to tap the central trunk, keep all zoom controls above navigation, and use `Vừa màn hình` when the learner wants the whole-tree overview.
- A deck node opens one centered, fixed-height flip card above a darkened/blurred tree. There is no `Tiếp tục` page, sidebar, checkbox list, card/body scroll or fixed black toast. Previous/next, swipe/drag, range jump and shuffle are available.
- The answer face has `Đáp án & vì sao` and `Tình huống mới`. Known keywords remain intact and clickable in prompt, answer, explanation, transfer prompt and transfer answer. `Dễ nhầm` is hidden but its authored field is preserved.
- `Thẻ` is one compact catalogue for all 170 built-in cards plus local cards. Search, collection/status filters and pagination make a card findable; only the question/metadata render in a row. Full content and publish/archive actions render only after `Sửa`.

## Content authority

- English Core v2 remains exactly 89 owner-approved cards in ten variable-size collections. Eighty stable IDs preserve old FSRS state for later durable-mode use; nine bridge IDs remain fresh.
- Empower A2 retains its immutable 81-card, 176-page source packet. Hiệp's fingerprinted 2026-09-04 manifest publishes 74 by scope; the exact-ID 2026-09-05 manifest records his later approval of all seven `coursebook-a2-vocab-*` cards. Runtime derives all 81 as published without changing the packet.
- Total built-in English content is therefore 170 published/studyable cards and zero pending true-lexeme records. This is a completed teachable backbone and coursebook layer, not a claim to contain all English.
- Thirty audited Core transfer tasks now use paired runtime revisions with a new analogous situation. One Empower directions answer now matches its school-to-library prompt. These revisions apply at the base-card boundary; historical v1 support cannot overwrite v2 answers or Human edits. Immutable source/approval packets remain unchanged.
- All 238 unique declared Empower terms resolve to structured Vietnamese glossary support, alongside the 25 original Core entries and 33 supplemental Core labels. Precise grammar terms are discovered across all five card regions; everyday vocabulary is linked when declared for that card. Whole-word matching prevents partial-word links.
- The versioned concise-answer revision replaces 41 verbose Core answers at runtime while preserving terminology and source packets. Durable preferences in `docs/CONTENT_STYLE_HIEP_HOANG.md` now define compact recall seeds, the true-lexeme-only review boundary, compact library behavior and causal-history cards.

## Dormant cloud path and rollback

- Supabase migrations, device pairing, RLS, idempotent review writes, server-derived streak and import logic remain in the repository but are not active or claimed live in session mode.
- Later reactivation is explicit: deploy with `VITE_STUDY_MODE=fsrs`, choose `VITE_SYNC_MODE=local` for same-browser durable data. Cloud first needs an additive content migration for all 81 Empower cards, then `CONNECT_SUPABASE.bat` and real two-profile security tests; its current seed still contains only the older 89-Core checkpoint.
- Never clear localStorage, delete Supabase events or mutate old FSRS state when switching modes.
- Budget remains USD 0/month; Cloudflare Free + Supabase Free only, with no paid upgrade authorized.

## Immediate Human path

1. Deploy and study the 170 published cards in session mode.
2. Use search/filter in `Thẻ`, then `Sửa`, when real study exposes unclear wording; do not change immutable source packets.
3. Put only future true new-word/new-phrase lexeme records into the Human review queue.
4. Reactivate FSRS/Supabase/streak only when Hiệp explicitly wants durable cross-device progress again.

## Evidence boundary

Read `60-Decisions/ADR-0022-concise-cards-botanical-tree-and-vocabulary-boundary.md` and `50-Evidence/concise-library-botanical-tree-2026-09-06.md`. Green local/static tests prove the current artifact contract, not live remote Supabase security or language mastery.
