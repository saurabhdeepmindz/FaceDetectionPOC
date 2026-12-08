# Sub-tasks US-TEN03-010 Picture and list reading libraries are scanned and locked (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the story, the LLD or the decision register. Paths are relative to `source-code/`. Sizes are relative; hours are shared out at sprint planning.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives the cards of one story: the file, the class and method, what to do, what it needs, the test written first and when it is done. The LLD reserved the IDs; none is changed here.

| Item | Value |
|---|---|
| Story | US-TEN03-010 Picture and list reading libraries are scanned and locked (INT) |
| Epic | EPIC-TEN-03 |
| Built from | LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md (slices 6.9); stories.json v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`) |
| Sub-tasks (cards) | 1 |
| Criteria | 1 (0 functional, 1 security) |
| Pseudo-code | Not yet written (pass 2). Each card points to the LLD steps; the pseudo-code is copied from the LLD when pass 2 exists |
| Version | v0.1 draft, 5 December 2026 |

**Test-letter note.** J is a unit test (pytest for the back end, Vitest for the front end), P a pytest API test, E a Playwright journey, S a security test, UX a screen-state check. A full test id is `TC-TEN03-010-<letter><nn>`.

## 2. Acceptance criteria and tests

One row per criterion. A functional criterion has the pair P (API) and E (journey); a security criterion has one security test S. The functional numbers count in order; security criteria are counted separately.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN03-010-A1 | AC-SEC-TEN-10-12 | Given the picture and list reading libraries used by this epic, when the build runs, then known critical and high findings with a fix stop the build, and versions are locked. | TC-TEN03-010-S01 | ST-TEN03-010-IN-01 |

Test files. J: ST-TEN03-010-IN-01 (file named on the card).
The test files are the cards of this story (section 5).

## 3. What must exist first

| Needed | From | Why | Stand-in until it exists |
|---|---|---|---|

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN03-010-IN-01 | S01 | Write these tests first; they close the story |

## 5. The sub-tasks

### ST-TEN03-010-IN-01 UploadLibraryLockCheck: verify_pinned (picture and list reading libraries are in

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_upload_libraries_locked.py` (New) |
| Classes and methods | UploadLibraryLockCheck: verify_pinned (picture and list reading libraries are in the lock file and covered by the shared scan) |
| What to do | Write the tests of the story from the criteria in section 2: UploadLibraryLockCheck: verify_pinned (picture and list reading libraries are in the lock file and covered by the shared scan). Each test starts as a failing placeholder and becomes real as the cards are built.<br>What the LLD says this test proves: the picture and list libraries are pinned in the lock file and the shared scan covers them. |
| Depends on | Nothing in this story |
| Test first | This card holds: S01. Full ids `TC-TEN03-010-...`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 |
| OWASP | A06 · AC-SEC-TEN-10-12 · The picture and list reading libraries are pinned in the lock file and covered by the shared scan; build stops on critical or high findings with a fix |
| Done when | every test of the story exists, failed for the right reason before the code, and passes at the end; S tests are saved under `.../test-results/security/`; the security test S01 of AC-SEC-TEN-10-12 passes, and `@owasp A06 AC-SEC-TEN-10-12` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

## 6. Trace of the sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-TEN03-010-IN-01 | TEN03-010-A1 | S01 | backend/tests/security/test_upload_libraries_locked.py | 6.9 |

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
| B-08 | A single photo gives a weaker live-person check than the API burst | {blue}Uploads use the single-photo check and the page says so; the reply carries the tier{/blue} | Not yet; the owner decides |
| B-10 | Where the report (personal data) is stored | {blue}Table enrolment_job_rows, encrypted at rest, deleted with the tenant and after 3 months{/blue} | Not yet; the owner decides |
| D-03 | The stories say upload_jobs; HLD has enrolment_jobs with result_ref in object storage | {blue}Use enrolment_jobs and a table enrolment_job_rows; no object storage in Phase 1{/blue} | Decided by the register: DR-14 |
| T-01 | The LLD names the J test file only; the P, E, S and UX test files of this story are not in its tables | {blue}Use the suggested names in section 2 and add them to the LLD v0.2{/blue} | Not yet; the owner decides |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First sub-task document, written from LLD v0.1 pass 1 (no pseudo-code files yet) |
