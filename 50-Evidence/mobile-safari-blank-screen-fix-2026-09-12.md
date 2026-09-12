# Mobile Safari blank-screen repair — 2026-09-12

## Outcome

The blank cream page in the supplied iPhone Safari screenshot was traced to a JavaScript compatibility failure in the glossary path used while `GlossaryText` was rendering a study card. The repository now keeps the same glossary behavior without requiring RegExp lookbehind or lookahead in either the inline tokenizer or automatic term discovery. No UI, card wording, persistence, learner data, deployment, source packet or approval manifest changed.

## Evidence and diagnosis

- The screenshot shows Safari at the Twogether Cloudflare URL with a loaded document shell but no rendered application surface.
- The deployed bundle previously contained `(?<![\\p{L}\\p{N}-])... (?![\\p{L}\\p{N}-])` in `GlossaryText`.
- A controlled browser reproduction replaced `window.RegExp` after the map loaded and threw when a pattern contained `(?<!`, simulating an older iOS Safari engine. Opening the first study deck produced `rootLength: 0`, `bodyText: ""`, `cardCount: 0`, and a page error stating that lookbehind was unsupported.
- `GlossaryText` calls `glossaryTermsInText(text)` before splitting inline labels. A second source path in `src/glossary.ts` still used lookbehind/lookahead for whole-term detection, so it was removed and covered by the same simulated-engine test boundary before closing this checkpoint.
- WebKit documents RegExp lookbehind as a Safari 16.4 feature: https://webkit.org/blog/13966/webkit-features-in-safari-16-4/ . The blank-page mechanism is therefore an inference from the controlled reproduction plus the deployed bundle, not a claim about the exact iOS version in the screenshot.

## Repository change

`src/GlossaryHelp.tsx` now:

1. matches escaped labels with a plain global expression;
2. checks the preceding and following characters after each match;
3. uses Unicode property escapes only through a guarded `RegExp` constructor, with an ASCII fallback for engines that do not support them; and
4. preserves longest-label-first ordering, whole-word behavior and the existing clickable inline glossary output.

`src/glossary.ts` now discovers whole terms with the same plain global-match and post-match boundary strategy, including a guarded Unicode-property fallback. This closes the automatic discovery path that runs before inline rendering.

`src/GlossaryHelp.test.tsx` and `src/glossary.test.ts` add regression tests that make future lookbehind/lookahead construction fail, then verify that glossary links and automatic discovery still work. The corresponding required smoke gate is `app.mobile-regexp-compatibility`.

## Verification

- Focused unit gate: `npm.cmd test -- --run src/GlossaryHelp.test.tsx src/glossary.test.ts` — 7/7 passed; focused receipt `20260912T114643Z-596284c4`.
- Production build: `npm.cmd run build` — passed; 278 modules transformed.
- Existing browser contract: `npm.cmd run test:e2e` — 19/19 passed, including the phone-sized card-content and no-scroll checks.
- Cumulative smoke gate: `tools/run_gates.py --tier smoke` — latest receipt `20260912T115123Z-02b4e184`, 24/24 enabled smoke gates passed, including the compatibility gate and existing browser contract.

## Boundary, release and rollback

The live Cloudflare URL was not changed because deployment is explicitly outside this task's authorization. Until an owner-authorized release serves the new hashed bundle, an affected older iOS Safari may still show the old blank page remotely. The safe rollback is to revert the compatibility commit after a failing gate review; no learner data or durable history needs to be touched.
