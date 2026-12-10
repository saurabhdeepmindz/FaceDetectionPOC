# Release R98 - Gate choice on the Reports page; held photo days as a setting

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-10)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API06-001 | Reports for one gate | S195 |
| US-API07-006 | The days a held photo is kept are a setting | S196 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S195 | Gate list route and the gate choice on the page | 3 | **Done 2026-12-10** (backend 3891) |
| S196 | `HELD_PHOTO_DAYS`, deploy, close | 4 | **Done 2026-12-10** (Vitest 1345, Playwright 293, PostgreSQL 86) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
- **Gate choice on the Reports page.** A Gate dropdown (All gates, or one of the tenant's groups) sits beside the report and the period. The list comes from the new `GET /admin/v1/reports/gates` (tenant Administrator only, no-store). The chosen gate goes into the request and the file name (`report-<type>-<from>-<to>-<gate>.csv`); a badly written gate is refused on the page with no call; if the list cannot be read the page still works with All gates. The server already checked that a gate belongs to the tenant.
- **Held photo days are a setting.** `HELD_PHOTO_DAYS` (1 to 30, default 7) sets how long a photo held for an unfinished bulk upload is kept before the hourly purge of R96 refuses the row and deletes the photo. The hint on the row now names the actual number of days. Listed in `.env.example`; the Railway service keeps the default 7 unless you set it.

## Not in this release
- Report jobs, signed links and schedules (need a queue and storage).
- Purge of an offboarded tenant's other records after the keep period (waits for your confirmation of the rule).
- The hourly roll-up of the dashboard (see R97; not needed below about 10,000 checks a day).

## Open points
- Accuracy and spoof on ABC pictures, load runs, hosting choice (AWS Mumbai).
- **Epics still pending:** `Docs/Pipeline/PIPELINE-STATUS.html`, `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3891 passed, 0 skipped, 3 xfailed; Vitest 1345) |
| Regression of this release | Pass (Playwright 293 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; the gate list is for the Administrator only; the setting is range-checked) |
| PostgreSQL 16 run (PA-01) | Pass (86 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-10) |

Results: `test-results/regression/2026-12-10_release/` and the sprint folders.
