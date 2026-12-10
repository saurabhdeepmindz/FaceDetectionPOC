# Release R112 - Identify every face of one photo

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (10 December 2026)**. Change request: CR-FDAPI-0002 (gap A11, priority P3 of the gap analysis). Built while the owner was away, on the recommendations the owner accepted by default (`Docs/reports/RECOMMENDATIONS-ACCEPTED-BY-DEFAULT-v0.1.md`).

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API02-019 | Identify every face of one photo | S223, S224 |

Requirements (FRD v0.10, Suggested until ABC confirms):
- FR-015.6: When the platform owner has switched it on, the system shall identify every face of one photo (at most 8, biggest first), with the live-person check and the group search for each face, counted and logged per face; a refused face is an entry of the reply, never a head-turn request.

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S223 | Tests first and the building | 6 | **Done 10 December 2026** |
| S224 | Gate and close | 3 | **Done 10 December 2026** |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What changed
`POST /v1/faces/identify-multi` takes one photo and a group, cuts out every usable face and puts each through the normal single identify check (live person, gate, search), so a doorway or group photo gives one answer per face. A refused face is an entry with its reason code, not an error. It is off unless the platform owner switches it on (a group photo is a different use of the service), never asks a face for a head turn, shows no candidate list and counts and logs every checked face as one check.

- Tests first: faces checked biggest first, per-face command, refused face as an entry, non-match, face limit, tiny boxes, no face, bad picture and failing model, a failing store, the cropper, the route (off by default, guard, bad bodies)
- `FaceCropperService` cuts each face with a margin and returns a JPEG and the box as shares of the photo
- `MultiFaceIdentifyService` calls the normal identify pipeline for each face (no head-turn challenge: `allow_challenge` false); `real_parts` also returns the detector
- Route, request and reply schemas, pipeline dependency, wiring, OpenAPI entry; settings `multi_face_enabled` (false), `multi_face_max` 8, `multi_face_margin` 0.3
- Tried with the real models on a picture made of two real photos side by side: both faces found; the clearer one passed the gate, the other was refused as too blurred (as it should)
- Integration guide row and OpenAPI files regenerated

LLD: `Docs/modules/` (v0.2 change list of EPIC-API-02). Stories and test cases: `Docs/modules/API/stories/STORIES-ADDENDUM-R108-R113-v0.1.md`.

## Recommendations this release is built on (accepted by default)
- R-11 Off by default and switched on by the platform owner, platform-wide; a per-tenant capability only when a customer asks for group photos
- R-12 Never ask a face in a group photo for a head turn; a refused face is simply refused
- R-13 At most 8 faces per photo, each counted as one check

## Not in this release
- Threshold tuning on ABC's own pictures (A5): there are no ABC pictures yet; the values above are defaults. A first check on four real pictures of the owner is in `Docs/reports/LOCAL-PICTURE-CHECK-2026-12-10.md`.

## Open points
- Switched on by the platform owner for the whole platform, not per tenant: a per-tenant capability needs a change to the capability list, the tenant limits screen and a migration (see the recommendations)
- Faces in a group photo must be large enough to read: a small or blurred face is refused by the gate or the live-person check, so a wide photo of a crowd will check only its clear faces
- Each face is judged on one photo (the single-photo tier), which is weaker than a burst; the reply says so (`liveness.tier`)
- Not tried on a real group photo (only two real photos placed side by side)
- **Epics still pending:** `Docs/Pipeline/PIPELINE-STATUS.html`, `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3807 passed, 3 xfailed (libs, apps, tests); scripts 229 passed; capture agent 30 passed; structure check passes; the full suites were run once at the end of R113 and the new tests of each release were run when it was built) |
| Regression of this release | Pass (full backend run: 4025 passed, 3 xfailed) |
| Security (S) cases | Pass (secrets scan, structure and security suites clean) |
| PostgreSQL 16 run (PA-01) | Last run in R105 (101 passed); no database or migration change in this release |
| Vitest and Playwright | Not re-run (no console change in R108 to R113) |
| Real models and real people | Run only on four pictures of the owner (see above); not on ABC's people or on real attack material |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (10 December 2026) |
