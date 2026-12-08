# Sub-tasks US-TEN02-008 Tenant Admin starts deletion of an employee's face data

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN02-008** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN02-008 - Tenant Admin starts deletion of an employee's face data (FE) |
| Epic | EPIC-TEN-02 Employee list (screen TEN-09) |
| Built from | LLD EPIC-TEN-02 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN02-04 |
| High-fidelity page | `HF-TEN-09-employee-list.html` states: main (Delete face data dialog open) |
| Sub-tasks | 3 (closing the tests: ST-TEN02-008-FE-01) |
| Test cases | 5 named in section 2 (1 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN02-008-<letter><nn>`. Letters for this FE story: J (unit, Vitest) and E (end to end, Playwright); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| {blue}TEN02-008-A1{/blue} | AC-TEN-09-11 | {blue}Given a Tenant Admin chooses Delete face data on a row, when the dialog opens, then it reads 'Delete face data of <name> (<ID>)?', 'This cannot be undone', 'The face data is removed for good (FR-027). Earlier check records stay for the retention period of 3 months. They show the employee ID only and hold no face data (T-D6).', asks for 'Reason for the deletion', and Cancel leaves everything unchanged.{/blue} | TC-TEN02-008-J01, TC-TEN02-008-E01 | ST-TEN02-008-FE-01, ST-TEN02-008-FE-03 |
| {blue}TEN02-008-A2{/blue} | AC-TEN-09-12 | {blue}Given the delete dialog with a reason, when the admin chooses Delete face data, then the deletion is started for this tenant only and the screen shows the result.{/blue} | TC-TEN02-008-J02, TC-TEN02-008-E02 | ST-TEN02-008-FE-01, ST-TEN02-008-FE-03 |
| {blue}TEN02-008-A3{/blue} | AC-SEC-TEN-09-12 | {blue}Given the delete dialog, when the admin tries to confirm without a reason, then the button does not send and the dialog asks for the reason; the server also refuses it.{/blue} | TC-TEN02-008-S01 | ST-TEN02-008-FE-01 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN02-008-FE-01) carries all of them.

## 3. What must exist first

Cards of other stories of this epic that this story's cards call (build them first, or use the stand-in).

| Sub-task | What | Why this story needs it |
|---|---|---|
| ST-TEN02-005-FE-04 | `ROUTES` (types) | used by ST-TEN02-008-FE-01, ST-TEN02-008-FE-02 |
| ST-TEN02-005-FE-12 | `employeesService` (service file) | used by ST-TEN02-008-FE-03 |

Platform classes used, not rebuilt: Reuse ConfirmWithReason (EPIC-SEC-01).

Stand-ins named in the LLD for this story: ST-TEN02-008-FE-02 ().

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN02-008-FE-01 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN02-008-FE-03 | TC-TEN02-008-{J01-J02, E01-E02} | useDeleteFaceData (hook) |
| 3 | ST-TEN02-008-FE-02 | none (behaviour tested by the callers) | ConfirmWithReason (component) |
| 4 | ST-TEN02-008-FE-01 (code part) | the cases are red; make them green | DeleteFaceDataDialog; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN02-008-FE-01 DeleteFaceDataDialog (component)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/employees/components/DeleteFaceDataDialog/DeleteFaceDataDialog.tsx (+ index.ts)` - new |
| Classes and methods | DeleteFaceDataDialog: wraps ConfirmWithReason; texts of the HF page; reason 1-500 |
| What to do | Build the component `DeleteFaceDataDialog` (DeleteFaceDataDialog: wraps ConfirmWithReason; texts of the HF page; reason 1-500) with the HF class names. Every name or text from the server is drawn as plain text, never as markup. Props are typed; no data call inside (the hook does it). Cover the states the HF page shows. |
| Depends on | ST-TEN02-008-FE-02, ST-TEN02-005-FE-04, Reuse ConfirmWithReason (EPIC-SEC-01) |
| Test first | Write all of these first (this card closes the story's tests): TC-TEN02-008-{J01-J02} in `frontend/src/features/employees/components/DeleteFaceDataDialog/DeleteFaceDataDialog.test.tsx` {blue}(Suggested name, beside the file){/blue}; TC-TEN02-008-{E01-E02} in `frontend/tests/e2e/employees/story_008.spec.ts` {blue}(Suggested name){/blue}; TC-TEN02-008-{S01} in `backend/tests/security/test_story_008_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/`; UX: UX-TEN09-04 in `frontend/tests/ux/` {blue}(Suggested){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8, file table row ST-TEN02-008-FE-01 (Slice 8 - Delete face data dialog) |
| OWASP | A04 · AC-SEC-TEN-09-12 · proved by the security test TC-TEN02-008-S01 of this story (the security pack); A09 · AC-SEC-TEN-09-12 · proved by the security test TC-TEN02-008-S01 of this story (the security pack) |
| HF reference | `HF-TEN-09-employee-list.html`, screen TEN-09; block: part of the screen state(s) of this story; UX test ids: UX-TEN09-04 |
| Prevention checks | Credential question: the dialog holds no code, password or e-mail address, so no `method=post` form; the reply is read through the service only |
| Done when | every test case of section 2 passes (5 cases); the security cases run in the security suite and save under `test-results/security/`; the security test `S01` of `AC-SEC-TEN-09-12` passes, and `@owasp A04 AC-SEC-TEN-09-12`, `@owasp A09 AC-SEC-TEN-09-12` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the UX test of its states passes (UX-TEN09-04) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-008-FE-02 ConfirmWithReason (component)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/components/console/ConfirmWithReason/ConfirmWithReason.tsx (+ index.ts)` - Reuse (ConfirmWithReason, EPIC-SEC-01, DR-06) (per DR-06; LLD says reuse; stand-in = same path and name, created here if absent) |
| Classes and methods | ConfirmWithReason: required reason, disabled while sending |
| What to do | Do not rebuild `ConfirmWithReason`. Import it from the path in Files and call it. If it does not exist yet, create it at the same path with the same name (stand-in rule of the LLD) and say so in the commit. |
| Depends on | ST-TEN02-005-FE-04, Reuse ConfirmWithReason (EPIC-SEC-01), ST-TEN02-008-FE-01 (the tests of the story, written first) |
| Test first | No new test; the behaviour is tested by the cards that call it. Test only that the import resolves. |
| Pseudo-code | Not yet written (pass 2). Method steps: none here; the class is owned by another epic (see its LLD). This card's LLD row: 6.8 file table row ST-TEN02-008-FE-02 |
| HF reference | `HF-TEN-09-employee-list.html`, screen TEN-09; block: part of the screen state(s) of this story; UX test ids: UX-TEN09-04 |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the class is found at the path in Files, no copy of it exists in this epic, and the cards that call it pass their tests; the UX test of its states passes (UX-TEN09-04) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-008-FE-03 useDeleteFaceData (hook)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/employees/hooks/useDeleteFaceData.ts` - new |
| Classes and methods | useDeleteFaceData: sends reason, shows result, refreshes the list |
| What to do | Create the hook `useDeleteFaceData` (useDeleteFaceData: sends reason, shows result, refreshes the list) with TanStack Query. It calls the service file only, keeps the server reply as the source of truth, and passes the error class to the component. |
| Depends on | ST-TEN02-005-FE-12, ST-TEN02-008-FE-01 (the tests of the story, written first) |
| Test first | TC-TEN02-008-{J01-J02, E01-E02} in `frontend/src/features/employees/hooks/useDeleteFaceData.test.ts` {blue}(Suggested name, beside the file){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8, file table row ST-TEN02-008-FE-03 (Slice 8 - Delete face data dialog) |
| HF reference | Nothing is drawn by this file; its states are proved by the UX tests of the components that use it: UX-TEN09-04 (`HF-TEN-09-employee-list.html`) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN02-008-FE-01 | TEN02-008-A1, TEN02-008-A2, TEN02-008-A3 | TC-TEN02-008-{J01-J02, E01-E02, S01} | `frontend/src/features/employees/components/DeleteFaceDataDialog/DeleteFaceDataDialog.tsx` | 6.8 Slice 8 - Delete face data dialog |
| ST-TEN02-008-FE-02 | supports the story | none of its own | `frontend/src/components/console/ConfirmWithReason/ConfirmWithReason.tsx` | 6.8 Slice 8 - Delete face data dialog |
| ST-TEN02-008-FE-03 | TEN02-008-A1, TEN02-008-A2 | TC-TEN02-008-{J01-J02, E01-E02} | `frontend/src/features/employees/hooks/useDeleteFaceData.ts` | 6.8 Slice 8 - Delete face data dialog |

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
| 1 | ST-TEN02-008-FE-02: LLD says reuse; stand-in = same path and name, created here if absent; the register value (DR-06) is written in the card | {blue}Follow the register; LLD v0.2 folds it in{/blue} | Register applies |
| 2 | The LLD security table (7a) names no card of this story for: AC-SEC-TEN-09-12 (on ST-TEN02-008-FE-01). The OWASP row is put on the card where the LLD steps table names the control (or on the card that closes the tests) | {blue}Confirm the card, or move the row in LLD v0.2{/blue} | Open |
| 3 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 4 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
