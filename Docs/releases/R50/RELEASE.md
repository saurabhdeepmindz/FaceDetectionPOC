# Release R50 - Admin application, part 22 (EPIC-TEN-03): Photo upload of one employee

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-08)**.

## Scope
Cut on the owner's instruction "go R50 as you recommend": the third step of the customer-visible flow (sites and groups, then employees, then photos). This release does the single-person part of EPIC-TEN-03; the bulk upload follows.

| Story | Title | Sprints |
|---|---|---|
| US-TEN03-001, 005 | Enrol one employee with a photo | S99, S100 |
| US-TEN03-002 | Replace an employee's photo (route ready; no control drawn, B-01) | S99 |
| US-TEN03-008 | A viewer is not offered the upload | S100 |
| US-TEN03-009 | One pipeline for the console and the device API | S99 |
| US-TEN03-003, 004, 006, 007 | Bulk upload, the job and the result report | **next release** (needs a queue job and a worker) |
| US-TEN03-010, 011 | Library scan and the test pack | gates run; the bulk part of the pack comes with the bulk release |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S99 | Repository reads, photo service, schemas, two routes, fail-closed wiring, body-size cap, journey | 10 | **Done 2026-12-08** (backend 3238, PostgreSQL 37) |
| S100 | Photo reader, readers, service, hook, page and route, page file and menu, browser tests | 9 | **Done 2026-12-08** (Vitest 937, Playwright 169) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **Employee Photo Upload** (menu: tenant administrator and viewer). An administrator enters Employee ID, Name, Group (active groups only), optional details and chooses a JPEG or PNG up to 5 MB.
2. The photo goes through the same enrolment pipeline as the device API. If it is refused, the code and hint are shown, nothing is saved and the details stay on the page.
3. The same employee ID already in the group is refused. The new person appears in the Employee List with face data.
4. A viewer reads a note and sees no form. The photo is never stored, logged or audited; the audit names the person and the field names only.
5. Replace photo (route only): the face record is replaced, the earlier one is kept as history, name, group and details are unchanged.

## Important: the picture models are not installed yet
The pipeline needs the real picture parts (OpenCV measuring, the AuraFace face model, the MiniFASNet live-person model). The model files and the ABC photos are not here. Until they are installed, **enrolment from the console answers 503 (Photo checking is not available right now) and saves nothing** - the same fail-closed rule as the device API. The whole path is proved with stand-in models in the tests and on PostgreSQL 16 with the real store.

## What running the code found
- The console API did not have its request-body size cap installed (the middleware existed but `main.py` did not use it). It is installed now.
- The enrolment store replaces a person's whole details record, so the console replace passes the full record back.

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` step 16 (needs the model files; until then the page shows the 503 message).

## Open points
- **Model files and ABC photos** to install the real pipeline (AuraFace, MiniFASNet, OpenCV), then a real enrolment can be tried.
- Bulk upload (next release), a Replace photo control (not drawn, B-01), the error names FACE_TOO_SMALL and SPOOF_SUSPECTED of the screen notes against Annex D.5 (US-TEN03-009).
- Removing a person's face data (EPIC-API-07), recognition reading the deactivated state, adopting existing group ids from terminals.
- Mail provider settings from Deepmindz IT (until set, every invite, send again and approval answers 503).
- Removal of an account that has signed in, the platform administrators' action log, inviting a further tenant Administrator from the platform side.
- Reading the limits into the limiter and the monthly counter (PLT-02); the tenant state is read on every request.
- Clean-up list: `PasswordService.request_reset`, the unused `SignInService`, the unused `UserService.change_role`.
- The cache is in memory in one API process; two error shapes; the audit is written on its own session.
- Wording `[S]` of the new page and the 5 MB and 500-character limits go to ABC for confirmation.
- Remaining work: `Docs/releases/planned/REMAINING-WORK-2026-12-08.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3238 passed, 0 skipped, 3 xfailed; Vitest 937) |
| Regression of this release | Pass (Playwright 169 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; tenant from the session, Administrator only, platform refused, same 404, plain-base64 photo only, 5 MB cap, no photo in an answer, audit or log, text-only display) |
| PostgreSQL 16 run (PA-01) | Pass (37 passed, includes enrol, repeat key, duplicate, replace with history, audit) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-08) |

Results: `test-results/regression/2026-12-08_release/` and the sprint folders.
