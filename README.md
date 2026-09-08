# Twogether

Phone-first learning PWA for Hiệp and Hoàng: open-ended recall, required attempt before reveal, `Nhớ`/`Quên`, a zoomable knowledge DAG and learner-authored cards. The current default is a deliberately temporary session-only study mode; the preserved FSRS/Supabase/streak path can be restored later.

## Run locally

```text
npm install
npm run dev
```

With `VITE_STUDY_MODE=session` (also the fallback when the variable is absent), choose Hiệp or Hoàng and study without Supabase, FSRS or streak. Only IDs marked `Quên` are retained in `sessionStorage`: refresh in the same tab keeps them; closing the tab clears them. Set `VITE_STUDY_MODE=fsrs` later to restore the preserved durable path, then follow [Supabase setup](supabase/README.md).

## Learning content

- English Generative Core v2 is live as exactly 89 owner-approved cards: 80 beginner-first rewrites retain stable IDs/history and nine bridge cards start fresh.
- The default home is a one-screen knowledge tree: the bottom root grows through reusable principles—representation, transformation, state, boundaries, constraints and feedback—before reaching subject branches. It has no sidebar or checkboxes and supports one-click deck study with pan/zoom/minimap controls.
- Every core card includes glossary help and a worked answer for its transfer task after the mandatory attempt.
- Empower A2 adds 81 source-linked cards derived from visual inspection of all 176 coursebook pages. Hiệp approved 74 cards by scope on 2026-09-04 and the remaining seven `Vocabulary Focus` card IDs on 2026-09-05. All 81 are now connected to the English tree, for 170 published English cards in total and no pending true-word review.
- Web Systems Generative Core v1 adds 100 source-linked cards across Web contracts, JavaScript, CSS, Bootstrap 5.3, React, Node, Express 5, MongoDB and full-stack integration. All include a short answer, causal explanation, new transfer task/answer and clickable Vietnamese technical glossary.
- **Thẻ** is a compact catalogue for finding and managing all 270 built-in cards. A row shows only its question and metadata; answer, explanation, transfer task and archive controls appear only after **Sửa**.
- The exam changes what should be prioritized first, not whether accepted knowledge remains in FSRS afterward.

## Cross-device persistence

The repository includes additive Supabase migrations for anonymous device pairing, learner-membership RLS, idempotent review events, server-validated collection completion, immutable daily qualifications and server-derived streak. Existing local history is backed up and imported only when remote history is empty; the local copy is never deleted.

Remote sync is dormant while session mode is active and is not claimed live. Before restoring cloud, add an additive content migration for the 81 Empower and 100 Web Systems cards (the prepared seed still contains only the older 89-Core checkpoint), then follow the activation/pairing and real two-profile RLS gates in [Supabase setup](supabase/README.md). `VITE_STUDY_MODE=fsrs` with `VITE_SYNC_MODE=local` is the same-browser durable fallback. Never commit a service-role key, password or pairing code.

## Verification

```text
npm test
npm run build
npm run test:e2e
python tools/run_gates.py --tier smoke
```

The current verification counts and cumulative receipt are owned by the latest evidence file linked from `40-State/CURRENT_STATE.md`. Read `START_HERE.md`, current state and handoff before changing architecture or content authority.
