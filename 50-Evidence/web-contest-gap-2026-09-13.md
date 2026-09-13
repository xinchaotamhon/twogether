# Web contest-gap checkpoint — 2026-09-13

## Outcome

The repository now contains a bounded additive Web contest-gap study packet:
ten source-linked technical mechanism cards in four collections, with 17
technical glossary supports. The packet covers the named React/HTML/CSS/
Express/Mongo learning boundary through the shared root lens, but it does not
claim timed contest readiness, production safety, real MongoDB proficiency or
general Cursor readiness.

The existing 100-card Web Systems Core packet, its approval, its readiness
matrix and the learner state remain preserved. The new packet reuses existing
Web nodes and adds no graph node or prerequisite edge. Ordinary English words
and phrases appearing inside examples remain outside publication; no new
lexeme is approved by this checkpoint.

## Baseline and authorization

- Repository: `D:\mydata\my-project\twogether`
- Pre-checkpoint HEAD: `494b3de694c4751963da06d8ae579a64211d0d0e`
  (`content: add speaking mechanisms and lexeme review queue`)
- Pre-checkpoint worktree: clean.
- Scope: additive content, provenance, runtime composition, gates and project
  memory only.
- Explicitly out of scope: deployment, UI redesign, Cloudflare/Supabase,
  FSRS, streaks, notifications, dependencies, credentials and learner data.

## Independent review and source adoption boundary

Fresh Luna performed an independent read-only critique. It recommended ten
mechanisms and four collections, specifically advised against duplicating the
existing React stale-response cards, and confirmed that the largest remaining
issue is evidence routing rather than another broad technology survey. Luna
changed no files and did not grant Human approval or readiness.

The source registry contains 20 dated official references. They are evidence
for project-owned cards, not adopted runtime resources or dependencies. The
most relevant primary references are:

- [WHATWG HTML Forms](https://html.spec.whatwg.org/multipage/forms.html),
  [MDN constraint validation](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Constraint_validation)
  and [MDN HTML accessibility](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Accessibility/HTML)
  for semantic form structure and the browser validation boundary.
- [MDN `aria-describedby`](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-describedby)
  and [MDN `aria-invalid`](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-invalid)
  for associating an error with its control and communicating validation
  state.
- [Express error handling](https://expressjs.com/en/guide/error-handling.html)
  and [Express security best practices](https://expressjs.com/en/advanced/best-practice-security/)
  for the public error boundary and the limit of framework defaults.
- [OWASP API1 BOLA](https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization/)
  and [OWASP API3 property-level authorization](https://api-security.owasp.org/editions/2023/en/0xa3-broken-object-property-level-authorization/)
  for server-owned object and field authorization.
- [MongoDB client-library best practices](https://www.mongodb.com/docs/drivers/client-libraries-best-practices/),
  [unique indexes](https://www.mongodb.com/docs/manual/core/index-unique/),
  [atomicity and transactions](https://www.mongodb.com/docs/manual/core/write-operations-atomicity/)
  and [explain query results](https://www.mongodb.com/docs/manual/tutorial/explain-slow-queries/)
  for untrusted update shape, uniqueness, concurrent write boundaries and
  measured query evidence.
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [OWASP Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
  and [Git diff](https://git-scm.com/docs/git-diff) for correlation evidence,
  privacy-minimizing logs and review of an exact patch.

## Content and provenance

The additive files are:

- `content/drafts/web-systems-contest-gap-v1-2026-09-13.json`
- `content/reviews/web-systems-contest-gap-v1-standing-approval-2026-09-13.json`
- `content/sources/web-systems-contest-gap-official-sources-v1-2026-09-13.json`
- `content/revisions/web-systems-contest-gap-glossary-v1-2026-09-13.json`
- `50-Evidence/web-systems-contest-gap-matrix-delta-2026-09-13.json`
- `50-Evidence/common-principles-coverage-web-contest-runtime-delta-2026-09-13.json`
- `60-Decisions/ADR-0029-web-systems-contest-gap-v1-2026-09-13.md`

Final additive fingerprints are:

- packet: `4EB7B6904B9B1DD8358CBADB0660ABAC1B2B6A724BB70C0B29DA41EC001E557C`
- source registry: `AEBE988CFE004D05DDA50D36C650CE8319C7B3BD3BA73961951C4250457F96F1`
- technical glossary: `08796378CAF07E397F0390EC2AB7D7B49930CF7037F6B4CC10F0A9F86F9BEE70`

The additive approval binds those bytes and the exact ten stable card IDs.
The runtime projection marks only that exact approved packet as published;
the source packet itself remains `review`. The effective composition is 349
cards, 43 nodes, 54 edges, 43 collections and 451 glossary IDs.

## Gate receipts

Focused receipts passed:

- `20260913T101535Z-906c6471` —
  `content.web-contest-gap-extension-contract`
- `20260913T101537Z-f06ba92d` — `content.common-principles-coverage`
- `20260913T101538Z-c3e0e243` — `content.effective-card-quality-contract`
- `python tools/check_web_systems_core.py` — historical 100-card Web Core
  contract remains passing.

The effective-card audit reports zero blockers and zero corrections. Its 207
heuristic warnings are review-only signals, not hidden gate failures; they
remain documented in `50-Evidence/effective-card-quality-review-2026-09-13.md`.

The local Web practice suite passes all 7/7 commands through
`node labs/web-systems/run_all.mjs`. Its limitations remain explicit: the
Express lab is package-free contract evidence, the Mongo lab is in-memory
contract evidence, and the generated-diff lab contains one bounded synthetic
negative decision.

The full unit test run passes 68/68 tests. The production build passes. The
19-test browser contract passes at both mobile and desktop paths. Latest
cumulative receipt `20260913T102343Z-4e68d2a0` passes all 29 enabled smoke gates.

## Readiness conclusion

The packet closes a content-routing gap for the requested stack, not the
evidence gap itself. The historical readiness rows remain `partial`. The
next valid learning action is to use these cards with the local labs and
realistic contest-style tasks, then collect observed failure-path evidence.
No deployment or live mobile release is included in this checkpoint.

## Rollback

Remove only the additive packet, approval, source map, glossary revision,
runtime module/spreads, test count updates, focused gate, deltas, ADR and this
evidence record. Preserve the historical Web packet, approval, readiness
matrix, all prior gates, all learner state, the session-only boundary and the
dormant cloud implementation.
