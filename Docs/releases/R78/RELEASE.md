# Release R78 - The real face models in the device API (EPIC-API-01, API-02, API-03, API-04)

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-09)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API04-001, US-API01-002 | Real face detection, head angles and picture figures for the presence gate | S155 |
| US-API01-004, US-API03-002 | Aligned face template (AuraFace) and live-person score on face crops (MiniFASNet) | S155 |
| US-API01-001, US-API02-001, US-SEC01-024 | The real parts wired behind one switch; model files checked against a manifest | S156 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S155 | Detector, head angles, picture figures, aligned template, face-crop live check, mixed-size fix | 5 | **Done 2026-12-09** (backend 3725) |
| S156 | Wiring, model folder and manifest, proof with real photos, guides, close | 6 | **Done 2026-12-09** (Vitest 1311, Playwright 284, PostgreSQL 80) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
With `PIPELINE_STAND_INS` off (the default on your PC) the device API reads real photos: YuNet finds the face and its five landmarks; the presence gate judges size, position, angle, sharpness and light with the existing rules (`NO_FACE`, `ROAMING_TOO_FAR`, `FACE_OFF_CENTER`, `HEAD_TURNED_AWAY`, `TOO_BLURRY`, `TOO_DARK` and the others); the face is straightened to 112 by 112 and AuraFace-v1 makes the 512-number template; MiniFASNetV2 and V1SE score the 2.7 and 4.0 face crops; the burst check uses the frames' motion. Enrol, verify and identify then work on real faces through the same routes, keys, limits and logs as in R77. Frames of different sizes are a 400 (before, a fault).
- **Proof (one public sample face, laptop CPU):** enrol with two frames; verify with two other frames of the same face matched at 0.966; identify matched at 0.966; a face about 39 px high was refused (`ROAMING_TOO_FAR`); a grey picture was refused (`NO_FACE`). By hand, the same face again scored 0.92 and a different face 0.08. A template took about 2.7 s on the first call (model load), a live score about 0.3 s.
- **Model files:** `source-code/models/` with `models.manifest.json` (SHA-256 of the four files, committed) and `fetch-models.sh`; mounted read-only into the device API on your PC. A listed file that is missing or changed stops the service from starting.
- **Railway stays on stand-ins:** the device API there keeps `PIPELINE_STAND_INS=true` (the models were not deployed to Railway).
- OpenCV (headless) is now in `pyproject.toml` and `uv.lock`.

## Client UAT
`Docs/runbook/DEVICE-API-TEST.md`, `RUN-LOCAL.md` step 43.

## Open points
- **Not measured:** accuracy, spoof detection (a printed photo or a screen) and speed on ABC pictures and on a gate camera; the head-angle figures come from the landmarks and need calibration on ABC photos.
- **Not built:** the check reading the tenant's saved policy values (the platform defaults are used); the standalone live-person and inspect-frame routes (503).
- **Not deployed:** the real models on Railway (stand-ins there; a decision for the owner, about 4 vCPU and 8 GB are advised).
- **Open before a contract:** legal confirmation of the model licences and training data (HLD Annex B.5); the invitation e-mail does not leave Railway (the Hobby plan blocks outbound SMTP).
- **Deferred by the owner:** reset to default, a value per group, checks reading the saved values with the 30-second delay.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3725 passed, 0 skipped, 3 xfailed; Vitest 1311) |
| Regression of this release | Pass (Playwright 284 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; models checked against the manifest; a missing model fails closed; no face is never live) |
| PostgreSQL 16 run (PA-01) | Pass (80 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-09) |

Results: `test-results/regression/2026-12-09_release/` and the sprint folders.
