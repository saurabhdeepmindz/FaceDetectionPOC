# LLD EPIC-TEN-03 Employee photo upload (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the FRD, the HLD or a workflow, or agreed. Paths are relative to `source-code/`. State words: keep (exists, unchanged), extend (exists, we add to it), replace, new.

## 1. Purpose, scope, status

This is the Low-Level Design of **EPIC-TEN-03 Employee photo upload**: the Tenant Admin screen TEN-10 (WF-10) where one employee is enrolled with a photo, or many are enrolled from photos and a list, with a result report; plus the replacement of a photo. Photos are processed in memory and never kept. The quality and live-person gate itself belongs to EPIC-API-01 and EPIC-API-03; this epic calls it.

| Item | Count or value |
|---|---|
| Stories | 11 (4 back end US-TEN03-001 to 004, 4 front end 005 to 008, 3 integration and test 009 to 011) |
| Contracts | 4 (C-TEN03-01 to C-TEN03-04), all owned here; none is reference-only |
| Screens | 1 (TEN-10) with 3 drawn states (main with two tabs, upload in progress, large upload) and 3 suggested states (single result, Viewer, suspended message) |
| Slices | 9 (6.1 to 6.9) over one foundation list (6.0) |
| Sub-tasks reserved | 75 (back end 51, front end 19, integration 5) |
| Files in the slice tables | 73 |
| Classes and components named | 58 |
| Security criteria | 13 AC-SEC-TEN-10-nn, all in section 7a |
| Sources and versions | Epic EPIC-TEN-03 v0.1; stories v0.1 (5 Dec 2026); HLD v0.9 (Annex C, D, G); secure coding baseline v0.1; Project Structure v0.2; HF mock-up HF-TEN-10-employee-photo-upload.html (5 Dec 2026) |
| Status | Draft v0.1, pass 1 (document only; no pseudo-code files yet) |

**Test-letter note (said once).** The letter **J** means a unit test: pytest for the back end, Vitest for the front end. P is a pytest API test, E a Playwright journey, C a contract check, S a security test, UX a screen-state check.

## 2. Approach in plain words

- **Reuse first.** Guards, validation rules, idempotency, upload size guard, audit, error body and log masking are EPIC-SEC-01 classes. Used by name, never copied. The pipeline (quality gate, live-person, template) is EPIC-API-01 and EPIC-API-03 and is reached through `QualityGatePort`.

- **One pipeline, two doors.** The console and the device API call the same pipeline service (B-09, suggested). This epic adds only the console door and its transaction (employee, face record and audit entry together).

- **Photos are never kept.** A photo lives in the request memory (single) or in a short-lived encrypted staging slot (bulk, see D-01); it is deleted when its row is processed. No log line, queue message, error body or report holds it.

- **Thin routers.** `photo_upload_router.py` and `jobs_router.py`: route, guard, schema, one service call.

- **Small classes.** Single enrolment, bulk start, one bulk row, job state and report are four services. No class passes 250 lines; no method passes 30.

- **One owner per contract.** C-TEN03-01 to 04 are built here. The gate, the group list, the queue and the worker runtime are reached through ports with stand-ins (section 8).

- **One row, one transaction.** In a bulk job every row commits on its own: a failing photo is refused with a reason and never leaves a half record.

- **Assume, never block.** Anything owned by a later or parallel epic is a named port with a stand-in.

## 3. Reuse and change register

Platform items come from EPIC-SEC-01 (its LLD is written in parallel; class names are those of its epic section 9c; method names are placeholders, point D-08). Items built first by EPIC-TEN-02 are marked.

### 3.1 Platform items (reused, not redesigned)

| Item (platform class) | Epic | Action here | Used by |
|---|---|---|---|
| Session and role guards of the console API; SessionAuthenticationService.authenticate | EPIC-SEC-01 | Reuse | All routes (A01, A07) |
| TenantScopeService.scope_for | EPIC-SEC-01 | Reuse | Repositories, group and job reads |
| RolePermissionPolicy.is_allowed | EPIC-SEC-01 | Reuse; extend with employees.enrol (data only) | ST-TEN03-001-BE-09 |
| Idempotency helper IdempotencyService.run_once (Idempotency-Key header, repeat gives the first result) | EPIC-SEC-01 (libs/database) | Reuse | Single, replace, bulk start |
| UnitOfWork.begin | EPIC-SEC-01 | Reuse | EnrollmentService, BulkRowService, BulkJobService |
| AuditService.record | EPIC-SEC-01 | Reuse | Single, replace, bulk start and end |
| BodySizeMiddleware.dispatch (413 above the limit) | EPIC-SEC-01 | Reuse; per-route limits added | ST-TEN03-001-BE-11 |
| RateLimitService.check | EPIC-SEC-01 | Reuse | Upload routes (AC-SEC-TEN-10-06) |
| ImageCheck (content, size and decode check; image not stored) in libs/ml_runtime | EPIC-SEC-01 (extends the POC check) | Reuse | PhotoValidationService |
| NoStoreMiddleware, LogMaskingFilter, base exception handler, request schema rules, presenter rule | EPIC-SEC-01 | Reuse | All replies |
| Queue job contracts (plain JSON, no pickle): JobQueuePort.enqueue | EPIC-SEC-01 (libs/queues) | Reuse; add job name J4 and the BulkEnrolJob contract | ST-TEN03-003-BE-14 |
| Dependency scan and lock file gates | EPIC-SEC-01 | Reuse | US-TEN03-010 |

### 3.2 Domain items (this epic)

| Item | Exists today (checked with ls, 5 Dec 2026) | Action |
|---|---|---|
| backend/apps/admin_api/routers/employees/employees_router.py | Yes (skeleton); extended by EPIC-TEN-02 | Keep; not touched here |
| backend/apps/admin_api/routers/employees/photo_upload_router.py, jobs_router.py | No | New |
| backend/apps/worker/main.py | Yes: skeleton | Extend (register the task) |
| backend/apps/worker/tasks/ | No folder | New: bulk_enrol_task.py |
| backend/libs/employees (services, repositories, ports, errors, policies, models) | Only `__init__.py`; the folders are created by EPIC-TEN-02 | Extend and add |
| backend/libs/{cache,queues,database,audit,access,ml_runtime,pipeline,privacy} | Yes: skeleton `__init__.py` only | Keep; used through their public door (B17). libs/cache gets EphemeralBlobService; libs/queues gets the J4 contract (both small additions, EPIC-SEC-01 owns the libs) |
| backend/config/ | Yes: empty | New: upload_limits.py |
| backend/migrations/versions | Yes: empty | New revision 0010 (job rows). Tables employees, face_templates, enrolment_jobs come from migration 0004 (EPIC-API-01) |
| backend/tests/{api,security}, tests/data (datasets.json, seed and reset scripts) | tests/data yes; api and security folders empty | New test files; data sets kept |
| frontend/src/features/employees/{components,hooks,services,schemas,types} | Yes: .gitkeep and `index.ts` | Extend (`utils/` and `constants/` folders are allowed by rule F6) |
| frontend/src/{app,components,lib,styles,constants} | Yes: empty folders | New files; shared ones first-builder-wins (EPIC-TEN-02 list in its 6.0) |
| EnrollmentService, EnrollmentPipelineService (epic 9c: 'existing, POC') | POC code is not in this repository; `libs/pipeline` and `libs/employees` are skeletons | EnrollmentService is new here; EnrollmentPipelineService is owned by EPIC-API-01 and reached through QualityGatePort |
| quality_gate_port, DuplicateEmployeeException, PhotoRejectedException (epic 9c) | - | New, as named |
| upload_jobs (name in the stories) | - | Is the table `enrolment_jobs` of HLD A.4 (rename recorded here); rows in a new table enrolment_job_rows |

## 4. Architecture

### 4.1 Back end

```mermaid
flowchart LR
  UI[Console TEN-10] -->|POST employees, photos, bulk| R[photo_upload_router]
  UI -->|GET jobs| J[jobs_router]
  R --> G[Guards, idempotency, size and rate limits]
  G --> E[EnrollmentService]
  G --> B[BulkUploadService]
  E --> V[PhotoValidationService]
  E --> Q[[QualityGatePort]]
  Q -.adapter EPIC-API-01/03.-> PIPE[libs/pipeline]
  E --> REPO[Employee and FaceTemplate repositories]
  B --> L[BulkListService]
  B --> ST[[PhotoStagingPort]]
  ST -.adapter.-> BLOB[EphemeralBlobService, Redis, TTL]
  B --> JS[BulkJobService]
  B -->|enqueue J4| QUE[(Redis queue: ids only)]
  QUE --> W[BulkEnrolTask in worker]
  W --> RS[BulkRowService]
  RS --> ST
  RS --> Q
  RS --> REPO
  JS --> JR[(enrolment_jobs, enrolment_job_rows)]
  J --> RP[BulkReportService]
  RP --> JR
  E --> AU[AuditService]
  B --> AU
  RS --> AU
```

### 4.2 Upload job (lifecycle)

```mermaid
stateDiagram-v2
  [*] --> queued: POST bulk accepted (202)
  queued --> running: worker takes the job
  running --> running: one row done (accepted or refused)
  running --> finished: last row done (audit entry with counts)
  running --> failed: worker stops for good (rows left are marked refused, job aborted)
  queued --> failed: no worker in the stated time (suggested)
  finished --> [*]
  failed --> [*]
```

Annex C names the end states `done` and `failed`; the contract says `finished`. The table stores `done`; the API says `finished` (D-07). A row is `pending`, then `accepted` or `refused`.

### 4.3 Front end folders

```text
frontend/src/
|-- app/(tenant)/employees/photoupload/page.tsx        thin, renders PhotoUploadPage
|-- components/ui/Tabs/                                shared
|-- features/employees/
|   |-- components/{PhotoUploadPage,SinglePhotoForm,BulkUploadPanel,PhotoDropZone,UploadResultReport}/
|   |-- hooks/      useEnrollEmployee.ts useBulkEnroll.ts useJobReport.ts (useGroupChoices.ts from EPIC-TEN-02)
|   |-- services/   enrollment.service.ts
|   |-- schemas/    enrollSchema.ts
|   |-- utils/      parseBulkList.ts newIdempotencyKey.ts
|   |-- types/ constants/   enrollment.types.ts enrollment.constants.ts
|   `-- index.ts
```

## 5. Data

The schema is in the foundation data model (HLD Annex C; tables A.4 employees, face_templates, enrolment_jobs); it is not repeated. Changes made here: table `enrolment_job_rows` and four columns on `enrolment_jobs` (migration 0010).

| Story | Reads | Writes | Note |
|---|---|---|---|
| US-TEN03-001 enrol one | employees (does the id exist in the tenant), group through GroupDirectoryPort | employees (insert), face_templates (insert, is_current), admin_audit_log; one transaction | Idempotency-Key stores the first reply for 24 hours (suggested); the photo is not stored |
| US-TEN03-002 replace | employees, face_templates (current) | face_templates (old row is_current = false, new row), admin_audit_log; one transaction | Superseded record is kept as not current, never used for recognition |
| US-TEN03-003 bulk start | employees (ids), groups | enrolment_jobs (insert), enrolment_job_rows (pending rows), admin_audit_log; photos to the staging slot (Redis, TTL) | Job, rows and audit entry commit together; then the queue message (ids only) |
| US-TEN03-004 run and report | enrolment_jobs, enrolment_job_rows, staging slot | employees and face_templates per accepted row, enrolment_job_rows result, enrolment_jobs counts and state, admin_audit_log (end) | One transaction per row; report kept 3 months (B-05 suggested) |
| US-TEN03-005 to 008 front end | none directly | none | Only through the four contracts |
| US-TEN03-009 to 011 tests | all of the above in test tenants A and B | test data only | ENVIRONMENT must be test (seed guard) |

Report storage (B-10): {blue}Suggested - to confirm: rows live in the table enrolment_job_rows of the tenant (encrypted at rest by the platform, row-level security), deleted with the tenant and after 3 months; not in object storage.{/blue} HLD A.4 mentions `result_ref` in object storage; the table is simpler and keeps tenant isolation (D-03).

## 6. Slices

Each slice has a file table (one row per file, with the reserved sub-task ID), steps tables for non-trivial methods and sequence diagrams for the key flows. Control steps are written in the method they protect. Rows with sub-task `-` are reuse and carry no sub-task of their own.

### 6.0 Foundation (thin, shared)

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN03-001-BE-01 | backend/libs/employees/__init__.py | extend (same file as ST-TEN02-001-BE-01) | public door: add EnrollmentService, BulkUploadService, BulkJobService, QualityGatePort, PhotoStagingPort | US-TEN03-001 | C-TEN03-01 |
| ST-TEN03-001-BE-02 | backend/config/upload_limits.py | new | UploadLimits: max_photos 500, max_picture_bytes 12 MB, max_bulk_body_bytes 50 MB, uploads_per_minute, worker_pool_size; check_picture_bytes, check_photo_count | US-TEN03-001 | C-TEN03-01 |
| ST-TEN03-001-BE-03 | backend/libs/employees/models/face_template_model.py | new (shared with EPIC-API-01) | FaceTemplateModel: embedding vector(512), embed_model_version, quality_metrics, is_current | US-TEN03-001 | C-TEN03-01 |
| ST-TEN03-001-BE-04 | backend/libs/employees/repositories/face_template/contract.py | new | FaceTemplateRepository (Protocol): add_current, supersede_current | US-TEN03-001 | C-TEN03-01 |
| ST-TEN03-001-BE-05 | backend/libs/employees/repositories/face_template/database.py and __init__.py | new | DatabaseFaceTemplateRepository: add_current, supersede_current (one current row per employee) | US-TEN03-001 | C-TEN03-01 |
| ST-TEN03-001-BE-06 | backend/libs/employees/ports/quality_gate_port.py | new | QualityGatePort: assess(photo, mode); GateResult: embedding, quality, tier; GateRefusal: reason_code, hint | US-TEN03-001 | C-TEN03-01 |
| ST-TEN03-001-BE-07 | backend/libs/employees/errors/photo_rejected_exception.py | new | PhotoRejectedException: to_body (reason code and hint only, never the picture); 422 | US-TEN03-001 | C-TEN03-01 |
| ST-TEN03-001-BE-08 | backend/libs/employees/errors/duplicate_employee_exception.py | new | DuplicateEmployeeException (DUPLICATE_EMPLOYEE_ID, 409) | US-TEN03-001 | C-TEN03-01 |
| ST-TEN03-001-BE-09 | backend/libs/access/policies/role_permission_policy.py | extend (EPIC-SEC-01 owns; data rows only) | RolePermissionPolicy: add permission employees.enrol (20001 only); 20002, 10001, 10002 have none | US-TEN03-001 | C-TEN03-01 |
| ST-TEN03-001-BE-10 | backend/apps/admin_api/middleware/no_store_middleware.py | extend (EPIC-SEC-01 owns; data row only) | NoStoreMiddleware: add /admin/v1/jobs* to the sensitive route list (employees* added by EPIC-TEN-02) | US-TEN03-001 | C-TEN03-04 |
| ST-TEN03-001-BE-11 | backend/apps/admin_api/middleware/body_size_middleware.py | extend (EPIC-SEC-01 owns; data rows only) | BodySizeMiddleware: per-route limits (single enrol about 16 MB as base64; bulk 50 MB) read from UploadLimits; 413 above | US-TEN03-001 | C-TEN03-01 |
| ST-TEN03-001-BE-12 | backend/libs/employees/enums/employee_audit_action_enum.py | extend (same file as ST-TEN02-002-BE-09) | EmployeeAuditAction: add enrolled, photo_replaced, bulk_started, bulk_finished, enrol_refused | US-TEN03-001 | C-TEN03-01 |
| - | frontend/src/styles/hf-tokens.css, hf-ui.css; components/layout/TenantShell; lib/api-client.ts; components/console/{ViewerNote,EmptyState}; hooks/useGroupChoices.ts | reuse (built by EPIC-TEN-02 slice 6.0 or by whichever epic comes first; same paths and names) | TenantShell, ViewerNote, api-client, useGroupChoices | US-TEN03-005 | - |
| ST-TEN03-005-FE-01 | frontend/src/components/ui/Tabs/Tabs.tsx (+ index.ts) | new (shared) | Tabs: 'One employee' and 'Many employees' (class tabs of the HF set) | US-TEN03-005 | - |
| ST-TEN03-005-FE-02 | frontend/src/constants/addressMap.ts | extend (shared) | ROUTES.tenant.employees.photoUpload = /tenant/employees/photoupload (F18) | US-TEN03-005 | - |

**HF fidelity.** The stylesheet port, TenantShell and api-client are those of EPIC-TEN-02 section 6.0. Classes used on TEN-10: app, side, main, topbar, content, crumbs, page-head, card, tabs, card-body, card-head, form-grid, field, input, select, dz (drop zone), btn btn-primary, table-wrap, tbl, badge b-success b-danger, alert warning, toasts. Every front-end file header carries `@hf TEN-10`.

### 6.1 Slice 1 - Enrol one employee (US-TEN03-001, C-TEN03-01)

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN03-001-BE-13 | backend/apps/admin_api/routers/employees/photo_upload_router.py | new | photo_upload_router: enrol_employee (POST /admin/v1/employees, Idempotency-Key header) | US-TEN03-001 | C-TEN03-01 |
| ST-TEN03-001-BE-14 | backend/apps/admin_api/schemas/employees/enrol_request_schema.py | new | EnrolEmployeeRequest: validate_text, validate_photo_base64 (size before decoding), forbid unknown fields | US-TEN03-001 | C-TEN03-01 |
| ST-TEN03-001-BE-15 | backend/apps/admin_api/schemas/employees/enrol_response_schema.py | new | EnrolEmployeeResponse: employee_id, group_id, quality, tier (no photo, no template) | US-TEN03-001 | C-TEN03-01 |
| ST-TEN03-001-BE-16 | backend/apps/admin_api/presenters/enrol_presenter.py | new | EnrolPresenter: present | US-TEN03-001 | C-TEN03-01 |
| ST-TEN03-001-BE-17 | backend/libs/employees/services/photo_validation_service.py | new | PhotoValidationService: check_photo (type by content, size, picture dimensions, damaged file; uses ImageCheck of libs/ml_runtime) | US-TEN03-001 | C-TEN03-01 |
| ST-TEN03-001-BE-18 | backend/libs/employees/services/enrollment_service.py | new (POC enrolment is moved in as the core; the console adds the transaction and audit) | EnrollmentService: enrol_single, resolve_group | US-TEN03-001 | C-TEN03-01 |
| ST-TEN03-001-BE-19 | backend/libs/employees/repositories/employee/contract.py and database.py | extend (files of ST-TEN02-001-BE-14 and 15) | EmployeeRepository: add insert_employee, exists_in_tenant; DatabaseEmployeeRepository: insert_employee, exists_in_tenant | US-TEN03-001 | C-TEN03-01 |
| ST-TEN03-001-BE-20 | backend/libs/employees/services/test_enrollment_service.py | new | EnrollmentServiceTests: success, refusal, duplicate, rollback with forced face-record failure (J) | US-TEN03-001 | C-TEN03-01 |

**Steps: `photo_upload_router.enrol_employee` and `EnrollmentService.enrol_single`** (about 28 lines; `resolve_group` and `PhotoValidationService.check_photo` are helpers)

| # | Step | Class.method | Control |
|---|---|---|---|
| 1 | Guard: valid session, role employees.enrol (Tenant Admin only), tenant writable; a Viewer or platform user is refused and a security-log entry is written | SessionAuthenticationService.authenticate; RolePermissionPolicy.is_allowed; tenant_writable_dependency | A01, A07: AC-SEC-TEN-10-01, 10-03, 10-13. The photo is not read before this step |
| 2 | Body size and rate limit (picture up to 12 MB, 413 above; uploads per minute) | BodySizeMiddleware.dispatch; RateLimitService.check | A04: AC-SEC-TEN-10-04, 10-06 |
| 3 | Require the Idempotency-Key; a repeat with the same key returns the first reply | IdempotencyService.run_once | A04: AC-SEC-TEN-10-07 |
| 4 | Validate employee_id (1 to 64 of letters, digits, dot, dash, underscore), name (1 to 100, no markup), group_id; refuse unknown fields | EnrolEmployeeRequest.validate_text | A03: names the field |
| 5 | Decode the photo and check it by content (JPEG or PNG), size, picture dimensions, not damaged; unsafe file name refused | EnrolEmployeeRequest.validate_photo_base64; PhotoValidationService.check_photo | A03, A04: AC-SEC-TEN-10-04. Refusal body has the reason code only |
| 6 | Resolve the group inside the tenant; it must exist and be active | EnrollmentService.resolve_group; GroupDirectoryPort.get_group | A01: AC-SEC-TEN-10-02 (another tenant's group looks like an unknown group) |
| 7 | Refuse an employee id that already exists in the tenant | EmployeeRepository.exists_in_tenant | DuplicateEmployeeException (B-06, D-02) |
| 8 | Run the gate on the photo in memory (single-photo mode, tier 1) | QualityGatePort.assess | A02: AC-SEC-TEN-10-09. A refusal raises PhotoRejectedException with code and hint, nothing is created |
| 9 | One unit of work: insert the employee, insert the face record (is_current), write the audit entry; commit | UnitOfWork.begin; EmployeeRepository.insert_employee; FaceTemplateRepository.add_current; AuditService.record | A04, A09: AC-SEC-TEN-10-08, 10-11. If any write fails none remains |
| 10 | Drop the photo bytes; present quality figures and tier only | EnrolPresenter.present | A02: AC-SEC-TEN-10-09. No photo and no template in the reply |
| 11 | On a refusal write an audit entry (enrol_refused) without the picture | AuditService.record | A09: AC-SEC-TEN-10-11 |

```mermaid
sequenceDiagram
  participant U as Browser (One employee tab)
  participant R as photo_upload_router
  participant G as Guards and limits
  participant S as EnrollmentService
  participant Q as QualityGatePort
  participant DB as Repositories (one unit of work)
  participant AU as AuditService
  U->>R: POST /admin/v1/employees (JSON, base64 photo, Idempotency-Key)
  R->>G: session, role, size, rate, idempotency
  G-->>R: scope
  R->>S: enrol_single(scope, request)
  S->>S: validate photo by content, resolve group, check id is new
  S->>Q: assess(photo, single)
  alt refused
    Q-->>S: GateRefusal(reason_code, hint)
    S->>AU: record(enrol_refused)
    S-->>U: 422 PHOTO_REFUSED code and hint
  else accepted
    Q-->>S: GateResult(embedding, quality, tier)
    S->>DB: insert employee, insert face record, audit (commit together)
    S-->>U: 201 employee_id, group_id, quality, tier
  end
```

### 6.2 Slice 2 - Replace a photo (US-TEN03-002, C-TEN03-02)

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN03-002-BE-01 | backend/apps/admin_api/routers/employees/photo_upload_router.py | extend (same file as ST-TEN03-001-BE-13) | photo_upload_router: replace_photo (POST /admin/v1/employees/{employee_id}/photos) | US-TEN03-002 | C-TEN03-02 |
| ST-TEN03-002-BE-02 | backend/apps/admin_api/schemas/employees/replace_photo_request_schema.py | new | ReplacePhotoRequest: validate_photo_base64, forbid unknown fields | US-TEN03-002 | C-TEN03-02 |
| ST-TEN03-002-BE-03 | backend/apps/admin_api/schemas/employees/replace_photo_response_schema.py | new | ReplacePhotoResponse: employee_id, quality, tier | US-TEN03-002 | C-TEN03-02 |
| ST-TEN03-002-BE-04 | backend/libs/employees/services/enrollment_service.py | extend (same file as ST-TEN03-001-BE-18) | EnrollmentService: replace_photo | US-TEN03-002 | C-TEN03-02 |
| ST-TEN03-002-BE-05 | backend/libs/employees/services/test_enrollment_replace.py | new | EnrollmentReplaceTests: earlier record stays current on refusal; rollback (J) | US-TEN03-002 | C-TEN03-02 |

**Steps: `EnrollmentService.replace_photo`**

| # | Step | Class.method | Control |
|---|---|---|---|
| 1 | Guard, size, rate, idempotency, photo checks: as 6.1 steps 1 to 5; employee_id in the path is validated before any lookup | RolePermissionPolicy.is_allowed; IdempotencyService.run_once; PhotoValidationService.check_photo | A01, A03, A04: AC-SEC-TEN-10-01, 10-04, 10-07 |
| 2 | Read the employee inside the tenant scope; absent or of another tenant gives the same NOT_FOUND | EmployeeRepository.get | A01: AC-SEC-TEN-10-02 |
| 3 | Run the gate in memory | QualityGatePort.assess | A02: refused photo leaves the earlier record current |
| 4 | One unit of work: mark the old record not current, add the new current record, write the audit entry (photo_replaced) | FaceTemplateRepository.supersede_current; FaceTemplateRepository.add_current; AuditService.record | A09: AC-SEC-TEN-10-11. Failure leaves the old record current |
| 5 | Reply quality and tier; drop the photo | ReplacePhotoResponse | A02 |

No screen control exists for replace (B-01); the route is built so a control can be added to Employee List or this page later.

### 6.3 Slice 3 - Start a bulk upload (US-TEN03-003, C-TEN03-03)

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN03-003-BE-01 | backend/apps/admin_api/routers/employees/photo_upload_router.py | extend (same file as ST-TEN03-001-BE-13) | photo_upload_router: start_bulk_upload (POST /admin/v1/employees/bulk, multipart) | US-TEN03-003 | C-TEN03-03 |
| ST-TEN03-003-BE-02 | backend/apps/admin_api/schemas/employees/bulk_upload_schema.py | new | BulkUploadForm: list file, photo files, validate_counts (500, sizes) | US-TEN03-003 | C-TEN03-03 |
| ST-TEN03-003-BE-03 | backend/apps/admin_api/schemas/employees/bulk_list_row_schema.py | new | BulkListRow: employee_id, name, group_id; validate_cells (uses CsvCellPolicy) | US-TEN03-003 | C-TEN03-03 |
| ST-TEN03-003-BE-04 | backend/apps/admin_api/schemas/employees/bulk_start_response_schema.py | new | BulkStartResponse: job_id, rows_accepted | US-TEN03-003 | C-TEN03-03 |
| ST-TEN03-003-BE-05 | backend/libs/employees/services/bulk_upload_service.py | new | BulkUploadService: start (checks, pairs, stages photos, creates the job, queues it) | US-TEN03-003 | C-TEN03-03 |
| ST-TEN03-003-BE-06 | backend/libs/employees/services/bulk_list_service.py | new | BulkListService: parse_and_pair (CSV rows, duplicates, unknown group, photo without row, row without photo) | US-TEN03-003 | C-TEN03-03 |
| ST-TEN03-003-BE-07 | backend/libs/employees/policies/csv_cell_policy.py | new | CsvCellPolicy: check_cell (no line break; no leading = + - @; length) | US-TEN03-003 | C-TEN03-03 |
| ST-TEN03-003-BE-08 | backend/libs/employees/services/bulk_job_service.py | new | BulkJobService: create_job, mark_running, add_result, finish | US-TEN03-003 | C-TEN03-03 |
| ST-TEN03-003-BE-09 | backend/libs/employees/models/enrolment_job_model.py | new (table enrolment_jobs of HLD A.4; the stories call it upload_jobs) | EnrolmentJobModel: job columns; EnrolmentJobRowModel: employee_id, name, result, reason_code, hint | US-TEN03-003 | C-TEN03-03 |
| ST-TEN03-003-BE-10 | backend/libs/employees/repositories/enrolment_job/contract.py | new | EnrolmentJobRepository: create, get, add_row_result, update_counts, set_state, rows | US-TEN03-003 | C-TEN03-03 |
| ST-TEN03-003-BE-11 | backend/libs/employees/repositories/enrolment_job/database.py and __init__.py | new | DatabaseEnrolmentJobRepository (tenant filter on every method) | US-TEN03-003 | C-TEN03-03 |
| ST-TEN03-003-BE-12 | backend/libs/employees/ports/photo_staging_port.py | new | PhotoStagingPort: put(job_id, name, bytes), take, delete | US-TEN03-003 | C-TEN03-03 |
| ST-TEN03-003-BE-13 | backend/libs/cache/services/ephemeral_blob_service.py | new (libs/cache has only __init__ today) | EphemeralBlobService: put (encrypted, with TTL), take, delete; adapter of PhotoStagingPort | US-TEN03-003 | C-TEN03-03 |
| ST-TEN03-003-BE-14 | backend/libs/queues/ports/bulk_enrol_job_port.py and services/job_names_service.py | new and extend (EPIC-SEC-01 owns libs/queues) | BulkEnrolJob: job_id, tenant_id, row_count (plain JSON, no photo); JobNames: add J4 bulk_enrol | US-TEN03-003 | C-TEN03-03 |
| ST-TEN03-003-BE-15 | backend/libs/employees/errors/too_many_photos_exception.py and list_row_invalid_exception.py | new | TooManyPhotosException: TOO_MANY_PHOTOS; ListRowInvalidException: LIST_ROW_INVALID, names row and field | US-TEN03-003 | C-TEN03-03 |
| ST-TEN03-003-BE-16 | backend/migrations/versions/0010_enrolment_job_rows.py | new | Alembic revision: enrolment_job_rows; extra columns on enrolment_jobs (created_by, started_at, finished_at, report_expires_at) | US-TEN03-003 | C-TEN03-03 |
| ST-TEN03-003-BE-17 | backend/libs/employees/services/test_bulk_upload_service.py | new | BulkUploadServiceTests, BulkListServiceTests, CsvCellPolicyTests (J) | US-TEN03-003 | C-TEN03-03 |

**Steps: `BulkUploadService.start`** (about 28 lines; the work is in `BulkListService.parse_and_pair` and `BulkJobService.create_job`)

| # | Step | Class.method | Control |
|---|---|---|---|
| 1 | Guard, tenant writable, rate limit, body size (50 MB), Idempotency-Key | RolePermissionPolicy.is_allowed; BodySizeMiddleware.dispatch; IdempotencyService.run_once | A01, A04: AC-SEC-TEN-10-01, 10-06, 10-07 |
| 2 | Count photos and total size; refuse above 500 photos or the size limit before reading any picture | UploadLimits.check_photo_count; BulkUploadForm.validate_counts | A04: AC-SEC-TEN-10-06. TooManyPhotosException; no job |
| 3 | Parse the CSV (employee_id, name, group_id); check each cell: no line break, no leading = + - @, length; duplicates in the list; group exists, belongs to the tenant and is active | BulkListService.parse_and_pair; CsvCellPolicy.check_cell; GroupDirectoryPort.get_group | A03, A01: AC-SEC-TEN-10-05, 10-02. Bad rows are listed by row and field (LIST_ROW_INVALID) |
| 4 | Pair each photo with its list row by file name = employee id (B-03 suggested); a row without photo or photo without row becomes a refused row | BulkListService.parse_and_pair | B-03 |
| 5 | Check each picture by content, size and dimensions | PhotoValidationService.check_photo | A03, A04: AC-SEC-TEN-10-04 |
| 6 | Put each valid photo into the staging slot (encrypted, TTL), keyed by job and row | PhotoStagingPort.put | A02: AC-SEC-TEN-10-09 (not in the queue message, not in a log) |
| 7 | One unit of work: create the job (queued) and its rows, write the audit entry (bulk_started); commit | BulkJobService.create_job; AuditService.record | A09, A04: AC-SEC-TEN-10-11. A job is never half-created |
| 8 | Enqueue J4 with job id, tenant id and row count only | JobQueuePort.enqueue; BulkEnrolJob | A02: no photo in the message |
| 9 | Reply 202 with job_id and rows_accepted | BulkStartResponse | - |

```mermaid
sequenceDiagram
  participant U as Browser (Many employees tab)
  participant R as photo_upload_router
  participant B as BulkUploadService
  participant L as BulkListService
  participant ST as PhotoStagingPort
  participant J as BulkJobService
  participant Q as Queue (ids only)
  participant W as BulkEnrolTask (worker)
  U->>R: POST /admin/v1/employees/bulk (CSV and photos, Idempotency-Key)
  R->>B: start(scope, form)
  B->>B: count and size limits
  B->>L: parse_and_pair(list, photos)
  L-->>B: valid rows, refused rows
  B->>ST: put(job, row, photo) per valid row
  B->>J: create_job(rows) and audit (one transaction)
  B->>Q: enqueue(bulk_enrol: job id, tenant id)
  B-->>U: 202 job_id, rows_accepted
  Q->>W: take job
  W-->>J: rows processed (6.4)
```

### 6.4 Slice 4 - Run the job and serve the report (US-TEN03-004, C-TEN03-04)

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN03-004-BE-01 | backend/apps/worker/tasks/bulk_enrol_task.py | new | BulkEnrolTask: run (bounded pool, one row at a time per slot) | US-TEN03-004 | C-TEN03-04 |
| ST-TEN03-004-BE-02 | backend/apps/worker/main.py | extend (skeleton) | worker main: register BulkEnrolTask for job name bulk_enrol | US-TEN03-004 | C-TEN03-04 |
| ST-TEN03-004-BE-03 | backend/libs/employees/services/bulk_row_service.py | new | BulkRowService: process_row (gate, one transaction per row, drop the photo) | US-TEN03-004 | C-TEN03-04 |
| ST-TEN03-004-BE-04 | backend/libs/employees/services/bulk_report_service.py | new | BulkReportService: get_report (progress counts and rows for the same tenant) | US-TEN03-004 | C-TEN03-04 |
| ST-TEN03-004-BE-05 | backend/apps/admin_api/routers/employees/jobs_router.py | new | jobs_router: get_job (GET /admin/v1/jobs/{job_id}) | US-TEN03-004 | C-TEN03-04 |
| ST-TEN03-004-BE-06 | backend/apps/admin_api/schemas/employees/job_report_schema.py | new | JobReportResponse: job_id, state, counts, rows; JobRowItem: id, name, result, reason_code, hint (no photo) | US-TEN03-004 | C-TEN03-04 |
| ST-TEN03-004-BE-07 | backend/apps/admin_api/presenters/job_report_presenter.py | new | JobReportPresenter: present | US-TEN03-004 | C-TEN03-04 |
| ST-TEN03-004-BE-08 | backend/libs/employees/errors/job_not_found_exception.py | new | JobNotFoundException (404, same body for another tenant's job) | US-TEN03-004 | C-TEN03-04 |
| ST-TEN03-004-BE-09 | backend/libs/employees/services/test_bulk_row_service.py | new | BulkRowServiceTests: one failing row does not stop the job; no half record (J) | US-TEN03-004 | C-TEN03-04 |

**Steps: `BulkEnrolTask.run` and `BulkRowService.process_row`**

| # | Step | Class.method | Control |
|---|---|---|---|
| 1 | Take the job; build the tenant scope from the job record (the worker has no session; the id was set by an authenticated request); set the job running | BulkEnrolTask.run; BulkJobService.mark_running | A01: tenant from the job, never from the message body alone (message and job record must match) |
| 2 | Loop over pending rows with a bounded pool (UploadLimits.worker_pool_size) | BulkEnrolTask.run | A04: bounded work; one slow photo cannot take all slots (HLD 6.3) |
| 3 | Take the photo from the staging slot (it is deleted on take) | PhotoStagingPort.take | A02: AC-SEC-TEN-10-09 |
| 4 | Run the gate in memory; on refusal store reason code and hint for the row | QualityGatePort.assess; BulkJobService.add_result | A04: AC-SEC-TEN-10-08. A refusal never stops the others |
| 5 | On pass: one unit of work for the row: insert employee, insert face record, store the row result; commit. On any error roll back that row only and store 'refused: internal reason' | UnitOfWork.begin; EmployeeRepository.insert_employee; FaceTemplateRepository.add_current; BulkRowService.process_row | A04: AC-SEC-TEN-10-08. No employee without face record and no face record without employee |
| 6 | Update the counts after each row | EnrolmentJobRepository.update_counts | - |
| 7 | When the last row is done: write the audit entry with the counts and mark the job finished | BulkJobService.finish; AuditService.record | A09: AC-SEC-TEN-10-11 |
| 8 | Any photo still in the staging slot after the job ends is deleted (and the TTL removes the rest) | PhotoStagingPort.delete | A02 |

**Steps: `jobs_router.get_job` and `BulkReportService.get_report`**

| # | Step | Class.method | Control |
|---|---|---|---|
| 1 | Guard: session valid (after sign-out the call returns UNAUTHORIZED and nothing); job id is an opaque id of the server's form, anything else is VALIDATION_FAILED | SessionAuthenticationService.authenticate; jobs_router.get_job | A01, A07: AC-SEC-TEN-10-03 |
| 2 | Read the job and rows inside the tenant scope; a job of another tenant gives the same NOT_FOUND | EnrolmentJobRepository.get; BulkReportService.get_report | A01: AC-SEC-TEN-10-02 |
| 3 | Shape state, total, processed, accepted, refused and rows (id, name, result, reason code, hint) | JobReportPresenter.present | A02: AC-SEC-TEN-10-10 (no photo, no template) |
| 4 | Reply with no-store headers | NoStoreMiddleware.dispatch | A02: AC-SEC-TEN-10-10 |

### 6.5 Slice 5 - One employee tab (US-TEN03-005)

**HF screens and states:** TEN-10 main, One employee tab (`images/TEN-10-employee-photo-upload_main.png`, `HF-TEN-10-employee-photo-upload.html`). The single-enrolment result is not drawn; it is built as a blue suggestion (alert in the same card).

| HF block | Component | Class names of the ported stylesheet |
|---|---|---|
| Heading and subtitle 'Add one employee with a photo, or many...' | PhotoUploadPage | page-head |
| Tabs 'One employee' and 'Many employees' | Tabs (shared) | tabs |
| Employee ID*, Name*, Group* | SinglePhotoForm | card, card-body, form-grid, field, input, select |
| Drop area and the line 'processed in memory and not kept (FR-012.4)' | PhotoDropZone | dz, muted |
| Button 'Enrol employee' | SinglePhotoForm | btn btn-primary |
| Refusal with reason code and hint (suggested) | SinglePhotoForm | alert warning |

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN03-005-FE-03 | frontend/src/app/(tenant)/employees/photoupload/page.tsx | new (thin, F1) | page: renders PhotoUploadPage; reads ?job= for the report | US-TEN03-005 | C-TEN03-01 |
| ST-TEN03-005-FE-04 | frontend/src/features/employees/components/PhotoUploadPage/PhotoUploadPage.tsx (+ index.ts) | new | PhotoUploadPage: heading, Tabs, role-aware (US-TEN03-008) | US-TEN03-005 | C-TEN03-01 |
| ST-TEN03-005-FE-05 | frontend/src/features/employees/components/SinglePhotoForm/SinglePhotoForm.tsx (+ index.ts) | new | SinglePhotoForm: Employee ID*, Name*, Group*, drop area, Enrol employee; states empty, filled, sending, accepted, refused, error | US-TEN03-005 | C-TEN03-01 |
| ST-TEN03-005-FE-06 | frontend/src/features/employees/components/PhotoDropZone/PhotoDropZone.tsx (+ index.ts) | new | PhotoDropZone: 'Drop a photo here or choose a file'; type and size check (comfort) | US-TEN03-005 | C-TEN03-01 |
| ST-TEN03-005-FE-07 | frontend/src/features/employees/schemas/enrollSchema.ts | new | enrollSchema (zod): id, name, group, photo type JPEG or PNG, 12 MB | US-TEN03-005 | C-TEN03-01 |
| ST-TEN03-005-FE-08 | frontend/src/features/employees/hooks/useEnrollEmployee.ts | new | useEnrollEmployee: one idempotency key per attempt, reused on retry | US-TEN03-005 | C-TEN03-01 |
| ST-TEN03-005-FE-09 | frontend/src/features/employees/services/enrollment.service.ts | new | enrollmentService: enrolEmployee, startBulk, getJob, replacePhoto | US-TEN03-005 | C-TEN03-01 |
| ST-TEN03-005-FE-10 | frontend/src/features/employees/utils/newIdempotencyKey.ts and types/enrollment.types.ts and constants/enrollment.constants.ts | new | newIdempotencyKey; EnrolResult, JobReport types; MAX_PHOTOS = 500, MAX_PICTURE_BYTES = 12 MB | US-TEN03-005 | C-TEN03-01 |
| ST-TEN03-005-FE-11 | frontend/src/features/employees/components/SinglePhotoForm/SinglePhotoForm.test.tsx | new | SinglePhotoFormTests (J) | US-TEN03-005 | C-TEN03-01 |

**Steps: `SinglePhotoForm` and `useEnrollEmployee`.** (1) Check fields and the photo type and size with `enrollSchema` for comfort; a wrong type is refused on the page and nothing is sent. (2) On Enrol make one idempotency key and keep it for a retry; the button is off while the call runs, so a double click sends once (AC-SEC-TEN-10-07). (3) 201: show the confirmation and a link to Employee List. (4) 422: show reason code and hint; the details stay filled so a new photo can be dropped. (5) 409: say the id exists. (6) 413 or INVALID_IMAGE: show the reason; the file is not processed. (7) 401: go to sign-in; the photo is not sent again without a new sign-in (AC-SEC-TEN-10-03). The photo travels only in the body of the POST; it is never put in the address.

### 6.6 Slice 6 - Many employees tab and large upload (US-TEN03-006)

**HF screens and states:** TEN-10 main, Many employees tab, and large upload (`images/TEN-10-employee-photo-upload_large-upload.png`: '612 photos were chosen. One upload takes up to 500 photos (T-D3). Split the list in two and upload them one after the other.').

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN03-006-FE-01 | frontend/src/features/employees/components/BulkUploadPanel/BulkUploadPanel.tsx (+ index.ts) | new | BulkUploadPanel: photos and list drop areas, count, 'Too many photos for one upload' message, Start upload; states empty, photos chosen, too many photos, starting, started, error | US-TEN03-006 | C-TEN03-03 |
| ST-TEN03-006-FE-02 | frontend/src/features/employees/utils/parseBulkList.ts | new | parseBulkList: reads the CSV header and rows for a first check (comfort; server repeats it) | US-TEN03-006 | C-TEN03-03 |
| ST-TEN03-006-FE-03 | frontend/src/features/employees/hooks/useBulkEnroll.ts | new | useBulkEnroll: sends one multipart upload with one idempotency key; keeps job id in the route | US-TEN03-006 | C-TEN03-03 |
| ST-TEN03-006-FE-04 | frontend/src/features/employees/components/BulkUploadPanel/BulkUploadPanel.test.tsx | new | BulkUploadPanelTests (J) | US-TEN03-006 | C-TEN03-03 |

**Steps: `BulkUploadPanel` and `useBulkEnroll`.** (1) Show 'Photos plus a list of employee ID, name and group' and the drop area. (2) Count photos; above 500 show the message with the count and send nothing (AC-SEC-TEN-10-06 page side; the server refuses the same upload when sent straight to the API). (3) Read the list with `parseBulkList` for a first look; the server repeats every check. (4) Start upload sends one multipart request with one idempotency key (AC-SEC-TEN-10-07). (5) 400 LIST_ROW_INVALID: show row and field; the stored text is later shown as plain text (AC-SEC-TEN-10-05). (6) 202: put the job id in the page route (`?job=`) and show 6.7.

### 6.7 Slice 7 - Progress and result report (US-TEN03-007)

**HF screens and states:** TEN-10 upload in progress (`images/TEN-10-employee-photo-upload_upload-in-progress.png`): 'Upload in progress. You can leave this page; the report is kept.', '149 of 240 processed - 141 accepted, 8 refused', table Employee ID, Name, Result, Reason.

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN03-007-FE-01 | frontend/src/features/employees/components/UploadResultReport/UploadResultReport.tsx (+ index.ts) | new | UploadResultReport: counts line, table Employee ID, Name, Result, Reason; plain text only | US-TEN03-007 | C-TEN03-04 |
| ST-TEN03-007-FE-02 | frontend/src/features/employees/hooks/useJobReport.ts | new | useJobReport: polls every few seconds while queued or running; stops when finished or the page is left | US-TEN03-007 | C-TEN03-04 |
| ST-TEN03-007-FE-03 | frontend/src/features/employees/components/UploadResultReport/UploadResultReport.test.tsx | new | UploadResultReportTests (J) | US-TEN03-007 | C-TEN03-04 |

**Steps: `useJobReport` and `UploadResultReport`.** (1) Ask C-TEN03-04 every few seconds while the state is queued or running; stop when finished or when the page is left. (2) Draw the counts the server returned (never computed from the rows). (3) Draw Result in words (Accepted, Refused) with code and hint. (4) Names and IDs are plain text only (AC-SEC-TEN-10-05). (5) 404: 'report not found'. (6) 401: sign-in; no report is shown until then (AC-SEC-TEN-10-03). (7) Worker slow or down: the page says the job is waiting (suggested). A CSV download is not built until agreed (B-05).

### 6.8 Slice 8 - Viewer and suspended tenant (US-TEN03-008)

**HF screens and states:** none drawn (B-02); built as suggested states reusing ViewerNote and the `alert warning` class.

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN03-008-FE-01 | frontend/src/features/employees/components/PhotoUploadPage/PhotoUploadPage.tsx | extend (same file as ST-TEN03-005-FE-04) | PhotoUploadPage: Viewer gets ViewerNote and no form; TENANT_SUSPENDED shown as a warning alert | US-TEN03-008 | C-TEN03-01 |

The role comes from the session through `useCurrentRole`; for a Viewer the page shows ViewerNote and no form. For a suspended tenant the buttons stay and the server's TENANT_SUSPENDED reply is shown. Hiding is comfort only (AC-SEC-TEN-10-01).

### 6.9 Slice 9 - Hand-off and security tests (US-TEN03-009, 010, 011)

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN03-009-IN-01 | backend/tests/api/test_enrol_console_vs_api_parity.py | new | EnrolParityJourney: same photos through console single, bulk and the enrolment API; same reason codes; scan for photo bytes | US-TEN03-009 | C-TEN03-01 |
| ST-TEN03-009-IN-02 | backend/tests/api/fakes/fake_quality_gate.py | new (stand-in until EPIC-API-01 and EPIC-API-03 pipeline exists) | FakeQualityGate: assess (good, no face, two faces, too small, spoof by file name) | US-TEN03-009 | C-TEN03-01 |
| ST-TEN03-010-IN-01 | backend/tests/security/test_upload_libraries_locked.py | new | UploadLibraryLockCheck: verify_pinned (picture and list reading libraries are in the lock file and covered by the shared scan) | US-TEN03-010 | - |
| ST-TEN03-011-IN-01 | backend/tests/security/test_photo_upload_access_and_limits.py | new | PhotoUploadAccessMatrixTests: roles x tenants x contracts; 500 and 501 photos; rate limit; replay (S) | US-TEN03-011 | C-TEN03-03 |
| ST-TEN03-011-IN-02 | frontend/tests/e2e/employees/bulk-upload-journey.spec.ts | new | BulkUploadJourneySpec: start, leave, come back, read the report | US-TEN03-011 | C-TEN03-04 |

**What each test proves.** 009: sample photos (good, no face, two faces, too small, photo of a photo) through single, bulk and the enrolment API give the same reason codes and quality figures, and a scan of logs, queue, staging and reports finds no photo bytes; the test records the tier of each run (B-08). 010: the picture and list libraries are pinned in the lock file and the shared scan covers them. 011: the role x tenant x contract matrix, 500 and 501 photos, the rate limit, replay with the same key, close-the-browser-during-a-bulk-job then read the report.

## 7. Contract ownership

| Contract | Method and path | Owner story | Other stories that use it | Built in | Note |
|---|---|---|---|---|---|
| C-TEN03-01 | POST /admin/v1/employees | US-TEN03-001 | 005, 008, 009 | 6.1, 6.5, 6.8 | JSON with base64 photo (Annex D.1). Console route; the device route POST /v1/faces/enroll (EPIC-API-01) calls the same pipeline (B-09) |
| C-TEN03-02 | POST /admin/v1/employees/{employee_id}/photos | US-TEN03-002 | 011 | 6.2 | No screen control yet (B-01) |
| C-TEN03-03 | POST /admin/v1/employees/bulk | US-TEN03-003 | 006, 011 | 6.3, 6.6 | multipart (500 photos do not fit base64 JSON), suggested (D-05) |
| C-TEN03-04 | GET /admin/v1/jobs/{job_id} | US-TEN03-004 | 007, 011 | 6.4, 6.7 | Annex D.4 path; stand-in for the worker: none needed, the job runs in worker |

Contracts with `owned_by` in this epic: none. One owner per contract: 4 of 4 built here. Routes of other epics used: GET /admin/v1/sites (owned by EPIC-TEN-04, C-TEN04-01) through GroupDirectoryPort and `useActiveGroups`; stand-in until it exists: InMemoryGroupDirectory and a fixture list.

## 7a. Security controls (OWASP control table)

Secure coding baseline only; the codes are an internal tag. The 13 criteria of the stories (AC-SEC-TEN-10-01 to 13) are all in the table. Criterion 13 is {blue}Suggested - to confirm{/blue}; all are built ahead of the security-testing decision (CR-baseline, G-2, Q-018).

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | A Viewer or any role without employees.enrol cannot enrol, replace or bulk upload; refusal writes a security-log entry | US-TEN03-001, 002, 003; C-TEN03-01 to 03 | RolePermissionPolicy.is_allowed | ST-TEN03-001-BE-13 | AC-SEC-TEN-10-01 | Reuse RolePermissionPolicy (EPIC-SEC-01) |
| A01 | Same refusal for the replace route | US-TEN03-002, C-TEN03-02 | RolePermissionPolicy.is_allowed | ST-TEN03-002-BE-01 | AC-SEC-TEN-10-01 | Reuse RolePermissionPolicy (EPIC-SEC-01) |
| A01 | Same refusal for the bulk route | US-TEN03-003, C-TEN03-03 | RolePermissionPolicy.is_allowed | ST-TEN03-003-BE-01 | AC-SEC-TEN-10-01 | Reuse RolePermissionPolicy (EPIC-SEC-01) |
| A01 | A group, employee or job of another tenant is never created in, changed or returned; the answer matches 'not found' | US-TEN03-001, 003, C-TEN03-01, 03 | EnrollmentService.resolve_group | ST-TEN03-001-BE-18 | AC-SEC-TEN-10-02 | Reuse TenantScopeService (EPIC-SEC-01); new group check over GroupDirectoryPort |
| A01 | A job id of tenant B returns nothing: the job is read with the tenant filter | US-TEN03-004, C-TEN03-04 | DatabaseEnrolmentJobRepository.get | ST-TEN03-003-BE-11 | AC-SEC-TEN-10-02 | Reuse TenantScopeService (EPIC-SEC-01); filter applied in the new repository |
| A01 | A call with no valid sign-in is refused before the photo is read | US-TEN03-001, 003, 004 | photo_upload_router.enrol_employee | ST-TEN03-001-BE-13 | AC-SEC-TEN-10-03 | Reuse session and role guards (EPIC-SEC-01) |
| A01 | {blue}Platform users 10001 and 10002 cannot enrol or upload for a tenant{/blue} | US-TEN03-001, 003 | RolePermissionPolicy.is_allowed | ST-TEN03-001-BE-09 | AC-SEC-TEN-10-13 | Reuse RolePermissionPolicy (EPIC-SEC-01); permission row is data only |
| A02 | No photo, face template or vector in any log, error reply, job result or storage; the single photo is dropped after the call | US-TEN03-001, C-TEN03-01 | EnrollmentService.enrol_single | ST-TEN03-001-BE-18 | AC-SEC-TEN-10-09 | Reuse log masking and Presenters rule (EPIC-SEC-01); new drop-the-photo step |
| A02 | Bulk photos wait only in an encrypted slot with a TTL and are deleted on take; the queue message holds ids only | US-TEN03-003, 004, C-TEN03-03, 04 | EphemeralBlobService.take | ST-TEN03-003-BE-13 | AC-SEC-TEN-10-09 | New (adapter of PhotoStagingPort; add to libs/cache) |
| A02 | Error bodies for a refused photo carry the reason code and hint only, never the picture | US-TEN03-001, C-TEN03-01 | PhotoRejectedException.to_body | ST-TEN03-001-BE-07 | AC-SEC-TEN-10-09 | New (uses the base exception body of EPIC-SEC-01) |
| A02 | Each row of a bulk job drops its photo as soon as the row is processed | US-TEN03-004, C-TEN03-04 | BulkRowService.process_row | ST-TEN03-004-BE-03 | AC-SEC-TEN-10-09 | New |
| A02 | The report holds only id, name, result and reason and carries no-store headers | US-TEN03-004, C-TEN03-04 | JobReportPresenter.present | ST-TEN03-004-BE-07 | AC-SEC-TEN-10-10 | Reuse NoStoreMiddleware and Presenters rule (EPIC-SEC-01); new presenter class |
| A03 | A file that is not JPEG or PNG by content, is damaged, has an unsafe name or an oversized picture is refused; nothing is processed | US-TEN03-001, 003 | PhotoValidationService.check_photo | ST-TEN03-001-BE-17 | AC-SEC-TEN-10-04 | Reuse ImageCheck of libs/ml_runtime (EPIC-SEC-01); new service around it |
| A03 | List cells with a wrong column, wrong type, too long, a line break or a leading = + - @ are refused naming row and field; stored as text, never as a formula | US-TEN03-003, C-TEN03-03 | CsvCellPolicy.check_cell | ST-TEN03-003-BE-07 | AC-SEC-TEN-10-05 | Reuse Request schema rules (EPIC-SEC-01); new CSV policy |
| A04 | Picture size over 12 MB (413) and pictures that would exhaust memory are refused | US-TEN03-001, 003 | UploadLimits.check_picture_bytes | ST-TEN03-001-BE-02 | AC-SEC-TEN-10-04 | Reuse BodySizeMiddleware (EPIC-SEC-01); new limits class |
| A04 | More than 500 photos, more than the total size or too many uploads in a short time are refused on the server, not only on the page | US-TEN03-003, C-TEN03-03 | BulkUploadService.start | ST-TEN03-003-BE-05 | AC-SEC-TEN-10-06 | Reuse RateLimitService (EPIC-SEC-01); new count and size check |
| A04 | Enrol or Start upload sent twice with the same key has no second effect (one employee, one job) | US-TEN03-001, 003 | IdempotencyService.run_once | ST-TEN03-001-BE-13 | AC-SEC-TEN-10-07 | Reuse IdempotencyService (EPIC-SEC-01) |
| A04 | One failing photo of a bulk job is refused with a reason; no half-made record remains; others are not affected | US-TEN03-004, C-TEN03-04 | BulkRowService.process_row | ST-TEN03-004-BE-03 | AC-SEC-TEN-10-08 | Reuse UnitOfWork (EPIC-SEC-01); new per-row transaction |
| A05 | N/A | - | N/A | - | - | Limits are typed settings with fixed safe defaults (UploadLimits); headers and error body come from EPIC-SEC-01; this epic has no criterion of its own for this code |
| A06 | The picture and list reading libraries are pinned in the lock file and covered by the shared scan; build stops on critical or high findings with a fix | US-TEN03-010 | UploadLibraryLockCheck.verify_pinned | ST-TEN03-010-IN-01 | AC-SEC-TEN-10-12 | New (test class; the scan itself is the shared EPIC-SEC-01 pipeline gate) |
| A07 | An expired session is refused on every route; the page goes to sign-in and the photo is not sent again | US-TEN03-001, 003, 004, 005, 007 | SessionAuthenticationService.authenticate | ST-TEN03-004-BE-05 | AC-SEC-TEN-10-03 | Reuse SessionAuthenticationService (EPIC-SEC-01) |
| A08 | N/A | - | N/A | - | - | Queue messages are plain JSON checked against a schema by the EPIC-SEC-01 job contract (AC-SEC-PLT-46) and carry ids only (see A02); this epic has no update package or signed object |
| A09 | Single enrolment, replacement and refusal write who, what, when, result without the picture | US-TEN03-001, 002, C-TEN03-01, 02 | EnrollmentService.enrol_single | ST-TEN03-001-BE-18 | AC-SEC-TEN-10-11 | Reuse AuditService (EPIC-SEC-01); new action codes |
| A09 | Bulk start and bulk end (with counts) write audit entries without the pictures | US-TEN03-003, 004 | BulkJobService.finish | ST-TEN03-003-BE-08 | AC-SEC-TEN-10-11 | Reuse AuditService (EPIC-SEC-01); new action codes |
| A10 | N/A | - | N/A | - | - | No call to another address on a user's behalf: the list is a file made by ABC and there is no HR system call in Phase 1 |

Front-end controls (plain-text output, one call per click with one key, sign-in redirect, no photo in the address) are described in slices 6.5 to 6.8 and proved by the S and E tests of section 10.

## 8. Integration and Dependencies

### 8.1 What this epic needs from others

| Need | From | Status | Where used | How reached | Stand-in until it exists |
|---|---|---|---|---|---|
| Quality and live-person gate, template | EPIC-API-01, EPIC-API-03 | INTERNAL-CONFIRMED (shared interface TBD-Future) | 6.1, 6.2, 6.4 | QualityGatePort.assess; adapter wraps EnrollmentPipelineService | FakeQualityGate (tests) with fixed outcomes by file name |
| Group list and group state | EPIC-TEN-04 | INTERNAL-CONFIRMED | 6.1, 6.3, 6.5 | GroupDirectoryPort (declared by EPIC-TEN-02); useActiveGroups | InMemoryGroupDirectory; fixture list |
| Job queue and worker | EPIC-SEC-01 (queue contracts), EPIC-API-06 (worker and job operations) | INTERNAL-CONFIRMED (operations TBD-Future) | 6.3, 6.4 | JobQueuePort.enqueue; worker main | In-process queue in tests; worker started by the test |
| Employee model, face template model, enrolment_jobs | EPIC-API-01 (migration 0004) | INTERNAL-CONFIRMED | 6.0, 6.3 | Shared model files | This epic creates the model files if absent |
| Employee list shows the new employees | EPIC-TEN-02 | INTERNAL-CONFIRMED | 6.1 | Same employees table | - |
| Allowance counting (does enrolment count?) | EPIC-TEN-08, EPIC-PLT-02 (Q-014) | INTERNAL-TBD-Future | 6.1 to 6.4 | Not counted (assumed) | No call; nothing to stand in for |
| Tenant suspended rule (P-D4) | EPIC-PLT-01 | INTERNAL-CONFIRMED | tenant_writable_dependency (EPIC-TEN-02 file) | TenantStatePort in libs/tenants | A fake that says writable |
| Platform security classes | EPIC-SEC-01 | INTERNAL-CONFIRMED | Section 3.1 | Public doors of the libs | Method names are placeholders until its LLD is accepted |
| ABC's HR system | - | EXTERNAL-CONFIRMED: none in Phase 1 | - | The list is a file made by ABC | - |

### 8.2 TBD-Future references of the stories (each has a port or a rule, and a stand-in)

B-nn references are the open points of Appendix B of EPIC-TEN-03 (repeated in section 11).

| TBD reference | Story | What is assumed | Port or rule | Stand-in |
|---|---|---|---|---|
| EPIC-API-01 and EPIC-API-03 LLD (shared pipeline interface); B-08 (tier of a single photo); B-09 (two routes, one pipeline) | US-TEN03-001, 009 | One pipeline service gives quality figures, tier and reason codes; a single photo uses the single-photo check | QualityGatePort.assess(photo, mode) returns GateResult or GateRefusal | FakeQualityGate |
| B-01 (no screen control for replace) | US-TEN03-002 | The route exists; a control is added later | C-TEN03-02 built without a screen | Tested through the API only |
| B-03 (list format and pairing), B-04 (limits, file types) | US-TEN03-003, 006 | CSV of employee_id, name, group_id; photo file named by employee id; 500 photos; JPEG or PNG; 12 MB | BulkListService.parse_and_pair; UploadLimits (settings) | Settings can change without code |
| EPIC-API-06 LLD (worker and job operations); B-05 (report kept and downloaded); B-10 (report storage) | US-TEN03-004, 007 | Worker runs J4; report kept 3 months in the table; no CSV download yet | JobQueuePort and the J4 contract; BulkReportService | In-process queue; the report is read from the table |
| B-02 (Viewer state not drawn) | US-TEN03-008 | Viewer sees ViewerNote and no form | PhotoUploadPage role check | - |

### 8.3 What other epics need from this one

| Epic | Needs | Provided by |
|---|---|---|
| EPIC-TEN-02 employee list | The 'Add employees' target page and the employees created here | Route /tenant/employees/photoupload (6.5) |
| EPIC-API-01 enrolment API | The same QualityGatePort contract implemented once; EmployeeRepository.insert_employee and FaceTemplateRepository | 6.0 and 6.1 |
| EPIC-API-06 operations | The J4 job name, the BulkEnrolJob contract and the worker task | ST-TEN03-003-BE-14, ST-TEN03-004-BE-01 |
| EPIC-TEN-07 audit log | Action codes enrolled, photo_replaced, bulk_started, bulk_finished, enrol_refused | ST-TEN03-001-BE-12 |
| EPIC-TEN-08 usage | A decision on counting (Q-014); no call today | Open point B-07 |
| EPIC-API-07 privacy | Proof that photos are not kept (test 009, S tests) | Slice 6.9 |

### 8.4 Risks

| Risk | Effect | Handling |
|---|---|---|
| {blue}500 photos and JPEG or PNG are assumptions (CQ-01){/blue} | Limits may be wrong for ABC | All limits are settings in UploadLimits |
| {blue}Many refusals on HR pictures{/blue} | Long reports | Measure on ABC's first 200 pictures (T-D7); reason codes tell what to retake |
| {blue}Bulk job slows checks on shared instances (HLD 6.3){/blue} | Slower gates during a big upload | Bounded pool in the worker (UploadLimits.worker_pool_size) |
| {blue}Staging slot is a place where a photo waits{/blue} | Looks like 'kept' | Encrypted, TTL, deleted on take; see D-01 |
| {blue}Estimate{/blue} | Allowance is 43 h for 11 stories; back end 20 h and front end both look small | Review before sprint planning (D-09) |

## 9. Build order

By dependency, not by story number (sprint allocation comes at sprint planning).

| Step | What | Why first | Stories |
|---|---|---|---|
| 1 | EPIC-SEC-01 platform classes, migration 0004 (EPIC-API-01), EPIC-TEN-02 foundation (port, repository, shell) | Everything calls them | - |
| 2 | Foundation 6.0: limits, face template model and repository, QualityGatePort, exceptions, permission row, size and route rows | Shared by all slices | 001 (6.0) |
| 3 | Slice 6.1 single enrolment with FakeQualityGate | Smallest full path; proves the transaction | US-TEN03-001 |
| 4 | Slice 6.2 replace | Reuses 6.1 services | US-TEN03-002 |
| 5 | Migration 0010, staging, job repository, slice 6.3 bulk start | Needs the job tables | US-TEN03-003 |
| 6 | Slice 6.4 worker task, report route | Needs the job and the staging slot | US-TEN03-004 |
| 7 | Slices 6.5, 6.6, 6.7, 6.8 front end in this order | Each needs the contract before it | US-TEN03-005 to 008 |
| 8 | Slice 6.9 tests; swap FakeQualityGate and InMemoryGroupDirectory for the real adapters when EPIC-API-01, EPIC-API-03 and EPIC-TEN-04 land | Needs everything | US-TEN03-009 to 011 |

## 10. Test plan summary

Counted from the test plans of the stories file (one J and one P or E per functional criterion, one S per security criterion, one C per contract or screen). Result folders: `docs/releases/R<n>/sprints/S<nn>/test-results/{unit-backend-pytest, unit-frontend-vitest, api-pytest, e2e-playwright, security}/`. Tools: pytest (back end), Vitest and Playwright (front end).

| Story | J unit | P API | E journey | C contract | S security | Total |
|---|---|---|---|---|---|---|
| US-TEN03-001 | 7 | 7 | 0 | 1 | 8 | 23 |
| US-TEN03-002 | 2 | 2 | 0 | 1 | 3 | 8 |
| US-TEN03-003 | 5 | 5 | 0 | 1 | 9 | 20 |
| US-TEN03-004 | 4 | 4 | 0 | 1 | 6 | 15 |
| US-TEN03-005 | 5 | 0 | 5 | 1 | 3 | 14 |
| US-TEN03-006 | 2 | 0 | 2 | 1 | 4 | 9 |
| US-TEN03-007 | 2 | 0 | 2 | 1 | 2 | 7 |
| US-TEN03-008 | 2 | 0 | 2 | 1 | 1 | 6 |
| US-TEN03-009 | 0 | 2 | 2 | 0 | 1 | 5 |
| US-TEN03-010 | 0 | 0 | 0 | 0 | 1 | 1 |
| US-TEN03-011 | 0 | 2 | 2 | 0 | 5 | 9 |
| **Total** | 29 | 22 | 15 | 8 | 43 | 117 |

The S tests are the ones behind the OWASP table (section 7a); a control class is 'built' only when its S test passes. The dedicated OWASP, negative-case and performance suites (letters O, N, F) are listed here by name once their skills exist: none is counted yet.

**UX tests (one per screen and state, in `frontend/tests/ux`; counted separately).**

| ID | Screen and state | HF source |
|---|---|---|
| UX-TEN10-01 | Employee Photo Upload main, One employee tab | images/TEN-10-employee-photo-upload_main.png |
| UX-TEN10-02 | Many employees tab (photos and list) | HF page, second tab |
| UX-TEN10-03 | Upload in progress with result report | images/TEN-10-employee-photo-upload_upload-in-progress.png |
| UX-TEN10-04 | Large upload: 'Too many photos for one upload' | images/TEN-10-employee-photo-upload_large-upload.png |
| UX-TEN10-05 | {blue}Single result: accepted and refused (suggested, not drawn){/blue} | none (B-02, gap) |
| UX-TEN10-06 | {blue}Viewer: read-only note, no form (suggested, not drawn){/blue} | none (B-02) |
| UX-TEN10-07 | {blue}Tenant suspended message (suggested, not drawn){/blue} | none |

**Workflow and integration journeys.**

| ID | Journey | Stories | Notes |
|---|---|---|---|
| WF-W4 | Upload employee photos in bulk: choose, start, leave, return, read the report, retake refused ones | 003 to 007, 011 | Playwright (BulkUploadJourneySpec) |
| WF-W4-single | Enrol one employee, see them in Employee List | 001, 005 | Playwright, with EPIC-TEN-02 |
| IT-TEN03-01 | Console and API give the same reason codes; no photo bytes anywhere | 009 | pytest API; FakeQualityGate until EPIC-API-01 and EPIC-API-03 |
| IT-TEN03-02 | Role, tenant, limit and replay matrix | 011 | pytest security suite |
| IT-TEN03-03 | Replace a photo: earlier record no longer matches, new one does | 002, 011 | pytest API |

## 11. Open points with a suggested answer

From Appendix B of the epic (B-01 to B-12) and design questions met while writing this LLD (D-01 onward). The suggested answers are {blue}Suggested - to confirm{/blue}; the owner decides.

| No. | Point | Suggested answer |
|---|---|---|
| B-01 | Replace a photo has no screen control | {blue}Add a Replace photo action to Employee List and draw it{/blue} |
| B-02 | No Viewer state on the page | {blue}Viewer cannot upload; show ViewerNote; the server refuses anyway{/blue} |
| B-03 | List template and how a photo is matched to its row | {blue}CSV of employee_id, name, group_id; photo file named by employee id{/blue} |
| B-04 | File types, largest upload, source of the list (CQ-01, Q-005, Q-010) | {blue}Keep 500 and JPEG or PNG until ABC answers; all are settings{/blue} |
| B-05 | Is the report kept, for how long, downloadable? | {blue}Keep 3 months; offer a CSV download later{/blue} |
| B-06 | Duplicate employee id: refuse or replace? | {blue}Refuse and point to Replace photo{/blue} |
| B-07 | Does enrolment count against the allowance (Q-014)? | {blue}Not counted{/blue} |
| B-08 | A single photo gives a weaker live-person check than the API burst | {blue}Uploads use the single-photo check and the page says so; the reply carries the tier{/blue} |
| B-09 | Console and device enrolment are two routes to one pipeline | {blue}Confirm both call the same pipeline service through QualityGatePort{/blue} |
| B-10 | Where the report (personal data) is stored | {blue}Table enrolment_job_rows, encrypted at rest, deleted with the tenant and after 3 months{/blue} |
| B-11 | CR-baseline of the security criteria (G-2, Q-018) | Project owner decides |
| B-12 | FR-044.2 says TLS 1.3; HLD and baseline say 1.2 or higher | {blue}Align the FRD and the HLD{/blue} |
| D-01 | Where do bulk photos wait between the API and the worker? The criterion forbids a photo in a queue message | {blue}An encrypted Redis slot with a TTL of 2 hours, deleted when each row is processed (PhotoStagingPort). Alternative: process in the API process (no worker), which loses the 'leave the page' benefit if the process restarts{/blue} |
| D-02 | Annex C makes (tenant, group, employee id) unique; the contract says new in the tenant | {blue}Unique index on (tenant_id, external_user_id); check in the service too (same point as EPIC-TEN-02 D-01){/blue} |
| D-03 | The stories say upload_jobs; HLD has enrolment_jobs with result_ref in object storage | {blue}Use enrolment_jobs and a table enrolment_job_rows; no object storage in Phase 1{/blue} |
| D-04 | Page examples FACE_TOO_SMALL and SPOOF_SUSPECTED are not in Annex D.5 (which has SPOOF_DETECTED_*) | {blue}The pipeline returns Annex D.5 codes; the page text is aligned to them; test 009 fails until then{/blue} |
| D-05 | Annex D.1 says base64 in JSON; 500 photos need multipart | {blue}Single and replace use JSON base64; bulk uses multipart; amend Annex D{/blue} |
| D-06 | Path of the job route and the form of job_id (HLD: bigint) | {blue}GET /admin/v1/jobs/{job_id} in jobs_router.py under routers/employees; job_id is an opaque string made from the bigint plus a random part{/blue} |
| D-07 | Job end state: Annex C says done, the contract says finished | {blue}Store done, say finished in the API{/blue} |
| D-08 | Method names of platform classes are placeholders | {blue}Align when the EPIC-SEC-01 LLD is accepted{/blue} |
| D-09 | Estimate: back end 20 h and front end 23 h look small | {blue}Review against the estimation workbook before the sprint plan{/blue} |

## 12. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First LLD (pass 1: document only, no pseudo-code files yet) |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.
