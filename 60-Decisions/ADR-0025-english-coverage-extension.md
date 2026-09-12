# ADR-0025: Additive English coverage extension under the standing non-lexeme policy

- Status: accepted for the owner-requested local study checkpoint
- Date: 2026-09-12
- Owner: hiep
- Scope: 16 source-linked English mechanism cards and four collections
- Decision record: `content/reviews/english-coverage-extension-standing-approval-2026-09-12.json`

## Context

The Stage 3 English matrix remains the historical audit boundary: 25 required
topics were classified as 14 covered, 10 partial and 1 not covered. The
owner-requested completion work identified a bounded, source-backed opportunity
to improve comparison, reported speech and verb-pattern coverage, plus two
form-selection slices. The existing English nodes are sufficient anchors, so
adding speculative graph ancestry would add risk without teaching value.

The repository policy keeps true words and phrases in Hiệp's item-level review
queue. This extension therefore contains only concise grammar mechanisms and
form-selection patterns. It does not publish ordinary vocabulary, pronunciation
records, speaking corrections or a claim of full-English coverage.

## Decision

Create a separate additive packet, source registry, glossary revision and
standing-policy approval record. The runtime may compose exactly the 16 stable
card IDs from that packet with reviewer `hiep-standing-policy`, while the
original English Core packet and its approval manifest remain byte-for-byte
untouched.

The extension reuses the existing English graph nodes:

- comparison: `core-en-module-05`;
- reported speech: `core-en-module-07`;
- verb patterns: `core-en-module-02`;
- form contrast: `core-en-module-05`.

No new graph nodes or edges are introduced. The extension is placed in four
new collections and remains additive to the existing 170-card local runtime.
The learner state is initialized through the existing local adapter migration;
no prior state, review event or learner-created record is deleted or rewritten.

## Assumptions and objections

- Assumption: Hiệp's standing policy authorizes source-linked non-lexeme
  mechanism knowledge to become studyable after the packet contract passes.
- Assumption: the official source map is adequate for concise original
  mechanism teaching, without copying source exercises or answer keys.
- Objection: leaving all 16 records review-only would be more conservative;
  this was rejected for the explicit completion request because the scope is
  non-lexeme, source-linked and individually bounded.
- Objection: appending to the immutable 89-card English packet would blur
  version and approval boundaries; a separate packet is easier to audit and
  roll back.
- Objection: adding topic-specific graph nodes could make the map look richer,
  but would create unsupported ancestry; existing honest anchors are retained.

## Cost, gates and authorization

The change adds four JSON/content records, one TypeScript composition module,
one unit-test file, one contract checker and four collections. It adds no
runtime dependency, account, network write, paid service or learner-data
migration. The effective audit and browser gate do more work because the
catalogue is larger, but the study interaction and layout remain unchanged.

Required evidence gates are:

1. `content.english-coverage-extension-contract`;
2. `content.effective-card-quality-contract`;
3. applicable unit tests, production build and `browser.p0-contract`;
4. the cumulative smoke gate after the repository-memory and evidence update.

The approval record identifies Hiệp as decision owner and fingerprints the
extension packet. It does not authorize deployment, cloud activation,
notifications, FSRS/streak changes, vocabulary publication or UI redesign.

## Rollback

Rollback is a bounded code/content revert: remove the extension imports and
module, restore the prior content-version string, remove the four extension
collection compositions and retain the additive records as historical evidence.
Run the prior cumulative smoke gates and confirm the effective audit returns to
the previous 270-card composition. No learner data needs to be touched because
the local adapter's published-card initialization is append-only and the
extension has no stable review history yet.

## Consequence

The current local study catalogue can cover the five updated matrix rows more
directly: the additive delta is 17 covered, 8 partial and 0 not covered. The
remaining partial branches—relative clauses, conditionals, pronunciation,
information structure and production—remain explicitly bounded for a later
evidence-backed decision. This is a coverage improvement, not a mastery or
readiness claim.
