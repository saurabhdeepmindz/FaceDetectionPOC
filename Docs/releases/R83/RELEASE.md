# Release R83 - The standalone live-person and frame-guidance routes (EPIC-API-03, API-04)

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-10)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API03-001 | The live-person check on its own (`POST /v1/faces/liveness`) | S165 |
| US-API04-005 | Frame guidance (`POST /v1/faces/inspect-frame`) | S165 |
| US-API05-001 | The testing pack covers both calls | S166 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S165 | Wiring of the two routes | 3 | **Done 2026-12-10** (backend 3742) |
| S166 | Pack, helper, start script, close | 4 | **Done 2026-12-10** (Vitest 1332, Playwright 290, PostgreSQL 80) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
- **inspect-frame:** send one picture and a mode (`verify` or `enroll`); the answer says `ready`, the gate `code`, a short `hint` and the figures (face height, centre offset, angles, faces found). No log row. With the real models only.
- **liveness:** send 1 to 5 frames; the answer says live or refused with the reason code. It needs the tenant capability *Standalone live-person check* (Super Administrator, tenant page); without it HTTP 403 `FEATURE_NOT_ENABLED`. Every run is logged without the picture.
- **By hand (PC, real models, owner photos):** two photos gave `live` (`LIVE_MULTI_FRAME_VERIFIED`); a good picture was `ready`; a small face was `ready: false` with `ROAMING_TOO_FAR` and the hint `Step closer.`; with the capability off the answer was 403.
- **Limits used:** the platform defaults (the same as the Models and Parameters page shows). The wiring gap list now holds only the saved-policy reader.
- **Railway:** the device API is redeployed with the wiring.
- The start script now says *real models* or *stand-ins* from the switch (it said stand-ins by mistake).

## Client UAT
`Docs/customer-testing/TESTING-STEPS.md`, steps 21 and 22 (optional).

## Open points
- **Not built:** the saved tenant policy values steering the device API (deferred by the owner); the infrared option.
- **Not measured:** accuracy and spoof detection on ABC pictures (a printed photo or a screen was not tried).
- **Mail:** not working from Railway; tenants get a one-time link (R80).
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3742 passed, 0 skipped, 3 xfailed; Vitest 1332) |
| Regression of this release | Pass (Playwright 290 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; both routes need the key and the scope; the capability is checked before anything runs; no picture is logged) |
| PostgreSQL 16 run (PA-01) | Pass (80 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-10) |

Results: `test-results/regression/2026-12-10_release/` and the sprint folders.
