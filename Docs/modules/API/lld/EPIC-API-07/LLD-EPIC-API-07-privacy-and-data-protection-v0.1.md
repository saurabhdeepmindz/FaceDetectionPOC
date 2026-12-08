# LLD EPIC-API-07 Privacy and data protection (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose, scope, status

This LLD designs the privacy rules of FDAPI Phase 1 (module M008, FR-027 to FR-030): the call that deletes one employee's face data, the guarantee that photos are never written down, the storage rules for templates, keys and encryption, and the statement of what Phase 1 leaves for a later phase. It is an API-only epic: no screen, no front-end file. The Delete face data button belongs to EPIC-TEN-02; this epic owns the rules behind it. It does not claim legal compliance or certification; how the Digital Personal Data Protection Act, 2023 applies is for ABC's legal counsel (Q-015).

| Item | Count or value |
|---|---|
| Stories | 13 (BE, INT; ids in section 6.Z) |
| Contracts | 4 (3 owned here, 1 reference-only, owned by another epic) |
| Screens | 0 (API-only epic; no front-end slice, no HF page) |
| Slices | 13 (plus the foundation list 6.0) |
| Files in the slice tables | 72 |
| Classes (distinct names) | 76 |
| Reserved sub-tasks | 72 |
| Security criteria (AC-SEC) | 23 |
| Epic | v0.1 (5 Dec 2026) |
| Stories | v0.1 (5 Dec 2026) |
| HLD | v0.9 and annexes C, D, F, G |
| Secure coding baseline | v0.1 (`docs/foundation/SECURITY-BASELINE-v0.1.md`) |
| Project Structure | v0.2 |
| Platform security LLD | EPIC-SEC-01 (written in parallel; platform classes are cited by the names of its section 9c) |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

**Scope.** In: slices 6.1 to 6.13 below. Out: the button and dialog (EPIC-TEN-02), tenant offboarding (EPIC-PLT-01), the platform security classes (EPIC-SEC-01), hosting set-up (EPIC-API-08), consent, retention policy per tenant, deletion certificate, data export (FR-030.2, later phase).

**Conventions used in this document.** A router or guard is a module of functions, not a class; this LLD writes it as a class name (for example `FacesRouter`) and its route function as the method, because the security table needs `Class.method`. Test classes follow the pytest style (`TestX.test_y`). `J` is the letter of a back-end unit test (pytest); a `Jest unit` of the story test plans is read as pytest unit. Platform method names (for example `RolePermissionPolicy.is_allowed`) are suggestions until the EPIC-SEC-01 LLD fixes them.

## 2. Approach in plain words

- **Reuse first.** The skeleton under `source-code/backend` holds routers, `__init__.py` doors of 21 libraries, empty `tests/*` folders and no real class yet. Two routers are extended (`faces_router.py`, `employees_router.py`); everything else is new. Platform controls (key guard, tenant filter, role policy, audit writer, log filter, unit of work) are named and reused from EPIC-SEC-01, never redesigned.
- **Thin doors.** Each router does: guard, schema, one call (rule B4). The rules sit in `libs/privacy`.
- **One owner per contract.** C-API07-01, -03 and -04 are built here; C-API07-02 is reference-only (owned by EPIC-TEN-02, C-TEN02-04).
- **All or nothing.** The deletion, its record and its audit entry are one unit of work; a failure undoes all of it.
- **Same answer.** An unknown id, another tenant's id and an already-deleted id all give `NOT_FOUND`.
- **Prove, do not promise.** Memory-only photos, hashed keys and no-template replies are proved by tests (file-system watch, log scan, field-list walk, timing test) that run in every release.
- **Assume, never block.** Anything owned by a later or parallel epic is reached through a named port with a stand-in (section 8.3).
- **Small classes.** No service passes 250 lines or 30 lines per method; `DeleteEmployeeDataService` is split into five short methods.

## 3. Reuse and change register

Action: keep (exists, unchanged), extend (exists, this epic adds), replace, new. The skeleton was listed on 5 Dec 2026; a file is called existing only when it was seen there.

| Item | Platform or domain | Action | Where (real path) | Note |
|---|---|---|---|---|
| faces_router.py (recognition_api) | Domain (device API) | extend | backend/apps/recognition_api/routers/enrollment/ | Skeleton with `router` only |
| employees_router.py (admin_api) | Domain (console API) | extend | backend/apps/admin_api/routers/employees/ | Skeleton with `router` only; route owned by EPIC-TEN-02 |
| libs/privacy `__init__.py` | Domain | extend | backend/libs/privacy/ | Skeleton; export the service only |
| DeleteEmployeeDataService, DeletionAuditService, IdentifierFormatPolicy, ports | Domain | new | backend/libs/privacy/{services,policies,ports}/ | Epic-specific |
| DeletionRecordModel, DeletionRecordRepository, migration 0009 | Domain | new | backend/libs/privacy/{models,repositories}/, backend/migrations/versions/ | Table moved to Phase 1 (TBD-API07-B09) |
| EmployeeErasureService, EmployeeNotFoundException | Domain | new | backend/libs/employees/{services,errors}/ | The epic says 'existing (POC)'; not in this skeleton |
| EmployeeErasureAdapter | Core | new | backend/libs/pipeline/services/ | Fills the privacy port (rule B3: two domain libs do not import each other) |
| ImageDecoderService, PhotoBufferService, ImageDecoderPort | Technical | new | backend/libs/ml_runtime/ | Epic says 'existing (POC)'; skeleton has the door only |
| DatabaseFaceTemplateRepository (two methods), EnrollmentService (two calls) | Domain | extend (files created by EPIC-API-01) | backend/libs/employees/ | This epic adds only the named methods |
| TemplateVersionPolicy | Domain | new | backend/libs/employees/policies/ | {blue}Suggested{/blue} (AC-SEC-API-07-21) |
| ForbiddenFieldPolicy | Platform (presenters rules) | add to platform | backend/libs/common/policies/ | The one list of forbidden reply fields; EPIC-SEC-01 presenters call it |
| TransportSettings, TransportPolicy, HttpsOnlyMiddleware (two apps) | Platform / epic-specific | new, epic-specific | backend/config/, backend/libs/access/policies/, apps/*/middleware/ | Belt and braces to the edge set-up of EPIC-API-08 |
| RolePermissionPolicy rows for `face_data.delete` | Platform (EPIC-SEC-01) | extend | backend/libs/access/policies/ | Rows only |
| BulkPhotoHoldPort and stand-in | Technical | new | backend/libs/queues/ports/ | TBD-API07-B10 |
| ApiKeyAuthenticationService, SessionAuthenticationService, TenantScopeService, UnitOfWorkService, AuditService, LogMaskingService, ImageCheck, KeyService, KeyVerificationService, base exception handler, RateLimitService | Platform (EPIC-SEC-01, EPIC-TEN-05) | reuse, unchanged | see 6.0 | Never redesigned here |
| Test files under tests/api, tests/security, tests/e2e | Tests | new | backend/tests/ | Folders exist with `.gitkeep` |
| libs/dpdp | Later phase | not created | - | Named only (FR-030.2) |

## 4. Architecture

Two doors reach one service. The service reaches the employee data through a port (no import between the two domain libraries), the audit writer through a port, and the database through repositories only.

**Back end: who calls whom**

```mermaid
flowchart LR
    T[Terminal or tool of ABC] -->|X-API-Key| FR[FacesRouter.delete_face]
    TA[Tenant Admin, Employee List] -->|session| ER[EmployeesRouter.delete_employee]
    FR --> SVC[DeleteEmployeeDataService]
    ER --> SVC
    SVC -->|EmployeeErasurePort| AD[EmployeeErasureAdapter libs/pipeline]
    AD --> ES[EmployeeErasureService libs/employees]
    SVC --> DR[DeletionRecordRepository]
    SVC --> AU[DeletionAuditService]
    AU -->|AuditWriterPort| AS[AuditService EPIC-SEC-01]
    ES --> DB[(PostgreSQL + pgvector, row-level security)]
    DR --> DB
    ES --> RC[(Redis cache entry)]
```

**Layers (rule B3)**

```mermaid
flowchart TB
    A[apps: recognition_api, admin_api] --> C[core: pipeline adapter]
    A --> D[domain: privacy, employees]
    C --> D
    D --> TE[technical: database, cache, audit, ml_runtime, queues]
    TE --> BASE[base: common]
```

**Front-end folders.** None. No file is added under `frontend/src`. The Delete face data button, its dialog and toast are in `features/employees` (EPIC-TEN-02). One Playwright spec path is reserved under `frontend/tests/e2e/` (slice 6.11).

## 5. Data

The data model is in HLD 12.5 and Annex C (C.2, C.5 deletion, C.8 data classes); the schema is not repeated here. `deletion_records` moves from Phase 3 to Phase 1 (TBD-API07-B09).

| Story | Reads | Writes | Entities (from the story) |
|---|---|---|---|
| US-API07-001 | tenant, key, employee id | nothing directly (through 003) | `employees` and template rows (removed through story 003); `deletion_records` (written through story 003) |
| US-API07-002 | session, role | nothing directly (through 003) | Through story 003 only |
| US-API07-003 | `employees`, `face_templates` | delete rows; insert `deletion_records`; drop cache entry | `deletion_records` (id, external_user_id, requested_by, completed_at, scope); `employees`, `face_templates` (rows removed); Search index and cache entry of the employee |
| US-API07-004 | - | append `admin_audit_log` and the security log | `admin_audit_log` (append-only, hash chain); Security log |
| US-API07-005 | - | nothing (no image stored) | None: nothing is stored |
| US-API07-006 | `employees` (duplicate check, EPIC-API-01) | `employees`, `face_templates` (template only) | `employees`, `face_templates` (template only) |
| US-API07-007 | `face_templates` by tenant and model version | `face_templates` with `embed_model_version` | `face_templates` (vector, model version, tenant) |
| US-API07-008 | OpenAPI schemas | - | None |
| US-API07-009 | settings, infrastructure plan | - | None |
| US-API07-010 | `api_keys` (hash) | - | `api_keys` (hash only) |
| US-API07-011 | `employees`, `admin_audit_log` | - | Reads `employees`, `admin_audit_log` |
| US-API07-012 | route list, database catalogue | - | None |
| US-API07-013 | test results | pack file | None |

## 6. Slices

### 6.0 Foundation (shared, thin)

These platform items are used by many slices. They are built by EPIC-SEC-01 (or the epic named); this epic reuses them by the names of the EPIC-SEC-01 section 9c until its LLD is published. No sub-task is reserved here for them.

| Shared item | Comes from | Used by slices | Action here |
|---|---|---|---|
| `ApiKeyAuthenticationService`, `api_key_dependency`, `rate_limit_dependency` | EPIC-SEC-01 | 6.1 | Reuse |
| `SessionAuthenticationService`, console session and role guards | EPIC-SEC-01 | 6.2 | Reuse |
| `RolePermissionPolicy` | EPIC-SEC-01 | 6.1, 6.2, 6.8 | Extend (rows) |
| `TenantScopeService`, parameterised repositories, row-level security (migration 0006) | EPIC-SEC-01 | 6.1, 6.2, 6.3, 6.7 | Reuse |
| `UnitOfWorkService` (suggested name; libs/database/services) | EPIC-SEC-01 | 6.3, 6.6 | Reuse |
| `AuditService` (append-only, hash chain) | EPIC-SEC-01 | 6.4 | Reuse; filled behind `AuditWriterPort` |
| `LogMaskingService` | EPIC-SEC-01 | 6.5 | Reuse |
| `ImageCheck` | EPIC-SEC-01 | 6.5, 6.6 | Reuse |
| `KeyService`, `KeyVerificationService` | EPIC-SEC-01, EPIC-TEN-05 | 6.10 | Reuse (proved only) |
| Base exception and standard failure body | EPIC-SEC-01 | all | Reuse |
| Envelope `{request_id, outcome, data, error}` and reason codes | EPIC-API-05 | 6.1, 6.2 | Reuse |
| `CacheKeyService.build_key` | EPIC-API-08 (C-API08-04) | 6.3 | Reuse; stand-in in 8.3 |

### 6.1 Device delete door (DELETE /v1/faces/{external_user_id})

The thin door for the device call. The router checks the key through the shared guards, the schema checks the two ids, and one call goes to the deletion service of slice 6.3. A rule of the format of the ids is written once in `IdentifierFormatPolicy` and shared with the console door (slice 6.2).

**Layer:** Back end, `recognition_api` app and one domain policy. **Stories:** US-API07-001.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/recognition_api/routers/enrollment/faces_router.py` | extend (keep: file exists as a skeleton with `router = APIRouter(prefix="/faces")`) | `FacesRouter`: `delete_face`. Route function `delete_face` added; the enrol routes of EPIC-API-01 stay in the same file | US-API07-001 | C-API07-01 | ST-API07-001-BE-01 |
| `backend/apps/recognition_api/schemas/enrollment/delete_face_request_schema.py` | new | `DeleteFaceRequestSchema`: `check_external_user_id`, `check_group_id` | US-API07-001 | C-API07-01 | ST-API07-001-BE-02 |
| `backend/apps/recognition_api/schemas/enrollment/delete_face_response_schema.py` | new | `DeleteFaceResponseSchema`. Only `deletion_record_id`; no template, no name, no photo | US-API07-001 | C-API07-01 | ST-API07-001-BE-03 |
| `backend/apps/recognition_api/presenters/delete_face_response_presenter.py` | new | `DeleteFaceResponsePresenter`: `present`. Wraps the id in the standard envelope of EPIC-API-05 | US-API07-001 | C-API07-01 | ST-API07-001-BE-04 |
| `backend/apps/recognition_api/dependencies/delete_scope_dependency.py` | new | `DeleteScopeDependency`: `require_delete_scope`. Calls `RolePermissionPolicy.is_allowed` for `face_data.delete`; suggested: administrator-scope key only (TBD-API07-B04) | US-API07-001 | C-API07-01 | ST-API07-001-BE-05 |
| `backend/libs/privacy/policies/identifier_format_policy.py` | new | `IdentifierFormatPolicy`: `check_external_user_id`, `check_group_id`. Suggested rule: 1 to 64 characters, letters, digits, `-`, `_`, `.` | US-API07-001 | C-API07-01 | ST-API07-001-BE-06 |
| `backend/tests/api/test_delete_face.py` | new | `TestDeleteFace`: `test_delete_at_once`, `test_unknown_other_tenant_and_deleted_same_answer`, `test_no_certificate_only_record_id`; `TestDeleteFaceContract`: `test_envelope_and_codes` | US-API07-001 | C-API07-01 | ST-API07-001-BE-07 |
| `backend/tests/security/test_delete_face_security.py` | new | `TestDeleteFaceSecurity`: `test_no_wrong_revoked_key_refused`, `test_other_tenant_id_not_found`, `test_bad_id_refused_naming_field` | US-API07-001 | C-API07-01 | ST-API07-001-BE-08 |
| `backend/libs/privacy/policies/test_identifier_format_policy.py` | new | `TestIdentifierFormatPolicy`: `test_accepts_allowed_characters`, `test_refuses_query_and_script_text` | US-API07-001 | C-API07-01 | ST-API07-001-BE-09 |


**Steps of `FacesRouter.delete_face`**

| # | Step | Depends on |
|---|---|---|
| 1 | Guard: `api_key_dependency` finds tenant and scope; wrong, missing or revoked key gives `UNAUTHORIZED` and a security-log entry (control A01, A09). | ApiKeyAuthenticationService.authenticate, rate_limit_dependency (EPIC-SEC-01) |
| 2 | Guard: `DeleteScopeDependency.require_delete_scope` refuses a key whose scope may not delete (`FORBIDDEN`, refusal logged). | RolePermissionPolicy.is_allowed |
| 3 | Schema: `DeleteFaceRequestSchema` checks `external_user_id` (path) and `group_id` (query, suggested) and names the bad field (control A03). | IdentifierFormatPolicy.check_external_user_id |
| 4 | Take the tenant from the key, never from the path or query (control A01). | TenantScopeService.resolve_tenant |
| 5 | One call: `DeleteEmployeeDataService.execute(tenant, external_user_id, group_id, requested_by=key id)`. | DeleteEmployeeDataService.execute (slice 6.3, C-API07-03) |
| 6 | Map `EmployeeNotFoundException` to `NOT_FOUND` and a failed unit of work to `SERVICE_UNAVAILABLE` through the standard handler; present the record id. | DeleteFaceResponsePresenter.present, base exception handler (EPIC-SEC-01) |


**Sequence: device delete call (key flow)**

```mermaid
sequenceDiagram
    participant T as Terminal or tool of ABC
    participant R as FacesRouter.delete_face
    participant G as Guards (EPIC-SEC-01)
    participant S as DeleteEmployeeDataService
    participant A as DeletionAuditService
    participant D as Database (one transaction)
    T->>R: DELETE /v1/faces/{id}?group_id= (X-API-Key)
    R->>G: key, scope, rate limit
    G-->>R: tenant, scope (or UNAUTHORIZED / FORBIDDEN)
    R->>R: DeleteFaceRequestSchema checks ids
    R->>S: execute(tenant, id, group, key id)
    S->>D: begin, find employee for tenant
    S->>D: remove templates, employee, cache entry
    S->>D: insert deletion record
    S->>A: record_done (inside the unit of work)
    A->>D: audit entry (hash chain)
    S->>D: commit
    S-->>R: deletion_record_id
    R-->>T: 200 envelope with deletion_record_id
```

### 6.2 Console delete door (Employee List, W9 / WF-09)

The server side of the Delete face data button of EPIC-TEN-02. The route C-API07-02 is owned by EPIC-TEN-02 (C-TEN02-04); this epic supplies the guard rules, the id schema and the call to the deletion service. The button, dialog and toast belong to EPIC-TEN-02 and are not designed here.

**Layer:** Back end, `admin_api` app. **Stories:** US-API07-002.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/employees/employees_router.py` | extend (keep: file exists as a skeleton with `router = APIRouter(prefix="/employees")`) | `EmployeesRouter`: `delete_employee`. Reference-only contract. Stand-in until EPIC-TEN-02 builds C-TEN02-04: this row adds the function `delete_employee` with the guards and the one service call; EPIC-TEN-02 keeps the same function name and takes the file over | US-API07-002 | C-API07-02 | ST-API07-002-BE-01 |
| `backend/apps/admin_api/schemas/employees/delete_employee_request_schema.py` | new | `DeleteEmployeeRequestSchema`: `check_employee_id`. Calls `IdentifierFormatPolicy`; same rule as the device call | US-API07-002 | C-API07-02 | ST-API07-002-BE-02 |
| `backend/apps/admin_api/presenters/delete_employee_response_presenter.py` | new | `DeleteEmployeeResponsePresenter`: `present`. Envelope with `deletion_record_id` only | US-API07-002 | C-API07-02 | ST-API07-002-BE-03 |
| `backend/libs/access/policies/role_permission_policy.py` | extend (file is created by EPIC-SEC-01 US-SEC01-001; this epic adds only the rows for `face_data.delete`) | `RolePermissionPolicy`: `is_allowed`. Allowed: 20001 Tenant Admin and an administrator-scope key. Refused: 20002 Viewer and, {blue}suggested{/blue}, 10001 and 10002 (B-05, section 11) | US-API07-002 | C-API07-02 | ST-API07-002-BE-04 |
| `backend/tests/api/test_console_delete.py` | new | `TestConsoleDelete`: `test_admin_deletes_and_gets_record_id` | US-API07-002 | C-API07-02 | ST-API07-002-BE-05 |
| `backend/tests/security/test_console_delete_roles.py` | new | `TestConsoleDeleteRoles`: `test_viewer_forbidden_on_direct_call`, `test_platform_user_forbidden`, `test_ended_session_unauthorized` | US-API07-002 | C-API07-02 | ST-API07-002-BE-06 |


**Steps of `EmployeesRouter.delete_employee`**

| # | Step | Depends on |
|---|---|---|
| 1 | Guard: `SessionAuthenticationService` finds the session; ended or expired gives `UNAUTHORIZED` (control A01). | SessionAuthenticationService.authenticate (EPIC-SEC-01) |
| 2 | Guard: the role check is on the route itself: only 20001 passes; 20002 and platform users get `FORBIDDEN` and a refusal entry (control A01). | RolePermissionPolicy.is_allowed |
| 3 | Schema: `DeleteEmployeeRequestSchema.check_employee_id`. | IdentifierFormatPolicy |
| 4 | Take the tenant from the session; call `DeleteEmployeeDataService.execute` with `requested_by` = user id. | TenantScopeService.resolve_tenant, DeleteEmployeeDataService.execute |
| 5 | Present `deletion_record_id`; the screen shows 'Face data deleted' (EPIC-TEN-02). | DeleteEmployeeResponsePresenter.present |

### 6.3 Deletion service: all-or-nothing removal and deletion record

One service removes the employee's templates and record, the cache entry and the search entry, writes the deletion record and the audit entry in one unit of work, and undoes everything on any failure. `privacy` and `employees` are two domain libraries and must not import each other (rule B3), so the service reaches the employee data through a port that `libs/pipeline` fills. The same service is called by tenant offboarding (EPIC-PLT-01).

**Layer:** Back end, `libs/privacy` (domain), `libs/employees` (domain), `libs/pipeline` (core adapter), migration. **Stories:** US-API07-003.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/privacy/services/delete_employee_data_service.py` | new | `DeleteEmployeeDataService`: `execute`, `_find_employee`, `_remove_data`, `_write_record`, `_fail`. Under 120 lines; each method under 30 | US-API07-003 | C-API07-03 | ST-API07-003-BE-01 |
| `backend/libs/privacy/ports/employee_erasure_port.py` | new | `EmployeeErasurePort`: `find`, `remove_all`. Protocol; what `privacy` needs from `employees` | US-API07-003 | C-API07-03 | ST-API07-003-BE-02 |
| `backend/libs/privacy/ports/employee_erasure_fakes.py` | new | `InMemoryEmployeeErasure`: `find`, `remove_all`. Test stand-in (rule B9) | US-API07-003 | C-API07-03 | ST-API07-003-BE-03 |
| `backend/libs/pipeline/services/employee_erasure_adapter_service.py` | new | `EmployeeErasureAdapter`: `find`, `remove_all`. Fills the port by calling `libs.employees` through its door | US-API07-003 | C-API07-03 | ST-API07-003-BE-04 |
| `backend/libs/employees/services/employee_erasure_service.py` | new | `EmployeeErasureService`: `find_for_erasure`, `remove_all`, `_drop_cache_entry`. Removes `face_templates` rows, the `employees` row and the cache entry in the caller's transaction. The index entry goes with the row (HNSW). Cache key: `CacheKeyService.build_key` (EPIC-API-08, stand-in below) | US-API07-003 | C-API07-03 | ST-API07-003-BE-05 |
| `backend/libs/employees/errors/employee_not_found_exception.py` | new (the epic says 'existing in the proof of concept'; the skeleton has no `errors/` folder in `libs/employees`) | `EmployeeNotFoundException`. Reason `NOT_FOUND`; same answer for unknown, other tenant's and already-deleted id (rule B7) | US-API07-003 | C-API07-03 | ST-API07-003-BE-06 |
| `backend/libs/privacy/models/deletion_record_model.py` | new | `DeletionRecordModel`. Table `deletion_records`: id, tenant_id, external_user_id, requested_by, completed_at, scope; {blue}suggested{/blue} column `requested_by_type` (user or key, TBD-API07-B06) | US-API07-003 | C-API07-03 | ST-API07-003-BE-07 |
| `backend/libs/privacy/repositories/deletion_record/contract.py` | new | `DeletionRecordRepository`: `add`. Protocol (rule B5) | US-API07-003 | C-API07-03 | ST-API07-003-BE-08 |
| `backend/libs/privacy/repositories/deletion_record/database.py` | new | `DatabaseDeletionRecordRepository`: `add`. The only code that touches `deletion_records`; tenant filter from `TenantScopeService` | US-API07-003 | C-API07-03 | ST-API07-003-BE-09 |
| `backend/libs/privacy/repositories/deletion_record/__init__.py` | new | Folder door of the entity | US-API07-003 | C-API07-03 | ST-API07-003-BE-10 |
| `backend/libs/privacy/__init__.py` | extend (keep: skeleton with empty `__all__`) | Exports `DeleteEmployeeDataService` only (rule B17) | US-API07-003 | C-API07-03 | ST-API07-003-BE-11 |
| `backend/migrations/versions/0009_privacy_deletion_records.py` | new (the folder holds `.gitkeep` only; revision number follows Annex C.7 after 0008) | Functions `upgrade` and `downgrade`: create `deletion_records`, index `(tenant_id, completed_at)`, row-level security policy of migration 0006. Built in Phase 1 (TBD-API07-B09) | US-API07-003 | C-API07-03 | ST-API07-003-BE-12 |
| `backend/libs/privacy/services/test_delete_employee_data_service.py` | new | `TestDeleteEmployeeDataService`: `test_removes_all_and_writes_record`, `test_rollback_on_each_failing_step`, `test_second_call_not_found`, `test_deactivated_is_not_deleted` | US-API07-003 | C-API07-03 | ST-API07-003-BE-13 |
| `backend/tests/security/test_deletion_atomic.py` | new | `TestDeletionAtomic`: `test_failure_leaves_no_partial_record`, `test_repeat_writes_no_second_record`, `test_live_store_search_and_cache_clean`, `test_record_holds_no_name_or_template` | US-API07-003 | C-API07-03 | ST-API07-003-BE-14 |


**Steps of `DeleteEmployeeDataService.execute`**

| # | Step | Depends on |
|---|---|---|
| 1 | Open one unit of work with the tenant set for row-level security (control A01, A04). | UnitOfWorkService.run, TenantScopeService.apply_tenant (EPIC-SEC-01) |
| 2 | `_find_employee`: look up by tenant, id and group through the port; none gives `EmployeeNotFoundException` (the same for unknown, other tenant, already deleted; control A04 repeat has no second effect). | EmployeeErasurePort.find |
| 3 | `_remove_data`: delete templates, the employee row and the cache entry; the vector index entry goes with the row (control A02: no template remains in live store, index or cache). | EmployeeErasurePort.remove_all, EmployeeErasureService.remove_all |
| 4 | `_write_record`: insert the deletion record with id, requester, completion time and scope; no name, no template (control A02 minimisation). | DeletionRecordRepository.add |
| 5 | Write the audit entry inside the same unit (C-API07-04); if the log store cannot be written the whole deletion fails (control A09). | DeletionAuditService.record_done |
| 6 | Commit; return the deletion record id. | UnitOfWorkService |
| 7 | `_fail`: on any error roll back every earlier write, leave no record, write the failed entry in a new short transaction, raise `SERVICE_UNAVAILABLE` (control A04). | DeletionAuditService.record_failed, base exception (EPIC-SEC-01) |


**Status: one deletion**

```mermaid
stateDiagram-v2
    [*] --> Requested
    Requested --> Refused: key, role or input check fails
    Requested --> Looking: guards passed
    Looking --> NotFound: no employee for this tenant
    Looking --> Removing: employee found
    Removing --> Recording: templates, employee, cache entry removed
    Recording --> Done: record and audit entry written, commit
    Removing --> Undone: any step fails
    Recording --> Undone: any step fails
    Undone --> [*]: failed entry written, caller gets SERVICE_UNAVAILABLE
    Refused --> [*]: refusal entry written by the guard
    NotFound --> [*]: NOT_FOUND, nothing changed
    Done --> [*]: deletion_record_id returned
```

### 6.4 Audit and security log of every deletion

The audit writer is a platform class (`AuditService` of EPIC-SEC-01). This epic owns only the entry for a deletion (contract C-API07-04) and the rule that a deletion whose entry cannot be written is undone. A port keeps the work from waiting for the platform class.

**Layer:** Back end, `libs/privacy` over the platform audit writer. **Stories:** US-API07-004.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/privacy/services/deletion_audit_service.py` | new | `DeletionAuditService`: `record_done`, `record_failed`, `_build_entry`. Action `face_data.delete`; target is the employee id by value; no name, no template; result done, refused or failed | US-API07-004 | C-API07-04 | ST-API07-004-BE-01 |
| `backend/libs/privacy/ports/audit_writer_port.py` | new | `AuditWriterPort`: `write_entry`. `AuditService.write_entry` of EPIC-SEC-01 fills it directly (technical layer is below domain, rule B3) | US-API07-004 | C-API07-04 | ST-API07-004-BE-02 |
| `backend/libs/privacy/ports/audit_writer_fakes.py` | new | `InMemoryAuditWriter`: `write_entry`. Stand-in until `AuditService` exists | US-API07-004 | C-API07-04 | ST-API07-004-BE-03 |
| `backend/libs/privacy/services/test_deletion_audit_service.py` | new | `TestDeletionAuditService`: `test_entry_has_who_what_when_result`, `test_unwritable_log_fails_the_unit` | US-API07-004 | C-API07-04 | ST-API07-004-BE-04 |
| `backend/tests/security/test_deletion_audit_log.py` | new | `TestDeletionAuditLog`: `test_done_refused_failed_each_logged`, `test_changed_entry_is_detected` | US-API07-004 | C-API07-04 | ST-API07-004-BE-05 |


**Steps of `DeletionAuditService.record_done`**

| # | Step | Depends on |
|---|---|---|
| 1 | Build the entry: actor (user id or key id with type), action `face_data.delete`, target employee id, result `done`. | DeletionAuditService._build_entry |
| 2 | Hand it to the audit writer; the entry is appended to the hash chain (control A09, A08). | AuditWriterPort.write_entry, AuditService (EPIC-SEC-01) |
| 3 | Return the entry id, or raise so that the unit of work is undone. | UnitOfWorkService |

### 6.5 Photos of checks are decoded, scored and discarded in memory

No image path exists. The decoder works on bytes in memory and a small buffer holder clears the bytes on every exit path. The proof is a set of tests, not a promise: a file-system watch during the load run, a log scan, and a socket block.

**Layer:** Back end, `libs/ml_runtime` (technical) and tests. **Stories:** US-API07-005.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/ml_runtime/services/image_decoder_service.py` | new (skeleton: `libs/ml_runtime/__init__.py` only) | `ImageDecoderService`: `decode_in_memory`. Runs inside the bounded pool (EPIC-API-09 story 002); `cv2` only here (rule B16); no file path is accepted | US-API07-005 | - | ST-API07-005-BE-01 |
| `backend/libs/ml_runtime/services/photo_buffer_service.py` | new | `PhotoBufferService`: `hold`. Context manager: clears the bytes and drops references on success, refusal, error and time-out | US-API07-005 | - | ST-API07-005-BE-02 |
| `backend/libs/ml_runtime/ports/image_decoder_port.py` | new | `ImageDecoderPort`: `decode_in_memory`. Callers (EPIC-API-02, 03, 04) use the port; tests use a fake | US-API07-005 | - | ST-API07-005-BE-03 |
| `backend/libs/ml_runtime/services/test_image_decoder_service.py` | new | `TestImageDecoderService`: `test_buffer_cleared_on_error_and_timeout`, `test_no_file_api_used` | US-API07-005 | - | ST-API07-005-BE-04 |
| `backend/tests/security/filesystem_watch_util.py` | new | `FileSystemWatch`: `start`, `changes`. Records any new file or changed size under the temp, working and swap folders during a run | US-API07-005 | - | ST-API07-005-BE-05 |
| `backend/tests/security/network_block_util.py` | new | `NetworkBlock`: `deny_outbound`, `attempts`. Fails the test when the process opens a socket to an outside address | US-API07-005 | - | ST-API07-005-BE-06 |
| `backend/tests/security/test_no_image_on_disk.py` | new | `TestNoImageOnDisk`: `test_verify_identify_liveness_inspect_leave_nothing`, `test_refused_and_failed_calls_leave_nothing`, `test_inspect_frame_logs_nothing`; `TestLogScan`: `test_pipeline_log_scan_finds_no_image_template_key`; `TestNoOutsideCall`: `test_photo_makes_no_outbound_call` | US-API07-005 | - | ST-API07-005-BE-07 |


**Steps of `ImageDecoderService.decode_in_memory`**

| # | Step | Depends on |
|---|---|---|
| 1 | Take the bytes inside `PhotoBufferService.hold` (the holder owns the only reference). | PhotoBufferService.hold |
| 2 | Check content, size and readability before decode (control A03). | ImageCheck.verify_content (EPIC-SEC-01) |
| 3 | Decode to an array in memory; downscale rule is EPIC-API-09; no temp file, no cache, no queue. | cv2 behind the port (rule B16) |
| 4 | Return the array to the caller; on any exit the holder zeroes the bytes (control A02). | PhotoBufferService.hold |
| 5 | Log only the request id and the result code; the log filter removes any image or template field (control A09). | LogMaskingService.filter (EPIC-SEC-01) |

### 6.6 Enrolment photos: same handling, checked by content

Enrolment (EPIC-API-01) and the console photo upload (EPIC-TEN-03) use the same image check and the same buffer holder as slice 6.5. The one open design point is bulk enrolment: photos must wait for the worker without being kept (TBD-API07-B10), solved here through a port.

**Layer:** Back end, `libs/employees`, `libs/queues`, tests. **Stories:** US-API07-006.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/employees/services/enrollment_service.py` | extend (file is created by EPIC-API-01 US-API01-001; this epic adds only the two guard calls) | `EnrollmentService`: `enrol_from_photos`. Calls `ImageCheck.verify_content`, then works inside `PhotoBufferService.hold`; stores template, quality figures, id and name only | US-API07-006 | - | ST-API07-006-BE-01 |
| `backend/libs/queues/ports/bulk_photo_hold_port.py` | new | `BulkPhotoHoldPort`: `hold`, `take`, `purge`. {blue}Suggested{/blue}: holds an encrypted photo for the worker for a short life (TBD-API07-B10) | US-API07-006 | - | ST-API07-006-BE-02 |
| `backend/libs/queues/ports/bulk_photo_hold_fakes.py` | new | `InMemoryBulkPhotoHold`: `hold`, `take`, `purge`. Stand-in: process inside the upload request; nothing is held | US-API07-006 | - | ST-API07-006-BE-03 |
| `backend/tests/api/test_enrol_memory_only.py` | new | `TestEnrolMemoryOnly`: `test_single_burst_and_console_upload_keep_template_only` | US-API07-006 | - | ST-API07-006-BE-04 |
| `backend/tests/security/test_enrol_image_content.py` | new | `TestEnrolImageContent`: `test_not_jpeg_png_webp_refused`, `test_oversize_and_damaged_refused_nothing_stored` | US-API07-006 | - | ST-API07-006-BE-05 |


**Steps of `EnrollmentService.enrol_from_photos (guard calls added here)`**

| # | Step | Depends on |
|---|---|---|
| 1 | Check each photo by content, not by file name or declared type (control A03). | ImageCheck.verify_content |
| 2 | Open `PhotoBufferService.hold` around decode and embed (control A02). | ImageDecoderService.decode_in_memory |
| 3 | Store template (with model version), quality figures, id and name; roll back on failure. | FaceTemplateRepository.add_versioned, UnitOfWorkService |
| 4 | Bulk job: a photo that must wait goes through `BulkPhotoHoldPort` and is purged when taken or after its short life. | BulkPhotoHoldPort (stand-in: in-request) |

### 6.7 Versioned templates, protected row by row

The template table and its repository are built by EPIC-API-01; this epic adds the model-version rule and proves the row-level protection. The vector size (128 or 512) is open (TBD-API07-B01); the HLD and Annex C use 512.

**Layer:** Back end, `libs/employees`, `libs/recognition` call, tests. **Stories:** US-API07-007.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/employees/repositories/face_template/database.py` | extend (folder is created by EPIC-API-01 US-API01-004; this epic adds two methods) | `DatabaseFaceTemplateRepository`: `add_versioned`, `select_current`. `add_versioned` refuses a row with no model version; `select_current` takes templates of the active model version only, always with the tenant filter | US-API07-007 | - | ST-API07-007-BE-01 |
| `backend/libs/employees/policies/template_version_policy.py` | new | `TemplateVersionPolicy`: `is_current`. {blue}Suggested{/blue}: an older version is never compared as if current; it stays marked | US-API07-007 | - | ST-API07-007-BE-02 |
| `backend/libs/employees/policies/test_template_version_policy.py` | new | `TestTemplateVersionPolicy`: `test_older_version_not_compared` | US-API07-007 | - | ST-API07-007-BE-03 |
| `backend/tests/api/test_template_stored_with_version.py` | new | `TestTemplateStoredWithVersion`: `test_row_has_model_version_and_no_image` | US-API07-007 | - | ST-API07-007-BE-04 |
| `backend/tests/security/test_template_row_security.py` | new | `TestTemplateRowSecurity`: `test_other_database_role_refused`, `test_rls_limits_rows_to_transaction_tenant` | US-API07-007 | - | ST-API07-007-BE-05 |


**Steps of `DatabaseFaceTemplateRepository.select_current`**

| # | Step | Depends on |
|---|---|---|
| 1 | Take the tenant from `TenantScopeService`; set it for the transaction so row-level security applies (control A01). | TenantScopeService.apply_tenant |
| 2 | Filter `is_current` and the active `embed_model_version` (control A04). | TemplateVersionPolicy.is_current |
| 3 | Return rows to the recognition port only; no presenter ever receives the vector (slice 6.8). | EPIC-API-02 vector_search port |

### 6.8 No call returns a template or a secret

One list of forbidden reply fields lives in `ForbiddenFieldPolicy`. Every presenter test and one schema walk use it, so a new reply shape that holds a template fails a test before release. The class named `TemplatePresenter` in the epic inventory is this rule, not a separate presenter, because each API epic already owns the presenter of its own reply.

**Layer:** Back end, `libs/common` policy and tests. **Stories:** US-API07-008.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/common/policies/forbidden_field_policy.py` | new (epic-specific; add to platform list of presenters rules) | `ForbiddenFieldPolicy`: `forbidden_fields`, `assert_clean`. Template, embedding, key hash, password hash, second-factor secret, token | US-API07-008 | - | ST-API07-008-BE-01 |
| `backend/libs/common/policies/test_forbidden_field_policy.py` | new | `TestForbiddenFieldPolicy`: `test_dirty_schema_fails`, `test_clean_schema_passes` | US-API07-008 | - | ST-API07-008-BE-02 |
| `backend/tests/security/test_reply_has_no_template.py` | new | `TestReplyFieldList`: `test_no_reply_schema_holds_forbidden_field`; `TestPlatformRoleTemplates`: `test_platform_roles_cannot_read_templates`. Walks the generated OpenAPI file; calls each platform route as 10001 and 10002 | US-API07-008 | - | ST-API07-008-BE-03 |
| `backend/tests/api/test_no_template_in_replies.py` | new | `TestNoTemplateInReplies`: `test_enrol_verify_identify_list_logs_reports_console` | US-API07-008 | - | ST-API07-008-BE-04 |


**Steps of `ForbiddenFieldPolicy.assert_clean`**

| # | Step | Depends on |
|---|---|---|
| 1 | Walk a response schema and its nested schemas; collect every field name (control A02). | pydantic model_json_schema |
| 2 | Fail when a name or alias is in the forbidden list. | ForbiddenFieldPolicy.forbidden_fields |
| 3 | Used by each presenter unit test and by the route walk of `TestReplyFieldList`. | tests |

### 6.9 Encryption in transit and at rest

The hosting set-up (TLS at the edge, encrypted storage) is EPIC-API-08. This epic adds a belt-and-braces check at the door of both apps, the setting for the minimum TLS version (open: TBD-API07-B02) and the proof tests.

**Layer:** Back end settings, middleware and proof tests; the set-up itself is EPIC-API-08. **Stories:** US-API07-009.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/config/transport.py` | new (folder holds `.gitkeep`; read by the settings loader of EPIC-API-08 US-API08-012) | `TransportSettings`: `min_tls_version`, `require_https`. {blue}Suggested{/blue} default `1.2` or higher until B-02 is decided; production profile refuses `require_https = false` | US-API07-009 | - | ST-API07-009-BE-01 |
| `backend/libs/access/policies/transport_policy.py` | new | `TransportPolicy`: `check_request`. Refuses a request that arrived over plain HTTP when production profile is on (forwarded protocol header from the trusted edge) | US-API07-009 | - | ST-API07-009-BE-02 |
| `backend/apps/recognition_api/middleware/https_only_middleware.py` | new | `HttpsOnlyMiddleware`: `dispatch`. Thin: one call to `TransportPolicy.check_request` | US-API07-009 | - | ST-API07-009-BE-03 |
| `backend/apps/admin_api/middleware/https_only_middleware.py` | new | `HttpsOnlyMiddleware`: `dispatch`. Same thin class for the console API (an app never imports another app, so the file is repeated; the rule is shared in `libs/access`) | US-API07-009 | - | ST-API07-009-BE-04 |
| `backend/libs/access/policies/test_transport_policy.py` | new | `TestTransportPolicy`: `test_http_refused_in_production`, `test_https_allowed` | US-API07-009 | - | ST-API07-009-BE-05 |
| `backend/tests/security/test_transport_encryption.py` | new | `TestTransportEncryption`: `test_plain_http_refused_or_redirected`, `test_old_tls_version_refused`, `test_db_cache_outside_calls_use_secure_transport` | US-API07-009 | - | ST-API07-009-BE-06 |
| `backend/tests/security/test_storage_encryption.py` | new | `TestStorageEncryption`: `test_database_backups_object_storage_encrypted`. Reads the infrastructure plan of EPIC-API-08 and the on-premise install check | US-API07-009 | - | ST-API07-009-BE-07 |


**Steps of `TransportPolicy.check_request`**

| # | Step | Depends on |
|---|---|---|
| 1 | Read the profile: outside production the check passes (local work over HTTP). | TransportSettings.require_https |
| 2 | Read the forwarded protocol set by the trusted edge; plain HTTP gives a redirect or `FORBIDDEN` in the standard body (control A02). | standard error handler (EPIC-SEC-01) |
| 3 | The minimum TLS version is enforced at the edge and probed by `TestTransportEncryption`; the app only reads and reports the setting. | TransportSettings.min_tls_version |

### 6.10 API keys are stored as hashes and compared in constant time

`KeyService` and `KeyVerificationService` are built by EPIC-SEC-01 and the key life cycle by EPIC-TEN-05. This epic only proves FR-029.3 with tests; it adds no key class.

**Layer:** Tests over platform classes. **Stories:** US-API07-010.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/tests/security/test_key_storage.py` | new | `TestKeyStorage`: `test_database_holds_hash_only`, `test_secret_shown_once_not_in_later_reply`; `TestSecretsScan`: `test_repo_images_logs_hold_no_key_or_template` | US-API07-010 | - | ST-API07-010-BE-01 |
| `backend/tests/security/test_key_timing.py` | new | `TestKeyTiming`: `test_first_and_last_character_differ_same_refusal_time` | US-API07-010 | - | ST-API07-010-BE-02 |
| `backend/tests/api/test_key_hash_stored.py` | new | `TestKeyHashStored`: `test_created_key_row_is_sha256_hash` | US-API07-010 | - | ST-API07-010-BE-03 |

### 6.11 Deletion end to end with the Employee List and the audit log

One journey over both doors. The Employee List screen is built by EPIC-TEN-02 and the Audit Log screen by EPIC-TEN-07; the journey uses them when they exist and calls the contracts directly until then.

**Layer:** Integration journey (WF-09). **Stories:** US-API07-011.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/tests/e2e/test_delete_end_to_end.py` | new | `TestDeleteEndToEnd`: `test_delete_both_ways_then_verify_and_identify`, `test_audit_entry_has_no_template_or_photo`, `test_deactivated_employee_is_not_a_deletion` | US-API07-011 | C-API07-01, C-API07-02 | ST-API07-011-IN-01 |
| `frontend/tests/e2e/wf-09-delete-employee.spec.ts` | new (folder exists, empty; owned by EPIC-TEN-02 if its journey is written first) | Playwright journey WF-09: Employee List, Delete face data, confirm, toast 'Face data deleted', audit entry; skipped with a clear message until EPIC-TEN-02 is built | US-API07-011 | C-API07-02 | ST-API07-011-IN-02 |

### 6.12 What Phase 1 does not include; compliance questions stay open

The compliance work of FR-030.2 is a later phase. Four ports are named so a later epic can plug in, but no route, table or screen is built now (AC-API-07-17). The library `libs/dpdp` is not created.

**Layer:** Ports by name only, tests. **Stories:** US-API07-012.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/privacy/ports/dpdp_roadmap_port.py` | new | `ConsentRecorderPort`: `record`; `RetentionPolicyPort`: `period_for`; `DeletionCertificatePort`: `issue`; `DataExportPort`: `export_for`. Protocols only, no implementation and no caller (TBD-Future). Stand-in: none needed; the routes simply do not exist | US-API07-012 | - | ST-API07-012-BE-01 |
| `backend/tests/security/test_phase_one_boundary.py` | new | `TestPhaseOneBoundary`: `test_no_compliance_routes_or_screens`, `test_no_consent_table_in_use`; `TestNoComplianceClaim`: `test_no_claim_in_documents_or_replies`. Compares the route list with a written list; searches documents and replies for claims of compliance or certification | US-API07-012 | - | ST-API07-012-IN-01 |
| `backend/tests/api/test_q015_on_file.py` | new | `TestQ015OnFile`: `test_planning_blocked_without_written_answer`. {blue}Suggested{/blue}: reads `docs/privacy/Q-015-answer.md`; fails the planning check when absent | US-API07-012 | - | ST-API07-012-IN-02 |

### 6.13 Privacy demonstration pack for ABC

A script gathers the reports of the stories named in AC-API-07-16 into one pack for ABC. It is a collection of evidence, not a claim of legal compliance.

**Layer:** Script and document. **Stories:** US-API07-013.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/scripts/build_privacy_pack.py` | new (the folder holds `check_structure.py` only) | `PrivacyPackBuilder`: `collect_reports`, `render`. Reads the test results of deletion (AC-API-07-01 to 04), memory-only (07 to 09) and template-only (10 to 15); stops when a proof failed | US-API07-013 | - | ST-API07-013-IN-01 |
| `backend/tests/e2e/test_privacy_pack.py` | new | `TestPrivacyPack`: `test_pack_lists_all_proofs`, `test_failed_proof_stops_the_pack` | US-API07-013 | - | ST-API07-013-IN-02 |

### 6.Z Story to slice map

| Story | Name | Slice | Sub-tasks | Story criteria served |
|---|---|---|---|---|
| US-API07-001 | Delete an employee's face data from a device call | 6.1 | ST-API07-001-BE-01, ST-API07-001-BE-02, ST-API07-001-BE-03, ST-API07-001-BE-04, ST-API07-001-BE-05, ST-API07-001-BE-06, ST-API07-001-BE-07, ST-API07-001-BE-08, ST-API07-001-BE-09 | AC-API07-001-01, AC-API07-001-02, AC-API07-001-03, AC-API07-001-04, AC-API07-001-05, AC-API07-001-06 |
| US-API07-002 | Delete an employee's face data from the console | 6.2 | ST-API07-002-BE-01, ST-API07-002-BE-02, ST-API07-002-BE-03, ST-API07-002-BE-04, ST-API07-002-BE-05, ST-API07-002-BE-06 | AC-API07-002-01, AC-API07-002-02, AC-API07-002-03 |
| US-API07-003 | Deletion service: all-or-nothing removal and deletion record | 6.3 | ST-API07-003-BE-01, ST-API07-003-BE-02, ST-API07-003-BE-03, ST-API07-003-BE-04, ST-API07-003-BE-05, ST-API07-003-BE-06, ST-API07-003-BE-07, ST-API07-003-BE-08, ST-API07-003-BE-09, ST-API07-003-BE-10, ST-API07-003-BE-11, ST-API07-003-BE-12, ST-API07-003-BE-13, ST-API07-003-BE-14 | AC-API07-003-01, AC-API07-003-02, AC-API07-003-03, AC-API07-003-04, AC-API07-003-05 |
| US-API07-004 | Record every deletion in the audit and security logs | 6.4 | ST-API07-004-BE-01, ST-API07-004-BE-02, ST-API07-004-BE-03, ST-API07-004-BE-04, ST-API07-004-BE-05 | AC-API07-004-01, AC-API07-004-02 |
| US-API07-005 | Photos of checks are decoded, scored and discarded in memory | 6.5 | ST-API07-005-BE-01, ST-API07-005-BE-02, ST-API07-005-BE-03, ST-API07-005-BE-04, ST-API07-005-BE-05, ST-API07-005-BE-06, ST-API07-005-BE-07 | AC-API07-005-01, AC-API07-005-02, AC-API07-005-03, AC-API07-005-04, AC-API07-005-05 |
| US-API07-006 | Enrolment photos are handled the same way and checked by content | 6.6 | ST-API07-006-BE-01, ST-API07-006-BE-02, ST-API07-006-BE-03, ST-API07-006-BE-04, ST-API07-006-BE-05 | AC-API07-006-01, AC-API07-006-02 |
| US-API07-007 | Store only versioned templates, protected row by row | 6.7 | ST-API07-007-BE-01, ST-API07-007-BE-02, ST-API07-007-BE-03, ST-API07-007-BE-04, ST-API07-007-BE-05 | AC-API07-007-01, AC-API07-007-02, AC-API07-007-03 |
| US-API07-008 | No call returns a template or a secret | 6.8 | ST-API07-008-BE-01, ST-API07-008-BE-02, ST-API07-008-BE-03, ST-API07-008-BE-04 | AC-API07-008-01, AC-API07-008-02, AC-API07-008-03 |
| US-API07-009 | Encryption in transit and at rest | 6.9 | ST-API07-009-BE-01, ST-API07-009-BE-02, ST-API07-009-BE-03, ST-API07-009-BE-04, ST-API07-009-BE-05, ST-API07-009-BE-06, ST-API07-009-BE-07 | AC-API07-009-01, AC-API07-009-02, AC-API07-009-03, AC-API07-009-04 |
| US-API07-010 | API keys are stored as hashes and compared in constant time | 6.10 | ST-API07-010-BE-01, ST-API07-010-BE-02, ST-API07-010-BE-03 | AC-API07-010-01, AC-API07-010-02, AC-API07-010-03 |
| US-API07-011 | Check the deletion end to end with the Employee List and the audit log | 6.11 | ST-API07-011-IN-01, ST-API07-011-IN-02 | AC-API07-011-01 |
| US-API07-012 | State what Phase 1 does not include and keep the compliance questions open | 6.12 | ST-API07-012-BE-01, ST-API07-012-IN-01, ST-API07-012-IN-02 | AC-API07-012-01, AC-API07-012-02, AC-API07-012-03, AC-API07-012-04 |
| US-API07-013 | Privacy demonstration pack for ABC | 6.13 | ST-API07-013-IN-01, ST-API07-013-IN-02 | AC-API07-013-01 |

## 7. Contract ownership

Contract tables are not repeated; they are in `stories.json` and the stories document. One owner per contract.

| Contract | Route or call | Owner | Slice | Sub-task |
|---|---|---|---|---|
| C-API07-01 | DELETE /v1/faces/{external_user_id} | This epic (US-API07-001) | 6.1 | ST-API07-001-BE-01 |
| C-API07-02 | DELETE /admin/v1/employees/{employee_id} | Owned by EPIC-TEN-02 C-TEN02-04; reference-only here (stand-in: `delete_employee` function in slice 6.2 with the same name TEN-02 will keep) | 6.2 | ST-API07-002-BE-01 |
| C-API07-03 | CALL libs/privacy: delete_employee_data(tenant, external_user_id, group_id, requested_by) | This epic (US-API07-003) | 6.3 | ST-API07-003-BE-01 |
| C-API07-04 | CALL libs/audit: write_entry(actor, action, target, result) | This epic (US-API07-004) | 6.4 | ST-API07-004-BE-01 |

C-API07-03 and C-API07-04 are calls between server parts, written as contracts so each has one owner and a contract test (C cases).

## 7a. Security controls (OWASP control table)

One row per control, grouped by code. Codes are an internal tag of the secure coding baseline; this is not a statement of compliance or certification. `Reuse` rows name the platform class and its epic (EPIC-SEC-01 unless stated); the sub-task is the row of this LLD that wires or proves the control.

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | Refuse a request with no, wrong or revoked key; nothing deleted | US-API07-001 / C-API07-01 | ApiKeyAuthenticationService.authenticate | ST-API07-001-BE-08 | AC-SEC-API-07-01 | Reuse ApiKeyAuthenticationService (EPIC-SEC-01) |
| A09 | The refused call writes a security-log entry | US-API07-001 / C-API07-01 | AuditService.write_entry | ST-API07-001-BE-08 | AC-SEC-API-07-01 | Reuse AuditService (EPIC-SEC-01) |
| A01 | Tenant comes from the key; another tenant's id gives NOT_FOUND | US-API07-001 / C-API07-01 | TenantScopeService.resolve_tenant | ST-API07-001-BE-08 | AC-SEC-API-07-02 | Reuse TenantScopeService (EPIC-SEC-01) |
| A01 | Role check on the route itself: a Viewer is refused on a direct call | US-API07-002 / C-API07-02 | RolePermissionPolicy.is_allowed | ST-API07-002-BE-04 | AC-SEC-API-07-03 | Reuse RolePermissionPolicy (EPIC-SEC-01); rows added here |
| A01 | {blue}Platform Super Admin and Platform Support are refused (suggested, B-05){/blue} | US-API07-002 / C-API07-02 | RolePermissionPolicy.is_allowed | ST-API07-002-BE-06 | AC-SEC-API-07-04 | {blue}Reuse RolePermissionPolicy (EPIC-SEC-01); rows added here{/blue} |
| A01 | A platform role has no permission to read a template | US-API07-008 | RolePermissionPolicy.is_allowed | ST-API07-008-BE-03 | AC-SEC-API-07-15 | Reuse RolePermissionPolicy (EPIC-SEC-01) |
| A01 | Row-level security limits template rows to the tenant of the transaction | US-API07-007 | DatabaseFaceTemplateRepository.select_current | ST-API07-007-BE-01 | AC-SEC-API-07-20 | Reuse row-level security of EPIC-SEC-01; method extended here |
| A02 | Only the template is stored; a database role other than the service role is refused | US-API07-007 | TestTemplateRowSecurity.test_other_database_role_refused | ST-API07-007-BE-05 | AC-SEC-API-07-20 | Reuse migration 0006 grants (EPIC-SEC-01); proved here |
| A02 | Deletion leaves no template or key in live store, index or cache; backups expire in 7 days | US-API07-003 / C-API07-03 | EmployeeErasureService.remove_all | ST-API07-003-BE-05 | AC-SEC-API-07-08 | New |
| A02 | The deletion record holds only id, requester, time and scope | US-API07-003 / C-API07-03 | DatabaseDeletionRecordRepository.add | ST-API07-003-BE-09 | AC-SEC-API-07-10 | New |
| A02 | The decoder keeps no image on disk; the buffer is cleared on every exit | US-API07-005 | ImageDecoderService.decode_in_memory | ST-API07-005-BE-01 | AC-SEC-API-07-12 | New |
| A02 | No image, template, key, password, code or token in a log or error | US-API07-005 | LogMaskingService.filter | ST-API07-005-BE-07 | AC-SEC-API-07-13 | Reuse LogMaskingService (EPIC-SEC-01) |
| A09 | The log scan of the pipeline finds no image, template or key | US-API07-005 | TestLogScan.test_pipeline_log_scan_finds_no_image_template_key | ST-API07-005-BE-07 | AC-SEC-API-07-13 | New (test) |
| A02 | No reply shape holds a template, key hash, password hash or second-factor secret | US-API07-008 | ForbiddenFieldPolicy.assert_clean | ST-API07-008-BE-01 | AC-SEC-API-07-16 | New (add to platform presenters rules) |
| A02 | Plain HTTP is refused or redirected; secure transport to database, cache and outside calls | US-API07-009 | HttpsOnlyMiddleware.dispatch | ST-API07-009-BE-03 | AC-SEC-API-07-17 | New (edge set-up is EPIC-API-08) |
| A02 | Database, backups and object storage are encrypted at rest | US-API07-009 | TestStorageEncryption.test_database_backups_object_storage_encrypted | ST-API07-009-BE-07 | AC-SEC-API-07-18 | Reuse Container and infrastructure settings (EPIC-SEC-01); built in EPIC-API-08 |
| A02 | Keys are stored only as hashes; no key, secret or template in repository, images or logs | US-API07-010 | KeyService.create | ST-API07-010-BE-01 | AC-SEC-API-07-19 | Reuse KeyService (EPIC-SEC-01, EPIC-TEN-05) |
| A02 | {blue}No consent table is in use in Phase 1{/blue} | US-API07-012 | TestPhaseOneBoundary.test_no_consent_table_in_use | ST-API07-012-IN-01 | AC-SEC-API-07-23 | {blue}New (test){/blue} |
| A03 | Ids checked for length and characters; hostile text treated as text; field named in the refusal | US-API07-001 / C-API07-01 | DeleteFaceRequestSchema.check_external_user_id | ST-API07-001-BE-02 | AC-SEC-API-07-05 | New (rule in IdentifierFormatPolicy); schema pattern of EPIC-SEC-01 |
| A03 | Image is checked by content (JPEG, PNG, WebP), size and readability, not by name | US-API07-006 | ImageCheck.verify_content | ST-API07-006-BE-05 | AC-SEC-API-07-11 | Reuse ImageCheck (EPIC-SEC-01) |
| A04 | All-or-nothing deletion: every earlier write undone on failure; no record left | US-API07-003 / C-API07-03 | DeleteEmployeeDataService.execute | ST-API07-003-BE-01 | AC-SEC-API-07-06 | New (uses UnitOfWorkService of EPIC-SEC-01) |
| A04 | {blue}A repeated delete answers NOT_FOUND and writes no second record{/blue} | US-API07-003 / C-API07-03 | DeleteEmployeeDataService._find_employee | ST-API07-003-BE-01 | AC-SEC-API-07-07 | {blue}New{/blue} |
| A04 | {blue}An older model version is never compared as if current{/blue} | US-API07-007 | TemplateVersionPolicy.is_current | ST-API07-007-BE-02 | AC-SEC-API-07-21 | {blue}New{/blue} |
| A05 | N/A | - | N/A | - | - | No criterion of this epic names a setting, header or default; the closed production profile and error body are EPIC-SEC-01 and EPIC-API-08 (AC-SEC-API-08-05) |
| A06 | N/A | - | N/A | - | - | This epic adds no library; versions are checked by the dependency audit of EPIC-SEC-01 (AC-SEC-PLT-31, 32) |
| A07 | N/A | - | N/A | - | - | Sign-in and session are EPIC-LGN-01; this epic only needs a valid key or session (guards of A01) |
| A08 | Audit entry is append-only and hash-chained; a changed entry is detected | US-API07-004 / C-API07-04 | AuditService.verify_chain | ST-API07-004-BE-05 | AC-SEC-API-07-09 | Reuse AuditService (EPIC-SEC-01) |
| A09 | Deletion, refused deletion and failed deletion each write an entry (who, what, when, result) | US-API07-004 / C-API07-04 | DeletionAuditService.record_done | ST-API07-004-BE-01 | AC-SEC-API-07-09 | New (entry shape); writer is reused |
| A09 | {blue}No claim of legal compliance or certification in any Phase 1 document, screen or reply{/blue} | US-API07-012 | TestNoComplianceClaim.test_no_claim_in_documents_or_replies | ST-API07-012-IN-01 | AC-SEC-API-07-22 | {blue}New (test){/blue} |
| A10 | {blue}A photo is never sent to an outside system; the models run inside the service{/blue} | US-API07-005 | TestNoOutsideCall.test_photo_makes_no_outbound_call | ST-API07-005-BE-07 | AC-SEC-API-07-14 | {blue}New (test){/blue} |

## 8. Integration and Dependencies

### 8.1 What this epic needs from others

| Needs | From (epic) | Status | Where used | How reached | Stand-in until it exists |
|---|---|---|---|---|---|
| Key guard, tenant filter, role policy, unit of work, audit writer, log filter, image check | EPIC-SEC-01 | INTERNAL-CONFIRMED (LLD in parallel) | 6.1 to 6.9 | Public door of `libs.access`, `libs.audit`, `libs.database`, `libs.observability`, `libs.ml_runtime` | Fakes in `*_fakes.py`; `InMemoryAuditWriter` |
| Employee List button, dialog, toast (WF-09) | EPIC-TEN-02 | INTERNAL-CONFIRMED | 6.2, 6.11 | Console route C-TEN02-04 | Function `delete_employee` of slice 6.2 |
| Audit Log screen reads the entry | EPIC-TEN-07 | INTERNAL-CONFIRMED | 6.4, 6.11 | Reads `admin_audit_log` | Direct table read in the journey test |
| Key life cycle and hashing | EPIC-TEN-05 | INTERNAL-CONFIRMED | 6.10 | `KeyService` | Tests wait; none needed to build |
| Tables `employees`, `face_templates`, repositories, enrolment | EPIC-API-01 | INTERNAL-CONFIRMED | 6.3, 6.6, 6.7 | Repositories through `libs.employees` | `InMemoryEmployeeErasure` |
| Verify and identify answer `USER_NOT_ENROLLED` after deletion | EPIC-API-02 | INTERNAL-CONFIRMED | 6.11 | Public calls | Journey checks only when built |
| Envelope, error body, reason codes | EPIC-API-05 | INTERNAL-CONFIRMED | 6.1, 6.2 | Presenters | Envelope helper in SEC-01 handler |
| TLS, encryption at rest, secret handling | EPIC-API-08 | INTERNAL-CONFIRMED | 6.9 | Infrastructure plan | Test reads the plan file when it exists |
| Cache key builder | EPIC-API-08 (C-API08-04) | INTERNAL-CONFIRMED | 6.3 | `libs.cache` | Private helper `_drop_cache_entry` builds `<tenant>:employee:<id>` until it exists |
| Tenant offboarding uses the deletion service | EPIC-PLT-01 | INTERNAL-CONFIRMED | 6.3 | `libs.privacy` door | - |
| KMS or disk encryption | Hosting (EXTERNAL-CONFIRMED) | Provider assumed AWS until Q-011 | 6.9 | Infrastructure settings | Plan test marked 'assumed' |

### 8.2 What other epics need from this one

| Epic | Needs | What this epic gives | Slice |
|---|---|---|---|
| EPIC-TEN-02 | Server rules and call behind Delete face data | `DeleteEmployeeDataService` and the permission rows | 6.2, 6.3 |
| EPIC-PLT-01 | Shared deletion service for tenant offboarding | `libs.privacy` door (which data and when is PLT-01's matter) | 6.3 |
| EPIC-TEN-07 | The deletion entry | Action `face_data.delete`, no template in the entry | 6.4 |
| EPIC-API-01, 02, 03, 04 | Memory-only photo handling, versioned templates | `ImageDecoderPort`, `PhotoBufferService`, `TemplateVersionPolicy` | 6.5, 6.6, 6.7 |
| All API epics | No template or secret in any reply | `ForbiddenFieldPolicy` | 6.8 |
| EPIC-API-08 | Proof of encryption and key handling | Proof tests, `TransportSettings` | 6.9, 6.10 |
| EPIC-API-09 | Acceptance proof of privacy rules (FR-045.2) | Privacy test set, privacy pack | 6.5, 6.8, 6.13 |

### 8.3 TBD references, ports and stand-ins

Every TBD of the stories and every TBD-Future of the epic is listed. A port is a named interface; the stand-in lets work go on. Nothing here blocks the build.

| TBD | What is open | Port or setting (named interface) | Stand-in | Resolved when |
|---|---|---|---|---|
| TBD-API07-B04 | Key scope allowed to delete (B-04) | `RolePermissionPolicy` row `face_data.delete` | {blue}Administrator-scope key and Tenant Admin only{/blue} | ABC answers B-04 |
| TBD-API07-B08 | Erasure of log rows by this call (B-08) | Optional `scope` value on the deletion request; `scope` column exists in `deletion_records` | Request carries no `scope`; value is stored as 'templates'; logs keep id by value | ABC decides Annex C open point 3 |
| TBD-API07-B09 | `deletion_records` built in Phase 1 (B-09) | Migration 0009 | Built in Phase 1 (the HLD list says Phase 3) | Structure and HLD list corrected |
| TBD-API07-B06 | Audit actor for a key-based deletion (B-06) | `AuditWriterPort.write_entry(actor, actor_type, ...)` | Actor is the key id with `actor_type = key` | Annex C `admin_audit_log` column decided |
| TBD-API07-B11 | Test method for 'not written to disk' (B-11) | `FileSystemWatch`, `NetworkBlock` test helpers | File-system watch during the load run plus code review of the image path | Test method accepted |
| TBD-API07-B10 | How bulk photos wait for the worker (B-10) | `BulkPhotoHoldPort` | `InMemoryBulkPhotoHold`: process inside the upload request | ABC and HLD G.1-04 answered |
| TBD-API07-B01 | 128 or 512 numbers (B-01) | `embed_dimension` read from the model setting, not hard-coded | 512 (HLD 12.3, Annex C); the FRD wording is corrected | FRD corrected |
| TBD-API07-B02 | Minimum TLS version (B-02) | `TransportSettings.min_tls_version` | {blue}1.2 or higher until decided{/blue} | ABC checks the terminal (OI-002) |
| TBD-Future (FR-030.2) | Consent, retention per tenant, deletion certificate, data export, data events record | `ConsentRecorderPort`, `RetentionPolicyPort`, `DeletionCertificatePort`, `DataExportPort` in `dpdp_roadmap_port.py` | None: no route, table or screen exists | ABC answers Q-015 and legal review (OI-003); later compliance epic |

### 8.4 Risks

| Risk | Effect | Handling in the design |
|---|---|---|
| Legal position under the Act is not confirmed (Q-015) | Features may be needed before go-live | Ports named; planning blocked until the written answer is on file (`TestQ015OnFile`) |
| Template stored as a plain vector for search | Someone with database access could read it | Row-level security, least-privilege role, encryption at rest, audit; proved by slice 6.7 tests |
| {blue}Restore from backup brings a deleted employee back{/blue} | Deleted data reappears | {blue}Deletion records are kept; a restore step re-runs them (design question Q7){/blue} |
| Bulk photos wait for the worker | Photos held longer than 'in memory only' | `BulkPhotoHoldPort` with stand-in that holds nothing |
| Allowance of 40 hours for 13 stories is small (stories observation) | Proof tests may slip | Proof tests are listed as sub-tasks of their own so they can be moved to the Testing line |

## 9. Build order

By dependency, not by story number. Sprint allocation comes at sprint planning.

| Step | Build | Stories | Needs first |
|---|---|---|---|
| 1 | Migration 0009, `DeletionRecordModel`, repository | US-API07-003 | Migration 0006 (EPIC-SEC-01) |
| 2 | Ports, fakes and `IdentifierFormatPolicy` | US-API07-003, 004, 001 | - |
| 3 | `EmployeeErasureService`, adapter, `DeleteEmployeeDataService` | US-API07-003 | Step 1, 2; employees repositories (EPIC-API-01) |
| 4 | `DeletionAuditService` | US-API07-004 | Step 2; `AuditService` (or fake) |
| 5 | Device door and console door | US-API07-001, 002 | Step 3, 4; guards of EPIC-SEC-01 |
| 6 | Image decoder, buffer holder, bulk hold port | US-API07-005, 006 | `ml_runtime` bounded pool (EPIC-API-09) |
| 7 | Template version rule, forbidden field policy | US-API07-007, 008 | Repositories of EPIC-API-01 |
| 8 | Transport settings, policy, middleware | US-API07-009 | Settings loader (EPIC-API-08) |
| 9 | Security and proof tests, key tests | US-API07-005 to 010 | Steps 1 to 8 |
| 10 | End-to-end journey, boundary tests, privacy pack | US-API07-011, 012, 013 | Everything above; EPIC-TEN-02 for the screen part |

## 10. Test plan summary

Counts are taken from the test plans of the 13 stories (`TC-API07-nnn-<letter>nn`). Every AC-SEC criterion of section 7a has an S case; the S cases of this epic stand in for the OWASP suite until it exists.

| Type | Letter | Tool | Count | Source of the count | Result folder |
|---|---|---|---|---|---|
| Unit (back end) | J | pytest | 15 | Stories' test plans (the stories say Jest unit; read as pytest unit) | docs/releases/R<n>/sprints/S<nn>/test-results/unit-backend/ |
| API | P | pytest + httpx | 19 | Stories' test plans | .../test-results/api-pytest/ |
| End to end | E | pytest e2e; Playwright for console journeys | 4 | Stories' test plans | .../test-results/e2e/ |
| Contract | C | pytest contract tests | 9 | Stories' test plans | .../test-results/api-pytest/ |
| Security | S | pytest (tests/security) | 23 | Stories' test plans; each AC-SEC criterion of section 7a has one S case | .../test-results/security/ |
| UX per screen state | UX | Playwright | 0 | No screen in this epic | - |

Total cases in the stories' test plans: **70**. The dedicated OWASP, negative-case and performance suites (letters O, N, F) are listed by name once their skills exist; until then the S cases of section 7a stand in.

| Story | J | P | E | C | S | Total |
|---|---|---|---|---|---|---|
| US-API07-001 | 3 | 3 | 0 | 2 | 3 | 11 |
| US-API07-002 | 1 | 1 | 0 | 2 | 2 | 6 |
| US-API07-003 | 1 | 1 | 0 | 2 | 4 | 8 |
| US-API07-004 | 1 | 1 | 0 | 1 | 1 | 4 |
| US-API07-005 | 2 | 2 | 0 | 0 | 3 | 7 |
| US-API07-006 | 1 | 1 | 0 | 0 | 1 | 3 |
| US-API07-007 | 1 | 1 | 0 | 0 | 2 | 4 |
| US-API07-008 | 1 | 1 | 0 | 0 | 2 | 4 |
| US-API07-009 | 2 | 2 | 0 | 0 | 2 | 6 |
| US-API07-010 | 2 | 2 | 0 | 0 | 1 | 5 |
| US-API07-011 | 0 | 1 | 1 | 2 | 0 | 4 |
| US-API07-012 | 0 | 2 | 2 | 0 | 2 | 6 |
| US-API07-013 | 0 | 1 | 1 | 0 | 0 | 2 |

**Journeys.** WF-09 (Delete an employee's data) is crossed by slices 6.2 and 6.11 (E cases of story 011). IT journeys: none named in the stories; the end-to-end journey of story 011 is `TestDeleteEndToEnd`.

**Where each type lives.** J beside the code (`libs/privacy/services/test_*.py`), P in `backend/tests/api`, E in `backend/tests/e2e` and `frontend/tests/e2e`, C as contract checks in `TestDeleteFaceContract` and the contract cases of stories 003 and 004, S in `backend/tests/security`. No UX case: no screen.

## 11. Open points with a suggested answer

From Appendix B of the epic and the design questions met while writing this LLD. The answer is Suggested; the owner decides.

| No. | Point | Suggested answer |
|---|---|---|
| B-01 | FR-029.1 says 128 numbers; HLD and Annex C say 512. | {blue}Correct the FRD to a fixed-size vector marked with the model version; the code reads the size from the model setting.{/blue} |
| B-02 | TLS 1.3 (FRD) against TLS 1.2 or higher (HLD, baseline). | {blue}Decide the minimum after checking the terminal (OI-002); until then `TransportSettings.min_tls_version = 1.2`.{/blue} |
| B-03 | AES-256 is not named in HLD 11; who sets up disk encryption on-premise. | {blue}Name AES-256 in HLD 11 and state the owner in the install guide.{/blue} |
| B-04 | Which key scope may call device delete. | {blue}Administrator-scope keys and Tenant Admin sessions only.{/blue} |
| B-05 | Platform users deleting a tenant's employee data. | {blue}Refuse (they work at tenant level only).{/blue} |
| B-06 | Audit actor when a key, not a user, deletes. | {blue}Actor is the key id with an `actor_type` column.{/blue} |
| B-07 | 'At once' against queued job and 7-day backups. | {blue}Removed from live data, index and cache at once; gone from backups when they expire; tell the tenant.{/blue} |
| B-08 | Erasure of log rows by this call. | {blue}Not by this call in Phase 1; logs keep the id by value until their retention ends.{/blue} |
| B-09 | `deletion_records` listed under Phase 3. | {blue}Build in Phase 1; certificate stays later.{/blue} |
| B-10 | Bulk photos waiting for the worker. | {blue}Process inside the upload request, or hold encrypted with a short life behind `BulkPhotoHoldPort`; answer HLD G.1-04 as 'templates only'.{/blue} |
| B-11 | Test method for 'not written to disk'. | {blue}File-system watch during the load run plus review of the image path.{/blue} |
| B-12 | Restore from backup brings back a deleted employee. | {blue}Keep deletion records and re-run them after a restore; add to the restore drill (HLD 7.10).{/blue} |
| B-13 to B-15 | Phase name for compliance, GDPR, interim consent rule. | {blue}Wait for Q-015; one phase name in all documents.{/blue} |
| Q1 (design) | C-API07-02 route is owned by EPIC-TEN-02 but story 002 owns the guards. Who writes the route function first? | {blue}This LLD adds `delete_employee` as a stand-in with a fixed function name; EPIC-TEN-02 takes the file over.{/blue} |
| Q2 (design) | `EmployeeNotFoundException` and `ImageDecoder` are 'existing (POC)' in the epic but absent from this skeleton. | {blue}Treat as new here; confirm the proof of concept is not meant to be copied.{/blue} |
| Q3 (design) | Two domain libraries cannot import each other, so `privacy` reaches `employees` through a port filled in `libs/pipeline`. | {blue}Accept the adapter in `libs/pipeline`; the alternative is to move the deletion service into `libs/employees`.{/blue} |
| Q4 (design) | `HttpsOnlyMiddleware` is repeated in two apps because an app may not import another app. | {blue}Accept the repetition (thin class, rule in `libs/access`).{/blue} |
| Q5 (design) | `ForbiddenFieldPolicy` is added to the platform list. | {blue}EPIC-SEC-01 to adopt it in its presenters rule.{/blue} |
| Q6 (design) | Failed-deletion entry is written after the rollback in a new transaction; if that write also fails only the application log keeps it. | {blue}Accept; alert on the metric `privacy_failed_entry_unwritten`.{/blue} |
| Q7 (design) | Restore re-run of deletion records is not in any story. | {blue}Add a command `replay_deletions_command.py` in a later story when B-12 is decided.{/blue} |

## 12. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the epic LLD (pass 1, no pseudo-code). |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.
