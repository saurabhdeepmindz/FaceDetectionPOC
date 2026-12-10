# Release R106 - Head-turn challenge and completion route

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (10 December 2026)**. Change request: CR-FDAPI-0001 (`Docs/change-requests/CR-FDAPI-0001-gap-analysis-p1-v0.1.md`).

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API03-018 | Head-turn challenge and completion route | S211, S212 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S211 | Tests first and the building | 6 | **Done 10 December 2026** |
| S212 | Gate and close | 3 | **Done 10 December 2026** |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What changed
A borderline burst is no longer a flat refusal: the terminal is asked for one head turn, and the check is run again on the new photos.

- Tests first: policy, services, Redis turn store, pipeline, the route, the error body details
- Burst decision returns `HEAD_TURN_CHALLENGE_REQUIRED` for a plainly present but unclear face (mean score at or above 0.36, or 0.26 when dim)
- Build `HeadTurnChallengeService`, `HeadTurnCheckService` and `RedisTurnStoreService` (single-use, tenant-bound, no photo or face record kept)
- Add `CheckPipelineService.complete` and the route `POST /v1/faces/challenge-complete`; standard error body gets `details`
- New pass code `LIVE_3D_HEAD_TURN_VERIFIED`; single-photo, enrolment and standalone routes never offer a challenge
- Regenerate the OpenAPI files, the reason-code list and the integration guide

LLD: `Docs/modules/API/lld/EPIC-API-03/` (v0.2 change list). Stories and test cases: `Docs/modules/API/stories/STORIES-ADDENDUM-R103-R106-v0.1.md`.

## Not in this release
- Threshold tuning on ABC's own pictures (action A5): there are no ABC pictures yet, so every value above is a default until measured.
- The front-end and terminal changes that use the new reply (the console shows no new screen).

## Open points
- A borderline real person is asked to turn the head once instead of being refused; identity and liveness come from the new photos only
- The new reply code and route change the terminal contract: the terminal needs a 'turn your head' step (accepted by the owner 10 Dec 2026)
- A flat photo turned in front of the camera could fake a yaw change: calibration on ABC's pictures needed (A5 pending)
- **Epics still pending:** `Docs/Pipeline/PIPELINE-STATUS.html`, `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (Backend 3745 passed, 3 xfailed (libs, apps, tests) and 200 passed in scripts; PostgreSQL gate 101 passed (97 earlier + 4 new); tested locally with the stand-in and unit-level models) |
| Regression of this release | Pass (the new tests of US-API03-018) |
| Security (S) cases | Pass (secrets, structure and security suites clean) |
| PostgreSQL 16 run (PA-01) | Pass (101 passed; no database change) |
| Vitest and Playwright | Not re-run (no console code changed in R103 to R106) |
| Open S1 / S2 defects | 0 |
| Real models and real photos | **Not run** on real people's photos; the real-model smoke check was not repeated for these four changes |
| Go / no-go | **Go** (10 December 2026) |

Results: `sprints/S212/test-results/` and the sprint folders.
