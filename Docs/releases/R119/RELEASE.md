# Release R119 - Monthly allowance counts the stand-alone live-person check and is on by default

Version 0.1 - cut 11 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (11 December 2026)**, code-complete and local; not yet pushed or deployed. Change request: CR-FDAPI-0002 addendum. Built after the owner said "Start with item 2, then 1, 3 and 5" from the list of epics that can be completed.

## Scope
| Story | Title | Epic | Sprints |
|---|---|---|---|
| US-PLT02-006 | Monthly allowance counts the stand-alone live-person check and is on by default | EPIC-API-02, EPIC-PLT-02 | S235, S236 |

Requirement (FRD addendum v0.11, Suggested until ABC confirms):
- FR-030.4: The monthly allowance shall count every check that uses the live-person model, including the stand-alone live-person check; it shall warn at 80 per cent and stop at 100 per cent, unless the platform owner switches enforcement off.

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S235 | Tests first and the building | 3 | **Done 11 December 2026** |
| S236 | Gate and close | 2 | **Done 11 December 2026** |

## What changed
The stand-alone /v1/faces/liveness route now goes through the allowance guard. The setting ENFORCE_MONTHLY_ALLOWANCE now defaults to on, as decided by the owner on 9 December (TBD-PLT02-03: warn at 80, stop at 100). Found while checking the pending list: the request limit and the allowance were already read from tenant limits in the live path (R70s), and the stand-alone route already existed, so those pending lines were stale and are removed.

Files: apps/recognition_api/routers/liveness/liveness_router.py, config/security_settings.py, tests/api/test_tenant_limits_on_device_api.py

Tests: TC-PLT02-006-J07..J09

## Recommendations this release is built on
- R-22 Allowance enforcement is on by default (owner decision TBD-PLT02-03); set ENFORCE_MONTHLY_ALLOWANCE=false to go back.

## Not in this release
- Threshold tuning on ABC pictures (A5): still blocked on the pictures.

## Open points
- A tenant with no limit set is unlimited, as before. Whoever deploys must know the setting is now on (.env.example and the runbook say so).
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `Docs/Pipeline/PIPELINE-STATUS.html`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 4149 passed, 3 xfailed (libs, apps, tests, scripts); capture agent 42 passed; Vitest 1357 passed; structure checks pass for backend and front end) |
| Regression of this release | Pass (see Tests above) |
| Security (S) cases | Pass (secrets scan, structure and security suites clean) |
| PostgreSQL 16 run (PA-01) | Not run for R117 to R120 (no Docker on this PC); needed for migration 0036 (R120) |
| Playwright | Not re-run |
| Real models and real people | Not run on real attack material or real flash captures |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** for local use (11 December 2026); the PostgreSQL run comes before a deploy of R120 |
