# Release R99 - Purge of an offboarded tenant's records after its keep period

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-10)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-PLT01-015 | The other records of an offboarded tenant are deleted after its keep period | S197, S198 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S197 | Migration 0035, repository, service | 3 | **Done 2026-12-10** (backend 3899) |
| S198 | Setting, PostgreSQL proof, deploy, close | 5 | **Done 2026-12-10** (Vitest 1345, Playwright 293, PostgreSQL 92) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
- When a tenant has been offboarded and its keep period (12 months by default, set per tenant) has passed, an hourly job deletes the tenant's remaining records: people, face data, devices, keys, groups, limits and settings, usage, check history, evaluation records, upload records, accounts with their sessions and second factors. Storage and face data were already deleted at offboarding (R89).
- **What stays:** the tenant row (marked `purged_at`, as the record that the tenant existed), the audit trail and the deletion records.
- **Safety is inside the database.** The deletion is one database function that refuses unless the tenant is offboarded, its keep date has passed and it was not purged before; a live, suspended or early tenant cannot be touched, even by mistake. Only the platform role may run it; no table got a wider delete right, so the append-only check history stays protected from the app role.
- One tenant failing does not stop the others; each success writes the audit row `tenant_data_purged` with the number of rows only.
- A PostgreSQL test lists every table that has a tenant column and fails if a new one is not classified, so a later table cannot be forgotten.

## Deviation note for the owner
- The LLD says an offboarded tenant is final; this release follows your rule "storage deleted at offboarding, other data stays inactive for the record, keep period per tenant" and ends the keep period with deletion.
- **The job is OFF by default** (`TENANT_PURGE_ENABLED=false`) because deletion cannot be undone. Nothing is deleted on Railway until you set it to true. Migration 0035 only adds the column and the function.

## Not in this release
- Report jobs, signed links and schedules; the hourly roll-up of the dashboard (not needed below about 10,000 checks a day).
- The separation pack (014).

## Open points
- Switching `TENANT_PURGE_ENABLED` on is your decision.
- Accuracy and spoof on ABC pictures, load runs, hosting choice (AWS Mumbai).
- **Epics still pending:** `Docs/Pipeline/PIPELINE-STATUS.html`, `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3899 passed, 0 skipped, 3 xfailed; Vitest 1345) |
| Regression of this release | Pass (Playwright 293 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; function refuses early and live tenants; the app role cannot run it) |
| PostgreSQL 16 run (PA-01) | Pass (92 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-10) |

Results: `test-results/regression/2026-12-10_release/` and the sprint folders.
