# Sub-tasks US-TEN03-003 Tenant Admin starts a bulk upload of photos and a list (server) (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the story, the LLD or the decision register. Paths are relative to `source-code/`. Sizes are relative; hours are shared out at sprint planning.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives the cards of one story: the file, the class and method, what to do, what it needs, the test written first and when it is done. The LLD reserved the IDs; none is changed here.

| Item | Value |
|---|---|
| Story | US-TEN03-003 Tenant Admin starts a bulk upload of photos and a list (server) (BE) |
| Epic | EPIC-TEN-03 |
| Built from | LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md (slices 6.3); stories.json v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`) |
| Sub-tasks (cards) | 17 |
| Criteria | 14 (5 functional, 9 security) |
| Pseudo-code | Not yet written (pass 2). Each card points to the LLD steps; the pseudo-code is copied from the LLD when pass 2 exists |
| Version | v0.1 draft, 5 December 2026 |

**Test-letter note.** J is a unit test (pytest for the back end, Vitest for the front end), P a pytest API test, E a Playwright journey, S a security test, UX a screen-state check. A full test id is `TC-TEN03-003-<letter><nn>`.

## 2. Acceptance criteria and tests

One row per criterion. A functional criterion has the pair J (unit) and P (API); a security criterion has one security test S. The functional numbers count in order; security criteria are counted separately.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN03-003-A1 | AC-TEN-10-05 | {blue}Given a set of photos and a list of employee ID, name and group, when the admin starts the upload, then one upload job starts and each list row is processed with its photo.{/blue} | TC-TEN03-003-J01, TC-TEN03-003-P01 | ST-TEN03-003-BE-05, ST-TEN03-003-BE-06 |
| TEN03-003-A2 | AC-TEN-10-06 | Given more than 500 photos, when the upload is sent, then the server refuses an upload over 500 photos and no job starts (T-D3, CQ-01). | TC-TEN03-003-J02, TC-TEN03-003-P02 | ST-TEN03-003-BE-05, ST-TEN03-003-BE-02 |
| TEN03-003-A3 | AC-TEN-10-10 | Given a bulk upload, when the photos are received, then they are held for processing only and are not kept anywhere after the face record is made or the photo refused. | TC-TEN03-003-J03, TC-TEN03-003-P03 | ST-TEN03-003-BE-05, ST-TEN03-003-BE-06 |
| TEN03-003-A4 | AC-TEN-10-13 | {blue}Given a user with the Viewer role, when they send a bulk upload, then the server refuses it.{/blue} | TC-TEN03-003-J04, TC-TEN03-003-P04 | ST-TEN03-003-BE-01, ST-TEN03-003-BE-05 |
| TEN03-003-A5 | AC-TEN-10-14 | {blue}Given the tenant is suspended, when an admin starts a bulk upload, then it is refused with the tenant-suspended reason and nothing is created (P-D4).{/blue} | TC-TEN03-003-J05, TC-TEN03-003-P05 | ST-TEN03-003-BE-01, ST-TEN03-003-BE-05 |
| TEN03-003-A6 | AC-SEC-TEN-10-01 | Given a Viewer (20002), or any role without the right, when they call bulk upload directly on the API, then the server refuses with the standard error, creates nothing and writes a security-log entry. | TC-TEN03-003-S01 | ST-TEN03-003-BE-01 |
| TEN03-003-A7 | AC-SEC-TEN-10-02 | Given a signed-in user of tenant A, when they send a group identifier of tenant B in the list, then nothing of tenant B is created, changed or returned. | TC-TEN03-003-S02 | ST-TEN03-003-BE-11 |
| TEN03-003-A8 | AC-SEC-TEN-10-03 | Given a call with no valid sign-in or an expired session, when it posts photos, then it is refused and the photos are not read. | TC-TEN03-003-S03 | ST-TEN03-003-BE-05 |
| TEN03-003-A9 | AC-SEC-TEN-10-04 | Given a file that is not a JPEG or PNG by its content, is damaged, has an unsafe name, is larger than 12 MB or has a picture size that would exhaust memory, when it is uploaded, then it is refused with the standard error and a reason code, and nothing is processed. | TC-TEN03-003-S04 | ST-TEN03-003-BE-05 |
| TEN03-003-A10 | AC-SEC-TEN-10-05 | Given a list with a wrong column, a wrong type, too long a value, a line-break character or text starting with = + - @, when it is uploaded, then the offending rows are refused naming the row and field, and what is kept is shown later as plain text and never as a formula. | TC-TEN03-003-S05 | ST-TEN03-003-BE-07 |
| TEN03-003-A11 | AC-SEC-TEN-10-06 | Given an upload of more than 500 photos or more than the stated total size, or too many uploads in a short time, when it is sent straight to the API, then it is refused or limited with the standard error, not only on the page. | TC-TEN03-003-S06 | ST-TEN03-003-BE-05 |
| TEN03-003-A12 | AC-SEC-TEN-10-07 | Given Start upload is sent twice (double click, retry, replay with the same idempotency key), when the second arrives, then it has no second effect: one upload job only. | TC-TEN03-003-S07 | ST-TEN03-003-BE-05 |
| TEN03-003-A13 | AC-SEC-TEN-10-11 | Given a bulk upload start (and its end with counts), when it happens, then an entry with who, what, when and result is written to the audit log without the pictures. | TC-TEN03-003-S08 | ST-TEN03-003-BE-08 |
| TEN03-003-A14 | AC-SEC-TEN-10-13 | {blue}Given a platform user (Platform Super Admin 10001 or Platform Support 10002), when they try to upload for a tenant, then it is refused.{/blue} | TC-TEN03-003-S09 | ST-TEN03-003-BE-01 |

Test files. J: ST-TEN03-003-BE-17 (file named on the card).
P: {blue}`backend/tests/api/test_us_ten03_003.py`{/blue}. S: {blue}`backend/tests/security/test_us_ten03_003.py`{/blue}, saved under `.../test-results/security/`. File names are suggested; the LLD names only the J file.

## 3. What must exist first

| Needed | From | Why | Stand-in until it exists |
|---|---|---|---|
| Reuse RolePermissionPolicy.is_allowed | EPIC-SEC-01 | ST-TEN03-001-BE-09; call it, do not rebuild it | Fake in the unit tests |
| Reuse Idempotency helper IdempotencyService.run_once (Idempotency-Key header, repeat gives the first result) | EPIC-SEC-01 | Single, replace, bulk start; call it, do not rebuild it | Fake in the unit tests |
| Reuse AuditService.record | EPIC-SEC-01 | Single, replace, bulk start and end; call it, do not rebuild it | Fake in the unit tests |
| Reuse BodySizeMiddleware.dispatch (413 above the limit) | EPIC-SEC-01 | ST-TEN03-001-BE-11; call it, do not rebuild it | Fake in the unit tests |
| Reuse Queue job contracts (plain JSON, no pickle): JobQueuePort.enqueue | EPIC-SEC-01 | ST-TEN03-003-BE-14; call it, do not rebuild it | Fake in the unit tests |
| Group list and group state | EPIC-TEN-04 | INTERNAL-CONFIRMED; used in 6.1, 6.3, 6.5; reached by GroupDirectoryPort (declared by EPIC-TEN-02); useActiveGroups | InMemoryGroupDirectory; fixture list |
| Job queue and worker | EPIC-SEC-01 (queue contracts), EPIC-API-06 (worker and job operations) | INTERNAL-CONFIRMED (operations TBD-Future); used in 6.3, 6.4; reached by JobQueuePort.enqueue; worker main | In-process queue in tests; worker started by the test |
| Employee model, face template model, enrolment_jobs | EPIC-API-01 (migration 0004) | INTERNAL-CONFIRMED; used in 6.0, 6.3; reached by Shared model files | This epic creates the model files if absent |
| ST-TEN03-001-BE-13 | this epic | ST-TEN03-003-BE-01 extends the same file | Create the file; the other story adds its part |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN03-003-BE-17 | all: J01, P01, J02, P02, J03, P03, J04, P04, J05, P05, S01, S02, S03, S04, S05, S06, S07, S08, S09 | Test pack: write every test of the story from the criteria, as failing placeholders |
| 2 | ST-TEN03-003-BE-09 | none of its own | EnrolmentJobModel: job columns; EnrolmentJobRowModel: employee_id, name, result, reason_code, hint |
| 3 | ST-TEN03-003-BE-16 | none of its own | Alembic revision: enrolment_job_rows; extra columns on enrolment_jobs (created_by, started_at, finished_at, report_expires_at) |
| 4 | ST-TEN03-003-BE-12 | none of its own | PhotoStagingPort: put(job_id, name, bytes), take, delete |
| 5 | ST-TEN03-003-BE-14 | none of its own | BulkEnrolJob: job_id, tenant_id, row_count (plain JSON, no photo); JobNames: add J4 bulk_enrol |
| 6 | ST-TEN03-003-BE-10 | none of its own | EnrolmentJobRepository: create, get, add_row_result, update_counts, set_state, rows |
| 7 | ST-TEN03-003-BE-11 | S02 | DatabaseEnrolmentJobRepository (tenant filter on every method) |
| 8 | ST-TEN03-003-BE-15 | none of its own | TooManyPhotosException: TOO_MANY_PHOTOS; ListRowInvalidException: LIST_ROW_INVALID, names row and field |
| 9 | ST-TEN03-003-BE-07 | S05 | CsvCellPolicy: check_cell (no line break; no leading = + - @; length) |
| 10 | ST-TEN03-003-BE-13 | none of its own | EphemeralBlobService: put (encrypted, with TTL), take, delete; adapter of PhotoStagingPort |
| 11 | ST-TEN03-003-BE-02 | J02, P02 | BulkUploadForm: list file, photo files, validate_counts (500, sizes) |
| 12 | ST-TEN03-003-BE-03 | none of its own | BulkListRow: employee_id, name, group_id; validate_cells (uses CsvCellPolicy) |
| 13 | ST-TEN03-003-BE-04 | none of its own | BulkStartResponse: job_id, rows_accepted |
| 14 | ST-TEN03-003-BE-05 | J01, P01, J02, P02, J03, P03, J04, P04, J05, P05, S03, S04, S06, S07 | BulkUploadService: start (checks, pairs, stages photos, creates the job, queues it) |
| 15 | ST-TEN03-003-BE-06 | J01, P01, J03, P03 | BulkListService: parse_and_pair (CSV rows, duplicates, unknown group, photo without row, row without photo) |
| 16 | ST-TEN03-003-BE-08 | S08 | BulkJobService: create_job, mark_running, add_result, finish |
| 17 | ST-TEN03-003-BE-01 | J04, P04, J05, P05, S01, S09 | photo_upload_router: start_bulk_upload (POST /admin/v1/employees/bulk, multipart) |

## 5. The sub-tasks

### ST-TEN03-003-BE-01 photo_upload_router: start_bulk_upload (POST /admin/v1/employees/bulk, multipart

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/employees/photo_upload_router.py` (Extend) (the file is created first by ST-TEN03-001-BE-13) |
| Classes and methods | photo_upload_router: start_bulk_upload (POST /admin/v1/employees/bulk, multipart) |
| What to do | Add the route handler in the router file. Keep it thin: guard, schema, one service call, presenter. No business rule here. Handler: photo_upload_router: start_bulk_upload (POST /admin/v1/employees/bulk, multipart).<br>Steps, in order:<br>1. Guard, tenant writable, rate limit, body size (50 MB), Idempotency-Key (RolePermissionPolicy.is_allowed; BodySizeMiddleware.dispatch; IdempotencyService.run_once).<br>Call the platform class; do not rebuild it: Reuse RolePermissionPolicy (EPIC-SEC-01). |
| Depends on | ST-TEN03-003-BE-17 (tests first); ST-TEN03-003-BE-02; ST-TEN03-003-BE-03; ST-TEN03-003-BE-04; ST-TEN03-003-BE-05; ST-TEN03-003-BE-06; ST-TEN03-003-BE-08; ST-TEN03-001-BE-13 (same file, built first); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse IdempotencyService (EPIC-SEC-01); Reuse BodySizeMiddleware (EPIC-SEC-01) |
| Test first | TC-TEN03-003-J04, TC-TEN03-003-P04, TC-TEN03-003-J05, TC-TEN03-003-P05, TC-TEN03-003-S01, TC-TEN03-003-S09. Written first in ST-TEN03-003-BE-17. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table |
| OWASP | A01 · AC-SEC-TEN-10-01 · Same refusal for the bulk route<br>A01 · AC-SEC-TEN-10-13 · Given a platform user (Platform Super Admin 10001 or Platform Support 10002), when they try to upload for a tenant, then it is refused. The control class is built in ST-TEN03-001-BE-09; this card keeps it true on this story's route or screen. |
| Done when | tests J04, P04, J05, P05 pass; the security test S01, S09 of AC-SEC-TEN-10-01, AC-SEC-TEN-10-13 passes, and `@owasp A01 AC-SEC-TEN-10-01` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401: S03; 403: J04, S01, S09; 404: S02; 413: J02, S04, S06; 422: S04; 429: S06; 400: S04, S05; 500 and network: no internal text in the body; shared handler tests of EPIC-SEC-01 (no 500 branch is added here)<br>Not applicable: rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-003-BE-02 BulkUploadForm: list file, photo files, validate_counts (500, sizes)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/employees/bulk_upload_schema.py` (New) |
| Classes and methods | BulkUploadForm: list file, photo files, validate_counts (500, sizes) |
| What to do | Write the request or response model: BulkUploadForm: list file, photo files, validate_counts (500, sizes). Refuse unknown fields; validate before any work; a reply never holds a photo, a template or a secret.<br>Steps, in order:<br>1. Count photos and total size; refuse above 500 photos or the size limit before reading any picture (UploadLimits.check_photo_count; BulkUploadForm.validate_counts). |
| Depends on | ST-TEN03-003-BE-17 (tests first) |
| Test first | TC-TEN03-003-J02, TC-TEN03-003-P02. Written first in ST-TEN03-003-BE-17. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table |
| Done when | tests J02, P02 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-003-BE-03 BulkListRow: employee_id, name, group_id; validate_cells (uses CsvCellPolicy)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/employees/bulk_list_row_schema.py` (New) |
| Classes and methods | BulkListRow: employee_id, name, group_id; validate_cells (uses CsvCellPolicy) |
| What to do | Write the request or response model: BulkListRow: employee_id, name, group_id; validate_cells (uses CsvCellPolicy). Refuse unknown fields; validate before any work; a reply never holds a photo, a template or a secret.<br>Behaviour: as the LLD 6.3 class row says. |
| Depends on | ST-TEN03-003-BE-17 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN03-003-BE-17. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-003-BE-04 BulkStartResponse: job_id, rows_accepted

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/employees/bulk_start_response_schema.py` (New) |
| Classes and methods | BulkStartResponse: job_id, rows_accepted |
| What to do | Write the request or response model: BulkStartResponse: job_id, rows_accepted. Refuse unknown fields; validate before any work; a reply never holds a photo, a template or a secret.<br>Behaviour: as the LLD 6.3 class row says. |
| Depends on | ST-TEN03-003-BE-17 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN03-003-BE-17. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-003-BE-05 BulkUploadService: start (checks, pairs, stages photos, creates the job, queues 

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/employees/services/bulk_upload_service.py` (New) |
| Classes and methods | BulkUploadService: start (checks, pairs, stages photos, creates the job, queues it) |
| What to do | Write the service: BulkUploadService: start (checks, pairs, stages photos, creates the job, queues it). Keep each method under 30 lines and the class under 250.<br>Steps, in order:<br>1. Guard, tenant writable, rate limit, body size (50 MB), Idempotency-Key (RolePermissionPolicy.is_allowed; BodySizeMiddleware.dispatch; IdempotencyService.run_once).<br>2. Count photos and total size; refuse above 500 photos or the size limit before reading any picture (UploadLimits.check_photo_count; BulkUploadForm.validate_counts).<br>3. Parse the CSV (employee_id, name, group_id); check each cell: no line break, no leading = + - @, length; duplicates in the list; group exists, belongs to the tenant and is active (BulkListService.parse_and_pair; CsvCellPolicy.check_cell; GroupDirectoryPort.get_group).<br>4. Pair each photo with its list row by file name = employee id (B-03 suggested); a row without photo or photo without row becomes a refused row (BulkListService.parse_and_pair).<br>5. Check each picture by content, size and dimensions (PhotoValidationService.check_photo).<br>6. Put each valid photo into the staging slot (encrypted, TTL), keyed by job and row (PhotoStagingPort.put).<br>7. One unit of work: create the job (queued) and its rows, write the audit entry (bulk_started); commit (BulkJobService.create_job; AuditService.record).<br>8. Enqueue J4 with job id, tenant id and row count only (JobQueuePort.enqueue; BulkEnrolJob).<br>9. Reply 202 with job_id and rows_accepted (BulkStartResponse).<br>Call the platform class; do not rebuild it: Reuse RateLimitService (EPIC-SEC-01). |
| Depends on | ST-TEN03-003-BE-17 (tests first); ST-TEN03-003-BE-10; ST-TEN03-003-BE-07; ST-TEN03-003-BE-15; ST-TEN03-003-BE-12; ST-TEN03-003-BE-09; ST-TEN03-003-BE-13; Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse IdempotencyService (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01); Reuse BodySizeMiddleware (EPIC-SEC-01); Reuse JobQueuePort (EPIC-SEC-01); Reuse RateLimitService (EPIC-SEC-01); Port GroupDirectoryPort (EPIC-TEN-04); stand-in: InMemoryGroupDirectory; fixture list; Port PhotoStagingPort (declared in this epic); Port JobQueuePort (EPIC-SEC-01 (queue contracts), EPIC-API-06 (worker and job operations)); stand-in: In-process queue in tests; worker started by the test |
| Test first | TC-TEN03-003-J01, TC-TEN03-003-P01, TC-TEN03-003-J02, TC-TEN03-003-P02, TC-TEN03-003-J03, TC-TEN03-003-P03, TC-TEN03-003-J04, TC-TEN03-003-P04, TC-TEN03-003-J05, TC-TEN03-003-P05, TC-TEN03-003-S03, TC-TEN03-003-S04, TC-TEN03-003-S06, TC-TEN03-003-S07. Written first in ST-TEN03-003-BE-17. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table |
| OWASP | A04 · AC-SEC-TEN-10-06 · More than 500 photos, more than the total size or too many uploads in a short time are refused on the server, not only on the page<br>A01, A07 · AC-SEC-TEN-10-03 · Given a call with no valid sign-in or an expired session, when it posts photos, then it is refused and the photos are not read. The control class is built in ST-TEN03-001-BE-13, ST-TEN03-004-BE-05; this card keeps it true on this story's route or screen.<br>A03, A04 · AC-SEC-TEN-10-04 · Given a file that is not a JPEG or PNG by its content, is damaged, has an unsafe name, is larger than 12 MB or has a picture size that would exhaust memory, when it is uploaded, then it is refused with the standard error and a reason code, and nothing is processed. The control class is built in ST-TEN03-001-BE-02, ST-TEN03-001-BE-17; this card keeps it true on this story's route or screen.<br>A04 · AC-SEC-TEN-10-07 · Given Start upload is sent twice (double click, retry, replay with the same idempotency key), when the second arrives, then it has no second effect: one upload job only. The control class is built in ST-TEN03-001-BE-13; this card keeps it true on this story's route or screen. |
| Done when | tests J01, P01, J02, P02, J03, P03, J04, P04, J05, P05 pass; the security test S03, S04, S06, S07 of AC-SEC-TEN-10-03, AC-SEC-TEN-10-04, AC-SEC-TEN-10-06, AC-SEC-TEN-10-07 passes, and `@owasp A01 AC-SEC-TEN-10-03` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: force the second write to fail and show the first is undone (tests J05)<br>Not applicable: branch table, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-003-BE-06 BulkListService: parse_and_pair (CSV rows, duplicates, unknown group, photo with

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/employees/services/bulk_list_service.py` (New) |
| Classes and methods | BulkListService: parse_and_pair (CSV rows, duplicates, unknown group, photo without row, row without photo) |
| What to do | Write the service: BulkListService: parse_and_pair (CSV rows, duplicates, unknown group, photo without row, row without photo). Keep each method under 30 lines and the class under 250.<br>Steps, in order:<br>1. Guard, tenant writable, rate limit, body size (50 MB), Idempotency-Key (RolePermissionPolicy.is_allowed; BodySizeMiddleware.dispatch; IdempotencyService.run_once).<br>2. Count photos and total size; refuse above 500 photos or the size limit before reading any picture (UploadLimits.check_photo_count; BulkUploadForm.validate_counts).<br>3. Parse the CSV (employee_id, name, group_id); check each cell: no line break, no leading = + - @, length; duplicates in the list; group exists, belongs to the tenant and is active (BulkListService.parse_and_pair; CsvCellPolicy.check_cell; GroupDirectoryPort.get_group).<br>4. Pair each photo with its list row by file name = employee id (B-03 suggested); a row without photo or photo without row becomes a refused row (BulkListService.parse_and_pair).<br>5. Check each picture by content, size and dimensions (PhotoValidationService.check_photo).<br>6. Put each valid photo into the staging slot (encrypted, TTL), keyed by job and row (PhotoStagingPort.put).<br>7. One unit of work: create the job (queued) and its rows, write the audit entry (bulk_started); commit (BulkJobService.create_job; AuditService.record).<br>8. Enqueue J4 with job id, tenant id and row count only (JobQueuePort.enqueue; BulkEnrolJob).<br>9. Reply 202 with job_id and rows_accepted (BulkStartResponse). |
| Depends on | ST-TEN03-003-BE-17 (tests first); ST-TEN03-003-BE-10; ST-TEN03-003-BE-07; ST-TEN03-003-BE-15; ST-TEN03-003-BE-12; ST-TEN03-003-BE-09; ST-TEN03-003-BE-13; Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse IdempotencyService (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01); Reuse BodySizeMiddleware (EPIC-SEC-01); Reuse JobQueuePort (EPIC-SEC-01); Port GroupDirectoryPort (EPIC-TEN-04); stand-in: InMemoryGroupDirectory; fixture list; Port PhotoStagingPort (declared in this epic); Port JobQueuePort (EPIC-SEC-01 (queue contracts), EPIC-API-06 (worker and job operations)); stand-in: In-process queue in tests; worker started by the test |
| Test first | TC-TEN03-003-J01, TC-TEN03-003-P01, TC-TEN03-003-J03, TC-TEN03-003-P03. Written first in ST-TEN03-003-BE-17. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table |
| Done when | tests J01, P01, J03, P03 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-003-BE-07 CsvCellPolicy: check_cell (no line break; no leading = + - @; length)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/policies/csv_cell_policy.py` (New) |
| Classes and methods | CsvCellPolicy: check_cell (no line break; no leading = + - @; length) |
| What to do | Write the policy class: CsvCellPolicy: check_cell (no line break; no leading = + - @; length). Pure rules, no database call.<br>Steps, in order:<br>1. Parse the CSV (employee_id, name, group_id); check each cell: no line break, no leading = + - @, length; duplicates in the list; group exists, belongs to the tenant and is active (BulkListService.parse_and_pair; CsvCellPolicy.check_cell; GroupDirectoryPort.get_group).<br>Call the platform class; do not rebuild it: Reuse Request schema rules (EPIC-SEC-01). |
| Depends on | ST-TEN03-003-BE-17 (tests first); Reuse Request schema rules (EPIC-SEC-01); Port GroupDirectoryPort (EPIC-TEN-04); stand-in: InMemoryGroupDirectory; fixture list |
| Test first | TC-TEN03-003-S05. Written first in ST-TEN03-003-BE-17. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table |
| OWASP | A03 · AC-SEC-TEN-10-05 · List cells with a wrong column, wrong type, too long, a line break or a leading = + - @ are refused naming row and field; stored as text, never as a formula |
| Done when | the unit tests that touch this file pass; the security test S05 of AC-SEC-TEN-10-05 passes, and `@owasp A03 AC-SEC-TEN-10-05` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-003-BE-08 BulkJobService: create_job, mark_running, add_result, finish

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/employees/services/bulk_job_service.py` (New) |
| Classes and methods | BulkJobService: create_job, mark_running, add_result, finish |
| What to do | Write the service: BulkJobService: create_job, mark_running, add_result, finish. Keep each method under 30 lines and the class under 250.<br>DR-14: `finish` marks the job `done` (LLD says finished).<br>Steps, in order:<br>1. Guard, tenant writable, rate limit, body size (50 MB), Idempotency-Key (RolePermissionPolicy.is_allowed; BodySizeMiddleware.dispatch; IdempotencyService.run_once).<br>2. Count photos and total size; refuse above 500 photos or the size limit before reading any picture (UploadLimits.check_photo_count; BulkUploadForm.validate_counts).<br>3. Parse the CSV (employee_id, name, group_id); check each cell: no line break, no leading = + - @, length; duplicates in the list; group exists, belongs to the tenant and is active (BulkListService.parse_and_pair; CsvCellPolicy.check_cell; GroupDirectoryPort.get_group).<br>4. Pair each photo with its list row by file name = employee id (B-03 suggested); a row without photo or photo without row becomes a refused row (BulkListService.parse_and_pair).<br>5. Check each picture by content, size and dimensions (PhotoValidationService.check_photo).<br>6. Put each valid photo into the staging slot (encrypted, TTL), keyed by job and row (PhotoStagingPort.put).<br>7. One unit of work: create the job (queued) and its rows, write the audit entry (bulk_started); commit (BulkJobService.create_job; AuditService.record).<br>8. Enqueue J4 with job id, tenant id and row count only (JobQueuePort.enqueue; BulkEnrolJob).<br>9. Reply 202 with job_id and rows_accepted (BulkStartResponse).<br>Call the platform class; do not rebuild it: Reuse AuditService (EPIC-SEC-01). |
| Depends on | ST-TEN03-003-BE-17 (tests first); ST-TEN03-003-BE-10; ST-TEN03-003-BE-07; ST-TEN03-003-BE-15; ST-TEN03-003-BE-12; ST-TEN03-003-BE-09; ST-TEN03-003-BE-13; Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse IdempotencyService (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01); Reuse BodySizeMiddleware (EPIC-SEC-01); Reuse JobQueuePort (EPIC-SEC-01); Port GroupDirectoryPort (EPIC-TEN-04); stand-in: InMemoryGroupDirectory; fixture list; Port PhotoStagingPort (declared in this epic); Port JobQueuePort (EPIC-SEC-01 (queue contracts), EPIC-API-06 (worker and job operations)); stand-in: In-process queue in tests; worker started by the test |
| Test first | TC-TEN03-003-S08. Written first in ST-TEN03-003-BE-17. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table |
| OWASP | A09 · AC-SEC-TEN-10-11 · Bulk start and bulk end (with counts) write audit entries without the pictures |
| Done when | the unit tests that touch this file pass; the security test S08 of AC-SEC-TEN-10-11 passes, and `@owasp A09 AC-SEC-TEN-10-11` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: force the second write to fail and show the first is undone (tests J05); Date rule: the report expiry date (3 months) is set with the shared day helper; a test with the clock at 23:00 local time<br>Not applicable: branch table, identifiers in the path, credential question, late call. |

### ST-TEN03-003-BE-09 EnrolmentJobModel: job columns; EnrolmentJobRowModel: employee_id, name, result,

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/models/enrolment_job_model.py` (New) |
| Classes and methods | EnrolmentJobModel: job columns; EnrolmentJobRowModel: employee_id, name, result, reason_code, hint |
| What to do | Write the model: EnrolmentJobModel: job columns; EnrolmentJobRowModel: employee_id, name, result, reason_code, hint.<br>DR-14: Job states are queued, running, done, failed (the word finished is retired).<br>Behaviour: as the LLD 6.3 class row says. |
| Depends on | ST-TEN03-003-BE-17 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN03-003-BE-17. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: the report expiry date (3 months) is set with the shared day helper; a test with the clock at 23:00 local time<br>Not applicable: branch table, rollback test, identifiers in the path, credential question, late call. |

### ST-TEN03-003-BE-10 EnrolmentJobRepository: create, get, add_row_result, update_counts, set_state, r

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/repositories/enrolment_job/contract.py` (New) |
| Classes and methods | EnrolmentJobRepository: create, get, add_row_result, update_counts, set_state, rows |
| What to do | Declare the repository contract (a Protocol): EnrolmentJobRepository: create, get, add_row_result, update_counts, set_state, rows. Every method takes the tenant scope.<br>Behaviour: as the LLD 6.3 class row says. |
| Depends on | ST-TEN03-003-BE-17 (tests first); ST-TEN03-003-BE-09 |
| Test first | No test id of its own. Written first in ST-TEN03-003-BE-17. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-003-BE-11 DatabaseEnrolmentJobRepository (tenant filter on every method)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/employees/repositories/enrolment_job/database.py` (New)<br>`backend/libs/employees/repositories/enrolment_job/__init__.py` (New) |
| Classes and methods | DatabaseEnrolmentJobRepository (tenant filter on every method) |
| What to do | Write the database repository: DatabaseEnrolmentJobRepository (tenant filter on every method). Bound parameters only, and the tenant filter on every method.<br>Behaviour: as the LLD 6.3 class row says.<br>Call the platform class; do not rebuild it: Reuse TenantScopeService (EPIC-SEC-01). |
| Depends on | ST-TEN03-003-BE-17 (tests first); ST-TEN03-003-BE-10; ST-TEN03-003-BE-09; ST-TEN03-003-BE-16; Reuse TenantScopeService (EPIC-SEC-01) |
| Test first | TC-TEN03-003-S02. Written first in ST-TEN03-003-BE-17. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 |
| OWASP | A01 · AC-SEC-TEN-10-02 · A job id of tenant B returns nothing: the job is read with the tenant filter |
| Done when | the unit tests that touch this file pass; the security test S02 of AC-SEC-TEN-10-02 passes, and `@owasp A01 AC-SEC-TEN-10-02` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-003-BE-12 PhotoStagingPort: put(job_id, name, bytes), take, delete

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/ports/photo_staging_port.py` (New) |
| Classes and methods | PhotoStagingPort: put(job_id, name, bytes), take, delete |
| What to do | Declare the port: PhotoStagingPort: put(job_id, name, bytes), take, delete. The adapter and the stand-in implement it.<br>Steps, in order:<br>1. Put each valid photo into the staging slot (encrypted, TTL), keyed by job and row (PhotoStagingPort.put). |
| Depends on | ST-TEN03-003-BE-17 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN03-003-BE-17. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-003-BE-13 EphemeralBlobService: put (encrypted, with TTL), take, delete; adapter of PhotoS

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/cache/services/ephemeral_blob_service.py` (New) |
| Classes and methods | EphemeralBlobService: put (encrypted, with TTL), take, delete; adapter of PhotoStagingPort |
| What to do | Write the adapter: EphemeralBlobService: put (encrypted, with TTL), take, delete; adapter of PhotoStagingPort. It implements the port named in the LLD and is the only place that touches the other library.<br>DR-14: Staging is an encrypted Redis slot with a time limit behind PhotoStagingPort; images never touch disk (open point D-01 decided).<br>Behaviour: as the LLD 6.3 class row says. |
| Depends on | ST-TEN03-003-BE-17 (tests first); ST-TEN03-003-BE-12; Port PhotoStagingPort (declared in this epic) |
| Test first | No test id of its own. Written first in ST-TEN03-003-BE-17. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 |
| OWASP | A02 · AC-SEC-TEN-10-09 · Bulk photos wait only in an encrypted slot with a TTL and are deleted on take; the queue message holds ids only |
| Done when | the unit tests that touch this file pass; the security test  of AC-SEC-TEN-10-09 passes, and `@owasp A02 AC-SEC-TEN-10-09` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-003-BE-14 BulkEnrolJob: job_id, tenant_id, row_count (plain JSON, no photo); JobNames: add

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/queues/ports/bulk_enrol_job_port.py` (New)<br>`services/job_names_service.py` (New) |
| Classes and methods | BulkEnrolJob: job_id, tenant_id, row_count (plain JSON, no photo); JobNames: add J4 bulk_enrol |
| What to do | Add the job contract and name: BulkEnrolJob: job_id, tenant_id, row_count (plain JSON, no photo); JobNames: add J4 bulk_enrol. Plain JSON, ids only, no photo.<br>Behaviour: as the LLD 6.3 class row says. |
| Depends on | ST-TEN03-003-BE-17 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN03-003-BE-17. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-003-BE-15 TooManyPhotosException: TOO_MANY_PHOTOS; ListRowInvalidException: LIST_ROW_INVAL

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/errors/too_many_photos_exception.py` (New)<br>`backend/libs/employees/errors/list_row_invalid_exception.py` (New) |
| Classes and methods | TooManyPhotosException: TOO_MANY_PHOTOS; ListRowInvalidException: LIST_ROW_INVALID, names row and field |
| What to do | Write the exception class(es): TooManyPhotosException: TOO_MANY_PHOTOS; ListRowInvalidException: LIST_ROW_INVALID, names row and field. The body carries a code and a hint only, never user data.<br>Behaviour: as the LLD 6.3 class row says. |
| Depends on | ST-TEN03-003-BE-17 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN03-003-BE-17. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-003-BE-16 Alembic revision: enrolment_job_rows; extra columns on enrolment_jobs (created_b

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/migrations/versions/0012_enrolment_jobs_and_rows.py` (New)<br>DR-11: LLD says `backend/migrations/versions/0010_enrolment_job_rows.py`; the register wins. |
| Classes and methods | Alembic revision: enrolment_job_rows; extra columns on enrolment_jobs (created_by, started_at, finished_at, report_expires_at) |
| What to do | Write the Alembic revision: Alembic revision: enrolment_job_rows; extra columns on enrolment_jobs (created_by, started_at, finished_at, report_expires_at). Reversible; run it on an empty database and on one with data.<br>DR-11: Migration number 0012 `enrolment_jobs_and_rows` (LLD says `0010_enrolment_job_rows`).<br>Behaviour: as the LLD 6.3 class row says. |
| Depends on | ST-TEN03-003-BE-17 (tests first); ST-TEN03-003-BE-09 |
| Test first | No test id of its own. Written first in ST-TEN03-003-BE-17. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-003-BE-17 BulkUploadServiceTests, BulkListServiceTests, CsvCellPolicyTests (J)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/employees/services/test_bulk_upload_service.py` (New) |
| Classes and methods | BulkUploadServiceTests, BulkListServiceTests, CsvCellPolicyTests (J) |
| What to do | Write the tests of the story from the criteria in section 2: BulkUploadServiceTests, BulkListServiceTests, CsvCellPolicyTests (J). Each test starts as a failing placeholder and becomes real as the cards are built.<br>Also create the P file `backend/tests/api/test_us_ten03_003.py` and the S file `backend/tests/security/test_us_ten03_003.py` (suggested names) for the P and S cases of section 2. |
| Depends on | Nothing in this story |
| Test first | This card is the test pack. Tests: J01, P01, J02, P02, J03, P03, J04, P04, J05, P05, S01, S02, S03, S04, S05, S06, S07, S08, S09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 |
| Done when | every test of the story exists, failed for the right reason before the code, and passes at the end; S tests are saved under `.../test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

## 6. Trace of the sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-TEN03-003-BE-01 | TEN03-003-A14, TEN03-003-A4, TEN03-003-A5, TEN03-003-A6 | J04, P04, J05, P05, S01, S09 | backend/apps/admin_api/routers/employees/photo_upload_router.py | 6.3 |
| ST-TEN03-003-BE-02 | TEN03-003-A2 | J02, P02 | backend/apps/admin_api/schemas/employees/bulk_upload_schema.py | 6.3 |
| ST-TEN03-003-BE-03 | - | - | backend/apps/admin_api/schemas/employees/bulk_list_row_schema.py | 6.3 |
| ST-TEN03-003-BE-04 | - | - | backend/apps/admin_api/schemas/employees/bulk_start_response_schema.py | 6.3 |
| ST-TEN03-003-BE-05 | TEN03-003-A1, TEN03-003-A11, TEN03-003-A12, TEN03-003-A2, TEN03-003-A3, TEN03-003-A4, TEN03-003-A5, TEN03-003-A8, TEN03-003-A9 | J01, P01, J02, P02, J03, P03, J04, P04, J05, P05, S03, S04, S06, S07 | backend/libs/employees/services/bulk_upload_service.py | 6.3 |
| ST-TEN03-003-BE-06 | TEN03-003-A1, TEN03-003-A3 | J01, P01, J03, P03 | backend/libs/employees/services/bulk_list_service.py | 6.3 |
| ST-TEN03-003-BE-07 | TEN03-003-A10 | S05 | backend/libs/employees/policies/csv_cell_policy.py | 6.3 |
| ST-TEN03-003-BE-08 | TEN03-003-A13 | S08 | backend/libs/employees/services/bulk_job_service.py | 6.3 |
| ST-TEN03-003-BE-09 | - | - | backend/libs/employees/models/enrolment_job_model.py | 6.3 |
| ST-TEN03-003-BE-10 | - | - | backend/libs/employees/repositories/enrolment_job/contract.py | 6.3 |
| ST-TEN03-003-BE-11 | TEN03-003-A7 | S02 | backend/libs/employees/repositories/enrolment_job/database.py and __init__.py | 6.3 |
| ST-TEN03-003-BE-12 | - | - | backend/libs/employees/ports/photo_staging_port.py | 6.3 |
| ST-TEN03-003-BE-13 | - | - | backend/libs/cache/services/ephemeral_blob_service.py | 6.3 |
| ST-TEN03-003-BE-14 | - | - | backend/libs/queues/ports/bulk_enrol_job_port.py and services/job_names_service.py | 6.3 |
| ST-TEN03-003-BE-15 | - | - | backend/libs/employees/errors/too_many_photos_exception.py and list_row_invalid_exception.py | 6.3 |
| ST-TEN03-003-BE-16 | - | - | backend/migrations/versions/0012_enrolment_jobs_and_rows.py | 6.3 |
| ST-TEN03-003-BE-17 | - | - | backend/libs/employees/services/test_bulk_upload_service.py | 6.3 |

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
| B-03 | List template and how a photo is matched to its row | {blue}CSV of employee_id, name, group_id; photo file named by employee id{/blue} | Not yet; the owner decides |
| B-04 | File types, largest upload, source of the list (CQ-01, Q-005, Q-010) | {blue}Keep 500 and JPEG or PNG until ABC answers; all are settings{/blue} | Not yet; the owner decides |
| B-10 | Where the report (personal data) is stored | {blue}Table enrolment_job_rows, encrypted at rest, deleted with the tenant and after 3 months{/blue} | Not yet; the owner decides |
| D-03 | The stories say upload_jobs; HLD has enrolment_jobs with result_ref in object storage | {blue}Use enrolment_jobs and a table enrolment_job_rows; no object storage in Phase 1{/blue} | Decided by the register: DR-14 |
| D-05 | Annex D.1 says base64 in JSON; 500 photos need multipart | {blue}Single and replace use JSON base64; bulk uses multipart; amend Annex D{/blue} | Decided by the register: DR-14 |
| R-01 | ST-TEN03-003-BE-16: the LLD names `backend/migrations/versions/0010_enrolment_job_rows.py` | Use `backend/migrations/versions/0012_enrolment_jobs_and_rows.py` | Decided by the register: DR-11 |
| T-01 | The LLD names the J test file only; the P, E, S and UX test files of this story are not in its tables | {blue}Use the suggested names in section 2 and add them to the LLD v0.2{/blue} | Not yet; the owner decides |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First sub-task document, written from LLD v0.1 pass 1 (no pseudo-code files yet) |
