# Web Systems readiness matrix — 2026-09-11

## Result

The current Web Systems foundation is sufficient to begin six guided local
labs. It is not sufficient to claim that Hiệp can confidently approve
Cursor-generated code. The 100 published Web Systems cards provide a
source-linked mechanism vocabulary; the missing evidence is executable work
through browser, React, API and database failure boundaries.

This is an evidence artifact, not a new study collection. No card, glossary
item, learner record, UI, cloud setting or deployment was changed in this
checkpoint.

## Recomputed snapshot

| Boundary | Cards | Nodes | Edges | Collections |
| --- | ---: | ---: | ---: | ---: |
| Web Systems packet and approved runtime scope | 100 | 20 | 25 | 9 |
| Built-in runtime across current published content | 270 | 31 | 39 | 27 |

The immutable packet fingerprint is
`5aa895f9baf77476759e0a59acdd2c4db2b2c7647cbdff9a2b331b15fe468ca4`.
Its approval manifest fingerprint is
`aa18fb9ab8106dd47c9b154ff854c47c0e9e499acafd0e91788c3f8898940eab`.
The official source-registry fingerprint is
`32649e724e81ed44c492ff2f4b4b8ae685a5b92a380d0048ab753e2084948c2b`.

## Coverage and readiness

| Area | Class | Status | Current evidence | Highest-risk gap | Lab |
| --- | --- | --- | --- | --- | --- |
| HTML semantics, forms, accessibility | trunk | Partial | Responsibilities, validation boundary, focus/contrast concerns and full-flow representations | Semantic document structure, labels/fieldsets, native validity, keyboard and accessible-name checks | 01, 05 |
| CSS cascade and responsive system | major branch | Covered | Cascade, specificity, inheritance, box model, flow, Flexbox, Grid, responsive constraints and DevTools | Broad property/cross-browser/performance evidence | 01, 06 |
| JavaScript and browser async | major branch | Partial | Values, coercion, scope, closures, identity, errors, modules, Promise, event loop, fetch status | DOM/events, cancellation/timeouts and async race tests | 01, 02, 03 |
| Bootstrap 5.3 | exam stack layer | Partial | Grid, gutters, mobile-first breakpoint reasoning, utilities and React/Bootstrap ownership | Component accessibility, Utility API customization, contrast/motion checks | 01, 02 |
| React public model | major branch | Partial | Render, snapshot, identity, keys, state ownership, controlled form, Effect/cleanup, refs, reducers, context and race diagnosis | Measured performance, component tests, network cancellation, generated diff review | 02, 05, 06 |
| Node.js runtime | major branch | Partial | Host APIs, module boundary, event loop, streams and server-only configuration | Process errors/shutdown, config validation, timeouts and observed security behavior | 03, 04, 06 |
| Express 5 API boundary | exam stack layer | Partial | Routing, middleware order, parser/validation distinction, 404/error, rejected Promise, CORS/auth/authz distinction | Schema validation, ownership tests, safe error responses, fault injection | 03, 05, 06 |
| MongoDB native driver | exam stack layer | Partial | Access-pattern modelling, IDs, queries, updates, indexes, aggregation, atomicity, transactions and pool reuse | Uniqueness, schema validation, operator injection, explain evidence and transaction failure | 04, 05, 06 |
| HTTP/REST and trust boundaries | trunk | Partial | Request/response, statelessness, JSON, CRUD contract, validation layers, identity and trust-boundary vocabulary | Cookie/session lifecycle, CSRF decisions, contract tests, retry/timeout behavior | 03, 05, 06 |
| Testing, debugging and operations | later branch | Partial | DevTools diagnosis, secret boundary, evidence-led performance diagnosis and acceptance criteria | Automated tests, Git review, observability, fault injection and configuration review | 06 |
| Cursor-generated diff judgment | later branch | Partial | Defect diagnosis, evidence requirement and explicit acceptance criteria | Line-by-line generated diff review, security checks, tests, rollback and accept/reject evidence | 06 |

“Covered” means the mechanism is represented in the effective cards. “Partial”
means that a lab is still required for the named boundary. None of these rows
means “all Web development” or “ready for production”.

## Source and version boundary

The audit retained the source registry from
`content/sources/web-systems-official-sources-v1.json` and captured a fresh
official-documentation check on 2026-09-11. The pinned boundaries are
Bootstrap 5.3.x, Express 5.x, the current public React Learn contract, and
MongoDB's official Node.js driver without Mongoose. Mongoose, Axios, React
Router and JWT remain outside the core.

The additional official pages used for the readiness gaps are:

- [MDN HTML: A good basis for accessibility](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Accessibility/HTML)
- [MDN How to structure a web form](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/How_to_structure_a_web_form)
- [Bootstrap 5.3 Accessibility](https://getbootstrap.com/docs/5.3/getting-started/accessibility/)
- [React Managing State](https://react.dev/learn/managing-state)
- [React Lifecycle of Reactive Effects](https://react.dev/learn/lifecycle-of-reactive-effects)

The source facts were kept short and paraphrased in the JSON artifact. They
are used to set lab acceptance boundaries, not copied as flashcard prose.

## High-risk gap disposition

Six gaps are explicitly recorded as `planned_not_implemented`:

1. native browser form/accessibility evidence;
2. asynchronous cancellation and stale-response behavior;
3. server validation and authorization;
4. database injection, uniqueness, index and atomicity evidence;
5. generated-diff review;
6. observability and regression evidence.

The exact scopes, commands/templates, acceptance assertions and review
checklists are in
[`web-systems-lab-plan-2026-09-11.json`](web-systems-lab-plan-2026-09-11.json).

## Verification

- Focused gate: `content.web-systems-readiness-contract`.
- The gate checks the packet and approval fingerprints, source references,
  exact card evidence, classifications, six-lab linkage, acceptance-test
  presence and the closed publication boundary.
- The lab plan remains review-only and has `implemented: false` for all six
  labs.
- Final cumulative smoke and the broader regression/build gates are recorded
  in `50-Evidence/luna-content-completion-2026-09-11.md` after this checkpoint.
