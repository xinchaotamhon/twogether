# AI-agent generative core — review graph — 2026-09-11

This is a curriculum placement artifact, not published content. It contains
12 mechanism nodes, a prerequisite DAG, secondary relations and ten lab
references. Runtime cards, runtime nodes, runtime collections, learner data,
source packets and approval manifests were not changed.

## Mechanism trunk

1. language model versus deterministic program;
2. instructions, context, state and memory;
3. tools, schemas, observations and the agent loop;
4. workflow versus agent and when not to use an agent;
5. planning, decomposition, delegation and multi-agent coordination;
6. retrieval and grounding;
7. permissions, sandboxing, secrets and least privilege;
8. retries, timeouts, idempotency, state recovery and bounded loops;
9. tracing, evaluation, test sets and failure analysis;
10. human approval, uncertainty, escalation, cost and latency;
11. prompt injection, confused-deputy/data-exfiltration risks and containment;
12. MCP as an interoperability boundary, not magic intelligence.

The branch attaches to the existing `twogether-common-system` learning lens
and applies representation, transformation, state, boundary, constraints and
feedback lenses. It does not create a claim that AI is a material prerequisite
of English or Web Systems. A secondary relation can inform review without
becoming a new prerequisite edge.

## Review collections

| Collection | Nodes | Boundary |
| --- | --- | --- |
| Foundations | model/program; instructions/context/state | Review-only |
| Loop and choice | tools/schemas/loop; workflow/agent choice | Review-only |
| Planning and grounding | planning/delegation; retrieval/grounding | Review-only |
| Safety boundaries | permissions; human oversight; adversarial containment | Review-only |
| Reliability and evaluation | recovery; traces/evals | Review-only |
| Interoperability leaf | MCP boundary | Review-only |

## Adoption and publication boundary

The five official sources are linked through the separate adoption review:
`content/reviews/ai-agent-resource-adoption-review-2026-09-11.json`. All
remain `candidate_not_adopted`. Product details belong in leaf branches.
No AI-agent cards are generated or published in this source-discovery pass;
Hiệp's review and lab evidence must precede any promotion.
