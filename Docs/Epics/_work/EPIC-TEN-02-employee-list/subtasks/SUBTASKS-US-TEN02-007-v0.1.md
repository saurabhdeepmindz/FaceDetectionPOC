# Sub-tasks US-TEN02-007 Tenant Admin deactivates and reactivates an employee

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN02-007** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN02-007 - Tenant Admin deactivates and reactivates an employee (FE) |
| Epic | EPIC-TEN-02 Employee list (screen TEN-09) |
| Built from | LLD EPIC-TEN-02 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN02-03 |
| High-fidelity page | `HF-TEN-09-employee-list.html` states: main (Deactivate dialog open; Reactivate action on a deactivated row) |
| Sub-tasks | 3 (closing the tests: ST-TEN02-007-FE-03) |
| Test cases | 5 named in section 2 (1 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN02-007-<letter><nn>`. Letters for this FE story: J (unit, Vitest) and E (end to end, Playwright); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| {blue}TEN02-007-A1{/blue} | AC-TEN-09-08 | {blue}Given an active employee, when the admin chooses Deactivate, then the dialog 'Deactivate <name>?' says 'A deactivated employee is not recognised at the gates. Their face data and records are kept, and you can reactivate them at any time.'; on Deactivate the state shows Deactivated; Cancel leaves it unchanged.{/blue} | TC-TEN02-007-J01, TC-TEN02-007-E01 | ST-TEN02-007-FE-01, ST-TEN02-007-FE-02, ST-TEN02-007-FE-03 |
| {blue}TEN02-007-A2{/blue} | AC-TEN-09-09 | {blue}Given a deactivated employee, when the admin chooses Reactivate, then the state shows Active.{/blue} | TC-TEN02-007-J02, TC-TEN02-007-E02 | ST-TEN02-007-FE-01, ST-TEN02-007-FE-02, ST-TEN02-007-FE-03 |
| TEN02-007-A3 | AC-SEC-TEN-09-09 | Given Deactivate or Reactivate is chosen twice quickly, when the second click arrives, then the page sends one call only and the state shown is the one the server returned. | TC-TEN02-007-S01 | ST-TEN02-007-FE-02 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN02-007-FE-03) carries all of them.

## 3. What must exist first

Cards of other stories of this epic that this story's cards call (build them first, or use the stand-in).

| Sub-task | What | Why this story needs it |
|---|---|---|
| ST-TEN02-006-FE-01 | `EditEmployeeDialog` (component) | used by ST-TEN02-007-FE-01 |
| ST-TEN02-005-FE-04 | `ROUTES` (types) | used by ST-TEN02-007-FE-01, ST-TEN02-007-FE-03 |
| ST-TEN02-005-FE-12 | `employeesService` (service file) | used by ST-TEN02-007-FE-02 |
| ST-TEN02-005-FE-07 | `EmployeeTable` (component) | used by ST-TEN02-007-FE-03 |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN02-007-FE-03 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN02-007-FE-02 | TC-TEN02-007-{J01-J02, E01-E02, S01} | useSetEmployeeState (hook) |
| 3 | ST-TEN02-007-FE-01 | TC-TEN02-007-{J01-J02, E01-E02} | DeactivateConfirmDialog (component) |
| 4 | ST-TEN02-007-FE-03 (code part) | the cases are red; make them green | EmployeeTable; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN02-007-FE-01 DeactivateConfirmDialog (component)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/employees/components/DeactivateConfirmDialog/DeactivateConfirmDialog.tsx (+ index.ts)` - new |
| Classes and methods | DeactivateConfirmDialog: 'Deactivate <name>?', text, Cancel, Deactivate |
| What to do | Build the component `DeactivateConfirmDialog` (DeactivateConfirmDialog: 'Deactivate <name>?', text, Cancel, Deactivate) with the HF class names. Every name or text from the server is drawn as plain text, never as markup. Props are typed; no data call inside (the hook does it). Cover the states the HF page shows.<br>From the LLD: HF screens and states: TEN-09 'Deactivate confirmation' (images/TEN-09-employee-list_deactivate-confirmation.png): modal with a warning text, Cancel (btn-neutral) and Deactivate; the Reactivate row action has no dialog. |
| Depends on | ST-TEN02-006-FE-01, ST-TEN02-005-FE-04, ST-TEN02-007-FE-03 (the tests of the story, written first) |
| Test first | TC-TEN02-007-{J01-J02, E01-E02} in `frontend/src/features/employees/components/DeactivateConfirmDialog/DeactivateConfirmDialog.test.tsx` {blue}(Suggested name, beside the file){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 (slice text under the file table, Slice 7 - Deactivate and reactivate) |
| HF reference | `HF-TEN-09-employee-list.html`, screen TEN-09; block: part of the screen state(s) of this story; UX test ids: UX-TEN09-03 |
| Prevention checks | Credential question: the dialog holds no code, password or e-mail address, so no `method=post` form; the reply is read through the service only |
| Done when | the tests named in Test first pass; the UX test of its states passes (UX-TEN09-03) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-007-FE-02 useSetEmployeeState (hook)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/employees/hooks/useSetEmployeeState.ts` - new |
| Classes and methods | useSetEmployeeState: one call per click, shows the state the server returned |
| What to do | Create the hook `useSetEmployeeState` (useSetEmployeeState: one call per click, shows the state the server returned) with TanStack Query. It calls the service file only, keeps the server reply as the source of truth, and passes the error class to the component. |
| Depends on | ST-TEN02-005-FE-12, ST-TEN02-007-FE-03 (the tests of the story, written first) |
| Test first | TC-TEN02-007-{J01-J02, E01-E02} in `frontend/src/features/employees/hooks/useSetEmployeeState.test.ts` {blue}(Suggested name, beside the file){/blue}; TC-TEN02-007-{S01} in `backend/tests/security/test_story_007_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7, file table row ST-TEN02-007-FE-02 (Slice 7 - Deactivate and reactivate) |
| OWASP | A04 · AC-SEC-TEN-09-09 · proved by the security test TC-TEN02-007-S01 of this story (the security pack) |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN09-03 (`HF-TEN-09-employee-list.html`) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the security test `S01` of `AC-SEC-TEN-09-09` passes, and `@owasp A04 AC-SEC-TEN-09-09` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-007-FE-03 EmployeeTable (component)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/employees/components/EmployeeTable/EmployeeTable.tsx` - extend (same file as ST-TEN02-005-FE-07) |
| Classes and methods | EmployeeTable: row actions Edit, Deactivate or Reactivate, Delete face data (Tenant Admin only) |
| What to do | Build the component `EmployeeTable` (EmployeeTable: row actions Edit, Deactivate or Reactivate, Delete face data (Tenant Admin only)) with the HF class names. Every name or text from the server is drawn as plain text, never as markup. Props are typed; no data call inside (the hook does it). Cover the states the HF page shows.<br>Steps (from the LLD steps table):<br>1. Draw the state as a word (Active, Deactivated), never by colour alone; names as plain text (no raw HTML) [A03: console output rules (EPIC-SEC-01)] |
| Depends on | ST-TEN02-005-FE-07, ST-TEN02-007-FE-01, ST-TEN02-005-FE-04 |
| Test first | Write all of these first (this card closes the story's tests): TC-TEN02-007-{J01-J02} in `frontend/src/features/employees/components/EmployeeTable/EmployeeTable.test.tsx` {blue}(Suggested name, beside the file){/blue}; TC-TEN02-007-{E01-E02} in `frontend/tests/e2e/employees/story_007.spec.ts` {blue}(Suggested name){/blue}; TC-TEN02-007-{S01} in `backend/tests/security/test_story_007_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/`; UX: UX-TEN09-03 in `frontend/tests/ux/` {blue}(Suggested){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 steps table "Steps: useEmployees and EmployeeListPage" (slice 6.7 Slice 7 - Deactivate and reactivate) |
| HF reference | `HF-TEN-09-employee-list.html`, screen TEN-09; block: part of the screen state(s) of this story; UX test ids: UX-TEN09-03 |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | every test case of section 2 passes (5 cases); the security cases run in the security suite and save under `test-results/security/`; the UX test of its states passes (UX-TEN09-03) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN02-007-FE-01 | TEN02-007-A1, TEN02-007-A2 | TC-TEN02-007-{J01-J02, E01-E02} | `frontend/src/features/employees/components/DeactivateConfirmDialog/DeactivateConfirmDialog.tsx` | 6.7 Slice 7 - Deactivate and reactivate |
| ST-TEN02-007-FE-02 | TEN02-007-A1, TEN02-007-A2, TEN02-007-A3 | TC-TEN02-007-{J01-J02, E01-E02, S01} | `frontend/src/features/employees/hooks/useSetEmployeeState.ts` | 6.7 Slice 7 - Deactivate and reactivate |
| ST-TEN02-007-FE-03 | TEN02-007-A1, TEN02-007-A2 | TC-TEN02-007-{J01-J02, E01-E02} | `frontend/src/features/employees/components/EmployeeTable/EmployeeTable.tsx` | 6.7 Slice 7 - Deactivate and reactivate |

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
| 1 | The LLD security table (7a) names no card of this story for: AC-SEC-TEN-09-09 (on ST-TEN02-007-FE-02). The OWASP row is put on the card where the LLD steps table names the control (or on the card that closes the tests) | {blue}Confirm the card, or move the row in LLD v0.2{/blue} | Open |
| 2 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 3 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
