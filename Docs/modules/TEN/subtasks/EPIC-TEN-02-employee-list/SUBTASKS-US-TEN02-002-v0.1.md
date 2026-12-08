# Sub-tasks US-TEN02-002 Tenant Admin changes an employee's name, group and custom details (server)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN02-002** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN02-002 - Tenant Admin changes an employee's name, group and custom details (server) (BE) |
| Epic | EPIC-TEN-02 Employee list (screen TEN-09) |
| Built from | LLD EPIC-TEN-02 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN02-02 |
| High-fidelity page | not a screen story |
| Sub-tasks | 11 (closing the tests: ST-TEN02-002-BE-11) |
| Test cases | 12 named in section 2 (6 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN02-002-<letter><nn>`. Letters for this BE story: J (unit, pytest) and P (API, pytest); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| {blue}TEN02-002-A1{/blue} | AC-TEN-09-06 | {blue}Given valid values, when the Tenant Admin saves, then the employee's name, group and custom details are updated, the list returns them, and the change is recorded in the audit log. The employee row and the audit entry are written together; if one cannot be written, neither is.{/blue} | TC-TEN02-002-J01, TC-TEN02-002-P01 | ST-TEN02-002-BE-02, ST-TEN02-002-BE-04, ST-TEN02-002-BE-05, ST-TEN02-002-BE-06, ST-TEN02-002-BE-11 |
| {blue}TEN02-002-A2{/blue} | AC-TEN-09-07 | {blue}Given the group choice, when the edit names a group, then only a group of the tenant is accepted, and the employee keeps the employee ID.{/blue} | TC-TEN02-002-J02, TC-TEN02-002-P02 | ST-TEN02-002-BE-02, ST-TEN02-002-BE-04, ST-TEN02-002-BE-05, ST-TEN02-002-BE-06, ST-TEN02-002-BE-11 |
| TEN02-002-A3 | AC-TEN-09-04 | Given any edit reply, when it is shown, then it never contains a face template, a face image or a face vector. | TC-TEN02-002-J03, TC-TEN02-002-P03 | ST-TEN02-002-BE-02, ST-TEN02-002-BE-04, ST-TEN02-002-BE-05, ST-TEN02-002-BE-06, ST-TEN02-002-BE-11 |
| TEN02-002-A4 | AC-SEC-TEN-09-01 | Given a signed-in user of tenant A, when they change an employee ID or group in an edit call to one that belongs to tenant B, then nothing of tenant B is changed and the answer is the standard refusal. | TC-TEN02-002-S01 | ST-TEN02-002-BE-06 |
| TEN02-002-A5 | AC-SEC-TEN-09-02 | Given a Viewer (20002), when they call edit directly on the API (the buttons are hidden), then the server refuses with the standard error, nothing changes and a security-log entry is written. | TC-TEN02-002-S02 | ST-TEN02-002-BE-02 |
| TEN02-002-A6 | AC-SEC-TEN-09-04 | Given any reply of the edit call, or a log line written for it, when it is inspected, then it holds no face template, image or vector, and names and IDs are masked in logs. | TC-TEN02-002-S03 | ST-TEN02-002-BE-02 |
| TEN02-002-A7 | AC-SEC-TEN-09-07 | Given a name, group or custom-detail value with the wrong type, too long, or holding markup or script, when it is saved, then the server refuses the wrong values naming the field, saves nothing, and markup that is stored is later shown as plain text. | TC-TEN02-002-S04 | ST-TEN02-002-BE-03 |
| TEN02-002-A8 | AC-SEC-TEN-09-08 | Given an edit that names a group of another tenant or a group that does not exist, when it is sent, then it is refused and the employee keeps the earlier group. | TC-TEN02-002-S05 | ST-TEN02-002-BE-05 |
| TEN02-002-A9 | AC-SEC-TEN-09-11 | Given an edit, when it happens (also when refused), then an entry with who, what, when and result is written to the audit log, without the face data. | TC-TEN02-002-S06 | ST-TEN02-002-BE-05 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN02-002-BE-11) carries all of them.

## 3. What must exist first

Cards of other stories of this epic that this story's cards call (build them first, or use the stand-in).

| Sub-task | What | Why this story needs it |
|---|---|---|
| ST-TEN02-001-BE-05 | `RolePermissionPolicy` (policy) | used by ST-TEN02-002-BE-01, ST-TEN02-002-BE-05 |
| ST-TEN02-001-BE-01 | `EmployeeUpdateService` (public door) | used by ST-TEN02-002-BE-05 |
| ST-TEN02-001-BE-15 | `DatabaseEmployeeRepository` (repository (database)) | used by ST-TEN02-002-BE-05 |
| ST-TEN02-001-BE-14 | `EmployeeRepository` (repository contract) | used by ST-TEN02-002-BE-05, ST-TEN02-002-BE-06 |

Platform classes used, not rebuilt: Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01); Reuse UnitOfWork (EPIC-SEC-01); Reuse TenantScopeService (EPIC-SEC-01).

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN02-002-BE-11 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN02-002-BE-01 | TC-TEN02-002-{P01-P03} | Alembic (migration) |
| 3 | ST-TEN02-002-BE-07 | TC-TEN02-002-{J01-J03} | EmployeeVersionConflictException (exception) |
| 4 | ST-TEN02-002-BE-08 | TC-TEN02-002-{J01-J03} | GroupNotUsableException (exception) |
| 5 | ST-TEN02-002-BE-09 | TC-TEN02-002-{J01-J03} | EmployeeAuditAction (enum) |
| 6 | ST-TEN02-002-BE-06 | TC-TEN02-002-{J01-J03, S01} | DatabaseEmployeeRepository (repository (database)) |
| 7 | ST-TEN02-002-BE-03 | TC-TEN02-002-{P01-P03, S04} | EmployeeUpdateRequest (schema) |
| 8 | ST-TEN02-002-BE-04 | TC-TEN02-002-{J01-J03} | EmployeePatchService (service) |
| 9 | ST-TEN02-002-BE-05 | TC-TEN02-002-{J01-J03, S05-S06} | EmployeeUpdateService (service) |
| 10 | ST-TEN02-002-BE-10 | TC-TEN02-002-{P01-P03} | tenant_writable_dependency (wiring) |
| 11 | ST-TEN02-002-BE-02 | TC-TEN02-002-{P01-P03, S02-S03} | employees_router (router) |
| 12 | ST-TEN02-002-BE-11 (code part) | the cases are red; make them green | EmployeeUpdateServiceTests; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN02-002-BE-01 0014_employee_edit_columns.py (migration)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/migrations/versions/0014_employee_edit_columns.py` - new (per DR-11, DR-12; LLD says 0009_employee_edit_columns.py) |
| Classes and methods | Alembic revision: employees.version integer not null default 1; no other change (custom details sit in metadata) |
| What to do | Register (DR-11, DR-12): Migration number is 0014 employee_edit_columns (TEN-02) per DR-11. It follows 0011 biometrics (EPIC-API-01), which creates the employees table. `employees.version` is listed in DR-12.<br>Create the migration with upgrade and downgrade. Create the table(s) and the state row, the tenant index and row-level security, as in the LLD note. Test: upgrade then downgrade then upgrade again on an empty database. |
| Depends on | ST-TEN02-001-BE-05, ST-TEN02-002-BE-11 (the tests of the story, written first) |
| Test first | TC-TEN02-002-{P01-P03} in `backend/tests/api/test_employee_update.py` {blue}(Suggested name){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0, file table row ST-TEN02-002-BE-01 (Foundation (thin, shared)) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-002-BE-02 employees_router (router)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/employees/employees_router.py` - extend |
| Classes and methods | employees_router: patch_employee (PATCH /admin/v1/employees/{employee_id}; body is an update or a state change) |
| What to do | Add the handler(s) `employees_router` (employees_router: patch_employee (PATCH /admin/v1/employees/{employee_id}; body is an update or a state change)). Thin: guard, schema, one service call, presenter. No repository or database import in the router (rule B4). Add the route to the hostile-input sweep and to the company-scope manifest.<br>Steps (from the LLD steps table):<br>1. Guard: session, role employees.write (Tenant Admin only), tenant writable (not suspended) [A01: AC-SEC-TEN-09-02. Viewer or platform user: standard refusal and security-log entry]<br>2. Validate body: name 1 to 100, group_id required, custom_details 0 to 500, version integer; unknown fields and a body that names another employee id are refused; markup characters are refused [A03: AC-SEC-TEN-09-07]<br>3. Validate employee_id in the path (1 to 64 of letters, digits, dot, dash, underscore) before any lookup [A03]<br>4. Read the employee inside the tenant scope; absent gives NOT_FOUND (also for another tenant: same answer) [A01: AC-SEC-TEN-09-01]<br>5. Check the group: it exists, belongs to the tenant and is active, or it is the group the employee already has [A01, A03: AC-SEC-TEN-09-08. Refused naming group_id; earlier group kept]<br>6. Open a unit of work; UPDATE where id, tenant and version match; no row changed means conflict (a second read tells NOT_FOUND from CONFLICT) [B-07: lost update refused with EmployeeVersionConflictException]<br>7. Write the audit entry (who, what: old and new values, when, result) in the same unit of work [A09: AC-SEC-TEN-09-11. Failure of this write rolls the update back]<br>8. Commit; present the row without any face field [A02: AC-SEC-TEN-09-04]<br>9. On any refusal after step 1, write a refusal audit entry in its own transaction [A09: 'also when refused'] |
| Depends on | ST-TEN02-002-BE-10, ST-TEN02-002-BE-03, ST-TEN02-002-BE-04, ST-TEN02-002-BE-05, Reuse RolePermissionPolicy (EPIC-SEC-01), Reuse AuditService (EPIC-SEC-01), Reuse UnitOfWork (EPIC-SEC-01), ST-TEN02-002-BE-11 (the tests of the story, written first) |
| Test first | TC-TEN02-002-{P01-P03} in `backend/tests/api/test_employee_update.py` {blue}(Suggested name){/blue}; TC-TEN02-002-{S02-S03} in `backend/tests/security/test_employee_update_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table "Steps: EmployeeUpdateService.update_details (about 25 lines; check_group is its " (slice 6.2 Slice 2 - Edit details) |
| OWASP | A01 · AC-SEC-TEN-09-02 · A Viewer cannot edit or change state: the server refuses and writes a security-log entry; A02 · AC-SEC-TEN-09-04 · Commit; present the row without any face field |
| Prevention checks | Branch table: 400 TC-TEN02-002-S04; 401 supporting test (carries US-TEN02-002); 403 TC-TEN02-002-S02; 404 TC-TEN02-002-S01; 429 supporting test (carries US-TEN02-002); 500 and network: supporting test (standard body, no internal detail).<br>Identifiers in the path: `employee_id` is 1 to 64 of letters, digits, dot, dash, underscore, refused by the shared path pipe before any lookup (test: supporting test, with the hostile-input sweep and the company-scope manifest entry). |
| Done when | the tests named in Test first pass; the security test `S02` of `AC-SEC-TEN-09-02`, `S03` of `AC-SEC-TEN-09-04` passes, and `@owasp A01 AC-SEC-TEN-09-02`, `@owasp A02 AC-SEC-TEN-09-04` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-002-BE-03 EmployeeUpdateRequest (schema)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/schemas/employees/employee_update_schema.py` - new |
| Classes and methods | EmployeeUpdateRequest: validate_text (name, custom_details), forbid unknown fields, version |
| What to do | Create the request or reply class(es) `EmployeeUpdateRequest` (EmployeeUpdateRequest: validate_text (name, custom_details), forbid unknown fields, version). Unknown fields are refused. A wrong value is refused with VALIDATION_FAILED naming the field. Reply classes carry only the fields listed in the LLD; no face image, template or vector.<br>Steps (from the LLD steps table):<br>1. Validate body: name 1 to 100, group_id required, custom_details 0 to 500, version integer; unknown fields and a body that names another employee id are refused; markup characters are refused [A03: AC-SEC-TEN-09-07] |
| Depends on | ST-TEN02-002-BE-11 (the tests of the story, written first) |
| Test first | TC-TEN02-002-{P01-P03} in `backend/tests/api/test_employee_update.py` {blue}(Suggested name){/blue}; TC-TEN02-002-{S04} in `backend/tests/security/test_employee_update_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table "Steps: EmployeeUpdateService.update_details (about 25 lines; check_group is its " (slice 6.2 Slice 2 - Edit details) |
| OWASP | A03 · AC-SEC-TEN-09-07 · Name, group and custom details: type, length, no markup; unknown fields refused; refusal names the field; stored text is shown as text |
| Prevention checks | Date rule: day and week limits use the shared IST day helper; a test with the clock at 23:00 local time (supporting test) |
| Done when | the tests named in Test first pass; the security test `S04` of `AC-SEC-TEN-09-07` passes, and `@owasp A03 AC-SEC-TEN-09-07` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-002-BE-04 EmployeePatchService (service)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/services/employee_patch_service.py` - new |
| Classes and methods | EmployeePatchService: apply (chooses update or state change by the body type) |
| What to do | Create `EmployeePatchService` (EmployeePatchService: apply (chooses update or state change by the body type)). Follow the steps below in order. Keep the file under 250 lines and every method under 30 lines.<br>From the LLD: Steps: EmployeePatchService.apply (under 15 lines). The body is parsed as EmployeeUpdateRequest / EmployeeStateRequest; both forbid unknown fields, so a body that holds both is refused. An update goes to EmployeeUpdateService.update_details; a state change goes to EmployeeStateService.set_state. No other logic. |
| Depends on | ST-TEN02-002-BE-07, ST-TEN02-002-BE-08, ST-TEN02-002-BE-11 (the tests of the story, written first) |
| Test first | TC-TEN02-002-{J01-J03} in `backend/libs/employees/services/test_employee_update_service.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (slice text under the file table, Slice 2 - Edit details) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-002-BE-05 EmployeeUpdateService (service)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/employees/services/employee_update_service.py` - new |
| Classes and methods | EmployeeUpdateService: update_details, check_group |
| What to do | Create `EmployeeUpdateService` (EmployeeUpdateService: update_details, check_group). Follow the steps below in order. Keep the file under 250 lines and every method under 30 lines.<br>Steps (from the LLD steps table):<br>1. Guard: session, role employees.write (Tenant Admin only), tenant writable (not suspended) [A01: AC-SEC-TEN-09-02. Viewer or platform user: standard refusal and security-log entry]<br>2. Validate body: name 1 to 100, group_id required, custom_details 0 to 500, version integer; unknown fields and a body that names another employee id are refused; markup characters are refused [A03: AC-SEC-TEN-09-07]<br>3. Validate employee_id in the path (1 to 64 of letters, digits, dot, dash, underscore) before any lookup [A03]<br>4. Read the employee inside the tenant scope; absent gives NOT_FOUND (also for another tenant: same answer) [A01: AC-SEC-TEN-09-01]<br>5. Check the group: it exists, belongs to the tenant and is active, or it is the group the employee already has [A01, A03: AC-SEC-TEN-09-08. Refused naming group_id; earlier group kept]<br>6. Open a unit of work; UPDATE where id, tenant and version match; no row changed means conflict (a second read tells NOT_FOUND from CONFLICT) [B-07: lost update refused with EmployeeVersionConflictException]<br>7. Write the audit entry (who, what: old and new values, when, result) in the same unit of work [A09: AC-SEC-TEN-09-11. Failure of this write rolls the update back]<br>8. Commit; present the row without any face field [A02: AC-SEC-TEN-09-04]<br>9. On any refusal after step 1, write a refusal audit entry in its own transaction [A09: 'also when refused'] |
| Depends on | ST-TEN02-001-BE-01, ST-TEN02-001-BE-05, ST-TEN02-001-BE-15, ST-TEN02-001-BE-14, Reuse RolePermissionPolicy (EPIC-SEC-01), Reuse AuditService (EPIC-SEC-01), Reuse UnitOfWork (EPIC-SEC-01), ST-TEN02-002-BE-11 (the tests of the story, written first) |
| Test first | TC-TEN02-002-{J01-J03} in `backend/libs/employees/services/test_employee_update_service.py` (LLD); TC-TEN02-002-{S05-S06} in `backend/tests/security/test_employee_update_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table "Steps: EmployeeUpdateService.update_details (about 25 lines; check_group is its " (slice 6.2 Slice 2 - Edit details) |
| OWASP | A01 · AC-SEC-TEN-09-08 · An edit naming a group of another tenant or an unknown group is refused; the earlier group is kept; A03 · AC-SEC-TEN-09-08 · A group that does not exist is refused with VALIDATION_FAILED naming group_id; A09 · AC-SEC-TEN-09-11 · Every edit, state change and deletion (also when refused) writes who, what, when, result without face data |
| Prevention checks | Rollback test: the audit write fails and the earlier write is undone (named in the LLD test file; forced audit failure) |
| Done when | the tests named in Test first pass; the security test `S05` of `AC-SEC-TEN-09-08`, `S06` of `AC-SEC-TEN-09-11` passes, and `@owasp A01 AC-SEC-TEN-09-08`, `@owasp A03 AC-SEC-TEN-09-08`, `@owasp A09 AC-SEC-TEN-09-11` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-002-BE-06 DatabaseEmployeeRepository (repository (database))

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/employees/repositories/employee/database.py` - extend (same file as ST-TEN02-001-BE-15) |
| Classes and methods | DatabaseEmployeeRepository: update_details (compare version), get |
| What to do | Implement the methods of `DatabaseEmployeeRepository` (DatabaseEmployeeRepository: update_details (compare version), get). Use bound parameters only. The tenant comes from TenantScopeService, never from the caller; every query filters by tenant, with row-level security as the second layer. One fixed query per allowed value, never built from text.<br>Steps (from the LLD steps table):<br>1. Open a unit of work; UPDATE where id, tenant and version match; no row changed means conflict (a second read tells NOT_FOUND from CONFLICT) [B-07: lost update refused with EmployeeVersionConflictException] |
| Depends on | ST-TEN02-001-BE-14, Reuse TenantScopeService (EPIC-SEC-01), Reuse UnitOfWork (EPIC-SEC-01), ST-TEN02-002-BE-11 (the tests of the story, written first) |
| Test first | TC-TEN02-002-{J01-J03} in `backend/libs/employees/services/test_employee_update_service.py` (LLD); TC-TEN02-002-{S01} in `backend/tests/security/test_employee_update_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table "Steps: EmployeeUpdateService.update_details (about 25 lines; check_group is its " (slice 6.2 Slice 2 - Edit details) |
| OWASP | A01 · AC-SEC-TEN-09-01 · Same refusal for an update by an id of another tenant (same answer as 'not found') |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the security test `S01` of `AC-SEC-TEN-09-01` passes, and `@owasp A01 AC-SEC-TEN-09-01` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-002-BE-07 EmployeeVersionConflictException (exception)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/errors/employee_version_conflict_exception.py` - new |
| Classes and methods | EmployeeVersionConflictException (CONFLICT, 409) |
| What to do | Create the exception `EmployeeVersionConflictException`. It extends the platform base exception, so the standard error body is built by the platform (EPIC-SEC-01, DR-10). Message names the field or the rule, never internal detail. |
| Depends on | ST-TEN02-002-BE-11 (the tests of the story, written first) |
| Test first | TC-TEN02-002-{J01-J03} in `backend/libs/employees/services/test_employee_update_service.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2, file table row ST-TEN02-002-BE-07 (Slice 2 - Edit details) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-002-BE-08 GroupNotUsableException (exception)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/errors/group_not_usable_exception.py` - new |
| Classes and methods | GroupNotUsableException (VALIDATION_FAILED naming group_id) |
| What to do | Create the exception `GroupNotUsableException`. It extends the platform base exception, so the standard error body is built by the platform (EPIC-SEC-01, DR-10). Message names the field or the rule, never internal detail. |
| Depends on | ST-TEN02-002-BE-11 (the tests of the story, written first) |
| Test first | TC-TEN02-002-{J01-J03} in `backend/libs/employees/services/test_employee_update_service.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2, file table row ST-TEN02-002-BE-08 (Slice 2 - Edit details) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-002-BE-09 EmployeeAuditAction (enum)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/enums/employee_audit_action_enum.py` - new |
| Classes and methods | EmployeeAuditAction: updated, deactivated, reactivated, face_data_deletion, refused (action codes read by EPIC-TEN-07) |
| What to do | Create the enum `EmployeeAuditAction`. It holds only the fixed names listed in the LLD (EmployeeAuditAction: updated, deactivated, reactivated, face_data_deletion, refused (action codes read by EPIC-TEN-07)). No value is ever put into a query as text.<br>Steps (from the LLD steps table):<br>1. On any refusal after step 1, write a refusal audit entry in its own transaction [A09: 'also when refused']<br>2. If the outcome is done: write the audit entry with employee id, reason, result (no name, no face data) in the same unit of work; commit [A09, A04: AC-SEC-TEN-09-11, 09-12 (B-08 suggested: id and reason only)] |
| Depends on | Reuse AuditService (EPIC-SEC-01), ST-TEN02-002-BE-11 (the tests of the story, written first) |
| Test first | TC-TEN02-002-{J01-J03} in `backend/libs/employees/services/test_employee_update_service.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table "Steps: EmployeeUpdateService.update_details (about 25 lines; check_group is its "; 6.4 steps table "Steps: EmployeeFaceDeletionService.start_deletion" (slice 6.2 Slice 2 - Edit details) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-002-BE-10 tenant_writable_dependency (wiring)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/dependencies/tenant_writable_dependency.py` - new |
| Classes and methods | tenant_writable_dependency: refuse writes of a suspended tenant (TENANT_SUSPENDED) |
| What to do | Create the wiring function(s) `tenant_writable_dependency` (tenant_writable_dependency: refuse writes of a suspended tenant (TENANT_SUSPENDED)). Thin: build the services, apply the platform guards (tenant, role, rate limit). No business rule here.<br>Steps (from the LLD steps table):<br>1. Guard: session, role employees.write (Tenant Admin only), tenant writable (not suspended) [A01: AC-SEC-TEN-09-02. Viewer or platform user: standard refusal and security-log entry] |
| Depends on | ST-TEN02-002-BE-04, ST-TEN02-002-BE-05, Reuse RolePermissionPolicy (EPIC-SEC-01), ST-TEN02-002-BE-11 (the tests of the story, written first) |
| Test first | TC-TEN02-002-{P01-P03} in `backend/tests/api/test_employee_update.py` {blue}(Suggested name){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table "Steps: EmployeeUpdateService.update_details (about 25 lines; check_group is its " (slice 6.2 Slice 2 - Edit details) |
| Prevention checks | Branch table: 401, 403, 404, 409 or 429, 5xx, network and late call each have one test (supporting tests that carry the story); guards answer with the standard body |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-002-BE-11 test_employee_update_service.py (tests)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/services/test_employee_update_service.py` - new |
| Classes and methods | EmployeeUpdateServiceTests: incl. forced audit failure (rollback) (J) |
| What to do | Write the test file with the test methods listed (EmployeeUpdateServiceTests: incl. forced audit failure (rollback) (J)). Use a fixed clock and test tenants A and B. All cases start red and become green as the code cards are built. |
| Depends on | ST-TEN02-002-BE-01, ST-TEN02-002-BE-02, ST-TEN02-002-BE-03, ST-TEN02-002-BE-04, ST-TEN02-002-BE-05, ST-TEN02-002-BE-06, ST-TEN02-002-BE-07, ST-TEN02-002-BE-08, ST-TEN02-002-BE-09, ST-TEN02-002-BE-10 |
| Test first | Write all of these first (this card closes the story's tests): the test file of this card, `backend/libs/employees/services/test_employee_update_service.py`: EmployeeUpdateServiceTests: incl. forced audit failure (rollback) (J); TC-TEN02-002-{J01-J03} in `backend/libs/employees/services/test_employee_update_service.py` (LLD); TC-TEN02-002-{P01-P03} in `backend/tests/api/test_employee_update.py` {blue}(Suggested name){/blue}; TC-TEN02-002-{S01-S06} in `backend/tests/security/test_employee_update_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2, file table row ST-TEN02-002-BE-11 (Slice 2 - Edit details) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | every test case of section 2 passes (12 cases); the security cases run in the security suite and save under `test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN02-002-BE-01 | supports the story | none of its own | `backend/migrations/versions/0014_employee_edit_columns.py` | 6.0 Foundation (thin, shared) |
| ST-TEN02-002-BE-02 | TEN02-002-A1, TEN02-002-A2, TEN02-002-A3, TEN02-002-A5, TEN02-002-A6 | TC-TEN02-002-{J01-J03, P01-P03, S02-S03} | `backend/apps/admin_api/routers/employees/employees_router.py` | 6.2 Slice 2 - Edit details |
| ST-TEN02-002-BE-03 | TEN02-002-A7 | TC-TEN02-002-{S04} | `backend/apps/admin_api/schemas/employees/employee_update_schema.py` | 6.2 Slice 2 - Edit details |
| ST-TEN02-002-BE-04 | TEN02-002-A1, TEN02-002-A2, TEN02-002-A3 | TC-TEN02-002-{J01-J03, P01-P03} | `backend/libs/employees/services/employee_patch_service.py` | 6.2 Slice 2 - Edit details |
| ST-TEN02-002-BE-05 | TEN02-002-A1, TEN02-002-A2, TEN02-002-A3, TEN02-002-A8, TEN02-002-A9 | TC-TEN02-002-{J01-J03, P01-P03, S05-S06} | `backend/libs/employees/services/employee_update_service.py` | 6.2 Slice 2 - Edit details |
| ST-TEN02-002-BE-06 | TEN02-002-A1, TEN02-002-A2, TEN02-002-A3, TEN02-002-A4 | TC-TEN02-002-{J01-J03, P01-P03, S01} | `backend/libs/employees/repositories/employee/database.py` | 6.2 Slice 2 - Edit details |
| ST-TEN02-002-BE-07 | supports the story | none of its own | `backend/libs/employees/errors/employee_version_conflict_exception.py` | 6.2 Slice 2 - Edit details |
| ST-TEN02-002-BE-08 | supports the story | none of its own | `backend/libs/employees/errors/group_not_usable_exception.py` | 6.2 Slice 2 - Edit details |
| ST-TEN02-002-BE-09 | supports the story | none of its own | `backend/libs/employees/enums/employee_audit_action_enum.py` | 6.2 Slice 2 - Edit details |
| ST-TEN02-002-BE-10 | supports the story | none of its own | `backend/apps/admin_api/dependencies/tenant_writable_dependency.py` | 6.2 Slice 2 - Edit details |
| ST-TEN02-002-BE-11 | TEN02-002-A1, TEN02-002-A2, TEN02-002-A3 | TC-TEN02-002-{J01-J03, P01-P03} | `backend/libs/employees/services/test_employee_update_service.py` | 6.2 Slice 2 - Edit details |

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
| 1 | ST-TEN02-002-BE-01: LLD says 0009_employee_edit_columns.py; the register value (DR-11, DR-12) is written in the card | {blue}Follow the register; LLD v0.2 folds it in{/blue} | Register applies |
| 2 | AuditService is called hash-chained in LLD 3.1; DR-18 says row MAC plus daily sealed digest | {blue}No change in this card; EPIC-SEC-01 owns it.{/blue} | Open |
| 3 | The LLD security table (7a) names no card of this story for: AC-SEC-TEN-09-04 (on ST-TEN02-002-BE-02). The OWASP row is put on the card where the LLD steps table names the control (or on the card that closes the tests) | {blue}Confirm the card, or move the row in LLD v0.2{/blue} | Open |
| 4 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 5 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
