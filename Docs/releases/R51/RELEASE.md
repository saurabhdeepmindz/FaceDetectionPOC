# Release R51 - Admin application, part 23 (EPIC-TEN-03): Bulk upload of photos

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-08)**.

## Scope
Cut on the owner's instruction "go R51 as you recommend": the rest of EPIC-TEN-03 after the single photo (R50).

| Story | Title | Sprints |
|---|---|---|
| US-TEN03-003 | Start a bulk upload of photos and a list (server) | S101 |
| US-TEN03-004 | The job runs photo by photo; the report is served (server) | S101 |
| US-TEN03-006 | Start a bulk upload (page) | S102 |
| US-TEN03-007 | Follow the upload and read the report (page) | S102 |
| US-TEN03-009 | One pipeline for the console and the device API | S101 (the worker uses the same pipeline) |
| US-TEN03-010, 011 | Library scan and test pack | gates run; the pack is the journey on PostgreSQL |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S101 | Migration 0021, store, start service, worker, routes, start-up hook, journey | 9 | **Done 2026-12-08** (backend 3256, PostgreSQL 37) |
| S102 | Readers, service, hook, panel, tabs and address, browser tests | 9 | **Done 2026-12-08** (Vitest 963, Playwright 175) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. On **Employee Photo Upload** the **Many employees** tab takes the photos (JPEG or PNG, named after the employee ID, for example `E-1001.jpg`) and a CSV list with the columns employee_id, name and group.
2. **Start upload** answers at once. Every problem of a row (bad ID or name, an unknown group, the same ID twice, an ID that already exists, a row with no photo, a photo with no row) is a line of the report with its reason; the other rows run.
3. A worker enrols the people one by one through the same pipeline as the device API. A photo that is refused or fails is that person's result; the job goes on.
4. The page shows "Bulk upload - n photos", the counts the server sent, and when it has finished a table with Result (words) and Reason. The address keeps `?job=`, so leaving and coming back shows the same report.
5. Photos are kept **sealed (encrypted) for the minutes until their row is done and are then deleted**; nothing of a photo is in the queue, the report, the audit or a log.

## Important: nothing runs until the picture models are installed
As in R50, the pipeline needs the real picture models. With none installed the **upload is accepted and stays Waiting** (the page says so) and no photo is checked; it starts by itself when the pipeline is installed. The whole path is proved with stand-in models in the tests and on PostgreSQL 16 with the real store, the sealed slots and the worker.

## What running the code found
- **500 photos of up to 12 MB do not fit in the 50 MB request limit** of Annex D.1: the page warns above about 35 MB; larger sets must be split or the photos made smaller. ABC should say how large its photos are.
- The job's start entry in the audit log is written by a second writer (the known open point).

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` step 17 (needs the model files; until then the upload stays Waiting).

## Open points
- **Model files and ABC photos** to install the real pipeline; then a real bulk upload can be tried.
- **Privacy review of the sealed photo slot** (photos at rest for minutes), the report retention (3 months, suggested) and its clean-up job, a CSV download of the report.
- **ABC's photo sizes** against the 50 MB request limit (500 photos per upload).
- Removing a person's face data (EPIC-API-07), recognition reading the deactivated state, adopting existing group ids from terminals, a Replace photo control (not drawn).
- Mail provider settings from Deepmindz IT; removal of an account that has signed in; the platform administrators' action log; inviting a further tenant Administrator from the platform side.
- Reading the limits into the limiter and the monthly counter (PLT-02); the tenant state is read on every request.
- Clean-up list: `PasswordService.request_reset`, the unused `SignInService`, the unused `UserService.change_role`.
- The cache is in memory in one API process; two error shapes; the audit is written on its own session.
- Wording `[S]` of the new page and the limits go to ABC for confirmation.
- Remaining work: `Docs/releases/planned/REMAINING-WORK-2026-12-08.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3256 passed, 0 skipped, 3 xfailed; Vitest 963) |
| Regression of this release | Pass (Playwright 175 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; Administrator only, platform refused, same 404, plain-base64 photos, 500 limit, request cap, formula cells refused, photos sealed and deleted, no photo in a report, audit or log, text-only display) |
| PostgreSQL 16 run (PA-01) | Pass (37 passed, includes the bulk upload from start to report) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-08) |

Results: `test-results/regression/2026-12-08_release/` and the sprint folders.
