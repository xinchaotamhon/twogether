---
date: 2026-09-13
status: complete
verified_by: live HTTP checks, Cloudflare API deployment receipt, local build and 29-gate cumulative receipt
---

# Cloudflare rebuild and mobile-shell release — 2026-09-13

## Checkpoint boundary

Hiệp explicitly authorized using the Cloudflare plugin to rebuild the existing
`twogether` Worker. This is a release checkpoint for the already-approved
repository artifact, not a curriculum publication checkpoint. No new lexeme was
created or published, and no raw source packet, approval manifest, card ID,
learner state or UI was changed for the release.

## Before-release diagnosis

The local repository at commit `8a649da859ff7cf294fc86148357b04473e59b49`
already contained the mobile-compatible source/build fix and the additive Web
contest-gap runtime projection. The public Worker instead returned the older
`/assets/index-D8BFaLJT.js` entry bundle, `twogether-shell-v5`, and the old
lookaround-dependent bundle. That explains both reported symptoms: the phone
could still render a blank page on an older Safari engine, and the ten new
Web cards were not in the served artifact. A same-code Cloudflare rebuild
without a new shell cache key would not reliably replace an installed mobile
shell.

## Local release artifact

- `npm.cmd run build` produced `dist/index.html` referencing
  `/assets/index-6fDzevRI.js`.
- `dist/sw.js` now uses `twogether-shell-v6`; the existing
  `skipWaiting()`/`clients.claim()` behavior remains in place.
- The built entry asset contains stable IDs `web-contest-gap-001` and
  `web-contest-gap-010` and contains no lookaround dependency.
- The release only changed the service-worker cache version and its recorded
  decision/evidence boundary. The study mode remains session-only.

## Cloudflare receipt

- Plugin path: official Cloudflare API MCP direct static-asset upload flow.
- Account: `Xinchao.tamhon@gmail.com's Account`
  (`1c5d39b74f33282ae6bafd370ee25844`).
- Worker: `twogether` on the existing `twogether.xinchao-tamhon.workers.dev`
  hostname.
- Uploaded Worker version: `15`
  (`90afc187-7905-49fd-ab05-1c588845e4be`).
- Deployment: `42e2d60b-7e53-4f9d-93c1-b0ea0ef52056`, source `api`, strategy
  `percentage`, with 100% traffic assigned to version 15.
- The version retains the static `ASSETS` binding, SPA fallback
  (`not_found_handling: single-page-application`), direct asset serving and
  `raw_run_worker_first: false`. No database or learner-state binding was
  added.

## Post-release live verification

Observed at `2026-09-13T14:21Z` against the public Worker:

| Check | Result |
| --- | --- |
| `/` | HTTP 200; `CF-Cache: MISS`; entry `/assets/index-6fDzevRI.js` |
| `/?twogether-release=15` | HTTP 200; same new entry asset |
| `/sw.js?twogether-release=15` | HTTP 200; body reports `twogether-shell-v6` |
| New entry asset | HTTP 200; both new stable Web IDs present |
| Mobile compatibility | no lookaround pattern present in the served entry asset |

The Cloudflare deployments API independently confirms version 15 is the newest
deployment and receives 100% of traffic.

## Gates and mobile handoff

- Focused publication/artifact check passed.
- Unit suite passed 68/68; production build passed; browser contract passed
  19/19.
- Cumulative smoke receipt `20260913T142130Z-7ceec5ec` passed all 29 enabled
  gates, including `app.mobile-regexp-compatibility` and `browser.p0-contract`.
- On the phone, close and reopen the Safari tab once so the new service-worker
  shell can take control. Do not clear site data: that is unnecessary and could
  remove local learner data. If the installed shortcut still shows the old
  shell after one fresh navigation, report the exact URL and time; do not erase
  storage as a first response.

The repository remains the source of truth for the artifact. Supabase, FSRS,
streaks, notifications and durable learner sync remain dormant, and no deploy
of those paths occurred.
