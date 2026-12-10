# Release R95 - The Reports page of the console (EPIC-API-06)

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-10)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API06-001 | The Reports page: choose a report and a period, download the CSV | S189, S190 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S189 | Reports service and page, server list of pages | 3 | **Done 2026-12-10** (backend 3878) |
| S190 | Menu item, browser tests, deploy, close | 4 | **Done 2026-12-10** (Vitest 1344, Playwright 293, PostgreSQL 84) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
- **Reports page** (`/reports`, menu item **Reports**): the tenant Administrator chooses checks by day, refusals by reason or a summary, optionally a period (at most 31 days, within the 92 kept; empty means the last 31 days) and presses Download CSV. The file is named `report-<type>-<from>-<to>.csv`. A bad period is refused on the page with no call; a refusal from the server (too many reports a minute, not allowed, a failure) is shown as plain text; an ended session opens the Session ended page.
- **Who:** the tenant Administrator only. The server list of pages (`config/console_routes.py`) has `/reports` for that role alone, so a Viewer and the platform roles cannot open the page (and the route already refused them since R93). The menu shows the item to the Administrator only.
- Nothing is kept in the browser; the page holds counts and times only (no photo, template, key or person).

## Not in this release
- A gate filter on the page (the route accepts `gate`).
- Report jobs with status, signed links and schedules (need a queue and storage; see R93).

## Open points
- Delete the tenant key you pasted in chat (API Keys page), if not yet done.
- Accuracy and spoof on ABC pictures, load runs, hosting choice (AWS Mumbai).
- **Epics still pending:** `Docs/Pipeline/PIPELINE-STATUS.html` (new, one page with every epic), `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3878 passed, 0 skipped, 3 xfailed; Vitest 1344) |
| Regression of this release | Pass (Playwright 293 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; Viewer and platform roles refused; no data kept in the browser) |
| PostgreSQL 16 run (PA-01) | Pass (84 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-10) |

Results: `test-results/regression/2026-12-10_release/` and the sprint folders.
