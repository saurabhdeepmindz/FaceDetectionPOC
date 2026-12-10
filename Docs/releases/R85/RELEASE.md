# Release R85 - The integration pack for ABC's developers (EPIC-API-05)

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-10)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API05-001 | The reason code list and the integration guide | S169, S170 |
| US-API05-009 | The OpenAPI files are made from the code | S169 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S169 | Reason code reference, OpenAPI files | 3 | **Done 2026-12-10** (backend 3756) |
| S170 | Integration guide, close | 4 | **Done 2026-12-10** (Vitest 1332, Playwright 290, PostgreSQL 80) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it is
The folder `Docs/integration/` is what ABC's developers need (no code of the platform changed):
- `INTEGRATION-GUIDE.md` and `.html`: the calls and their fields, the real shape of an answer (copied from a run with the real models), the terminal flow (inspect-frame, then verify or identify), enrolment with the `Idempotency-Key`, what the tenant controls, errors and retries (HTTP 400, 401, 403, 413, 422, 429, 503), example code in Python, the decisions ABC still has to take (gate fallback Q-017, photos per check Q-002 and Q-008, webhook Q-009, terminal model OI-002) and a go-live checklist.
- `REASON-CODES.md` and `.html`: every failure code with HTTP status, message, hint and what the program should do. **Made from the code** by `scripts/export_reason_codes.py`; a test fails when the file differs from the code or when the guide lacks a route.
- `../openapi/`: the OpenAPI 3 files and the offline Swagger page, made again (the device API file was already current).
- The guide points to the testing pack helper `fdapi_test.py`.

## Open points
- **Wording to check before it goes to ABC:** the guide says the test service is not the India production environment (as you approved for the testing pack), and gives rules of thumb (3 refusals in a row, back-off 1, 2, 4 seconds) that are advice, not API behaviour.
- **Not built:** the terminal result block, the optional signed webhook (Q-009), the conformance pack.
- **Not measured:** accuracy and spoof detection on ABC pictures. The admin API OpenAPI file lists only its health route (the console routes are not in it); it is not part of ABC's pack.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3756 passed, 0 skipped, 3 xfailed; Vitest 1332) |
| Regression of this release | Pass (Playwright 290 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; the documents hold no key, address of a real tenant or secret) |
| PostgreSQL 16 run (PA-01) | Pass (80 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-10) |

Results: `test-results/regression/2026-12-10_release/` and the sprint folders.
