# AI-agent resource adoption review — 2026-09-11

Status: review only. Five official sources were compared and recorded as
candidate pointers. No source was adopted as runtime authority, no framework
was installed, no AI-agent card was published, and no owner approval was
inferred.

## Decision boundary

The candidate registry is
`40-State/RESOURCE_CANDIDATES.json`. Actual adoption remains in
`10-Resources/RESOURCE_ADOPTIONS.json`; that file is unchanged. Promotion
requires an exact identity/version, reuse boundary, scoped value, focused task
gate, rollback and evidence. Hiệp must review each candidate before
promotion.

| Candidate | Useful now | Do not treat as | Next gate |
| --- | --- | --- | --- |
| [Microsoft AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | Ordered progression, local exercises, smoke/evaluation habits | Definition of an agent or permission to require Azure | Compare course sequence with the mechanism graph; run a credential-free local lab |
| [Anthropic agent guidance](https://www.anthropic.com/engineering/building-effective-agents) | Workflow-versus-agent choice, tool contracts, bounded autonomy, eval vocabulary | Current Claude product contract; the 2024 article is dated | Retain durable concepts after current-doc comparison and bounded-loop evidence |
| [OpenAI Agents/Responses guidance](https://developers.openai.com/api/docs/guides/agents) | Trace/eval terminology and an optional product leaf | Runtime trunk, hosted learner evidence, or permission for credentials/paid calls | Run a no-credential trace-shaped harness and bounded regression set |
| [MCP specification](https://modelcontextprotocol.io/specification/latest) | Host/client/server and resource/prompt/tool interoperability boundary | Intelligence, authorization, or an unpinned live server | Pin the reviewed version; pass mock capability, consent, cancellation and error tests |
| [OWASP GenAI risk guidance](https://genai.owasp.org/initiatives/top-10-for-llm-and-genai/) | Threat vocabulary and negative-case controls | A project-specific security proof | Map risks to project-owned threat model and synthetic adversarial lab |

## Synthesis used for the review graph

The reusable trunk is mechanism-first: deterministic program versus model,
instructions/context/state/memory, typed tools and observations, the
workflow-versus-agent choice, planning, retrieval, permissions, bounded
recovery, evidence/evaluation, human oversight, adversarial containment and
MCP as an interoperability boundary. Microsoft/Claude/OpenAI framework
details remain leaves. OWASP supplies security pressure and negative cases;
it does not replace local authorization tests.

## Protected facts

- `candidate_count`: 5.
- `new_adoptions_in_this_checkpoint`: 0.
- Runtime cards, nodes, collections, learner data, UI, cloud settings and
  deployment are unchanged.
- The AI-agent curriculum graph and ten lab plans are review-stage artifacts;
  they are explicitly excluded from runtime and contain no real credentials,
  secrets or learner/private chat.
