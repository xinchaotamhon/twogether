# Flashcard Authoring Contract

The audience-specific wording and feedback rules are owned by `docs/CONTENT_STYLE_HIEP_HOANG.md`. Read both documents before authoring. In particular, assume the learner may be meeting the concept for the first time; plain-language mechanism comes before terminology.

## One card, one retrieval target

Write a prompt that demands an answer, not recognition. Every `prompt` must contain exactly one complete retrieval question that is simple, direct and clear. It must ask for one primary cognitive operation only: name, explain, distinguish, diagnose, apply, predict or produce. “One target” means one question, not merely one topic.

Do not join independent tasks with “and”, ask for a cause plus a boundary plus an example at once, use multiple question marks, or hide a second request in “Explain your answer.” If an honest answer needs two questions, split them into two cards in the same bundle. Avoid “Which of these…?”, unsupported yes/no prompts and prompts whose answer is copied verbatim from the question.

The same rule applies to `transfer_prompt`: exactly one question about a genuinely different but structurally related situation. `transfer_answer` must answer that exact question. A scaffold may clarify what operation the learner should perform, but it must not add another retrieval target or reveal the main answer.

## Compact answer, deep explanation

- `model_answer` is the memory seed: direct, clear and normally one short statement. One concise worked example or contrast may follow when the prompt requires production or comparison.
- `explanation` owns the causal teaching: why the answer works, how to derive it and what a beginner should notice.
- Keep exact domain terms such as `finite`, `aspect`, `collocation` or `state identity`; connect them to glossary help instead of replacing them with a longer paraphrase.
- Treat roughly 18–32 words as a useful drafting shape and review answers above roughly 40 words, but never shorten mechanically when a required worked example would be lost.
- Do not repeat the same reasoning in both fields. A learner should be able to recall `model_answer`; they may reopen `explanation` to reconstruct the mechanism.

## Required fields

```json
{
  "id": "stable-card-id",
  "node_id": "concept-node-id",
  "card_type": "mechanism",
  "prompt": "Why does ... happen?",
  "model_answer": "A concise answer that exposes the mechanism.",
  "explanation": "Why the answer works.",
  "misconception": "The most likely wrong-but-plausible idea.",
  "transfer_prompt": "How would the same mechanism apply in this new situation?",
  "transfer_answer": "A concise worked answer to that exact new situation.",
  "scaffold_prompt": "Optional question that clarifies what the main prompt asks.",
  "scaffold_answer": "Optional explanation of the requested operation, not the main answer.",
  "glossary_refs": ["stable-term-id"],
  "prerequisite_node_ids": [],
  "source_refs": ["source-id-or-url"],
  "status": "draft",
  "author": "hiep",
  "reviewer": null
}
```

`card_type` is one of `core_recall`, `mechanism`, `contrast`, `boundary`, `application`, or `production`. `status` is `draft`, `review`, `published`, or `archived`. Every published card needs a source reference. Hiệp's standing 2026-09-06 policy permits source-linked non-lexeme knowledge to publish after content and regression gates; true new-word/new-phrase lexeme records still require item-by-item Human review.

`scaffold_prompt` and `scaffold_answer` are optional but must appear together. They help the learner understand the task without revealing `model_answer`; opening them never counts as an attempt and never changes FSRS. `glossary_refs` contains stable IDs from the structured glossary, not prose copied into every card. New glossary entries need a Vietnamese meaning, explanation, example, why-it-matters note, provenance, and review status.

## Authoring checklist

- Does `prompt` contain exactly one complete, answerable question and one retrieval target?
- Can the learner tell what operation is required without guessing an unstated rubric?
- Does `model_answer` answer only that question as a compact memory seed?
- Is causal depth in `explanation` rather than packed into the memory seed?
- Does `transfer_prompt` contain exactly one question in a genuinely new situation, with a matching `transfer_answer`?
- Are precise domain keywords preserved wherever the mechanism needs them and linked through `glossary_refs` instead of being removed or expanded into clutter?
- Does every glossary annotation have a stable ID, concise Vietnamese help, provenance and the correct review status?
- If the item introduces a true new word or phrase, is it still waiting for Hiệp's item-level approval rather than being silently published?
- Are source packets and approval manifests unchanged, with corrections applied through an additive revision or override?

Automated checks may flag multiple `?` characters, common task-joining patterns and long answers, but they are only triage. A Human or reviewing agent must still verify semantic alignment: one visible question, one matching answer and one matching transfer pair.

- Can the learner attempt without seeing choices?
- Is the expected answer bounded enough for honest self-grading?
- Does the answer explain why, not only what?
- Is there a nearest confusion, boundary, counterexample, or transfer prompt?
- Does `transfer_answer` answer the exact `transfer_prompt`, with a genuinely new situation rather than a paraphrase of the main prompt?
- Is the card appropriate for the node’s prerequisites?
- Are English examples natural, concise, and not dependent on a private context?
- Is the source/license/provenance recorded and the uncertainty visible?
- If support is present, can the learner read both scaffold answers and still need to retrieve the main answer?
- Do all glossary IDs resolve to structured terms instead of unexplained jargon?

## Principle cards

For a principle, prefer a four-card bundle: state it, explain its mechanism, identify where it fails, and use it in a novel case. The app may schedule each card independently while the map reports the bundle’s transfer status.

Four cards is a shape, not a quota. There is no fixed eight-card collection rule: add entry or bridge cards when a beginner needs them, and split overloaded concepts instead of padding or compressing to a cosmetic count.

## Importing external material

Capture the source separately, hash it, and write a transformation note. Do not paste an entire external conversation into `START_HERE.md` or project Markdown. Owner-pasted captures for English and React are summarized under `content/sources/`; their derived cards remain in `content/drafts/` until Human review. See `CLAUDE_SOURCE_STATUS.md`.

## Content authority routing

Current packet identities, approval status, runtime totals and active collection counts belong only in `40-State/CURRENT_STATE.md`. Source status and capture limitations belong in `docs/CLAUDE_SOURCE_STATUS.md`; exact approval evidence belongs beside the immutable review manifests. Do not duplicate those volatile facts in this authoring contract.

The stable rule is independent of the active curriculum: keep every imported review packet immutable, bind publication to recorded Human or standing-policy authority, compose corrections through additive, versioned revisions, and retain historical packets as provenance rather than runtime authority. Future true lexeme packets always use their own item-review queue and exact approval.

## Historical lens for a field

History cards are welcome when history explains the field rather than testing trivia. Attach them to the relevant principle branch and retrieve a causal chain: the earlier problem/constraint → the idea or change → why it worked → its boundary/trade-off → the consequence visible today. Names and dates belong only when they anchor that causal explanation. Use authoritative historical sources and keep the main answer as compact as any other card.

Editing an approved runtime card must create a new local draft revision. Do not rewrite the source packet, delete its published version, reset FSRS state, or erase review events. Future pronunciation, vocabulary, comparison, React, or other-subject branches follow `docs/CURRICULUM_EXPANSION_ROADMAP.md`. True lexemes require bounded Human approval; source-linked non-lexeme knowledge may use Hiệp's standing publication policy after the recorded content and regression gates.

Every published packet must include matching worked transfer answers and glossary references where required. Older support packets remain provenance; do not restore a duplicate preview layer or treat visibility as Human approval for future changes.

Preserve precise keywords and attach glossary IDs instead of erasing them. A transfer prompt must vary the concrete situation while testing the same mechanism; its answer must respond to that new prompt. Keep `misconception` in authored data; whether the active study surface renders it is volatile product state owned by `40-State/CURRENT_STATE.md`.
