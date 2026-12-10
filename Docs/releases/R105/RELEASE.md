# Release R105 - Duplicate-face guard at enrolment

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (10 December 2026)**. Change request: CR-FDAPI-0001 (`Docs/change-requests/CR-FDAPI-0001-gap-analysis-p1-v0.1.md`).

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API01-016 | Duplicate-face guard at enrolment | S209, S210 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S209 | Tests first and the building | 5 | **Done 10 December 2026** |
| S210 | Gate and close | 3 | **Done 10 December 2026** |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What changed
Enrolling a face that already belongs to another employee of the same tenant is refused, and the reply never says who the other person is.

- Tests first: service, wiring, tenant isolation, the same employee excluded, no name in the reply
- Build `nearest_other` on the vector search (contract, database SQL, uses the HNSW index) and `DuplicateFaceService`
- Call the guard in `EnrollmentPipelineService` after the quality and live checks; reply `DUPLICATE_FACE_DETECTED` (422)
- Add `RecognitionSettings.duplicate_check_enabled` (on) and `duplicate_threshold` (0.52); regenerate `REASON-CODES.md`
- PostgreSQL test of the new query on a real database (4 cases)

LLD: `Docs/modules/API/lld/EPIC-API-01/` (v0.2 change list). Stories and test cases: `Docs/modules/API/stories/STORIES-ADDENDUM-R103-R106-v0.1.md`.

## Not in this release
- Threshold tuning on ABC's own pictures (action A5): there are no ABC pictures yet, so every value above is a default until measured.
- The front-end and terminal changes that use the new reply (the console shows no new screen).

## Open points
- A person cannot be enrolled twice under two IDs in the same tenant (any group)
- On by default and platform-wide: owner decided 10 Dec 2026: stays on; threshold 0.52 to be tuned on ABC's pictures (A5 pending)
- **Epics still pending:** `Docs/Pipeline/PIPELINE-STATUS.html`, `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (Backend 3745 passed, 3 xfailed (libs, apps, tests) and 200 passed in scripts; PostgreSQL gate 101 passed (97 earlier + 4 new); tested locally with the stand-in and unit-level models) |
| Regression of this release | Pass (the new tests of US-API01-016) |
| Security (S) cases | Pass (secrets, structure and security suites clean) |
| PostgreSQL 16 run (PA-01) | Pass (101 passed; new query proved on a real database) |
| Vitest and Playwright | Not re-run (no console code changed in R103 to R106) |
| Open S1 / S2 defects | 0 |
| Real models and real photos | **Not run** on real people's photos; the real-model smoke check was not repeated for these four changes |
| Go / no-go | **Go** (10 December 2026) |

Results: `sprints/S210/test-results/` and the sprint folders.
