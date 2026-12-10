# Release R76 - Automatic refresh of the Dashboard (EPIC-TEN-01)

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-09)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-TEN01-003 | The Dashboard refreshes by itself on a chosen interval | S151, S152 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S151 | The hook, the choice on the page, the browser test | 4 | **Done 2026-12-09** (Vitest 1311) |
| S152 | RUN-LOCAL step, regression gate, release note | 3 | **Done 2026-12-09** (backend 3709, PostgreSQL 79, Playwright 284) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
**Refresh automatically** (in the filter bar of the tenant Dashboard): Off (default), every 30 seconds, every 1 minute or every 5 minutes. The figures are read again quietly: the page does not go blank and no loading line shows. Nothing is read while the browser tab is hidden. If a quiet read fails, the last good figures stay (the **Refresh** button and its retry still work as before). If the session has ended, the sign-in screen appears as it does for any other read. The choice is per visit and is not saved; a fresh visit starts at Off. This release changes the console only; the API and the database are unchanged.

## Client UAT
`Docs/runbook/RUN-LOCAL.md` step 42.

## Open points
- **Not built, blocked:** the integrator `/v1/telemetry` routes (need the device API and real traffic) and the hourly roll-up job (only matters with traffic).
- **Deferred by the owner:** reset to default, a value per group, checks reading the saved values with the 30-second delay.
- **Owner decisions still open:** the platform-only parameters and TBD-PLT02-01, 03, 05, 06 and 15 (the recommendations are in `OPEN-DECISIONS-AND-RECOMMENDATIONS-v0.1.md`; please confirm or change them).
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3709 passed, 0 skipped, 3 xfailed; Vitest 1311) |
| Regression of this release | Pass (Playwright 284 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; console-only change, no new route) |
| PostgreSQL 16 run (PA-01) | Pass (79 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-09) |

Results: `test-results/regression/2026-12-09_release/` and the sprint folders.
