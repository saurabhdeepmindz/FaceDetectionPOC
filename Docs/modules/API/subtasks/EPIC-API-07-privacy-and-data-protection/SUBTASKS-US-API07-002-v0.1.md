# Sub-tasks US-API07-002: Delete an employee's face data from the console

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API07-002. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API07-002 Delete an employee's face data from the console (BE) |
| Epic | EPIC-API-07 |
| Built from | `LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md` (slice 6.2), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 6 |
| Criteria | 3 (1 functional, 2 security) |
| Register decisions applied | DR-09, DR-20 |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API07-002-<letter><nn>`. Letters: J = unit test (pytest), P = API test (pytest and httpx), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API07-002-01 | AC-API-07-04 | Console deletion (W9) | Given a Tenant Admin on the Employee List, when they confirm Delete face data for an employee, then the same removal happens, a deletion record is written and the screen shows 'Face data deleted'. | TC-API07-002-J01 and TC-API07-002-P01 | `test_console_delete_roles.py` `TestConsoleDeleteRoles` (002-BE-06) and `test_console_delete.py` `TestConsoleDelete` (002-BE-05) | ST-API07-002-BE-01, ST-API07-002-BE-02, ST-API07-002-BE-03 |
| AC-API07-002-02 | AC-SEC-API-07-03 | Viewer cannot delete | Given a Tenant Viewer (20002), when they call the console delete directly (not through the hidden button), then the server refuses with `FORBIDDEN`, nothing is deleted and a refusal is logged. | TC-API07-002-S01 | `test_console_delete_roles.py` `TestConsoleDeleteRoles` (002-BE-06) | ST-API07-002-BE-04 |
| AC-API07-002-03 | AC-SEC-API-07-04 | {blue}Platform users | Given a Platform Super Admin or Platform Support user, when they call the tenant employee delete, then the server refuses (a platform user works at tenant level only, not on a tenant's employees). | TC-API07-002-S02 | `test_console_delete_roles.py` `TestConsoleDeleteRoles` (002-BE-06) | ST-API07-002-BE-06 |

The test-pack card of the story is **ST-API07-002-BE-05** (`backend/tests/api/test_console_delete.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| `RolePermissionPolicy` | EPIC-SEC-01 | 002-BE-01 | Fakes in `*_fakes.py` (LLD 8.1) |
| `SessionAuthenticationService` | EPIC-SEC-01 | 002-BE-01 | Fakes in `*_fakes.py` (LLD 8.1) |
| `TenantScopeService` | EPIC-SEC-01 | 002-BE-01 | Fakes in `*_fakes.py` (LLD 8.1) |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API07-002-BE-05 | J01, P01, S01, S02 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API07-002-BE-06 | S01, S02 | The test file itself (see Test first). |
| 3 | ST-API07-002-BE-04 | S01 | `role_permission_policy.py` (RolePermissionPolicy) |
| 4 | ST-API07-002-BE-02 | J01, P01 | `delete_employee_request_schema.py` (DeleteEmployeeRequestSchema, IdentifierFormatPolicy) |
| 5 | ST-API07-002-BE-03 | J01, P01 | `delete_employee_response_presenter.py` (DeleteEmployeeResponsePresenter) |
| 6 | ST-API07-002-BE-01 | J01, P01 | `employees_router.py` (EmployeesRouter) |

## 5. The sub-tasks

### ST-API07-002-BE-01 EmployeesRouter (employees_router.py)

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/employees/employees_router.py` - Extend (keep: file exists as a skeleton with `router = APIRouter(prefix="/employees")`) |
| Classes and methods | `EmployeesRouter`: `delete_employee`. Reference-only contract. Stand-in until EPIC-TEN-02 builds C-TEN02-04: this row adds the function `delete_employee` with the guards and the one service call; EPIC-TEN-02 keeps the same function name and takes the file over |
| What to do | 1. Open `backend/apps/admin_api/routers/employees/employees_router.py` (keep: file exists as a skeleton with `router = APIRouter(prefix="/employees")`).<br>2. Write: `EmployeesRouter`: `delete_employee`.<br>3. Rule from the LLD: Reference-only contract. Stand-in until EPIC-TEN-02 builds C-TEN02-04: this row adds the function `delete_employee` with the guards and the one service call; EPIC-TEN-02 keeps the same function name and takes the file over.<br>4. Follow these method steps (LLD steps table of `EmployeesRouter.delete_employee`):<br>&nbsp;&nbsp;1. Guard: `SessionAuthenticationService` finds the session; ended or expired gives `UNAUTHORIZED` (control A01). Uses: SessionAuthenticationService.authenticate (EPIC-SEC-01).<br>&nbsp;&nbsp;2. Guard: the role check is on the route itself: only 20001 passes; 20002 and platform users get `FORBIDDEN` and a refusal entry (control A01). Uses: RolePermissionPolicy.is_allowed.<br>&nbsp;&nbsp;3. Schema: `DeleteEmployeeRequestSchema.check_employee_id`. Uses: IdentifierFormatPolicy.<br>&nbsp;&nbsp;4. Take the tenant from the session; call `DeleteEmployeeDataService.execute` with `requested_by` = user id. Uses: TenantScopeService.resolve_tenant, DeleteEmployeeDataService.execute.<br>&nbsp;&nbsp;5. Present `deletion_record_id`; the screen shows 'Face data deleted' (EPIC-TEN-02). Uses: DeleteEmployeeResponsePresenter.present.<br>5. Per DR-09: EPIC-TEN-02 builds the console delete route first; this card ships the stand-in function with the fixed name `delete_employee` until then.<br>6. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-002-BE-05 (the story's tests are written first); ST-API07-001-BE-06; ST-API07-002-BE-02; ST-API07-002-BE-03; ST-API07-002-BE-04; ST-API07-003-BE-01; Reuse SessionAuthenticationService (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse TenantScopeService (EPIC-SEC-01) |
| Test first | Write first, from ST-API07-002-BE-05 (`backend/tests/api/test_console_delete.py`): TC-API07-002-J01, TC-API07-002-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 / steps table of `EmployeesRouter.delete_employee` |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: answer classes FORBIDDEN, UNAUTHORIZED, NOT_FOUND each have a test (P01, S01, S02 in `test_console_delete.py`); Identifiers in the path: 1 to 64 characters of letters, digits, `-`, `_`, `.` checked by `IdentifierFormatPolicy`; the route is added to the hostile-input sweep and to the company-scope manifest. Other prevention rows (credential form, late call at sign-out, front-end date rule): not applicable, no screen and no sign-out in this card. |
| Register | DR-09: EPIC-TEN-02 builds the console delete route first; this card ships the stand-in function with the fixed name `delete_employee` until then. |

### ST-API07-002-BE-02 DeleteEmployeeRequestSchema (delete_employee_request_schema.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/employees/delete_employee_request_schema.py` - New |
| Classes and methods | `DeleteEmployeeRequestSchema`: `check_employee_id`. Calls `IdentifierFormatPolicy`; same rule as the device call |
| What to do | 1. Create `backend/apps/admin_api/schemas/employees/delete_employee_request_schema.py`.<br>2. Write: `DeleteEmployeeRequestSchema`: `check_employee_id`.<br>3. Rule from the LLD: Calls `IdentifierFormatPolicy`; same rule as the device call.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-002-BE-05 (the story's tests are written first); ST-API07-001-BE-06 |
| Test first | Write first, from ST-API07-002-BE-05 (`backend/tests/api/test_console_delete.py`): TC-API07-002-J01, TC-API07-002-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Identifiers in the path: 1 to 64 characters of letters, digits, `-`, `_`, `.` checked by `IdentifierFormatPolicy`; the route is added to the hostile-input sweep and to the company-scope manifest. Other prevention rows (credential form, late call at sign-out, front-end date rule): not applicable, no screen and no sign-out in this card. |

### ST-API07-002-BE-03 DeleteEmployeeResponsePresenter (delete_employee_response_presenter.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/presenters/delete_employee_response_presenter.py` - New |
| Classes and methods | `DeleteEmployeeResponsePresenter`: `present`. Envelope with `deletion_record_id` only |
| What to do | 1. Create `backend/apps/admin_api/presenters/delete_employee_response_presenter.py`.<br>2. Write: `DeleteEmployeeResponsePresenter`: `present`.<br>3. Rule from the LLD: Envelope with `deletion_record_id` only.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-002-BE-05 (the story's tests are written first) |
| Test first | Write first, from ST-API07-002-BE-05 (`backend/tests/api/test_console_delete.py`): TC-API07-002-J01, TC-API07-002-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-002-BE-04 RolePermissionPolicy (role_permission_policy.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/access/policies/role_permission_policy.py` - Extend (file is created by EPIC-SEC-01 US-SEC01-001; this epic adds only the rows for `face_data.delete`) |
| Classes and methods | `RolePermissionPolicy`: `is_allowed`. Allowed: 20001 Tenant Admin and an administrator-scope key. Refused: 20002 Viewer and, {blue}suggested{/blue}, 10001 and 10002 (B-05, section 11) |
| What to do | 1. Open `backend/libs/access/policies/role_permission_policy.py` (file is created by EPIC-SEC-01 US-SEC01-001; this epic adds only the rows for `face_data.delete`).<br>2. Write: `RolePermissionPolicy`: `is_allowed`.<br>3. Rule from the LLD: Allowed: 20001 Tenant Admin and an administrator-scope key. Refused: 20002 Viewer and, {blue}suggested{/blue}, 10001 and 10002 (B-05, section 11).<br>4. Per DR-20: Platform Super Administrator and Platform Support are refused on tenant routes; this is now decided, no longer only suggested (B-05).<br>5. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-002-BE-05 (the story's tests are written first) |
| Test first | Write first, from ST-API07-002-BE-05 (`backend/tests/api/test_console_delete.py`): TC-API07-002-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 / file table row of this card |
| OWASP | A01 · AC-SEC-API-07-03 · Role check on the route itself: a Viewer is refused on a direct call |
| Done when | the code does what the steps above say and the cases named in Test first pass; the security test `S01` (TC-API07-002-S01) of `AC-SEC-API-07-03` passes, and `@owasp A01 AC-SEC-API-07-03` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |
| Register | DR-20: Platform Super Administrator and Platform Support are refused on tenant routes; this is now decided, no longer only suggested (B-05). |

### ST-API07-002-BE-05 Tests TestConsoleDelete

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_console_delete.py` - New |
| Classes and methods | `TestConsoleDelete`: `test_admin_deletes_and_gets_record_id` |
| What to do | 1. Create `backend/tests/api/test_console_delete.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_admin_deletes_and_gets_record_id`: admin deletes and gets record id.<br>3. This is the test-pack card of the story: record every test case id of section 2 here (J01, P01, S01, S02) as a placeholder, so each other card starts from it.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API07-002-J01, TC-API07-002-P01, TC-API07-002-S01, TC-API07-002-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-002-BE-06 Tests TestConsoleDeleteRoles

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_console_delete_roles.py` - New |
| Classes and methods | `TestConsoleDeleteRoles`: `test_viewer_forbidden_on_direct_call`, `test_platform_user_forbidden`, `test_ended_session_unauthorized` |
| What to do | 1. Create `backend/tests/security/test_console_delete_roles.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_viewer_forbidden_on_direct_call`: viewer forbidden on direct call.<br>3. Write `test_platform_user_forbidden`: platform user forbidden.<br>4. Write `test_ended_session_unauthorized`: ended session unauthorized.<br>5. Run it before any code exists: it must fail for the right reason, not by a typing mistake.<br>6. Per DR-20: The platform-user refusal is decided by DR-20 (tenant data is for tenant roles). |
| Depends on | ST-API07-002-BE-05 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API07-002-S01, TC-API07-002-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 / file table row of this card |
| OWASP | A01 · AC-SEC-API-07-04 · {blue}Platform Super Admin and Platform Support are refused (suggested, B-05){/blue} |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); the security test `S02` (TC-API07-002-S02) of `AC-SEC-API-07-04` passes, and `@owasp A01 AC-SEC-API-07-04` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |
| Register | DR-20: The platform-user refusal is decided by DR-20 (tenant data is for tenant roles). |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API07-002-BE-01 | AC-API07-002-01 | J01, P01 | `backend/apps/admin_api/routers/employees/employees_router.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.2 |
| ST-API07-002-BE-02 | AC-API07-002-01 | J01, P01 | `backend/apps/admin_api/schemas/employees/delete_employee_request_schema.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.2 |
| ST-API07-002-BE-03 | AC-API07-002-01 | J01, P01 | `backend/apps/admin_api/presenters/delete_employee_response_presenter.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.2 |
| ST-API07-002-BE-04 | AC-API07-002-02 | S01 | `backend/libs/access/policies/role_permission_policy.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.2 |
| ST-API07-002-BE-05 | AC-API07-002-01, AC-API07-002-02, AC-API07-002-03 | J01, P01, S01, S02 | `backend/tests/api/test_console_delete.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.2 |
| ST-API07-002-BE-06 | AC-API07-002-03 | S01, S02 | `backend/tests/security/test_console_delete_roles.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.2 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API07-002-BE-05, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-002-01 | ST-API07-002-BE-01: DR-09 adds a duty to this card: EPIC-TEN-02 builds the console delete route first; this card ships the stand-in function with the fixed name `delete_employee` until then. | {blue}Built as written in the card; LLD v0.2 folds it in.{/blue} | Open |
| OP-002-02 | ST-API07-002-BE-04: DR-20 adds a duty to this card: Platform Super Administrator and Platform Support are refused on tenant routes; this is now decided, no longer only suggested (B-05). | {blue}Built as written in the card; LLD v0.2 folds it in.{/blue} | Open |
| OP-002-03 | ST-API07-002-BE-06: DR-20 adds a duty to this card: The platform-user refusal is decided by DR-20 (tenant data is for tenant roles). | {blue}Built as written in the card; LLD v0.2 folds it in.{/blue} | Open |
| OP-002-04 | ST-API07-002-BE-01: the LLD uses `RolePermissionPolicy.is_allowed`. | EPIC-SEC-01 LLD names `RolePermissionPolicy.allows` and `require`. {blue}Use the platform name once the EPIC-SEC-01 LLD is final; the behaviour is the same.{/blue} | Open |
| OP-002-05 | ST-API07-002-BE-01: the LLD uses `TenantScopeService.resolve_tenant`. | EPIC-SEC-01 LLD names `TenantScopeService.scope_for(principal, route_tenant_id)`. {blue}Use the platform name once the EPIC-SEC-01 LLD is final; the behaviour is the same.{/blue} | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
