# Flashcard Authoring Contract

The audience-specific wording and feedback rules are owned by `docs/CONTENT_STYLE_HIEP_HOANG.md`. Read both documents before authoring. In particular, assume the learner may be meeting the concept for the first time; plain-language mechanism comes before terminology.

## One card, one retrieval target

Write a prompt that demands an answer, not recognition. Avoid “Which of these…?”, yes/no prompts without explanation, and prompts whose answer is copied verbatim from the question. Keep one main idea per card; split a large explanation into a bundle.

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
  "prompt": "Why does ...? Explain in your own words.",
  "model_answer": "A concise answer that exposes the mechanism.",
  "explanation": "Why the answer works.",
  "misconception": "The most likely wrong-but-plausible idea.",
  "transfer_prompt": "Apply the idea to a new situation.",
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

## Active English publication

`content/drafts/english-core-beginner-revision-v2.json` is the immutable beginner-first source/review packet. Hiệp approved its exact 89 English IDs on 2026-09-01 in `content/reviews/english-generative-core-v2-owner-approval-2026-09-01.json`; `src/approvedCurriculum.ts` derives the ten published variable-size collections with reviewer `hiep`. The earlier 80-card packet and approval remain historical provenance, not runtime authority. The ten React cards remain draft history.

The immutable Empower A2 packet remains `review` provenance. Hiệp's 2026-09-04 scope manifest publishes 74 IDs; his later exact-ID manifest publishes the remaining seven `coursebook-a2-vocab-*` cards. Runtime therefore derives 81 published Empower cards without rewriting any source record. Future true lexeme packets use their own review queue and exact approval.

`content/drafts/web-systems-generative-core-v1.json` is the immutable 100-card Web Systems review packet. Its exact SHA-256 approval/standing-policy manifest derives nine published runtime collections; `content/sources/web-systems-official-sources-v1.json` owns versioned official provenance and `content/revisions/web-systems-glossary-v1.json` owns clickable technical support. Never rewrite the packet to simulate publication.

## Historical lens for a field

History cards are welcome when history explains the field rather than testing trivia. Attach them to the relevant principle branch and retrieve a causal chain: the earlier problem/constraint → the idea or change → why it worked → its boundary/trade-off → the consequence visible today. Names and dates belong only when they anchor that causal explanation. Use authoritative historical sources and keep the main answer as compact as any other card.

Editing an approved runtime card must create a new local draft revision. Do not rewrite the source packet, delete its published version, reset FSRS state, or erase review events. Future pronunciation, vocabulary, comparison, React, or other-subject branches follow `docs/CURRICULUM_EXPANSION_ROADMAP.md`. True lexemes require bounded Human approval; source-linked non-lexeme knowledge may use Hiệp's standing publication policy after the recorded content and regression gates.

The published 89-card packet includes matching worked transfer answers and glossary references. Older support packets remain provenance; do not restore a duplicate preview layer or treat visibility as Human approval for future changes.

Preserve precise keywords and attach glossary IDs instead of erasing them. A transfer prompt must vary the concrete situation while testing the same mechanism; its answer must respond to that new prompt. Keep `misconception` in authored data, but the current study surface intentionally does not render a `Dễ nhầm` section.
