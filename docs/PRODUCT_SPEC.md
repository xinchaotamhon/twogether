# Product Contract

## Temporary active study override — 2026-09-04

The current default build is intentionally simpler than the durable target below. A deck opens as one centered, non-scrolling flip-card frame over a dimmed tree. Learners can go backward/forward, drag or swipe, jump to any position and shuffle. `Nhớ`/`Quên` update only a per-learner, per-deck wrong-card list in `sessionStorage`; Supabase, FSRS, streak, durable runs and the Progress page are inactive. Existing history and implementation remain preserved behind `VITE_STUDY_MODE=fsrs`.

The answer face has two compact pages: main answer plus mechanism, and a genuinely new but structurally related transfer situation plus its worked answer. Known technical words remain in the text and are clickable in every section. The misconception field remains in data but `Dễ nhầm` is not displayed.

## Intended outcome

Hiệp and Hoàng should build durable understanding from first principles across English, Web Systems and later domains. A successful slice lets either learner answer a fresh prompt in their own words, explain why, identify a boundary or counterexample, and apply the idea to a new situation more reliably after a week—not merely finish a lesson or recognize a choice.

The owner-pasted Claude captures supply two historical source layers: English foundations and React principles. Their direct share URLs remain inaccessible to this runtime, so the app uses the hashed owner captures. English Core v2 has an exact Human approval manifest; the Claude-derived React drafts retain their own `draft`/`review` status. Independently sourced Web Systems content follows its separate approval authority, whose current facts are owned by `40-State/CURRENT_STATE.md`. See `docs/CLAUDE_SOURCE_STATUS.md`.

## MVP scope

- Two allowlisted accounts: Hiệp and Hoàng.
- Shared concept map and card content; isolated review state, streak, settings, and private notes.
- Open-ended prompt → optional clickable glossary → learner attempt → reveal model answer/explanation and a matching worked transfer example → `Nhớ` or `Quên`.
- FSRS-6 scheduling with a same-session repair loop for `Quên`.
- Add/edit/archive cards with provenance, concept node, prerequisites, card type, model answer, misconception, and transfer cue.
- Map view showing trunk, branches, prerequisites, due cards, and durable mastery.
- Home view led by the full-screen knowledge map. Clicking a studyable node opens the flashcard loop on top of the map; there is no separate study page or multi-deck checkbox list.
- Installable PWA shell, responsive phone-first UI, offline read-only shell and safe local queue for the current session.

## Explicit non-goals for MVP

- No multiple-choice as the core assessment.
- No public registration, social feed, chat, or global leaderboard.
- No card publication without a recorded owner decision or the owner's narrowly defined standing policy. True new lexemes still require item-level Human approval.
- No promise that a perfect “tree” captures the whole English language or all principles.
- No push notifications until the opt-in, HTTPS, server delivery, and unsubscribe path are tested.
- No automatic scoring of nuanced free-text answers; self-grade remains explicit unless a later reviewed evaluator is added.
- Cloudflare deployment is a target constraint, not part of this local planning pass. The first release must pass the deployment and no-secret gates described in `docs/ARCHITECTURE.md`; custom domains and push delivery can follow after the study loop is proven.

## Study loop

1. Select a due card from the learner’s queue, prioritizing overdue reviews before new cards.
2. Show the prompt and concept breadcrumb. Clickable glossary terms may explain essential vocabulary without counting as an attempt or revealing the main answer.
3. Require an attempt action (`Đã thử`) before reveal. The attempt may be mental, spoken, typed, or written privately; the app records only the attempt kind by default.
4. Reveal a concise model answer and why it works, then the transfer prompt with its own worked answer on the second answer-face tab. Keep misconceptions in source/revision data, but do not render a separate `Dễ nhầm` block in the active session UI.
5. Learner presses `Nhớ` or `Quên`.
6. `Quên` moves to the repair queue and is shown again after intervening cards, with a bounded cap per session. `Nhớ` passes the result to FSRS.
7. Show the next due interval in plain language, never as a promise of certainty.

## Card families

Each important concept should be represented by a small bundle, not one overloaded card:

- Core recall: “Explain X in your own words.”
- Mechanism: “Why does X produce Y?”
- Contrast: “How is X different from its nearest confusion?”
- Boundary: “When would X fail or not apply?”
- Application: “Given this new situation, what would you do and why?”
- Production: “Use the idea to produce a sentence, explanation, or action.”

The author may choose fewer cards for a tiny concept, but must not hide a definition-only card behind a mastery percentage.

## Progress and motivation

The primary progress signal is durable mastery by concept and branch: cards with sufficient FSRS stability and current predicted recall, plus recent transfer-card performance. Supporting signals are due queue completion, study minutes, and a consistency calendar.

Use a personal streak with a forgiving rest/recovery state. For siblings, default to a cooperative weekly goal (both contribute to growing the same map). If an opt-in comparison is later added, rank consistency or mastery bands with a tie-safe display, never raw total cards or repeated repair attempts. Never reset learning progress because a streak broke.

## Acceptance evidence

- Machine-verifiable: account isolation, scheduler transitions, idempotent review writes, map prerequisites, keyboard/focus behavior, schema and PWA manifest.
- Human-observable: answer-first effort, comprehensible feedback, perceived usefulness, motivation without shame, and ability to explain/apply a fresh prompt.
- Mixed: weekly retention/transfer review paired with a short Human reflection by each learner.
