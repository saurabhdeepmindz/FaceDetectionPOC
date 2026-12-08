# Sub-tasks US-TEN03-004 The bulk job runs photo by photo and the result report is served (server) (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the story, the LLD or the decision register. Paths are relative to `source-code/`. Sizes are relative; hours are shared out at sprint planning.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives the cards of one story: the file, the class and method, what to do, what it needs, the test written first and when it is done. The LLD reserved the IDs; none is changed here.

| Item | Value |
|---|---|
| Story | US-TEN03-004 The bulk job runs photo by photo and the result report is served (server) (BE) |
| Epic | EPIC-TEN-03 |
| Built from | LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md (slices 6.4); stories.json v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`) |
| Sub-tasks (cards) | 9 |
| Criteria | 10 (4 functional, 6 security) |
| Pseudo-code | Not yet written (pass 2). Each card points to the LLD steps; the pseudo-code is copied from the LLD when pass 2 exists |
| Version | v0.1 draft, 5 December 2026 |

**Test-letter note.** J is a unit test (pytest for the back end, Vitest for the front end), P a pytest API test, E a Playwright journey, S a security test, UX a screen-state check. A full test id is `TC-TEN03-004-<letter><nn>`.

## 2. Acceptance criteria and tests

One row per criterion. A functional criterion has the pair J (unit) and P (API); a security criterion has one security test S. The functional numbers count in order; security criteria are counted separately.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN03-004-A1 | AC-TEN-10-07 | {blue}Given a bulk upload, when each photo is processed, then it passes the same quality and live-person gate as one made through the API (FR-011), and a refusal of one photo does not stop the others.{/blue} | TC-TEN03-004-J01, TC-TEN03-004-P01 | ST-TEN03-004-BE-03, ST-TEN03-004-BE-01 |
| TEN03-004-A2 | AC-TEN-10-08 | {blue}Given a bulk upload is running, when the progress is asked, then the reply gives how many photos are processed, accepted and refused, and the report is still there when the admin returns.{/blue} | TC-TEN03-004-J02, TC-TEN03-004-P02 | ST-TEN03-004-BE-03, ST-TEN03-004-BE-01 |
| TEN03-004-A3 | AC-TEN-10-09 | {blue}Given a finished bulk upload, when the report is read, then it lists every employee as Accepted or Refused, with the reason code and hint for each refusal, and the counts agree with the rows.{/blue} | TC-TEN03-004-J03, TC-TEN03-004-P03 | ST-TEN03-004-BE-03, ST-TEN03-004-BE-01 |
| TEN03-004-A4 | AC-TEN-10-10 | Given any bulk photo, when the face record has been made or the photo refused, then the photo is not kept anywhere; only the face template and quality figures are kept. | TC-TEN03-004-J04, TC-TEN03-004-P04 | ST-TEN03-004-BE-03, ST-TEN03-004-BE-01 |
| TEN03-004-A5 | AC-SEC-TEN-10-02 | Given a signed-in user of tenant A, when they send an upload job identifier of tenant B, then nothing of tenant B is returned. | TC-TEN03-004-S01 | ST-TEN03-004-BE-03 |
| TEN03-004-A6 | AC-SEC-TEN-10-03 | Given a call with no valid sign-in or an expired session, when it reads an upload report, then it is refused. | TC-TEN03-004-S02 | ST-TEN03-004-BE-05 |
| TEN03-004-A7 | AC-SEC-TEN-10-08 | {blue}Given one photo of a bulk upload fails inside processing, when the job continues, then that employee is refused with a reason and no half-made record remains (no employee without a face record, no face record without employee); the other employees are not affected.{/blue} | TC-TEN03-004-S03 | ST-TEN03-004-BE-03 |
| TEN03-004-A8 | AC-SEC-TEN-10-09 | Given the logs, error replies, job results and storage after an upload, when they are scanned, then no photo, face template or vector is found, and error messages do not echo the photo. | TC-TEN03-004-S04 | ST-TEN03-004-BE-03 |
| TEN03-004-A9 | AC-SEC-TEN-10-10 | Given a result report that lists employee IDs and names, when it is returned, then it holds only ID, name, result and reason, and tells browsers and proxies not to store it. | TC-TEN03-004-S05 | ST-TEN03-004-BE-07 |
| TEN03-004-A10 | AC-SEC-TEN-10-11 | Given a bulk upload, when it ends, then an entry with who, what, when, the counts and the result is written to the audit log without the pictures. | TC-TEN03-004-S06 | ST-TEN03-004-BE-03 |

Test files. J: ST-TEN03-004-BE-09 (file named on the card).
P: {blue}`backend/tests/api/test_us_ten03_004.py`{/blue}. S: {blue}`backend/tests/security/test_us_ten03_004.py`{/blue}, saved under `.../test-results/security/`. File names are suggested; the LLD names only the J file.

## 3. What must exist first

| Needed | From | Why | Stand-in until it exists |
|---|---|---|---|
| Reuse Session and role guards of the console API; SessionAuthenticationService.authenticate | EPIC-SEC-01 | All routes (A01, A07); call it, do not rebuild it | Fake in the unit tests |
| Reuse AuditService.record | EPIC-SEC-01 | Single, replace, bulk start and end; call it, do not rebuild it | Fake in the unit tests |
| Reuse NoStoreMiddleware, LogMaskingFilter, base exception handler, request schema rules, presenter rule | EPIC-SEC-01 | All replies; call it, do not rebuild it | Fake in the unit tests |
| Quality and live-person gate, template | EPIC-API-01, EPIC-API-03 | INTERNAL-CONFIRMED (shared interface TBD-Future); used in 6.1, 6.2, 6.4; reached by QualityGatePort.assess; adapter wraps EnrollmentPipelineService | FakeQualityGate (tests) with fixed outcomes by file name |
| Job queue and worker | EPIC-SEC-01 (queue contracts), EPIC-API-06 (worker and job operations) | INTERNAL-CONFIRMED (operations TBD-Future); used in 6.3, 6.4; reached by JobQueuePort.enqueue; worker main | In-process queue in tests; worker started by the test |
| Allowance counting (does enrolment count?) | EPIC-TEN-08, EPIC-PLT-02 (Q-014) | INTERNAL-TBD-Future; used in 6.1 to 6.4; reached by Not counted (assumed) | No call; nothing to stand in for |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN03-004-BE-09 | all: J01, P01, J02, P02, J03, P03, J04, P04, S01, S02, S03, S04, S05, S06 | Test pack: write every test of the story from the criteria, as failing placeholders |
| 2 | ST-TEN03-004-BE-08 | none of its own | JobNotFoundException (404, same body for another tenant's job) |
| 3 | ST-TEN03-004-BE-06 | none of its own | JobReportResponse: job_id, state, counts, rows; JobRowItem: id, name, result, reason_code, hint (no photo) |
| 4 | ST-TEN03-004-BE-03 | J01, P01, J02, P02, J03, P03, J04, P04, S01, S03, S04, S06 | BulkRowService: process_row (gate, one transaction per row, drop the photo) |
| 5 | ST-TEN03-004-BE-04 | none of its own | BulkReportService: get_report (progress counts and rows for the same tenant) |
| 6 | ST-TEN03-004-BE-07 | S05 | JobReportPresenter: present |
| 7 | ST-TEN03-004-BE-05 | S02 | jobs_router: get_job (GET /admin/v1/jobs/{job_id}) |
| 8 | ST-TEN03-004-BE-01 | J01, P01, J02, P02, J03, P03, J04, P04 | BulkEnrolTask: run (bounded pool, one row at a time per slot) |
| 9 | ST-TEN03-004-BE-02 | none of its own | worker main: register BulkEnrolTask for job name bulk_enrol |

## 5. The sub-tasks

### ST-TEN03-004-BE-01 BulkEnrolTask: run (bounded pool, one row at a time per slot)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/apps/worker/tasks/bulk_enrol_task.py` (New) |
| Classes and methods | BulkEnrolTask: run (bounded pool, one row at a time per slot) |
| What to do | Write the worker task: BulkEnrolTask: run (bounded pool, one row at a time per slot).<br>Steps, in order:<br>1. Take the job; build the tenant scope from the job record (the worker has no session; the id was set by an authenticated request); set the job running (BulkEnrolTask.run; BulkJobService.mark_running).<br>2. Loop over pending rows with a bounded pool (UploadLimits.worker_pool_size) (BulkEnrolTask.run).<br>3. Take the photo from the staging slot (it is deleted on take) (PhotoStagingPort.take).<br>4. Run the gate in memory; on refusal store reason code and hint for the row (QualityGatePort.assess; BulkJobService.add_result).<br>5. On pass: one unit of work for the row: insert employee, insert face record, store the row result; commit. On any error roll back that row only and store 'refused: internal reason' (UnitOfWork.begin; EmployeeRepository.insert_employee; FaceTemplateRepository.add_current; BulkRowService.process_row).<br>6. Update the counts after each row (EnrolmentJobRepository.update_counts).<br>7. When the last row is done: write the audit entry with the counts and mark the job done (BulkJobService.finish; AuditService.record).<br>8. Any photo still in the staging slot after the job ends is deleted (and the TTL removes the rest) (PhotoStagingPort.delete).<br>9. Guard: session valid (after sign-out the call returns UNAUTHORIZED and nothing); job id is an opaque id of the server's form, anything else is VALIDATION_FAILED (SessionAuthenticationService.authenticate; jobs_router.get_job).<br>10. Read the job and rows inside the tenant scope; a job of another tenant gives the same NOT_FOUND (EnrolmentJobRepository.get; BulkReportService.get_report).<br>11. Shape state, total, processed, accepted, refused and rows (id, name, result, reason code, hint) (JobReportPresenter.present).<br>12. Reply with no-store headers (NoStoreMiddleware.dispatch). |
| Depends on | ST-TEN03-004-BE-09 (tests first); ST-TEN03-004-BE-03; ST-TEN03-004-BE-04; Reuse SessionAuthenticationService (EPIC-SEC-01); Reuse UnitOfWork (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01); Reuse NoStoreMiddleware (EPIC-SEC-01); Port PhotoStagingPort (declared in this epic); Port QualityGatePort (EPIC-API-01, EPIC-API-03); stand-in: FakeQualityGate (tests) with fixed outcomes by file name |
| Test first | TC-TEN03-004-J01, TC-TEN03-004-P01, TC-TEN03-004-J02, TC-TEN03-004-P02, TC-TEN03-004-J03, TC-TEN03-004-P03, TC-TEN03-004-J04, TC-TEN03-004-P04. Written first in ST-TEN03-004-BE-09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table |
| Done when | tests J01, P01, J02, P02, J03, P03, J04, P04 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-004-BE-02 worker main: register BulkEnrolTask for job name bulk_enrol

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/worker/main.py` (Extend) |
| Classes and methods | worker main: register BulkEnrolTask for job name bulk_enrol |
| What to do | Register the task in the worker entry: worker main: register BulkEnrolTask for job name bulk_enrol.<br>Behaviour: as the LLD 6.4 class row says. |
| Depends on | ST-TEN03-004-BE-09 (tests first); ST-TEN03-004-BE-01 |
| Test first | No test id of its own. Written first in ST-TEN03-004-BE-09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-004-BE-03 BulkRowService: process_row (gate, one transaction per row, drop the photo)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/employees/services/bulk_row_service.py` (New) |
| Classes and methods | BulkRowService: process_row (gate, one transaction per row, drop the photo) |
| What to do | Write the service: BulkRowService: process_row (gate, one transaction per row, drop the photo). Keep each method under 30 lines and the class under 250.<br>Steps, in order:<br>1. Take the job; build the tenant scope from the job record (the worker has no session; the id was set by an authenticated request); set the job running (BulkEnrolTask.run; BulkJobService.mark_running).<br>2. Loop over pending rows with a bounded pool (UploadLimits.worker_pool_size) (BulkEnrolTask.run).<br>3. Take the photo from the staging slot (it is deleted on take) (PhotoStagingPort.take).<br>4. Run the gate in memory; on refusal store reason code and hint for the row (QualityGatePort.assess; BulkJobService.add_result).<br>5. On pass: one unit of work for the row: insert employee, insert face record, store the row result; commit. On any error roll back that row only and store 'refused: internal reason' (UnitOfWork.begin; EmployeeRepository.insert_employee; FaceTemplateRepository.add_current; BulkRowService.process_row).<br>6. Update the counts after each row (EnrolmentJobRepository.update_counts).<br>7. When the last row is done: write the audit entry with the counts and mark the job done (BulkJobService.finish; AuditService.record).<br>8. Any photo still in the staging slot after the job ends is deleted (and the TTL removes the rest) (PhotoStagingPort.delete).<br>9. Guard: session valid (after sign-out the call returns UNAUTHORIZED and nothing); job id is an opaque id of the server's form, anything else is VALIDATION_FAILED (SessionAuthenticationService.authenticate; jobs_router.get_job).<br>10. Read the job and rows inside the tenant scope; a job of another tenant gives the same NOT_FOUND (EnrolmentJobRepository.get; BulkReportService.get_report).<br>11. Shape state, total, processed, accepted, refused and rows (id, name, result, reason code, hint) (JobReportPresenter.present).<br>12. Reply with no-store headers (NoStoreMiddleware.dispatch).<br>Call the platform class; do not rebuild it: Reuse UnitOfWork (EPIC-SEC-01). |
| Depends on | ST-TEN03-004-BE-09 (tests first); ST-TEN03-004-BE-08; Reuse SessionAuthenticationService (EPIC-SEC-01); Reuse UnitOfWork (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01); Reuse NoStoreMiddleware (EPIC-SEC-01); Port PhotoStagingPort (declared in this epic); Port QualityGatePort (EPIC-API-01, EPIC-API-03); stand-in: FakeQualityGate (tests) with fixed outcomes by file name |
| Test first | TC-TEN03-004-J01, TC-TEN03-004-P01, TC-TEN03-004-J02, TC-TEN03-004-P02, TC-TEN03-004-J03, TC-TEN03-004-P03, TC-TEN03-004-J04, TC-TEN03-004-P04, TC-TEN03-004-S01, TC-TEN03-004-S03, TC-TEN03-004-S04, TC-TEN03-004-S06. Written first in ST-TEN03-004-BE-09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table |
| OWASP | A02 · AC-SEC-TEN-10-09 · Each row of a bulk job drops its photo as soon as the row is processed<br>A04 · AC-SEC-TEN-10-08 · One failing photo of a bulk job is refused with a reason; no half-made record remains; others are not affected<br>A01 · AC-SEC-TEN-10-02 · Given a signed-in user of tenant A, when they send an upload job identifier of tenant B, then nothing of tenant B is returned. The control class is built in ST-TEN03-001-BE-18, ST-TEN03-003-BE-11; this card keeps it true on this story's route or screen.<br>A09 · AC-SEC-TEN-10-11 · Given a bulk upload, when it ends, then an entry with who, what, when, the counts and the result is written to the audit log without the pictures. The control class is built in ST-TEN03-001-BE-18, ST-TEN03-003-BE-08; this card keeps it true on this story's route or screen. |
| Done when | tests J01, P01, J02, P02, J03, P03, J04, P04 pass; the security test S01, S03, S04, S06 of AC-SEC-TEN-10-02, AC-SEC-TEN-10-08, AC-SEC-TEN-10-09, AC-SEC-TEN-10-11 passes, and `@owasp A01 AC-SEC-TEN-10-02` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: force the second write to fail and show the first is undone (tests S03)<br>Not applicable: branch table, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-004-BE-04 BulkReportService: get_report (progress counts and rows for the same tenant)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/employees/services/bulk_report_service.py` (New) |
| Classes and methods | BulkReportService: get_report (progress counts and rows for the same tenant) |
| What to do | Write the service: BulkReportService: get_report (progress counts and rows for the same tenant). Keep each method under 30 lines and the class under 250.<br>DR-14: Report state values are queued, running, done, failed.<br>Steps, in order:<br>1. Read the job and rows inside the tenant scope; a job of another tenant gives the same NOT_FOUND (EnrolmentJobRepository.get; BulkReportService.get_report). |
| Depends on | ST-TEN03-004-BE-09 (tests first); ST-TEN03-004-BE-08 |
| Test first | No test id of its own. Written first in ST-TEN03-004-BE-09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-004-BE-05 jobs_router: get_job (GET /admin/v1/jobs/{job_id})

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/employees/jobs_router.py` (New) |
| Classes and methods | jobs_router: get_job (GET /admin/v1/jobs/{job_id}) |
| What to do | Add the route handler in the router file. Keep it thin: guard, schema, one service call, presenter. No business rule here. Handler: jobs_router: get_job (GET /admin/v1/jobs/{job_id}).<br>Steps, in order:<br>1. Guard: session valid (after sign-out the call returns UNAUTHORIZED and nothing); job id is an opaque id of the server's form, anything else is VALIDATION_FAILED (SessionAuthenticationService.authenticate; jobs_router.get_job).<br>Call the platform class; do not rebuild it: Reuse SessionAuthenticationService (EPIC-SEC-01). |
| Depends on | ST-TEN03-004-BE-09 (tests first); ST-TEN03-004-BE-06; ST-TEN03-004-BE-07; ST-TEN03-004-BE-03; ST-TEN03-004-BE-04; Reuse SessionAuthenticationService (EPIC-SEC-01) |
| Test first | TC-TEN03-004-S02. Written first in ST-TEN03-004-BE-09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table |
| OWASP | A07 · AC-SEC-TEN-10-03 · An expired session is refused on every route; the page goes to sign-in and the photo is not sent again |
| Done when | the unit tests that touch this file pass; the security test S02 of AC-SEC-TEN-10-03 passes, and `@owasp A07 AC-SEC-TEN-10-03` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401: S02; 404: S01; 422: J03; 500 and network: no internal text in the body; shared handler tests of EPIC-SEC-01 (no 500 branch is added here); Identifiers in the path: `job_id` has one stated format and the shared pipe refuses anything else before a lookup; the route is added to the hostile-input sweep and the company-scope manifest<br>Not applicable: rollback test, date rule, credential question, late call. |

### ST-TEN03-004-BE-06 JobReportResponse: job_id, state, counts, rows; JobRowItem: id, name, result, re

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/employees/job_report_schema.py` (New) |
| Classes and methods | JobReportResponse: job_id, state, counts, rows; JobRowItem: id, name, result, reason_code, hint (no photo) |
| What to do | Write the request or response model: JobReportResponse: job_id, state, counts, rows; JobRowItem: id, name, result, reason_code, hint (no photo). Refuse unknown fields; validate before any work; a reply never holds a photo, a template or a secret.<br>DR-14: `state` says `done` (the contract text and LLD say finished).<br>Behaviour: as the LLD 6.4 class row says. |
| Depends on | ST-TEN03-004-BE-09 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN03-004-BE-09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-004-BE-07 JobReportPresenter: present

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/presenters/job_report_presenter.py` (New) |
| Classes and methods | JobReportPresenter: present |
| What to do | Write the presenter: JobReportPresenter: present. It shapes the reply and drops everything not listed.<br>Steps, in order:<br>1. Shape state, total, processed, accepted, refused and rows (id, name, result, reason code, hint) (JobReportPresenter.present).<br>Call the platform class; do not rebuild it: Reuse NoStoreMiddleware and Presenters rule (EPIC-SEC-01). |
| Depends on | ST-TEN03-004-BE-09 (tests first); ST-TEN03-004-BE-06; Reuse NoStoreMiddleware and Presenters rule (EPIC-SEC-01) |
| Test first | TC-TEN03-004-S05. Written first in ST-TEN03-004-BE-09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table |
| OWASP | A02 · AC-SEC-TEN-10-10 · The report holds only id, name, result and reason and carries no-store headers |
| Done when | the unit tests that touch this file pass; the security test S05 of AC-SEC-TEN-10-10 passes, and `@owasp A02 AC-SEC-TEN-10-10` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-004-BE-08 JobNotFoundException (404, same body for another tenant's job)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/errors/job_not_found_exception.py` (New) |
| Classes and methods | JobNotFoundException (404, same body for another tenant's job) |
| What to do | Write the exception class(es): JobNotFoundException (404, same body for another tenant's job). The body carries a code and a hint only, never user data.<br>Behaviour: as the LLD 6.4 class row says. |
| Depends on | ST-TEN03-004-BE-09 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN03-004-BE-09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN03-004-BE-09 BulkRowServiceTests: one failing row does not stop the job; no half record (J)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/employees/services/test_bulk_row_service.py` (New) |
| Classes and methods | BulkRowServiceTests: one failing row does not stop the job; no half record (J) |
| What to do | Write the tests of the story from the criteria in section 2: BulkRowServiceTests: one failing row does not stop the job; no half record (J). Each test starts as a failing placeholder and becomes real as the cards are built.<br>Also create the P file `backend/tests/api/test_us_ten03_004.py` and the S file `backend/tests/security/test_us_ten03_004.py` (suggested names) for the P and S cases of section 2. |
| Depends on | Nothing in this story |
| Test first | This card is the test pack. Tests: J01, P01, J02, P02, J03, P03, J04, P04, S01, S02, S03, S04, S05, S06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 |
| Done when | every test of the story exists, failed for the right reason before the code, and passes at the end; S tests are saved under `.../test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

## 6. Trace of the sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-TEN03-004-BE-01 | TEN03-004-A1, TEN03-004-A2, TEN03-004-A3, TEN03-004-A4 | J01, P01, J02, P02, J03, P03, J04, P04 | backend/apps/worker/tasks/bulk_enrol_task.py | 6.4 |
| ST-TEN03-004-BE-02 | - | - | backend/apps/worker/main.py | 6.4 |
| ST-TEN03-004-BE-03 | TEN03-004-A1, TEN03-004-A10, TEN03-004-A2, TEN03-004-A3, TEN03-004-A4, TEN03-004-A5, TEN03-004-A7, TEN03-004-A8 | J01, P01, J02, P02, J03, P03, J04, P04, S01, S03, S04, S06 | backend/libs/employees/services/bulk_row_service.py | 6.4 |
| ST-TEN03-004-BE-04 | - | - | backend/libs/employees/services/bulk_report_service.py | 6.4 |
| ST-TEN03-004-BE-05 | TEN03-004-A6 | S02 | backend/apps/admin_api/routers/employees/jobs_router.py | 6.4 |
| ST-TEN03-004-BE-06 | - | - | backend/apps/admin_api/schemas/employees/job_report_schema.py | 6.4 |
| ST-TEN03-004-BE-07 | TEN03-004-A9 | S05 | backend/apps/admin_api/presenters/job_report_presenter.py | 6.4 |
| ST-TEN03-004-BE-08 | - | - | backend/libs/employees/errors/job_not_found_exception.py | 6.4 |
| ST-TEN03-004-BE-09 | - | - | backend/libs/employees/services/test_bulk_row_service.py | 6.4 |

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
| B-05 | Is the report kept, for how long, downloadable? | {blue}Keep 3 months; offer a CSV download later{/blue} | Not yet; the owner decides |
| B-10 | Where the report (personal data) is stored | {blue}Table enrolment_job_rows, encrypted at rest, deleted with the tenant and after 3 months{/blue} | Not yet; the owner decides |
| D-03 | The stories say upload_jobs; HLD has enrolment_jobs with result_ref in object storage | {blue}Use enrolment_jobs and a table enrolment_job_rows; no object storage in Phase 1{/blue} | Decided by the register: DR-14 |
| T-01 | The LLD names the J test file only; the P, E, S and UX test files of this story are not in its tables | {blue}Use the suggested names in section 2 and add them to the LLD v0.2{/blue} | Not yet; the owner decides |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First sub-task document, written from LLD v0.1 pass 1 (no pseudo-code files yet) |
