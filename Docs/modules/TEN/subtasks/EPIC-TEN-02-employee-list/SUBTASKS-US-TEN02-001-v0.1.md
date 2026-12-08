# Sub-tasks US-TEN02-001 Tenant Admin or Viewer lists, searches and filters employees (server)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN02-001** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN02-001 - Tenant Admin or Viewer lists, searches and filters employees (server) (BE) |
| Epic | EPIC-TEN-02 Employee list (screen TEN-09) |
| Built from | LLD EPIC-TEN-02 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN02-01 |
| High-fidelity page | not a screen story |
| Sub-tasks | 16 (closing the tests: ST-TEN02-001-BE-16) |
| Test cases | 19 named in section 2 (7 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN02-001-<letter><nn>`. Letters for this BE story: J (unit, pytest) and P (API, pytest); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| TEN02-001-A1 | AC-TEN-09-01 | Given the tenant has enrolled employees, when a Tenant Admin or Viewer calls the list, then the reply holds employee ID, name, group and state of that tenant's employees only, with the number shown and the total number of employees for the footer. | TC-TEN02-001-J01, TC-TEN02-001-P01 | ST-TEN02-001-BE-05, ST-TEN02-001-BE-08, ST-TEN02-001-BE-12, ST-TEN02-001-BE-13, ST-TEN02-001-BE-15 and 1 more |
| TEN02-001-A2 | AC-TEN-09-02 | Given the list call with a search text, when it names an ID, a name or a group name, then only matching employees of the tenant are returned; with no match the reply is an empty list with the total, not an error. | TC-TEN02-001-J02, TC-TEN02-001-P02 | ST-TEN02-001-BE-05, ST-TEN02-001-BE-08, ST-TEN02-001-BE-12, ST-TEN02-001-BE-13, ST-TEN02-001-BE-15 and 1 more |
| TEN02-001-A3 | AC-TEN-09-03 | Given the group filter, when a group is named, then only employees of that group are returned; without a group all groups are returned. | TC-TEN02-001-J03, TC-TEN02-001-P03 | ST-TEN02-001-BE-05, ST-TEN02-001-BE-08, ST-TEN02-001-BE-12, ST-TEN02-001-BE-13, ST-TEN02-001-BE-15 and 1 more |
| TEN02-001-A4 | AC-TEN-09-04 | Given any list reply, when it is inspected, then it contains no face template, face image or face vector. | TC-TEN02-001-J04, TC-TEN02-001-P04 | ST-TEN02-001-BE-05, ST-TEN02-001-BE-08, ST-TEN02-001-BE-12, ST-TEN02-001-BE-13, ST-TEN02-001-BE-15 and 1 more |
| {blue}TEN02-001-A5{/blue} | AC-TEN-09-15 | {blue}Given a tenant with many employees, when the next page is asked with the cursor of the earlier reply, then the next employees come in the same order with the same search and filters.{/blue} | TC-TEN02-001-J05, TC-TEN02-001-P05 | ST-TEN02-001-BE-05, ST-TEN02-001-BE-08, ST-TEN02-001-BE-12, ST-TEN02-001-BE-13, ST-TEN02-001-BE-15 and 1 more |
| {blue}TEN02-001-A6{/blue} | AC-TEN-09-16 | {blue}Given the state filter, when Active or Deactivated is named, then only employees in that state are returned.{/blue} | TC-TEN02-001-J06, TC-TEN02-001-P06 | ST-TEN02-001-BE-05, ST-TEN02-001-BE-08, ST-TEN02-001-BE-12, ST-TEN02-001-BE-13, ST-TEN02-001-BE-15 and 1 more |
| TEN02-001-A7 | AC-SEC-TEN-09-01 | Given a signed-in user of tenant A, when they change an employee ID or group in a list call to one that belongs to tenant B, then nothing of tenant B is returned and the answer is the standard refusal. | TC-TEN02-001-S01 | ST-TEN02-001-BE-15 |
| TEN02-001-A8 | AC-SEC-TEN-09-03 | Given a call with no valid sign-in, when it asks for the employee list, then it is refused with the standard error and no employee data is returned. | TC-TEN02-001-S02 | ST-TEN02-001-BE-08 |
| TEN02-001-A9 | AC-SEC-TEN-09-04 | Given any reply of the list call, or a log line written for it, when it is inspected, then it holds no face template, image or vector, and names and IDs are masked in logs. | TC-TEN02-001-S03 | ST-TEN02-001-BE-07, ST-TEN02-001-BE-11 |
| TEN02-001-A10 | AC-SEC-TEN-09-05 | Given a reply that carries employee names and IDs (personal data), when it is returned, then it tells browsers and proxies not to store it. | TC-TEN02-001-S04 | ST-TEN02-001-BE-06 |
| TEN02-001-A11 | AC-SEC-TEN-09-06 | Given hostile strings (quote, comment marker, statement separator) in the search box, or a sort or filter name that is not on the allowed list, when they are sent, then they are handled as plain text or refused, and no query is altered. | TC-TEN02-001-S05 | ST-TEN02-001-BE-09 |
| TEN02-001-A12 | AC-SEC-TEN-09-10 | Given a page size or number of calls beyond the stated limit, when it is sent, then it is limited or refused with the standard error. | TC-TEN02-001-S06 | ST-TEN02-001-BE-09 |
| {blue}TEN02-001-A13{/blue} | AC-SEC-TEN-09-13 | {blue}Given a platform user (Platform Super Admin 10001 or Platform Support 10002), when they call a tenant's employee list, then it is refused unless the owner decides otherwise.{/blue} | TC-TEN02-001-S07 | ST-TEN02-001-BE-05 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN02-001-BE-16) carries all of them.

## 3. What must exist first

No card of another story is needed: the cards of this story depend only on each other and on platform classes.

Platform classes used, not rebuilt: Reuse AuditService (EPIC-SEC-01); Reuse UnitOfWork (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse SessionAuthenticationService (EPIC-SEC-01); Reuse NoStoreMiddleware (EPIC-SEC-01); Reuse LogMaskingFilter (EPIC-SEC-01); Reuse TenantScopeService (EPIC-SEC-01); Reuse RateLimitService (EPIC-SEC-01); Reuse session and role guard (EPIC-SEC-01).

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN02-001-BE-16 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN02-001-BE-01 | TC-TEN02-001-{P01-P06} | EmployeeUpdateService (public door) |
| 3 | ST-TEN02-001-BE-02 | TC-TEN02-001-{J01-J06} | EmployeeModel (model) |
| 4 | ST-TEN02-001-BE-03 | TC-TEN02-001-{J01-J06} | GroupDirectoryPort (port) |
| 5 | ST-TEN02-001-BE-04 | TC-TEN02-001-{J01-J06} | EmployeeNotFoundException (exception) |
| 6 | ST-TEN02-001-BE-05 | TC-TEN02-001-{J01-J06, S07} | RolePermissionPolicy (policy) |
| 7 | ST-TEN02-001-BE-07 | TC-TEN02-001-{J01-J06, S03} | LogMaskingSettings (settings) |
| 8 | ST-TEN02-001-BE-14 | TC-TEN02-001-{J01-J06} | EmployeeRepository (repository contract) |
| 9 | ST-TEN02-001-BE-15 | TC-TEN02-001-{J01-J06, S01} | DatabaseEmployeeRepository (repository (database)) |
| 10 | ST-TEN02-001-BE-09 | TC-TEN02-001-{P01-P06, S05-S06} | EmployeeListQuery (schema) |
| 11 | ST-TEN02-001-BE-10 | TC-TEN02-001-{P01-P06} | EmployeeItem (schema) |
| 12 | ST-TEN02-001-BE-12 | TC-TEN02-001-{J01-J06} | EmployeeService (service) |
| 13 | ST-TEN02-001-BE-13 | TC-TEN02-001-{J01-J06} | EmployeeCursorCodec (service) |
| 14 | ST-TEN02-001-BE-06 | TC-TEN02-001-{J01-J06, S04} | NoStoreMiddleware (platform data row) |
| 15 | ST-TEN02-001-BE-11 | TC-TEN02-001-{P01-P06, S03} | EmployeePresenter (presenter) |
| 16 | ST-TEN02-001-BE-08 | TC-TEN02-001-{P01-P06, S02} | employees_router (router) |
| 17 | ST-TEN02-001-BE-16 (code part) | the cases are red; make them green | EmployeeServiceTests; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN02-001-BE-01 __init__.py (public door)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/__init__.py` - extend |
| Classes and methods | public door: EmployeeService, EmployeeUpdateService, EmployeeStateService, EmployeeFaceDeletionService, GroupDirectoryPort, PrivacyDeletionPort, EmployeeAuditAction |
| What to do | Extend the public door (`__all__`) of the library with the classes of this epic so other libraries import from the door only (rule B17).<br>Steps (from the LLD steps table):<br>1. If q is given, ask which group ids have a name like q (search by group name needs no join across libraries) [A01: ids of the tenant only]<br>2. Ask the group names of the rows in one call<br>3. Check the group: it exists, belongs to the tenant and is active, or it is the group the employee already has [A01, A03: AC-SEC-TEN-09-08. Refused naming group_id; earlier group kept]<br>4. On any refusal after step 1, write a refusal audit entry in its own transaction [A09: 'also when refused']<br>5. If the wanted state equals the current state: return the current row, write nothing [A04: AC-SEC-TEN-09-09 (no second effect)]<br>6. Open a unit of work; call the deletion of EPIC-API-07 for this tenant and employee [Rules of removal and the deletion record are not repeated here]<br>7. If the outcome is done: write the audit entry with employee id, reason, result (no name, no face data) in the same unit of work; commit [A09, A04: AC-SEC-TEN-09-11, 09-12 (B-08 suggested: id and reason only)]<br>8. If the outcome is failed: roll back, then write a separate audit entry with result failed and the reason; reply result failed [A09: nothing is half-deleted; no entry claims it was done]<br>9. Employee already without face data: reply done with the same deletion record, no second effect [A04] |
| Depends on | ST-TEN02-001-BE-12, Reuse AuditService (EPIC-SEC-01), Reuse UnitOfWork (EPIC-SEC-01), ST-TEN02-001-BE-16 (the tests of the story, written first) |
| Test first | TC-TEN02-001-{P01-P06} in `backend/tests/api/test_employees_list.py` {blue}(Suggested name){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table "Steps: employees_router.list_employees and EmployeeService.list_employees"; 6.2 steps table "Steps: EmployeeUpdateService.update_details (about 25 lines; check_group is its "; 6.3 steps table "Steps: EmployeeStateService.set_state"; 6.4 steps table "Steps: EmployeeFaceDeletionService.start_deletion" (slice 6.0 Foundation (thin, shared)) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-001-BE-02 EmployeeModel (model)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/models/employee_model.py` - new (shared with EPIC-API-01) (per DR-11; LLD says the employees table comes from migration 0004 (EPIC-API-01)) |
| Classes and methods | EmployeeModel: columns of HLD A.4 (external_user_id, group_id, full_name, metadata, status) plus tenant_id, version |
| What to do | Register (DR-11): The employees table comes from migration 0011 biometrics (EPIC-API-01) per DR-11, not 0004. Row-level security is migration 0004 (EPIC-SEC-01), not 0006 as in LLD 3.1.<br>Create the data model `EmployeeModel` that maps the table. The tenant id is a column on every row; there is no image, template or employee-name column. |
| Depends on | ST-TEN02-001-BE-16 (the tests of the story, written first) |
| Test first | TC-TEN02-001-{J01-J06} in `backend/libs/employees/services/test_employee_service.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0, file table row ST-TEN02-001-BE-02 (Foundation (thin, shared)) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-001-BE-03 GroupDirectoryPort (port)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/ports/group_directory_port.py` - new (per DR-08) |
| Classes and methods | GroupDirectoryPort: find_group_ids_by_name, names_for, get_group; GroupInfo |
| What to do | Register (DR-08): DR-08: the flat group model stands. A group is a row of the `sites` table and the group id is the `site_id` as text; the Annex C `groups` table is not built in Phase 1. The adapter (EPIC-TEN-04) reads `sites`.<br>Create the port `GroupDirectoryPort` as a small abstract interface with the methods listed (GroupDirectoryPort: find_group_ids_by_name, names_for, get_group; GroupInfo). Business code calls the port only. A stand-in or an adapter fills it (LLD section 8); the stand-in is bound only when stand-ins are allowed.<br>Steps (from the LLD steps table):<br>1. If q is given, ask which group ids have a name like q (search by group name needs no join across libraries) [A01: ids of the tenant only]<br>2. Ask the group names of the rows in one call<br>3. Check the group: it exists, belongs to the tenant and is active, or it is the group the employee already has [A01, A03: AC-SEC-TEN-09-08. Refused naming group_id; earlier group kept] |
| Depends on | ST-TEN02-001-BE-16 (the tests of the story, written first) |
| Test first | TC-TEN02-001-{J01-J06} in `backend/libs/employees/services/test_employee_service.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table "Steps: employees_router.list_employees and EmployeeService.list_employees"; 6.2 steps table "Steps: EmployeeUpdateService.update_details (about 25 lines; check_group is its " (slice 6.0 Foundation (thin, shared)) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-001-BE-04 EmployeeNotFoundException (exception)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/errors/employee_not_found_exception.py` - new |
| Classes and methods | EmployeeNotFoundException (404, standard refusal body) |
| What to do | Create the exception `EmployeeNotFoundException`. It extends the platform base exception, so the standard error body is built by the platform (EPIC-SEC-01, DR-10). Message names the field or the rule, never internal detail. |
| Depends on | ST-TEN02-001-BE-16 (the tests of the story, written first) |
| Test first | TC-TEN02-001-{J01-J06} in `backend/libs/employees/services/test_employee_service.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0, file table row ST-TEN02-001-BE-04 (Foundation (thin, shared)) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-001-BE-05 RolePermissionPolicy (policy)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/access/policies/role_permission_policy.py` - extend (EPIC-SEC-01 owns; data rows only) (per DR-20) |
| Classes and methods | RolePermissionPolicy: add permissions employees.read (20001, 20002) and employees.write, employees.delete (20001 only); 10001 and 10002 have none |
| What to do | Register (DR-20): DR-20: platform roles 10001 and 10002 are refused on tenant routes; the Viewer reads lists read-only.<br>Create the policy `RolePermissionPolicy` with the method(s) listed (RolePermissionPolicy: add permissions employees.read (20001, 20002) and employees.write, employees.delete (20001 only); 10001 and 10002 have none). It decides and raises the matching exception; it does no database call.<br>Steps (from the LLD steps table):<br>1. Guard: valid session, role employees.read (Tenant Admin or Viewer); a platform user is refused [A01, A07: AC-SEC-TEN-09-03, 09-13. A refusal writes a security-log entry]<br>2. Guard: session, role employees.write (Tenant Admin only), tenant writable (not suspended) [A01: AC-SEC-TEN-09-02. Viewer or platform user: standard refusal and security-log entry]<br>3. Guard as in 6.2 step 1; validate state is exactly `active` or `deactivated` [A01, A03: AC-SEC-TEN-09-02]<br>4. Guard: role employees.delete (Tenant Admin only), tenant writable; validate employee_id and reason (1 to 500, not only spaces, plain text) [A01, A04: AC-SEC-TEN-09-02, 09-12. No reason: VALIDATION_FAILED, nothing deleted] |
| Depends on | Reuse RolePermissionPolicy (EPIC-SEC-01), Reuse SessionAuthenticationService (EPIC-SEC-01), ST-TEN02-001-BE-16 (the tests of the story, written first) |
| Test first | TC-TEN02-001-{J01-J06} in `backend/libs/employees/services/test_employee_service.py` (LLD); TC-TEN02-001-{S07} in `backend/tests/security/test_employees_list_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table "Steps: employees_router.list_employees and EmployeeService.list_employees"; 6.2 steps table "Steps: EmployeeUpdateService.update_details (about 25 lines; check_group is its "; 6.3 steps table "Steps: EmployeeStateService.set_state"; 6.4 steps table "Steps: EmployeeFaceDeletionService.start_deletion" (slice 6.0 Foundation (thin, shared)) |
| OWASP | A01 · AC-SEC-TEN-09-13 · Platform users 10001 and 10002 have no employee permissions (B-06) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the security test `S07` of `AC-SEC-TEN-09-13` passes, and `@owasp A01 AC-SEC-TEN-09-13` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-001-BE-06 no_store_middleware.py (platform data row)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/middleware/no_store_middleware.py` - extend (EPIC-SEC-01 owns; data row only) |
| Classes and methods | NoStoreMiddleware: add /admin/v1/employees* to the sensitive route list |
| What to do | Extend the platform file with data only: add the entries named in the LLD (NoStoreMiddleware: add /admin/v1/employees* to the sensitive route list). The platform class itself is owned by EPIC-SEC-01 and is not changed in logic.<br>Steps (from the LLD steps table):<br>1. Reply with no-store headers; masked log line [A02: AC-SEC-TEN-09-04, 09-05] |
| Depends on | ST-TEN02-001-BE-05, Reuse NoStoreMiddleware (EPIC-SEC-01), Reuse LogMaskingFilter (EPIC-SEC-01), ST-TEN02-001-BE-16 (the tests of the story, written first) |
| Test first | TC-TEN02-001-{J01-J06} in `backend/libs/employees/services/test_employee_service.py` (LLD); TC-TEN02-001-{S04} in `backend/tests/security/test_employees_list_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table "Steps: employees_router.list_employees and EmployeeService.list_employees" (slice 6.0 Foundation (thin, shared)) |
| OWASP | A02 · AC-SEC-TEN-09-05 · Replies with personal data carry no-store headers |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the security test `S04` of `AC-SEC-TEN-09-05` passes, and `@owasp A02 AC-SEC-TEN-09-05` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-001-BE-07 LogMaskingSettings (settings)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/config/log_masking.py` - extend (EPIC-SEC-01 creates; create with the same name if absent) |
| Classes and methods | LogMaskingSettings: add fields q, full_name, employee_id, reason |
| What to do | Create the settings class `LogMaskingSettings`: LogMaskingSettings: add fields q, full_name, employee_id, reason. Values live in settings, never in code. Read them through the settings object. |
| Depends on | Reuse LogMaskingFilter (EPIC-SEC-01), ST-TEN02-001-BE-16 (the tests of the story, written first) |
| Test first | TC-TEN02-001-{J01-J06} in `backend/libs/employees/services/test_employee_service.py` (LLD); TC-TEN02-001-{S03} in `backend/tests/security/test_employees_list_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0, file table row ST-TEN02-001-BE-07 (Foundation (thin, shared)) |
| OWASP | A02 · AC-SEC-TEN-09-04 · Names and ids masked in log lines |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the security test `S03` of `AC-SEC-TEN-09-04` passes, and `@owasp A02 AC-SEC-TEN-09-04` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-001-BE-08 employees_router (router)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/apps/admin_api/routers/employees/employees_router.py` - extend (skeleton: router object only) |
| Classes and methods | employees_router: list_employees (GET /admin/v1/employees) |
| What to do | Add the handler(s) `employees_router` (employees_router: list_employees (GET /admin/v1/employees)). Thin: guard, schema, one service call, presenter. No repository or database import in the router (rule B4). Add the route to the hostile-input sweep and to the company-scope manifest.<br>Steps (from the LLD steps table):<br>1. Guard: valid session, role employees.read (Tenant Admin or Viewer); a platform user is refused [A01, A07: AC-SEC-TEN-09-03, 09-13. A refusal writes a security-log entry]<br>2. Rate limit per user per minute [A04: AC-SEC-TEN-09-10]<br>3. Turn the tenant from the session into a scope object [A01: AC-SEC-TEN-09-01 (never from the request)]<br>4. Validate q (0 to 100), group_id, state (all, active, deactivated), sort (employee_id or name, asc or desc), limit (1 to 200, default 50), cursor [A03, A04: AC-SEC-TEN-09-06, 09-10. An unknown value gives VALIDATION_FAILED naming the field]<br>5. Decode the cursor; a cursor that does not verify is a validation error [A03: AC-SEC-TEN-09-06]<br>6. If q is given, ask which group ids have a name like q (search by group name needs no join across libraries) [A01: ids of the tenant only]<br>7. Read one page and the two counts with bound parameters; escape %, _ and the escape character typed by the user [A03, A01: never string-joined SQL; tenant filter plus row-level security]<br>8. Ask the group names of the rows in one call<br>9. Shape the page; build the next cursor [A02: AC-SEC-TEN-09-04. The reply class has no face field]<br>10. Reply with no-store headers; masked log line [A02: AC-SEC-TEN-09-04, 09-05] |
| Depends on | ST-TEN02-001-BE-13, ST-TEN02-001-BE-05, ST-TEN02-001-BE-09, ST-TEN02-001-BE-11, ST-TEN02-001-BE-10, ST-TEN02-001-BE-12, Reuse TenantScopeService (EPIC-SEC-01), Reuse RolePermissionPolicy (EPIC-SEC-01), Reuse SessionAuthenticationService (EPIC-SEC-01), Reuse RateLimitService (EPIC-SEC-01), Reuse NoStoreMiddleware (EPIC-SEC-01), Reuse LogMaskingFilter (EPIC-SEC-01), Reuse session and role guard (EPIC-SEC-01), ST-TEN02-001-BE-16 (the tests of the story, written first) |
| Test first | TC-TEN02-001-{P01-P06} in `backend/tests/api/test_employees_list.py` {blue}(Suggested name){/blue}; TC-TEN02-001-{S02} in `backend/tests/security/test_employees_list_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table "Steps: employees_router.list_employees and EmployeeService.list_employees" (slice 6.1 Slice 1 - List, search and filter) |
| OWASP | A01 · AC-SEC-TEN-09-03 · A call with no valid sign-in gets the standard refusal and no data; A07 · AC-SEC-TEN-09-03 · A call with no valid sign-in or an ended session is refused; the page goes to sign-in |
| Prevention checks | Branch table: 400 TC-TEN02-001-S05; 401 TC-TEN02-001-S02; 403 TC-TEN02-001-S07; 404 TC-TEN02-001-S01; 429 TC-TEN02-001-S06; 500 and network: supporting test (standard body, no internal detail).<br>Identifiers in the path: none on this route (query values only); added to the hostile-input sweep and the company-scope manifest. |
| Done when | the tests named in Test first pass; the security test `S02` of `AC-SEC-TEN-09-03` passes, and `@owasp A01 AC-SEC-TEN-09-03`, `@owasp A07 AC-SEC-TEN-09-03` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-001-BE-09 EmployeeListQuery (schema)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/schemas/employees/employee_list_query_schema.py` - new |
| Classes and methods | EmployeeListQuery: validate_sort, clamp_limit; fields q, group_id, state, sort, limit, cursor |
| What to do | Create the request or reply class(es) `EmployeeListQuery` (EmployeeListQuery: validate_sort, clamp_limit; fields q, group_id, state, sort, limit, cursor). Unknown fields are refused. A wrong value is refused with VALIDATION_FAILED naming the field. Reply classes carry only the fields listed in the LLD; no face image, template or vector.<br>Steps (from the LLD steps table):<br>1. Validate q (0 to 100), group_id, state (all, active, deactivated), sort (employee_id or name, asc or desc), limit (1 to 200, default 50), cursor [A03, A04: AC-SEC-TEN-09-06, 09-10. An unknown value gives VALIDATION_FAILED naming the field] |
| Depends on | Reuse RateLimitService (EPIC-SEC-01), ST-TEN02-001-BE-16 (the tests of the story, written first) |
| Test first | TC-TEN02-001-{P01-P06} in `backend/tests/api/test_employees_list.py` {blue}(Suggested name){/blue}; TC-TEN02-001-{S05-S06} in `backend/tests/security/test_employees_list_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table "Steps: employees_router.list_employees and EmployeeService.list_employees" (slice 6.1 Slice 1 - List, search and filter) |
| OWASP | A03 · AC-SEC-TEN-09-06 · Hostile text in q, a sort or filter name not on the allowed list, or a bad cursor is treated as plain text or refused; wildcards escaped; bound parameters only; A04 · AC-SEC-TEN-09-10 · A page size above 200 is limited or refused; calls per minute are limited |
| Prevention checks | Date rule: day and week limits use the shared IST day helper; a test with the clock at 23:00 local time (supporting test) |
| Done when | the tests named in Test first pass; the security test `S05` of `AC-SEC-TEN-09-06`, `S06` of `AC-SEC-TEN-09-10` passes, and `@owasp A03 AC-SEC-TEN-09-06`, `@owasp A04 AC-SEC-TEN-09-10` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-001-BE-10 EmployeeItem (schema)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/employees/employee_response_schema.py` - new |
| Classes and methods | EmployeeItem, EmployeePage (no template, image or vector field) |
| What to do | Create the request or reply class(es) `EmployeeItem` (EmployeeItem, EmployeePage (no template, image or vector field)). Unknown fields are refused. A wrong value is refused with VALIDATION_FAILED naming the field. Reply classes carry only the fields listed in the LLD; no face image, template or vector. |
| Depends on | ST-TEN02-001-BE-16 (the tests of the story, written first) |
| Test first | TC-TEN02-001-{P01-P06} in `backend/tests/api/test_employees_list.py` {blue}(Suggested name){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1, file table row ST-TEN02-001-BE-10 (Slice 1 - List, search and filter) |
| Prevention checks | Date rule: day and week limits use the shared IST day helper; a test with the clock at 23:00 local time (supporting test) |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-001-BE-11 EmployeePresenter (presenter)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/presenters/employee_presenter.py` - new |
| Classes and methods | EmployeePresenter: present_page, present_item |
| What to do | Create `EmployeePresenter` (EmployeePresenter: present_page, present_item). It copies only the whitelisted fields to the reply class: counts, shares and times. A field that is not on the list cannot leave.<br>Steps (from the LLD steps table):<br>1. Shape the page; build the next cursor [A02: AC-SEC-TEN-09-04. The reply class has no face field]<br>2. Commit; present the row without any face field [A02: AC-SEC-TEN-09-04]<br>3. Reply with employee_id and state |
| Depends on | ST-TEN02-001-BE-09, ST-TEN02-001-BE-10, ST-TEN02-001-BE-16 (the tests of the story, written first) |
| Test first | TC-TEN02-001-{P01-P06} in `backend/tests/api/test_employees_list.py` {blue}(Suggested name){/blue}; TC-TEN02-001-{S03} in `backend/tests/security/test_employees_list_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table "Steps: employees_router.list_employees and EmployeeService.list_employees"; 6.2 steps table "Steps: EmployeeUpdateService.update_details (about 25 lines; check_group is its "; 6.3 steps table "Steps: EmployeeStateService.set_state" (slice 6.1 Slice 1 - List, search and filter) |
| OWASP | A02 · AC-SEC-TEN-09-04 · No face template, image or vector in any reply: the reply classes have no such field |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the security test `S03` of `AC-SEC-TEN-09-04` passes, and `@owasp A02 AC-SEC-TEN-09-04` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-001-BE-12 EmployeeService (service)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/employees/services/employee_service.py` - new (POC enrolment is not moved here; enrolment stays in EnrollmentService, EPIC-TEN-03) |
| Classes and methods | EmployeeService: list_employees |
| What to do | Create `EmployeeService` (EmployeeService: list_employees). Follow the steps below in order. Keep the file under 250 lines and every method under 30 lines.<br>Steps (from the LLD steps table):<br>1. Guard: valid session, role employees.read (Tenant Admin or Viewer); a platform user is refused [A01, A07: AC-SEC-TEN-09-03, 09-13. A refusal writes a security-log entry]<br>2. Rate limit per user per minute [A04: AC-SEC-TEN-09-10]<br>3. Turn the tenant from the session into a scope object [A01: AC-SEC-TEN-09-01 (never from the request)]<br>4. Validate q (0 to 100), group_id, state (all, active, deactivated), sort (employee_id or name, asc or desc), limit (1 to 200, default 50), cursor [A03, A04: AC-SEC-TEN-09-06, 09-10. An unknown value gives VALIDATION_FAILED naming the field]<br>5. Decode the cursor; a cursor that does not verify is a validation error [A03: AC-SEC-TEN-09-06]<br>6. If q is given, ask which group ids have a name like q (search by group name needs no join across libraries) [A01: ids of the tenant only]<br>7. Read one page and the two counts with bound parameters; escape %, _ and the escape character typed by the user [A03, A01: never string-joined SQL; tenant filter plus row-level security]<br>8. Ask the group names of the rows in one call<br>9. Shape the page; build the next cursor [A02: AC-SEC-TEN-09-04. The reply class has no face field]<br>10. Reply with no-store headers; masked log line [A02: AC-SEC-TEN-09-04, 09-05] |
| Depends on | ST-TEN02-001-BE-13, ST-TEN02-001-BE-05, ST-TEN02-001-BE-01, ST-TEN02-001-BE-15, Reuse TenantScopeService (EPIC-SEC-01), Reuse RolePermissionPolicy (EPIC-SEC-01), Reuse SessionAuthenticationService (EPIC-SEC-01), Reuse RateLimitService (EPIC-SEC-01), Reuse NoStoreMiddleware (EPIC-SEC-01), Reuse LogMaskingFilter (EPIC-SEC-01), ST-TEN02-001-BE-16 (the tests of the story, written first) |
| Test first | TC-TEN02-001-{J01-J06} in `backend/libs/employees/services/test_employee_service.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table "Steps: employees_router.list_employees and EmployeeService.list_employees" (slice 6.1 Slice 1 - List, search and filter) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-001-BE-13 EmployeeCursorCodec (service)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/employees/services/employee_cursor_service.py` - new |
| Classes and methods | EmployeeCursorCodec: encode, decode (signed, opaque) |
| What to do | Create `EmployeeCursorCodec` (EmployeeCursorCodec: encode, decode (signed, opaque)). Follow the steps below in order. Keep the file under 250 lines and every method under 30 lines.<br>Steps (from the LLD steps table):<br>1. Decode the cursor; a cursor that does not verify is a validation error [A03: AC-SEC-TEN-09-06]<br>2. Shape the page; build the next cursor [A02: AC-SEC-TEN-09-04. The reply class has no face field] |
| Depends on | ST-TEN02-001-BE-16 (the tests of the story, written first) |
| Test first | TC-TEN02-001-{J01-J06} in `backend/libs/employees/services/test_employee_service.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table "Steps: employees_router.list_employees and EmployeeService.list_employees" (slice 6.1 Slice 1 - List, search and filter) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-001-BE-14 EmployeeRepository (repository contract)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/employees/repositories/employee/contract.py` - new |
| Classes and methods | EmployeeRepository (Protocol): search, count_total, get, update_details, set_state |
| What to do | Declare the Protocol `EmployeeRepository` with the methods listed (EmployeeRepository (Protocol): search, count_total, get, update_details, set_state). No SQL here; it is the shape that services and tests depend on.<br>Steps (from the LLD steps table):<br>1. Read the employee inside the tenant scope; absent gives NOT_FOUND (also for another tenant: same answer) [A01: AC-SEC-TEN-09-01]<br>2. Read the employee inside the tenant scope [A01: AC-SEC-TEN-09-01]<br>3. Read the employee inside the tenant scope [A01: AC-SEC-TEN-09-01] |
| Depends on | ST-TEN02-001-BE-16 (the tests of the story, written first) |
| Test first | TC-TEN02-001-{J01-J06} in `backend/libs/employees/services/test_employee_service.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table "Steps: EmployeeUpdateService.update_details (about 25 lines; check_group is its "; 6.3 steps table "Steps: EmployeeStateService.set_state"; 6.4 steps table "Steps: EmployeeFaceDeletionService.start_deletion" (slice 6.1 Slice 1 - List, search and filter) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-001-BE-15 DatabaseEmployeeRepository (repository (database))

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/employees/repositories/employee/database.py and __init__.py` - new |
| Classes and methods | DatabaseEmployeeRepository: search, count_total (bound parameters, tenant filter, escaped wildcards) |
| What to do | Implement the methods of `DatabaseEmployeeRepository` (DatabaseEmployeeRepository: search, count_total (bound parameters, tenant filter, escaped wildcards)). Use bound parameters only. The tenant comes from TenantScopeService, never from the caller; every query filters by tenant, with row-level security as the second layer. One fixed query per allowed value, never built from text.<br>Steps (from the LLD steps table):<br>1. Read one page and the two counts with bound parameters; escape %, _ and the escape character typed by the user [A03, A01: never string-joined SQL; tenant filter plus row-level security] |
| Depends on | ST-TEN02-001-BE-14, Reuse TenantScopeService (EPIC-SEC-01), ST-TEN02-001-BE-16 (the tests of the story, written first) |
| Test first | TC-TEN02-001-{J01-J06} in `backend/libs/employees/services/test_employee_service.py` (LLD); TC-TEN02-001-{S01} in `backend/tests/security/test_employees_list_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table "Steps: employees_router.list_employees and EmployeeService.list_employees" (slice 6.1 Slice 1 - List, search and filter) |
| OWASP | A01 · AC-SEC-TEN-09-01 · A user of tenant A cannot list, edit, deactivate or delete a tenant B employee; the tenant filter comes from the session |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the security test `S01` of `AC-SEC-TEN-09-01` passes, and `@owasp A01 AC-SEC-TEN-09-01` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN02-001-BE-16 test_employee_service.py (tests)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/services/test_employee_service.py` - new |
| Classes and methods | EmployeeServiceTests: list tests (J) |
| What to do | Write the test file with the test methods listed (EmployeeServiceTests: list tests (J)). Use a fixed clock and test tenants A and B. All cases start red and become green as the code cards are built. |
| Depends on | ST-TEN02-001-BE-01, ST-TEN02-001-BE-02, ST-TEN02-001-BE-03, ST-TEN02-001-BE-04, ST-TEN02-001-BE-05, ST-TEN02-001-BE-06, ST-TEN02-001-BE-07, ST-TEN02-001-BE-08, ST-TEN02-001-BE-09, ST-TEN02-001-BE-10, ST-TEN02-001-BE-11, ST-TEN02-001-BE-12, ST-TEN02-001-BE-13, ST-TEN02-001-BE-14, ST-TEN02-001-BE-15 |
| Test first | Write all of these first (this card closes the story's tests): the test file of this card, `backend/libs/employees/services/test_employee_service.py`: EmployeeServiceTests: list tests (J); TC-TEN02-001-{J01-J06} in `backend/libs/employees/services/test_employee_service.py` (LLD); TC-TEN02-001-{P01-P06} in `backend/tests/api/test_employees_list.py` {blue}(Suggested name){/blue}; TC-TEN02-001-{S01-S07} in `backend/tests/security/test_employees_list_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1, file table row ST-TEN02-001-BE-16 (Slice 1 - List, search and filter) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | every test case of section 2 passes (19 cases); the security cases run in the security suite and save under `test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN02-001-BE-01 | supports the story | none of its own | `backend/libs/employees/__init__.py` | 6.0 Foundation (thin, shared) |
| ST-TEN02-001-BE-02 | supports the story | none of its own | `backend/libs/employees/models/employee_model.py` | 6.0 Foundation (thin, shared) |
| ST-TEN02-001-BE-03 | supports the story | none of its own | `backend/libs/employees/ports/group_directory_port.py` | 6.0 Foundation (thin, shared) |
| ST-TEN02-001-BE-04 | supports the story | none of its own | `backend/libs/employees/errors/employee_not_found_exception.py` | 6.0 Foundation (thin, shared) |
| ST-TEN02-001-BE-05 | TEN02-001-A1, TEN02-001-A2, TEN02-001-A3, TEN02-001-A4, TEN02-001-A5, TEN02-001-A6, TEN02-001-A13 | TC-TEN02-001-{J01-J06, P01-P06, S07} | `backend/libs/access/policies/role_permission_policy.py` | 6.0 Foundation (thin, shared) |
| ST-TEN02-001-BE-06 | TEN02-001-A10 | TC-TEN02-001-{S04} | `backend/apps/admin_api/middleware/no_store_middleware.py` | 6.0 Foundation (thin, shared) |
| ST-TEN02-001-BE-07 | TEN02-001-A9 | TC-TEN02-001-{S03} | `backend/config/log_masking.py` | 6.0 Foundation (thin, shared) |
| ST-TEN02-001-BE-08 | TEN02-001-A1, TEN02-001-A2, TEN02-001-A3, TEN02-001-A4, TEN02-001-A5, TEN02-001-A6, TEN02-001-A8 | TC-TEN02-001-{J01-J06, P01-P06, S02} | `backend/apps/admin_api/routers/employees/employees_router.py` | 6.1 Slice 1 - List, search and filter |
| ST-TEN02-001-BE-09 | TEN02-001-A11, TEN02-001-A12 | TC-TEN02-001-{S05-S06} | `backend/apps/admin_api/schemas/employees/employee_list_query_schema.py` | 6.1 Slice 1 - List, search and filter |
| ST-TEN02-001-BE-10 | supports the story | none of its own | `backend/apps/admin_api/schemas/employees/employee_response_schema.py` | 6.1 Slice 1 - List, search and filter |
| ST-TEN02-001-BE-11 | TEN02-001-A9 | TC-TEN02-001-{S03} | `backend/apps/admin_api/presenters/employee_presenter.py` | 6.1 Slice 1 - List, search and filter |
| ST-TEN02-001-BE-12 | TEN02-001-A1, TEN02-001-A2, TEN02-001-A3, TEN02-001-A4, TEN02-001-A5, TEN02-001-A6 | TC-TEN02-001-{J01-J06, P01-P06} | `backend/libs/employees/services/employee_service.py` | 6.1 Slice 1 - List, search and filter |
| ST-TEN02-001-BE-13 | TEN02-001-A1, TEN02-001-A2, TEN02-001-A3, TEN02-001-A4, TEN02-001-A5, TEN02-001-A6 | TC-TEN02-001-{J01-J06, P01-P06} | `backend/libs/employees/services/employee_cursor_service.py` | 6.1 Slice 1 - List, search and filter |
| ST-TEN02-001-BE-14 | supports the story | none of its own | `backend/libs/employees/repositories/employee/contract.py` | 6.1 Slice 1 - List, search and filter |
| ST-TEN02-001-BE-15 | TEN02-001-A1, TEN02-001-A2, TEN02-001-A3, TEN02-001-A4, TEN02-001-A5, TEN02-001-A6, TEN02-001-A7 | TC-TEN02-001-{J01-J06, P01-P06, S01} | `backend/libs/employees/repositories/employee/database.py` | 6.1 Slice 1 - List, search and filter |
| ST-TEN02-001-BE-16 | TEN02-001-A1, TEN02-001-A2, TEN02-001-A3, TEN02-001-A4, TEN02-001-A5, TEN02-001-A6 | TC-TEN02-001-{J01-J06, P01-P06} | `backend/libs/employees/services/test_employee_service.py` | 6.1 Slice 1 - List, search and filter |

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
| 1 | ST-TEN02-001-BE-02: LLD says the employees table comes from migration 0004 (EPIC-API-01); the register value (DR-11) is written in the card | {blue}Follow the register; LLD v0.2 folds it in{/blue} | Register applies |
| 2 | ST-TEN02-001-BE-05: the LLD says Extend but `backend/libs/access/policies/role_permission_policy.py` is not in the skeleton | {blue}Create it at that path (new file); the skeleton has no such file yet{/blue} | Open |
| 3 | ST-TEN02-001-BE-06: the LLD says Extend but `backend/apps/admin_api/middleware/no_store_middleware.py` is not in the skeleton | {blue}Create it at that path (new file); the skeleton has no such file yet{/blue} | Open |
| 4 | ST-TEN02-001-BE-07: the LLD says Extend but `backend/config/log_masking.py` is not in the skeleton | {blue}Create it at that path (new file); the skeleton has no such file yet{/blue} | Open |
| 5 | DR-08: group id is the `site_id` as text; Annex C `groups` is not built | {blue}GroupDirectoryPort reads `sites`; the search by group name matches site names.{/blue} | Open |
| 6 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 7 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
