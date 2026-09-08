# Architecture and Data Boundaries

## Active runtime switch — 2026-09-04

The shipped default is temporarily `VITE_STUDY_MODE=session`. In this mode the app does not construct the Supabase client and does not read or write FSRS, review events, runs or streak. It keeps only wrong-card IDs in tab-scoped `sessionStorage`. This is an owner-requested reversible presentation/content phase, not a replacement backend decision. `VITE_STUDY_MODE=fsrs` restores the durable adapter path; cloud additionally requires an additive migration for the 81 Empower and 100 Web Systems cards plus real security tests, because its prepared seed is still the older 89-card Core checkpoint. Do not delete old local/cloud history during either transition.

## Proposed MVP stack

- React + TypeScript + Vite (phone-first SPA/PWA).
- `ts-fsrs` for browser scheduling; pin the exact version in the lockfile after a focused scheduler test.
- Supabase Auth + Postgres with Row Level Security (RLS) for anonymous device pairing, shared content, and per-learner state. It is selected by ADR-0007 and implemented locally, but the remote schema is not yet provisioned or security-tested.
- The repository includes a Supabase browser adapter, additive migrations, server-derived streak and safe local-history import. Cloud authority still requires owner-approved migration/seed/bootstrap plus real two-learner RLS/conflict gates; local storage remains the reversible fallback.
- `@xyflow/react@12.11.5` is lazy-loaded only in the map view. It owns pan/zoom/fit/minimap interaction, while project code still owns the DAG, layout, progress projection, cycle rules, and accessible table (ADR-0014).
- Service worker and web app manifest for installability and shell caching.
- Playwright or equivalent browser tests only after the app has a runnable baseline; do not add a test framework solely for appearance claims.

The stack keeps the app small: a static frontend, one data/authorization boundary, and a deterministic scheduling module. A different backend is acceptable only if it preserves the same contracts and rollback path.

As of ADR-0007, Supabase is selected for v1 persistence. MongoDB is not selected because it would add a server-side auth/authorization boundary and its older Atlas App Services/Data API path is end-of-life; revisit only if a future workload justifies the extra operational surface.

The owner-set v1 infrastructure budget is USD 0/month. Target Cloudflare Pages Free + Supabase Free and the free `*.pages.dev` address. Paid plans, add-ons, custom-domain purchases, paid messaging, and silent overage upgrades are outside authorization; recheck time-sensitive free quotas before provisioning.

## Cloudflare deployment target

Cloudflare is the intended hosting target, but deployment is a later owner-approved step. The frontend must be a reproducible build that can be published to Cloudflare Pages; Pages supports framework/static builds, preview deployments, and server-side Pages Functions when a small API is needed ([Pages static deployment](https://developers.cloudflare.com/pages/framework-guides/deploy-anything/), [Pages Functions](https://developers.cloudflare.com/pages/functions/)).

Choose exactly one data/authorization path before implementing persistence:

1. **Managed-data path:** Cloudflare Pages for the frontend plus Supabase Auth/Postgres/RLS. The browser may contain only the public client key; the service-role key must never enter the bundle. CORS, redirect URLs, and RLS policies are production configuration, not UI assumptions.
2. **Cloudflare-native path:** Cloudflare Pages/Pages Functions or a Worker API plus D1. The Worker owns password hashing, session cookies, authorization checks equivalent to RLS, migrations, and idempotent review writes. D1 is not a substitute for those policies.

Do not build both paths in the MVP. Keep a small data-adapter interface so the choice is reversible before real learner history exists. If a Worker is used, keep its Wrangler configuration in version control; Cloudflare recommends `wrangler.jsonc` as the source of truth for new Worker projects ([Wrangler configuration](https://developers.cloudflare.com/workers/wrangler/configuration/)).

Deployment requirements:

- HTTPS is mandatory for authentication, service workers, and any future Web Push permission flow.
- No credentials, private answer content, or server-only environment values may be present in `dist/`, source maps, logs, or Git history. Use Pages/Worker environment variables and secrets; commit only an `.env.example` with names and safe placeholders.
- Production and preview environments must use separate data bindings/redirect allowlists. A preview must not write to the production learner database.
- The service worker may cache the app shell and published, non-private card data only. Never cache authenticated API responses or private notes in a shared cache. Show an explicit offline/sync status and preserve idempotency keys for queued writes.
- Add a deployment smoke check before the first release: `GET /health`, login for both accounts, a cross-account negative authorization check, one review write, manifest/service-worker installability, no-secret scan of the build artifact, and CSP/CORS checks.
- Record the Pages deployment ID or Worker version, schema migration identity, and backup location in `50-Evidence/` for every production release. Rollback must mean selecting the previous frontend/Worker version and applying a tested reversible migration path; never erase review events.
- Do not deploy from a local direct upload as the only source of truth. Keep the Git-connected build reproducible so another AI can reproduce or roll back it.

## Data ownership

```mermaid
flowchart LR
  UI["PWA UI"] --> AUTH["Auth session"]
  UI --> SCHED["FSRS scheduler"]
  SCHED --> EVENTS["append-only review events"]
  UI --> API["database API"]
  API --> CONTENT["shared nodes and cards"]
  API --> PRIVATE["learner-scoped state"]
  EVENTS --> PRIVATE
  API --> RLS["RLS: current learner only"]
```

Shared tables: `profiles` (allowlisted identity), `concept_nodes`, `concept_edges`, `cards`, `card_sources`, `card_revisions`.

Per-learner tables: `learner_card_states`, `review_events`, `study_sessions`, `daily_qualifications`, derived streak projection, `learner_preferences`, `private_notes`. The migrations implement this event-derived design, but it is not authoritative until applied and verified remotely.

Every review event has a client-generated idempotency key, learner ID from the authenticated session, card ID, old state hash, new state, rating, attempt kind, occurred-at timestamp, and app version. The server rejects a learner ID supplied by the client that differs from the session.

## Authorization invariants

- Only the two explicitly created accounts can sign in.
- Both learners can read published shared cards and map structure.
- Card creation/edit/archive is limited to the project’s content role; the MVP may give that role to both accounts but must record author and reviewer.
- A learner can read/write only their own review state, logs, preferences, streak, and private notes.
- No policy relies on a hidden UI control. Test RLS with positive, negative, and cross-account cases.

## Offline and synchronization

The safe fallback is local-first: the shell, content, reviews, runs, and streak survive reloads in the same browser but do not follow the learner elsewhere. Cloud mode uses anonymous device pairing, stable idempotency keys, a retained local import backup, and server-authoritative accepted review/qualification events. It still awaits remote provisioning and real RLS/conflict verification. Full offline multi-device merge is a later gate, not an implied feature of “PWA”.

## Notifications (Phase 2)

Do not build push into the first slice. Web Push requires HTTPS, explicit user permission, a service worker, a subscription endpoint, and a server delivery path. Apple documents Home Screen web-app push on iOS/iPadOS 16.4+ and requires a user gesture for permission ([Apple Web Push](https://developer.apple.com/documentation/usernotifications/sending-web-push-notifications-in-web-apps-and-browsers)); mobile notifications should use `ServiceWorkerRegistration.showNotification()` and permission should be requested from a gesture ([MDN Notifications](https://developer.mozilla.org/en-US/docs/Web/API/Notifications_API/Using_the_Notifications_API)).

When enabled, notifications are opt-in per learner, quiet-hours aware, rate limited, revocable, and never include private answer content in the payload. The first reminder should be a single daily due summary, not pressure after every missed card.

## Recovery

- Before migrations or deployment, export a database backup and record the schema/revision identity.
- Migrations are additive and reversible where possible; never delete review history to “fix” a scheduler.
- If sync becomes unsafe, disable writes, keep local review queue visible, and roll back the last app release while preserving raw events.
- A release is not complete until schema, RLS, scheduler, accessibility, and PWA smoke gates pass on the same artifact.
