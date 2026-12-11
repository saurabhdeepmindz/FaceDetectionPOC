# Release R127 - Tenant dashboard: decision mix, recent checks with the person and match %, registered directory

Version 0.1 - cut 11 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (11 December 2026)**, code-complete and local; not yet pushed or deployed. Change request: CR-FDAPI-0002 addendum. Built after the owner asked for a dashboard like the platform one on the tenant administrator side, "additionally showcasing the details the platform administrator could not see as it was tenant data", and chose **"Add the person and match %"** (keep the matched person's outside ID and the match score on each check).

## Scope
| Story | Title | Epic | Sprints |
|---|---|---|---|
| US-TEN01-030, US-TEN01-031, US-TEN01-032 | Two new tiles and a decision mix; recent checks with the person and match %; registered directory with add and delete | EPIC-TEN-01 | S251, S252 |

Requirements (FRD addendum v0.12, Suggested until ABC confirms):
- FR-054.1: each verify or identify check shall keep the matched person's outside ID (never a name) and the match score; erasing a person shall clear that outside ID from earlier checks.
- FR-054.2: the tenant Dashboard shall show enrolled profiles, roaming filtered, a security decision mix, the recent checks (time, person, status, match %, response time) with quick filters (Passed, Spoof, Roaming) and a search, and the registered directory with Add and Delete (Delete asks first; a Viewer cannot add or delete).

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S251 | Migration 0038, the pipeline writes the person and score, the audit read and the dashboard figures | 3 | **Done 11 December 2026** |
| S252 | Console panels, browser journeys, gate and close | 3 | **Done 11 December 2026** |

## What changed
- **Migration 0038** adds `external_user_id` and `match_score` to `check_log` (nullable, indexed by tenant, group and person). The check log stays append-only for the app roles, with **one exception**: a column-level right to UPDATE `external_user_id` only, so that erasing a person can clear it. No other column can be changed (a PostgreSQL test proves a direct update of the outcome is refused).
- **Pipeline.** A verify keeps the asked outside ID and the similarity; an identify keeps the best candidate's score, and its outside ID only when it matched. No name, photo or vector is stored.
- **Erasure.** Erasing one person clears their outside ID from earlier checks in that tenant and group; erasing all faces clears it for the tenant. **The match score stays as a number alone**, with no link to anyone.
- **Audit read** `GET /admin/v1/logs` now returns `person` ({id, name}, the name read from the tenant's own directory) and `match_percent`, and accepts `kind` (passed, spoof, roaming) and `search` (request id, reason code, outside ID or name).
- **Dashboard read** adds `roaming_filtered`, `enrolled_profiles` and `decision_mix` to the summary.
- **Console.** Tenant Dashboard: tiles Enrolled profiles and Roaming filtered; the Security decision mix donut; "Recent checks" with chips and search, an expandable row and a link to the full Audit Log; "Registered directory" with search, Add person (goes to Employees) and Delete with confirmation (hidden for a Viewer). Older servers still work (the new fields default).
- **Privacy.** Privacy statement draft and the privacy proof pack now say the check log keeps the person's outside ID and score.

Files: migrations/versions/0038_check_log_person.py; libs/pipeline, libs/audit, libs/telemetry, libs/employees (erasure), libs/common (ROAMING_CODES); scripts/privacy_proof.py; frontend src/features/monitoring (AuditTrailPanel, DashboardPage, types, services), src/features/employees (DirectoryPanel), src/app/(console)/dashboard/page.tsx, tests/e2e/dashboard.spec.ts

Tests: backend service, migration and PostgreSQL tests (person, name, score, filters, roaming and enrolled counts, another tenant sees nothing, erasure clears the ID, only that column updatable); 9 new Vitest tests; 2 Playwright journeys (TC-TEN01-030-J40, TC-TEN01-032-S41).

## Not in this release
- Gate Kiosk, Batch Lab, Developer and X-Ray drawer of the sample screen.
- Photos of the person on the audit trail (never kept).

## Open points
- **Not pushed or deployed.** Needs the admin API first (it applies migration 0038 on start), then the recognition API (writes the new columns), then the console.
- Checks made before this release have no person or score.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `Docs/Pipeline/PIPELINE-STATUS.html`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 4227 passed, 3 xfailed; Vitest 1400 passed (187 files); structure checks pass; typecheck and lint clean) |
| Regression of this release | Pass |
| Security (S) cases | Pass (other tenant sees nothing; only the outside ID column is updatable; Viewer has no Add or Delete) |
| PostgreSQL 16 run | Pass (104 passed; migrations up, down, up) |
| Playwright | Dashboard spec 13 passed (11 earlier, 2 new) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** for local use (11 December 2026) |
