# Release R109 - Richer burst signals: border movement and screen pattern

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (10 December 2026)**. Change request: CR-FDAPI-0002 (gap A7, priority P2 of the gap analysis). Built while the owner was away, on the recommendations the owner accepted by default (`Docs/reports/RECOMMENDATIONS-ACCEPTED-BY-DEFAULT-v0.1.md`).

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API03-020 | Richer burst signals: border movement and screen pattern | S217, S218 |

Requirements (FRD v0.10, Suggested until ABC confirms):
- FR-017.9: The burst check shall also refuse a burst whose face area moves together with the band around it (a held photo or phone) and a burst that shows a strong repeating pattern in every photo (a screen photographed again), when the score is not clearly real.

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S217 | Tests first and the building | 5 | **Done 10 December 2026** |
| S218 | Gate and close | 3 | **Done 10 December 2026** |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What changed
Two new signals join the burst check. The ring ratio compares the movement inside the face area with the band just outside it: a held photo or phone moves with its border, a real head moves against a still background. The pattern strength measures a repeating pattern in the face area (the pixel grid of a screen photographed again). New rules 6 and 7 use them, only on a burst whose score is not clearly real, and reuse the existing reason codes.

- Tests first: ring ratio on synthetic flow (with the border, against a still background, no movement, capped), pattern strength on synthetic grids, noise and blur, rules 6 and 7 including the edges, the order of the old rules, the switch
- `BurstSignals` gets `ring_ratio` and `moire` (default 0, so nothing built before changes)
- `OpenCvBurstSignalsService` measures both (ring band 0.12 to 0.88 of the picture outside the face area; frequency band 0.12 to 0.5 cycles per pixel)
- `BurstDecisionPolicy` rules 6 and 7 (`PLANAR_MOTION_SPOOF_DETECTED`, `SCREEN_GLARE_SPOOF_SUSPECTED`); settings `rule6_*`, `rule7_moire_min` 30, `surround_rules_enabled`
- Default of the pattern limit set from real pictures: natural pictures of the owner gave 4.5 to 10 (15 when blurred), synthetic screen grids 29 to 510

LLD: `Docs/modules/` (v0.2 change list of EPIC-API-03). Stories and test cases: `Docs/modules/API/stories/STORIES-ADDENDUM-R108-R113-v0.1.md`.

## Recommendations this release is built on (accepted by default)
- R-7 Build the ring and pattern signals; do not build nose parallax or the flash colour response now (no hardware to test on); leave the flash colours as they are
- R-8 New rules only refuse a burst whose score is under 0.85 (not clearly real), and reuse old reason codes, so no reply contract changes

## Not in this release
- Threshold tuning on ABC's own pictures (A5): there are no ABC pictures yet; the values above are defaults. A first check on four real pictures of the owner is in `Docs/reports/LOCAL-PICTURE-CHECK-2026-12-10.md`.

## Open points
- Nose parallax and the chromatic flash response of the colleague's design were not built: they need landmarks per photo or a lit screen that the capture agent does not have (see the recommendations)
- The limits (ring ratio 0.9, rigidity 0.80, pattern 30) are defaults from synthetic cases and four real still pictures; nothing was run on real spoof attacks (no attack material): calibrate on ABC pictures (A5)
- Flash colours stay as they are (issued, not a decision input)
- **Epics still pending:** `Docs/Pipeline/PIPELINE-STATUS.html`, `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3807 passed, 3 xfailed (libs, apps, tests); scripts 229 passed; capture agent 30 passed; structure check passes; the full suites were run once at the end of R113 and the new tests of each release were run when it was built) |
| Regression of this release | Pass (liveness and ml_runtime suites: 259 passed) |
| Security (S) cases | Pass (secrets scan, structure and security suites clean) |
| PostgreSQL 16 run (PA-01) | Last run in R105 (101 passed); no database or migration change in this release |
| Vitest and Playwright | Not re-run (no console change in R108 to R113) |
| Real models and real people | Run only on four pictures of the owner (see above); not on ABC's people or on real attack material |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (10 December 2026) |
