# Luna content completion — checkpoint evidence — 2026-09-11

## Project contract

- Beneficiary: Hiệp and Hoàng.
- Accepted outcome: make the existing first-principles learning system easier
  for a fresh AI to continue safely, then close the highest-value English,
  Web Systems and AI-agent content gaps without inventing authority.
- Scope: repository memory, effective content, source-backed curriculum
  planning and review-stage research. Runtime study mode, UI, learner data,
  deployment and cloud activation are explicitly out of scope.
- Protected invariants: one open-recall question per card; attempt before
  reveal; only `Nhớ`/`Quên`; shared content separated from learner state; raw
  packets and approval manifests immutable; true lexemes require item-level
  Human approval; all changes additive and versioned.
- Safe rollback: revert only the commit for the applicable checkpoint. No
  learner data, source packet or approval manifest is changed by this
  programme.

## Inputs and authority boundary

- Repository authority: `START_HERE.md`, its complete read order,
  `40-State/CURRENT_STATE.md`, and the gate registry.
- Owner-supplied attachment was read as input and not copied into the
  repository. SHA-256: `B7A870796B3B1B1BAF83ABB544F4150E2173CDDF346DDAA659B16AB40942CB03`.
- CLOVER route: `CLOVER/START_HERE.md` → Vault owner
  `00-AI-Resource-Vault-v2/START_HERE.md`; only the required authority,
  state, system-model and operating-rule files were read. The Vault remains a
  candidate-only advisory surface; it granted no Project, network, install,
  publication or promotion authority.
- CLOVER consultation receipts: `q:ebb352c40d1f76bd` (ambiguous tied
  candidates), `q:9518db35c463d3e0` (candidate purposeful/reversible method),
  and `q:4b73e30b8365fe9d` (candidate bounded retry/externalized-state method).
  The first retry of the last query hit a Windows cp1252 console encoding
  error; rerunning with UTF-8 produced the receipt. The Vault working tree was
  observed dirty and unverified; no CLOVER file was changed.
- Decision: do not adopt CLOVER's Project Standard or create a new skill. The
  existing Twogether entry route and gate runner already cover the purpose;
  the distinct gap was a small deterministic authoring-memory boundary check.

## Stage 1 — memory and AI-readiness

### Observed gap

The repository already had the cold-start rubric and strong one-question
authoring rules, but no deterministic gate checked their agreement with
`START_HERE.md`, the single volatile-state owner, and the active handoff. The
active stable documents also repeated temporary mode or count facts.

### Changes

- Added `tools/check_authoring_memory.py`, an actionable check for required
  routing files/links, authoring phrases, the `CURRENT_STATE.md` owner,
  stable-boundary volatile count/mode duplication and active-handoff routing.
- Added required smoke gate `foundation.authoring-memory-contract`.
- Added the acceptance test to the `START_HERE.md` read order.
- Replaced duplicated active mode/count/status prose in the stable product,
  algorithm, architecture, graph, collection, source-status and style docs
  with owner links or durable boundary language.
- Simplified the active next-AI handoff so changing totals, modes, approvals,
  latest receipts and blockers are read from `CURRENT_STATE.md`.

### Honest cold-start result

The deterministic repository audit passes. This Luna session received the
expanded execution prompt and therefore is not a blind fresh-subject test; no
model capability score or field-comprehension claim is made. A genuinely fresh
model comparison still requires a separately authorized isolated evaluation.

### Stage 1 verification

- Baseline before edits: smoke receipt
  `20260911T133146Z-56f27520`, 17/17 pass.
- Focused gate: `foundation.authoring-memory-contract`, receipts
  `20260911T133949Z-dca8132a` and final post-update
  `20260911T134032Z-226f1f80`, pass.
- The first post-commit smoke run `20260911T134052Z-809afa29` correctly
  caught one documentation-interface regression: a required zero-cost
  invariant was split across a Markdown line break. The handoff was repaired
  without weakening the gate. Deployment focused receipt
  `20260911T134231Z-cbf55133` and final cumulative smoke receipt
  `20260911T134231Z-be0cca38` pass all 18 gates on the same artifact.

## Next checkpoint

Run the effective-card composition audit before adding or publishing any
content. It must report machine-readable findings and a concise semantic
review packet, while preserving stable IDs and immutable source/approval
bytes.
