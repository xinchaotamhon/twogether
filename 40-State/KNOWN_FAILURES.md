---
last_verified: 2026-09-08
verified_by: Codex Web Systems Core and project-memory audit
status: active
---

# Known Failures and Risks

## CF-001 — Claude snapshot blocked by security verification

- Symptom: public share shell loads, but the snapshot API/browser returns a Cloudflare challenge instead of conversation JSON.
- Impact: source-derived English groups and principle cards cannot be validated.
- Reproduction: open either URL from `docs/CLAUDE_SOURCE_STATUS.md` in the current non-authenticated runtime.
- Root cause: access condition/rate-limiting is unknown; do not claim a deeper cause.
- Disposition: direct URL failure remains contained; owner-pasted captures now unblock draft derivation, while raw attachments remain outside the repository.
- Regression gate: `source.provenance-not-invented` (content gate to add when imports exist).

## R-002 — Same-session “repeat until remembered” can become brute-force cramming

- Risk: immediate repetitions may inflate completion and weaken spacing.
- Control: interleave 2–4 cards, cap repair appearances, label unresolved cards, and return successful recalls to FSRS history.
- Revisit trigger: real study-week retention and learner burden evidence.

## R-003 — Sibling leaderboard can turn learning into social comparison

- Risk: rank rewards volume, not transfer or durable recall, and a missed day can shame a learner.
- Control: default cooperative goal, personal mastery, opt-in comparison only after Human review; never reset knowledge state with streak.
- Revisit trigger: both learners report that the comparison improves rather than harms practice.

## ENV-001 — Windows npm wrapper resolves to a missing user-prefix CLI

- Symptom: the `npm` shim resolves its prefix to `C:\Users\vhiep\AppData\Roaming\npm\node_modules\npm\bin\npm-cli.js`, which is unavailable in this runtime.
- Impact: plain `npm test`/`npm run build` cannot be used for verification here; the project itself is unaffected.
- Workaround: invoke the bundled CLI explicitly through `C:\Program Files\nodejs\node.exe` and `C:\Program Files\nodejs\node_modules\npm\bin\npm-cli.js`.
- Disposition: contained; do not change global user configuration from the project. Cloudflare's clean build environment should use its own npm installation.
- Evidence: `50-Evidence/source-capture-and-backend-review-2026-08-18.md`.

## GATE-001 — Generic secret scan rejected Supabase dependency prose

- Symptom: the first post-Supabase smoke run failed `app.p0-artifact-contract` because the bundled dependency contained the ordinary word “secret”.
- Impact: the artifact gate was too broad and produced a false failure; no credential was found in the bundle.
- Root cause: the scan treated generic vocabulary as a secret indicator instead of matching secret-bearing names or bearer values.
- Disposition: fixed by narrowing the regex in `tools/check_app_artifact.py`; the next cumulative run passed 11/11.
- Regression gate: `app.p0-artifact-contract` remains required and now checks the narrower, actionable patterns.

## R-004 — Browser-local history does not synchronize

- Risk: a learner opening Twogether in a different browser/device sees different review history and streak.
- Control: keep the UI truthful; do not claim sync from `.env.local`. ADR-0015 proposes one-time device pairing, RLS membership, idempotent event outbox, and server-derived streak.
- Required choice: one learner per browser/OS profile, or add a PIN/passkey/login factor for a shared browser.

## R-005 — AI scaffold wording is not Human-approved

- Risk: a secondary answer may accidentally reveal the main retrieval target or a glossary definition may be misleading.
- Control: all 80 records retain `ai_draft_unreviewed`; preview is explicit and browser-local, while card IDs, main answers, and FSRS remain unchanged.
- Revisit trigger: Hiệp approves the exact packet or reports revisions from real study.

## EXT-001 — One requested reference repository is unavailable

- Symptom: `https://github.com/jKrieger/FlashCardLearning` returned 404 on 2026-08-31.
- Control: no claims, code, or license assumptions were taken from it. Revisit only with an exact accessible repository identity.

## CONTENT-001 — Transfer answer appeared unrelated in the card library

- Symptom: the library displayed `transfer_answer` directly below the main `prompt` while omitting `transfer_prompt`; examples such as “My friend sent an email” looked like wrong answers to a different sentence.
- Impact: Human review cannot judge answer alignment and a learner may distrust otherwise correct material.
- Root cause: the preview routed only the transfer answer, not its owning prompt.
- Disposition: fixed by rendering the transfer prompt and answer as one inseparable region in both the study support and library review surfaces.
- Regression gates: `content.personal-style-contract` and `browser.p0-contract`.

## CONTENT-002 — Approved Core was not beginner-self-contained

- Symptom: many cards lead with several technical labels, some model answers are rubrics rather than worked examples, and many card records include their own node as a prerequisite.
- Impact: Hoàng may be unable to learn the material without first reading the source discussion; self-prerequisites do not create a real learning bridge.
- Disposition: fixed and superseded by Hiệp's exact 89-card v2 approval on 2026-09-01. Stable IDs preserve existing FSRS history; bridge cards use new IDs.
- Regression gates: `content.personal-style-contract` and `content.core-curriculum-contract`.

## UI-003 — Map legend overlapped the bottom navigation

- Symptom: the centered legend and fixed bottom navigation occupied the same bottom strip, hiding both copy and controls.
- Impact: the map instruction was hard to read and the interface looked unfinished.
- Root cause: both overlays used the same bottom anchor without collision ownership.
- Disposition: fixed by moving the legend to the top-left canvas corner and keeping the mastery summary top-right. The flashcard loop now opens in a separate overlay layer above the map and above neither navigation nor legend.
- Regression gate: `browser.p0-contract` compares legend and navigation bounding boxes on a phone viewport.

## UI-004 — Right-side study panel and toast blocked focused study

- Symptom: on desktop the flashcard sat against the right edge, required internal scrolling and a fixed black status bar crossed the answer controls.
- Disposition: fixed by ADR-0021. Study is now one centered, fixed-height flip-card overlay with a dimmed/blurred tree and inline status; front/back overflow and centering are browser-gated.
- Regression gates: `app.session-study-contract` and `browser.p0-contract`.

## R-006 — Session mode deliberately has no durable progress

- Risk: learners may expect `Quên`, FSRS or streak to follow another tab/device even though the owner temporarily disabled that path.
- Truthful boundary: only wrong-card IDs use `sessionStorage`; refresh in the same tab survives, closing the tab clears it, and Supabase/FSRS/streak are dormant.
- Rollback/exit: set `VITE_STUDY_MODE=fsrs`; use cloud authority only after the documented two-profile RLS tests. Never delete preserved local/cloud history.

## CONTENT-003 — Transfer prompt repeated the main situation

- Symptom: several `Thử chuyển sang tình huống mới` prompts repeated or lightly rephrased the main task, so they did not test transfer.
- Disposition: 30 audited Core cards use paired versioned base-card revisions with changed situations. One Empower directions answer is corrected separately. The durable authoring rule rejects repeated scenarios.
- Regression gates: `content.learning-support-contract` and `browser.p0-contract`.

## R-007 — Dormant Supabase seed trails the session knowledge tree

- Risk: the prepared cloud seed still represents the last verified 89-card Core checkpoint, while the active session/local tree has 81 Empower and 100 Web Systems cards beyond that seed.
- Control: Supabase is not initialized in current session mode, so no false cloud write occurs. Before any `VITE_STUDY_MODE=fsrs` + `VITE_SYNC_MODE=cloud` deployment, create an additive, provenance-preserving seed/migration for the then-current approved content and rerun two-profile RLS/conflict tests.
- Do not overwrite remote cards or review history merely to make counts match.

## CONTENT-004 — Declared glossary terms were silently dropped

- Symptom: present simple, comparative and other A2 labels had no clickable help because the mapper filtered unknown labels out.
- Disposition: a 238-term source-matched glossary supplies definitions/examples; unresolved labels now fail loudly. Thirty-three supplemental Core labels and automatic grammar-label detection cover missing old references. Common vocabulary is linked only when declared to avoid noisy or contextually false annotations.
- Regression: `content.empower-a2-review-contract`, `src/empowerCurriculum.test.ts`, `src/glossary.test.ts`, and whole-word rendering tests in `src/GlossaryHelp.test.tsx`.

## CONTENT-005 — Historical support overwrote current answers

- Symptom: study spread the old v1 support record over each current card, potentially replacing the approved v2 transfer answer or a Human edit.
- Disposition: audited paired revisions now enter at the base-card boundary; workspace edits take precedence and study renders that merged card unchanged.
- Regression: `src/approvedCurriculum.test.ts` and `content.learning-support-contract` preserve v2/revision authority and prohibit the old current-card overlay.

## UI-005 — A whole-tree phone view made cards too small, while a close view leaves distant branches off-screen

- Reproduction: fitting every branch into 360×640 makes node text and tap targets tiny; starting near readable scale necessarily puts distant leaves outside the viewport.
- Disposition: phones now open at a readable/tappable scale around the central trunk. The learner can pan naturally or press `Vừa màn hình` for the full overview, then zoom into another branch. All three controls stay above navigation; the phone minimap is hidden because it duplicated the overview and covered the root.
- Regression: `e2e/p0.spec.ts` gates initial node size and control/navigation non-overlap. `e2e/card-content-fit.spec.ts` uses the real `Vừa màn hình` control before opening distant branches at 360×640.

## CONTENT-006 — A source chapter label was mistaken for a new-word review type

- Symptom: seven mechanism/usage cards from an Empower section named `Vocabulary Focus` remained in an item-by-item review panel even after Hiệp repeatedly said only actual new words should require review.
- Root cause: runtime classification used the `coursebook-a2-vocab-*` ID prefix/source section instead of the card's learning target.
- Disposition: fixed by Hiệp's exact seven-ID approval manifest and ADR-0022. All 81 Empower cards are published from the unchanged source packet. Future advance review is reserved for explicit lexeme records (new word/phrase form, sense, pronunciation or use), not source headings.
- Regression: `content.empower-a2-review-contract`, `src/empowerCurriculum.test.ts` and the compact-library browser test.

## CONTENT-007 — Main answers were too long to retrieve reliably

- Symptom: many correct Core answers mixed the recall target, mechanism and multiple examples into one paragraph.
- Impact: the learner could understand the reveal but could not form a stable, honestly gradable memory target.
- Disposition: 41 owner-directed runtime overrides now use compact recall seeds while preserving technical keywords; deeper reasoning remains in `explanation`. The immutable approved source packet is unchanged.
- Regression: `src/conciseAnswers.test.ts` and `content.personal-style-contract` validate the versioned revision; Human study feedback still outranks a mechanical word count.

## UI-006 — The tree and card library exposed too much at once

- Symptom: solid and dashed DAG edges crossed the canvas, while the card page rendered large answer/transfer previews for many cards.
- Impact: the map did not read as one tree and an individual card was hard to find or edit.
- Disposition: the canvas now renders one solid primary memory-tree skeleton and moves other semantic relations behind `Liên kết học thêm`. The library is searchable, filterable and paginated; answer/explanation/transfer/actions render only after `Sửa`.
- Regression: layout unit tests plus `browser.p0-contract` cover the single-edge language, relation inspector and compact edit-on-demand catalogue.

## MEMORY-001 — Stable rules were mixed with dated state and correction history

- Symptom: the authoring/style/roadmap documentation repeated temporary counts, runtime modes and dated correction narratives, while the JSON example omitted `transfer_answer` even though the prose required it.
- Impact: a later AI could follow stale numbers, miss the paired-transfer schema or spend context reconstructing which statements were durable.
- Disposition: `CONTENT_AUTHORING.md` now requires both transfer fields; the style guide retains reusable rules only; the roadmap retains expansion principles only. Counts, modes and immediate work live in `40-State/CURRENT_STATE.md`/`NEXT_ACTIONS.md`; concrete incidents live here and Git retains chronology. `START_HERE.md` was already correctly routing volatile state and was not duplicated.
- Regression: `foundation.memory-routing` plus the content-specific gates.

## CONTENT-008 — Subject names were treated as unexplained first-level roots

- Symptom: `English` and a future `React` branch sat directly below `Bản chất chung`, which grouped topics but did not tell the learner what transferable idea joined them.
- Risk: forcing physics above every field would replace one shallow taxonomy with a false prerequisite.
- Disposition: ADR-0023 adds a reusable system lens—representation, transformation, state/identity/time, boundary/contract, constraints/trade-offs and feedback/evidence. English and Web Systems attach structurally to honest anchors while other valid relations remain `applies_to` links in the DAG inspector. Physics may later be an application, not a fabricated universal ancestor.
- Regression: `src/knowledgeFramework.test.ts`, `src/knowledgeTreeLayout.test.ts` and `content.web-systems-core-contract`.

## CONTENT-009 — Browser expectations lagged an additive runtime composition

- Symptom: after the AI Agent Core packet was composed, browser migration/content-fit tests still expected the previous 286-card/32-collection composition; the phone fit test also tried to click a distant React Flow action as though the old canvas width were unchanged.
- Impact: the product build and card content were valid, but the cumulative browser gate could not certify the new composed artifact.
- Root cause: the tests encoded a historical effective count and relied on viewport actionability for a geometry-only card-fit loop.
- Disposition: updated only the legitimate expected migration count (38 collections), current visible counts (334 cards), and the content-fit harness's collection-start dispatch; the P0 map test remains the viewport-accessibility check. The production UI, source packets, approval boundaries and learner data were unchanged.
- Regression: `browser.p0-contract` passes on the composed artifact; future additive card packets must update evidence-backed test fixtures in the same checkpoint.

## CONTENT-010 — Existing English lexeme review packets appeared as an empty queue

- Symptom: filtering `Thẻ` by `Chờ duyệt` returned no rows, and the management summary displayed `0 từ mới thực sự chờ duyệt`.
- Root cause: the UI hard-coded zero and only searched the composed study-card array; the two immutable item-level lexeme packets were deliberately excluded from study cards but had not been separately projected into the library.
- Disposition: the library now composes their 15 + 4 = 19 records as a separate, read-only, paginated review list and derives the visible count. It does not turn a lexeme into a `Card`, add it to a collection/map, export it as study content or approve/publish it. The review packets and approval manifests remain unchanged.
- Regression: `src/vocabularyReview.test.ts`, the vocabulary assertions in `e2e/p0-learning-features.spec.ts`, `content.empower-a2-review-contract`, and cumulative receipt `20260913T151407Z-c3817842`.
