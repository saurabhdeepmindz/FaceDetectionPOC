# Release R110 - Genuine and attack benchmark: the trial runner

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (10 December 2026)**. Change request: CR-FDAPI-0002 (gap A9, priority P2 of the gap analysis). Built while the owner was away, on the recommendations the owner accepted by default (`Docs/reports/RECOMMENDATIONS-ACCEPTED-BY-DEFAULT-v0.1.md`).

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-TEN10-015 | Genuine and attack benchmark: the trial runner | S219, S220 |

Requirements (FRD v0.10, Suggested until ABC confirms):
- FR-043.8: The platform shall offer a trial runner that scores a folder of genuine and attack pictures with the real models and writes only the labelled scores (kind and score) that the evaluation command stores; no picture, name or template leaves the run.

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S219 | Tests first and the building | 4 | **Done 10 December 2026** |
| S220 | Gate and close | 3 | **Done 10 December 2026** |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What changed
`scripts/benchmark_pictures.py` runs the real models over a folder of test pictures and writes the two-column scores file that the evaluation command already stores, so the Accuracy page and its CSV export can show FAR, FRR, APCER and BPCER for ABC's pictures the day they arrive. Tried on four real pictures of the owner (two passed the gate).

- Tests first: genuine and impostor pairing, scores, refused and unreadable pictures, one-picture people, no names in the file, the file read by the evaluation command
- Build `scripts/benchmark_pictures.py` (`genuine/<person>/*.jpg`, `attacks/*.jpg`; counts-only summary; limit of 5000 pictures per folder)
- Tried with the real models on the owner's pictures (kept outside the project and not copied into it): 2 of 4 passed the gate, same-person similarity 0.773, live score 0.80 and 1.00
- Decision: the existing Accuracy page and its CSV export are the screen; no new screen is built

LLD: `Docs/modules/` (v0.2 change list of EPIC-TEN-10). Stories and test cases: `Docs/modules/API/stories/STORIES-ADDENDUM-R108-R113-v0.1.md`.

## Recommendations this release is built on (accepted by default)
- R-9 Do not build a second benchmark screen: the Accuracy page and its CSV export already show the figures; the missing part was the program that makes the scores

## Not in this release
- Threshold tuning on ABC's own pictures (A5): there are no ABC pictures yet; the values above are defaults. A first check on four real pictures of the owner is in `Docs/reports/LOCAL-PICTURE-CHECK-2026-12-10.md`.

## Open points
- One person only is available, so no impostor pairs and no attack pictures were scored: FAR, FRR, APCER and BPCER cannot yet be stated
- A screen photographed again and printed photos of a face must be collected to score attacks
- **Epics still pending:** `Docs/Pipeline/PIPELINE-STATUS.html`, `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3807 passed, 3 xfailed (libs, apps, tests); scripts 229 passed; capture agent 30 passed; structure check passes; the full suites were run once at the end of R113 and the new tests of each release were run when it was built) |
| Regression of this release | Pass (scripts suite: 209 passed) |
| Security (S) cases | Pass (secrets scan, structure and security suites clean) |
| PostgreSQL 16 run (PA-01) | Last run in R105 (101 passed); no database or migration change in this release |
| Vitest and Playwright | Not re-run (no console change in R108 to R113) |
| Real models and real people | Run only on four pictures of the owner (see above); not on ABC's people or on real attack material |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (10 December 2026) |
