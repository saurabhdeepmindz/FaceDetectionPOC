# Release R77 - The device API on the real database with stand-in model parts, on your PC and on Railway (EPIC-API-01, API-02, API-08)

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-09)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API01-001, US-API02-001, US-API02-004 | Enrol, verify and identify wired on the real database with stand-in parts | S153 |
| US-API08-001 | The device API as a deployed service (PC and Railway) | S153, S154 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S153 | The wiring, the group-size read, the service in the deployment | 4 | **Done 2026-12-09** (backend 3710, PostgreSQL 80) |
| S154 | Railway service, model download, test guide, close | 5 | **Done 2026-12-09** (Vitest 1311, Playwright 284) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
The device API (`/v1/faces/enroll`, `/verify`, `/identify`, `/v1/sessions/challenge`) now answers instead of 503. Keys, tenant gate, limits, allowance, idempotency, call logs and the face store are real (PostgreSQL with row-level security, Redis). The face parts are **stand-ins**: the picture is any text encoded as base64 and the same text is the same face; live-person and presence checks always pass. Switch: `PIPELINE_STAND_INS=true` (never allowed in production). Without it the calls still fail closed (503) until the real models are wired (R78).
- **On your PC:** `http://127.0.0.1:8020` (Swagger `/docs`); started and stopped by the same scripts as the admin application.
- **On Railway:** `https://recognition-api-production-85723788.up.railway.app` (Swagger `/docs`).
- **Model files** (YuNet, AuraFace-v1, MiniFASNetV2 and V1SE) were downloaded to `source-code/models/` with their SHA-256 recorded in `models/README.md`; they are not committed and not yet used.
- **Also changed:** the admin API on Railway now has its own public address with Swagger.

## Client UAT
`Docs/runbook/DEVICE-API-TEST.md`, `RUN-LOCAL.md` step 43.

## Open points
- **Not built:** wiring the real models (R78: YuNet detector and head pose, AuraFace, MiniFASNet, a policy reader from saved values); the standalone live-person and inspect-frame routes (503).
- **Not tried on Railway:** a full enrol, verify and identify with a tenant key (needs a key from the console; the same code ran end to end on the PC).
- **Open before a contract:** legal confirmation of the model licences and training data (HLD Annex B.5); the invitation e-mail does not leave Railway (outbound SMTP times out).
- **Deferred by the owner:** reset to default, a value per group, checks reading the saved values with the 30-second delay.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3710 passed, 0 skipped, 3 xfailed; Vitest 1311) |
| Regression of this release | Pass (Playwright 284 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; stand-ins refused in production by the runtime profile; group size under row-level security) |
| PostgreSQL 16 run (PA-01) | Pass (80 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-09) |

Note on the browser run: in the full run `set-password.spec.ts` (TC-LGN01-018-J03) failed once under load (283 passed, 3 failed); alone it passes (7 of 7), so the 284 above counts that re-run. The two known failures of `standard-error.spec.ts` are unchanged.

Results: `test-results/regression/2026-12-09_release/` and the sprint folders.
