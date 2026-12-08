# Sub-tasks US-TEN03-011 Test pack: bulk upload journey, access rules and limits (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the story, the LLD or the decision register. Paths are relative to `source-code/`. Sizes are relative; hours are shared out at sprint planning.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives the cards of one story: the file, the class and method, what to do, what it needs, the test written first and when it is done. The LLD reserved the IDs; none is changed here.

| Item | Value |
|---|---|
| Story | US-TEN03-011 Test pack: bulk upload journey, access rules and limits (INT) |
| Epic | EPIC-TEN-03 |
| Built from | LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md (slices 6.9); stories.json v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`) |
| Sub-tasks (cards) | 2 |
| Criteria | 7 (2 functional, 5 security) |
| Pseudo-code | Not yet written (pass 2). Each card points to the LLD steps; the pseudo-code is copied from the LLD when pass 2 exists |
| Version | v0.1 draft, 5 December 2026 |

**Test-letter note.** J is a unit test (pytest for the back end, Vitest for the front end), P a pytest API test, E a Playwright journey, S a security test, UX a screen-state check. A full test id is `TC-TEN03-011-<letter><nn>`.

## 2. Acceptance criteria and tests

One row per criterion. A functional criterion has the pair P (API) and E (journey); a security criterion has one security test S. The functional numbers count in order; security criteria are counted separately.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN03-011-A1 | AC-TEN-10-06 | Given 501 photos and 500 photos, when each is sent to the API, then 501 is refused and no job starts, and 500 starts one job. | TC-TEN03-011-P01, TC-TEN03-011-E01 | ST-TEN03-011-IN-01, ST-TEN03-011-IN-02 |
| TEN03-011-A2 | AC-TEN-10-11 | {blue}Given an enrolled employee, when the photo is replaced, then the earlier face record no longer matches and the new one does.{/blue} | TC-TEN03-011-P02, TC-TEN03-011-E02 | ST-TEN03-011-IN-01, ST-TEN03-011-IN-02 |
| TEN03-011-A3 | AC-SEC-TEN-10-01 | Given a Viewer or a role without the right, when single enrolment, bulk upload and photo replacement are called, then each is refused with a security-log entry. | TC-TEN03-011-S01 | ST-TEN03-011-IN-01 |
| TEN03-011-A4 | AC-SEC-TEN-10-02 | Given a user of tenant A, when identifiers of tenant B are sent (group, employee, job), then nothing of tenant B is created, changed or returned. | TC-TEN03-011-S02 | ST-TEN03-011-IN-01 |
| TEN03-011-A5 | AC-SEC-TEN-10-06 | Given too many uploads in a short time, when they are sent to the API, then they are limited with the standard error. | TC-TEN03-011-S03 | ST-TEN03-011-IN-01 |
| TEN03-011-A6 | AC-SEC-TEN-10-08 | {blue}Given a bulk job where one photo fails, when the job ends, then no half-made record remains and the others are accepted.{/blue} | TC-TEN03-011-S04 | ST-TEN03-011-IN-01 |
| TEN03-011-A7 | AC-SEC-TEN-10-13 | {blue}Given a platform user, when they try to enrol or upload for a tenant, then it is refused.{/blue} | TC-TEN03-011-S05 | ST-TEN03-011-IN-01 |

Test files. J: ST-TEN03-011-IN-01, ST-TEN03-011-IN-02 (file named on the card).
The test files are the cards of this story (section 5).

## 3. What must exist first

| Needed | From | Why | Stand-in until it exists |
|---|---|---|---|

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN03-011-IN-01 | P01, P02, S01, S02, S03, S04, S05 | Write these tests first; they close the story |
| 2 | ST-TEN03-011-IN-02 | E01, E02 | Write these tests first; they close the story |

## 5. The sub-tasks

### ST-TEN03-011-IN-01 PhotoUploadAccessMatrixTests: roles x tenants x contracts; 500 and 501 photos; r

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_photo_upload_access_and_limits.py` (New) |
| Classes and methods | PhotoUploadAccessMatrixTests: roles x tenants x contracts; 500 and 501 photos; rate limit; replay (S) |
| What to do | Write the tests of the story from the criteria in section 2: PhotoUploadAccessMatrixTests: roles x tenants x contracts; 500 and 501 photos; rate limit; replay (S). Each test starts as a failing placeholder and becomes real as the cards are built.<br>What the LLD says this test proves: the role x tenant x contract matrix, 500 and 501 photos, the rate limit, replay with the same key, close-the-browser-during-a-bulk-job then read the report. |
| Depends on | Nothing in this story |
| Test first | This card holds: P01, P02, S01, S02, S03, S04, S05. Full ids `TC-TEN03-011-...`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 |
| OWASP | A01 · AC-SEC-TEN-10-01 · Given a Viewer or a role without the right, when single enrolment, bulk upload and photo replacement are called, then each is refused with a security-log entry. The control class is built in ST-TEN03-001-BE-13, ST-TEN03-002-BE-01, ST-TEN03-003-BE-01; this card keeps it true on this story's route or screen.<br>A01 · AC-SEC-TEN-10-02 · Given a user of tenant A, when identifiers of tenant B are sent (group, employee, job), then nothing of tenant B is created, changed or returned. The control class is built in ST-TEN03-001-BE-18, ST-TEN03-003-BE-11; this card keeps it true on this story's route or screen.<br>A04 · AC-SEC-TEN-10-06 · Given too many uploads in a short time, when they are sent to the API, then they are limited with the standard error. The control class is built in ST-TEN03-003-BE-05; this card keeps it true on this story's route or screen.<br>A04 · AC-SEC-TEN-10-08 · Given a bulk job where one photo fails, when the job ends, then no half-made record remains and the others are accepted. The control class is built in ST-TEN03-004-BE-03; this card keeps it true on this story's route or screen.<br>A01 · AC-SEC-TEN-10-13 · Given a platform user, when they try to enrol or upload for a tenant, then it is refused. The control class is built in ST-TEN03-001-BE-09; this card keeps it true on this story's route or screen. |
| Done when | every test of the story exists, failed for the right reason before the code, and passes at the end; S tests are saved under `.../test-results/security/`; the security test S01, S02, S03, S04, S05 of AC-SEC-TEN-10-01, AC-SEC-TEN-10-02, AC-SEC-TEN-10-06, AC-SEC-TEN-10-08, AC-SEC-TEN-10-13 passes, and `@owasp A01 AC-SEC-TEN-10-01` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-011-IN-02 BulkUploadJourneySpec: start, leave, come back, read the report

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/employees/bulk-upload-journey.spec.ts` (New) |
| Classes and methods | BulkUploadJourneySpec: start, leave, come back, read the report |
| What to do | Write the tests of the story from the criteria in section 2: BulkUploadJourneySpec: start, leave, come back, read the report. Each test starts as a failing placeholder and becomes real as the cards are built.<br>What the LLD says this test proves: the role x tenant x contract matrix, 500 and 501 photos, the rate limit, replay with the same key, close-the-browser-during-a-bulk-job then read the report. |
| Depends on | Nothing in this story |
| Test first | This card holds: E01, E02. Full ids `TC-TEN03-011-...`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 |
| Done when | every test of the story exists, failed for the right reason before the code, and passes at the end; S tests are saved under `.../test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

## 6. Trace of the sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-TEN03-011-IN-01 | TEN03-011-A1, TEN03-011-A2, TEN03-011-A3, TEN03-011-A4, TEN03-011-A5, TEN03-011-A6, TEN03-011-A7 | P01, P02, S01, S02, S03, S04, S05 | backend/tests/security/test_photo_upload_access_and_limits.py | 6.9 |
| ST-TEN03-011-IN-02 | TEN03-011-A1, TEN03-011-A2 | E01, E02 | frontend/tests/e2e/employees/bulk-upload-journey.spec.ts | 6.9 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD when pass 2 exists; until then build from the LLD steps named on the card.
- Test first: write the tests of the test-pack card from the criteria, watch them fail, then write the code.
- Update the LLD in the same change when the code differs from it. Where the decision register and the LLD differ, the register wins.
- Status values in the class block: pseudo, then elaborated, then built. A control class is built only when its S test passes.
- No secret, photo, template or personal value in a log line, an error body or a test output.
- Reuse the platform classes of EPIC-SEC-01 by name; do not copy them. Their method names are placeholders until its LLD is accepted.
- Keep to the limits: no class over 250 lines, no method over 30.

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| B-01 | Replace a photo has no screen control | {blue}Add a Replace photo action to Employee List and draw it{/blue} | Not yet; the owner decides |
| B-08 | A single photo gives a weaker live-person check than the API burst | {blue}Uploads use the single-photo check and the page says so; the reply carries the tier{/blue} | Not yet; the owner decides |
| B-10 | Where the report (personal data) is stored | {blue}Table enrolment_job_rows, encrypted at rest, deleted with the tenant and after 3 months{/blue} | Not yet; the owner decides |
| D-03 | The stories say upload_jobs; HLD has enrolment_jobs with result_ref in object storage | {blue}Use enrolment_jobs and a table enrolment_job_rows; no object storage in Phase 1{/blue} | Decided by the register: DR-14 |
| D-05 | Annex D.1 says base64 in JSON; 500 photos need multipart | {blue}Single and replace use JSON base64; bulk uses multipart; amend Annex D{/blue} | Decided by the register: DR-14 |
| T-01 | The LLD names the J test file only; the P, E, S and UX test files of this story are not in its tables | {blue}Use the suggested names in section 2 and add them to the LLD v0.2{/blue} | Not yet; the owner decides |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First sub-task document, written from LLD v0.1 pass 1 (no pseudo-code files yet) |
