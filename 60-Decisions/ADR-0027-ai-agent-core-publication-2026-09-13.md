# ADR-0027 — Publish the bounded AI Agent Core mechanism branch

**Status:** accepted for the owner-requested additive study scope

**Date:** 2026-09-13

**Owner:** Hiệp

## Context

Twogether's earlier AI-agent work is a five-source research/adoption packet
and a review-only 12-node graph. The owner then requested a first-principles
AI branch covering the mechanisms behind frequent AI use. The project must
make that knowledge studyable without turning vendor documentation into a
runtime dependency, inventing a universal prerequisite, or silently
publishing ordinary English words and phrases.

The source-sensitive claims were checked against official Microsoft,
Anthropic, OpenAI, Model Context Protocol and OWASP pages. The exact
claim-level anchors and their scope limits are recorded in
`50-Evidence/ai-agent-claim-evidence-v1-2026-09-13.json`. The original source
comparison, resource candidates, adoption review and review graph remain
historical review artifacts and are not rewritten.

## Decision

1. Publish a bounded project-owned packet of exactly 48 source-linked,
   non-lexeme mechanism cards across the existing 12 AI-agent nodes and six
   collections. The packet remains provenance-bearing and review-stage; the
   runtime projection records the owner's standing-policy approval.
2. Keep the internal prerequisite DAG. Remove only the historical edge from
   `twogether-common-system` to `ai-language-vs-program`, because a shared
   system lens is a placement anchor rather than a proven learning
   prerequisite. Attach the AI domain to the transformation lens with a
   typed `part_of` relation and represent the other five lenses as
   non-learning `applies_to` relations.
3. Keep the five official resources candidate-only under the resource-adoption
   process. No SDK, framework, credential, external service or dependency is
   adopted. Product-specific API leaves remain outside this Core branch.
4. Treat the 43 technical glossary entries as draft comprehension support,
   not an English vocabulary approval. The existing and new ordinary
   vocabulary/linker queues remain item-level review; no queue item is
   published by this decision.
5. Keep the publication and operational boundaries unchanged: no UI change,
   no deployment, no cloud setting, no learner-data mutation, no Supabase,
   FSRS, streak or notification activation, and no mutation of raw source
   packets or pre-existing approval manifests.

## Assumptions, objections and alternatives

- “Complete” means a defensible mechanism backbone with explicit limits, not
  agent-building skill, security certification, universal AI coverage or
  mastery. The ten AI labs remain local/synthetic plans unless separately
  implemented and observed.
- The main objection is that source citation and card approval do not prove
  every runtime implementation is safe. Cards therefore teach boundaries,
  evidence, least privilege, bounded loops and human approval; they do not
  claim exactly-once side effects or automatic containment.
- A fresh Luna critique was requested but the host returned a usage-limit
  error. The packet was instead reviewed by the existing Sol safety critique,
  claim-level official-source checks and the automated effective-card audit;
  the failed subagent is not treated as evidence of approval.
- Alternatives rejected: promote the five vendor resources directly (would
  violate adoption boundaries); keep all cards review-only (would not satisfy
  the requested study branch); or attach AI beneath the universal root as a
  prerequisite (would fabricate ancestry).

## Cost, privacy and authorization

- **Cost:** USD 0; local files, official public sources and synthetic checks
  only.
- **Privacy:** no credentials, raw private chat, learner events or cloud data
  are stored or changed.
- **Authorization:** Hiệp's explicit curriculum request and recorded
  non-lexeme standing policy authorize this exact mechanism scope. They do not
  authorize individual English lexeme approval, deployment or cloud changes.

## Focused gate and cumulative gates

- `content.ai-agent-core-publication-contract` checks the exact 48-card
  scope, 43 glossary supports, official claim anchors, fingerprints, DAG
  boundary, candidate-only resources and runtime markers.
- `content.common-principles-coverage` checks the additive runtime
  reconciliation with the historical root-first matrix.
- `content.effective-card-quality-contract` checks the composed runtime for
  provenance, prompt/transfer structure, glossary resolution, acyclic graph
  and collection partitioning.
- The cumulative smoke run includes the older content, backend, app and
  browser gates; green local gates do not prove live cloud security or learner
  mastery.

## Rollback

Remove or revert only the additive AI module, its collection/card spread,
version pointer, runtime reconciliation delta and this decision/evidence
checkpoint. Preserve the immutable source comparison, review graph, old
approval manifests, prior matrices and all learner state. Do not deploy or
alter cloud data during rollback.

## Evidence

- `content/drafts/ai-agent-core-v1-2026-09-13.json`
- `content/reviews/ai-agent-core-v1-standing-approval-2026-09-13.json`
- `content/revisions/ai-agent-core-glossary-v1-2026-09-13.json`
- `content/revisions/ai-agent-graph-boundary-v1-2026-09-13.json`
- `50-Evidence/ai-agent-claim-evidence-v1-2026-09-13.json`
- `50-Evidence/common-principles-coverage-ai-agent-runtime-delta-2026-09-13.json`
- `50-Evidence/effective-card-quality-report-2026-09-13.json`
- `docs/CONTENT_QUALITY_PLAYBOOK.md`
- Cumulative smoke `20260913T090919Z-738c30d1` (27/27), independent unit
  tests (64/64) and production build.
