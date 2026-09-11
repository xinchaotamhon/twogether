---
last_verified: 2026-09-11
verified_by: Codex authoring-memory guardrails and Luna execution handoff
status: active — session-only study; durable cloud path dormant
---

# Current State

## Active product behavior

- Twogether remains a phone-first React/TypeScript/Vite PWA for Hiệp and Hoàng. The mandatory learning boundary is open recall → `Đã thử` → reveal → only `Nhớ`/`Quên`.
- The deployment now defaults to `VITE_STUDY_MODE=session`. It does not initialize Supabase, call FSRS, persist review/run events, calculate streak or show `Tiến độ`. Existing local/cloud history and the durable implementation remain untouched behind `VITE_STUDY_MODE=fsrs`.
- `Quên` adds a card ID to `twogether.session.forgotten.<learner>.<collection>`; `Nhớ` removes it. At the end of a pass, `Ôn lại … câu Quên` starts a finite repair pass containing only those IDs. This is `sessionStorage`: refresh in the same tab survives, closing the tab/window clears it, and nothing follows another device.
- The tree is the full-screen home. One solid botanical skeleton grows upward from `Hiểu để dự đoán và hành động` through a reusable system lens: representation, transformation, state/identity/time, boundary/contract, constraints/trade-offs and feedback/evidence. English and Web Systems attach below honest principle anchors rather than appearing as unexplained roots. The complete DAG remains in data/the accessible table, and a node's `i` button opens its actual `Liên kết học thêm`.
- A deck node opens one centered, fixed-height flip card above a darkened/blurred tree. There is no `Tiếp tục` page, sidebar, checkbox list, card/body scroll or fixed black toast. Previous/next, swipe/drag, range jump and shuffle are available.
- The answer face has `Đáp án & vì sao` and `Tình huống mới`. Known keywords remain intact and clickable in prompt, answer, explanation, transfer prompt and transfer answer. `Dễ nhầm` is hidden but its authored field is preserved.
- `Thẻ` is one compact catalogue for all 270 built-in cards plus local cards. Search, collection/status filters and pagination make a card findable; only the question/metadata render in a row. Full content and publish/archive actions render only after `Sửa`.

## Content authority

- Stable authoring memory now defines one card as exactly one simple, direct and clear retrieval question, with one matching compact answer and one genuinely new single-question transfer pair. Technical keywords remain intact and use on-demand glossary annotations.
- `docs/AI_AUTHORING_ACCEPTANCE_TEST.md` provides a cold-start rubric before a new AI is trusted to author/promote content. The checkpointed remaining programme is `80-Handoffs/LUNA_CONTENT_COMPLETION_PROMPT.md`; it delegates full-card audit, English/speaking/vocabulary, Web/Cursor readiness and official-source AI-agent research without changing the active study mode.
- Stage 1 of the Luna programme is complete: `tools/check_authoring_memory.py` now gates the routed authoring contract, one-question rubric, single volatile-state owner and active-handoff boundary. The deterministic check passes; a genuine blind fresh-AI score remains unobserved.
- Stage 2 of the Luna programme is complete: `tools/audit_effective_cards.py` composes the post-approval/post-revision runtime and reports 270 cards, 31 nodes, 39 edges and 27 collections with 0 blockers and 0 unresolved pair corrections. The explicit prerequisite graph is acyclic and all collection partitions/glossary IDs resolve. An additive `empower-a2-graph-boundary-v1` revision removes the owning node from the 81 Empower cards' prerequisite lists without changing the immutable packet. The machine report retains 198 review-only heuristic warnings with explicit rationales; no semantic mastery or full-English claim follows from a green deterministic audit. Final cumulative smoke receipt `20260911T140907Z-8dfbb17d` passes all 19 enabled smoke gates, including the browser contract.

- Stage 3 and the ordered vocabulary checkpoint are complete as an evidence/review boundary: `50-Evidence/english-coverage-matrix-2026-09-11.json` audits 25 required English topics as 14 covered, 10 partial and 1 not covered; `content/reviews/speaking-production-corrections-v1.json` derives 21 review-only records covering 28 issue labels from the Human country/jobs/personality input; and `content/reviews/common-vocabulary-item-review-2026-09-11.json` holds 15 individually reviewable true lexemes. No speaking record or lexeme queue item is published, no new runtime card is added, and no raw private input is stored. Focused receipt `20260911T143114Z-3d1ce6c8` passes the Stage 3 contract; cumulative smoke receipt `20260911T143150Z-6f2227d9` passes all 20 enabled smoke gates. The matrix explicitly leaves reported speech as a later branch and does not claim full-English, pronunciation or speaking mastery.

- English Core v2 remains exactly 89 owner-approved cards in ten variable-size collections. Eighty stable IDs preserve old FSRS state for later durable-mode use; nine bridge IDs remain fresh.
- Empower A2 retains its immutable 81-card, 176-page source packet. Hiệp's fingerprinted 2026-09-04 manifest publishes 74 by scope; the exact-ID 2026-09-05 manifest records his later approval of all seven `coursebook-a2-vocab-*` cards. Runtime derives all 81 as published without changing the packet.
- Total built-in English content remains 170 published/studyable cards, while 15 true-lexeme records wait in item-level review and none is published from that queue. This is a completed teachable backbone and coursebook layer, not a claim to contain all English.
- Web Systems Generative Core v1 contributes 100 immediately studyable, non-lexeme cards in nine variable-size collections: Web contracts 8, JavaScript 18, CSS 13, Bootstrap 6, React 20, Node 7, Express 8, MongoDB 10 and full-stack integration 10. The immutable 100-card packet remains `review`; a SHA-256-bound owner/standing-policy manifest derives published runtime records without rewriting provenance.
- Web content is pinned to Bootstrap 5.3, Express 5, the official MongoDB Node driver model and the current public React Learn contract. Mongoose, Axios, React Router and JWT are deliberately outside Core until a real rubric requires them.
- Stage 5 Web readiness is complete as an evidence/planning checkpoint: `50-Evidence/web-systems-readiness-matrix-2026-09-11.json` audits 11 stack areas as 1 covered and 10 partial, while `50-Evidence/web-systems-lab-plan-2026-09-11.json` defines six local, synthetic-data, plan-only labs. The current Web foundation supports beginning guided labs; it does not yet support confident approval of Cursor-generated code because generated-diff review, fault injection, observability and full trust-boundary tests remain unimplemented. Focused receipt `20260911T144647Z-56ac7768` passes `content.web-systems-readiness-contract`; cumulative smoke receipt `20260911T144840Z-8dd6a4db` passes all 21 enabled smoke gates.
- Stage 6 AI-agent research and placement is complete as a review-only checkpoint: `50-Evidence/ai-agent-source-comparison-2026-09-11.json` compares the five required official sources (Microsoft, Anthropic, OpenAI, Model Context Protocol and OWASP); `content/reviews/ai-agent-resource-adoption-review-2026-09-11.json` leaves all five in `candidate_not_adopted`; and `content/reviews/ai-agent-curriculum-graph-v1-2026-09-11.json` places 12 mechanism nodes in an acyclic 22-edge/6-collection review graph. `50-Evidence/ai-agent-lab-plan-2026-09-11.json` defines 10 local synthetic, credential-free plan-only labs. No AI-agent cards, runtime nodes, dependencies, learner data, cloud setting or deployment changed. Final focused receipt `20260911T151046Z-0264d723` passes the Stage 6 contract; final cumulative smoke receipt `20260911T151100Z-6656aca3` passes all 22 enabled smoke gates, including the browser contract.
- Thirty audited Core transfer tasks now use paired runtime revisions with a new analogous situation. One Empower directions answer now matches its school-to-library prompt. These revisions apply at the base-card boundary; historical v1 support cannot overwrite v2 answers or Human edits. Immutable source/approval packets remain unchanged.
- All 238 unique declared Empower terms resolve to structured Vietnamese glossary support, alongside 25 original Core entries, 33 supplemental Core labels and 83 published Web Systems terms. Precise terms are clickable across all five card regions; everyday vocabulary is linked only when declared. Whole-word matching prevents partial-word links.
- The versioned concise-answer revision replaces 41 verbose Core answers at runtime while preserving terminology and source packets. Durable preferences in `docs/CONTENT_STYLE_HIEP_HOANG.md` now define compact recall seeds, the true-lexeme-only review boundary, compact library behavior and causal-history cards.

## Dormant cloud path and rollback

- Supabase migrations, device pairing, RLS, idempotent review writes, server-derived streak and import logic remain in the repository but are not active or claimed live in session mode.
- Later reactivation is explicit: deploy with `VITE_STUDY_MODE=fsrs`, choose `VITE_SYNC_MODE=local` for same-browser durable data. Cloud first needs an additive content migration for the 81 Empower plus 100 Web Systems cards, then `CONNECT_SUPABASE.bat` and real two-profile security tests; its current seed still contains only the older 89-Core checkpoint.
- Never clear localStorage, delete Supabase events or mutate old FSRS state when switching modes.
- Budget remains USD 0/month; Cloudflare Free + Supabase Free only, with no paid upgrade authorized.

## Immediate Human path

1. Deploy and study any of the 270 published cards in session mode; start with Web contracts/JavaScript before framework-specific branches when the contest is near.
2. Use search/filter in `Thẻ`, then `Sửa`, when real study exposes unclear wording; do not change immutable source packets.
3. Review the 15-item vocabulary queue one lexeme at a time; do not infer approval from a mechanism card that uses a term in an example.
4. Reactivate FSRS/Supabase/streak only when Hiệp explicitly wants durable cross-device progress again.

## Evidence boundary

Read `60-Decisions/ADR-0023-universal-principles-and-web-systems-core.md`, `50-Evidence/web-systems-core-and-universal-tree-2026-09-08.md`, and the dated Stage 3 matrix/review packets. Green local/static tests prove the artifact and content contracts, not live remote Supabase security, real contest coding ability, pronunciation/intelligibility, speaking ability or long-term mastery.
