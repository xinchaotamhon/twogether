# Web Systems labs implementation — 2026-09-12

## Result

The six local Web/Cursor practice labs from the dated plan now have runnable
isolated artifacts under `labs/web-systems/`. The original plan remains
unchanged and remains `status: review`, `implementation_status: plan_only`,
with all original records still `implemented: false`. This result packet is an
additive implementation record, not a content approval or runtime migration.

The exact machine-readable receipt is
`50-Evidence/web-systems-labs-implementation-2026-09-12.json`; the source
plan is bound by SHA-256
`60889a1e307210caea68a82530809ac7149d2a33608e1fa4dbeccfc7817e035b`.

## Isolation and boundary

- All fixtures are synthetic task records held in process memory or local
  files; no learner data is read or written.
- No production `src/` content, card packet, approval manifest, PWA state,
  Supabase client, FSRS path, notification path, cloud setting or deployment
  was changed.
- No real credentials, database URI, provider prompt, private chat or Cursor
  metadata is stored.
- No MongoDB or Docker command was available in the execution environment, so
  Lab 04 stays explicitly `in_memory_contract_only`.

## Lab results

### Lab 01 — semantic browser form

`01-browser-form` passes 3/3 static tests plus a local Chromium check at
390×844. The browser check exercises native required validation, successful
task creation, DOM rendering, focus return and keyboard movement to the
submit button. The source review also checks that task text uses DOM
`textContent`/nodes rather than trusted `innerHTML`. This is not assistive
technology certification.

### Lab 02 — React state-to-UI CRUD

`02-react-crud` passes 5/5 isolated component/contract tests. The artifact
keeps minimal state, derives filtering, uses stable IDs as keys, uses a
functional updater, exposes finite loading/saving/error/ready behavior and
guards stale asynchronous responses with cleanup/request identity. The result
is component evidence, not timed React or performance mastery.

### Lab 03 — API contract and failure paths

`03-express-api` passes 6/6 tests for synthetic CRUD, malformed input before a
write, missing identity versus wrong-owner authorization, CORS preflight,
observable parser/identity/route/404/error ordering and a rejected async fault
with a safe redacted response.

The implementation is deliberately package-free and described as an
Express-5-style application contract. The repository does not contain an
Express dependency, so this does not prove an installed Express 5 server,
TLS, real authentication or database integration.

### Lab 04 — Mongo safety contract

`04-mongodb-driver` passes 6/6 deterministic tests for ObjectId-shaped input
validation, allow-listed update/replacement/upsert decisions, a synthetic
unique-index conflict, operator-shaped filter/update rejection,
single-document application atomicity and an explicit explain limitation.

This is not MongoDB evidence. It does not prove BSON serialization, native
driver semantics, duplicate-key behavior from a real server, query planner
selection, transactions or connection-pool reuse. A future real-driver run
must use an authorized local/disposable MongoDB and a separate evidence record.

### Lab 05 — vertical contract

`05-vertical-slice` passes 6/6 tests for synthetic create/update/delete,
stable ID propagation, invalid-input no-write, server-side wrong-owner denial,
bounded/redacted fault handling and the React → JSON → server object →
synthetic document → response representation trace. It uses the local API
harness and process state; it is not a real React/Mongo end-to-end result.

### Lab 06 — generated diff review

`06-generated-diff-review` passes 6/6 review tests. The synthetic patch is
correctly rejected with one P0 operator-shaped update finding, four P1
authorization/error/async findings and one P2 observability finding. The
requirement, threat model, exact required re-review tests, residual risk and
discard/revert path are stored beside the patch. This is a decision about one
fixture, not a rating of Cursor or an approval delegation to a model.

## Exact verification

From the repository root:

```text
node labs/web-systems/run_all.mjs
```

Result: exit 0; 7/7 commands passed. The command runs the 3 static/browser
checks for Lab 01, the 5 React tests for Lab 02, and 6 tests each for Labs
03–06. `labs/web-systems/implementation-manifest.json` verifies the six stable
lab IDs, publication boundary and source-plan hash before running them.

The focused gate `content.web-systems-lab-implementation` passed with receipt
`20260912T113954Z-262d3004`. The post-update cumulative smoke receipt
`20260912T114008Z-01fc960f` passes all 24 enabled smoke gates, including the
existing browser contract and mobile-Safari compatibility gate.

## Readiness and rollback

The result supports beginning guided local practice. It does not prove timed
implementation, production security, full accessibility, real Express or
MongoDB behavior, general Cursor-code approval, or learner-facing curriculum
publication. Rollback is limited to removing/reverting the isolated
`labs/web-systems` directory, its manifest and this dated evidence; no data
migration is needed.
