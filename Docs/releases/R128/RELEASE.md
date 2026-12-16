# Release R128 - The frame guide uses the same limits as the checks; API testing columns for customer testing

Version 0.1 - cut 16 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (16 December 2026)**. Change request: CR-FDAPI-0002 addendum. Found in round 2 of the Railway device API test (16 December 2026): `POST /v1/faces/inspect-frame` answered "ready" for photos that verify and identify then refused. The owner asked that the guide use the same limits as verify.

## Scope
| Story | Title | Epic | Sprint |
|---|---|---|---|
| US-API04-005 | Frame guidance uses the gate and limits of the checks | EPIC-API-04 | S253 |

Requirement (FRD addendum v0.12, Suggested until ABC confirms):
- FR-022.3: the answer of `inspect-frame` shall agree with what a check would do with the same photo: the same gate, the same limits (the tenant's saved values, then the group's overrides), so a photo that verify, identify or enrol would refuse for head turn or tilt, blur, brightness, a second face, size or position is never "ready" (live-person results need a burst and stay outside the guide). A refusal shall still return the measured figures.

## What changed
- **One gate for the guide and the checks.** `inspect-frame` now asks the capture stage's own gate (`CaptureStageService.inspect`) with the same profile as a check. Before, it used a looser presence gate: the saved head angle was used as the pitch limit (a pitch of 20.7 to 24.6 degrees was "ready" while checks refuse above 20), and it had no blur, brightness or second-face rule. (The spoof flag is a live-person result that needs the burst; it is not part of the one-photo guide, so a photo flagged as spoof in a check can still be "ready" here. Use the liveness call for that.)
- **Figures on a refusal.** A refused verdict carries the measured figures of the first photo (pitch, yaw, roll, size, sharpness, brightness, faces found), so the guide can show them. Checks ignore them, their behaviour is unchanged.
- **New piece** `CaptureInspectService` (device API runtime): maps the verdict to the guide's answer (ready, code, hint, figures), a bad mode is refused, a model failure is "model unavailable" (503), an unreadable photo is INVALID_IMAGE.
- **Customer testing.** The checklist (and the results workbook) has two new columns, **API to call (method and exact URL)** and **Payload, values or approach**, on every step; a new section 7 of the testing steps ("Testing the API without Swagger") gives the exact address and body per step and **how to test a live photo** (three ways: inside every check; `POST /v1/faces/liveness`; the challenge `POST /v1/sessions/challenge` and `POST /v1/faces/challenge-complete`). The helper `fdapi_test.py` gains `--save-body body.json` (writes the JSON for Postman or curl and sends nothing), `challenge`, `complete` and `--challenge-id`.

Files: libs/pipeline/services/profile_gate_service.py, capture_stage_service.py; apps/recognition_api/runtime/capture_inspect_service.py, pipeline_wiring.py; Docs/customer-testing (TESTING-STEPS, both checklists, fdapi_test.py)

Tests: new `test_capture_inspect_service.py` (ready with figures; head tilt, blur, dark, two faces and no face each refused with the same code as `capture.run` on the same photo; saved limits are honoured; bad mode, unreadable photo, failing model; prepare), a refusal-figures test and an inspect test in the pipeline service tests.

## Not in this release
- A group in the `inspect-frame` request: the guide uses the tenant's saved limits, not a group's own overrides (the checks do use them). Suggested follow-up.
- Removal of the old `InspectFrameService` (unused now; its tests still pass).

## Open points
- Deployed to the Railway recognition API only (no migration, no console or admin change), deployment 5b8e2bfc SUCCESS. Checked live on the round 2 photos: head tilt (8 photos), blur, two faces refused as "not ready" with the same code as verify; good photos ready.
- The test key printed once by mistake on 16 December must be revoked by the owner.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `Docs/Pipeline/PIPELINE-STATUS.html`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend libs, apps, tests/security, tests/api, scripts: 4169 passed, 3 xfailed; pipeline and device API suites 346 passed after the last two tests; structure check pass) |
| Regression of this release | Pass |
| Security (S) cases | Pass (no new input; the guide still needs the key and counts a call) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (16 December 2026) |
