# LLD EPIC-TEN-02 Employee list (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the FRD, the HLD or a workflow, or agreed. Paths are relative to `source-code/`. State words: keep (exists, unchanged), extend (exists, we add to it), replace, new.

## 1. Purpose, scope, status

This is the Low-Level Design of **EPIC-TEN-02 Employee list**: the Tenant Admin screen TEN-09 (WF-09) where employees are found, edited, switched off or on, and where the permanent removal of face data is started. It turns the epic and its stories into slices, files, classes, methods and reserved sub-task IDs. It does not repeat the contract tables (see the stories file).

| Item | Count or value |
|---|---|
| Stories | 12 (4 back end US-TEN02-001 to 004, 5 front end 005 to 009, 3 integration and test 010 to 012) |
| Contracts | 4 (C-TEN02-01 to C-TEN02-04), all owned here; none is reference-only |
| Screens | 1 (TEN-09) with 6 states: main, Edit dialog, Deactivate dialog, Delete dialog, empty list, Viewer |
| Slices | 10 (6.1 to 6.10) over one foundation list (6.0) |
| Sub-tasks reserved | 70 (back end 38, front end 27, integration 5) |
| Files in the slice tables | 67 |
| Classes and components named | 41 |
| Security criteria | 13 AC-SEC-TEN-09-nn, all in section 7a |
| Sources and versions | Epic EPIC-TEN-02 v0.1; stories v0.1 (5 Dec 2026); HLD v0.9 (Annex C data model, D API, G security); secure coding baseline v0.1; Project Structure v0.2; HF mock-up HF-TEN-09-employee-list.html (5 Dec 2026) |
| Status | Draft v0.1, pass 1 (document only; no pseudo-code files yet) |

**Test-letter note (said once).** In this document the letter **J** means a unit test: pytest for the back end, Vitest for the front end. P is a pytest API test, E a Playwright journey, C a contract check, S a security test, UX a screen-state check.

## 2. Approach in plain words

- **Reuse first.** The platform controls (sign-in check, role and tenant guards, validation rules, error body, audit, no-store headers, log masking, unit of work) belong to EPIC-SEC-01. This LLD names them and uses them; it never builds a second copy.

- **Thin routers.** `employees_router.py` has a route, a guard, a schema and one service call per handler. No repository and no database tool is imported there (rule B4).

- **Small classes.** One service per job: list, update, state, face-data deletion entry. None passes 250 lines; no method passes 30 lines. The PATCH route has two meanings (edit or state), so a tiny `EmployeePatchService` chooses between them.

- **One owner per contract.** C-TEN02-01 to 04 are built here. The delete route is owned here; the deletion rules and the deletion record are owned by EPIC-API-07 and reached through a port.

- **Assume, never block.** Work owned by other epics (group names, deletion, recognition, audit viewer) is reached through a named port with a stand-in (section 8).

- **Server decides.** The tenant comes from the session, never from the request. Hidden buttons are comfort only; every change is refused by the server for a Viewer or a platform user.

- **No face data on the wire.** The reply classes have no template, image or vector field, so such data cannot leak by mistake.

- **Final names.** The epic gave suggested names; this LLD fixes them (for example no `GroupService` here: groups belong to EPIC-TEN-04).

## 3. Reuse and change register

Platform items come from EPIC-SEC-01 (its LLD is written in parallel; class names below are those of its epic section 9c, and method names are placeholders to align when that LLD is accepted, point D-05).

### 3.1 Platform items (reused, not redesigned)

| Item (platform class) | Epic | Action here | Used by |
|---|---|---|---|
| Session and role guards of the console API (`apps/admin_api/dependencies/`) with SessionAuthenticationService.authenticate | EPIC-SEC-01 | Reuse | All four routes (A01, A07) |
| TenantScopeService.scope_for (credential to tenant filter) | EPIC-SEC-01 | Reuse | All repositories |
| RolePermissionPolicy.is_allowed | EPIC-SEC-01 | Reuse; extend with the permission rows employees.read, employees.write, employees.delete (data only) | ST-TEN02-001-BE-05 |
| Request schema rules and validation error body (VALIDATION_FAILED names every field) | EPIC-SEC-01 | Reuse | Schemas of this epic |
| Base exception and exception handler (standard error body, no internal detail) | EPIC-SEC-01 | Reuse | All exceptions of section 6 |
| UnitOfWork.begin (one transaction; repeat-protection helpers) | EPIC-SEC-01 (libs/database) | Reuse | Update, state and deletion services |
| AuditService.record (append-only, hash-chained) | EPIC-SEC-01 (libs/audit) | Reuse | Three services of this epic |
| NoStoreMiddleware.dispatch (no-store header on sensitive routes) | EPIC-SEC-01 | Reuse; extend the route list | ST-TEN02-001-BE-06 |
| LogMaskingFilter.mask and LogMaskingSettings | EPIC-SEC-01 | Reuse; extend the field list | ST-TEN02-001-BE-07 |
| RateLimitService.check (per user per minute) | EPIC-SEC-01 (libs/cache) | Reuse | employees_router (AC-SEC-TEN-09-10) |
| ConfirmWithReason (front end) | EPIC-SEC-01 | Reuse | DeleteFaceDataDialog |
| Row-level security on employees (migration 0006) | EPIC-SEC-01 | Reuse | Second layer under the tenant filter |

### 3.2 Domain items (this epic)

| Item | Exists today (checked with ls, 5 Dec 2026) | Action |
|---|---|---|
| backend/apps/admin_api/routers/employees/employees_router.py | Yes: skeleton with the router object and the line 'Thin: route, dependency (guard), schema validation, one service call' | Extend |
| backend/apps/admin_api/main.py | Yes: skeleton, `create_app()` raises NotImplementedError | Keep; mounting of the router belongs to the app bootstrap (EPIC-SEC-01) |
| backend/libs/employees/__init__.py | Yes: empty public door (`__all__ = []`) | Extend |
| libs/employees/{services,repositories,models,ports,errors,enums} | No: only `__init__.py` exists | New folders |
| backend/apps/admin_api/{schemas,presenters,dependencies,middleware} | No | New folders (dependencies and middleware shared with EPIC-SEC-01) |
| backend/libs/{access,audit,database,common,cache,observability,queues,privacy,sites} | Yes: skeleton `__init__.py` only | Keep; used through their public door (rule B17) |
| backend/migrations/versions | Yes: empty | New revision 0009 (employees.version). The employees table comes from migration 0004 (EPIC-API-01) |
| backend/tests/data/{datasets.json,seed_test_data.py,reset_test_data.py} | Yes (set `employees`, groups in `masters`) | Keep; extend the employees set (ST-TEN02-011-IN-02) |
| frontend/src/features/employees/{components,hooks,services,schemas,types} | Yes: folders with .gitkeep and `index.ts` (`export {}`) | Extend |
| frontend/src/app, components/{console,layout,ui}, lib, styles, constants | Yes: empty folders (.gitkeep only) | New files (shared ones are first-builder-wins) |
| frontend/tests/{e2e,ux,visual}, backend/tests/{api,security} | Yes: empty folders | New test files |
| GroupService (epic 9c) | - | Not created here: groups belong to EPIC-TEN-04. A GroupDirectoryPort is declared instead |
| PrivacyService (epic 9c) | - | Owned by EPIC-API-07; reached through PrivacyDeletionPort |

The route group `(tenant)` does not exist yet in `frontend/src/app`; `page.tsx` is created in a new folder `(tenant)/employees/employeelist/` (rule F16).

## 4. Architecture

### 4.1 Back end

```mermaid
flowchart LR
  UI[Console TEN-09] -->|HTTPS /admin/v1/employees| R[employees_router]
  R --> G[Guards: session, role, tenant]
  G --> SV[EmployeeService / EmployeePatchService / EmployeeFaceDeletionService]
  SV --> UPD[EmployeeUpdateService / EmployeeStateService]
  SV --> REPO[EmployeeRepository]
  UPD --> REPO
  SV --> GD[[GroupDirectoryPort]]
  SV --> PD[[PrivacyDeletionPort]]
  SV --> AU[AuditService]
  REPO --> DB[(employees)]
  GD -.adapter EPIC-TEN-04.-> SITES[libs/sites]
  PD -.adapter EPIC-API-07.-> PRIV[libs/privacy]
  REC[recognition checks EPIC-API-02] -.reads status.-> DB
```

### 4.2 Employee state (lifecycle)

```mermaid
stateDiagram-v2
  [*] --> active: enrolled (EPIC-TEN-03 or EPIC-API-01)
  active --> deactivated: PATCH state=deactivated (audit entry)
  deactivated --> active: PATCH state=active (audit entry)
  active --> active: same state again (no second effect)
  deactivated --> deactivated: same state again (no second effect)
  active --> NoFaceData: DELETE with reason (FR-027 by EPIC-API-07)
  deactivated --> NoFaceData: DELETE with reason
```

`NoFaceData` is **not** a stored value of `employees.status`: it means that no current face template exists. Whether the row stays in the list is open point B-02 (section 11).

### 4.3 Front end folders

```text
frontend/src/
|-- app/(tenant)/employees/employeelist/page.tsx      thin, renders EmployeeListPage (F1)
|-- components/layout/TenantShell/                    shared frame (6.0)
|-- components/console/{FilterBar,EmptyState,ViewerNote,ConfirmWithReason}/   shared (F5)
|-- features/employees/
|   |-- components/{EmployeeListPage,EmployeeTable,EmployeePager,EditEmployeeDialog,
|   |               DeactivateConfirmDialog,DeleteFaceDataDialog}/   one folder each (F2)
|   |-- hooks/      useEmployees.ts employees.keys.ts useGroupChoices.ts useUpdateEmployee.ts
|   |               useSetEmployeeState.ts useDeleteFaceData.ts
|   |-- services/   employees.service.ts
|   |-- schemas/    employeeSchema.ts
|   |-- types/ constants/   employee.types.ts employees.constants.ts
|   `-- index.ts    public door (F7)
|-- lib/api-client.ts   constants/addressMap.ts   styles/hf-tokens.css hf-ui.css
```

## 5. Data

The schema is in the foundation data model (HLD Annex C and tables A.3, A.4); it is not repeated. Tables used: `employees`, the group table (read through the port), `face_templates` (touched only by EPIC-API-07), `admin_audit_log` (written through AuditService). Change made here: one column, `employees.version` (migration 0009).

| Story | Reads | Writes | Note |
|---|---|---|---|
| US-TEN02-001 list | employees (id, name, group_id, status, metadata, version) of the tenant; group names through GroupDirectoryPort | none | Total and shown counts in one call; cursor is keyset on the sort key and the id |
| US-TEN02-002 edit | employees (one row), group through GroupDirectoryPort | employees (name, group_id, metadata.custom_details, version + 1); admin_audit_log (old and new values, no face data) | One transaction; version compared in the UPDATE condition |
| US-TEN02-003 state | employees (one row) | employees.status; admin_audit_log | Same state again writes nothing |
| US-TEN02-004 delete entry | employees (one row) | admin_audit_log (employee id, reason, result, no name); face_templates removed by EPIC-API-07 only | Removal and entry in one unit of work; a failure writes a separate 'failed' entry |
| US-TEN02-005 to 009 front end | none directly | none | Only through the four contracts |
| US-TEN02-010 to 012 tests | employees, face_templates, admin_audit_log of test tenants A and B | test data only | ENVIRONMENT must be test (seed guard of seed_test_data.py) |

Custom details: B-04 says the fields are unknown; Phase 1 keeps **one free-text value** under the key `custom_details` inside `employees.metadata` (jsonb). {blue}Suggested - to confirm: no new column for it.{/blue} Group: one `group_id` per employee (B-01, suggested).

## 6. Slices

Each slice has a file table (one row per file, with the reserved sub-task ID), a steps table for non-trivial methods and, where useful, a sequence diagram. Control steps are written inside the method they protect. A file that appears in two slices (for example the repository) has one row in each, with its own sub-task ID.

### 6.0 Foundation (thin, shared)

These rows are needed by every slice and by the sister epics TEN-03 and TEN-04 (same shell, same guards). Shared front-end items are built by the first epic that needs them and reused by the others with the same path and name.

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN02-001-BE-01 | backend/libs/employees/__init__.py | extend | public door: EmployeeService, EmployeeUpdateService, EmployeeStateService, EmployeeFaceDeletionService, GroupDirectoryPort, PrivacyDeletionPort, EmployeeAuditAction | US-TEN02-001 | C-TEN02-01 |
| ST-TEN02-001-BE-02 | backend/libs/employees/models/employee_model.py | new (shared with EPIC-API-01) | EmployeeModel: columns of HLD A.4 (external_user_id, group_id, full_name, metadata, status) plus tenant_id, version | US-TEN02-001 | C-TEN02-01 |
| ST-TEN02-002-BE-01 | backend/migrations/versions/0009_employee_edit_columns.py | new | Alembic revision: employees.version integer not null default 1; no other change (custom details sit in metadata) | US-TEN02-002 | C-TEN02-02 |
| ST-TEN02-001-BE-03 | backend/libs/employees/ports/group_directory_port.py | new | GroupDirectoryPort: find_group_ids_by_name, names_for, get_group; GroupInfo | US-TEN02-001 | C-TEN02-01 |
| ST-TEN02-001-BE-04 | backend/libs/employees/errors/employee_not_found_exception.py | new | EmployeeNotFoundException (404, standard refusal body) | US-TEN02-001 | C-TEN02-01 |
| ST-TEN02-001-BE-05 | backend/libs/access/policies/role_permission_policy.py | extend (EPIC-SEC-01 owns; data rows only) | RolePermissionPolicy: add permissions employees.read (20001, 20002) and employees.write, employees.delete (20001 only); 10001 and 10002 have none | US-TEN02-001 | C-TEN02-01 |
| ST-TEN02-001-BE-06 | backend/apps/admin_api/middleware/no_store_middleware.py | extend (EPIC-SEC-01 owns; data row only) | NoStoreMiddleware: add /admin/v1/employees* to the sensitive route list | US-TEN02-001 | C-TEN02-01 |
| ST-TEN02-001-BE-07 | backend/config/log_masking.py | extend (EPIC-SEC-01 creates; create with the same name if absent) | LogMaskingSettings: add fields q, full_name, employee_id, reason | US-TEN02-001 | C-TEN02-01 |
| ST-TEN02-005-FE-01 | frontend/src/styles/hf-tokens.css and hf-ui.css | new (shared, ported from the HF mock-ups) | Port of docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/assets/hf-tokens.css and hf-ui.css; no .module.css (F11) | US-TEN02-005 | - |
| ST-TEN02-005-FE-02 | frontend/src/components/layout/TenantShell/TenantShell.tsx (+ index.ts) | new (shared; first epic that needs it builds it) | TenantShell: side menu, top bar, breadcrumb, toast area; wraps (tenant) pages | US-TEN02-005 | - |
| ST-TEN02-005-FE-03 | frontend/src/lib/api-client.ts | new (shared; EPIC-LGN-01 or first user) | api-client: base URL, session cookie, standard error body, 401 to sign-in | US-TEN02-005 | C-TEN02-01 |
| ST-TEN02-005-FE-04 | frontend/src/constants/addressMap.ts | extend or new (shared) | ROUTES.tenant.employees.employeeList = /tenant/employees/employeelist (F18) | US-TEN02-005 | - |

**HF fidelity.** Stylesheet port: `hf-tokens.css` and `hf-ui.css` of the HF set (classes used on TEN-09: app, side, main, topbar, content, crumbs, viewer-note, alert, page-head, page-actions, btn, card, toolbar, search, input, select, table-wrap, tbl, badge, card-foot, scrim, modal, field, textarea, toasts). Shared frame: TenantShell draws the left menu, top bar and breadcrumb. Every front-end file header carries `@hf TEN-09`.

### 6.1 Slice 1 - List, search and filter (US-TEN02-001, C-TEN02-01)

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN02-001-BE-08 | backend/apps/admin_api/routers/employees/employees_router.py | extend (skeleton: router object only) | employees_router: list_employees (GET /admin/v1/employees) | US-TEN02-001 | C-TEN02-01 |
| ST-TEN02-001-BE-09 | backend/apps/admin_api/schemas/employees/employee_list_query_schema.py | new | EmployeeListQuery: validate_sort, clamp_limit; fields q, group_id, state, sort, limit, cursor | US-TEN02-001 | C-TEN02-01 |
| ST-TEN02-001-BE-10 | backend/apps/admin_api/schemas/employees/employee_response_schema.py | new | EmployeeItem, EmployeePage (no template, image or vector field) | US-TEN02-001 | C-TEN02-01 |
| ST-TEN02-001-BE-11 | backend/apps/admin_api/presenters/employee_presenter.py | new | EmployeePresenter: present_page, present_item | US-TEN02-001 | C-TEN02-01 |
| ST-TEN02-001-BE-12 | backend/libs/employees/services/employee_service.py | new (POC enrolment is not moved here; enrolment stays in EnrollmentService, EPIC-TEN-03) | EmployeeService: list_employees | US-TEN02-001 | C-TEN02-01 |
| ST-TEN02-001-BE-13 | backend/libs/employees/services/employee_cursor_service.py | new | EmployeeCursorCodec: encode, decode (signed, opaque) | US-TEN02-001 | C-TEN02-01 |
| ST-TEN02-001-BE-14 | backend/libs/employees/repositories/employee/contract.py | new | EmployeeRepository (Protocol): search, count_total, get, update_details, set_state | US-TEN02-001 | C-TEN02-01 |
| ST-TEN02-001-BE-15 | backend/libs/employees/repositories/employee/database.py and __init__.py | new | DatabaseEmployeeRepository: search, count_total (bound parameters, tenant filter, escaped wildcards) | US-TEN02-001 | C-TEN02-01 |
| ST-TEN02-001-BE-16 | backend/libs/employees/services/test_employee_service.py | new | EmployeeServiceTests: list tests (J) | US-TEN02-001 | C-TEN02-01 |

**Steps: `employees_router.list_employees` and `EmployeeService.list_employees`**

| # | Step | Class.method | Control |
|---|---|---|---|
| 1 | Guard: valid session, role employees.read (Tenant Admin or Viewer); a platform user is refused | SessionAuthenticationService.authenticate; RolePermissionPolicy.is_allowed | A01, A07: AC-SEC-TEN-09-03, 09-13. A refusal writes a security-log entry |
| 2 | Rate limit per user per minute | RateLimitService.check | A04: AC-SEC-TEN-09-10 |
| 3 | Turn the tenant from the session into a scope object | TenantScopeService.scope_for | A01: AC-SEC-TEN-09-01 (never from the request) |
| 4 | Validate q (0 to 100), group_id, state (all, active, deactivated), sort (employee_id or name, asc or desc), limit (1 to 200, default 50), cursor | EmployeeListQuery.validate_sort, EmployeeListQuery.clamp_limit | A03, A04: AC-SEC-TEN-09-06, 09-10. An unknown value gives VALIDATION_FAILED naming the field |
| 5 | Decode the cursor; a cursor that does not verify is a validation error | EmployeeCursorCodec.decode | A03: AC-SEC-TEN-09-06 |
| 6 | If q is given, ask which group ids have a name like q (search by group name needs no join across libraries) | GroupDirectoryPort.find_group_ids_by_name | A01: ids of the tenant only |
| 7 | Read one page and the two counts with bound parameters; escape %, _ and the escape character typed by the user | DatabaseEmployeeRepository.search, DatabaseEmployeeRepository.count_total | A03, A01: never string-joined SQL; tenant filter plus row-level security |
| 8 | Ask the group names of the rows in one call | GroupDirectoryPort.names_for | - |
| 9 | Shape the page; build the next cursor | EmployeePresenter.present_page, EmployeeCursorCodec.encode | A02: AC-SEC-TEN-09-04. The reply class has no face field |
| 10 | Reply with no-store headers; masked log line | NoStoreMiddleware.dispatch; LogMaskingFilter.mask | A02: AC-SEC-TEN-09-04, 09-05 |

```mermaid
sequenceDiagram
  participant U as Browser (TEN-09)
  participant R as employees_router
  participant G as Guards
  participant S as EmployeeService
  participant D as GroupDirectoryPort
  participant P as EmployeeRepository
  U->>R: GET /admin/v1/employees?q=pune&state=active&limit=50
  R->>G: session, role, tenant scope
  G-->>R: scope (tenant from session)
  R->>S: list_employees(scope, query)
  S->>D: find_group_ids_by_name(scope, "pune")
  D-->>S: group ids of the tenant
  S->>P: search(scope, filters, cursor) and count_total(scope)
  P-->>S: rows, shown, total
  S->>D: names_for(scope, group ids)
  S-->>R: page (no face data)
  R-->>U: 200 data{items, shown, total, next_cursor}, Cache-Control no-store
```

### 6.2 Slice 2 - Edit details (US-TEN02-002, C-TEN02-02)

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN02-002-BE-02 | backend/apps/admin_api/routers/employees/employees_router.py | extend | employees_router: patch_employee (PATCH /admin/v1/employees/{employee_id}; body is an update or a state change) | US-TEN02-002 | C-TEN02-02 |
| ST-TEN02-002-BE-03 | backend/apps/admin_api/schemas/employees/employee_update_schema.py | new | EmployeeUpdateRequest: validate_text (name, custom_details), forbid unknown fields, version | US-TEN02-002 | C-TEN02-02 |
| ST-TEN02-002-BE-04 | backend/libs/employees/services/employee_patch_service.py | new | EmployeePatchService: apply (chooses update or state change by the body type) | US-TEN02-002 | C-TEN02-02 |
| ST-TEN02-002-BE-05 | backend/libs/employees/services/employee_update_service.py | new | EmployeeUpdateService: update_details, check_group | US-TEN02-002 | C-TEN02-02 |
| ST-TEN02-002-BE-06 | backend/libs/employees/repositories/employee/database.py | extend (same file as ST-TEN02-001-BE-15) | DatabaseEmployeeRepository: update_details (compare version), get | US-TEN02-002 | C-TEN02-02 |
| ST-TEN02-002-BE-07 | backend/libs/employees/errors/employee_version_conflict_exception.py | new | EmployeeVersionConflictException (CONFLICT, 409) | US-TEN02-002 | C-TEN02-02 |
| ST-TEN02-002-BE-08 | backend/libs/employees/errors/group_not_usable_exception.py | new | GroupNotUsableException (VALIDATION_FAILED naming group_id) | US-TEN02-002 | C-TEN02-02 |
| ST-TEN02-002-BE-09 | backend/libs/employees/enums/employee_audit_action_enum.py | new | EmployeeAuditAction: updated, deactivated, reactivated, face_data_deletion, refused (action codes read by EPIC-TEN-07) | US-TEN02-002 | C-TEN02-02 |
| ST-TEN02-002-BE-10 | backend/apps/admin_api/dependencies/tenant_writable_dependency.py | new | tenant_writable_dependency: refuse writes of a suspended tenant (TENANT_SUSPENDED) | US-TEN02-002 | C-TEN02-02 |
| ST-TEN02-002-BE-11 | backend/libs/employees/services/test_employee_update_service.py | new | EmployeeUpdateServiceTests: incl. forced audit failure (rollback) (J) | US-TEN02-002 | C-TEN02-02 |

**Steps: `EmployeeUpdateService.update_details`** (about 25 lines; `check_group` is its helper)

| # | Step | Class.method | Control |
|---|---|---|---|
| 1 | Guard: session, role employees.write (Tenant Admin only), tenant writable (not suspended) | RolePermissionPolicy.is_allowed; tenant_writable_dependency | A01: AC-SEC-TEN-09-02. Viewer or platform user: standard refusal and security-log entry |
| 2 | Validate body: name 1 to 100, group_id required, custom_details 0 to 500, version integer; unknown fields and a body that names another employee id are refused; markup characters are refused | EmployeeUpdateRequest.validate_text | A03: AC-SEC-TEN-09-07 |
| 3 | Validate employee_id in the path (1 to 64 of letters, digits, dot, dash, underscore) before any lookup | employees_router.patch_employee (path type) | A03 |
| 4 | Read the employee inside the tenant scope; absent gives NOT_FOUND (also for another tenant: same answer) | EmployeeRepository.get | A01: AC-SEC-TEN-09-01 |
| 5 | Check the group: it exists, belongs to the tenant and is active, or it is the group the employee already has | EmployeeUpdateService.check_group; GroupDirectoryPort.get_group | A01, A03: AC-SEC-TEN-09-08. Refused naming group_id; earlier group kept |
| 6 | Open a unit of work; UPDATE where id, tenant and version match; no row changed means conflict (a second read tells NOT_FOUND from CONFLICT) | UnitOfWork.begin; DatabaseEmployeeRepository.update_details | B-07: lost update refused with EmployeeVersionConflictException |
| 7 | Write the audit entry (who, what: old and new values, when, result) in the same unit of work | AuditService.record | A09: AC-SEC-TEN-09-11. Failure of this write rolls the update back |
| 8 | Commit; present the row without any face field | EmployeePresenter.present_item | A02: AC-SEC-TEN-09-04 |
| 9 | On any refusal after step 1, write a refusal audit entry in its own transaction | AuditService.record (EmployeeAuditAction.refused) | A09: 'also when refused' |

```mermaid
sequenceDiagram
  participant A as Admin A
  participant B as Admin B
  participant R as employees_router
  participant S as EmployeeUpdateService
  participant P as EmployeeRepository
  participant AU as AuditService
  A->>R: PATCH name=X, version=3
  R->>S: update_details
  S->>P: update_details(version=3)
  P-->>S: row, version 4
  S->>AU: record(updated)
  S-->>A: 200 row (version 4)
  B->>R: PATCH name=Y, version=3
  R->>S: update_details
  S->>P: update_details(version=3)
  P-->>S: no row changed
  S->>AU: record(refused, conflict)
  S-->>B: 409 CONFLICT, nothing saved
```

**Steps: `EmployeePatchService.apply`** (under 15 lines). The body is parsed as `EmployeeUpdateRequest | EmployeeStateRequest`; both forbid unknown fields, so a body that holds both is refused. An update goes to `EmployeeUpdateService.update_details`; a state change goes to `EmployeeStateService.set_state`. No other logic.

### 6.3 Slice 3 - Deactivate and reactivate (US-TEN02-003, C-TEN02-03)

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN02-003-BE-01 | backend/apps/admin_api/schemas/employees/employee_state_schema.py | new | EmployeeStateRequest: state (active or deactivated), forbid unknown fields | US-TEN02-003 | C-TEN02-03 |
| ST-TEN02-003-BE-02 | backend/libs/employees/services/employee_state_service.py | new | EmployeeStateService: set_state (same state returns the row, no second audit entry) | US-TEN02-003 | C-TEN02-03 |
| ST-TEN02-003-BE-03 | backend/libs/employees/repositories/employee/database.py | extend (same file as ST-TEN02-001-BE-15) | DatabaseEmployeeRepository: set_state | US-TEN02-003 | C-TEN02-03 |
| ST-TEN02-003-BE-04 | backend/libs/employees/services/test_employee_state_service.py | new | EmployeeStateServiceTests (J) | US-TEN02-003 | C-TEN02-03 |

**Steps: `EmployeeStateService.set_state`**

| # | Step | Class.method | Control |
|---|---|---|---|
| 1 | Guard as in 6.2 step 1; validate state is exactly `active` or `deactivated` | RolePermissionPolicy.is_allowed; EmployeeStateRequest | A01, A03: AC-SEC-TEN-09-02 |
| 2 | Read the employee inside the tenant scope | EmployeeRepository.get | A01: AC-SEC-TEN-09-01 |
| 3 | If the wanted state equals the current state: return the current row, write nothing | EmployeeStateService.set_state | A04: AC-SEC-TEN-09-09 (no second effect) |
| 4 | Unit of work: set the status, write the audit entry (deactivated or reactivated), commit | DatabaseEmployeeRepository.set_state; AuditService.record | A09: AC-SEC-TEN-09-11. Face data and records are never touched |
| 5 | Reply with employee_id and state | EmployeePresenter.present_item | - |

Effect on recognition: the field `employees.status` is the only interface. EPIC-API-02 reads it at the start of each check and skips `deactivated` (fail closed if it cannot read). No cache of the state is added here ({blue}Suggested - to confirm: no long cache, as for groups{/blue}).

### 6.4 Slice 4 - Start deletion of face data (US-TEN02-004, C-TEN02-04)

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN02-004-BE-01 | backend/apps/admin_api/routers/employees/employees_router.py | extend | employees_router: delete_employee_face_data (DELETE /admin/v1/employees/{employee_id}, body with reason) | US-TEN02-004 | C-TEN02-04 |
| ST-TEN02-004-BE-02 | backend/apps/admin_api/schemas/employees/employee_delete_schema.py | new | EmployeeDeleteRequest: require_reason (1 to 500, not only spaces) | US-TEN02-004 | C-TEN02-04 |
| ST-TEN02-004-BE-03 | backend/apps/admin_api/schemas/employees/employee_delete_result_schema.py | new | EmployeeDeleteResult: employee_id, result, deletion_record_id | US-TEN02-004 | C-TEN02-04 |
| ST-TEN02-004-BE-04 | backend/libs/employees/services/employee_face_deletion_service.py | new | EmployeeFaceDeletionService: start_deletion, record_outcome | US-TEN02-004 | C-TEN02-04 |
| ST-TEN02-004-BE-05 | backend/libs/employees/ports/privacy_deletion_port.py | new | PrivacyDeletionPort: delete_face_data(scope, employee_id) returns DeletionOutcome | US-TEN02-004 | C-TEN02-04 |
| ST-TEN02-004-BE-06 | backend/libs/employees/services/unavailable_privacy_deletion_service.py | new (stand-in; removed when EPIC-API-07 PrivacyService exists) | UnavailablePrivacyDeletionService: delete_face_data (always returns failed, reason 'deletion service not available') | US-TEN02-004 | C-TEN02-04 |
| ST-TEN02-004-BE-07 | backend/libs/employees/services/test_employee_face_deletion_service.py | new | EmployeeFaceDeletionServiceTests (J) | US-TEN02-004 | C-TEN02-04 |

**Steps: `EmployeeFaceDeletionService.start_deletion`**

| # | Step | Class.method | Control |
|---|---|---|---|
| 1 | Guard: role employees.delete (Tenant Admin only), tenant writable; validate employee_id and reason (1 to 500, not only spaces, plain text) | RolePermissionPolicy.is_allowed; EmployeeDeleteRequest.require_reason | A01, A04: AC-SEC-TEN-09-02, 09-12. No reason: VALIDATION_FAILED, nothing deleted |
| 2 | Read the employee inside the tenant scope | EmployeeRepository.get | A01: AC-SEC-TEN-09-01 |
| 3 | Open a unit of work; call the deletion of EPIC-API-07 for this tenant and employee | UnitOfWork.begin; PrivacyDeletionPort.delete_face_data | Rules of removal and the deletion record are not repeated here |
| 4 | If the outcome is done: write the audit entry with employee id, reason, result (no name, no face data) in the same unit of work; commit | AuditService.record (EmployeeAuditAction.face_data_deletion) | A09, A04: AC-SEC-TEN-09-11, 09-12 (B-08 suggested: id and reason only) |
| 5 | If the outcome is failed: roll back, then write a separate audit entry with result failed and the reason; reply result failed | EmployeeFaceDeletionService.record_outcome | A09: nothing is half-deleted; no entry claims it was done |
| 6 | Employee already without face data: reply done with the same deletion record, no second effect | PrivacyDeletionPort.delete_face_data (idempotent by contract) | A04 |
| 7 | Reply employee_id, result, deletion_record_id | EmployeeDeleteResult | - |

```mermaid
sequenceDiagram
  participant U as Admin (delete dialog)
  participant R as employees_router
  participant S as EmployeeFaceDeletionService
  participant PD as PrivacyDeletionPort
  participant AU as AuditService
  U->>R: DELETE /admin/v1/employees/E-1001 {reason}
  R->>S: start_deletion(scope, id, reason)
  S->>PD: delete_face_data(scope, id)
  alt done
    PD-->>S: done, deletion_record_id
    S->>AU: record(face_data_deletion, id, reason, done)
    S-->>U: 200 result done
  else failed
    PD-->>S: failed
    S->>AU: record(face_data_deletion, id, reason, failed) in a new transaction
    S-->>U: 200 result failed, nothing deleted
  end
```

### 6.5 Slice 5 - Page: search, filters, table, paging (US-TEN02-005)

**HF screens and states:** TEN-09 main and TEN-09 empty-list (`HF-TEN-09-employee-list.html`; picture `images/TEN-09-employee-list_main.png`; the empty-list picture is not in the epic). Component per HF block:

| HF block | Component | Class names of the ported stylesheet |
|---|---|---|
| Frame, menu, top bar, breadcrumb | TenantShell (6.0) | app, side, main, topbar, crumbs |
| Page header and 'Add employees' button | EmployeeListPage | page-head, page-actions, btn btn-primary |
| Search, group dropdown, state dropdown | FilterBar | toolbar, search, input, select |
| Table with ID, Name, Group, State, actions | EmployeeTable | table-wrap, tbl, badge b-success or b-neutral, act |
| Footer 'n of N employees shown' | EmployeeTable | card-foot |
| Paging (not drawn, B-05, suggested) | EmployeePager | btn btn-text |
| Empty list 'No employees yet' | EmptyState | card-body, muted |

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN02-005-FE-05 | frontend/src/app/(tenant)/employees/employeelist/page.tsx | new (thin, F1) | page: renders EmployeeListPage | US-TEN02-005 | C-TEN02-01 |
| ST-TEN02-005-FE-06 | frontend/src/features/employees/components/EmployeeListPage/EmployeeListPage.tsx (+ index.ts) | new | EmployeeListPage: holds search, filters, dialogs; role-aware (US-TEN02-009) | US-TEN02-005 | C-TEN02-01 |
| ST-TEN02-005-FE-07 | frontend/src/features/employees/components/EmployeeTable/EmployeeTable.tsx (+ index.ts) | new | EmployeeTable: table, cards on a phone, state badge in words, footer 'n of N' | US-TEN02-005 | C-TEN02-01 |
| ST-TEN02-005-FE-08 | frontend/src/features/employees/components/EmployeePager/EmployeePager.tsx (+ index.ts) | new | EmployeePager: Previous and Next with the cursor | US-TEN02-005 | C-TEN02-01 |
| ST-TEN02-005-FE-09 | frontend/src/components/console/FilterBar/FilterBar.tsx (+ index.ts) | new (shared with EPIC-TEN-07) | FilterBar: search box (100 characters), group dropdown, state dropdown | US-TEN02-005 | C-TEN02-01 |
| ST-TEN02-005-FE-10 | frontend/src/components/console/EmptyState/EmptyState.tsx (+ index.ts) | new (shared; first builder wins) | EmptyState: title, text, action slot | US-TEN02-005 | - |
| ST-TEN02-005-FE-11 | frontend/src/features/employees/hooks/useEmployees.ts and employees.keys.ts | new | useEmployees (TanStack Query, cursor, filters kept in page state); employeesKeys | US-TEN02-005 | C-TEN02-01 |
| ST-TEN02-005-FE-12 | frontend/src/features/employees/services/employees.service.ts | new | employeesService: listEmployees, updateEmployee, setEmployeeState, deleteFaceData | US-TEN02-005 | C-TEN02-01 |
| ST-TEN02-005-FE-13 | frontend/src/features/employees/types/employee.types.ts and constants/employees.constants.ts | new | EmployeeRow, EmployeePage types; PAGE_SIZE = 50, SEARCH_MAX = 100 | US-TEN02-005 | C-TEN02-01 |
| ST-TEN02-005-FE-14 | frontend/src/features/employees/hooks/useGroupChoices.ts | new | useGroupChoices: wraps useActiveGroups imported from features/sites (EPIC-TEN-04, stand-in fixture) | US-TEN02-005 | C-TEN04-01 |
| ST-TEN02-005-FE-15 | frontend/src/features/employees/components/EmployeeListPage/EmployeeListPage.test.tsx and EmployeeTable.test.tsx | new | EmployeeListPageTests, EmployeeTableTests (J) | US-TEN02-005 | C-TEN02-01 |

**Steps: `useEmployees` and `EmployeeListPage`**

| # | Step | Class.method | Control |
|---|---|---|---|
| 1 | On open ask C-TEN02-01 with no search, All groups, All states; keep search and filters in page state only (not in the address, because the address would show names) | useEmployees; EmployeeListPage | A02: no personal data in the URL |
| 2 | Typing waits 300 ms (suggested), cuts at 100 characters; a filter change resets the cursor | FilterBar | comfort only; the server decides |
| 3 | Next and Previous send the cursor of the earlier reply with the same filters | EmployeePager; useEmployees | - |
| 4 | 401: go to sign-in and draw no employee data; 403: show the no-access message; 5xx or network: message and Retry | api-client (401 handling); EmployeeListPage | A07: AC-SEC-TEN-09-03 |
| 5 | Draw the state as a word (Active, Deactivated), never by colour alone; names as plain text (no raw HTML) | EmployeeTable | A03: console output rules (EPIC-SEC-01) |

### 6.6 Slice 6 - Edit dialog (US-TEN02-006)

**HF screens and states:** TEN-09 'Edit employee details' dialog (`images/TEN-09-employee-list_edit-employee.png`): modal with Name*, Group*, Custom details, note, Cancel, Save (classes scrim, modal, modal-head, modal-body, form-grid, field, textarea, modal-foot).

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN02-006-FE-01 | frontend/src/features/employees/components/EditEmployeeDialog/EditEmployeeDialog.tsx (+ index.ts) | new | EditEmployeeDialog: Name*, Group*, Custom details, note, Cancel, Save; states closed, open, saving, error | US-TEN02-006 | C-TEN02-02 |
| ST-TEN02-006-FE-02 | frontend/src/features/employees/schemas/employeeSchema.ts | new | employeeSchema (zod): name 1-100, group required, custom details 0-500 (comfort check) | US-TEN02-006 | C-TEN02-02 |
| ST-TEN02-006-FE-03 | frontend/src/features/employees/hooks/useUpdateEmployee.ts | new | useUpdateEmployee: sends the row version; on CONFLICT offers reload | US-TEN02-006 | C-TEN02-02 |
| ST-TEN02-006-FE-04 | frontend/src/features/employees/components/EditEmployeeDialog/EditEmployeeDialog.test.tsx | new | EditEmployeeDialogTests (J) | US-TEN02-006 | C-TEN02-02 |

**Steps: `EditEmployeeDialog` and `useUpdateEmployee`.** (1) Open with the row values and the group list of the tenant from `useGroupChoices` (an employee whose group is deactivated still shows it). (2) Check with `employeeSchema` for comfort. (3) Save is disabled while the call runs. (4) Send C-TEN02-02 with the row `version`. (5) On 200 close, refresh the row, show a confirmation. (6) On CONFLICT say the record changed and offer reload. (7) On VALIDATION_FAILED show the server's message under the named field. (8) 404: say the employee is gone and refresh the list. (9) 401: sign-in; nothing saved.

### 6.7 Slice 7 - Deactivate and reactivate (US-TEN02-007)

**HF screens and states:** TEN-09 'Deactivate confirmation' (`images/TEN-09-employee-list_deactivate-confirmation.png`): modal with a warning text, Cancel (btn-neutral) and Deactivate; the Reactivate row action has no dialog.

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN02-007-FE-01 | frontend/src/features/employees/components/DeactivateConfirmDialog/DeactivateConfirmDialog.tsx (+ index.ts) | new | DeactivateConfirmDialog: 'Deactivate <name>?', text, Cancel, Deactivate | US-TEN02-007 | C-TEN02-03 |
| ST-TEN02-007-FE-02 | frontend/src/features/employees/hooks/useSetEmployeeState.ts | new | useSetEmployeeState: one call per click, shows the state the server returned | US-TEN02-007 | C-TEN02-03 |
| ST-TEN02-007-FE-03 | frontend/src/features/employees/components/EmployeeTable/EmployeeTable.tsx | extend (same file as ST-TEN02-005-FE-07) | EmployeeTable: row actions Edit, Deactivate or Reactivate, Delete face data (Tenant Admin only) | US-TEN02-007 | C-TEN02-03 |

**Steps.** Deactivate opens the dialog 'Deactivate <name>?'. Confirm sends C-TEN02-03 once (button disabled; a second click is ignored, so one call is sent: AC-SEC-TEN-09-09). The row shows what the server returned; on failure the row keeps its old state and a message appears. Reactivate sends state active with no dialog.

### 6.8 Slice 8 - Delete face data dialog (US-TEN02-008)

**HF screens and states:** TEN-09 'Delete face data' dialog (`images/TEN-09-employee-list_delete-confirmation.png`): title 'Delete face data of <name> (<ID>)?', banner 'This cannot be undone', retention text, 'Reason for the deletion', audit line, Cancel, Delete face data (btn-danger).

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN02-008-FE-01 | frontend/src/features/employees/components/DeleteFaceDataDialog/DeleteFaceDataDialog.tsx (+ index.ts) | new | DeleteFaceDataDialog: wraps ConfirmWithReason; texts of the HF page; reason 1-500 | US-TEN02-008 | C-TEN02-04 |
| ST-TEN02-008-FE-02 | frontend/src/components/console/ConfirmWithReason/ConfirmWithReason.tsx (+ index.ts) | reuse (EPIC-SEC-01 builds); stand-in = same path and name, created here if absent | ConfirmWithReason: required reason, disabled while sending | US-TEN02-008 | C-TEN02-04 |
| ST-TEN02-008-FE-03 | frontend/src/features/employees/hooks/useDeleteFaceData.ts | new | useDeleteFaceData: sends reason, shows result, refreshes the list | US-TEN02-008 | C-TEN02-04 |

**Steps.** The dialog stays closed until the row action. The delete button is off while the reason is empty (AC-SEC-TEN-09-12, comfort; the server refuses too). Confirm sends C-TEN02-04 with the reason once. Result `done`: close, message, refresh. Result `failed` or an error: the dialog stays open with the message; nothing is shown as deleted. After deletion the row is assumed to stay (B-02, suggested).

### 6.9 Slice 9 - Viewer state (US-TEN02-009)

**HF screens and states:** TEN-09 Viewer: 'Read only' badge and banner 'You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9).' The page has no export button and FR-013 has no export requirement; export is out of scope here (point D-04).

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN02-009-FE-01 | frontend/src/components/console/ViewerNote/ViewerNote.tsx (+ index.ts) | new (shared; named ViewerNote in EPIC-TEN-01) | ViewerNote: 'Read only' badge and banner text (T-D9) | US-TEN02-009 | C-TEN02-01 |
| ST-TEN02-009-FE-02 | frontend/src/features/employees/components/EmployeeListPage/EmployeeListPage.tsx | extend (same file as ST-TEN02-005-FE-06) | EmployeeListPage: reads the role from useCurrentRole (features/auth, EPIC-LGN-01; stand-in fixture) and hides Add employees and row actions | US-TEN02-009 | C-TEN02-01 |

The role comes from the session through `useCurrentRole` (public door of `features/auth`); it is never read from the address. Hiding is comfort only: every change is refused by the server (AC-SEC-TEN-09-02).

### 6.10 Slice 10 - Hand-off tests (US-TEN02-010, 011, 012)

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN02-010-IN-01 | backend/tests/api/test_deactivated_employee_not_recognised.py | new | DeactivatedEmployeeJourney: verify and identify skip a deactivated employee (FakeRecognitionChecker until EPIC-API-02) | US-TEN02-010 | C-TEN02-03 |
| ST-TEN02-011-IN-01 | backend/tests/api/test_employee_face_deletion_handoff.py | new | FaceDeletionHandoffJourney: delete journey with PrivacyDeletionPort, audit entry and recognition afterwards | US-TEN02-011 | C-TEN02-04 |
| ST-TEN02-011-IN-02 | backend/tests/data/seed_test_data.py | extend (set employees) | seed_test_data: employees with and without face data for tenants A and B | US-TEN02-011 | C-TEN02-04 |
| ST-TEN02-012-IN-01 | backend/tests/security/test_employee_list_role_and_tenant.py | new | EmployeeAccessMatrixTests: role x tenant matrix over C-TEN02-01 to C-TEN02-04 (S) | US-TEN02-012 | C-TEN02-01 |
| ST-TEN02-012-IN-02 | frontend/tests/e2e/employees/viewer-read-only.spec.ts | new | ViewerReadOnlySpec: Viewer sees no change action; direct change refused | US-TEN02-012 | C-TEN02-02 |

**What each test proves.** 010: prepare one active and one deactivated employee in one tenant, send verify and identify, expect a match only for the active one, reactivate and repeat; if recognition cannot read the state the check is refused. 011: delete as Tenant Admin of tenant A with a reason, read the deletion record and the audit entry, run a check (no recognition), repeat as tenant B for the same ID (refused). 012: matrix of roles (Tenant Admin, Viewer, platform user, no sign-in) by contracts by own and foreign identifiers; every refusal also leaves a security-log entry.

## 7. Contract ownership

| Contract | Method and path | Owner story | Other stories that use it | Built in | Note |
|---|---|---|---|---|---|
| C-TEN02-01 | GET /admin/v1/employees | US-TEN02-001 | 005, 009, 012 | 6.1, 6.5, 6.9 | Also gives the footer count; groups come from C-TEN04-01 |
| C-TEN02-02 | PATCH /admin/v1/employees/{employee_id} (edit) | US-TEN02-002 | 006, 012 | 6.2, 6.6 | version field suggested (B-07) |
| C-TEN02-03 | PATCH /admin/v1/employees/{employee_id} (state) | US-TEN02-003 | 007, 010, 012 | 6.3, 6.7 | Same path as C-TEN02-02; the body type tells them apart (B-10) |
| C-TEN02-04 | DELETE /admin/v1/employees/{employee_id} | US-TEN02-004 | 008, 011, 012 | 6.4, 6.8 | Route settled as owned here (contract-overlaps.md, 5 Dec 2026). EPIC-API-07 (C-API07-02) keeps the deletion rules. Stand-in until EPIC-API-07 exists: UnavailablePrivacyDeletionService |
| C-TEN04-01 (reference only) | GET /admin/v1/sites | owned by EPIC-TEN-04 C-TEN04-01 | 005, 006 | EPIC-TEN-04 | Stand-in until it exists: a fixture list of groups behind GroupDirectoryPort and useActiveGroups |

Contracts with `owned_by` in this epic: none. One owner per contract: 4 of 4 built here.

## 7a. Security controls (OWASP control table)

Secure coding baseline only; the codes A01 to A10 are an internal tag. The 13 criteria of the stories (AC-SEC-TEN-09-01 to 13) are all in the table. Criteria 12 and 13 are {blue}Suggested - to confirm{/blue}; all are built ahead of the security-testing decision (CR-baseline, G-2, Q-018).

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | A user of tenant A cannot list, edit, deactivate or delete a tenant B employee; the tenant filter comes from the session | US-TEN02-001, C-TEN02-01 | DatabaseEmployeeRepository.search | ST-TEN02-001-BE-15 | AC-SEC-TEN-09-01 | Reuse TenantScopeService (EPIC-SEC-01); filter applied in the new repository |
| A01 | Same refusal for an update by an id of another tenant (same answer as 'not found') | US-TEN02-002, C-TEN02-02 | DatabaseEmployeeRepository.update_details | ST-TEN02-002-BE-06 | AC-SEC-TEN-09-01 | Reuse TenantScopeService (EPIC-SEC-01); filter applied in the new repository |
| A01 | A Viewer cannot edit or change state: the server refuses and writes a security-log entry | US-TEN02-002, 003, C-TEN02-02, 03 | RolePermissionPolicy.is_allowed | ST-TEN02-002-BE-02 | AC-SEC-TEN-09-02 | Reuse RolePermissionPolicy (EPIC-SEC-01) |
| A01 | A Viewer cannot start a face-data deletion | US-TEN02-004, C-TEN02-04 | RolePermissionPolicy.is_allowed | ST-TEN02-004-BE-01 | AC-SEC-TEN-09-02 | Reuse RolePermissionPolicy (EPIC-SEC-01) |
| A01 | {blue}Platform users 10001 and 10002 have no employee permissions (B-06){/blue} | US-TEN02-001, C-TEN02-01 | RolePermissionPolicy.is_allowed | ST-TEN02-001-BE-05 | AC-SEC-TEN-09-13 | Reuse RolePermissionPolicy (EPIC-SEC-01); the new permission rows are data only |
| A01 | An edit naming a group of another tenant or an unknown group is refused; the earlier group is kept | US-TEN02-002, C-TEN02-02 | EmployeeUpdateService.check_group | ST-TEN02-002-BE-05 | AC-SEC-TEN-09-08 | New (epic-specific rule over GroupDirectoryPort) |
| A01 | A call with no valid sign-in gets the standard refusal and no data | US-TEN02-001, C-TEN02-01 | employees_router.list_employees | ST-TEN02-001-BE-08 | AC-SEC-TEN-09-03 | Reuse session and role guards (EPIC-SEC-01) |
| A02 | No face template, image or vector in any reply: the reply classes have no such field | US-TEN02-001, 002, C-TEN02-01, 02 | EmployeePresenter.present_page | ST-TEN02-001-BE-11 | AC-SEC-TEN-09-04 | Reuse Presenters rule (EPIC-SEC-01); new presenter class |
| A02 | Names and ids masked in log lines | US-TEN02-001, C-TEN02-01 | LogMaskingSettings.fields | ST-TEN02-001-BE-07 | AC-SEC-TEN-09-04 | Reuse LogMaskingFilter (EPIC-SEC-01); field list extended |
| A02 | Replies with personal data carry no-store headers | US-TEN02-001, C-TEN02-01 | NoStoreMiddleware.dispatch | ST-TEN02-001-BE-06 | AC-SEC-TEN-09-05 | Reuse NoStoreMiddleware (EPIC-SEC-01); route list extended |
| A03 | Hostile text in q, a sort or filter name not on the allowed list, or a bad cursor is treated as plain text or refused; wildcards escaped; bound parameters only | US-TEN02-001, C-TEN02-01 | EmployeeListQuery.validate_sort | ST-TEN02-001-BE-09 | AC-SEC-TEN-09-06 | Reuse Request schema rules (EPIC-SEC-01); new schema class |
| A03 | Name, group and custom details: type, length, no markup; unknown fields refused; refusal names the field; stored text is shown as text | US-TEN02-002, C-TEN02-02 | EmployeeUpdateRequest.validate_text | ST-TEN02-002-BE-03 | AC-SEC-TEN-09-07 | Reuse Request schema rules (EPIC-SEC-01); new schema class |
| A03 | A group that does not exist is refused with VALIDATION_FAILED naming group_id | US-TEN02-002, C-TEN02-02 | EmployeeUpdateService.check_group | ST-TEN02-002-BE-05 | AC-SEC-TEN-09-08 | New (epic-specific rule over GroupDirectoryPort) |
| A04 | Deactivate twice or Reactivate on an active employee has no second effect | US-TEN02-003, C-TEN02-03 | EmployeeStateService.set_state | ST-TEN02-003-BE-02 | AC-SEC-TEN-09-09 | Reuse repeat-protection helpers (EPIC-SEC-01); new transition rule |
| A04 | A page size above 200 is limited or refused; calls per minute are limited | US-TEN02-001, C-TEN02-01 | EmployeeListQuery.clamp_limit | ST-TEN02-001-BE-09 | AC-SEC-TEN-09-10 | Reuse RateLimitService (EPIC-SEC-01); new limit rule in the schema |
| A04 | {blue}Deletion without a reason is refused by the server{/blue} | US-TEN02-004, C-TEN02-04 | EmployeeDeleteRequest.require_reason | ST-TEN02-004-BE-02 | AC-SEC-TEN-09-12 | New |
| A05 | N/A | - | N/A | - | - | No new setting, header or error-detail rule here: headers and the error body come from EPIC-SEC-01 (middleware, base exception handler); only data rows are added (ST-TEN02-001-BE-06, 07) |
| A06 | N/A | - | N/A | - | - | No new library in this epic; locked and scanned by the EPIC-SEC-01 pipeline gates (AC-SEC-PLT-31 to 35) |
| A07 | A call with no valid sign-in or an ended session is refused; the page goes to sign-in | US-TEN02-001, 005, C-TEN02-01 | SessionAuthenticationService.authenticate | ST-TEN02-001-BE-08 | AC-SEC-TEN-09-03 | Reuse SessionAuthenticationService (EPIC-SEC-01) |
| A08 | N/A | - | N/A | - | - | No file upload, update package or stored object is read in this epic; the cursor is checked under A03 |
| A09 | Every edit, state change and deletion (also when refused) writes who, what, when, result without face data | US-TEN02-002, 003, C-TEN02-02, 03 | EmployeeUpdateService.update_details | ST-TEN02-002-BE-05 | AC-SEC-TEN-09-11 | Reuse AuditService (EPIC-SEC-01); new action codes in EmployeeAuditAction |
| A09 | The deletion entry holds employee id, reason, user, time, result and no name | US-TEN02-004, C-TEN02-04 | EmployeeFaceDeletionService.start_deletion | ST-TEN02-004-BE-04 | AC-SEC-TEN-09-11 | Reuse AuditService (EPIC-SEC-01) |
| A09 | {blue}The reason is stored in the audit entry with user and time{/blue} | US-TEN02-004, C-TEN02-04 | EmployeeFaceDeletionService.record_outcome | ST-TEN02-004-BE-04 | AC-SEC-TEN-09-12 | New |
| A10 | N/A | - | N/A | - | - | No call to another address on a user's behalf: PrivacyDeletionPort is an in-process call and there is no outside system |

Front-end controls (no reliance on hidden buttons, plain-text output, one call per click, sign-in redirect) are described in slices 6.5 to 6.9 and proved by the S and E tests of section 10; the control owner is the server class named above.

## 8. Integration and Dependencies

### 8.1 What this epic needs from others

| Need | From | Status | Where used | How reached | Stand-in until it exists |
|---|---|---|---|---|---|
| Sign-in, session, roles | EPIC-LGN-01, EPIC-TEN-09, EPIC-SEC-01 | INTERNAL-CONFIRMED | All routes; useCurrentRole | Guards (back end); features/auth public door (front end) | Test fixtures with a signed-in Tenant Admin and Viewer |
| Group names, group state, group choices | EPIC-TEN-04 | INTERNAL-CONFIRMED (exact interface TBD-Future) | 6.1, 6.2, 6.5, 6.6 | GroupDirectoryPort (back end); useActiveGroups from features/sites (front end) | InMemoryGroupDirectory (tests) and a fixture list in the front end |
| Permanent deletion (FR-027) | EPIC-API-07 | INTERNAL-CONFIRMED (service interface TBD-Future) | 6.4 | PrivacyDeletionPort | UnavailablePrivacyDeletionService: returns failed, so the screen says the service is not available and no audit entry says it was done |
| Recognition skips a deactivated employee | EPIC-API-02 | INTERNAL-TBD-Future | 6.3 and test 010 | Field employees.status read by verify and identify | FakeRecognitionChecker in test 010 reads the same field; does not block this epic |
| Audit log viewer | EPIC-TEN-07 | INTERNAL-TBD-Future | Shows the entries written here | admin_audit_log rows with the action codes of EmployeeAuditAction | Entries are read directly in the table; no viewer needed to finish this epic |
| Tenant suspended rule (P-D4) | EPIC-PLT-01 | INTERNAL-CONFIRMED | tenant_writable_dependency | TenantStatePort in libs/tenants (public door) | A fake that says writable in tests |
| employees table and enrolment | EPIC-API-01 (migration 0004), EPIC-TEN-03 | INTERNAL-CONFIRMED | EmployeeModel | Shared model file | This epic creates employee_model.py if EPIC-API-01 has not yet |
| Platform security classes | EPIC-SEC-01 | INTERNAL-CONFIRMED | Section 3.1 | Public doors of libs/access, audit, database, cache | Method names are placeholders until its LLD is accepted |

### 8.2 TBD-Future references of the stories (each has a port or a rule, and a stand-in)

| TBD reference | Story | What is assumed | Port or rule | Stand-in |
|---|---|---|---|---|
| EPIC-TEN-04 LLD | US-TEN02-001 | Group id and name through the sites library | GroupDirectoryPort.find_group_ids_by_name, names_for, get_group | InMemoryGroupDirectory |
| B-01 (one group per employee) | US-TEN02-002 | One group_id per employee in Phase 1 | Schema has a single group_id | No change needed if confirmed |
| B-04 (custom details) | US-TEN02-002 | One free-text value in metadata.custom_details | employeeSchema and EmployeeUpdateRequest | Replaced by fields when ABC answers Q-005 and Q-010 |
| EPIC-API-02 LLD | US-TEN02-003, 010 | Recognition reads employees.status | The status field and its two values | FakeRecognitionChecker |
| EPIC-API-07 LLD | US-TEN02-004, 011 | A deletion service for (tenant, employee) | PrivacyDeletionPort.delete_face_data | UnavailablePrivacyDeletionService |
| B-02 (row after deletion) | US-TEN02-004, 008 | Row stays, without face data | Derived from the absence of a current template; no new status | The list shows the row as it is |
| B-03 (reason in FR-027.2) | US-TEN02-004, 008 | The reason is kept in the audit entry | EmployeeDeleteRequest.require_reason | - |
| EPIC-TEN-07 LLD | US-TEN02-011 | Audit rows with action codes | EmployeeAuditAction values | Rows are read directly in tests |

### 8.3 What other epics need from this one

| Epic | Needs | Provided by |
|---|---|---|
| EPIC-API-02 recognition | employees.status values `active` and `deactivated`; a fail-closed read | Column and values fixed in 6.3; the read helper is theirs |
| EPIC-TEN-03 photo upload | EmployeeModel, EmployeeRepository (extended there with insert), GroupDirectoryPort, ViewerNote, the target page of 'Add employees' | Slices 6.0, 6.1, 6.5 |
| EPIC-TEN-04 sites and groups | Adapter for GroupDirectoryPort (built there) and a count of employees per group (EmployeeCountService, built there in libs/employees) | Port file ST-TEN02-001-BE-03 |
| EPIC-TEN-07 audit log | Action codes of EmployeeAuditAction | ST-TEN02-002-BE-09 |
| EPIC-API-07 privacy | The port it must implement: PrivacyDeletionPort | ST-TEN02-004-BE-05 |

### 8.4 Risks

| Risk | Effect | Handling |
|---|---|---|
| {blue}Custom details unknown{/blue} | Dialog rework | One free-text value now; fields when ABC answers |
| {blue}Recognition does not read the state{/blue} | A deactivated employee could pass a gate | Test 010 (P and E) and the fail-closed rule written in EPIC-API-02 |
| {blue}Deletion service late{/blue} | Delete shows 'not available' | The stand-in refuses safely; no audit entry says it was done |
| {blue}Estimate{/blue} | Allowance is 43 h for 12 stories; the back end 20 h looks small for four contracts and 13 security criteria | Review before sprint planning (note kept from the stories file) |

## 9. Build order

By dependency, not by story number (sprint allocation comes at sprint planning).

| Step | What | Why first | Stories |
|---|---|---|---|
| 1 | Platform guards, audit, unit of work, error body (EPIC-SEC-01) and migration 0004 (EPIC-API-01) | Everything calls them | - |
| 2 | Foundation 6.0: model, ports, exceptions, permission rows, migration 0009, ported stylesheet, TenantShell, api-client | Shared by all slices and by TEN-03 and TEN-04 | 001 (6.0) |
| 3 | Slice 6.1 list (back end) | The page needs it; simplest contract | US-TEN02-001 |
| 4 | Slices 6.2 and 6.3 edit and state (back end), in parallel | They share the repository and the audit rule | US-TEN02-002, 003 |
| 5 | Slice 6.4 delete entry with the stand-in | Port and stand-in so it never blocks | US-TEN02-004 |
| 6 | Slice 6.5 page, then 6.6, 6.7, 6.8 dialogs, then 6.9 Viewer | Each dialog needs the page and its contract | US-TEN02-005 to 009 |
| 7 | Slice 6.10 tests; journeys W15 and W9 | They need all contracts | US-TEN02-010 to 012 |
| 8 | Swap stand-ins when EPIC-TEN-04, EPIC-API-02 and EPIC-API-07 land | Removes the fixtures | - |

## 10. Test plan summary

Counted from the test plans of the stories file (one J and one P or E per functional criterion, one S per security criterion, one C per contract or screen). Result folders: `docs/releases/R<n>/sprints/S<nn>/test-results/{unit-backend-pytest, unit-frontend-vitest, api-pytest, e2e-playwright, security}/`. Tools: pytest (back end), Vitest and Playwright (front end).

| Story | J unit | P API | E journey | C contract | S security | Total |
|---|---|---|---|---|---|---|
| US-TEN02-001 | 6 | 6 | 0 | 1 | 7 | 20 |
| US-TEN02-002 | 3 | 3 | 0 | 1 | 6 | 13 |
| US-TEN02-003 | 2 | 2 | 0 | 1 | 4 | 9 |
| US-TEN02-004 | 1 | 1 | 0 | 1 | 4 | 7 |
| US-TEN02-005 | 6 | 0 | 6 | 1 | 1 | 14 |
| US-TEN02-006 | 4 | 0 | 4 | 1 | 2 | 11 |
| US-TEN02-007 | 2 | 0 | 2 | 1 | 1 | 6 |
| US-TEN02-008 | 2 | 0 | 2 | 1 | 1 | 6 |
| US-TEN02-009 | 1 | 0 | 1 | 1 | 1 | 4 |
| US-TEN02-010 | 0 | 1 | 1 | 0 | 0 | 2 |
| US-TEN02-011 | 0 | 1 | 1 | 0 | 1 | 3 |
| US-TEN02-012 | 0 | 1 | 1 | 0 | 4 | 6 |
| **Total** | 27 | 15 | 18 | 9 | 32 | 101 |

The S tests are the ones behind the OWASP table (section 7a); a control class is 'built' only when its S test passes. The dedicated OWASP, negative-case and performance suites (letters O, N, F) are listed here by name once their skills exist: none is counted yet.

**UX tests (one per screen and state, in `frontend/tests/ux`; counted separately from the stories).**

| ID | Screen and state | HF source |
|---|---|---|
| UX-TEN09-01 | Employee List main (search, filters, table, footer) | images/TEN-09-employee-list_main.png |
| UX-TEN09-02 | Edit employee details dialog | images/TEN-09-employee-list_edit-employee.png |
| UX-TEN09-03 | Deactivate confirmation | images/TEN-09-employee-list_deactivate-confirmation.png |
| UX-TEN09-04 | Delete face data confirmation with reason | images/TEN-09-employee-list_delete-confirmation.png |
| UX-TEN09-05 | Empty list 'No employees yet' | HF page state empty-list (no picture in the epic) |
| UX-TEN09-06 | Viewer: 'Read only' badge and banner, no actions | HF page state Viewer |

**Workflow and integration journeys.**

| ID | Journey | Stories | Notes |
|---|---|---|---|
| WF-W15 | Find and look after enrolled employees: open, search, edit, deactivate, reactivate | 001 to 003, 005 to 007 | Playwright |
| WF-W9 | Delete an employee's data: dialog, reason, result, audit entry, no recognition afterwards | 004, 008, 011 | Playwright with the stand-in; again with PrivacyService when it exists |
| IT-TEN02-01 | A deactivated employee is not recognised (verify and identify) | 003, 010 | Runs against FakeRecognitionChecker until EPIC-API-02 |
| IT-TEN02-02 | Role and tenant matrix | 012 | pytest security suite |

## 11. Open points with a suggested answer

From Appendix B of the epic (B-01 to B-10) and design questions met while writing this LLD (D-01 onward). The suggested answers are {blue}Suggested - to confirm{/blue}; the owner decides.

| No. | Point | Suggested answer |
|---|---|---|
| B-01 | FR-013.2 and FR-007.2 say one or more groups; dialog and model have one | {blue}One group per employee in Phase 1; amend FR-007.2 and FR-013.2{/blue} |
| B-02 | After deletion does the row stay? | {blue}Row stays; the list shows it without face data until the administrator removes the employee. Decide with the FR-027 owner{/blue} |
| B-03 | The reason field has no FRD requirement | {blue}Keep the reason and add it to FR-027.2{/blue} |
| B-04 | Custom detail fields unknown | {blue}One free text under metadata.custom_details; ask Q-005 and Q-010{/blue} |
| B-05 | Paging, page size and the state filter are not drawn | {blue}Previous and Next, page size 50; add both to FR-013.1{/blue} |
| B-06 | Rules for platform roles on tenant employees | {blue}No access; the permission rows give none to 10001 and 10002{/blue} |
| B-07 | Two administrators edit at once | {blue}Refuse the later save (409 CONFLICT) using employees.version{/blue} |
| B-08 | Personal data in the deletion audit entry | {blue}Employee id and reason only, no name; align with EPIC-TEN-07 and EPIC-API-07{/blue} |
| B-09 | CR-baseline of the security criteria (G-2, Q-018) | Project owner decides |
| B-10 | How deactivate and reactivate are expressed | {blue}PATCH with a state field; EmployeePatchService tells it from an edit by the body type{/blue} |
| D-01 | Annex C makes (tenant, group, employee id) unique; the contract of EPIC-TEN-03 wants an id that is new in the tenant | {blue}Unique index on (tenant_id, external_user_id); settle with EPIC-TEN-03 and EPIC-API-01{/blue} |
| D-02 | Who owns employee_model.py and migration 0004: EPIC-API-01 or this epic | {blue}EPIC-API-01 (enrolment comes first); this epic extends it{/blue} |
| D-03 | Search by group name needs group data from another library | {blue}A port with a name lookup, not a join across libraries (6.1 step 6){/blue} |
| D-04 | The Viewer banner says a Viewer can 'export'; there is no export requirement | {blue}Change the banner text or add an export requirement; no export is built here{/blue} |
| D-05 | Method names of platform classes (guards, AuditService, UnitOfWork) are placeholders | {blue}Align when the EPIC-SEC-01 LLD is accepted{/blue} |
| D-06 | Shared front-end items (TenantShell, FilterBar, EmptyState, ViewerNote) have no stated owner | {blue}The first epic that needs one builds it at the path named in 6.0; others reuse it{/blue} |
| D-07 | Estimate: back end 20 h looks small | {blue}Review against the estimation workbook before the sprint plan{/blue} |

## 12. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First LLD (pass 1: document only, no pseudo-code files yet) |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.
