# ADR-0030: Release the cache-safe mobile shell and rebuild the Cloudflare Worker

- Status: accepted
- Date: 2026-09-13
- Decision owner: Hiệp
- Scope: published static Worker artifact, PWA shell-cache invalidation, live Cloudflare rebuild

## Context

The owner reported that the phone still showed a blank page and that the newly approved Web contest-gap cards were not visible after a rebuild. A read-only comparison established the exact boundary: the local repository contains the current compatibility-safe bundle and the ten stable `web-contest-gap-*` card IDs, while `https://twogether.xinchao-tamhon.workers.dev/` still served `assets/index-D8BFaLJT.js`, `twogether-shell-v5`, and the old lookaround-dependent bundle. Cloudflare's `twogether` Worker had an older asset deployment serving 100% of traffic.

The repository's service worker already uses `skipWaiting()` and `clients.claim()`, but its shell cache name had not advanced with this release. A new cache name is required so a previously installed client cannot keep the old HTML shell and old hashed entry bundle after the new assets are released.

## Decision

- Bump only the service-worker shell identifier from `twogether-shell-v5` to `twogether-shell-v6`; do not change the UI, study mode, learner storage, Supabase, FSRS, streaks, notifications, or card IDs.
- Build the repository with the existing production command and publish the resulting `dist/` asset set to the existing Cloudflare Worker named `twogether` in the already verified account.
- Use the official Cloudflare API MCP direct static-asset flow: register the exact local manifest, upload only the requested hash buckets, create a new asset-backed Worker version, and point 100% traffic to that version. Preserve the existing SPA fallback and asset-serving behavior.
- Verify the live root HTML, referenced hashed entry asset, and `/sw.js` after deployment. The live bundle must contain the new Web packet and must not contain the prior lookaround dependency; `/sw.js` must report `v6`.

## Assumptions and objections

- The target is unambiguous: the screenshot hostname suffix, the account's `twogether` Worker, and the public `twogether.xinchao-tamhon.workers.dev` URL agree.
- The public Worker is a static asset Worker with no bindings or learner database path; replacing its assets cannot mutate learner data.
- A service-worker cache bump can cause one shell refresh on the next visit, but it does not clear localStorage or session data. Clearing site data remains neither required nor authorized.
- A same-code Cloudflare rebuild without a new shell identifier could leave an installed mobile client pinned to the old shell; that alternative is rejected because it does not close the reported failure.

## Cost, gate, and authorization

- Cost: no paid Cloudflare feature or resource is enabled; the account remains on the existing free path.
- Local gates: focused publication/artifact check, unit tests, production build, browser contract, and the cumulative smoke suite.
- Release gate: live root/index asset comparison plus `sw.js` cache-version check and a clean repository after evidence/state/handoff updates.
- Authorization: Hiệp explicitly requested in this session that the Cloudflare plugin be used to rebuild the application. No other Cloudflare project is in scope.

## Rollback

Before release, the active Worker deployment is version `a9a100cb-a7c1-43e4-b60e-40b63895a36f` (100%). If the live verification fails, point the Worker back to that exact version through the Cloudflare deployment API; do not delete versions, assets, localStorage, learner history, or source/approval packets. If the repository change must be reverted, revert only this additive cache-version change and its active gates, then run the cumulative suite again.

## Evidence

- Live and local comparison, upload receipt, post-release verification, and residual browser-cache instructions: `50-Evidence/cloudflare-rebuild-2026-09-13.md`.
