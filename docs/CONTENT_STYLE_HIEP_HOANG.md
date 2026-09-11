# Content Style for Hiệp and Hoàng

This document owns the durable content preferences for Twogether. Every AI must read it before creating or revising cards. Update this document when Human feedback reveals a reusable rule; do not fix only the visible card and leave the failure pattern undocumented.

## Audience and outcome

- Assume either learner may meet a concept for the first time. English Core is a teachable path, not merely a recall deck for someone who already read the source conversation.
- A first encounter may begin with an observable example and an honest attempt, then the revealed answer acts as a compact lesson. Never require unexplained prior terminology just to understand the question.
- The target is: notice the pattern, explain the mechanism in plain language, recognize a boundary, and use it in a fresh situation.

## Wording contract

1. Start in simple Vietnamese and with a concrete English example. Introduce the technical label only after its job is understandable.
2. A model answer is a **compact recall seed**: answer the prompt directly in one short statement, then add one essential example or contrast only when honest self-grading needs it. Keep precise technical labels; put the longer teaching path in `explanation` instead of repeating it in `model_answer`.
3. One card has exactly one complete retrieval question that is simple, direct and clear, not merely one broad topic. It asks for one cognitive operation only. Split any prompt that asks the learner to explain a cause and also name a boundary, supply another example or perform another independent task.
4. Every essential technical term must remain in the content and have a clickable glossary annotation. The annotation supports comprehension without becoming another retrieval target, silently replacing the teaching sequence or forcing a long paraphrase into the card.
5. Use natural, everyday English. An intentionally unusual sentence must be marked as a counterexample or diagnostic, not presented as the normal model.
6. A model answer demonstrates an answer the learner can imitate. It is normally one or two compact sentences or a few exact keywords, not a paragraph and not a grading rubric. Length is a review signal, not a mechanical quota.
7. The learner's wording need not match the model. The model is one sound route, not the only accepted sentence.
8. Do not remove a precise keyword merely because it may be unfamiliar. Keep the concise technical wording and attach an on-demand glossary explanation; apply this to the prompt, main answer, mechanism explanation, transfer prompt, and transfer answer.
9. Do not make surrounding prose longer just to explain terminology. The glossary carries the optional expansion; the card keeps one bounded retrieval target.
10. Use exact semantic labels. Do not call duration “experience”, a generated reason “given information”, or a source-section heading the card's learning target.
11. Mark invented details as examples. Never imply that a detail generated to demonstrate a mechanism was present in the prompt or source.
12. Integration and production cards need a compact worked result that the learner can compare with their attempt; a rubric alone is not a model answer.
13. Default examples must sound natural in a plausible context. If an unusual form is useful for diagnosis, label the context or counterexample explicitly.

## Main answer and transfer answer are separate

- `model_answer` answers the main `prompt`.
- Both `prompt` and `transfer_prompt` contain exactly one retrieval question.
- `transfer_prompt` is always displayed before `transfer_answer`.
- `transfer_answer` must answer that exact transfer prompt and explain why the example works.
- A transfer task must be structurally comparable but genuinely different from the main task: change the people, objects, wording or situation while preserving the principle being transferred. Repeating or lightly paraphrasing the main prompt is not transfer.
- Never render a transfer answer immediately under the main prompt without its transfer prompt. That makes a correct answer appear unrelated.
- Transfer help remains behind the attempt/reveal boundary and never creates a review event.

## Learning sequence and knowledge connections

- Connect a new card to earlier knowledge a true beginner can already use. Do not list the card's own node as its prerequisite.
- The first card of a branch supplies an observable entry point; later cards may name and recombine the mechanism.
- Keep DAG multi-parent relationships when they are real, but distinguish `part_of` navigation from `prerequisite` learning order.
- An integration card is recommended only after its prerequisite branches have been introduced; it must not be the first explanation of all its terms.

## Collection size

There is no fixed number of cards per collection. Eight cards was a v1 packaging choice, not a product rule. Use the smallest set that honestly covers the applicable ladder:

```text
entry/example -> core idea -> mechanism -> contrast/boundary -> guided transfer -> independent production
```

A small idea may need fewer cards. A dense idea may need more. Split by learning target and sustainable workload, not by a cosmetic count.

## Human feedback loop

When Hiệp says content is unsuitable:

1. Preserve the reported example and classify the reusable failure pattern.
2. Create a versioned draft revision; never rewrite immutable source or erase FSRS/review history.
3. Update this document when the correction generalizes to future cards.
4. Add a deterministic checker or browser regression when software can detect the failure.
5. For a substantial, uncertain or high-impact batch, use independent fresh-beginner and skeptical-content review stances. Do not call extra agents mechanically when the change is small and deterministic; never trade content quality for quota savings.
6. Follow the review boundary below: true lexemes require Hiệp's item approval; source-linked non-lexeme knowledge may publish under his standing policy only after the recorded gates. AI review and passing tests never expand that policy or count as approval of a new lexeme.

An explicit Human scope decision may approve a mechanically identifiable class of cards rather than every ID. The approval record must fingerprint the immutable packet and state exact inclusion rules/counts. Hiệp first approved 74 Empower A2 cards by scope, then explicitly approved the remaining seven `coursebook-a2-vocab-*` IDs. Both manifests remain beside the unchanged source packet.

## What “only review new words” means

- Advance item-by-item review is reserved for a **true lexeme record**: a new word or multiword expression whose main learning target is its form, sense, pronunciation or ordinary use.
- A source heading such as “Vocabulary Focus” does not make every card a new-word card. A card teaching a mechanism—collocation choice, countability, time prepositions, number grouping or verb-form slots—is a knowledge card and follows the normal source/provenance gates.
- If one draft mixes a new lexeme with a reusable mechanism, split them: the mechanism may enter the tree under Hiệp's standing policy; the lexeme remains in the vocabulary review queue.
- Hiệp has authorized source-linked non-lexeme knowledge to enter the tree after schema, provenance and regression gates, then be corrected through versioned edits during study. This is not permission to invent claims, erase source status or silently publish true new words.

Concrete incidents and their dispositions belong in `40-State/KNOWN_FAILURES.md`; current approvals, counts and runtime modes belong in `40-State/CURRENT_STATE.md`. Git retains chronology. This guide keeps only rules that should shape the next subject and the next AI session.
