# Sub-tasks US-TEN02-006 Tenant Admin edits an employee's details

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN02-006** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN02-006 - Tenant Admin edits an employee's details (FE) |
| Epic | EPIC-TEN-02 Employee list (screen TEN-09) |
| Built from | LLD EPIC-TEN-02 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN02-02 |
| High-fidelity page | `HF-TEN-09-employee-list.html` states: main (Edit employee details dialog open) |
| Sub-tasks | 4 (closing the tests: ST-TEN02-006-FE-04) |
| Test cases | 10 named in section 2 (2 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN02-006-<letter><nn>`. Letters for this FE story: J (unit, Vitest) and E (end to end, Playwright); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| TEN02-006-A1 | AC-TEN-09-05 | Given a Tenant Admin chooses Edit on a row, when the dialog 'Edit employee details' opens, then it shows the Name, Group and Custom details of that employee, Name and Group are marked required, and the note 'Free text kept with the employee. The face data cannot be edited here.' is shown. | TC-TEN02-006-J01, TC-TEN02-006-E01 | ST-TEN02-006-FE-01, ST-TEN02-006-FE-03, ST-TEN02-006-FE-04 |
| {blue}TEN02-006-A2{/blue} | AC-TEN-09-06 | {blue}Given the Edit dialog with valid values, when the admin chooses Save, then the list shows the new name, group and custom details and a confirmation is shown.{/blue} | TC-TEN02-006-J02, TC-TEN02-006-E02 | ST-TEN02-006-FE-01, ST-TEN02-006-FE-03, ST-TEN02-006-FE-04 |
| {blue}TEN02-006-A3{/blue} | AC-TEN-09-07 | {blue}Given the group choice in the Edit dialog, when the admin opens it, then only the groups of the tenant are offered; the employee keeps the employee ID.{/blue} | TC-TEN02-006-J03, TC-TEN02-006-E03 | ST-TEN02-006-FE-01, ST-TEN02-006-FE-03, ST-TEN02-006-FE-04 |
| TEN02-006-A4 | AC-TEN-09-04 | Given the dialog and the list after saving, when they are shown, then they never contain a face template, image or vector. | TC-TEN02-006-J04, TC-TEN02-006-E04 | ST-TEN02-006-FE-01, ST-TEN02-006-FE-03, ST-TEN02-006-FE-04 |
| TEN02-006-A5 | AC-SEC-TEN-09-07 | Given a name, group or custom-detail value with the wrong type, too long, or holding markup or script, when the admin saves, then the dialog shows the server's message naming the field, nothing is saved, and stored markup is shown as plain text. | TC-TEN02-006-S01 | ST-TEN02-006-FE-01 |
| TEN02-006-A6 | AC-SEC-TEN-09-08 | Given an edit that names a group of another tenant or a group that does not exist, when the server refuses it, then the dialog shows the refusal and the list keeps the earlier group. | TC-TEN02-006-S02 | ST-TEN02-006-FE-01 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN02-006-FE-04) carries all of them.

## 3. What must exist first

Cards of other stories of this epic that this story's cards call (build them first, or use the stand-in).

| Sub-task | What | Why this story needs it |
|---|---|---|
| ST-TEN02-005-FE-04 | `ROUTES` (types) | used by ST-TEN02-006-FE-01 |
| ST-TEN02-005-FE-12 | `employeesService` (service file) | used by ST-TEN02-006-FE-03 |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN02-006-FE-04 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN02-006-FE-02 | TC-TEN02-006-{J01-J04, E01-E04} | employeeSchema (zod schema) |
| 3 | ST-TEN02-006-FE-03 | TC-TEN02-006-{J01-J04, E01-E04} | useUpdateEmployee (hook) |
| 4 | ST-TEN02-006-FE-01 | TC-TEN02-006-{J01-J04, E01-E04, S01-S02} | EditEmployeeDialog (component) |
| 5 | ST-TEN02-006-FE-04 (code part) | the cases are red; make them green | EditEmployeeDialogTests; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN02-006-FE-01 EditEmployeeDialog (component)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/employees/components/EditEmployeeDialog/EditEmployeeDialog.tsx (+ index.ts)` - new |
| Classes and methods | EditEmployeeDialog: Name*, Group*, Custom details, note, Cancel, Save; states closed, open, saving, error |
| What to do | Build the component `EditEmployeeDialog` (EditEmployeeDialog: Name*, Group*, Custom details, note, Cancel, Save; states closed, open, saving, error) with the HF class names. Every name or text from the server is drawn as plain text, never as markup. Props are typed; no data call inside (the hook does it). Cover the states the HF page shows.<br>From the LLD: HF screens and states: TEN-09 'Edit employee details' dialog (images/TEN-09-employee-list_edit-employee.png): modal with Name, Group, Custom details, note, Cancel, Save (classes scrim, modal, modal-head, modal-body, form-grid, field, textarea, modal-foot).<br>From the LLD: Steps: EditEmployeeDialog and useUpdateEmployee. (1) Open with the row values and the group list of the tenant from useGroupChoices (an employee whose group is deactivated still shows it). (2) Check with employeeSchema for comfort. (3) Save is disabled while the call runs. (4) Send C-TEN02-02 with the row version. (5) On 200 close, refresh the row, show a confirmation. (6) On CONFLICT say the record changed and offer reload. (7) On VALIDATION_FAILED show the server's message under the named field. (8) 404: say the employee is gone and refresh the list. (9) 401: sign-in; nothing saved. |
| Depends on | ST-TEN02-005-FE-04, ST-TEN02-006-FE-04 (the tests of the story, written first) |
| Test first | TC-TEN02-006-{J01-J04, E01-E04} in `frontend/src/features/employees/components/EditEmployeeDialog/EditEmployeeDialog.test.tsx` (LLD); TC-TEN02-006-{S01-S02} in `backend/tests/security/test_story_006_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (slice text under the file table, Slice 6 - Edit dialog) |
| OWASP | A03 · AC-SEC-TEN-09-07 · proved by the security test TC-TEN02-006-S01 of this story (the security pack); A01 · AC-SEC-TEN-09-08 · proved by the security test TC-TEN02-006-S02 of this story (the security pack); A03 · AC-SEC-TEN-09-08 · proved by the security test TC-TEN02-006-S02 of this story (the security pack) |
| HF reference | `HF-TEN-09-employee-list.html`, screen TEN-09; block: part of the screen state(s) of this story; UX test ids: UX-TEN09-02 |
| Prevention checks | Credential question: the dialog holds no code, password or e-mail address, so no `method=post` form; the reply is read through the service only |
| Done when | the tests named in Test first pass; the security test `S01` of `AC-SEC-TEN-09-07`, `S02` of `AC-SEC-TEN-09-08` passes, and `@owasp A01 AC-SEC-TEN-09-08`, `@owasp A03 AC-SEC-TEN-09-07`, `@owasp A03 AC-SEC-TEN-09-08` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the UX test of its states passes (UX-TEN09-02) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-006-FE-02 employeeSchema (zod schema)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/employees/schemas/employeeSchema.ts` - new |
| Classes and methods | employeeSchema (zod): name 1-100, group required, custom details 0-500 (comfort check) |
| What to do | Create the zod schema(s) (employeeSchema (zod): name 1-100, group required, custom details 0-500 (comfort check)). They are a comfort check and the shape of the reply; the server decides.<br>From the LLD: Steps: EditEmployeeDialog and useUpdateEmployee. (1) Open with the row values and the group list of the tenant from useGroupChoices (an employee whose group is deactivated still shows it). (2) Check with employeeSchema for comfort. (3) Save is disabled while the call runs. (4) Send C-TEN02-02 with the row version. (5) On 200 close, refresh the row, show a confirmation. (6) On CONFLICT say the record changed and offer reload. (7) On VALIDATION_FAILED show the server's message under the named field. (8) 404: say the employee is gone and refresh the list. (9) 401: sign-in; nothing saved. |
| Depends on | ST-TEN02-006-FE-04 (the tests of the story, written first) |
| Test first | TC-TEN02-006-{J01-J04, E01-E04} in `frontend/src/features/employees/components/EditEmployeeDialog/EditEmployeeDialog.test.tsx` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (slice text under the file table, Slice 6 - Edit dialog) |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN09-02 (`HF-TEN-09-employee-list.html`) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-006-FE-03 useUpdateEmployee (hook)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/employees/hooks/useUpdateEmployee.ts` - new |
| Classes and methods | useUpdateEmployee: sends the row version; on CONFLICT offers reload |
| What to do | Create the hook `useUpdateEmployee` (useUpdateEmployee: sends the row version; on CONFLICT offers reload) with TanStack Query. It calls the service file only, keeps the server reply as the source of truth, and passes the error class to the component.<br>From the LLD: Steps: EditEmployeeDialog and useUpdateEmployee. (1) Open with the row values and the group list of the tenant from useGroupChoices (an employee whose group is deactivated still shows it). (2) Check with employeeSchema for comfort. (3) Save is disabled while the call runs. (4) Send C-TEN02-02 with the row version. (5) On 200 close, refresh the row, show a confirmation. (6) On CONFLICT say the record changed and offer reload. (7) On VALIDATION_FAILED show the server's message under the named field. (8) 404: say the employee is gone and refresh the list. (9) 401: sign-in; nothing saved. |
| Depends on | ST-TEN02-005-FE-12, ST-TEN02-006-FE-04 (the tests of the story, written first) |
| Test first | TC-TEN02-006-{J01-J04, E01-E04} in `frontend/src/features/employees/components/EditEmployeeDialog/EditEmployeeDialog.test.tsx` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (slice text under the file table, Slice 6 - Edit dialog) |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN09-02 (`HF-TEN-09-employee-list.html`) |
| Prevention checks | Date rule: day and week limits use the shared IST day helper; a test with the clock at 23:00 local time (supporting test) |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-006-FE-04 EditEmployeeDialog.test.tsx (tests)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/employees/components/EditEmployeeDialog/EditEmployeeDialog.test.tsx` - new |
| Classes and methods | EditEmployeeDialogTests (J) |
| What to do | Write the test file(s) with the cases listed (EditEmployeeDialogTests (J)). Cases start red and become green as the component cards are built. |
| Depends on | ST-TEN02-006-FE-01, ST-TEN02-006-FE-02, ST-TEN02-006-FE-03 |
| Test first | Write all of these first (this card closes the story's tests): the test file of this card, `frontend/src/features/employees/components/EditEmployeeDialog/EditEmployeeDialog.test.tsx`: EditEmployeeDialogTests (J); TC-TEN02-006-{J01-J04} in `frontend/src/features/employees/components/EditEmployeeDialog/EditEmployeeDialog.test.tsx` (LLD); TC-TEN02-006-{E01-E04} in `frontend/tests/e2e/employees/story_006.spec.ts` {blue}(Suggested name){/blue}; TC-TEN02-006-{S01-S02} in `backend/tests/security/test_story_006_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/`; UX: UX-TEN09-02 in `frontend/tests/ux/` {blue}(Suggested){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6, file table row ST-TEN02-006-FE-04 (Slice 6 - Edit dialog) |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN09-02 (`HF-TEN-09-employee-list.html`) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | every test case of section 2 passes (10 cases); the security cases run in the security suite and save under `test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN02-006-FE-01 | TEN02-006-A1, TEN02-006-A2, TEN02-006-A3, TEN02-006-A4, TEN02-006-A5, TEN02-006-A6 | TC-TEN02-006-{J01-J04, E01-E04, S01-S02} | `frontend/src/features/employees/components/EditEmployeeDialog/EditEmployeeDialog.tsx` | 6.6 Slice 6 - Edit dialog |
| ST-TEN02-006-FE-02 | supports the story | none of its own | `frontend/src/features/employees/schemas/employeeSchema.ts` | 6.6 Slice 6 - Edit dialog |
| ST-TEN02-006-FE-03 | TEN02-006-A1, TEN02-006-A2, TEN02-006-A3, TEN02-006-A4 | TC-TEN02-006-{J01-J04, E01-E04} | `frontend/src/features/employees/hooks/useUpdateEmployee.ts` | 6.6 Slice 6 - Edit dialog |
| ST-TEN02-006-FE-04 | TEN02-006-A1, TEN02-006-A2, TEN02-006-A3, TEN02-006-A4 | TC-TEN02-006-{J01-J04, E01-E04} | `frontend/src/features/employees/components/EditEmployeeDialog/EditEmployeeDialog.test.tsx` | 6.6 Slice 6 - Edit dialog |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (when pass 2 exists, the card gains its file path). Until then build from the steps in the card.
- Test first: write the failing test of the card from the test-pack card, then the code.
- Update the LLD with the code in the same pull request; if code and LLD differ, the LLD is corrected first.
- Status values in the class block: `pseudo`, `elaborated`, `built`. A class with a security row is `built` only when its S test passes.
- Platform classes are reused, never copied (EPIC-SEC-01, EPIC-PLT-03, EPIC-LGN-01 as named in Depends on).
- No secret, name, image, template or token in any log line or test output.
- Where the LLD and the decision register differ, the register wins (it is named in the card).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | The LLD security table (7a) names no card of this story for: AC-SEC-TEN-09-07 (on ST-TEN02-006-FE-01); AC-SEC-TEN-09-08 (on ST-TEN02-006-FE-01). The OWASP row is put on the card where the LLD steps table names the control (or on the card that closes the tests) | {blue}Confirm the card, or move the row in LLD v0.2{/blue} | Open |
| 2 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 3 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
