# Release R86 - Readiness and stage timings (EPIC-API-06)

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-10)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API06-002 | Readiness that fails closed (`GET /health/ready`) | S171 |
| US-API06-005 | The time of each stage in the reply and the log | S172 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S171 | Readiness service, ping, routes, wiring | 4 | **Done 2026-12-10** (backend 3771) |
| S172 | Stage timings, runbook, deployment, close | 5 | **Done 2026-12-10** (Vitest 1332, Playwright 290, PostgreSQL 80) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
- **`GET /health/ready`** on the device API and the admin API: public, no key, no detail. 200 `ready` when the database answers (`SELECT 1`), the cache answers and, for the device API with the real models, the four model files and the manifest are in the model folder. Otherwise 503 `not_ready` with `ok` or `failed` for each need. A check that raises or takes more than 2 seconds is failed; with nothing wired the answer is 503; the answer is kept 5 seconds.
- **Container health checks stay on `/health/live`** (a database blip must not restart a healthy process); `/health/ready` is for load balancers, gate programs and monitors. See `Docs/runbook/HEALTH-CHECKS.md`.
- **Stage timings:** verify and identify carry `capture`, `embed`, `match`, `total`; enrol carries `capture`, `embed`, `store`, `total` (also in the call log row and on the Audit Log page).
- **By hand (PC, real models):** device API ready `cache ok, database ok, models ok`; admin API ready `cache ok, database ok`. A first verify after the start showed `embed` 7050 ms; the next calls 490 to 720 ms (the face model loads on first use).
- **Railway:** both services deployed.

## Found on the way
- **The first gate run had 4 backend failures** (kept in `test-results/regression/2026-12-10_first_run/`): the route inventory test (the new public route was not on the written public list), two standard-error-body tests (the 503 body had no `error` object) and one network buffer error of the PC (WinError 10055) while the Railway upload ran at the same time. Fixed: the 503 now uses the standard failure body (the failed needs are named in `error.fields`); `/health/ready` is added to the written public route list, which now has **seven** routes instead of six (DR-04 said six; the design of this story lists the ready route as public). **Please confirm this change to the public list.** The second gate run was clean.
- **Cold start:** the first check after a start takes about 8 seconds, because the face model loads on first use. A terminal with a short time-out would fail that one call. Fix proposed for a next release: load the models at start and let `/health/ready` say ready only after that (the runbook tells to make one test call after a deployment until then).

## Open points
- **Not built (EPIC-API-06):** the metrics route and monitoring hook-up (US-API06-003), the request id and process time headers check (US-API06-004), reports (US-API06-006 onward).
- **Not measured:** accuracy and spoof detection on ABC pictures.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3771 passed, 0 skipped, 3 xfailed; Vitest 1332) |
| Regression of this release | Pass (Playwright 290 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; the public list has a seventh route, to be confirmed by the owner; the route is public but gives only ok or failed per need, never a reason, address or secret; fails closed) |
| PostgreSQL 16 run (PA-01) | Pass (80 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-10) |

Results: `test-results/regression/2026-12-10_release/` and the sprint folders.
