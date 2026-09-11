# Authoring memory and Luna handoff — 2026-09-11

## Outcome

Twogether's durable memory now makes the Human feedback mechanically discoverable: every flashcard has exactly one simple, direct and clear retrieval question; its compact answer addresses only that question; its transfer pair uses one genuinely new situation; and precise keywords stay available through glossary annotations.

The large remaining curriculum programme was not executed in this checkpoint. It was converted into the ordered, quota-efficient `80-Handoffs/LUNA_CONTENT_COMPLETION_PROMPT.md` for a fresh Luna session, including relevant CLOVER routing, effective-card audit, English grammar/speaking/vocabulary, Web/Cursor readiness, official-source AI-agent research, DAG placement, gates and safe stop conditions.

## Changes

- Strengthened `docs/CONTENT_AUTHORING.md` and `docs/CONTENT_STYLE_HIEP_HOANG.md`.
- Added stable routing bullets to `START_HERE.md`.
- Added `docs/AI_AUTHORING_ACCEPTANCE_TEST.md`.
- Removed active curriculum counts from the authoring contract and corrected stale React source wording in `docs/PRODUCT_SPEC.md`.
- Removed a stale hard-coded 170-card browser invariant from `gates/gates.json`.
- Linked the Luna programme from the primary handoff and current state/action owners.

No runtime card, learner data, source packet, approval manifest, UI, dependency, Supabase setting or deployment was changed.

## Verification

- `git diff --check`: pass; only line-ending notices were emitted.
- Cumulative smoke run `20260911T132447Z-c234995a`: 17/17 pass, including the real Chrome browser contract.
- Gate event receipt: `50-Evidence/events.jsonl`.

## Rollback

Revert only this documentation/gate checkpoint. There is no data migration or runtime state rollback because the change does not modify study content or learner persistence.
