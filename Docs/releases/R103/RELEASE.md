# Release R103 - 3D head pose (solvePnP)

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (10 December 2026)**. Change request: CR-FDAPI-0001 (`Docs/change-requests/CR-FDAPI-0001-gap-analysis-p1-v0.1.md`).

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API04-008 | 3D head pose (solvePnP) | S205, S206 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S205 | Tests first and the building | 4 | **Done 10 December 2026** |
| S206 | Gate and close | 3 | **Done 10 December 2026** |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What changed
The head angles of the presence gate are now a true 3D fit instead of an eye-and-nose estimate, with the old estimate as the fallback.

- Tests first: pose of synthetic faces at known angles, the sign convention, the fallback, the wiring choice
- Build `SolvePnpHeadPoseService` (five landmarks against an average face; any failure falls back to the landmark estimate)
- Add `ModelSettings.head_pose_method` (`pnp` default, `landmarks`) and choose the service in `pipeline_wiring.py`
- Export from the `libs/ml_runtime` door; header and RTM lines on every file

LLD: `Docs/modules/API/lld/EPIC-API-04/` (v0.2 change list). Stories and test cases: `Docs/modules/API/stories/STORIES-ADDENDUM-R103-R106-v0.1.md`.

## Not in this release
- Threshold tuning on ABC's own pictures (action A5): there are no ABC pictures yet, so every value above is a default until measured.
- The front-end and terminal changes that use the new reply (the console shows no new screen).

## Open points
- Gate (rule 4) and the head-turn challenge read the new angles
- Real-face accuracy of the fit is not measured (no ABC pictures): action A5 pending
- **Epics still pending:** `Docs/Pipeline/PIPELINE-STATUS.html`, `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (Backend 3745 passed, 3 xfailed (libs, apps, tests) and 200 passed in scripts; PostgreSQL gate 101 passed (97 earlier + 4 new); tested locally with the stand-in and unit-level models) |
| Regression of this release | Pass (the new tests of US-API04-008) |
| Security (S) cases | Pass (secrets, structure and security suites clean) |
| PostgreSQL 16 run (PA-01) | Pass (101 passed; no database change) |
| Vitest and Playwright | Not re-run (no console code changed in R103 to R106) |
| Open S1 / S2 defects | 0 |
| Real models and real photos | **Not run** on real people's photos; the real-model smoke check was not repeated for these four changes |
| Go / no-go | **Go** (10 December 2026) |

Results: `sprints/S206/test-results/` and the sprint folders.
