# Sub-tasks US-TEN03-001 Tenant Admin enrols one employee with a photo (server) (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the story, the LLD or the decision register. Paths are relative to `source-code/`. Sizes are relative; hours are shared out at sprint planning.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives the cards of one story: the file, the class and method, what to do, what it needs, the test written first and when it is done. The LLD reserved the IDs; none is changed here.

| Item | Value |
|---|---|
| Story | US-TEN03-001 Tenant Admin enrols one employee with a photo (server) (BE) |
| Epic | EPIC-TEN-03 |
| Built from | LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md (slices 6.0, 6.1); stories.json v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`) |
| Sub-tasks (cards) | 20 |
| Criteria | 15 (7 functional, 8 security) |
| Pseudo-code | Not yet written (pass 2). Each card points to the LLD steps; the pseudo-code is copied from the LLD when pass 2 exists |
| Version | v0.1 draft, 5 December 2026 |

**Test-letter note.** J is a unit test (pytest for the back end, Vitest for the front end), P a pytest API test, E a Playwright journey, S a security test, UX a screen-state check. A full test id is `TC-TEN03-001-<letter><nn>`.

## 2. Acceptance criteria and tests

One row per criterion. A functional criterion has the pair J (unit) and P (API); a security criterion has one security test S. The functional numbers count in order; security criteria are counted separately.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN03-001-A1 | AC-TEN-10-02 | Given valid employee ID, name, group and a photo that passes the quality and live-person check, when the admin enrols, then the employee is created in that group with a face record and appears in Employee List. The employee, the face record and the audit entry are written together; if one cannot be written, none remains. | TC-TEN03-001-J01, TC-TEN03-001-P01 | ST-TEN03-001-BE-17, ST-TEN03-001-BE-18 |
| TEN03-001-A2 | AC-TEN-10-03 | Given a single photo that is refused by the quality or live-person check, when the admin enrols it, then no employee is created and the reply shows the reason code and a hint. | TC-TEN03-001-J02, TC-TEN03-001-P02 | ST-TEN03-001-BE-17, ST-TEN03-001-BE-18 |
| TEN03-001-A3 | AC-TEN-10-04 | Given a file that is not a JPEG or PNG picture, when it is sent, then it is refused with a clear message and nothing is sent for processing. | TC-TEN03-001-J03, TC-TEN03-001-P03 | ST-TEN03-001-BE-17, ST-TEN03-001-BE-18 |
| TEN03-001-A4 | AC-TEN-10-10 | Given any upload, when the face record has been made or the photo refused, then the photo is not kept anywhere (no file, database field, queue message, log line or report holds the image); only the face template and quality figures are kept. | TC-TEN03-001-J04, TC-TEN03-001-P04 | ST-TEN03-001-BE-17, ST-TEN03-001-BE-18 |
| TEN03-001-A5 | AC-TEN-10-12 | {blue}Given an employee ID that already exists in the group, when the admin enrols it, then the reply says so and no second employee is created; replacing the photo is done through FR-012.5.{/blue} | TC-TEN03-001-J05, TC-TEN03-001-P05 | ST-TEN03-001-BE-17, ST-TEN03-001-BE-18 |
| TEN03-001-A6 | AC-TEN-10-13 | {blue}Given a user with the Viewer role, when they send an enrolment, then the server refuses it and nothing is created.{/blue} | TC-TEN03-001-J06, TC-TEN03-001-P06 | ST-TEN03-001-BE-13, ST-TEN03-001-BE-17 |
| TEN03-001-A7 | AC-TEN-10-14 | {blue}Given the tenant is suspended, when an admin tries to enrol, then the action is refused with the tenant-suspended reason and nothing is created (P-D4).{/blue} | TC-TEN03-001-J07, TC-TEN03-001-P07 | ST-TEN03-001-BE-13, ST-TEN03-001-BE-17 |
| TEN03-001-A8 | AC-SEC-TEN-10-01 | Given a Viewer (20002), or any role without the right, when they call single enrolment directly on the API, then the server refuses with the standard error, creates nothing and writes a security-log entry. | TC-TEN03-001-S01 | ST-TEN03-001-BE-13 |
| TEN03-001-A9 | AC-SEC-TEN-10-02 | Given a signed-in user of tenant A, when they send a group or employee identifier of tenant B, then nothing of tenant B is created, changed or returned. | TC-TEN03-001-S02 | ST-TEN03-001-BE-18 |
| TEN03-001-A10 | AC-SEC-TEN-10-03 | Given a call with no valid sign-in or an expired session, when it posts a photo, then it is refused and the photo is not read. | TC-TEN03-001-S03 | ST-TEN03-001-BE-13 |
| TEN03-001-A11 | AC-SEC-TEN-10-04 | Given a file that is not a JPEG or PNG by its content (whatever its name), is damaged, has an unsafe name, is larger than the stated size (12 MB per picture, 413) or has a picture size that would exhaust memory, when it is uploaded, then it is refused with the standard error and a reason code, and nothing is processed. | TC-TEN03-001-S04 | ST-TEN03-001-BE-02, ST-TEN03-001-BE-17 |
| TEN03-001-A12 | AC-SEC-TEN-10-07 | Given Enrol is sent twice (double click, retry, replay with the same idempotency key), when the second arrives, then it has no second effect: one employee only. | TC-TEN03-001-S05 | ST-TEN03-001-BE-13 |
| TEN03-001-A13 | AC-SEC-TEN-10-09 | Given the logs, error replies, job results and storage after an upload, when they are scanned, then no photo, face template or vector is found, and error messages do not echo the photo. | TC-TEN03-001-S06 | ST-TEN03-001-BE-07, ST-TEN03-001-BE-18 |
| TEN03-001-A14 | AC-SEC-TEN-10-11 | Given a single enrolment or a refusal, when it happens, then an entry with who, what, when and result is written to the audit log without the picture. | TC-TEN03-001-S07 | ST-TEN03-001-BE-18 |
| TEN03-001-A15 | AC-SEC-TEN-10-13 | {blue}Given a platform user (Platform Super Admin 10001 or Platform Support 10002), when they try to enrol for a tenant, then it is refused.{/blue} | TC-TEN03-001-S08 | ST-TEN03-001-BE-09 |

Test files. J: ST-TEN03-001-BE-20 (file named on the card).
P: {blue}`backend/tests/api/test_us_ten03_001.py`{/blue}. S: {blue}`backend/tests/security/test_us_ten03_001.py`{/blue}, saved under `.../test-results/security/`. File names are suggested; the LLD names only the J file.

## 3. What must exist first

| Needed | From | Why | Stand-in until it exists |
|---|---|---|---|
| Reuse Session and role guards of the console API; SessionAuthenticationService.authenticate | EPIC-SEC-01 | All routes (A01, A07); call it, do not rebuild it | Fake in the unit tests |
| Reuse RolePermissionPolicy.is_allowed | EPIC-SEC-01 | ST-TEN03-001-BE-09; call it, do not rebuild it | Fake in the unit tests |
| Reuse Idempotency helper IdempotencyService.run_once (Idempotency-Key header, repeat gives the first result) | EPIC-SEC-01 | Single, replace, bulk start; call it, do not rebuild it | Fake in the unit tests |
| Reuse AuditService.record | EPIC-SEC-01 | Single, replace, bulk start and end; call it, do not rebuild it | Fake in the unit tests |
| Reuse BodySizeMiddleware.dispatch (413 above the limit) | EPIC-SEC-01 | ST-TEN03-001-BE-11; call it, do not rebuild it | Fake in the unit tests |
| Reuse RateLimitService.check | EPIC-SEC-01 | Upload routes (AC-SEC-TEN-10-06); call it, do not rebuild it | Fake in the unit tests |
| Reuse ImageCheck (content, size and decode check; image not stored) in libs/ml_runtime | EPIC-SEC-01 | PhotoValidationService; call it, do not rebuild it | Fake in the unit tests |
| Reuse NoStoreMiddleware, LogMaskingFilter, base exception handler, request schema rules, presenter rule | EPIC-SEC-01 | All replies; call it, do not rebuild it | Fake in the unit tests |
| Quality and live-person gate, template | EPIC-API-01, EPIC-API-03 | INTERNAL-CONFIRMED (shared interface TBD-Future); used in 6.1, 6.2, 6.4; reached by QualityGatePort.assess; adapter wraps EnrollmentPipelineService | FakeQualityGate (tests) with fixed outcomes by file name |
| Group list and group state | EPIC-TEN-04 | INTERNAL-CONFIRMED; used in 6.1, 6.3, 6.5; reached by GroupDirectoryPort (declared by EPIC-TEN-02); useActiveGroups | InMemoryGroupDirectory; fixture list |
| Employee model, face template model, enrolment_jobs | EPIC-API-01 (migration 0004) | INTERNAL-CONFIRMED; used in 6.0, 6.3; reached by Shared model files | This epic creates the model files if absent |
| Employee list shows the new employees | EPIC-TEN-02 | INTERNAL-CONFIRMED; used in 6.1; reached by Same employees table | - |
| Allowance counting (does enrolment count?) | EPIC-TEN-08, EPIC-PLT-02 (Q-014) | INTERNAL-TBD-Future; used in 6.1 to 6.4; reached by Not counted (assumed) | No call; nothing to stand in for |
| Foundation cards of this story (slice 6.0): ST-TEN03-001-BE-01, ST-TEN03-001-BE-02, ST-TEN03-001-BE-03, ST-TEN03-001-BE-04, ST-TEN03-001-BE-05, ST-TEN03-001-BE-06, ST-TEN03-001-BE-07, ST-TEN03-001-BE-08, ST-TEN03-001-BE-09, ST-TEN03-001-BE-10, ST-TEN03-001-BE-11, ST-TEN03-001-BE-12 | This story | Shared by the slices of the epic | - |
| ST-TEN02-001-BE-01 | another epic | ST-TEN03-001-BE-01 extends the same file | Create the file; the other story adds its part |
| ST-TEN02-002-BE-09 | another epic | ST-TEN03-001-BE-12 extends the same file | Create the file; the other story adds its part |
| ST-TEN02-001-BE-14 | another epic | ST-TEN03-001-BE-19 extends the same file | Create the file; the other story adds its part |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN03-001-BE-20 | all: J01, P01, J02, P02, J03, P03, J04, P04, J05, P05, J06, P06, J07, P07, S01, S02, S03, S04, S05, S06, S07, S08 | Test pack: write every test of the story from the criteria, as failing placeholders |
| 2 | ST-TEN03-001-BE-02 | S04 | UploadLimits: max_photos 500, max_picture_bytes 12 MB, max_bulk_body_bytes 50 MB, uploads_per_minute, worker_pool_size; check_picture_bytes, check_photo_count |
| 3 | ST-TEN03-001-BE-01 | none of its own | public door: add EnrollmentService, BulkUploadService, BulkJobService, QualityGatePort, PhotoStagingPort |
| 4 | ST-TEN03-001-BE-09 | S08 | RolePermissionPolicy: add permission employees.enrol (20001 only); 20002, 10001, 10002 have none |
| 5 | ST-TEN03-001-BE-10 | none of its own | NoStoreMiddleware: add /admin/v1/jobs* to the sensitive route list (employees* added by EPIC-TEN-02) |
| 6 | ST-TEN03-001-BE-11 | none of its own | BodySizeMiddleware: per-route limits (single enrol about 16 MB as base64; bulk 50 MB) read from UploadLimits; 413 above |
| 7 | ST-TEN03-001-BE-12 | none of its own | EmployeeAuditAction: add enrolled, photo_replaced, bulk_started, bulk_finished, enrol_refused |
| 8 | ST-TEN03-001-BE-03 | none of its own | FaceTemplateModel: embedding vector(512), embed_model_version, quality_metrics, is_current |
| 9 | ST-TEN03-001-BE-06 | none of its own | QualityGatePort: assess(photo, mode); GateResult: embedding, quality, tier; GateRefusal: reason_code, hint |
| 10 | ST-TEN03-001-BE-04 | none of its own | FaceTemplateRepository (Protocol): add_current, supersede_current |
| 11 | ST-TEN03-001-BE-19 | none of its own | EmployeeRepository: add insert_employee, exists_in_tenant; DatabaseEmployeeRepository: insert_employee, exists_in_tenant |
| 12 | ST-TEN03-001-BE-05 | none of its own | DatabaseFaceTemplateRepository: add_current, supersede_current (one current row per employee) |
| 13 | ST-TEN03-001-BE-07 | S06 | PhotoRejectedException: to_body (reason code and hint only, never the picture); 422 |
| 14 | ST-TEN03-001-BE-08 | none of its own | DuplicateEmployeeException (DUPLICATE_EMPLOYEE_ID, 409) |
| 15 | ST-TEN03-001-BE-14 | none of its own | EnrolEmployeeRequest: validate_text, validate_photo_base64 (size before decoding), forbid unknown fields |
| 16 | ST-TEN03-001-BE-15 | none of its own | EnrolEmployeeResponse: employee_id, group_id, quality, tier (no photo, no template) |
| 17 | ST-TEN03-001-BE-17 | J01, P01, J02, P02, J03, P03, J04, P04, J05, P05, J06, P06, J07, P07, S04 | PhotoValidationService: check_photo (type by content, size, picture dimensions, damaged file; uses ImageCheck of libs/ml_runtime) |
| 18 | ST-TEN03-001-BE-18 | J01, P01, J02, P02, J03, P03, J04, P04, J05, P05, S02, S06, S07 | EnrollmentService: enrol_single, resolve_group |
| 19 | ST-TEN03-001-BE-16 | none of its own | EnrolPresenter: present |
| 20 | ST-TEN03-001-BE-13 | J06, P06, J07, P07, S01, S03, S05 | photo_upload_router: enrol_employee (POST /admin/v1/employees, Idempotency-Key header) |

## 5. The sub-tasks

### ST-TEN03-001-BE-01 public door: add EnrollmentService, BulkUploadService, BulkJobService, QualityGa

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/__init__.py` (Extend) |
| Classes and methods | public door: add EnrollmentService, BulkUploadService, BulkJobService, QualityGatePort, PhotoStagingPort |
| What to do | Add the public names to the library door: public door: add EnrollmentService, BulkUploadService, BulkJobService, QualityGatePort, PhotoStagingPort. Other libraries import only from here (rule B17).<br>DR-17: QualityGatePort is declared in `libs/pipeline/ports` and is not re-declared in the employees door.<br>Behaviour: as the LLD 6.0 class row says. |
| Depends on | ST-TEN03-001-BE-20 (tests first); ST-TEN02-001-BE-01 (same file, built first); Port QualityGatePort (EPIC-API-01, EPIC-API-03); stand-in: FakeQualityGate (tests) with fixed outcomes by file name; Port PhotoStagingPort (declared in this epic) |
| Test first | No test id of its own. Written first in ST-TEN03-001-BE-20. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-001-BE-02 UploadLimits: max_photos 500, max_picture_bytes 12 MB, max_bulk_body_bytes 50 MB

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/config/upload_limits.py` (New) |
| Classes and methods | UploadLimits: max_photos 500, max_picture_bytes 12 MB, max_bulk_body_bytes 50 MB, uploads_per_minute, worker_pool_size; check_picture_bytes, check_photo_count |
| What to do | Write the typed settings class: UploadLimits: max_photos 500, max_picture_bytes 12 MB, max_bulk_body_bytes 50 MB, uploads_per_minute, worker_pool_size; check_picture_bytes, check_photo_count. Fixed safe defaults; every limit is a setting.<br>Behaviour: as the LLD 6.0 class row says.<br>Call the platform class; do not rebuild it: Reuse BodySizeMiddleware (EPIC-SEC-01). |
| Depends on | ST-TEN03-001-BE-20 (tests first); Reuse BodySizeMiddleware (EPIC-SEC-01) |
| Test first | TC-TEN03-001-S04. Written first in ST-TEN03-001-BE-20. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| OWASP | A04 · AC-SEC-TEN-10-04 · Picture size over 12 MB (413) and pictures that would exhaust memory are refused |
| Done when | the unit tests that touch this file pass; the security test S04 of AC-SEC-TEN-10-04 passes, and `@owasp A04 AC-SEC-TEN-10-04` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-001-BE-03 FaceTemplateModel: embedding vector(512), embed_model_version, quality_metrics, 

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/models/face_template_model.py` (New) |
| Classes and methods | FaceTemplateModel: embedding vector(512), embed_model_version, quality_metrics, is_current |
| What to do | Write the model: FaceTemplateModel: embedding vector(512), embed_model_version, quality_metrics, is_current.<br>DR-11: The tables employees and face_templates come from migration 0011 biometrics (EPIC-API-01); LLD says 0004.<br>Behaviour: as the LLD 6.0 class row says. |
| Depends on | ST-TEN03-001-BE-20 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN03-001-BE-20. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-001-BE-04 FaceTemplateRepository (Protocol): add_current, supersede_current

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/repositories/face_template/contract.py` (New) |
| Classes and methods | FaceTemplateRepository (Protocol): add_current, supersede_current |
| What to do | Declare the repository contract (a Protocol): FaceTemplateRepository (Protocol): add_current, supersede_current. Every method takes the tenant scope.<br>Behaviour: as the LLD 6.0 class row says. |
| Depends on | ST-TEN03-001-BE-20 (tests first); ST-TEN03-001-BE-03 |
| Test first | No test id of its own. Written first in ST-TEN03-001-BE-20. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-001-BE-05 DatabaseFaceTemplateRepository: add_current, supersede_current (one current row 

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/employees/repositories/face_template/database.py` (New)<br>`backend/libs/employees/repositories/face_template/__init__.py` (New) |
| Classes and methods | DatabaseFaceTemplateRepository: add_current, supersede_current (one current row per employee) |
| What to do | Write the database repository: DatabaseFaceTemplateRepository: add_current, supersede_current (one current row per employee). Bound parameters only, and the tenant filter on every method.<br>Behaviour: as the LLD 6.0 class row says. |
| Depends on | ST-TEN03-001-BE-20 (tests first); ST-TEN03-001-BE-04; ST-TEN03-001-BE-03 |
| Test first | No test id of its own. Written first in ST-TEN03-001-BE-20. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-001-BE-06 QualityGatePort: assess(photo, mode); GateResult: embedding, quality, tier; Gate

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/pipeline/ports/quality_gate_port.py` (New)<br>DR-17: LLD says `backend/libs/employees/ports/quality_gate_port.py`; the register wins. |
| Classes and methods | QualityGatePort: assess(photo, mode); GateResult: embedding, quality, tier; GateRefusal: reason_code, hint |
| What to do | Declare the port: QualityGatePort: assess(photo, mode); GateResult: embedding, quality, tier; GateRefusal: reason_code, hint. The adapter and the stand-in implement it.<br>DR-17: The quality-gate port lives in `libs/pipeline/ports` (LLD says `libs/employees/ports`). Stand-ins are bound only when `PIPELINE_STAND_INS=true`.<br>Behaviour: as the LLD 6.0 class row says. |
| Depends on | ST-TEN03-001-BE-20 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN03-001-BE-20. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-001-BE-07 PhotoRejectedException: to_body (reason code and hint only, never the picture); 

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/errors/photo_rejected_exception.py` (New) |
| Classes and methods | PhotoRejectedException: to_body (reason code and hint only, never the picture); 422 |
| What to do | Write the exception class(es): PhotoRejectedException: to_body (reason code and hint only, never the picture); 422. The body carries a code and a hint only, never user data.<br>DR-16: One PhotoRejectedException carries a RejectionCode; no file per code. FACE_TOO_SMALL and SPOOF_SUSPECTED are mapped to the Annex D codes.<br>Behaviour: as the LLD 6.0 class row says. |
| Depends on | ST-TEN03-001-BE-20 (tests first) |
| Test first | TC-TEN03-001-S06. Written first in ST-TEN03-001-BE-20. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| OWASP | A02 · AC-SEC-TEN-10-09 · Error bodies for a refused photo carry the reason code and hint only, never the picture |
| Done when | the unit tests that touch this file pass; the security test S06 of AC-SEC-TEN-10-09 passes, and `@owasp A02 AC-SEC-TEN-10-09` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-001-BE-08 DuplicateEmployeeException (DUPLICATE_EMPLOYEE_ID, 409)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/errors/duplicate_employee_exception.py` (New) |
| Classes and methods | DuplicateEmployeeException (DUPLICATE_EMPLOYEE_ID, 409) |
| What to do | Write the exception class(es): DuplicateEmployeeException (DUPLICATE_EMPLOYEE_ID, 409). The body carries a code and a hint only, never user data.<br>Behaviour: as the LLD 6.0 class row says. |
| Depends on | ST-TEN03-001-BE-20 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN03-001-BE-20. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-001-BE-09 RolePermissionPolicy: add permission employees.enrol (20001 only); 20002, 10001,

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/access/policies/role_permission_policy.py` (Extend) (file of its owner, not yet in the skeleton) |
| Classes and methods | RolePermissionPolicy: add permission employees.enrol (20001 only); 20002, 10001, 10002 have none |
| What to do | Add the data rows to the platform class that EPIC-SEC-01 owns: RolePermissionPolicy: add permission employees.enrol (20001 only); 20002, 10001, 10002 have none. Rows only; no new logic.<br>DR-20: Platform roles 10001 and 10002 are refused on tenant routes (the blue criterion AC-SEC-TEN-10-13 is decided).<br>Behaviour: as the LLD 6.0 class row says.<br>Call the platform class; do not rebuild it: Reuse RolePermissionPolicy (EPIC-SEC-01). |
| Depends on | ST-TEN03-001-BE-20 (tests first); Reuse RolePermissionPolicy (EPIC-SEC-01) |
| Test first | TC-TEN03-001-S08. Written first in ST-TEN03-001-BE-20. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| OWASP | A01 · AC-SEC-TEN-10-13 · Platform users 10001 and 10002 cannot enrol or upload for a tenant |
| Done when | the unit tests that touch this file pass; the security test S08 of AC-SEC-TEN-10-13 passes, and `@owasp A01 AC-SEC-TEN-10-13` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-001-BE-10 NoStoreMiddleware: add /admin/v1/jobs* to the sensitive route list (employees* a

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/middleware/no_store_middleware.py` (Extend) (file of its owner, not yet in the skeleton) |
| Classes and methods | NoStoreMiddleware: add /admin/v1/jobs* to the sensitive route list (employees* added by EPIC-TEN-02) |
| What to do | Add the data rows to the platform class that EPIC-SEC-01 owns: NoStoreMiddleware: add /admin/v1/jobs* to the sensitive route list (employees* added by EPIC-TEN-02). Rows only; no new logic.<br>Behaviour: as the LLD 6.0 class row says. |
| Depends on | ST-TEN03-001-BE-20 (tests first); Reuse NoStoreMiddleware (EPIC-SEC-01) |
| Test first | No test id of its own. Written first in ST-TEN03-001-BE-20. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-001-BE-11 BodySizeMiddleware: per-route limits (single enrol about 16 MB as base64; bulk 5

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/middleware/body_size_middleware.py` (Extend) (file of its owner, not yet in the skeleton) |
| Classes and methods | BodySizeMiddleware: per-route limits (single enrol about 16 MB as base64; bulk 50 MB) read from UploadLimits; 413 above |
| What to do | Add the data rows to the platform class that EPIC-SEC-01 owns: BodySizeMiddleware: per-route limits (single enrol about 16 MB as base64; bulk 50 MB) read from UploadLimits; 413 above. Rows only; no new logic.<br>DR-10: 413 uses `PayloadTooLargeException` (EPIC-SEC-01), not a class of this epic.<br>Behaviour: as the LLD 6.0 class row says. |
| Depends on | ST-TEN03-001-BE-20 (tests first); Reuse BodySizeMiddleware (EPIC-SEC-01) |
| Test first | No test id of its own. Written first in ST-TEN03-001-BE-20. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-001-BE-12 EmployeeAuditAction: add enrolled, photo_replaced, bulk_started, bulk_finished, 

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/enums/employee_audit_action_enum.py` (Extend) (the file is created first by ST-TEN02-002-BE-09) |
| Classes and methods | EmployeeAuditAction: add enrolled, photo_replaced, bulk_started, bulk_finished, enrol_refused |
| What to do | Write the enum: EmployeeAuditAction: add enrolled, photo_replaced, bulk_started, bulk_finished, enrol_refused.<br>Behaviour: as the LLD 6.0 class row says. |
| Depends on | ST-TEN03-001-BE-20 (tests first); ST-TEN02-002-BE-09 (same file, built first) |
| Test first | No test id of its own. Written first in ST-TEN03-001-BE-20. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-001-BE-13 photo_upload_router: enrol_employee (POST /admin/v1/employees, Idempotency-Key h

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/employees/photo_upload_router.py` (New) |
| Classes and methods | photo_upload_router: enrol_employee (POST /admin/v1/employees, Idempotency-Key header) |
| What to do | Add the route handler in the router file. Keep it thin: guard, schema, one service call, presenter. No business rule here. Handler: photo_upload_router: enrol_employee (POST /admin/v1/employees, Idempotency-Key header).<br>Steps, in order:<br>1. Guard: valid session, role employees.enrol (Tenant Admin only), tenant writable; a Viewer or platform user is refused and a security-log entry is written (SessionAuthenticationService.authenticate; RolePermissionPolicy.is_allowed; tenant_writable_dependency).<br>2. Body size and rate limit (picture up to 12 MB, 413 above; uploads per minute) (BodySizeMiddleware.dispatch; RateLimitService.check).<br>3. Require the Idempotency-Key; a repeat with the same key returns the first reply (IdempotencyService.run_once).<br>Call the platform class; do not rebuild it: Reuse IdempotencyService (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse session and role guards (EPIC-SEC-01). |
| Depends on | ST-TEN03-001-BE-20 (tests first); ST-TEN03-001-BE-14; ST-TEN03-001-BE-15; ST-TEN03-001-BE-16; ST-TEN03-001-BE-17; ST-TEN03-001-BE-18; Reuse SessionAuthenticationService (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse IdempotencyService (EPIC-SEC-01); Reuse BodySizeMiddleware (EPIC-SEC-01); Reuse RateLimitService (EPIC-SEC-01); Reuse session and role guards (EPIC-SEC-01) |
| Test first | TC-TEN03-001-J06, TC-TEN03-001-P06, TC-TEN03-001-J07, TC-TEN03-001-P07, TC-TEN03-001-S01, TC-TEN03-001-S03, TC-TEN03-001-S05. Written first in ST-TEN03-001-BE-20. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table |
| OWASP | A01 · AC-SEC-TEN-10-01 · A Viewer or any role without employees.enrol cannot enrol, replace or bulk upload; refusal writes a security-log entry<br>A01 · AC-SEC-TEN-10-03 · A call with no valid sign-in is refused before the photo is read<br>A04 · AC-SEC-TEN-10-07 · Enrol or Start upload sent twice with the same key has no second effect (one employee, one job) |
| Done when | tests J06, P06, J07, P07 pass; the security test S01, S03, S05 of AC-SEC-TEN-10-01, AC-SEC-TEN-10-03, AC-SEC-TEN-10-07 passes, and `@owasp A01 AC-SEC-TEN-10-01` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401: S03; 403: J06, S01, S08; 404: S02; 409: J05; 413: S04; 422: J02, S04; 400: J03, S04; 500 and network: no internal text in the body; shared handler tests of EPIC-SEC-01 (no 500 branch is added here)<br>Not applicable: rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-001-BE-14 EnrolEmployeeRequest: validate_text, validate_photo_base64 (size before decoding

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/employees/enrol_request_schema.py` (New) |
| Classes and methods | EnrolEmployeeRequest: validate_text, validate_photo_base64 (size before decoding), forbid unknown fields |
| What to do | Write the request or response model: EnrolEmployeeRequest: validate_text, validate_photo_base64 (size before decoding), forbid unknown fields. Refuse unknown fields; validate before any work; a reply never holds a photo, a template or a secret.<br>Steps, in order:<br>1. Validate employee_id (1 to 64 of letters, digits, dot, dash, underscore), name (1 to 100, no markup), group_id; refuse unknown fields (EnrolEmployeeRequest.validate_text).<br>2. Decode the photo and check it by content (JPEG or PNG), size, picture dimensions, not damaged; unsafe file name refused (EnrolEmployeeRequest.validate_photo_base64; PhotoValidationService.check_photo). |
| Depends on | ST-TEN03-001-BE-20 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN03-001-BE-20. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-001-BE-15 EnrolEmployeeResponse: employee_id, group_id, quality, tier (no photo, no templa

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/employees/enrol_response_schema.py` (New) |
| Classes and methods | EnrolEmployeeResponse: employee_id, group_id, quality, tier (no photo, no template) |
| What to do | Write the request or response model: EnrolEmployeeResponse: employee_id, group_id, quality, tier (no photo, no template). Refuse unknown fields; validate before any work; a reply never holds a photo, a template or a secret.<br>Behaviour: as the LLD 6.1 class row says. |
| Depends on | ST-TEN03-001-BE-20 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN03-001-BE-20. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-001-BE-16 EnrolPresenter: present

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/presenters/enrol_presenter.py` (New) |
| Classes and methods | EnrolPresenter: present |
| What to do | Write the presenter: EnrolPresenter: present. It shapes the reply and drops everything not listed.<br>Steps, in order:<br>1. Drop the photo bytes; present quality figures and tier only (EnrolPresenter.present). |
| Depends on | ST-TEN03-001-BE-20 (tests first); ST-TEN03-001-BE-14; ST-TEN03-001-BE-15 |
| Test first | No test id of its own. Written first in ST-TEN03-001-BE-20. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-001-BE-17 PhotoValidationService: check_photo (type by content, size, picture dimensions, 

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/employees/services/photo_validation_service.py` (New) |
| Classes and methods | PhotoValidationService: check_photo (type by content, size, picture dimensions, damaged file; uses ImageCheck of libs/ml_runtime) |
| What to do | Write the service: PhotoValidationService: check_photo (type by content, size, picture dimensions, damaged file; uses ImageCheck of libs/ml_runtime). Keep each method under 30 lines and the class under 250.<br>DR-10: A refused picture raises `InvalidImageException` (EPIC-SEC-01).<br>Steps, in order:<br>1. Guard: valid session, role employees.enrol (Tenant Admin only), tenant writable; a Viewer or platform user is refused and a security-log entry is written (SessionAuthenticationService.authenticate; RolePermissionPolicy.is_allowed; tenant_writable_dependency).<br>2. Body size and rate limit (picture up to 12 MB, 413 above; uploads per minute) (BodySizeMiddleware.dispatch; RateLimitService.check).<br>3. Require the Idempotency-Key; a repeat with the same key returns the first reply (IdempotencyService.run_once).<br>4. Validate employee_id (1 to 64 of letters, digits, dot, dash, underscore), name (1 to 100, no markup), group_id; refuse unknown fields (EnrolEmployeeRequest.validate_text).<br>5. Decode the photo and check it by content (JPEG or PNG), size, picture dimensions, not damaged; unsafe file name refused (EnrolEmployeeRequest.validate_photo_base64; PhotoValidationService.check_photo).<br>6. Resolve the group inside the tenant; it must exist and be active (EnrollmentService.resolve_group; GroupDirectoryPort.get_group).<br>7. Refuse an employee id that already exists in the tenant (EmployeeRepository.exists_in_tenant).<br>8. Run the gate on the photo in memory (single-photo mode, tier 1) (QualityGatePort.assess).<br>9. One unit of work: insert the employee, insert the face record (is_current), write the audit entry; commit (UnitOfWork.begin; EmployeeRepository.insert_employee; FaceTemplateRepository.add_current; AuditService.record).<br>10. Drop the photo bytes; present quality figures and tier only (EnrolPresenter.present).<br>11. On a refusal write an audit entry (enrol_refused) without the picture (AuditService.record).<br>Call the platform class; do not rebuild it: Reuse ImageCheck of libs/ml_runtime (EPIC-SEC-01). |
| Depends on | ST-TEN03-001-BE-20 (tests first); ST-TEN03-001-BE-04; ST-TEN03-001-BE-19; ST-TEN03-001-BE-07; ST-TEN03-001-BE-08; ST-TEN03-001-BE-06; ST-TEN03-001-BE-03; ST-TEN03-001-BE-12; Reuse SessionAuthenticationService (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse IdempotencyService (EPIC-SEC-01); Reuse UnitOfWork (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01); Reuse BodySizeMiddleware (EPIC-SEC-01); Reuse RateLimitService (EPIC-SEC-01); Reuse ImageCheck (EPIC-SEC-01); Reuse ImageCheck of libs/ml_runtime (EPIC-SEC-01); Port GroupDirectoryPort (EPIC-TEN-04); stand-in: InMemoryGroupDirectory; fixture list; Port QualityGatePort (EPIC-API-01, EPIC-API-03); stand-in: FakeQualityGate (tests) with fixed outcomes by file name |
| Test first | TC-TEN03-001-J01, TC-TEN03-001-P01, TC-TEN03-001-J02, TC-TEN03-001-P02, TC-TEN03-001-J03, TC-TEN03-001-P03, TC-TEN03-001-J04, TC-TEN03-001-P04, TC-TEN03-001-J05, TC-TEN03-001-P05, TC-TEN03-001-J06, TC-TEN03-001-P06, TC-TEN03-001-J07, TC-TEN03-001-P07, TC-TEN03-001-S04. Written first in ST-TEN03-001-BE-20. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table |
| OWASP | A03 · AC-SEC-TEN-10-04 · A file that is not JPEG or PNG by content, is damaged, has an unsafe name or an oversized picture is refused; nothing is processed |
| Done when | tests J01, P01, J02, P02, J03, P03, J04, P04, J05, P05, J06, P06, J07, P07 pass; the security test S04 of AC-SEC-TEN-10-04 passes, and `@owasp A03 AC-SEC-TEN-10-04` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-001-BE-18 EnrollmentService: enrol_single, resolve_group

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/employees/services/enrollment_service.py` (New) |
| Classes and methods | EnrollmentService: enrol_single, resolve_group |
| What to do | Write the service: EnrollmentService: enrol_single, resolve_group. Keep each method under 30 lines and the class under 250.<br>Steps, in order:<br>1. Guard: valid session, role employees.enrol (Tenant Admin only), tenant writable; a Viewer or platform user is refused and a security-log entry is written (SessionAuthenticationService.authenticate; RolePermissionPolicy.is_allowed; tenant_writable_dependency).<br>2. Body size and rate limit (picture up to 12 MB, 413 above; uploads per minute) (BodySizeMiddleware.dispatch; RateLimitService.check).<br>3. Require the Idempotency-Key; a repeat with the same key returns the first reply (IdempotencyService.run_once).<br>4. Validate employee_id (1 to 64 of letters, digits, dot, dash, underscore), name (1 to 100, no markup), group_id; refuse unknown fields (EnrolEmployeeRequest.validate_text).<br>5. Decode the photo and check it by content (JPEG or PNG), size, picture dimensions, not damaged; unsafe file name refused (EnrolEmployeeRequest.validate_photo_base64; PhotoValidationService.check_photo).<br>6. Resolve the group inside the tenant; it must exist and be active (EnrollmentService.resolve_group; GroupDirectoryPort.get_group).<br>7. Refuse an employee id that already exists in the tenant (EmployeeRepository.exists_in_tenant).<br>8. Run the gate on the photo in memory (single-photo mode, tier 1) (QualityGatePort.assess).<br>9. One unit of work: insert the employee, insert the face record (is_current), write the audit entry; commit (UnitOfWork.begin; EmployeeRepository.insert_employee; FaceTemplateRepository.add_current; AuditService.record).<br>10. Drop the photo bytes; present quality figures and tier only (EnrolPresenter.present).<br>11. On a refusal write an audit entry (enrol_refused) without the picture (AuditService.record).<br>Call the platform class; do not rebuild it: Reuse AuditService (EPIC-SEC-01); Reuse TenantScopeService (EPIC-SEC-01); Reuse log masking and Presenters rule (EPIC-SEC-01). |
| Depends on | ST-TEN03-001-BE-20 (tests first); ST-TEN03-001-BE-04; ST-TEN03-001-BE-19; ST-TEN03-001-BE-07; ST-TEN03-001-BE-08; ST-TEN03-001-BE-06; ST-TEN03-001-BE-03; ST-TEN03-001-BE-12; Reuse SessionAuthenticationService (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse IdempotencyService (EPIC-SEC-01); Reuse UnitOfWork (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01); Reuse BodySizeMiddleware (EPIC-SEC-01); Reuse RateLimitService (EPIC-SEC-01); Reuse TenantScopeService (EPIC-SEC-01); Reuse log masking and Presenters rule (EPIC-SEC-01); Port GroupDirectoryPort (EPIC-TEN-04); stand-in: InMemoryGroupDirectory; fixture list; Port QualityGatePort (EPIC-API-01, EPIC-API-03); stand-in: FakeQualityGate (tests) with fixed outcomes by file name |
| Test first | TC-TEN03-001-J01, TC-TEN03-001-P01, TC-TEN03-001-J02, TC-TEN03-001-P02, TC-TEN03-001-J03, TC-TEN03-001-P03, TC-TEN03-001-J04, TC-TEN03-001-P04, TC-TEN03-001-J05, TC-TEN03-001-P05, TC-TEN03-001-S02, TC-TEN03-001-S06, TC-TEN03-001-S07. Written first in ST-TEN03-001-BE-20. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table |
| OWASP | A01 · AC-SEC-TEN-10-02 · A group, employee or job of another tenant is never created in, changed or returned; the answer matches 'not found'<br>A02 · AC-SEC-TEN-10-09 · No photo, face template or vector in any log, error reply, job result or storage; the single photo is dropped after the call<br>A09 · AC-SEC-TEN-10-11 · Single enrolment, replacement and refusal write who, what, when, result without the picture |
| Done when | tests J01, P01, J02, P02, J03, P03, J04, P04, J05, P05 pass; the security test S02, S06, S07 of AC-SEC-TEN-10-02, AC-SEC-TEN-10-09, AC-SEC-TEN-10-11 passes, and `@owasp A01 AC-SEC-TEN-10-02` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: force the second write to fail and show the first is undone (tests J01, J06, J07)<br>Not applicable: branch table, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-001-BE-19 EmployeeRepository: add insert_employee, exists_in_tenant; DatabaseEmployeeRepos

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/repositories/employee/contract.py` (Extend) (the file is created first by ST-TEN02-001-BE-14)<br>`backend/libs/employees/repositories/employee/database.py` (Extend) (the file is created first by ST-TEN02-001-BE-14) |
| Classes and methods | EmployeeRepository: add insert_employee, exists_in_tenant; DatabaseEmployeeRepository: insert_employee, exists_in_tenant |
| What to do | Declare the repository contract (a Protocol): EmployeeRepository: add insert_employee, exists_in_tenant; DatabaseEmployeeRepository: insert_employee, exists_in_tenant. Every method takes the tenant scope.<br>Steps, in order:<br>1. Refuse an employee id that already exists in the tenant (EmployeeRepository.exists_in_tenant).<br>2. One unit of work: insert the employee, insert the face record (is_current), write the audit entry; commit (UnitOfWork.begin; EmployeeRepository.insert_employee; FaceTemplateRepository.add_current; AuditService.record). |
| Depends on | ST-TEN03-001-BE-20 (tests first); ST-TEN03-001-BE-03; ST-TEN02-001-BE-14 (same file, built first); Reuse UnitOfWork (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01) |
| Test first | No test id of its own. Written first in ST-TEN03-001-BE-20. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-001-BE-20 EnrollmentServiceTests: success, refusal, duplicate, rollback with forced face-r

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/employees/services/test_enrollment_service.py` (New) |
| Classes and methods | EnrollmentServiceTests: success, refusal, duplicate, rollback with forced face-record failure (J) |
| What to do | Write the tests of the story from the criteria in section 2: EnrollmentServiceTests: success, refusal, duplicate, rollback with forced face-record failure (J). Each test starts as a failing placeholder and becomes real as the cards are built.<br>Also create the P file `backend/tests/api/test_us_ten03_001.py` and the S file `backend/tests/security/test_us_ten03_001.py` (suggested names) for the P and S cases of section 2. |
| Depends on | Nothing in this story |
| Test first | This card is the test pack. Tests: J01, P01, J02, P02, J03, P03, J04, P04, J05, P05, J06, P06, J07, P07, S01, S02, S03, S04, S05, S06, S07, S08. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 |
| Done when | every test of the story exists, failed for the right reason before the code, and passes at the end; S tests are saved under `.../test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

## 6. Trace of the sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-TEN03-001-BE-01 | - | - | backend/libs/employees/__init__.py | 6.0 |
| ST-TEN03-001-BE-02 | TEN03-001-A11 | S04 | backend/config/upload_limits.py | 6.0 |
| ST-TEN03-001-BE-03 | - | - | backend/libs/employees/models/face_template_model.py | 6.0 |
| ST-TEN03-001-BE-04 | - | - | backend/libs/employees/repositories/face_template/contract.py | 6.0 |
| ST-TEN03-001-BE-05 | - | - | backend/libs/employees/repositories/face_template/database.py and __init__.py | 6.0 |
| ST-TEN03-001-BE-06 | - | - | backend/libs/pipeline/ports/quality_gate_port.py | 6.0 |
| ST-TEN03-001-BE-07 | TEN03-001-A13 | S06 | backend/libs/employees/errors/photo_rejected_exception.py | 6.0 |
| ST-TEN03-001-BE-08 | - | - | backend/libs/employees/errors/duplicate_employee_exception.py | 6.0 |
| ST-TEN03-001-BE-09 | TEN03-001-A15 | S08 | backend/libs/access/policies/role_permission_policy.py | 6.0 |
| ST-TEN03-001-BE-10 | - | - | backend/apps/admin_api/middleware/no_store_middleware.py | 6.0 |
| ST-TEN03-001-BE-11 | - | - | backend/apps/admin_api/middleware/body_size_middleware.py | 6.0 |
| ST-TEN03-001-BE-12 | - | - | backend/libs/employees/enums/employee_audit_action_enum.py | 6.0 |
| ST-TEN03-001-BE-13 | TEN03-001-A10, TEN03-001-A12, TEN03-001-A6, TEN03-001-A7, TEN03-001-A8 | J06, P06, J07, P07, S01, S03, S05 | backend/apps/admin_api/routers/employees/photo_upload_router.py | 6.1 |
| ST-TEN03-001-BE-14 | - | - | backend/apps/admin_api/schemas/employees/enrol_request_schema.py | 6.1 |
| ST-TEN03-001-BE-15 | - | - | backend/apps/admin_api/schemas/employees/enrol_response_schema.py | 6.1 |
| ST-TEN03-001-BE-16 | - | - | backend/apps/admin_api/presenters/enrol_presenter.py | 6.1 |
| ST-TEN03-001-BE-17 | TEN03-001-A1, TEN03-001-A11, TEN03-001-A2, TEN03-001-A3, TEN03-001-A4, TEN03-001-A5, TEN03-001-A6, TEN03-001-A7 | J01, P01, J02, P02, J03, P03, J04, P04, J05, P05, J06, P06, J07, P07, S04 | backend/libs/employees/services/photo_validation_service.py | 6.1 |
| ST-TEN03-001-BE-18 | TEN03-001-A1, TEN03-001-A13, TEN03-001-A14, TEN03-001-A2, TEN03-001-A3, TEN03-001-A4, TEN03-001-A5, TEN03-001-A9 | J01, P01, J02, P02, J03, P03, J04, P04, J05, P05, S02, S06, S07 | backend/libs/employees/services/enrollment_service.py | 6.1 |
| ST-TEN03-001-BE-19 | - | - | backend/libs/employees/repositories/employee/contract.py and database.py | 6.1 |
| ST-TEN03-001-BE-20 | - | - | backend/libs/employees/services/test_enrollment_service.py | 6.1 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD when pass 2 exists; until then build from the LLD steps named on the card.
- Test first: write the tests of the test-pack card from the criteria, watch them fail, then write the code.
- Update the LLD in the same change when the code differs from it. Where the decision register and the LLD differ, the register wins.
- Status values in the class block: pseudo, then elaborated, then built. A control class is built only when its S test passes.
- No secret, photo, template or personal value in a log line, an error body or a test output.
- Reuse the platform classes of EPIC-SEC-01 by name; do not copy them. Their method names are placeholders until its LLD is accepted.
- Keep to the limits: no class over 250 lines, no method over 30.

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| B-06 | Duplicate employee id: refuse or replace? | {blue}Refuse and point to Replace photo{/blue} | Not yet; the owner decides |
| B-08 | A single photo gives a weaker live-person check than the API burst | {blue}Uploads use the single-photo check and the page says so; the reply carries the tier{/blue} | Not yet; the owner decides |
| B-09 | Console and device enrolment are two routes to one pipeline | {blue}Confirm both call the same pipeline service through QualityGatePort{/blue} | Decided by the register: DR-17 |
| B-10 | Where the report (personal data) is stored | {blue}Table enrolment_job_rows, encrypted at rest, deleted with the tenant and after 3 months{/blue} | Not yet; the owner decides |
| D-02 | Annex C makes (tenant, group, employee id) unique; the contract says new in the tenant | {blue}Unique index on (tenant_id, external_user_id); check in the service too (same point as EPIC-TEN-02 D-01){/blue} | Not yet; the owner decides |
| D-03 | The stories say upload_jobs; HLD has enrolment_jobs with result_ref in object storage | {blue}Use enrolment_jobs and a table enrolment_job_rows; no object storage in Phase 1{/blue} | Decided by the register: DR-14 |
| R-01 | ST-TEN03-001-BE-06: the LLD names `backend/libs/employees/ports/quality_gate_port.py` | Use `backend/libs/pipeline/ports/quality_gate_port.py` | Decided by the register: DR-17 |
| T-01 | The LLD names the J test file only; the P, E, S and UX test files of this story are not in its tables | {blue}Use the suggested names in section 2 and add them to the LLD v0.2{/blue} | Not yet; the owner decides |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First sub-task document, written from LLD v0.1 pass 1 (no pseudo-code files yet) |
