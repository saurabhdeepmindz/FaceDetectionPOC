# Release R118 - Accuracy page: key-based routes and the test pack

Version 0.1 - cut 11 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (11 December 2026)**, code-complete and local; not yet pushed or deployed. Change request: CR-FDAPI-0002 addendum. Built after the owner said "Start with item 2, then 1, 3 and 5" from the list of epics that can be completed.

## Scope
| Story | Title | Epic | Sprints |
|---|---|---|---|
| US-TEN10-005, US-TEN10-008 | Accuracy page: key-based routes and the test pack | EPIC-TEN-10 | S233, S234 |

Requirement (FRD addendum v0.11, Suggested until ABC confirms):
- FR-045.1: An integrator with a read key shall read the tenant's accuracy parameters, evaluations and step timings, and export a panel as CSV, from /v1/telemetry; the tenant comes from the key, never from the request, and every export is audited.

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S233 | Tests first and the building | 3 | **Done 11 December 2026** |
| S234 | Gate and close | 2 | **Done 11 December 2026** |

## What changed
Four key-based routes under /v1/telemetry: GET /parameters, /evaluations, /steps and /export?panel= (CSV, audited, 503 when no audit writer). A key reads as a Viewer; the only query names are run and panel. A 13-test pack covers story 008 (tenant isolation, no personal data in any panel, no-store headers, export audit). The integration guide, OpenAPI and reason codes were regenerated.

Files: apps/recognition_api/routers/telemetry/telemetry_router.py, runtime/telemetry_wiring.py, runtime/real_wiring.py, documentation/openapi_enrichment.py; tests/api/test_telemetry_accuracy_route.py, tests/security/test_accuracy_epic_pack.py; Docs/integration, Docs/openapi

Tests: TC-TEN10-005-P01..S07 and the 13-test pack for US-TEN10-008

## Recommendations this release is built on
- R-21 A read key may export an accuracy panel as CSV (audited), the same as a console Viewer.

## Not in this release
- Threshold tuning on ABC pictures (A5): still blocked on the pictures.

## Open points
- No evaluation has run on real ABC pictures, so the routes return 'no evaluation yet' until one is stored. Not run on PostgreSQL in this release (the same repositories were proved on PostgreSQL for the console in R60).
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
