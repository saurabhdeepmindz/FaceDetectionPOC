# Release R123 - Acceptance tools: load and spike run, route inventory, scale-out and acceptance runbook

Version 0.1 - cut 11 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (11 December 2026)**, code-complete and local; not yet pushed or deployed. Change request: CR-FDAPI-0002 addendum. Built after the owner asked for the epics that do not depend on ABC to be implemented.

## Scope
| Story | Title | Epic | Sprints |
|---|---|---|---|
| US-API09-005, US-API09-006, US-API09-007 | Acceptance tools: load and spike run, route inventory, scale-out and acceptance runbook | EPIC-API-09, EPIC-API-08 | S243, S244 |

Requirement (FRD addendum v0.12, Suggested until ABC confirms):
- FR-043.2: The platform shall give the acceptance round a command that runs a steady, spike and recovery load against a running API and checks the targets, a command that lists every route with who may use it, and a written scale-out and acceptance procedure.

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S243 | Tests first and the building | 3 | **Done 11 December 2026** |
| S244 | Gate and close | 2 | **Done 11 December 2026** |

## What changed
`scripts/load_run.py` sends requests from a number of workers in three phases (steady, then a spike of up to ten times the workers for a third of the time, then recovery) and checks each phase against the targets: average and 95th percentile up to 250 ms, at least 15 requests a second, server errors up to 0.1 per cent; a refused connection counts as a server error and a 429 is counted apart. The key is read from `FDAPI_LOAD_KEY`, goes only in the header and is never printed or saved. `scripts/route_inventory_report.py` walks both APIs with the same helper as the security test and prints every route as guarded, public or OPEN (exit 1 on any open route). New runbooks `Docs/runbook/SCALE-OUT.md` (what is shared and what is per process, with the one finding on repeated signed calls) and `Docs/runbook/ACCEPTANCE-RUN.md` (the order of the acceptance commands and what to keep as evidence). The device API was already part of the one-server deployment package (docker-compose.deploy.yml, since R78), which the procedure confirms.

Files: backend/scripts/load_run.py, route_inventory_report.py (+ tests), Docs/runbook/SCALE-OUT.md, ACCEPTANCE-RUN.md

Tests: 6 load-run tests, 3 route-inventory tests (TC-API09-005-P01, P02, S01, F01; TC-API09-006-J01, S01; TC-API09-007-P01, S01, J01)

## Not in this release
- **No load figure has been measured yet.** The load run was tried only against a local test server. The throughput on the 8-core and T4 servers needs those servers; the accuracy and spoof evaluation needs ABC pictures.
- Cloud service in India (API-08-007) is your hosting choice, not built.

## Open points
- Migration 0037 (R122) passed the PostgreSQL 16 gate on 11 December 2026 (migrations up, down, up; 101 tests, including the tenant purge with group_gate_limits). Nothing of R121 to R123 is pushed or deployed yet; the admin API needs migration 0037 on Railway before R122 works there.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `Docs/Pipeline/PIPELINE-STATUS.html`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 4207 passed, 3 xfailed (libs, apps, tests, scripts); capture agent 43 passed; structure check pass) |
| PostgreSQL 16 run | Pass on 11 December 2026 (101 passed; migration 0037 up, down, up) |
| Regression of this release | Pass (see Tests above) |
| Security (S) cases | Pass (structure and security suites clean; route inventory has no open route) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** for local use (11 December 2026) |
