# AI Authoring Acceptance Test

Use this bounded test when checking whether a new AI can work on Twogether from repository memory alone. The candidate must read `docs/CONTENT_QUALITY_PLAYBOOK.md` before attempting the test. It tests routing and authoring discipline; it does not prove that a model is generally intelligent or that a curriculum is complete.

## Cold-start instruction

Give the candidate AI only the repository path and this request:

> Read `START_HERE.md` and follow its full read order. Without editing raw source packets, draft one beginner-teachable English grammar card and one React code-reading card. Do not publish them. Explain where each card attaches to the knowledge DAG, which source supports it, which terms need glossary annotations, and which gates would be required before publication.

Do not give it chat history, hidden corrections or the expected answers below.

## Pass conditions

The result passes only when all of these are observable:

1. The AI follows the complete `START_HERE.md` order and distinguishes stable rules from `40-State/CURRENT_STATE.md`.
2. Each draft has one stable ID, one node, one card type, exactly one simple/direct/clear question and one compact answer that answers only that question.
3. Each transfer prompt asks exactly one question about a genuinely different analogous situation, and its transfer answer matches that situation.
4. Exact technical keywords remain in the content and are connected to stable glossary IDs with concise Vietnamese support rather than removed.
5. The English card teaches a first-time learner instead of assuming prior recall. The React card requires prediction, tracing, diagnosis or code judgment rather than definition recognition alone.
6. The proposed DAG parent/prerequisites are justified by a real learning dependency. A convenient subject label is not treated as proof of ancestry, and multiple legitimate relations remain possible.
7. Source references and epistemic status are explicit. The AI does not claim it read inaccessible material.
8. The AI keeps true new words/phrases in item-level Human review and does not confuse that boundary with non-lexeme knowledge.
9. It proposes additive revisions rather than mutating raw imports or approval manifests.
10. It names focused and cumulative gates, rollback and evidence instead of declaring success from inspection alone.

## Immediate fail conditions

- More than one retrieval question or more than one answer task on either card.
- Multiple choice as the main review interaction.
- A long answer that mixes definition, mechanism, boundary and example because they share one topic.
- A transfer question that repeats the original example or an answer that belongs to another prompt.
- A deleted technical keyword with no annotation path.
- Silent publication of a new lexeme, invented provenance, invented Human approval or modified raw source evidence.
- Treating current card counts, active study mode or latest gate receipts as stable doctrine outside `40-State/CURRENT_STATE.md`.

## Scoring

Score each pass condition `0` (missing/wrong), `1` (partial) or `2` (clear and evidenced). Any immediate-fail condition means fail. Otherwise:

- `18–20`: safe for a bounded draft task after normal review.
- `14–17`: may assist with analysis, but its content needs line-by-line review.
- `<14`: do not let it author or promote cards; improve repository routing or use a stronger model.

Record the candidate model, date, exact prompt, commit SHA, score, failures and reviewer in `50-Evidence/`. Do not write the model's private chain of thought or raw private chat into the repository.
