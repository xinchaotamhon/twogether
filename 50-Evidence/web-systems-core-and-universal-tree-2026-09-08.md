# Web Systems Core and shared-principle tree — 2026-09-08

## Owner request and boundary

Hiệp asked Twogether to continue immediately with principle-first learning for React, Bootstrap, CSS3, Express.js, Node.js, MongoDB and JavaScript. He also asked that future domains share a meaningful root so knowledge can be traced and remembered across disciplines. His standing content decision remains: only true new lexemes require advance item-by-item review; source-linked non-lexeme knowledge may enter study after provenance, schema and regression gates.

The default runtime remains `VITE_STUDY_MODE=session`. This change does not activate Supabase, FSRS, streak, notifications or paid infrastructure. The dormant cloud seed remains the older 89-card English Core checkpoint and must receive an additive 181-card migration before cloud authority is restored.

## Project-memory critique disposition

The external critique was partly correct and partly stale:

- Correct: the JSON example in `docs/CONTENT_AUTHORING.md` required `transfer_prompt` but omitted `transfer_answer`; both are now mandatory in the example and checklist.
- Stale: `START_HERE.md` already routed changing state to `40-State/CURRENT_STATE.md`, so no duplicate `docs/CURRENT_STATE.md` was created.
- Correct: dated correction history was removed from the durable style guide. Reusable rules remain there; concrete incidents belong in `40-State/KNOWN_FAILURES.md` and chronology remains in Git.
- Correct: the roadmap now owns only durable expansion principles. Counts, runtime mode, Supabase status and immediate work live in `40-State/`.

## Content artifact

- Immutable packet: `content/drafts/web-systems-generative-core-v1.json`
- Packet SHA-256: `5aa895f9baf77476759e0a59acdd2c4db2b2c7647cbdff9a2b331b15fe468ca4`
- Publication decision: `content/reviews/web-systems-generative-core-v1-standing-approval-2026-09-08.json`
- Official source registry: `content/sources/web-systems-official-sources-v1.json`
- Clickable glossary: `content/revisions/web-systems-glossary-v1.json`
- Runtime derivation: `src/webSystemsCurriculum.ts`
- Browser content migration: the built-in content version now adds the nine collections without deleting learner-created collections or old review history; PWA shell cache `v5` retires the prior shell after deployment.

The packet contains 100 unique cards in nine independently studyable collections:

| Collection | Cards |
|---|---:|
| Web platform and data contracts | 8 |
| JavaScript | 18 |
| CSS | 13 |
| Bootstrap | 6 |
| React | 20 |
| Node.js | 7 |
| Express.js | 8 |
| MongoDB | 10 |
| Full-stack integration | 10 |

Every card has an open prompt, concise model answer, causal explanation, preserved misconception field, genuinely different transfer prompt with its exact worked answer, source refs, graph anchor and glossary refs. No main answer exceeds 40 whitespace-delimited words. The runtime publishes all 100 without mutating the review packet.

Version-sensitive scope is explicit: Bootstrap 5.3, Express 5, the official MongoDB Node.js driver model and the current public React Learn contract. Mongoose, Axios, React Router and JWT are not assumed. Primary sources are MDN, Bootstrap, React, Node, Express and MongoDB official documentation as enumerated in the source registry.

## Independent content challenge

An independent fresh-beginner/skeptical audit challenged the initial shape before integration. It rejected seven disconnected product decks, treated 96 cards as a lower-bound proposal rather than a quota, required beginner entry examples, exact transfer answers, technical glossary support, version boundaries and an end-to-end Web flow. It also warned that flashcards alone cannot demonstrate timed implementation skill. The authored result contains 100 cards because the learning targets naturally required 13 CSS, 20 React and 7 Node cards instead of padding or compressing to 96. Six practical lab slices remain future work, not an unearned claim of contest readiness.

## Shared-principle map

ADR-0023 rejects both a flat list of subjects and physics as a literal prerequisite of all knowledge. The new presentation framework grows upward from `Hiểu để dự đoán và hành động` through `Mô hình một hệ thống`, then:

- representation and information;
- transformation and rules;
- state, identity and time;
- boundaries and contracts;
- constraints and trade-offs;
- feedback and evidence.

English is structurally anchored below representation; Web Systems is structurally anchored below boundaries/contracts and cross-linked to the other principles with `applies_to`. The underlying content remains a DAG. One legitimate incoming relation becomes the calm visible botanical skeleton; other relations remain in the accessible table and `Liên kết học thêm` inspector. Physics can later be an application of these lenses, not a fabricated ancestor of grammar or software.

## Verification

- Baseline before this change: cumulative smoke receipt `20260908T015050Z-ab6c4edf`, 16/16 pass.
- Generated packet audit: 100 cards, 20 nodes, 25 edges, nine collections and 83 glossary terms; no missing source/glossary refs and no main answer over 40 words.
- Focused Web Systems checker: pass.
- Focused/new unit tests: pass.
- Production build: pass; the main bundle warning remains non-blocking and gzip output is recorded by the build.
- First full browser run: 18/19 passed; the sole failure was the intentionally changed built-in collection count (old 19 including one learner collection, new 28). The exact migration assertion was updated; no behavioral bypass was introduced.
- Final unit suite: 50/50 passed across 18 files.
- Final production build: passed; 277 modules transformed.
- Final Chrome suite: 19/19 passed inside `browser.p0-contract`, including migration, full-screen map, phone fit, centered card, glossary, PWA checks and longest English/Web card fit at 360×640 plus 1366×768.
- Final project-memory audit: 79 Markdown files scanned with no reported warning/error (temporary Playwright error-context files from the first run were no longer present).
- Dependency audit: 0 vulnerabilities across production and development metadata.
- Final cumulative smoke receipt after the PWA cache bump and expanded content-fit gate: `20260908T032751Z-0b3805cb`, 17/17 required gates passed.

## Remaining truth boundary

Green gates show that the authored packet is traceable, internally consistent, reachable in the app and browser-operable. They do not prove long-term retention, natural mastery, live Supabase security or the ability to build a contest app under time pressure. Real learning feedback should create versioned corrections; practical labs should test production skill.
