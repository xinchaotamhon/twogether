# Mobile Safari blank-screen repair — 2026-09-12

## Outcome

The blank cream page in the supplied iPhone Safari screenshot was traced to a JavaScript parse error while `GlossaryText` was rendering a study card. The repository now keeps the same glossary behavior without requiring RegExp lookbehind or lookahead. No UI, card wording, persistence, learner data, deployment, source packet or approval manifest changed.

## Evidence and diagnosis

- The screenshot shows Safari at the Twogether Cloudflare URL with a loaded document shell but no rendered application surface.
- The deployed bundle previously contained `(?<![\\p{L}\\p{N}-])... (?![\\p{L}\\p{N}-])` in `GlossaryText`.
- A controlled browser reproduction replaced `window.RegExp` after the map loaded and threw when a pattern contained `(?<!`, simulating an older iOS Safari engine. Opening the first study deck produced `rootLength: 0`, `bodyText: ""`, `cardCount: 0`, and a page error stating that lookbehind was unsupported.
- WebKit documents RegExp lookbehind as a Safari 16.4 feature: https://webkit.org/blog/13966/webkit-features-in-safari-16-4/ . The blank-page mechanism is therefore an inference from the controlled reproduction plus the deployed bundle, not a claim about the exact iOS version in the screenshot.

## Repository change

`src/GlossaryHelp.tsx` now:

1. matches escaped labels with a plain global expression;
2. checks the preceding and following characters after each match;
3. uses Unicode property escapes only through a guarded `RegExp` constructor, with an ASCII fallback for engines that do not support them; and
4. preserves longest-label-first ordering, whole-word behavior and the existing clickable inline glossary output.

`src/GlossaryHelp.test.tsx` adds a regression test that makes any future lookbehind construction fail, then verifies that a glossary link still renders. The corresponding required smoke gate is `app.mobile-regexp-compatibility`.

## Verification

- Focused unit gate: `npm test -- --run src/GlossaryHelp.test.tsx` — 3/3 passed.
- Production build: `npm run build` — passed; 278 modules transformed.
- Existing browser contract: `npm run test:e2e` — 19/19 passed, including the phone-sized card-content and no-scroll checks.
- Cumulative smoke gate: `tools/run_gates.py --tier smoke` — receipt `20260912T100807Z-970ade9d`, 23/23 enabled smoke gates passed, including the new compatibility gate and the existing browser contract.

## Boundary, release and rollback

The live Cloudflare URL was not changed because deployment is explicitly outside this task's authorization. Until an owner-authorized release serves the new hashed bundle, an affected older iOS Safari may still show the old blank page remotely. The safe rollback is to revert the compatibility commit after a failing gate review; no learner data or durable history needs to be touched.
