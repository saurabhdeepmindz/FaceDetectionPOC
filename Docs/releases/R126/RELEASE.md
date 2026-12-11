# Release R126 - Platform dashboard: platform-wide graphs on the Platform Overview page

Version 0.1 - cut 11 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (11 December 2026)**, code-complete and local; not yet pushed or deployed. Change request: CR-FDAPI-0002 addendum. Built after the owner asked whether the graphs in a sample screen (latency trend, decision mix, audit trail, tiles) could be made for the platform administrator, and then said "build the platform-wide version as release".

## Scope
| Story | Title | Epic | Sprints |
|---|---|---|---|
| US-PLT03-020, US-PLT03-021 | Platform-wide tiles, outcome mix, response-time and checks graphs, refusal reasons and busiest tenants; one tenant can be chosen | EPIC-PLT-03 | S249, S250 |

Requirement (FRD addendum v0.12, Suggested until ABC confirms):
- FR-052.1: A platform administrator or support person shall see, on the Platform Overview page, the checks of all tenants (or of one chosen tenant) for a period of up to 92 days as tiles, a decision mix, a response-time graph, a checks graph, refusals by reason and the busiest tenants; every figure shall be a count or a time and never a person, name, photo or face; a tenant person shall be refused.

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S249 | Tests first and the building (back end and console) | 3 | **Done 11 December 2026** |
| S250 | Gate and close | 2 | **Done 11 December 2026** |

## What changed
- **Two read-only routes** `GET /admin/v1/platform/dashboard` (tiles, outcome mix, refusals by reason, busiest tenants, tenant list for the filter) and `GET /admin/v1/platform/dashboard/series` (points for the graphs, by hour or day). Filters: `from`, `to` (days, IST, up to 92 days back, default the last 7 days), `tenant` (one tenant) and `step`. Super Administrator and Support may read; a tenant person is 403; no session is 401; a bad filter is 400. Answers are no-store.
- **Numbers only.** The read selects counts, times, refusal reason codes and tenant names. It never selects a person, an outside ID, a template, a photo or a request ID. A test (TC-PLT03-020-S03) checks the answer holds no such word. Test calls are never counted, and only verify and identify are counted, as on the tenant Dashboard.
- **Roaming told apart.** A refusal for where the face stands (too far, off centre, head turned or tilted) is counted as "roaming filtered"; a refusal as a fake as "spoofs blocked"; the rest as "other refusals".
- **Console.** The Platform Overview page has a new section "Platform dashboard": filters (From, To, Tenant), six tiles (checks, verified, spoofs blocked, roaming filtered, tenants with checks, response time p95), the Security decision mix donut with a legend that also gives each count in words, the response-time graph (average, p95, target line), the checks graph, refusals by reason and the busiest tenants table. Tenant names are plain text.
- **No migration.** The platform role already reads the check log of every tenant (row-level security policy of R15); the PostgreSQL gate proved the read.

Files: libs/telemetry (repositories/platform_dashboard_read, services/platform_dashboard_service.py), apps/admin_api (routers/monitoring/platform_dashboard_router.py, composition/dashboard_composition.py), frontend src/features/monitoring (types, services, constants, hooks/usePlatformDashboard.ts, components OutcomeDonut, PlatformDashboardPanel, PlatformDashboardRoute), src/app/(console)/platform/overview/page.tsx, tests/e2e/platform-overview.spec.ts

Tests: 12 service tests, 2 route tests, 1 PostgreSQL test (TC-PLT03-020-F01, F02, S01 to S04, J01, P01; TC-PLT03-021-F01); 7 front-end service and reader tests, 5 panel, route and donut tests (TC-PLT03-020-F10 to F12, J20); 2 Playwright journeys (TC-PLT03-020-J30, J31)

## Not in this release
- **Enrolled profiles tile, person-level audit trail and the directory.** The platform cannot read a tenant's people or per-person checks by design (privacy rule); those stay on the tenant console.
- **CSV export of the platform panels** and per-hour roll-up tables: not needed at current volumes (the read goes to the check log directly).
- Gate Kiosk, Batch Lab, Developer and X-Ray drawer of the sample screen: not part of this console.

## Open points
- Not pushed or deployed. It needs a deploy of the admin API and of the console; no migration.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `Docs/Pipeline/PIPELINE-STATUS.html`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3995 passed, 3 xfailed; Vitest 1390 passed (185 files); structure checks pass; typecheck and lint clean) |
| Regression of this release | Pass (see Tests above) |
| Security (S) cases | Pass (tenant people refused; the answer holds no person) |
| PostgreSQL 16 run | Pass (102 passed; migrations up, down, up; the new cross-tenant read test passed) |
| Playwright | Platform overview spec 8 passed (6 earlier, 2 new) with the admin API stood in for by stubbed routes |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** for local use (11 December 2026) |
