# Sub-tasks US-TEN02-003 Tenant Admin deactivates or reactivates an employee (server)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN02-003** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN02-003 - Tenant Admin deactivates or reactivates an employee (server) (BE) |
| Epic | EPIC-TEN-02 Employee list (screen TEN-09) |
| Built from | LLD EPIC-TEN-02 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN02-03 |
| High-fidelity page | not a screen story |
| Sub-tasks | 4 (closing the tests: ST-TEN02-003-BE-04) |
| Test cases | 8 named in section 2 (4 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN02-003-<letter><nn>`. Letters for this BE story: J (unit, pytest) and P (API, pytest); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| {blue}TEN02-003-A1{/blue} | AC-TEN-09-08 | {blue}Given an active employee, when the Tenant Admin sends Deactivate, then the state becomes Deactivated, the face data and records are kept, and the change is recorded in the audit log. The state change and the audit entry are written together or not at all.{/blue} | TC-TEN02-003-J01, TC-TEN02-003-P01 | ST-TEN02-003-BE-02, ST-TEN02-003-BE-03, ST-TEN02-003-BE-04 |
| {blue}TEN02-003-A2{/blue} | AC-TEN-09-09 | {blue}Given a deactivated employee, when the Tenant Admin sends Reactivate, then the state becomes Active and the employee can be recognised again.{/blue} | TC-TEN02-003-J02, TC-TEN02-003-P02 | ST-TEN02-003-BE-02, ST-TEN02-003-BE-03, ST-TEN02-003-BE-04 |
| TEN02-003-A3 | AC-SEC-TEN-09-01 | Given a signed-in user of tenant A, when they change an employee ID in a deactivate or reactivate call to one that belongs to tenant B, then nothing of tenant B is changed and the answer is the standard refusal. | TC-TEN02-003-S01 | ST-TEN02-003-BE-02 |
| TEN02-003-A4 | AC-SEC-TEN-09-02 | Given a Viewer (20002), when they call deactivate or reactivate directly on the API, then the server refuses with the standard error, nothing changes and a security-log entry is written. | TC-TEN02-003-S02 | ST-TEN02-003-BE-01 |
| TEN02-003-A5 | AC-SEC-TEN-09-09 | Given Deactivate sent twice, or Reactivate on an employee that is already active, when the repeat arrives, then it has no second effect or is refused, and the state is not changed wrongly. | TC-TEN02-003-S03 | ST-TEN02-003-BE-02 |
| TEN02-003-A6 | AC-SEC-TEN-09-11 | Given a deactivation or reactivation, when it happens (also when refused), then an entry with who, what, when and result is written to the audit log, without the face data. | TC-TEN02-003-S04 | ST-TEN02-003-BE-02 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN02-003-BE-04) carries all of them.

## 3. What must exist first

Cards of other stories of this epic that this story's cards call (build them first, or use the stand-in).

| Sub-task | What | Why this story needs it |
|---|---|---|
| ST-TEN02-001-BE-05 | `RolePermissionPolicy` (policy) | used by ST-TEN02-003-BE-01, ST-TEN02-003-BE-02 |
| ST-TEN02-001-BE-01 | `EmployeeUpdateService` (public door) | used by ST-TEN02-003-BE-02 |
| ST-TEN02-001-BE-15 | `DatabaseEmployeeRepository` (repository (database)) | used by ST-TEN02-003-BE-02 |
| ST-TEN02-001-BE-14 | `EmployeeRepository` (repository contract) | used by ST-TEN02-003-BE-02, ST-TEN02-003-BE-03 |

Platform classes used, not rebuilt: Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01).

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN02-003-BE-04 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN02-003-BE-03 | TC-TEN02-003-{J01-J02} | DatabaseEmployeeRepository (repository (database)) |
| 3 | ST-TEN02-003-BE-01 | TC-TEN02-003-{P01-P02, S02} | EmployeeStateRequest (schema) |
| 4 | ST-TEN02-003-BE-02 | TC-TEN02-003-{J01-J02, S01-S04} | EmployeeStateService (service) |
| 5 | ST-TEN02-003-BE-04 (code part) | the cases are red; make them green | EmployeeStateServiceTests; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN02-003-BE-01 EmployeeStateRequest (schema)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/employees/employee_state_schema.py` - new |
| Classes and methods | EmployeeStateRequest: state (active or deactivated), forbid unknown fields |
| What to do | Create the request or reply class(es) `EmployeeStateRequest` (EmployeeStateRequest: state (active or deactivated), forbid unknown fields). Unknown fields are refused. A wrong value is refused with VALIDATION_FAILED naming the field. Reply classes carry only the fields listed in the LLD; no face image, template or vector.<br>Steps (from the LLD steps table):<br>1. Guard as in 6.2 step 1; validate state is exactly `active` or `deactivated` [A01, A03: AC-SEC-TEN-09-02] |
| Depends on | ST-TEN02-001-BE-05, Reuse RolePermissionPolicy (EPIC-SEC-01), ST-TEN02-003-BE-04 (the tests of the story, written first) |
| Test first | TC-TEN02-003-{P01-P02} in `backend/tests/api/test_employee_state.py` {blue}(Suggested name){/blue}; TC-TEN02-003-{S02} in `backend/tests/security/test_employee_state_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table "Steps: EmployeeStateService.set_state" (slice 6.3 Slice 3 - Deactivate and reactivate) |
| OWASP | A01 · AC-SEC-TEN-09-02 · Guard as in 6.2 step 1; validate state is exactly `active` or `deactivated` |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the security test `S02` of `AC-SEC-TEN-09-02` passes, and `@owasp A01 AC-SEC-TEN-09-02` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-003-BE-02 EmployeeStateService (service)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/employees/services/employee_state_service.py` - new |
| Classes and methods | EmployeeStateService: set_state (same state returns the row, no second audit entry) |
| What to do | Create `EmployeeStateService` (EmployeeStateService: set_state (same state returns the row, no second audit entry)). Follow the steps below in order. Keep the file under 250 lines and every method under 30 lines.<br>Steps (from the LLD steps table):<br>1. Guard as in 6.2 step 1; validate state is exactly `active` or `deactivated` [A01, A03: AC-SEC-TEN-09-02]<br>2. Read the employee inside the tenant scope [A01: AC-SEC-TEN-09-01]<br>3. If the wanted state equals the current state: return the current row, write nothing [A04: AC-SEC-TEN-09-09 (no second effect)]<br>4. Unit of work: set the status, write the audit entry (deactivated or reactivated), commit [A09: AC-SEC-TEN-09-11. Face data and records are never touched]<br>5. Reply with employee_id and state |
| Depends on | ST-TEN02-001-BE-05, ST-TEN02-001-BE-01, ST-TEN02-001-BE-15, ST-TEN02-001-BE-14, Reuse RolePermissionPolicy (EPIC-SEC-01), Reuse AuditService (EPIC-SEC-01), ST-TEN02-003-BE-04 (the tests of the story, written first) |
| Test first | TC-TEN02-003-{J01-J02} in `backend/libs/employees/services/test_employee_state_service.py` (LLD); TC-TEN02-003-{S01-S04} in `backend/tests/security/test_employee_state_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table "Steps: EmployeeStateService.set_state" (slice 6.3 Slice 3 - Deactivate and reactivate) |
| OWASP | A04 · AC-SEC-TEN-09-09 · Deactivate twice or Reactivate on an active employee has no second effect; A01 · AC-SEC-TEN-09-01 · Read the employee inside the tenant scope; A09 · AC-SEC-TEN-09-11 · Unit of work: set the status, write the audit entry (deactivated or reactivated), commit |
| Prevention checks | Rollback test: the audit write fails and the earlier write is undone (named in the LLD test file; forced audit failure) |
| Done when | the tests named in Test first pass; the security test `S01` of `AC-SEC-TEN-09-01`, `S03` of `AC-SEC-TEN-09-09`, `S04` of `AC-SEC-TEN-09-11` passes, and `@owasp A01 AC-SEC-TEN-09-01`, `@owasp A04 AC-SEC-TEN-09-09`, `@owasp A09 AC-SEC-TEN-09-11` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-003-BE-03 DatabaseEmployeeRepository (repository (database))

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/repositories/employee/database.py` - extend (same file as ST-TEN02-001-BE-15) |
| Classes and methods | DatabaseEmployeeRepository: set_state |
| What to do | Implement the methods of `DatabaseEmployeeRepository` (DatabaseEmployeeRepository: set_state). Use bound parameters only. The tenant comes from TenantScopeService, never from the caller; every query filters by tenant, with row-level security as the second layer. One fixed query per allowed value, never built from text.<br>Steps (from the LLD steps table):<br>1. Unit of work: set the status, write the audit entry (deactivated or reactivated), commit [A09: AC-SEC-TEN-09-11. Face data and records are never touched] |
| Depends on | ST-TEN02-001-BE-14, Reuse AuditService (EPIC-SEC-01), ST-TEN02-003-BE-04 (the tests of the story, written first) |
| Test first | TC-TEN02-003-{J01-J02} in `backend/libs/employees/services/test_employee_state_service.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table "Steps: EmployeeStateService.set_state" (slice 6.3 Slice 3 - Deactivate and reactivate) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-003-BE-04 test_employee_state_service.py (tests)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/services/test_employee_state_service.py` - new |
| Classes and methods | EmployeeStateServiceTests (J) |
| What to do | Write the test file with the test methods listed (EmployeeStateServiceTests (J)). Use a fixed clock and test tenants A and B. All cases start red and become green as the code cards are built. |
| Depends on | ST-TEN02-003-BE-01, ST-TEN02-003-BE-02, ST-TEN02-003-BE-03 |
| Test first | Write all of these first (this card closes the story's tests): the test file of this card, `backend/libs/employees/services/test_employee_state_service.py`: EmployeeStateServiceTests (J); TC-TEN02-003-{J01-J02} in `backend/libs/employees/services/test_employee_state_service.py` (LLD); TC-TEN02-003-{P01-P02} in `backend/tests/api/test_employee_state.py` {blue}(Suggested name){/blue}; TC-TEN02-003-{S01-S04} in `backend/tests/security/test_employee_state_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3, file table row ST-TEN02-003-BE-04 (Slice 3 - Deactivate and reactivate) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | every test case of section 2 passes (8 cases); the security cases run in the security suite and save under `test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN02-003-BE-01 | TEN02-003-A4 | TC-TEN02-003-{S02} | `backend/apps/admin_api/schemas/employees/employee_state_schema.py` | 6.3 Slice 3 - Deactivate and reactivate |
| ST-TEN02-003-BE-02 | TEN02-003-A1, TEN02-003-A2, TEN02-003-A3, TEN02-003-A5, TEN02-003-A6 | TC-TEN02-003-{J01-J02, P01-P02, S01-S04} | `backend/libs/employees/services/employee_state_service.py` | 6.3 Slice 3 - Deactivate and reactivate |
| ST-TEN02-003-BE-03 | TEN02-003-A1, TEN02-003-A2 | TC-TEN02-003-{J01-J02, P01-P02} | `backend/libs/employees/repositories/employee/database.py` | 6.3 Slice 3 - Deactivate and reactivate |
| ST-TEN02-003-BE-04 | TEN02-003-A1, TEN02-003-A2 | TC-TEN02-003-{J01-J02, P01-P02} | `backend/libs/employees/services/test_employee_state_service.py` | 6.3 Slice 3 - Deactivate and reactivate |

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
| 1 | The LLD security table (7a) names no card of this story for: AC-SEC-TEN-09-01 (on ST-TEN02-003-BE-02); AC-SEC-TEN-09-02 (on ST-TEN02-003-BE-01); AC-SEC-TEN-09-11 (on ST-TEN02-003-BE-02). The OWASP row is put on the card where the LLD steps table names the control (or on the card that closes the tests) | {blue}Confirm the card, or move the row in LLD v0.2{/blue} | Open |
| 2 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 3 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
