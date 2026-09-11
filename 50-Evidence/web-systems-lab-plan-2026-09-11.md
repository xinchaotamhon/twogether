# Web Systems six-lab plan — 2026-09-11

These are bounded, local-first practice specifications. They are not
implemented in this checkpoint and are not imported into the study tree. Each
lab uses synthetic data, keeps the production app untouched, and has to leave
an exact test/evidence trail before it can support a readiness claim.

## Shared execution rules

- Work in an isolated lab directory or worktree. Do not edit the production UI
  for a lab exercise.
- Keep MongoDB local or explicitly disposable. Inject its URI through the
  environment; never commit a URI, password, token or private key.
- Do not point a lab at learner data, Supabase or any production database.
- Use the existing stack boundaries: native browser APIs, Bootstrap 5.3.x when
  needed, current public React, Node.js, Express 5 and the official MongoDB
  Node.js driver. Mongoose, Axios, React Router and JWT are not prerequisites.
- The lab result must include focused tests, a short diff review and the
  exact failures that were exercised. A green happy path is not enough.

## Lab overview

| ID | Lab | Main boundary | Status |
| --- | --- | --- | --- |
| 01 | Semantic browser form and DOM feedback | HTML, forms, keyboard, native validation and DOM events | Planned |
| 02 | React state-to-UI CRUD slice | State ownership, controlled input, derived data and stale async work | Planned |
| 03 | Express 5 API contract and failure paths | HTTP contract, middleware, validation, authorization and errors | Planned |
| 04 | MongoDB native-driver safety and query evidence | IDs, updates, uniqueness, injection, atomicity and explain | Planned |
| 05 | React → Express → Mongo vertical slice | One end-to-end contract across every representation boundary | Planned |
| 06 | Cursor-generated diff review with evidence | Tests, security, observability, rollback and accept/reject judgment | Planned |

## Acceptance detail

### 01 — Semantic browser form and DOM feedback

Build one native task form and list. Verify semantic structure, associated
labels, focus visibility, native validity, submit behavior, an explicit
empty/error/success message and responsive layout. The static test command is
`node --test <lab-root>/form.test.mjs`; a browser runner then checks the
keyboard path and accessibility findings. The review must trace DOM event →
JavaScript state → rendered list and reject a clickable `div` used in place of
a button.

Required evidence: static test output, keyboard result, accessibility findings
and disposition, and a short diff.

### 02 — React state-to-UI CRUD slice

Build a small local React screen with `items`, `query`, form fields and a
finite request status as the minimal state. Derive filtering during render,
use stable IDs as keys, keep interaction writes in handlers, and synchronize
external work with cleanup or request identity. A deterministic delayed fake
must demonstrate that an old response cannot replace a newer query. Use the
local project test runner and browser state matrix once the isolated lab is
implemented.

Required evidence: state/derived-data test, controlled-form result, stale
response result, reachable loading/empty/ready/saving/error states, and diff
review notes.

### 03 — Express 5 API contract and failure paths

Implement a local `GET/POST/PATCH/DELETE /tasks` contract with explicit JSON
success and error shapes. Keep parsing, validation, identity, authorization,
404 and four-argument error handling in visible middleware order. Add a
returned rejected Promise to verify Express 5 forwarding. Test invalid input,
wrong ownership, safe error redaction and the distinction between CORS and
authentication.

Required evidence: contract table and test output, middleware trace, failure
responses, redaction review and short diff. The service stays localhost-only;
there are no real accounts or deployment steps.

### 04 — MongoDB native-driver safety and query evidence

Use a synthetic tasks collection designed from access patterns. Validate and
convert URL IDs at the trusted boundary, allow-list update fields, distinguish
`$set` from replacement/upsert, justify a unique index, identify the
single-document atomic boundary, and reuse one `MongoClient`. Try an
operator-shaped input and capture one explain observation. Use a local or
disposable database only; no connection string is stored.

Required evidence: modelling note, node:test output, duplicate-key behavior,
injection test, atomicity/transaction decision, index metadata and explain
output. Do not generalize performance from the toy fixture.

### 05 — React → Express → Mongo vertical slice

Connect one synthetic task create/update/delete flow across the browser,
React, HTTP, Express and MongoDB. Record each representation change and keep
one stable entity ID across React key, URL string and Mongo `_id`. Exercise
loading, empty, ready, saving, invalid, unauthorized and forced-error states.
The full-stack test must prove that invalid input does not write and an old or
failed response cannot silently corrupt the current UI.

Required evidence: end-to-end test output, boundary trace, fixture cleanup
result, failure evidence and reviewed diff. This is local practice, not a
deployment or learner-data migration.

### 06 — Cursor-generated diff review with evidence

Start with a precise requirement, threat checklist, expected API/UI contract
and a small synthetic generated patch. Review every changed line for
authorization, input/operator injection, secrets, async cleanup, IDs, error
handling, unnecessary scope and observability. Run the focused tests and one
fault injection (late response, rejected Promise or database failure). Record
an evidence-backed accept/reject decision, residual risk and revert path.

Required evidence: requirement, threat checklist, exact test output,
fault-injection output, diff summary, decision and rollback path. Unresolved
P0/P1 correctness or security findings reject the patch. A provider's raw
prompt or private chat is not stored in the review artifact.

## Source boundary

The plan's JSON packet links each lab to the official pages that set its
acceptance boundary, including [MDN HTML accessibility](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Accessibility/HTML), [MDN form structure](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/How_to_structure_a_web_form), [React state](https://react.dev/learn/state-as-a-snapshot), [React Effects](https://react.dev/learn/synchronizing-with-effects), [Express 5 error handling](https://expressjs.com/en/5x/guide/error-handling/), [Node.js event-loop guidance](https://nodejs.org/en/learn/asynchronous-work/dont-block-the-event-loop), [MongoDB transactions](https://www.mongodb.com/docs/drivers/node/current/crud/transactions/) and [MongoDB connection pools](https://www.mongodb.com/docs/drivers/node/current/connect/connection-options/connection-pools/).

These links support the lab design; they do not turn an unimplemented lab
into evidence of mastery. The deterministic gate
`content.web-systems-readiness-contract` checks that all six records remain
planned, have acceptance tests and checklists, and stay outside runtime
publication.
