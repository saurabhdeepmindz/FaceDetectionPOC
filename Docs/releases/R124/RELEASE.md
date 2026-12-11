# Release R124 - Photos per check as a setting (one by default)

Version 0.1 - cut 11 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (11 December 2026)**, code-complete and local; not yet pushed or deployed. Change request: CR-FDAPI-0002 addendum. Built after the owner said ABC's terminal is a normal PC with a built-in webcam that sends one photo for each check, and asked for the number to be a setting.

## Scope
| Story | Title | Epic | Sprints |
|---|---|---|---|
| US-API02-002 | Photos per check as a setting | EPIC-API-02 | S245, S246 |

Requirement (FRD addendum v0.12, Suggested until ABC confirms):
- FR-030.5: The number of photos a terminal sends for each check shall be a setting (one by default, 1 to 5); a verify or identify call with fewer photos than the setting shall be refused with 400 naming `frames`.

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S245 | Tests first and the building | 3 | **Done 11 December 2026** |
| S246 | Gate and close | 2 | **Done 11 December 2026** |

## What changed
- **Server:** new platform setting `FDAPI_RECOGNITION_PHOTOS_PER_CHECK` (1 to 5, default 1) in `RecognitionSettings.photos_per_check`. It is the fewest photos a verify or identify call must hold. At 1 (the default) any number from 1 to 5 is accepted, and a single photo is judged by the single-photo live-person check, which the result marks as the weaker tier. A call below the setting gets 400 INVALID_REQUEST for `frames` before any picture is opened. A head-turn answer carries its own burst and is not counted. Enrolment keeps its own rule.
- **Capture agent:** `--photos` now takes 1 to 5; the default is 1, or the value of the environment variable `FDAPI_PHOTOS_PER_CHECK`. One photo is sent as `image` (the server takes two to five as `frames`). With one photo the head-turn challenge cannot be asked (it needs a burst); the flash check takes its own four photos when `--flash` is given.
- **How to change it:** server: set `FDAPI_RECOGNITION_PHOTOS_PER_CHECK` on the recognition API and restart; PC: `fdapi-agent check --group <g> --photos 3` or set `FDAPI_PHOTOS_PER_CHECK=3`.

Files: config/recognition.py, libs/pipeline (ports/policy_reader_port.py, ports/policy_fakes.py, services/check_pipeline_service.py), apps/recognition_api/runtime/pipeline_wiring.py, capture-agent fdapi_agent (agent.py, api_client.py, cli.py)

Tests: 3 pipeline tests, 2 setting tests, 1 contract test, 3 capture agent tests (TC-API02-002-P40, P41, C40 to C42)

## Owner decisions recorded with this release (11 December 2026)
ABC's terminal is a normal PC with a built-in webcam (the capture agent applies); the webhook is not built (Q-009 closed); photos per check: one, as a setting; gate fallback: deny with a clear message (Q-017); hosting: local and Railway for now, AWS maybe later. The pipeline status, pending epics and open-decisions pages record them.

## Not in this release
- **A single photo is a weaker live-person check.** The result says so; a spoof measured on ABC's pictures is still to be done (A5).
- The setting is for the whole platform, not for one tenant.

## Open points
- Railway runs the old setting (default one photo) until the recognition API is deployed with this release.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `Docs/Pipeline/PIPELINE-STATUS.html`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 4212 passed, 3 xfailed (libs, apps, tests, scripts); capture agent 46 passed; structure check pass) |
| Regression of this release | Pass (see Tests above) |
| Security (S) cases | Pass |
| PostgreSQL 16 run | Not needed (no migration) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** for local use (11 December 2026) |
