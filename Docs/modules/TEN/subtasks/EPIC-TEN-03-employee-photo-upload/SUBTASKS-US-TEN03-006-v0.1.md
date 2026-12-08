# Sub-tasks US-TEN03-006 Tenant Admin starts a bulk upload (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the story, the LLD or the decision register. Paths are relative to `source-code/`. Sizes are relative; hours are shared out at sprint planning.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives the cards of one story: the file, the class and method, what to do, what it needs, the test written first and when it is done. The LLD reserved the IDs; none is changed here.

| Item | Value |
|---|---|
| Story | US-TEN03-006 Tenant Admin starts a bulk upload (FE) |
| Epic | EPIC-TEN-03 |
| Built from | LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md (slices 6.6); stories.json v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`) |
| Sub-tasks (cards) | 4 |
| Criteria | 6 (2 functional, 4 security) |
| Pseudo-code | Not yet written (pass 2). Each card points to the LLD steps; the pseudo-code is copied from the LLD when pass 2 exists |
| Version | v0.1 draft, 5 December 2026 |

**Test-letter note.** J is a unit test (pytest for the back end, Vitest for the front end), P a pytest API test, E a Playwright journey, S a security test, UX a screen-state check. A full test id is `TC-TEN03-006-<letter><nn>`.

## 2. Acceptance criteria and tests

One row per criterion. A functional criterion has the pair J (Vitest) and E (Playwright); a security criterion has one security test S. The functional numbers count in order; security criteria are counted separately.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN03-006-A1 | AC-TEN-10-05 | {blue}Given the Many employees tab, a set of photos and a list of employee ID, name and group, when the admin chooses Start upload, then one upload job starts and the page shows the job.{/blue} | TC-TEN03-006-J01, TC-TEN03-006-E01 | ST-TEN03-006-FE-01, ST-TEN03-006-FE-03 |
| TEN03-006-A2 | AC-TEN-10-06 | Given more than 500 photos are chosen (612 on the page), when the admin tries to start, then the page says 'Too many photos for one upload', suggests splitting the list in two and uploading one after the other, and no job starts. | TC-TEN03-006-J02, TC-TEN03-006-E02 | ST-TEN03-006-FE-01, ST-TEN03-006-FE-03 |
| TEN03-006-A3 | AC-SEC-TEN-10-04 | Given a file that is not a JPEG or PNG, is damaged or is too large, when it is dropped, then the page shows the reason and the file is not sent. | TC-TEN03-006-S01 | ST-TEN03-006-FE-01 |
| TEN03-006-A4 | AC-SEC-TEN-10-05 | Given a list with a wrong column, a wrong type, too long a value, a line-break character or text starting with = + - @, when the server refuses rows, then the page names the row and field, and the stored text is shown later as plain text and never as a formula. | TC-TEN03-006-S02 | ST-TEN03-006-FE-01 |
| TEN03-006-A5 | AC-SEC-TEN-10-06 | Given more than 500 photos, when the page stops them, then it says so on the page and the server still refuses the same upload if it is sent straight to the API. | TC-TEN03-006-S03 | ST-TEN03-006-FE-03 |
| TEN03-006-A6 | AC-SEC-TEN-10-07 | Given Start upload is chosen twice quickly, when the second click arrives, then the page sends one call with one idempotency key, so one upload job starts. | TC-TEN03-006-S04 | ST-TEN03-006-FE-01 |

Test files. J: ST-TEN03-006-FE-04 (file named on the card).
E: {blue}`frontend/tests/e2e/employees/us-ten03-006.spec.ts`{/blue}. S: {blue}`frontend/tests/e2e/employees/us-ten03-006-security.spec.ts`{/blue}. UX: {blue}`frontend/tests/ux/ten10-<state>.spec.ts`{/blue}. File names are suggested; the LLD names only the J file.

## 3. What must exist first

| Needed | From | Why | Stand-in until it exists |
|---|---|---|---|
| Console base: stylesheet port (`hf-tokens.css`, `hf-ui.css`), ApiClient, address map | EPIC-LGN-01 (DR-06) | Every screen draws with the ported HF classes | Fixture client in Vitest |
| TenantShell, EmptyState, ViewerNote | EPIC-TEN-01 (DR-06; LLD says EPIC-TEN-02) | Frame and shared notices | Create at the same path and name if absent (first builder wins) |
| Contracts C-TEN03-03 | EPIC-TEN-03 back-end stories | The screen calls them | Mock service with the contract examples |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN03-006-FE-04 | all: J01, E01, J02, E02, S01, S02, S03, S04 | Test pack: write every test of the story from the criteria, as failing placeholders |
| 2 | ST-TEN03-006-FE-02 | none of its own | parseBulkList: reads the CSV header and rows for a first check (comfort; server repeats it) |
| 3 | ST-TEN03-006-FE-03 | J01, E01, J02, E02, S03 | useBulkEnroll: sends one multipart upload with one idempotency key; keeps job id in the route |
| 4 | ST-TEN03-006-FE-01 | J01, E01, J02, E02, S01, S02, S04 | BulkUploadPanel: photos and list drop areas, count, 'Too many photos for one upload' message, Start upload; states empty, photos chosen, too many photos, starting, started, error |

## 5. The sub-tasks

### ST-TEN03-006-FE-01 BulkUploadPanel: photos and list drop areas, count, 'Too many photos for one upl

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/employees/components/BulkUploadPanel/BulkUploadPanel.tsx` (New) |
| Classes and methods | BulkUploadPanel: photos and list drop areas, count, 'Too many photos for one upload' message, Start upload; states empty, photos chosen, too many photos, starting, started, error |
| What to do | Build the component: BulkUploadPanel: photos and list drop areas, count, 'Too many photos for one upload' message, Start upload; states empty, photos chosen, too many photos, starting, started, error. Use the ported HF classes of the LLD 6.6 HF table; draw every state of the story.<br>Steps, in order:<br>1. Show 'Photos plus a list of employee ID, name and group' and the drop area.<br>2. Count photos; above 500 show the message with the count and send nothing (AC-SEC-TEN-10-06 page side; the server refuses the same upload when sent straight to the API).<br>3. Read the list with `parseBulkList` for a first look; the server repeats every check.<br>4. Start upload sends one multipart request with one idempotency key (AC-SEC-TEN-10-07).<br>5. 400 LIST_ROW_INVALID: show row and field; the stored text is later shown as plain text (AC-SEC-TEN-10-05).<br>6. 202: put the job id in the page route (`?job=`) and show 6.7. |
| Depends on | ST-TEN03-006-FE-04 (tests first); ST-TEN03-006-FE-03; ST-TEN03-006-FE-02; Reuse TenantShell, ViewerNote (EPIC-TEN-01), ApiClient (EPIC-LGN-01), per DR-06 |
| Test first | TC-TEN03-006-J01, TC-TEN03-006-E01, TC-TEN03-006-J02, TC-TEN03-006-E02, TC-TEN03-006-S01, TC-TEN03-006-S02, TC-TEN03-006-S04. Written first in ST-TEN03-006-FE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 Steps paragraph |
| OWASP | A03, A04 · AC-SEC-TEN-10-04 · Given a file that is not a JPEG or PNG, is damaged or is too large, when it is dropped, then the page shows the reason and the file is not sent. The control class is built in ST-TEN03-001-BE-02, ST-TEN03-001-BE-17; this card keeps it true on this story's route or screen.<br>A03 · AC-SEC-TEN-10-05 · Given a list with a wrong column, a wrong type, too long a value, a line-break character or text starting with = + - @, when the server refuses rows, then the page names the row and field, and the stored text is shown later as plain text and never as a formula. The control class is built in ST-TEN03-003-BE-07; this card keeps it true on this story's route or screen.<br>A04 · AC-SEC-TEN-10-07 · Given Start upload is chosen twice quickly, when the second click arrives, then the page sends one call with one idempotency key, so one upload job starts. The control class is built in ST-TEN03-001-BE-13; this card keeps it true on this story's route or screen. |
| HF reference | HF-TEN-10-employee-photo-upload.html · states: main (Many employees tab), large-upload · This card draws them with the HF classes of the LLD 6.6 HF table · UX-TEN10-02, UX-TEN10-04. |
| Done when | tests J01, E01, J02, E02 pass; the security test S01, S02, S04 of AC-SEC-TEN-10-04, AC-SEC-TEN-10-05, AC-SEC-TEN-10-07 passes, and `@owasp A03 AC-SEC-TEN-10-04` is in the class block of the pseudo-code; the UX test of its states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Credential question: the form carries no password, code or e-mail address (ids, names, files only)<br>Not applicable: branch table, rollback test, date rule, identifiers in the path, late call. |

### ST-TEN03-006-FE-02 parseBulkList: reads the CSV header and rows for a first check (comfort; server 

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/employees/utils/parseBulkList.ts` (New) |
| Classes and methods | parseBulkList: reads the CSV header and rows for a first check (comfort; server repeats it) |
| What to do | Write the helper, types and constants: parseBulkList: reads the CSV header and rows for a first check (comfort; server repeats it).<br>Behaviour: as the LLD 6.6 class row says. |
| Depends on | ST-TEN03-006-FE-04 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN03-006-FE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 |
| HF reference | HF-TEN-10-employee-photo-upload.html · states: main (Many employees tab), large-upload · This card draws nothing itself; the screen states UX-TEN10-02, UX-TEN10-04 cannot pass without it. |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-006-FE-03 useBulkEnroll: sends one multipart upload with one idempotency key; keeps job id

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/employees/hooks/useBulkEnroll.ts` (New) |
| Classes and methods | useBulkEnroll: sends one multipart upload with one idempotency key; keeps job id in the route |
| What to do | Write the hook: useBulkEnroll: sends one multipart upload with one idempotency key; keeps job id in the route.<br>Steps, in order:<br>1. Show 'Photos plus a list of employee ID, name and group' and the drop area.<br>2. Count photos; above 500 show the message with the count and send nothing (AC-SEC-TEN-10-06 page side; the server refuses the same upload when sent straight to the API).<br>3. Read the list with `parseBulkList` for a first look; the server repeats every check.<br>4. Start upload sends one multipart request with one idempotency key (AC-SEC-TEN-10-07).<br>5. 400 LIST_ROW_INVALID: show row and field; the stored text is later shown as plain text (AC-SEC-TEN-10-05).<br>6. 202: put the job id in the page route (`?job=`) and show 6.7. |
| Depends on | ST-TEN03-006-FE-04 (tests first); ST-TEN03-006-FE-02; Reuse ApiClient (EPIC-LGN-01) |
| Test first | TC-TEN03-006-J01, TC-TEN03-006-E01, TC-TEN03-006-J02, TC-TEN03-006-E02, TC-TEN03-006-S03. Written first in ST-TEN03-006-FE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 Steps paragraph |
| OWASP | A04 · AC-SEC-TEN-10-06 · Given more than 500 photos, when the page stops them, then it says so on the page and the server still refuses the same upload if it is sent straight to the API. The control class is built in ST-TEN03-003-BE-05; this card keeps it true on this story's route or screen. |
| HF reference | HF-TEN-10-employee-photo-upload.html · states: main (Many employees tab), large-upload · This card draws nothing itself; the screen states UX-TEN10-02, UX-TEN10-04 cannot pass without it. |
| Done when | tests J01, E01, J02, E02 pass; the security test S03 of AC-SEC-TEN-10-06 passes, and `@owasp A04 AC-SEC-TEN-10-06` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 413: J02, S03; 400: S01, S02; 500 and network: no internal text in the body; shared handler tests of EPIC-SEC-01 (no 500 branch is added here); Late call: a reply that arrives after sign-out or after the page is left is dropped<br>Not applicable: rollback test, date rule, identifiers in the path, credential question. |

### ST-TEN03-006-FE-04 BulkUploadPanelTests (J)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/employees/components/BulkUploadPanel/BulkUploadPanel.test.tsx` (New) |
| Classes and methods | BulkUploadPanelTests (J) |
| What to do | Write the tests of the story from the criteria in section 2: BulkUploadPanelTests (J). Each test starts as a failing placeholder and becomes real as the cards are built.<br>Also create the E file `frontend/tests/e2e/employees/us-ten03-006.spec.ts`, the S file `frontend/tests/e2e/employees/us-ten03-006-security.spec.ts` and the UX specs in `frontend/tests/ux/` (suggested names) for section 2 and the UX ids UX-TEN10-02, UX-TEN10-04. |
| Depends on | Nothing in this story |
| Test first | This card is the test pack. Tests: J01, E01, J02, E02, S01, S02, S03, S04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 |
| HF reference | HF-TEN-10-employee-photo-upload.html · states: main (Many employees tab), large-upload · This card owns the UX spec: one check per state (UX-TEN10-02, UX-TEN10-04) in `frontend/tests/ux/` (Suggested path). |
| Done when | every test of the story exists, failed for the right reason before the code, and passes at the end; S tests are saved under `.../test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

## 6. Trace of the sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-TEN03-006-FE-01 | TEN03-006-A1, TEN03-006-A2, TEN03-006-A3, TEN03-006-A4, TEN03-006-A6 | J01, E01, J02, E02, S01, S02, S04 | frontend/src/features/employees/components/BulkUploadPanel/BulkUploadPanel.tsx (+ index.ts) | 6.6 |
| ST-TEN03-006-FE-02 | - | - | frontend/src/features/employees/utils/parseBulkList.ts | 6.6 |
| ST-TEN03-006-FE-03 | TEN03-006-A1, TEN03-006-A2, TEN03-006-A5 | J01, E01, J02, E02, S03 | frontend/src/features/employees/hooks/useBulkEnroll.ts | 6.6 |
| ST-TEN03-006-FE-04 | - | - | frontend/src/features/employees/components/BulkUploadPanel/BulkUploadPanel.test.tsx | 6.6 |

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
| B-03 | List template and how a photo is matched to its row | {blue}CSV of employee_id, name, group_id; photo file named by employee id{/blue} | Not yet; the owner decides |
| B-04 | File types, largest upload, source of the list (CQ-01, Q-005, Q-010) | {blue}Keep 500 and JPEG or PNG until ABC answers; all are settings{/blue} | Not yet; the owner decides |
| B-10 | Where the report (personal data) is stored | {blue}Table enrolment_job_rows, encrypted at rest, deleted with the tenant and after 3 months{/blue} | Not yet; the owner decides |
| D-03 | The stories say upload_jobs; HLD has enrolment_jobs with result_ref in object storage | {blue}Use enrolment_jobs and a table enrolment_job_rows; no object storage in Phase 1{/blue} | Decided by the register: DR-14 |
| D-05 | Annex D.1 says base64 in JSON; 500 photos need multipart | {blue}Single and replace use JSON base64; bulk uses multipart; amend Annex D{/blue} | Decided by the register: DR-14 |
| T-01 | The LLD names the J test file only; the P, E, S and UX test files of this story are not in its tables | {blue}Use the suggested names in section 2 and add them to the LLD v0.2{/blue} | Not yet; the owner decides |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First sub-task document, written from LLD v0.1 pass 1 (no pseudo-code files yet) |
