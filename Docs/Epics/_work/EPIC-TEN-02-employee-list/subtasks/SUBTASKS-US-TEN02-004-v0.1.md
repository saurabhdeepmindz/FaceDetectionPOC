# Sub-tasks US-TEN02-004 Tenant Admin starts the permanent removal of an employee's face data (server entry)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN02-004** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN02-004 - Tenant Admin starts the permanent removal of an employee's face data (server entry) (BE) |
| Epic | EPIC-TEN-02 Employee list (screen TEN-09) |
| Built from | LLD EPIC-TEN-02 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN02-04 |
| High-fidelity page | not a screen story |
| Sub-tasks | 7 (closing the tests: ST-TEN02-004-BE-07) |
| Test cases | 6 named in section 2 (4 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN02-004-<letter><nn>`. Letters for this BE story: J (unit, pytest) and P (API, pytest); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| {blue}TEN02-004-A1{/blue} | AC-TEN-09-12 | {blue}Given a delete request with a reason, when the Tenant Admin confirms, then the deletion of FR-027 is started for this tenant only and the reply states the result; the rules of the deletion belong to EPIC-API-07.{/blue} | TC-TEN02-004-J01, TC-TEN02-004-P01 | ST-TEN02-004-BE-01, ST-TEN02-004-BE-04, ST-TEN02-004-BE-06, ST-TEN02-004-BE-07 |
| TEN02-004-A2 | AC-SEC-TEN-09-01 | Given a signed-in user of tenant A, when they change an employee ID in a delete call to one that belongs to tenant B, then nothing of tenant B is changed and the answer is the standard refusal. | TC-TEN02-004-S01 | ST-TEN02-004-BE-01 |
| TEN02-004-A3 | AC-SEC-TEN-09-02 | Given a Viewer (20002), when they call delete directly on the API, then the server refuses with the standard error, nothing changes and a security-log entry is written. | TC-TEN02-004-S02 | ST-TEN02-004-BE-01 |
| TEN02-004-A4 | AC-SEC-TEN-09-11 | Given a face-data deletion, when it happens (also when refused), then an entry with who, what, when and result is written to the audit log, without the face data. | TC-TEN02-004-S03 | ST-TEN02-004-BE-04 |
| {blue}TEN02-004-A5{/blue} | AC-SEC-TEN-09-12 | {blue}Given the delete dialog, when it is confirmed without a reason, then the server refuses it; with a reason, the reason is stored in the audit entry together with the user and time.{/blue} | TC-TEN02-004-S04 | ST-TEN02-004-BE-02, ST-TEN02-004-BE-04 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN02-004-BE-07) carries all of them.

## 3. What must exist first

Cards of other stories of this epic that this story's cards call (build them first, or use the stand-in).

| Sub-task | What | Why this story needs it |
|---|---|---|
| ST-TEN02-001-BE-05 | `RolePermissionPolicy` (policy) | used by ST-TEN02-004-BE-02, ST-TEN02-004-BE-04 |
| ST-TEN02-001-BE-01 | `EmployeeUpdateService` (public door) | used by ST-TEN02-004-BE-04 |
| ST-TEN02-001-BE-14 | `EmployeeRepository` (repository contract) | used by ST-TEN02-004-BE-04 |

Platform classes used, not rebuilt: Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01); Reuse UnitOfWork (EPIC-SEC-01).

Stand-ins named in the LLD for this story: ST-TEN02-004-BE-06 (new (stand-in; removed when EPIC-API-07 PrivacyService exists)).

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN02-004-BE-07 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN02-004-BE-05 | TC-TEN02-004-{J01} | PrivacyDeletionPort (port) |
| 3 | ST-TEN02-004-BE-02 | TC-TEN02-004-{P01, S04} | EmployeeDeleteRequest (schema) |
| 4 | ST-TEN02-004-BE-03 | TC-TEN02-004-{P01} | EmployeeDeleteResult (schema) |
| 5 | ST-TEN02-004-BE-04 | TC-TEN02-004-{J01, S03-S04} | EmployeeFaceDeletionService (service) |
| 6 | ST-TEN02-004-BE-06 | TC-TEN02-004-{J01} | UnavailablePrivacyDeletionService (service) |
| 7 | ST-TEN02-004-BE-01 | TC-TEN02-004-{P01, S01-S02} | employees_router (router) |
| 8 | ST-TEN02-004-BE-07 (code part) | the cases are red; make them green | EmployeeFaceDeletionServiceTests; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN02-004-BE-01 employees_router (router)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/employees/employees_router.py` - extend |
| Classes and methods | employees_router: delete_employee_face_data (DELETE /admin/v1/employees/{employee_id}, body with reason) |
| What to do | Add the handler(s) `employees_router` (employees_router: delete_employee_face_data (DELETE /admin/v1/employees/{employee_id}, body with reason)). Thin: guard, schema, one service call, presenter. No repository or database import in the router (rule B4). Add the route to the hostile-input sweep and to the company-scope manifest.<br>Steps (from the LLD steps table):<br>1. Guard: role employees.delete (Tenant Admin only), tenant writable; validate employee_id and reason (1 to 500, not only spaces, plain text) [A01, A04: AC-SEC-TEN-09-02, 09-12. No reason: VALIDATION_FAILED, nothing deleted]<br>2. Read the employee inside the tenant scope [A01: AC-SEC-TEN-09-01]<br>3. Open a unit of work; call the deletion of EPIC-API-07 for this tenant and employee [Rules of removal and the deletion record are not repeated here]<br>4. If the outcome is done: write the audit entry with employee id, reason, result (no name, no face data) in the same unit of work; commit [A09, A04: AC-SEC-TEN-09-11, 09-12 (B-08 suggested: id and reason only)]<br>5. If the outcome is failed: roll back, then write a separate audit entry with result failed and the reason; reply result failed [A09: nothing is half-deleted; no entry claims it was done]<br>6. Employee already without face data: reply done with the same deletion record, no second effect [A04]<br>7. Reply employee_id, result, deletion_record_id |
| Depends on | ST-TEN02-004-BE-03, ST-TEN02-004-BE-02, ST-TEN02-004-BE-04, ST-TEN02-004-BE-06, Reuse RolePermissionPolicy (EPIC-SEC-01), Reuse AuditService (EPIC-SEC-01), Reuse UnitOfWork (EPIC-SEC-01), ST-TEN02-004-BE-07 (the tests of the story, written first) |
| Test first | TC-TEN02-004-{P01} in `backend/tests/api/test_employee_delete.py` {blue}(Suggested name){/blue}; TC-TEN02-004-{S01-S02} in `backend/tests/security/test_employee_delete_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table "Steps: EmployeeFaceDeletionService.start_deletion" (slice 6.4 Slice 4 - Start deletion of face data) |
| OWASP | A01 · AC-SEC-TEN-09-02 · A Viewer cannot start a face-data deletion; A01 · AC-SEC-TEN-09-01 · Read the employee inside the tenant scope |
| Prevention checks | Branch table: 400 supporting test (carries US-TEN02-004); 401 supporting test (carries US-TEN02-004); 403 TC-TEN02-004-S02; 404 TC-TEN02-004-S01; 429 supporting test (carries US-TEN02-004); 500 and network: supporting test (standard body, no internal detail).<br>Identifiers in the path: `employee_id` is 1 to 64 of letters, digits, dot, dash, underscore, refused by the shared path pipe before any lookup (test: supporting test, with the hostile-input sweep and the company-scope manifest entry). |
| Done when | the tests named in Test first pass; the security test `S01` of `AC-SEC-TEN-09-01`, `S02` of `AC-SEC-TEN-09-02` passes, and `@owasp A01 AC-SEC-TEN-09-01`, `@owasp A01 AC-SEC-TEN-09-02` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-004-BE-02 EmployeeDeleteRequest (schema)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/employees/employee_delete_schema.py` - new |
| Classes and methods | EmployeeDeleteRequest: require_reason (1 to 500, not only spaces) |
| What to do | Create the request or reply class(es) `EmployeeDeleteRequest` (EmployeeDeleteRequest: require_reason (1 to 500, not only spaces)). Unknown fields are refused. A wrong value is refused with VALIDATION_FAILED naming the field. Reply classes carry only the fields listed in the LLD; no face image, template or vector.<br>Steps (from the LLD steps table):<br>1. Guard: role employees.delete (Tenant Admin only), tenant writable; validate employee_id and reason (1 to 500, not only spaces, plain text) [A01, A04: AC-SEC-TEN-09-02, 09-12. No reason: VALIDATION_FAILED, nothing deleted] |
| Depends on | ST-TEN02-001-BE-05, Reuse RolePermissionPolicy (EPIC-SEC-01), ST-TEN02-004-BE-07 (the tests of the story, written first) |
| Test first | TC-TEN02-004-{P01} in `backend/tests/api/test_employee_delete.py` {blue}(Suggested name){/blue}; TC-TEN02-004-{S04} in `backend/tests/security/test_employee_delete_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table "Steps: EmployeeFaceDeletionService.start_deletion" (slice 6.4 Slice 4 - Start deletion of face data) |
| OWASP | A04 · AC-SEC-TEN-09-12 · Deletion without a reason is refused by the server |
| Prevention checks | Date rule: day and week limits use the shared IST day helper; a test with the clock at 23:00 local time (supporting test) |
| Done when | the tests named in Test first pass; the security test `S04` of `AC-SEC-TEN-09-12` passes, and `@owasp A04 AC-SEC-TEN-09-12` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-004-BE-03 EmployeeDeleteResult (schema)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/employees/employee_delete_result_schema.py` - new |
| Classes and methods | EmployeeDeleteResult: employee_id, result, deletion_record_id |
| What to do | Create the request or reply class(es) `EmployeeDeleteResult` (EmployeeDeleteResult: employee_id, result, deletion_record_id). Unknown fields are refused. A wrong value is refused with VALIDATION_FAILED naming the field. Reply classes carry only the fields listed in the LLD; no face image, template or vector.<br>Steps (from the LLD steps table):<br>1. Reply employee_id, result, deletion_record_id |
| Depends on | ST-TEN02-004-BE-07 (the tests of the story, written first) |
| Test first | TC-TEN02-004-{P01} in `backend/tests/api/test_employee_delete.py` {blue}(Suggested name){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table "Steps: EmployeeFaceDeletionService.start_deletion" (slice 6.4 Slice 4 - Start deletion of face data) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-004-BE-04 EmployeeFaceDeletionService (service)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/employees/services/employee_face_deletion_service.py` - new (per DR-09, DR-18; LLD 3.1 calls AuditService hash-chained) |
| Classes and methods | EmployeeFaceDeletionService: start_deletion, record_outcome |
| What to do | Register (DR-09, DR-18): Audit tamper rule per DR-18 is a row MAC plus a daily sealed digest, not a hash chain; this is a platform matter of EPIC-SEC-01 and changes nothing in this card.<br>Create `EmployeeFaceDeletionService` (EmployeeFaceDeletionService: start_deletion, record_outcome). Follow the steps below in order. Keep the file under 250 lines and every method under 30 lines.<br>Steps (from the LLD steps table):<br>1. Guard: role employees.delete (Tenant Admin only), tenant writable; validate employee_id and reason (1 to 500, not only spaces, plain text) [A01, A04: AC-SEC-TEN-09-02, 09-12. No reason: VALIDATION_FAILED, nothing deleted]<br>2. Read the employee inside the tenant scope [A01: AC-SEC-TEN-09-01]<br>3. Open a unit of work; call the deletion of EPIC-API-07 for this tenant and employee [Rules of removal and the deletion record are not repeated here]<br>4. If the outcome is done: write the audit entry with employee id, reason, result (no name, no face data) in the same unit of work; commit [A09, A04: AC-SEC-TEN-09-11, 09-12 (B-08 suggested: id and reason only)]<br>5. If the outcome is failed: roll back, then write a separate audit entry with result failed and the reason; reply result failed [A09: nothing is half-deleted; no entry claims it was done]<br>6. Employee already without face data: reply done with the same deletion record, no second effect [A04]<br>7. Reply employee_id, result, deletion_record_id |
| Depends on | ST-TEN02-001-BE-01, ST-TEN02-001-BE-05, ST-TEN02-001-BE-14, Reuse RolePermissionPolicy (EPIC-SEC-01), Reuse AuditService (EPIC-SEC-01), Reuse UnitOfWork (EPIC-SEC-01), ST-TEN02-004-BE-07 (the tests of the story, written first) |
| Test first | TC-TEN02-004-{J01} in `backend/libs/employees/services/test_employee_face_deletion_service.py` (LLD); TC-TEN02-004-{S03-S04} in `backend/tests/security/test_employee_delete_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table "Steps: EmployeeFaceDeletionService.start_deletion" (slice 6.4 Slice 4 - Start deletion of face data) |
| OWASP | A09 · AC-SEC-TEN-09-11 · The deletion entry holds employee id, reason, user, time, result and no name; A09 · AC-SEC-TEN-09-12 · The reason is stored in the audit entry with user and time |
| Prevention checks | Rollback test: the audit write fails and the earlier write is undone (named in the LLD test file; forced audit failure) |
| Done when | the tests named in Test first pass; the security test `S03` of `AC-SEC-TEN-09-11`, `S04` of `AC-SEC-TEN-09-12` passes, and `@owasp A09 AC-SEC-TEN-09-11`, `@owasp A09 AC-SEC-TEN-09-12` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-004-BE-05 PrivacyDeletionPort (port)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/ports/privacy_deletion_port.py` - new (per DR-09, DR-17) |
| Classes and methods | PrivacyDeletionPort: delete_face_data(scope, employee_id) returns DeletionOutcome |
| What to do | Register (DR-09, DR-17): DR-09: this epic builds the console delete route first. EPIC-API-07 builds the deletion service (`libs/privacy`) behind this port; its adapter lives in `libs/pipeline` (DR-17).<br>Create the port `PrivacyDeletionPort` as a small abstract interface with the methods listed (PrivacyDeletionPort: delete_face_data(scope, employee_id) returns DeletionOutcome). Business code calls the port only. A stand-in or an adapter fills it (LLD section 8); the stand-in is bound only when stand-ins are allowed.<br>Steps (from the LLD steps table):<br>1. Open a unit of work; call the deletion of EPIC-API-07 for this tenant and employee [Rules of removal and the deletion record are not repeated here]<br>2. Employee already without face data: reply done with the same deletion record, no second effect [A04] |
| Depends on | Reuse UnitOfWork (EPIC-SEC-01), ST-TEN02-004-BE-07 (the tests of the story, written first) |
| Test first | TC-TEN02-004-{J01} in `backend/libs/employees/services/test_employee_face_deletion_service.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table "Steps: EmployeeFaceDeletionService.start_deletion" (slice 6.4 Slice 4 - Start deletion of face data) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-004-BE-06 UnavailablePrivacyDeletionService (service)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/services/unavailable_privacy_deletion_service.py` - new (stand-in; removed when EPIC-API-07 PrivacyService exists) (per DR-09, DR-17; LLD keeps the stand-in in libs/employees/services) |
| Classes and methods | UnavailablePrivacyDeletionService: delete_face_data (always returns failed, reason 'deletion service not available') |
| What to do | Register (DR-09, DR-17): DR-09: EPIC-API-07 ships a stand-in function with a fixed name until its service exists. Keep this class as the test double and bind a stand-in only when `PIPELINE_STAND_INS=true`; the production profile refuses it (DR-17).<br>Create `UnavailablePrivacyDeletionService` (UnavailablePrivacyDeletionService: delete_face_data (always returns failed, reason 'deletion service not available')). Follow the steps below in order. Keep the file under 250 lines and every method under 30 lines. |
| Depends on | ST-TEN02-004-BE-05, ST-TEN02-004-BE-07 (the tests of the story, written first) |
| Test first | TC-TEN02-004-{J01} in `backend/libs/employees/services/test_employee_face_deletion_service.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4, file table row ST-TEN02-004-BE-06 (Slice 4 - Start deletion of face data) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-004-BE-07 test_employee_face_deletion_service.py (tests)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/services/test_employee_face_deletion_service.py` - new |
| Classes and methods | EmployeeFaceDeletionServiceTests (J) |
| What to do | Write the test file with the test methods listed (EmployeeFaceDeletionServiceTests (J)). Use a fixed clock and test tenants A and B. All cases start red and become green as the code cards are built. |
| Depends on | ST-TEN02-004-BE-01, ST-TEN02-004-BE-02, ST-TEN02-004-BE-03, ST-TEN02-004-BE-04, ST-TEN02-004-BE-05, ST-TEN02-004-BE-06 |
| Test first | Write all of these first (this card closes the story's tests): the test file of this card, `backend/libs/employees/services/test_employee_face_deletion_service.py`: EmployeeFaceDeletionServiceTests (J); TC-TEN02-004-{J01} in `backend/libs/employees/services/test_employee_face_deletion_service.py` (LLD); TC-TEN02-004-{P01} in `backend/tests/api/test_employee_delete.py` {blue}(Suggested name){/blue}; TC-TEN02-004-{S01-S04} in `backend/tests/security/test_employee_delete_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4, file table row ST-TEN02-004-BE-07 (Slice 4 - Start deletion of face data) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | every test case of section 2 passes (6 cases); the security cases run in the security suite and save under `test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN02-004-BE-01 | TEN02-004-A1, TEN02-004-A2, TEN02-004-A3 | TC-TEN02-004-{J01, P01, S01-S02} | `backend/apps/admin_api/routers/employees/employees_router.py` | 6.4 Slice 4 - Start deletion of face data |
| ST-TEN02-004-BE-02 | TEN02-004-A5 | TC-TEN02-004-{S04} | `backend/apps/admin_api/schemas/employees/employee_delete_schema.py` | 6.4 Slice 4 - Start deletion of face data |
| ST-TEN02-004-BE-03 | supports the story | none of its own | `backend/apps/admin_api/schemas/employees/employee_delete_result_schema.py` | 6.4 Slice 4 - Start deletion of face data |
| ST-TEN02-004-BE-04 | TEN02-004-A1, TEN02-004-A4, TEN02-004-A5 | TC-TEN02-004-{J01, P01, S03-S04} | `backend/libs/employees/services/employee_face_deletion_service.py` | 6.4 Slice 4 - Start deletion of face data |
| ST-TEN02-004-BE-05 | supports the story | none of its own | `backend/libs/employees/ports/privacy_deletion_port.py` | 6.4 Slice 4 - Start deletion of face data |
| ST-TEN02-004-BE-06 | TEN02-004-A1 | TC-TEN02-004-{J01, P01} | `backend/libs/employees/services/unavailable_privacy_deletion_service.py` | 6.4 Slice 4 - Start deletion of face data |
| ST-TEN02-004-BE-07 | TEN02-004-A1 | TC-TEN02-004-{J01, P01} | `backend/libs/employees/services/test_employee_face_deletion_service.py` | 6.4 Slice 4 - Start deletion of face data |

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
| 1 | ST-TEN02-004-BE-04: LLD 3.1 calls AuditService hash-chained; the register value (DR-09, DR-18) is written in the card | {blue}Follow the register; LLD v0.2 folds it in{/blue} | Register applies |
| 2 | ST-TEN02-004-BE-06: LLD keeps the stand-in in libs/employees/services; the register value (DR-09, DR-17) is written in the card | {blue}Follow the register; LLD v0.2 folds it in{/blue} | Register applies |
| 3 | DR-09 and DR-17: the adapter for `PrivacyDeletionPort` lives in `libs/pipeline` (EPIC-API-07); LLD keeps the stand-in in `libs/employees/services` | {blue}Keep `UnavailablePrivacyDeletionService` as the test double; the real binding is EPIC-API-07's adapter.{/blue} | Open |
| 4 | The LLD security table (7a) names no card of this story for: AC-SEC-TEN-09-01 (on ST-TEN02-004-BE-01). The OWASP row is put on the card where the LLD steps table names the control (or on the card that closes the tests) | {blue}Confirm the card, or move the row in LLD v0.2{/blue} | Open |
| 5 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 6 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
