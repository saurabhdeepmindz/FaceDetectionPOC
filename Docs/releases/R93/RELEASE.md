# Release R93 - Reports (EPIC-API-06)

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-10)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API06-001 | CSV reports of a tenant's checks | S185, S186 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S185 | Report service, route | 3 | **Done 2026-12-10** (backend 3873) |
| S186 | Documents, close | 3 | **Done 2026-12-10** (Vitest 1337, Playwright 290, PostgreSQL 84) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
- **`GET /admin/v1/reports`** gives a Tenant Administrator a CSV of their own tenant: `type=checks_by_day` (checks and response times for each IST day), `refusals_by_reason` (reason, count, share) or `summary` (matched, not matched, refused, spoof blocked, all checks, average and 95th percentile time). Optional `from`, `to` (at most 31 days, inside the 92 kept) and `gate` (must be one of the tenant's groups).
- **Safe by design.** Counts only: no photo, template, key or person. Viewer and platform people get 403, no session 401, a bad type, day, gate or a long period 400 with nothing read. 6 reports a minute for each person (429). Cells that look like formulas are made safe. Reply is `no-store`. Each download writes `report_downloaded` to the audit trail.
- **Runbook page:** `Docs/runbook/REPORTS.md`. OpenAPI files made again.

## Different from the LLD, and why
EPIC-API-06 describes background report jobs with a status page, stored files with signed links and schedules. Those need a queue and object storage, which the single-server deployment does not have. This release gives the answer in one request, built from the same data as the dashboard, and says so. **Not built:** report jobs and status, signed download links, retention of stored files, schedules, and a console page for reports (the download works from any signed-in session; a Reports page is the next small step). Tell me if you want the full job model instead.

## Open points
- Email on Railway (yours); a real tenant key for the conformance pack; ABC photos and answers.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3873 passed, 0 skipped, 3 xfailed; Vitest 1337) |
| Regression of this release | Pass (Playwright 290 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; role, period, gate, rate limit and safe cells tested) |
| PostgreSQL 16 run (PA-01) | Pass (84 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-10) |

Results: `test-results/regression/2026-12-10_release/` and the sprint folders.
