# Release R81 - Real models on Railway and the customer testing pack (EPIC-API-01, API-02, API-03)

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-10)** (R81 and R82 share one release gate run).

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-SEC01-024 | The image build fetches and checks the model files; the Railway device API runs the real models | S161 |
| US-API05-001 | A step-by-step testing pack for the tenant | S162 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S161 | Fetch and check the models at build, real models on Railway, photo check on the PC | 3 | **Done 2026-12-10** |
| S162 | Testing steps (md, html), checklist (xlsx), helper script, release note | 4 | **Done 2026-12-10** (backend 3739, Vitest 1332, Playwright 290, PostgreSQL 80) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
- **Railway:** the recognition (device) API image fetches the four model files at build time, checks each SHA-256 and refuses a changed file; `PIPELINE_STAND_INS=false` makes it use them. Real photos are now understood there. The service starts and answers; **a run with a real photo and a tenant key on Railway has not been done by me** (a key must come from the console) and is the first thing the tenant test does.
- **Check with real photos (PC):** four photos of the owner. Two good ones were enrolled; verify matched at 0.96 and 0.97, identify matched, and the two photos matched each other at 0.78. A photo with a small face was refused (`ROAMING_TOO_FAR`) and a blurred one (`TOO_BLURRY`). Enrol took about 4 s and verify or identify about 1 s on a laptop CPU.
- **Testing pack** (`Docs/customer-testing/`): `TESTING-STEPS.md` and `.html` (9 prerequisites, 21 steps with the expected result), `TESTING-CHECKLIST.xlsx` (a row per step, the *Done* column blank with Done, Failed, Not possible to pick, a notes column and a summary sheet) and `fdapi_test.py` (standard library only).
- The pack states that the test service is not the India production environment (the owner confirmed this wording).

## Client UAT
`Docs/customer-testing/TESTING-STEPS.md`.

## Open points
- **Not measured:** accuracy and spoof detection on ABC pictures; a different-person photo with a good face was not available, so the rejection of a different person was not measured on real photos (it was by hand earlier: 0.08).
- **Not built:** the standalone liveness and inspect-frame routes (503); the saved-policy reader.
- **Data location:** the test service runs on a shared cloud platform; production data for ABC should go to India (AWS Mumbai preferred).
- **Mail:** not working from Railway; tenants get a one-time link (R80).
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3739 passed, 0 skipped, 3 xfailed; Vitest 1332) |
| Regression of this release | Pass (Playwright 290 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; a changed model file stops the build and the start) |
| PostgreSQL 16 run (PA-01) | Pass (80 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-10) |

Results: `test-results/regression/2026-12-10_release/` and the sprint folders.
