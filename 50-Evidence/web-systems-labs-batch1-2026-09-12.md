# Web Systems labs — batch 1 — 2026-09-12

## Scope and isolation

This checkpoint implements the first three local labs from the immutable
`50-Evidence/web-systems-lab-plan-2026-09-11.json` without changing that plan.
The implementation lives only under `labs/web-systems/`; it does not import
production UI, content, Supabase, FSRS, learner state or cloud configuration.
All records and server data are synthetic and process-local.

The plan packet remains `status: review`, `implementation_status: plan_only`,
and every original lab record remains `implemented: false`. This dated note is
the separate implementation evidence requested by the owner, not a rewrite of
the plan or an approval manifest.

## Implemented work

### Lab 01 — semantic browser form

- `index.html` uses one semantic form, an associated label, native `required`
  validation, an explicit submit button and a live status region.
- `app.mjs` handles the form submit event, keeps synthetic tasks in memory,
  renders with DOM nodes/text rather than `innerHTML`, and covers empty,
  invalid and success paths.
- `styles.css` makes visible focus, reduced motion and a small-screen layout
  explicit.
- `form.test.mjs` checks structure, event wiring, safe DOM rendering and the
  reviewable CSS boundaries.
- `browser-check.mjs` opens the lab at 390×844 and exercises native validation,
  successful creation, focus return and keyboard movement to the submit button.

### Lab 02 — React state-to-UI contract

- `TaskBoard.jsx` is an isolated React component with minimal state for items,
  query, title, finite status and error.
- Filtering is derived during render; entity IDs are React keys; form inputs
  are controlled; the save path uses a functional updater; and request identity
  plus cleanup rejects stale asynchronous responses.
- `react-crud.test.jsx` covers derived filtering, controlled markup, functional
  updates, stale-response identity and the local/no-network boundary.
- This is a component/contract test, not a claim of timed React implementation
  mastery or a production performance result.

### Lab 03 — API contract and failure paths

- `server.mjs` implements a package-free, Express-5-style local HTTP contract
  so the repository can run it without adding a production dependency. It
  exposes synthetic `GET/POST/PATCH/DELETE /tasks`, validation, identity,
  ownership checks, 404 handling, safe error responses, observable middleware
  order and a CORS preflight boundary.
- The forced `/__fault` route rejects inside the async handler and is forwarded
  to the safe error path; no stack or synthetic error detail is returned.
- `api.test.mjs` covers the six contract tests in the plan.
- Because no Express package is installed in this frontend repository, this
  result is `application_contract_only`; it must not be reported as proof that
  an Express 5 installation or production server is approved.

## Exact verification

- `node --test labs/web-systems/01-browser-form/form.test.mjs` — exit 0, 3/3.
- `node labs/web-systems/01-browser-form/browser-check.mjs` — exit 0; keyboard,
  native validation and DOM checks pass.
- `npm.cmd test -- --run labs/web-systems/02-react-crud/react-crud.test.jsx` —
  exit 0, 5/5.
- `node --test labs/web-systems/03-express-api/api.test.mjs` — exit 0, 6/6.
- Production baseline was already revalidated in the preceding checkpoint;
  the cumulative smoke receipt after that change was
  `20260912T100807Z-970ade9d` (23/23).

## Remaining boundary

Labs 04–06 are not represented as implemented by this batch. In particular,
an in-memory repository cannot establish BSON/ObjectId, unique-index,
duplicate-key, query-planner, atomicity, transaction, pool-reuse or native
driver behavior. Those claims require a separately available local/disposable
MongoDB and will remain explicitly unexercised if that service is unavailable.

The batch supports beginning guided local practice; it does not approve
production code, Cursor output, accessibility conformance, security posture,
timed coding ability or learner-facing content publication.

## Rollback

Remove or revert only the isolated `labs/web-systems/01-browser-form`,
`02-react-crud` and `03-express-api` files plus this evidence note. No runtime
artifact or learner data needs migration or cleanup.
