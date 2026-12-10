# Release R97 - Dashboard speed measured on a large check log (EPIC-TEN-01)

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-10)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-TEN01-006 | Measure the dashboard reads before building the hourly roll-up | S193, S194 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S193 | Speed script and measurement | 3 | **Done 2026-12-10** (backend 3887) |
| S194 | Runbook page and close | 3 | **Done 2026-12-10** (Vitest 1344, Playwright 293, PostgreSQL 86) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What changed from the plan, and why
I had recommended building the hourly roll-up (a new table, an hourly job, a histogram for the response-time percentile). Before starting I saw that the roll-up changes how the 95th percentile is worked out (a close estimate instead of the exact figure) and adds a table and a job, and that nobody has measured whether it is needed. **So this release measures first.** The roll-up is not built; the numbers below say when it should be.

## What it does
- **`scripts/db/run_dashboard_speed.sh [rows]`** starts a throwaway PostgreSQL 16, fills the check log with made-up checks of one made-up tenant (counts and times only: no photo, no person), times every dashboard read five times for 1, 7 and 31 day windows as that tenant (with row-level security on), prints a table and removes everything.
- **Results** (a laptop container, so read them as a comparison between sizes): see `Docs/runbook/DASHBOARD-SPEED.md` and `test-results/speed/`.

| Checks in 92 days | Slowest single read | A 7-day view (tiles, extras, graph) | A 31-day view |
|---|---|---|---|
| 300,000 (about 3,300 a day) | 0.7 s | well under 1 s each | under 0.7 s each |
| 3,000,000 (about 33,000 a day) | 3.6 s | about 2 to 3 s together | about 7 to 9 s together |

- **Reading:** below roughly 10,000 checks a day the raw-log reads are fast enough and the roll-up is not needed. At about 33,000 a day the default 7-day view is slow and the 31-day view is too slow for a landing page; there the roll-up pays off. ABC's real volume is not known; it comes with the load run.

## Not in this release
- The hourly roll-up itself and the latency histogram (now with a measured baseline to beat: 3.6 s at 3,000,000 checks).
- A measurement on a production-size server (needs the hosting choice).

## Open points
- Your call: build the roll-up now (R98), or wait until ABC's volume is known. I recommend waiting unless ABC expects more than about 10,000 checks a day.
- **Epics still pending:** `Docs/Pipeline/PIPELINE-STATUS.html`, `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3887 passed, 0 skipped, 3 xfailed; Vitest 1344) |
| Regression of this release | Pass (Playwright 293 passed, 2 known failures of standard-error.spec.ts, 1 skipped); the first run gave 9 failures in a slow 12-minute run (connection refused to the stand-in API while the machine was busy), kept as `playwright-first-run.txt`; the full re-run gave 293 passed) |
| Security (S) cases | Pass (gates clean; the script makes counts and times only and removes its data) |
| PostgreSQL 16 run (PA-01) | Pass (86 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-10) |

Results: `test-results/regression/2026-12-10_release/`, `test-results/speed/` and the sprint folders.
