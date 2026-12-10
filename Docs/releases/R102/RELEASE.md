# Release R102 - No known failing test left

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (2026-12-10)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-SEC01-028 | A failed call shows only the console's own fixed message | S203, S204 |
| US-LGN01-021 | Sign out still opens sign-in when the server cannot be reached | S203, S204 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S203 | Repair two stale Playwright tests; longer wait in one flaky test | 3 | **Done 2026-12-10** |
| S204 | Gate and close | 2 | **Done 2026-12-10** (backend 3908, Vitest 1345, Playwright 295, PostgreSQL 97) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What changed
- **The two "known failures" were old tests, not product faults.** `standard-error.spec.ts` was written before the console existed: it loaded the sign-in page (which makes no call) and expected the server's text on screen. It now loads the Dashboard as a tenant Administrator, answers every call with a faulty 503 that carries a stack, SQL, a path and a host name, and with a 403, and checks that the screen shows **its own** fixed message ("The dashboard could not be loaded." / "This page is for your organisation.") and none of the server text. This is the better rule: the console never prints what the server sends.
- **The sign-out test with no server** failed in two full runs under load (it passed alone). It now waits up to 15 seconds for the sign-in page.
- No console or server code changed; nothing to deploy.

## Not in this release
- Report jobs, signed links and schedules (next); the dashboard hourly roll-up (not needed below about 10,000 checks a day).

## Open points
- Provider papers and a signed privacy statement; `TENANT_PURGE_ENABLED` (R99) is your decision; ABC photos; AWS Mumbai.
- **Epics still pending:** `Docs/Pipeline/PIPELINE-STATUS.html`, `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3908 passed, 0 skipped, 3 xfailed; Vitest 1345) |
| Regression of this release | Pass (Playwright 295 passed, **0 known failures**, 1 skipped) |
| Security (S) cases | Pass (gates clean) |
| PostgreSQL 16 run (PA-01) | Pass (97 passed; no database change) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-10) |

Results: `test-results/regression/2026-12-10_release/` and the sprint folders.
