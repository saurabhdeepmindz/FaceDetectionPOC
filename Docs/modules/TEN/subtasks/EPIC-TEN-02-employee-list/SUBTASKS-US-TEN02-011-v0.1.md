# Sub-tasks US-TEN02-011 Face-data deletion hand-off with EPIC-API-07 and the audit log

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN02-011** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN02-011 - Face-data deletion hand-off with EPIC-API-07 and the audit log (INT) |
| Epic | EPIC-TEN-02 Employee list (screen TEN-09) |
| Built from | LLD EPIC-TEN-02 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN02-04 |
| High-fidelity page | not a screen story |
| Sub-tasks | 2 (closing the tests: ST-TEN02-011-IN-01) |
| Test cases | 3 named in section 2 (1 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN02-011-<letter><nn>`. Letters for this INT story: P (API, pytest) and E (journey); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| {blue}TEN02-011-A1{/blue} | AC-TEN-09-12 | {blue}Given the delete call of this epic, when it runs end to end, then the deletion of FR-027 is started for this tenant only, the employee can no longer be recognised and earlier check records show the ID only.{/blue} | TC-TEN02-011-P01, TC-TEN02-011-E01 | ST-TEN02-011-IN-01 |
| TEN02-011-A2 | AC-SEC-TEN-09-11 | Given a face-data deletion with a reason, when it ends (done or refused), then the audit log shows an entry with who, what, when, result and the reason, without the face data. | TC-TEN02-011-S01 | ST-TEN02-011-IN-01 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN02-011-IN-01) carries all of them.

## 3. What must exist first

Cards of other stories of this epic that this story's cards call (build them first, or use the stand-in).

| Sub-task | What | Why this story needs it |
|---|---|---|
| ST-TEN02-001-BE-01 | `EmployeeUpdateService` (public door) | used by ST-TEN02-011-IN-01 |
| ST-TEN02-001-BE-08 | `employees_router` (router) | used by ST-TEN02-011-IN-01, ST-TEN02-011-IN-02 |
| ST-TEN02-002-BE-02 | `employees_router` (router) | used by ST-TEN02-011-IN-01, ST-TEN02-011-IN-02 |
| ST-TEN02-004-BE-01 | `employees_router` (router) | used by ST-TEN02-011-IN-01, ST-TEN02-011-IN-02 |
| ST-TEN02-001-BE-05 | `RolePermissionPolicy` (policy) | used by ST-TEN02-011-IN-02 |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN02-011-IN-01 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN02-011-IN-02 | TC-TEN02-011-{P01, E01, S01} | seed_test_data (tests) |
| 3 | ST-TEN02-011-IN-01 (code part) | the cases are red; make them green | FaceDeletionHandoffJourney; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN02-011-IN-01 test_employee_face_deletion_handoff.py (tests)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_employee_face_deletion_handoff.py` - new |
| Classes and methods | FaceDeletionHandoffJourney: delete journey with PrivacyDeletionPort, audit entry and recognition afterwards |
| What to do | Write the test file with the test methods listed (FaceDeletionHandoffJourney: delete journey with PrivacyDeletionPort, audit entry and recognition afterwards). Use a fixed clock and test tenants A and B. All cases start red and become green as the code cards are built. |
| Depends on | ST-TEN02-001-BE-01, ST-TEN02-001-BE-08, ST-TEN02-002-BE-02, ST-TEN02-004-BE-01 |
| Test first | Write all of these first (this card closes the story's tests): the test file of this card, `backend/tests/api/test_employee_face_deletion_handoff.py`: FaceDeletionHandoffJourney: delete journey with PrivacyDeletionPort, audit entry and recognition afterwards; TC-TEN02-011-{P01} in `backend/tests/api/test_employee_face_deletion_handoff.py` (LLD); TC-TEN02-011-{E01} in `frontend/tests/e2e/employees/story_011.spec.ts` {blue}(Suggested name){/blue}; TC-TEN02-011-{S01} in `backend/tests/security/test_story_011_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.10, file table row ST-TEN02-011-IN-01 (Slice 10 - Hand-off tests) |
| OWASP | A09 · AC-SEC-TEN-09-11 · proved by the security test TC-TEN02-011-S01 of this story (the security pack) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | every test case of section 2 passes (3 cases); the security cases run in the security suite and save under `test-results/security/`; the security test `S01` of `AC-SEC-TEN-09-11` passes, and `@owasp A09 AC-SEC-TEN-09-11` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-011-IN-02 seed_test_data.py (tests)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/data/seed_test_data.py` - extend (set employees) |
| Classes and methods | seed_test_data: employees with and without face data for tenants A and B |
| What to do | Write the test file with the test methods listed (seed_test_data: employees with and without face data for tenants A and B). Use a fixed clock and test tenants A and B. All cases start red and become green as the code cards are built. |
| Depends on | ST-TEN02-001-BE-05, ST-TEN02-001-BE-08, ST-TEN02-002-BE-02, ST-TEN02-004-BE-01, ST-TEN02-011-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN02-011-{P01, E01} in `frontend/tests/e2e/employees/story_011.spec.ts` {blue}(Suggested name){/blue}; TC-TEN02-011-{S01} in `backend/tests/security/test_story_011_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.10, file table row ST-TEN02-011-IN-02 (Slice 10 - Hand-off tests) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN02-011-IN-01 | TEN02-011-A1, TEN02-011-A2 | TC-TEN02-011-{P01, E01, S01} | `backend/tests/api/test_employee_face_deletion_handoff.py` | 6.10 Slice 10 - Hand-off tests |
| ST-TEN02-011-IN-02 | supports the story | none of its own | `backend/tests/data/seed_test_data.py` | 6.10 Slice 10 - Hand-off tests |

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
| 1 | The LLD security table (7a) names no card of this story for: AC-SEC-TEN-09-11 (on ST-TEN02-011-IN-01). The OWASP row is put on the card where the LLD steps table names the control (or on the card that closes the tests) | {blue}Confirm the card, or move the row in LLD v0.2{/blue} | Open |
| 2 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 3 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
