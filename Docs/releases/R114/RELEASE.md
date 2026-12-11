# Release R114 - Nose parallax and a real flash-colour check

Version 0.1 - cut 11 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (11 December 2026)**. Change request: CR-FDAPI-0002 (gap A7 (completion)). Built after the owner asked for the partly built P2 and P3 items to be completed.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API03-021 | Nose parallax and a real flash-colour check | S227, S228 |

Requirement (FRD v0.10, Suggested until ABC confirms):
- FR-017.10: The burst check shall also measure the nose against the eyes and mouth between photos (a flat picture leaves no nose movement of its own) and, when the challenge asked for flash colours, whether the face takes on each colour shown; a burst that fails either, with a score that is not clearly real, shall be refused with the existing reason codes.

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S227 | Tests first and the building | 7 | **Done 11 December 2026** |
| S228 | Gate and close | 3 | **Done 11 December 2026** |

## What changed
Two signals that were missing from the burst check are now built. (1) Nose parallax: a real head is round, so when it moves the nose shifts differently from the eyes and mouth; a held photo or screen moves as one flat sheet. (2) Flash colours: the challenge can already hand the terminal four colours to show; the check now reads the colour of the face in each photo and refuses a face that does not take on the colour shown (a recording or a picture does not react to the light). The colours are now part of the challenge id (it starts with fl.), so nothing extra is stored.

- Tests first: parallax of flat and round heads, flash response of reacting, dull and wrong-order pictures, rules 8 and 9, the challenge id
- Nose parallax service (affine fit of eyes and mouth corners; nose residual as a share of the eye distance)
- Flash-colour response in the burst signals (face tint toward the colour shown)
- Decision rules 8 (flat nose) and 9 (no flash response), new settings with ranges and off switches
- Flash colours derived from the challenge id; id of a flash challenge starts with fl.; colours handed from the pipeline to the burst check
- Wiring of the parallax service with the real detector; existing fakes accept the new argument
- Changed the text that said the colours were not part of the decision

Files: libs/ml_runtime/services/face_parallax_service.py (new); libs/ml_runtime/services/opencv_burst_signals_service.py; libs/liveness/policies/burst_decision_policy.py; libs/liveness/services/burst_liveness_service.py; libs/liveness/services/challenge_service.py; config/liveness.py; libs/pipeline/services/capture_stage_service.py, live_person_stage_service.py, check_pipeline_service.py; apps/recognition_api/runtime/pipeline_wiring.py

## Recommendations this release is built on
- R-16 Flash colours are a real check now (the owner asked for the partly built items to be completed): it runs only when the terminal asked for flash colours with the challenge, so a terminal that does not flash is never judged by it.
- R-17 The new rules refuse only a score under 0.85 and reuse the reason codes PLANAR_MOTION_SPOOF_DETECTED and SCREEN_GLARE_SPOOF_SUSPECTED (no contract change); both have off switches (`FDAPI_LIVENESS_PARALLAX_ENABLED`, `FDAPI_LIVENESS_FLASH_CHECK_ENABLED`).

## Not in this release
- Threshold tuning on ABC pictures (A5): still pending.

## Open points
- The limits (parallax 0.03, flash response 0.004, motion 0.15) are not tuned: no real attack material and no real flash captures exist yet (A5). Made-up pictures prove the arithmetic only.
- A terminal must ask for the colours (`GET challenge?flash=true`), show them on its screen and take one photo per colour; the capture agent does not do this yet.
- A person in strong daylight may show a weak flash response: the rule only refuses when the score is also below 0.85.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `Docs/Pipeline/PIPELINE-STATUS.html`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3838 passed, 3 xfailed (libs, apps, tests); scripts 237 passed; capture agent 30 (last run R113); structure check passes) |
| Regression of this release | Pass (31 new tests: rules 8 and 9 (6), parallax and flash measures (13), challenge id and wiring (12); the whole backend suite passed) |
| Security (S) cases | Pass (secrets scan, structure and security suites clean) |
| PostgreSQL 16 run (PA-01) | Last run in R105; no database or migration change |
| Vitest and Playwright | Not re-run (no console change) |
| Real models and real people | Not run on real attack material or real flash captures |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (11 December 2026) |
