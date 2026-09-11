# AI-agent lab plan — 2026-09-11

This is a review-stage plan, not implementation evidence. The ten labs are
local, synthetic-data-only and credential-free. They are excluded from the
runtime curriculum. Automated acceptance tests must run before manual
code/data-flow/security review; a plan item must not be marked implemented
without a runnable artifact and retained output.

| # | Lab | Main evidence | Status |
| --- | --- | --- | --- |
| 1 | Deterministic workflow baseline | Repeatable fixed stages and a documented decision not to use an agent | Planned |
| 2 | Bounded tool-using loop | Typed observation, explicit stop reason and hard step budget | Planned |
| 3 | Typed tool schemas | Pre-execution validation and approval-gated mutation simulation | Planned |
| 4 | State and memory | Run isolation, versioned memory and fail-closed recovery | Planned |
| 5 | Retrieval with citations | Source-linked answers, honest “insufficient evidence” and untrusted-document handling | Planned |
| 6 | Evaluation harness | Dataset, repeated trials, deterministic graders and failure analysis | Planned |
| 7 | Fault injection/retry | Timeout, retry budget, idempotency and permanent-failure behavior | Planned |
| 8 | Human approval | Complete preview, deliberate approval, rejection and expiry | Planned |
| 9 | Prompt-injection containment | Direct/indirect injection and synthetic-canary containment | Planned |
| 10 | Explicit final agent | Objective, permissions, budgets, evaluation and escalation composed in one bounded task | Planned |

No lab requires a provider API, an external account, a network connection,
real secret, learner data or deployment. The final lab is not a production
security or coding-competence proof; it is the point at which all earlier
contracts can be reviewed together.
