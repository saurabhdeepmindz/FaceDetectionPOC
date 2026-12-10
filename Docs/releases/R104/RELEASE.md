# Release R104 - Low-light relief

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (10 December 2026)**. Change request: CR-FDAPI-0001 (`Docs/change-requests/CR-FDAPI-0001-gap-analysis-p1-v0.1.md`).

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API03-017 | Low-light relief | S207, S208 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S207 | Tests first and the building | 5 | **Done 10 December 2026** |
| S208 | Gate and close | 3 | **Done 10 December 2026** |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What changed
A real person in poor light is no longer refused only because the picture is dark.

- Tests first: dim and normal crops, relief limits, floors, a dark picture never raising a pass
- Build `LowLightEnhancerService` (gamma and local contrast on the face crop when its mean grey level is under 78)
- Pass the dim flag through the model port and the burst and single-photo services
- Burst decision: a dim face may lower the pass mark by 0.07 (burst) or 0.06 (single photo), never under 0.45 or 0.30
- Add `LivenessSettings.low_light_*` with ranges

LLD: `Docs/modules/API/lld/EPIC-API-03/` (v0.2 change list). Stories and test cases: `Docs/modules/API/stories/STORIES-ADDENDUM-R103-R106-v0.1.md`.

## Not in this release
- Threshold tuning on ABC's own pictures (action A5): there are no ABC pictures yet, so every value above is a default until measured.
- The front-end and terminal changes that use the new reply (the console shows no new screen).

## Open points
- Real people in poor light are refused less often; a dark picture can never raise a pass
- The relief values are defaults until measured on ABC's pictures (A5 pending)
- **Epics still pending:** `Docs/Pipeline/PIPELINE-STATUS.html`, `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (Backend 3745 passed, 3 xfailed (libs, apps, tests) and 200 passed in scripts; PostgreSQL gate 101 passed (97 earlier + 4 new); tested locally with the stand-in and unit-level models) |
| Regression of this release | Pass (the new tests of US-API03-017) |
| Security (S) cases | Pass (secrets, structure and security suites clean) |
| PostgreSQL 16 run (PA-01) | Pass (101 passed; no database change) |
| Vitest and Playwright | Not re-run (no console code changed in R103 to R106) |
| Open S1 / S2 defects | 0 |
| Real models and real photos | **Not run** on real people's photos; the real-model smoke check was not repeated for these four changes |
| Go / no-go | **Go** (10 December 2026) |

Results: `sprints/S208/test-results/` and the sprint folders.
