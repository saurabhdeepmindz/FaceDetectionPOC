# Sub-tasks US-TEN03-007 Tenant Admin follows the upload and reads the result report (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the story, the LLD or the decision register. Paths are relative to `source-code/`. Sizes are relative; hours are shared out at sprint planning.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives the cards of one story: the file, the class and method, what to do, what it needs, the test written first and when it is done. The LLD reserved the IDs; none is changed here.

| Item | Value |
|---|---|
| Story | US-TEN03-007 Tenant Admin follows the upload and reads the result report (FE) |
| Epic | EPIC-TEN-03 |
| Built from | LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md (slices 6.7); stories.json v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`) |
| Sub-tasks (cards) | 3 |
| Criteria | 4 (2 functional, 2 security) |
| Pseudo-code | Not yet written (pass 2). Each card points to the LLD steps; the pseudo-code is copied from the LLD when pass 2 exists |
| Version | v0.1 draft, 5 December 2026 |

**Test-letter note.** J is a unit test (pytest for the back end, Vitest for the front end), P a pytest API test, E a Playwright journey, S a security test, UX a screen-state check. A full test id is `TC-TEN03-007-<letter><nn>`.

## 2. Acceptance criteria and tests

One row per criterion. A functional criterion has the pair J (Vitest) and E (Playwright); a security criterion has one security test S. The functional numbers count in order; security criteria are counted separately.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN03-007-A1 | AC-TEN-10-08 | {blue}Given a bulk upload is running, when the admin looks at the page, then it shows 'Upload in progress. You can leave this page; the report is kept.' with how many photos are processed, accepted and refused (for example '149 of 240 processed - 141 accepted, 8 refused'), and the report is still there when they return.{/blue} | TC-TEN03-007-J01, TC-TEN03-007-E01 | ST-TEN03-007-FE-01, ST-TEN03-007-FE-02 |
| TEN03-007-A2 | AC-TEN-10-09 | {blue}Given a finished bulk upload, when the report is read, then it lists every employee as Accepted or Refused (columns Employee ID, Name, Result, Reason), with the reason code and hint for each refusal such as 'FACE_TOO_SMALL - move the camera closer', and the counts agree with the rows.{/blue} | TC-TEN03-007-J02, TC-TEN03-007-E02 | ST-TEN03-007-FE-01, ST-TEN03-007-FE-02 |
| TEN03-007-A3 | AC-SEC-TEN-10-03 | Given an expired session, when the admin returns to the report, then the page takes the user to sign-in and shows no report until the user has signed in again. | TC-TEN03-007-S01 | ST-TEN03-007-FE-02 |
| TEN03-007-A4 | AC-SEC-TEN-10-05 | Given names and IDs from the list in the report, when they are shown, then they are shown as plain text and never as a formula or markup. | TC-TEN03-007-S02 | ST-TEN03-007-FE-01 |

Test files. J: ST-TEN03-007-FE-03 (file named on the card).
E: {blue}`frontend/tests/e2e/employees/us-ten03-007.spec.ts`{/blue}. S: {blue}`frontend/tests/e2e/employees/us-ten03-007-security.spec.ts`{/blue}. UX: {blue}`frontend/tests/ux/ten10-<state>.spec.ts`{/blue}. File names are suggested; the LLD names only the J file.

## 3. What must exist first

| Needed | From | Why | Stand-in until it exists |
|---|---|---|---|
| Console base: stylesheet port (`hf-tokens.css`, `hf-ui.css`), ApiClient, address map | EPIC-LGN-01 (DR-06) | Every screen draws with the ported HF classes | Fixture client in Vitest |
| TenantShell, EmptyState, ViewerNote | EPIC-TEN-01 (DR-06; LLD says EPIC-TEN-02) | Frame and shared notices | Create at the same path and name if absent (first builder wins) |
| Contracts C-TEN03-04 | EPIC-TEN-03 back-end stories | The screen calls them | Mock service with the contract examples |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN03-007-FE-03 | all: J01, E01, J02, E02, S01, S02 | Test pack: write every test of the story from the criteria, as failing placeholders |
| 2 | ST-TEN03-007-FE-02 | J01, E01, J02, E02, S01 | useJobReport: polls every few seconds while queued or running; stops when finished or the page is left |
| 3 | ST-TEN03-007-FE-01 | J01, E01, J02, E02, S02 | UploadResultReport: counts line, table Employee ID, Name, Result, Reason; plain text only |

## 5. The sub-tasks

### ST-TEN03-007-FE-01 UploadResultReport: counts line, table Employee ID, Name, Result, Reason; plain 

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/employees/components/UploadResultReport/UploadResultReport.tsx` (New) |
| Classes and methods | UploadResultReport: counts line, table Employee ID, Name, Result, Reason; plain text only |
| What to do | Build the component: UploadResultReport: counts line, table Employee ID, Name, Result, Reason; plain text only. Use the ported HF classes of the LLD 6.7 HF table; draw every state of the story.<br>DR-14: Polling stops on `done` or `failed` (LLD says finished).<br>Steps, in order:<br>1. Ask C-TEN03-04 every few seconds while the state is queued or running; stop when done or when the page is left.<br>2. Draw the counts the server returned (never computed from the rows).<br>3. Draw Result in words (Accepted, Refused) with code and hint.<br>4. Names and IDs are plain text only (AC-SEC-TEN-10-05).<br>5. 404: 'report not found'.<br>6. 401: sign-in; no report is shown until then (AC-SEC-TEN-10-03).<br>7. Worker slow or down: the page says the job is waiting (suggested). A CSV download is not built until agreed (B-05). |
| Depends on | ST-TEN03-007-FE-03 (tests first); ST-TEN03-007-FE-02; Reuse TenantShell, ViewerNote (EPIC-TEN-01), ApiClient (EPIC-LGN-01), per DR-06 |
| Test first | TC-TEN03-007-J01, TC-TEN03-007-E01, TC-TEN03-007-J02, TC-TEN03-007-E02, TC-TEN03-007-S02. Written first in ST-TEN03-007-FE-03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 Steps paragraph |
| OWASP | A03 · AC-SEC-TEN-10-05 · Given names and IDs from the list in the report, when they are shown, then they are shown as plain text and never as a formula or markup. The control class is built in ST-TEN03-003-BE-07; this card keeps it true on this story's route or screen. |
| HF reference | HF-TEN-10-employee-photo-upload.html · states: upload-in-progress · This card draws them with the HF classes of the LLD 6.7 HF table · UX-TEN10-03. |
| Done when | tests J01, E01, J02, E02 pass; the security test S02 of AC-SEC-TEN-10-05 passes, and `@owasp A03 AC-SEC-TEN-10-05` is in the class block of the pseudo-code; the UX test of its states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-007-FE-02 useJobReport: polls every few seconds while queued or running; stops when finish

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/employees/hooks/useJobReport.ts` (New) |
| Classes and methods | useJobReport: polls every few seconds while queued or running; stops when done or the page is left |
| What to do | Write the hook: useJobReport: polls every few seconds while queued or running; stops when done or the page is left.<br>DR-14: Polling stops on `done` or `failed` (LLD says finished).<br>Steps, in order:<br>1. Ask C-TEN03-04 every few seconds while the state is queued or running; stop when done or when the page is left.<br>2. Draw the counts the server returned (never computed from the rows).<br>3. Draw Result in words (Accepted, Refused) with code and hint.<br>4. Names and IDs are plain text only (AC-SEC-TEN-10-05).<br>5. 404: 'report not found'.<br>6. 401: sign-in; no report is shown until then (AC-SEC-TEN-10-03).<br>7. Worker slow or down: the page says the job is waiting (suggested). A CSV download is not built until agreed (B-05). |
| Depends on | ST-TEN03-007-FE-03 (tests first); Reuse ApiClient (EPIC-LGN-01) |
| Test first | TC-TEN03-007-J01, TC-TEN03-007-E01, TC-TEN03-007-J02, TC-TEN03-007-E02, TC-TEN03-007-S01. Written first in ST-TEN03-007-FE-03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 Steps paragraph |
| OWASP | A01, A07 · AC-SEC-TEN-10-03 · Given an expired session, when the admin returns to the report, then the page takes the user to sign-in and shows no report until the user has signed in again. The control class is built in ST-TEN03-001-BE-13, ST-TEN03-004-BE-05; this card keeps it true on this story's route or screen. |
| HF reference | HF-TEN-10-employee-photo-upload.html · states: upload-in-progress · This card draws nothing itself; the screen states UX-TEN10-03 cannot pass without it. |
| Done when | tests J01, E01, J02, E02 pass; the security test S01 of AC-SEC-TEN-10-03 passes, and `@owasp A01 AC-SEC-TEN-10-03` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401: S01; 422: J02; 400: S02; 500 and network: no internal text in the body; shared handler tests of EPIC-SEC-01 (no 500 branch is added here); Late call: a reply that arrives after sign-out or after the page is left is dropped (tests S01)<br>Not applicable: rollback test, date rule, identifiers in the path, credential question. |

### ST-TEN03-007-FE-03 UploadResultReportTests (J)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/employees/components/UploadResultReport/UploadResultReport.test.tsx` (New) |
| Classes and methods | UploadResultReportTests (J) |
| What to do | Write the tests of the story from the criteria in section 2: UploadResultReportTests (J). Each test starts as a failing placeholder and becomes real as the cards are built.<br>Also create the E file `frontend/tests/e2e/employees/us-ten03-007.spec.ts`, the S file `frontend/tests/e2e/employees/us-ten03-007-security.spec.ts` and the UX specs in `frontend/tests/ux/` (suggested names) for section 2 and the UX ids UX-TEN10-03. |
| Depends on | Nothing in this story |
| Test first | This card is the test pack. Tests: J01, E01, J02, E02, S01, S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 |
| HF reference | HF-TEN-10-employee-photo-upload.html · states: upload-in-progress · This card owns the UX spec: one check per state (UX-TEN10-03) in `frontend/tests/ux/` (Suggested path). |
| Done when | every test of the story exists, failed for the right reason before the code, and passes at the end; S tests are saved under `.../test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

## 6. Trace of the sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-TEN03-007-FE-01 | TEN03-007-A1, TEN03-007-A2, TEN03-007-A4 | J01, E01, J02, E02, S02 | frontend/src/features/employees/components/UploadResultReport/UploadResultReport.tsx (+ index.ts) | 6.7 |
| ST-TEN03-007-FE-02 | TEN03-007-A1, TEN03-007-A2, TEN03-007-A3 | J01, E01, J02, E02, S01 | frontend/src/features/employees/hooks/useJobReport.ts | 6.7 |
| ST-TEN03-007-FE-03 | - | - | frontend/src/features/employees/components/UploadResultReport/UploadResultReport.test.tsx | 6.7 |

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
| B-05 | Is the report kept, for how long, downloadable? | {blue}Keep 3 months; offer a CSV download later{/blue} | Not yet; the owner decides |
| B-10 | Where the report (personal data) is stored | {blue}Table enrolment_job_rows, encrypted at rest, deleted with the tenant and after 3 months{/blue} | Not yet; the owner decides |
| D-03 | The stories say upload_jobs; HLD has enrolment_jobs with result_ref in object storage | {blue}Use enrolment_jobs and a table enrolment_job_rows; no object storage in Phase 1{/blue} | Decided by the register: DR-14 |
| T-01 | The LLD names the J test file only; the P, E, S and UX test files of this story are not in its tables | {blue}Use the suggested names in section 2 and add them to the LLD v0.2{/blue} | Not yet; the owner decides |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First sub-task document, written from LLD v0.1 pass 1 (no pseudo-code files yet) |
