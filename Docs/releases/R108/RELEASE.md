# Release R108 - Ambiguous-match flag on identify

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (10 December 2026)**. Change request: CR-FDAPI-0002 (gap A6, priority P2 of the gap analysis). Built while the owner was away, on the recommendations the owner accepted by default (`Docs/reports/RECOMMENDATIONS-ACCEPTED-BY-DEFAULT-v0.1.md`).

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API02-018 | Ambiguous-match flag on identify | S215, S216 |

Requirements (FRD v0.10, Suggested until ABC confirms):
- FR-015.5: When the best match has a runner-up almost as close (within a margin, default 0.04 similarity), identify shall flag the reply ambiguous (ambiguous_match) without naming the other person to a device key; the match itself is not changed.

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S215 | Tests first and the building | 4 | **Done 10 December 2026** |
| S216 | Gate and close | 3 | **Done 10 December 2026** |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What changed
A match whose second-best face is almost as close is now flagged `ambiguous_match: true`, so the terminal can ask for a second look. The flag names nobody; the runner-up is shown only to an administrator-scope key, as before.

- Tests first: clear match, close runner-up, margin edge, a miss, a group of one, top_k 1, the reply and the admin-only candidate list
- Setting `RecognitionSettings.ambiguous_margin` (0.04, range 0 to 0.3, 0 switches it off)
- `IdentifyService` looks one place further than top_k so the runner-up is always seen, and sets `IdentifyResult.ambiguous`
- Reply field `ambiguous_match` in the pipeline result, the presenter and the schema

LLD: `Docs/modules/` (v0.2 change list of EPIC-API-02). Stories and test cases: `Docs/modules/API/stories/STORIES-ADDENDUM-R108-R113-v0.1.md`.

## Recommendations this release is built on (accepted by default)
- R-6 Flag only: `matched` is not changed by the flag (a look-alike is warned about, never silently refused)

## Not in this release
- Threshold tuning on ABC's own pictures (A5): there are no ABC pictures yet; the values above are defaults. A first check on four real pictures of the owner is in `Docs/reports/LOCAL-PICTURE-CHECK-2026-12-10.md`.

## Open points
- The 0.04 margin is a default until tuned on real pictures
- The flag does not change `matched`: what the terminal does with it (for example a second check) is the terminal's choice
- **Epics still pending:** `Docs/Pipeline/PIPELINE-STATUS.html`, `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3807 passed, 3 xfailed (libs, apps, tests); scripts 229 passed; capture agent 30 passed; structure check passes; the full suites were run once at the end of R113 and the new tests of each release were run when it was built) |
| Regression of this release | Pass (recognition, recognition API and security suites: 989 passed, 3 xfailed) |
| Security (S) cases | Pass (secrets scan, structure and security suites clean) |
| PostgreSQL 16 run (PA-01) | Last run in R105 (101 passed); no database or migration change in this release |
| Vitest and Playwright | Not re-run (no console change in R108 to R113) |
| Real models and real people | Run only on four pictures of the owner (see above); not on ABC's people or on real attack material |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (10 December 2026) |
