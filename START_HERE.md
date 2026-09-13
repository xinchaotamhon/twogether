# Start Here — Twogether Learning Project

Twogether is a private, two-learner flashcard PWA for Hiệp and Hoàng. Its purpose is durable understanding: recall an idea without choices, explain the mechanism, notice its boundary, and transfer it to a new example. Activity, XP, streaks, and card counts are supporting signals only.

This file is stable navigation. Do not put current test totals, temporary blockers, active versions, or session conclusions here.

## Read order

1. [Project principles](00-Governance/PROJECT_PRINCIPLES.md)
2. [Information policy](00-Governance/INFORMATION_POLICY.md)
3. [Standard adoption](00-Governance/STANDARD_ADOPTION.md)
4. [Product contract](docs/PRODUCT_SPEC.md)
5. [Learning algorithm](docs/LEARNING_ALGORITHM.md)
6. [Knowledge graph](docs/KNOWLEDGE_GRAPH.md)
7. [Architecture](docs/ARCHITECTURE.md)
8. [Card authoring contract](docs/CONTENT_AUTHORING.md)
9. [Content style for Hiệp and Hoàng](docs/CONTENT_STYLE_HIEP_HOANG.md)
10. [Content quality playbook](docs/CONTENT_QUALITY_PLAYBOOK.md)
11. [AI authoring acceptance test](docs/AI_AUTHORING_ACCEPTANCE_TEST.md)
12. [Curriculum expansion roadmap](docs/CURRICULUM_EXPANSION_ROADMAP.md)
13. [Claude source status](docs/CLAUDE_SOURCE_STATUS.md)
14. [Adopted resources](10-Resources/RESOURCE_ADOPTIONS.json)
15. [Resource workflow](10-Resources/README.md)
16. [Current state](40-State/CURRENT_STATE.md)
17. [Known failures](40-State/KNOWN_FAILURES.md)
18. [Resource candidates](40-State/RESOURCE_CANDIDATES.json)
19. [Next actions](40-State/NEXT_ACTIONS.md)
20. [Evidence index](50-Evidence/EVIDENCE_INDEX.md)
21. [Gate registry](gates/gates.json)
22. [ADR template](60-Decisions/ADR_TEMPLATE.md)
23. [Next AI handoff](80-Handoffs/NEXT_AI_PROMPT.md)

Routine continuation is self-contained here; the Vault is only needed to discover or adopt a new resource or deliberately upgrade the owner standard. If sources conflict, prefer reproducible runtime evidence, current code/schema, accepted decisions, then current state; treat chat and memory as leads.

## Stable boundaries

- Two named accounts are separate learners. Review state, streaks, preferences, and private notes never cross accounts unless a future feature explicitly says so.
- Card content is shared project knowledge; each learner owns a separate review history.
- The default study interaction is open-ended recall followed by self-grading. Do not turn the core path into multiple-choice.
- A concept map is a prerequisite DAG rendered as a tree-like map. It is a learning aid, not a claim that English or principles have one perfect taxonomy.
- In durable mode, FSRS-6 schedules reviews. A lapse enters a short repair loop, then returns to FSRS; it does not erase history by blindly resetting a card. Temporary runtime overrides (including a session-only mode) live in `40-State/CURRENT_STATE.md` and must preserve this history for rollback.
- PWA/offline shell is part of the MVP. Push notifications are opt-in Phase 2, after the study loop works and HTTPS/backend delivery is verified.
- Never claim the two Claude share URLs were read unless their text is actually captured and checked. Their current status is owned by `docs/CLAUDE_SOURCE_STATUS.md`.

## When adding a flashcard

- Read `docs/CONTENT_AUTHORING.md`, `docs/CONTENT_STYLE_HIEP_HOANG.md` and `docs/CONTENT_QUALITY_PLAYBOOK.md` before writing or revising content.
- One card has exactly one simple, direct and clear retrieval question, one matching compact answer, and optional on-demand glossary annotations. Split multiple tasks into separate cards.
- Preserve exact technical keywords when they carry the mechanism; annotate them instead of deleting or replacing them with a long paraphrase.
- Put stable authoring rules in the two content documents. Put counts, active versions, approval totals, runtime mode and current blockers only in `40-State/CURRENT_STATE.md`.
- Do not rewrite an immutable source packet. Keep provenance and apply approved corrections through versioned revisions.
- Before giving a new AI permission to author or promote content, evaluate it with `docs/AI_AUTHORING_ACCEPTANCE_TEST.md`.

Read `docs/CONTENT_AUTHORING.md`, `docs/CONTENT_STYLE_HIEP_HOANG.md`, `docs/CONTENT_QUALITY_PLAYBOOK.md` and `docs/CURRICULUM_EXPANSION_ROADMAP.md`. Immutable source/review packets live under `content/drafts/`; exact Human approvals live under `content/reviews/`; `src/approvedCurriculum.ts` derives published runtime without mutating either. Consult `40-State/CURRENT_STATE.md` for the currently active approval rather than recording a changing version here. Place every new card at one or more legitimate DAG prerequisites with model answer, misconception, matching transfer prompt/answer, provenance, and Human-review status; then run focused content/support checks plus all cumulative gates. AI generation, fresh-agent critique and in-app visibility are never publication.
