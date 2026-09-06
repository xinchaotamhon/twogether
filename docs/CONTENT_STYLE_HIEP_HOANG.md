# Content Style for Hiệp and Hoàng

This document owns the durable content preferences for Twogether. Every AI must read it before creating or revising cards. Update this document when Human feedback reveals a reusable rule; do not fix only the visible card and leave the failure pattern undocumented.

## Audience and outcome

- Assume either learner may meet a concept for the first time. English Core is a teachable path, not merely a recall deck for someone who already read the source conversation.
- A first encounter may begin with an observable example and an honest attempt, then the revealed answer acts as a compact lesson. Never require unexplained prior terminology just to understand the question.
- The target is: notice the pattern, explain the mechanism in plain language, recognize a boundary, and use it in a fresh situation.

## Wording contract

1. Start in simple Vietnamese and with a concrete English example. Introduce the technical label only after its job is understandable.
2. A model answer is a **compact recall seed**: answer the prompt directly in one short statement, then add one essential example or contrast only when honest self-grading needs it. Keep precise technical labels; put the longer teaching path in `explanation` instead of repeating it in `model_answer`.
3. One card has one bounded retrieval target. Split a card when a beginner must learn several new mechanisms before answering it.
4. Every essential technical term must have a clickable glossary entry. A glossary may support comprehension; it must not silently replace the teaching sequence.
5. Use natural, everyday English. An intentionally unusual sentence must be marked as a counterexample or diagnostic, not presented as the normal model.
6. A model answer demonstrates an answer the learner can imitate. It is normally one or two compact sentences or a few exact keywords, not a paragraph and not a grading rubric. Length is a review signal, not a mechanical quota.
7. The learner's wording need not match the model. The model is one sound route, not the only accepted sentence.
8. Do not remove a precise keyword merely because it may be unfamiliar. Keep the concise technical wording and attach an on-demand glossary explanation; apply this to the prompt, main answer, mechanism explanation, transfer prompt, and transfer answer.
9. Do not make surrounding prose longer just to explain terminology. The glossary carries the optional expansion; the card keeps one bounded retrieval target.

## Main answer and transfer answer are separate

- `model_answer` answers the main `prompt`.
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

## Accepted corrections — 2026-09-01

- English Core must teach Hoàng even though he never read the source discussion.
- Do not describe the published ten collections as a permanent `8 cards per deck` structure.
- The card-library preview must show `Thử chuyển sang tình huống mới` before `Lời giải chuyển giao`; the two screenshots with `My friend sent an email` and `My sister finished the report yesterday` exposed this routing failure.
- Present-perfect duration such as `for two years` must not be mislabeled as experience.
- Avoid unnatural default examples such as bare `Please close a door` without a context that makes an arbitrary door meaningful.
- A generated reason such as `because he felt ill` must be labeled as one invented example, not information contained in the prompt.
- Model answers for integration/production cards must show a worked answer, not only state a rubric.

## Accepted corrections — 2026-09-04

- Preserve important grammar keywords such as `finite`, `non-finite`, `clause`, `aspect`, and `modality`; make them clickable everywhere they appear instead of deleting or expanding the surrounding card.
- Do not display a separate `Dễ nhầm` region during study. Preserve its source field for later editing and evidence.
- `Thử chuyển sang tình huống mới` must contain a new analogous situation and its matching worked answer, never the same question repeated.
- Only new-vocabulary material needs advance item-by-item review for the current Empower import. Other source-linked knowledge may publish under Hiệp's exact scope approval and be corrected through versioned edits during real study.
- A declared glossary term must resolve to a real explanation and example; never silently drop missing terms. Link whole labels, not fragments inside longer words. Keep common vocabulary contextual instead of underlining every everyday word automatically.
- Apply paired transfer corrections before user edits. Never spread an older support packet over the active card: the question, answer and library preview must describe the same revision.

## Accepted corrections — 2026-09-06

- Publish all seven existing Empower `Vocabulary Focus` learning cards: Hiệp approved their exact IDs. They teach connected usage mechanisms and are no longer a pending vocabulary queue.
- Keep the answer face easy to retrieve: one clear, simple, short answer that retains the necessary domain keywords. Move supporting depth to `Vì sao`; never delete a precise term just to shorten the answer.
- The card library is an index, not a wall of lessons. Show a compact searchable/filterable row and reveal answer, explanation, transfer and destructive actions only after `Sửa`.
- Historical development can deepen a field when it explains a causal path from an old problem or constraint to a mechanism used today. Do not use isolated names and dates as trivia.
