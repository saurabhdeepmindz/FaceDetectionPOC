# Sub-tasks US-TEN02-009 Viewer reads the employee list without any change action

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN02-009** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN02-009 - Viewer reads the employee list without any change action (FE) |
| Epic | EPIC-TEN-02 Employee list (screen TEN-09) |
| Built from | LLD EPIC-TEN-02 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN02-01 |
| High-fidelity page | `HF-TEN-09-employee-list.html` states: main (Viewer: 'Read only' badge and banner) |
| Sub-tasks | 2 (closing the tests: ST-TEN02-009-FE-02) |
| Test cases | 3 named in section 2 (1 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN02-009-<letter><nn>`. Letters for this FE story: J (unit, Vitest) and E (end to end, Playwright); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| TEN02-009-A1 | AC-TEN-09-14 | Given a user with the Viewer role, when they open Employee List, then they can read, search and filter, they see the banner 'You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9).', and Add employees, Edit, Deactivate/Reactivate and Delete face data are not offered. | TC-TEN02-009-J01, TC-TEN02-009-E01 | ST-TEN02-009-FE-02 |
| TEN02-009-A2 | AC-SEC-TEN-09-02 | Given a Viewer (20002), when a change is tried directly on the API (the buttons are hidden), then the screen shows the server's refusal and nothing changes on the page. | TC-TEN02-009-S01 | ST-TEN02-009-FE-02 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN02-009-FE-02) carries all of them.

## 3. What must exist first

Cards of other stories of this epic that this story's cards call (build them first, or use the stand-in).

| Sub-task | What | Why this story needs it |
|---|---|---|
| ST-TEN02-005-FE-04 | `ROUTES` (types) | used by ST-TEN02-009-FE-01, ST-TEN02-009-FE-02 |
| ST-TEN02-005-FE-11 | `useEmployees` (hook) | used by ST-TEN02-009-FE-02 |
| ST-TEN02-005-FE-06 | `EmployeeListPage` (page component) | used by ST-TEN02-009-FE-02 |
| ST-TEN02-001-BE-05 | `RolePermissionPolicy` (policy) | used by ST-TEN02-009-FE-02 |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN02-009-FE-02 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN02-009-FE-01 | none (behaviour tested by the callers) | ViewerNote (component) |
| 3 | ST-TEN02-009-FE-02 (code part) | the cases are red; make them green | EmployeeListPage; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN02-009-FE-01 ViewerNote (component)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/components/console/ViewerNote/ViewerNote.tsx (+ index.ts)` - Reuse (ViewerNote, built by EPIC-TEN-01, DR-06) (per DR-06; LLD says new (shared; named ViewerNote in EPIC-TEN-01); HF banner says a Viewer can export) |
| Classes and methods | ViewerNote: 'Read only' badge and banner text (T-D9) |
| What to do | Register (DR-06, DR-20): DR-06: EPIC-TEN-01 builds ViewerNote. DR-20 v0.2: a Viewer may export, so the banner keeps 'and export it' (open point D-04: decided 5 Dec 2026). Pass the page text as a prop.<br>Do not rebuild `ViewerNote`. Import it from the path in Files and call it. If it does not exist yet, create it at the same path with the same name (stand-in rule of the LLD) and say so in the commit. |
| Depends on | ST-TEN02-005-FE-04, ST-TEN02-009-FE-02 (the tests of the story, written first) |
| Test first | No new test; the behaviour is tested by the cards that call it. Test only that the import resolves. |
| Pseudo-code | Not yet written (pass 2). Method steps: none here; the class is owned by another epic (see its LLD). This card's LLD row: 6.9 file table row ST-TEN02-009-FE-01 |
| HF reference | `HF-TEN-09-employee-list.html`, screen TEN-09; block: part of the screen state(s) of this story; UX test ids: UX-TEN09-06 |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the class is found at the path in Files, no copy of it exists in this epic, and the cards that call it pass their tests; the UX test of its states passes (UX-TEN09-06) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-009-FE-02 EmployeeListPage (page component)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/employees/components/EmployeeListPage/EmployeeListPage.tsx` - extend (same file as ST-TEN02-005-FE-06) |
| Classes and methods | EmployeeListPage: reads the role from useCurrentRole (features/auth, EPIC-LGN-01; stand-in fixture) and hides Add employees and row actions |
| What to do | Build `EmployeeListPage` (EmployeeListPage: reads the role from useCurrentRole (features/auth, EPIC-LGN-01; stand-in fixture) and hides Add employees and row actions). It chooses what to draw from the reply (main, table view, no data, suspended, error) and wires the hooks and child components.<br>Steps (from the LLD steps table):<br>1. On open ask C-TEN02-01 with no search, All groups, All states; keep search and filters in page state only (not in the address, because the address would show names) [A02: no personal data in the URL]<br>2. 401: go to sign-in and draw no employee data; 403: show the no-access message; 5xx or network: message and Retry [A07: AC-SEC-TEN-09-03] |
| Depends on | ST-TEN02-005-FE-11, ST-TEN02-005-FE-06, ST-TEN02-001-BE-05, ST-TEN02-005-FE-04, ST-TEN02-009-FE-01 |
| Test first | Write all of these first (this card closes the story's tests): TC-TEN02-009-{J01} in `frontend/src/features/employees/components/EmployeeListPage/EmployeeListPage.test.tsx` {blue}(Suggested name, beside the file){/blue}; TC-TEN02-009-{E01} in `frontend/tests/e2e/employees/story_009.spec.ts` {blue}(Suggested name){/blue}; TC-TEN02-009-{S01} in `backend/tests/security/test_story_009_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/`; UX: UX-TEN09-06 in `frontend/tests/ux/` {blue}(Suggested){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 steps table "Steps: useEmployees and EmployeeListPage" (slice 6.9 Slice 9 - Viewer state) |
| OWASP | A01 · AC-SEC-TEN-09-02 · proved by the security test TC-TEN02-009-S01 of this story (the security pack) |
| HF reference | `HF-TEN-09-employee-list.html`, screen TEN-09; UX test ids: UX-TEN09-06 |
| Prevention checks | Late call: a reply that arrives after sign-out or a 401 draws no data and is ignored (supporting test) |
| Done when | every test case of section 2 passes (3 cases); the security cases run in the security suite and save under `test-results/security/`; the security test `S01` of `AC-SEC-TEN-09-02` passes, and `@owasp A01 AC-SEC-TEN-09-02` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the UX test of its states passes (UX-TEN09-06) or an accepted difference is recorded; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN02-009-FE-01 | supports the story | none of its own | `frontend/src/components/console/ViewerNote/ViewerNote.tsx` | 6.9 Slice 9 - Viewer state |
| ST-TEN02-009-FE-02 | TEN02-009-A1, TEN02-009-A2 | TC-TEN02-009-{J01, E01, S01} | `frontend/src/features/employees/components/EmployeeListPage/EmployeeListPage.tsx` | 6.9 Slice 9 - Viewer state |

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
| 1 | ST-TEN02-009-FE-01: LLD says new (shared; named ViewerNote in EPIC-TEN-01); HF banner says a Viewer can export; the register value (DR-06, DR-20) is written in the card | {blue}Follow the register; LLD v0.2 folds it in{/blue} | Register applies |
| 2 | Decided 5 Dec 2026: Viewer may export (DR-20 v0.2); story and HF text stand. | {blue}No change to the cards.{/blue} | Decided |
| 3 | The LLD security table (7a) names no card of this story for: AC-SEC-TEN-09-02 (on ST-TEN02-009-FE-02). The OWASP row is put on the card where the LLD steps table names the control (or on the card that closes the tests) | {blue}Confirm the card, or move the row in LLD v0.2{/blue} | Open |
| 4 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 5 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
