# Release R120 - Report jobs with status, signed download links and schedules

Version 0.1 - cut 11 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (11 December 2026)**, code-complete and local; not yet pushed or deployed. Change request: CR-FDAPI-0002 addendum. Built after the owner said "Start with item 2, then 1, 3 and 5" from the list of epics that can be completed.

## Scope
| Story | Title | Epic | Sprints |
|---|---|---|---|
| US-API06-013 | Report jobs with status, signed download links and schedules | EPIC-API-06 | S237, S238 |

Requirement (FRD addendum v0.11, Suggested until ABC confirms):
- FR-046.1: A tenant Administrator shall ask for a report to be made in the background, see its state, download a finished one through a ten-minute signed link, and keep up to five schedules that make a report by themselves at 02:00 India time.

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S237 | Tests first and the building | 3 | **Done 11 December 2026** |
| S238 | Gate and close | 2 | **Done 11 December 2026** |

## What changed
New tables report_jobs and report_schedules (migration 0036, row-level security, the tenant purge function widened). A worker in the admin API builds one queued job at a time (scheduled jobs first, then an expiry sweep). Routes under /admin/v1/reports: POST/GET /jobs, GET /jobs/{id}, POST /jobs/{id}/link, GET /download?token= (the signed link is the credential; a bad, changed or old link is one 404), POST/GET/DELETE /schedules. Limits: 3 waiting jobs, 5 schedules, 20 listed, a finished report kept 7 days, a file at most 1 MB. A link is signed with a key derived from the audit key, never the audit key itself. The Reports page has a new section: ask for a report to be made later, a job table with Download, and schedules.

Files: libs/telemetry (models, repositories/report_job, services/report_job_service, report_worker_service, signed_link_service, errors), apps/admin_api (routers/monitoring/report_jobs_router.py, schemas/reports, composition, main), migrations/versions/0036_report_jobs.py, scripts/privacy_proof.py; frontend features/reports (reportJobs.service, ReportJobsPanel)

Tests: 20 service tests, 6 route tests, 5 migration tests (sqlite), 12 front-end tests (TC-API06-013-J01..J23, S20, S21, C20..C23, F01, F02); privacy proof pack regenerated

## Recommendations this release is built on
- R-23 A report file is kept in the database for 7 days and then emptied (report data holds counts only, no people). R-24 Schedules run at 02:00 India time, catch up with one job only, never a burst.

## Customer testing
The customer testing steps and checklist (`Docs/customer-testing/`, version 0.3) now have steps 24 to 29 for the newer features (duplicate guard, look-alike flag, Accuracy page, key-based figures, report made later, schedules). The head-turn and flash challenges, group-photo identify and the allowance are listed as not part of the customer test.

## Not in this release
- Threshold tuning on ABC pictures (A5): still blocked on the pictures.

## Open points
- Migration 0036 and the widened purge function passed the PostgreSQL 16 gate on 11 December 2026 (migrations up, down, up; 101 tests, including the tenant purge with report rows and the isolation proof). The admin API is not yet deployed with it. The new section was proved in a browser against stubbed routes (not against the live worker); a real run on the live Railway console on 11 December 2026 (a tenant Administrator asked for a report, it was built by the worker and downloaded) worked; the first try was refused only because the period was 41 days (the limit is 31), and the refusal message now says so. The admin API's Swagger file does not list the Reports routes (it never did).
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `Docs/Pipeline/PIPELINE-STATUS.html`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 4149 passed, 3 xfailed (libs, apps, tests, scripts); capture agent 42 passed; Vitest 1357 passed; structure checks pass for backend and front end) |
| Regression of this release | Pass (see Tests above) |
| Security (S) cases | Pass (secrets scan, structure and security suites clean) |
| PostgreSQL 16 run (PA-01) | Pass on 11 December 2026 (101 passed; migration 0036 up, down, up; purge test now seeds and deletes report_jobs and report_schedules) |
| Playwright | Reports spec 5 passed on 11 December 2026 (3 earlier, J43 job and signed link, J44 schedules and refusals); the admin API stood in for by stubbed routes |
| Real models and real people | Not run on real attack material or real flash captures |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** for local use (11 December 2026) |
