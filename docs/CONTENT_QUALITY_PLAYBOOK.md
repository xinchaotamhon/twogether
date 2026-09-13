# Twogether Content Quality Playbook

This is the durable operating guide for any AI or Human who adds learning
content to Twogether. It turns the owner's requested outcome—learn the core
mechanism, connect branches back to honest roots, and use the knowledge in a
new situation—into a repeatable repository workflow.

This file owns stable authoring method. It does not own current card counts,
active versions, approval totals, runtime mode, latest receipts or blockers.
Those volatile facts belong only in `40-State/CURRENT_STATE.md`.

## The outcome to protect

Twogether is a system for durable understanding, not a pile of labels. For
each subject, the learner should be able to:

1. observe an example or situation;
2. retrieve the smallest useful idea;
3. explain the mechanism that produced it;
4. identify a boundary, failure mode or trade-off;
5. transfer the mechanism to a genuinely different situation;
6. receive evidence from a test, output, correction or later performance.

“Complete” therefore means a defensible, teachable backbone with honest
limits. It never means all English, all framework APIs, contest mastery,
speaking fluency, agent safety certification or mastery because the card count
is large.

## Read and authority order

Before editing, read `START_HERE.md` and its complete read order. Then read
`docs/CONTENT_AUTHORING.md`, `docs/CONTENT_STYLE_HIEP_HOANG.md`, this playbook,
the active `40-State/CURRENT_STATE.md`, the relevant evidence/matrix, and the
applicable ADR and gate definitions.

Resolve conflicts in this order:

1. reproducible runtime or test evidence;
2. current code/schema and the active gate contract;
3. accepted ADR or explicit owner decision;
4. current state and evidence artifacts;
5. durable authoring rules;
6. chat, model memory or an unverified source summary.

The repository is project memory, not an AI identity or an authority to widen
scope. A source, model, agent, screenshot or passing test can provide evidence
for a decision; none of them silently grants publication permission.

## Work in the right order

Use this sequence for every new subject or expansion:

### 1. Establish the boundary

Write down the requested learner capability, the non-goals, the files and
systems in scope, the current commit/worktree, the baseline gate, the focused
gate, the cumulative gates and the rollback point. State what is not
authorized: deployment, cloud changes, learner-data changes, UI redesign,
dependencies, notifications, or lexeme publication when those boundaries are
active in current state.

### 2. Audit the root and major branches first

Create or extend an additive coverage matrix before generating leaves. For
each domain, name:

- a modest observable root and the capability it enables;
- the major reusable branches;
- the mechanisms and boundaries under each branch;
- evidence already present, evidence still planned and evidence missing;
- the honest classification: backbone, mechanism, transfer, fluency/feedback
  or later breadth.

Do not start with a flat word list, API catalogue or cosmetic “eight cards per
deck” quota. A missing trunk cannot be repaired by adding more leaves.

### 3. Place concepts in the DAG

Treat the knowledge map as a DAG rendered like a calm tree. For every new
node/edge, record what the learner can predict or do, the real primary
prerequisite, any secondary relation, why the edge is learning-relevant, the
branch/application level and the owning collection.

Use edge types precisely:

- `prerequisite`: A must be learned before B; it must be acyclic and justified
  by a real dependency;
- `part_of`: navigation or taxonomy, not a learning requirement;
- `applies_to`: the same lens or mechanism is useful in another domain;
- `contrasts_with`: a controlled confusion or alternative;
- `example_of`: a concrete instance of a broader concept.

Never add a node as its own prerequisite. Never place a subject under a
universal school-subject root merely because the topics look similar. One
visual parent may be selected for readability while legitimate secondary
relations remain inspectable.

### 4. Author the smallest honest ladder

Use the ladder that the concept actually needs:

```text
observable entry → core idea → mechanism → contrast/boundary
                 → guided transfer → independent production
```

Four-card principle bundles are a useful shape, not a quota. Dense concepts
may need more cards; small concepts may need fewer. Split overloaded targets
instead of padding or compressing them.

## The card contract

One card has one retrieval target. This is a semantic rule, not a punctuation
trick.

### Prompt

The prompt must be one complete, simple, direct and clear question with one
cognitive operation: name, explain, distinguish, diagnose, apply, predict or
produce. It must not combine independent tasks such as “define and explain why
and give an example”, hide a second request after “and”, or use recognition-only
multiple choice.

### Compact answer

`model_answer` is a memory seed that directly answers the prompt and nothing
else. Keep exact technical keywords when they carry the mechanism. Put causal
depth, exceptions and wider examples in `explanation`. A short worked result
is appropriate when the target is comparison or production; never shorten by
mechanical word deletion.

### Explanation and misconception

`explanation` teaches how to derive the answer and what a beginner should
notice. `misconception` names the most plausible wrong model. Do not turn the
misconception into a new retrieval task or render it merely because it exists
in authored data.

### Transfer pair

`transfer_prompt` is also exactly one question. It must change the concrete
people, objects, data, wording or situation while preserving the same
underlying mechanism. `transfer_answer` must answer that exact new prompt.
Repeating the original example, changing only a name, or giving an unrelated
answer is not transfer.

### Glossary

Keep precise terms such as `finite`, `aspect`, `closure`, `state identity`,
`middleware`, `index`, `idempotency` or `authorization` when they matter.
Attach a stable glossary ID instead of deleting the term or filling the card
with a dictionary paragraph. Each glossary entry needs a concise Vietnamese
meaning, explanation, natural example, why-it-matters note, provenance and
review status. Glossary help supports comprehension; it is not a hidden answer
and not a review event.

For every card, a reviewer must be able to answer:

1. What single thing must the learner retrieve?
2. Does the compact answer answer only that thing?
3. Does the explanation teach a first-time learner how/why?
4. What boundary or confusion protects against a wrong model?
5. Is the transfer structurally analogous but genuinely new?
6. Are all essential terms understandable on demand?

## Distinguish knowledge from lexemes

This boundary is mandatory because the owner wants to review new English words
and phrases item by item.

### Non-lexeme mechanism knowledge

Structural rules may follow the standing policy after provenance and gates. For
example, a card may teach sentence boundaries, countability, a verb-form slot,
`since` versus `for`, authorization, retry budgeting or React state identity.
The target is the reusable mechanism, not memorizing an ordinary expression.

### True lexeme records

A true lexeme is a new word or multiword expression whose main target is its
form, sense, pronunciation, collocation or ordinary use. It must go into an
item-level review packet with a stable ID, part of speech, pronunciation where
lawfully available, meaning, natural example, high-value pattern, useful
confusion, graph placement, provenance and `review` status.

Do not auto-publish a lexeme because it appears in a mechanism card. Words and
phrases such as `Furthermore`, `hang out`, `spend time with`, `earn a living`,
`worry`, `consider yourself` or `see yourself as` remain pending until Hiệp
reviews each item. A grammar card may use a phrase as an example only when the
mechanism remains the real retrieval target; if the phrase itself becomes the
target, split it into the lexeme queue.

## The common root: lenses, not fake ancestry

Different fields can be related through reusable ways of understanding a
system. They do not need one material cause or one irreversible parent. Audit
these six lenses for every domain:

| Lens | Question | Typical observations |
| --- | --- | --- |
| Representation | What form carries the information? | clause, DOM, state object, document, tool schema |
| Transformation | What maps input to output? | grammar operation, render, event handler, request, model step |
| State/identity/time | What persists, belongs to whom and when? | tense/aspect, key, session, retry state, document identity |
| Boundary/contract | Which parts exchange what under which permission? | clause boundary, API, middleware, tool call, authorization |
| Constraints/trade-offs | What limits choices? | register, latency, cost, layout, index, permission, budget |
| Feedback/evidence | What shows right, wrong or unproven? | correction, test, trace, browser/network result, evaluation |

Use one honest visual anchor and typed secondary `applies_to` relations. A
shared lens is not automatically a prerequisite. If a proposed edge is merely
“these subjects feel related”, keep it as a relation or omit it.

## Source, research and resource adoption

For current or technical claims, browse and use primary/official sources.
Record the source URL, organization, access date, version/commit when
available, exact section, supported claim and scope limitation. Distinguish:

- source fact: what the source explicitly documents;
- project inference: a bounded conclusion derived from several facts;
- project policy: an owner-approved rule for this repository;
- unverified hypothesis: a question that must not enter a confident answer.

Citation makes a claim inspectable; it does not itself prove the claim is
correct. A vendor source used as evidence is not thereby a runtime dependency,
resource adoption, product endorsement or permission to copy API leaves.
Follow `10-Resources/README.md`, `40-State/RESOURCE_CANDIDATES.json` and
`10-Resources/RESOURCE_ADOPTIONS.json` before adopting anything. Keep raw
source packets and old approval manifests byte-identical; derive a new
versioned packet or revision instead.

For AI-agent content, the minimum source boundary used by this project is the
official material from Microsoft, Anthropic, OpenAI, Model Context Protocol
and OWASP. Keep vendor/product leaves separate from the reusable mechanism
trunk. Do not claim a source was read when access failed or only a title was
seen.

## Review before publication

Use automated checks first, then semantic review. Automation is triage, not a
substitute for understanding.

1. Validate JSON/schema, unique IDs, required fields and collection
   partitioning.
2. Validate exact question count and flag joined tasks, hidden requests and
   long answers.
3. Check prompt/answer and transfer-pair alignment, glossary resolution,
   source/provenance, approval fingerprints and DAG cycles.
4. Review every blocker/correction manually; retain warnings only with an
   explicit rationale and exact IDs.
5. For a substantial or high-risk batch, use independent review stances: a
   skeptical safety/content reviewer and a fresh-beginner reviewer when a
   fresh subject is actually available. A fresh-agent failure is not approval;
   an agent's visibility into the app is not Human review.
6. Run focused gates, unit tests/build/browser checks as applicable, then all
   older required cumulative gates on the same composed artifact.

High-risk claims require narrower wording and claim-level evidence. In
particular, do not claim that a sandbox isolates everything by default, that a
canary prevents exfiltration, that checkpointing gives exactly-once side
effects, that protocol reachability grants authorization, or that retrieval
eliminates prompt injection. Teach the control boundary and the limitation.

## Checkpoint discipline

At the start of a checkpoint record commit, worktree, baseline gate, scope,
non-goals, focused gate and rollback. During work, keep JSON and TypeScript
valid. At the end, update the volatile state owner, evidence index and active
handoff with the exact counts and receipt paths, then commit the coherent
checkpoint.

Every checkpoint must answer:

- What changed in runtime and what remained draft/review-only?
- How many effective cards, nodes, edges and collections exist, recomputed
  from the artifact?
- Which old packets/manifests/data were intentionally untouched?
- Which source/adoption/lexeme boundaries remain closed?
- Which focused and cumulative gates passed or failed, with evidence paths?
- What is the one bounded next action and how is this checkpoint rolled back?

Never leave a half-updated manifest, stale count presented as current, invalid
JSON, unrecorded failure or dirty ambiguous handoff. If quota or time becomes
tight, stop after a valid checkpoint and leave the next exact command; do not
claim the whole programme is complete.

## Copyable cold-start brief for a future AI

Use this brief after routing the AI through `START_HERE.md`:

> Work from repository evidence, not chat memory. First state commit,
> worktree, baseline gate, first checkpoint and real blockers. Audit the
> requested subject from root and major branches through the six system lenses
> before creating leaves. For each card, produce one simple retrieval question,
> one compact matching answer, a causal explanation, one misconception and a
> genuinely new paired transfer question/answer. Preserve precise technical
> terms with glossary support. Keep new English words/phrases in item-level
> Human review; do not infer approval from examples. Use primary sources for
> technical/current claims and record section-level provenance and caveats.
> Keep the knowledge graph acyclic; distinguish `prerequisite`, `part_of` and
> `applies_to`. Use additive versioned revisions, stable card IDs and explicit
> rollback. Run automatic checks before semantic review, then focused and all
> applicable older gates. Update current state, evidence and handoff, commit a
> valid checkpoint, and continue only when the repository remains valid.

The AI must not reactivate Supabase, FSRS, streaks or notifications, change
the UI, deploy, touch learner data, mutate raw packets/old manifests, add
credentials/dependencies, or declare fluency/mastery/readiness from card count
alone unless a new explicit owner decision authorizes that separate scope.
