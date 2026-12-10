# Release R96 - Purge of stale held photos (EPIC-API-07)

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-10)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API07-006 | A held photo of an unfinished bulk upload is deleted after 7 days | S191, S192 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S191 | Repository and purge service | 3 | **Done 2026-12-10** (backend 3884) |
| S192 | Job beside the API, privacy pack, deploy, close | 4 | **Done 2026-12-10** (Vitest 1344, Playwright 293, PostgreSQL 86) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
- A bulk upload keeps each photo sealed in the database until its row is processed. If the worker never reaches a row (it was down, or no enrolment parts were installed) the photo used to stay for ever. **An hourly job now finds every bulk upload that is still queued or running after 7 days.** For each one, in its own tenant's session, it refuses every waiting row with the reason `UPLOAD_EXPIRED` and the hint "The upload was not processed within 7 days and the photo was removed. Upload this person again.", deletes the held photos, counts the rows as processed and refused, and closes the job. Rows that were already done keep their result.
- **Audit:** one note for each closed job (`held_photos_purged`, the number of rows and the age limit). No name, id or photo is in it.
- Fresh jobs and finished jobs are not touched; a second pass finds nothing.
- **Proof:** unit tests and two tests on real PostgreSQL 16 (old jobs of two tenants purged, a fresh job kept). The privacy proof pack now says 7 days instead of "not built".

## Not in this release
- The 7 days are fixed in code (a setting can come later if you want a different number).
- Purge of an offboarded tenant's other records after the keep period; hosting evidence and a signed privacy statement (EPIC-API-07 still has these two).

## Open points
- Accuracy and spoof on ABC pictures, load runs, hosting choice (AWS Mumbai).
- **Epics still pending:** `Docs/Pipeline/PIPELINE-STATUS.html`, `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3884 passed, 0 skipped, 3 xfailed; Vitest 1344) |
| Regression of this release | Pass (Playwright 293 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; audit holds counts only; tenant sessions used for every closing) |
| PostgreSQL 16 run (PA-01) | Pass (86 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-10) |

Results: `test-results/regression/2026-12-10_release/` and the sprint folders.
