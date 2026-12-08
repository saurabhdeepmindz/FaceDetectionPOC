# Sub-tasks US-API06-006 Request a report (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As a Tenant Admin I want to request a report of checks, refusals by reason or usage for a period, so that I get a finished file instead of raw logs.

| Item | Value |
|---|---|
| Story | US-API06-006 Request a report |
| Epic | EPIC-API-06 Operations and reports |
| Story type | BE (back end; no screen) |
| Built from | LLD EPIC-API-06 v0.1 (slices E1), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | C-API06-06 |
| Sub-tasks | 16 (ST-API06-006-BE-01 to ST-API06-006-BE-16) |
| Criteria | 7 (2 functional, 5 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API06-006-BE-10**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API06-006-01 | AC-API-06-10 | {blue}Given a Tenant Admin (20001), when it requests a report of checks, refusals by reason or usage for a period (`POST /admin/v1/reports`), then a job is accepted and an id is returned; `GET /admin/v1/reports/{id}` shows its progress. | `TC-API06-006-J01`, `TC-API06-006-P01` | ST-API06-006-BE-10 |
| SC-API06-006-02 | AC-API-06-13 | {blue}Given a report period older than the log retention (3 months in the cloud option), when the report is requested, then the report covers only the data still held and says so. | `TC-API06-006-J02`, `TC-API06-006-P02` | ST-API06-006-BE-10 |
| SC-API06-006-03 | AC-SEC-API-06-08 (security) | Given a device-scope key, a Platform user or any caller that is not a Tenant Admin, when it calls a report route, then 403 `FORBIDDEN` and a security-log entry; the routes follow the HLD role table (reports belong to the Tenant Admin). | `TC-API06-006-S01` | ST-API06-006-BE-11, ST-API06-006-BE-15 |
| SC-API06-006-04 | AC-SEC-API-06-09 (security) | {blue}Given a Viewer (20002) of the tenant, when it requests or downloads a report directly on the API, then it is refused, whatever the console shows (the Viewer rule is not stated, Appendix B 10). | `TC-API06-006-S02` | ST-API06-006-BE-11, ST-API06-006-BE-15 |
| SC-API06-006-05 | AC-SEC-API-06-11 (security) | Given a report type, period, format or sort name that is not on the list, or hostile strings in a field, when the report is requested, then 400 with the standard error naming the field; no job is created. | `TC-API06-006-S03` | ST-API06-006-BE-12 |
| SC-API06-006-06 | AC-SEC-API-06-13 (security) | Given the same report request sent twice (double click or retry with the same `Idempotency-Key`), when the second request arrives, then no second job is created; the first job id is returned. | `TC-API06-006-S04` | ST-API06-006-BE-10 |
| SC-API06-006-07 | AC-SEC-API-06-18 (security) | Given a report request, download, schedule change or failure, when the audit log is read, then an entry shows who, what, when and result, with no report content. | `TC-API06-006-S05` | ST-API06-006-BE-10 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API06-06 | `TC-API06-006-C06` | `backend/tests/api/test_reports_api.py` | ST-API06-006-BE-10 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-06 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| Reuse `AuditService.record` (EPIC-SEC-01) | ST-API06-006-BE-10 | build it in its own epic first, or use the stand-in below |
| Reuse `JobQueuePort.enqueue` (EPIC-SEC-01) | ST-API06-006-BE-10 | build it in its own epic first, or use the stand-in below |
| Reuse `RolePermissionPolicy.allows` (EPIC-SEC-01) | ST-API06-006-BE-15 | build it in its own epic first, or use the stand-in below |
| Reuse `RolePermissionPolicy` as built in EPIC-SEC-01 | ST-API06-006-BE-11 | build it in its own epic first, or use the stand-in below |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Guards, route registry, validator, repeat protection, audit, log masking, queue schema, no-store header, outside-call client | EPIC-SEC-01 | fakes in `tests/api/support` |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API06-006-BE-10 | `TC-API06-006-C06`, `TC-API06-006-J01`, `TC-API06-006-J02`, `TC-API06-006-P01`, `TC-API06-006-P02`, `TC-API06-006-S01`, `TC-API06-006-S02`, `TC-API06-006-S03`, `TC-API06-006-S04`, `TC-API06-006-S05` (the full list of the story) | service `report_request_service.py` (ReportRequestService) |
| 2 | ST-API06-006-BE-01 | supporting test (no case id) | json `structure.config.json` |
| 3 | ST-API06-006-BE-02 | supporting test (no case id) | init `__init__.py` |
| 4 | ST-API06-006-BE-03 | supporting test (no case id) | enum `report_type_enum.py` (ReportType) |
| 5 | ST-API06-006-BE-04 | supporting test (no case id) | enum `report_status_enum.py` (ReportStatus) |
| 6 | ST-API06-006-BE-05 | supporting test (no case id) | model `report_job_model.py` (ReportJobModel) |
| 7 | ST-API06-006-BE-06 | supporting test (no case id) | repo `contract.py` (ReportJobRepository) |
| 8 | ST-API06-006-BE-07 | supporting test (no case id) | repo `database.py` (DatabaseReportJobRepository) |
| 9 | ST-API06-006-BE-08 | supporting test (no case id) | init `__init__.py` |
| 10 | ST-API06-006-BE-09 | supporting test (no case id) | policy `report_period_policy.py` (ReportPeriodPolicy) |
| 11 | ST-API06-006-BE-11 | `TC-API06-006-S01`, `TC-API06-006-S02` | policy `role_permission_policy.py` (RolePermissionPolicy) |
| 12 | ST-API06-006-BE-12 | `TC-API06-006-S03` | schema `report_request_schema.py` (ReportRequestSchema) |
| 13 | ST-API06-006-BE-13 | supporting test (no case id) | schema `report_response_schema.py` (ReportJobSchema, ReportStatusSchema) |
| 14 | ST-API06-006-BE-14 | supporting test (no case id) | presenter `report_presenter.py` (ReportPresenter) |
| 15 | ST-API06-006-BE-15 | `TC-API06-006-S01`, `TC-API06-006-S02` | router `reports_router.py` (ReportsRouter) |
| 16 | ST-API06-006-BE-16 | supporting test (no case id) | migration `<revision>_reports.py` (ReportsMigration) |

## 5. The sub-tasks

### ST-API06-006-BE-01 structure.config.json (json, extend)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/structure.config.json` (Extend) |
| Classes and methods | configuration, no class |
| What to do | 1. Add `reports` to the core layer of `backend/structure.config.json`.<br>2. Run the two structure checks of `scripts/check.sh`. |
| Depends on | ST-API06-006-BE-10 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/tests/api/test_reports_api.py` (no case id of its own; carries US-API06-006). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 slice E1 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-006-BE-02 __init__.py (init, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/reports/__init__.py` (New) |
| Classes and methods | public door (rule B17) |
| What to do | 1. Create `libs/reports/__init__.py` as the public door (rule B17): export the request service, status service, download service, the ports and the enums.<br>2. Nothing else is imported from outside the library. |
| Depends on | ST-API06-006-BE-10 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/reports/test___init__.py` (no case id of its own; carries US-API06-006). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 slice E1 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-006-BE-03 ReportType (enum, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/reports/enums/report_type_enum.py` (New) |
| Classes and methods | `ReportType` |
| What to do | 1. Write the enum `ReportType` with {blue}`checks`, `refusals_by_reason`, `usage`{/blue}. |
| Depends on | ST-API06-006-BE-10 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/reports/enums/test_report_type_enum.py` (no case id of its own; carries US-API06-006). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 slice E1 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-006-BE-04 ReportStatus (enum, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/reports/enums/report_status_enum.py` (New) |
| Classes and methods | `ReportStatus` |
| What to do | 1. Write the enum `ReportStatus`: `queued`, `running`, `done`, `failed`, `expired` ({blue}suggested, Appendix B 2{/blue}; the word `done` is the API word, DR-14). |
| Depends on | ST-API06-006-BE-10 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/reports/enums/test_report_status_enum.py` (no case id of its own; carries US-API06-006). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 slice E1 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-006-BE-05 ReportJobModel (model, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/reports/models/report_job_model.py` (New) |
| Classes and methods | `ReportJobModel` |
| What to do | 1. `ReportJobModel` for table `report_jobs`: `id`, `tenant_id`, `requested_by`, `type`, `from_date`, `to_date`, `format`, `group_id`, `status`, `progress`, `file_key`, `error_code`, `idempotency_key`, `created_at`, `finished_at`, `expires_at`.<br>2. Index `(tenant_id, created_at desc)`; carries `tenant_id`; covered by row-level security.<br>3. Database tools are imported only in `models/` and the repository (rule B5). |
| Depends on | ST-API06-006-BE-10 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/reports/models/test_report_job_model.py` (no case id of its own; carries US-API06-006). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 slice E1 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-006-BE-06 ReportJobRepository (repo, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/reports/repositories/report_job/contract.py` (New) |
| Classes and methods | `ReportJobRepository`: `add`, `get`, `find_by_idempotency`, `mark` |
| What to do | 1. Write the contract `ReportJobRepository` with `add`, `get` (tenant filter), `find_by_idempotency` and `mark` (status, progress, file key, error code).<br>2. Interface only: no database import. |
| Depends on | ST-API06-006-BE-05 (model); ST-API06-006-BE-10 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/reports/repositories/report_job/test_contract.py` (no case id of its own; carries US-API06-006). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 slice E1 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-006-BE-07 DatabaseReportJobRepository (repo, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/reports/repositories/report_job/database.py` (New) |
| Classes and methods | `DatabaseReportJobRepository`: `add`, `get`, `find_by_idempotency`, `mark` |
| What to do | 1. Implement `DatabaseReportJobRepository.add`, `.get`, `.find_by_idempotency` and `.mark` against `report_jobs`.<br>2. The tenant filter comes from the credential, never from a parameter of the caller. |
| Depends on | ST-API06-006-BE-06 (same repository folder); ST-API06-006-BE-05 (model); ST-API06-006-BE-10 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/reports/repositories/report_job/test_database.py` (no case id of its own; carries US-API06-006). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 slice E1 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-006-BE-08 __init__.py (init, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/reports/repositories/report_job/__init__.py` (New) |
| Classes and methods | exports the contract and the database version |
| What to do | 1. Export the contract and the database version from `repositories/report_job/__init__.py`. |
| Depends on | ST-API06-006-BE-06 (same repository folder); ST-API06-006-BE-07 (same repository folder); ST-API06-006-BE-05 (model); ST-API06-006-BE-10 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/reports/repositories/report_job/test___init__.py` (no case id of its own; carries US-API06-006). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 slice E1 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-006-BE-09 ReportPeriodPolicy (policy, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/reports/policies/report_period_policy.py` (New) |
| Classes and methods | `ReportPeriodPolicy`: `clamp`, `retention_note` |
| What to do | 1. `clamp(from, to)`: limit the period to 31 days and the result to 100,000 rows (values of DR-18; kept in settings); a longer period is cut or refused as the schema says.<br>2. `retention_note(from, to)`: marks a period that starts before the log retention (3 months of logs, cloud option) as partly covered, so the report says so (AC-API-06-13).<br>3. Day arithmetic uses the shared day helper. |
| Depends on | ST-API06-006-BE-10 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/reports/policies/test_report_period_policy.py` (no case id of its own; carries US-API06-006). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 slice E1 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: period and retention use the shared day helper; test with the clock at 23:00 local time; Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the register rule DR-18 is applied; class under 250 lines, method under 30 |

### ST-API06-006-BE-10 ReportRequestService (service, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/reports/services/report_request_service.py` (New) |
| Classes and methods | `ReportRequestService`: `request`, `_find_repeat` |
| What to do | **`ReportRequestService.request`**<br>1. Take the tenant from the session only.<br>2. `ReportPeriodPolicy.clamp`: limit the period ({blue}suggested maximum 31 days and a row cap{/blue}); `retention_note` marks a period older than the log retention as partial (AC-API-06-13).<br>3. Control (A04, AC-SEC-API-06-13): `_find_repeat` looks for a job with the same `Idempotency-Key` (or same tenant, type, period, format within one minute); a repeat returns the first job id and creates nothing.<br>4. Control (A09, AC-SEC-API-06-18): in one transaction add the job row (`queued`) and `AuditService.record` (who, what, when; no report content).<br>5. After commit queue the job message `report_export` and return the id. |
| Depends on | ST-API06-006-BE-09 `ReportPeriodPolicy`; ST-API06-006-BE-06 `ReportJobRepository`; Reuse `AuditService.record` (EPIC-SEC-01); Reuse `JobQueuePort.enqueue` (EPIC-SEC-01); this card writes the story's tests first |
| Test first | `TC-API06-006-C06` in `backend/tests/api/test_reports_api.py`; `TC-API06-006-J01` in `backend/libs/reports/services/test_report_services.py`; `TC-API06-006-J02` in `backend/libs/reports/services/test_report_services.py`; `TC-API06-006-P01` in `backend/tests/api/test_reports_api.py`; `TC-API06-006-P02` in `backend/tests/api/test_reports_api.py`; `TC-API06-006-S01` in `backend/tests/security/test_reports_tenant_boundary.py`; `TC-API06-006-S02` in `backend/tests/security/test_reports_tenant_boundary.py`; `TC-API06-006-S03` in `backend/tests/security/test_reports_tenant_boundary.py`; `TC-API06-006-S04` in `backend/tests/security/test_reports_tenant_boundary.py`; `TC-API06-006-S05` in `backend/tests/security/test_reports_tenant_boundary.py`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 slice E1, steps table |
| OWASP | A04 · AC-SEC-API-06-13 · The same report request sent twice creates one job; A09 · AC-SEC-API-06-18 · A report request, download, schedule change or failure leaves an audit entry (who, what, when, result; no report content) |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: make the audit write fail; no job row is left; Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S04/S05 of AC-SEC-API-06-13, AC-SEC-API-06-18 passes, and `@owasp A04 AC-SEC-API-06-13` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-006-BE-11 RolePermissionPolicy (policy, extend)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/access/policies/role_permission_policy.py` (Extend) |
| Classes and methods | `RolePermissionPolicy`: `allows` |
| What to do | 1. Add one permission row `reports.manage` to `RolePermissionPolicy` (class built in EPIC-SEC-01): Tenant Admin (role 20001) only.<br>2. A Viewer (20002), Platform Super Administrator, Platform Support and any device-scope key are refused (DR-20 settles the Viewer rule).<br>3. `allows(role, permission)` returns false for any unknown role or permission. |
| Depends on | Reuse `RolePermissionPolicy` as built in EPIC-SEC-01; ST-API06-006-BE-10 (the story's tests are written first) |
| Test first | `TC-API06-006-S01` in `backend/tests/security/test_reports_tenant_boundary.py`; `TC-API06-006-S02` in `backend/tests/security/test_reports_tenant_boundary.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 slice E1 |
| OWASP | A01 · AC-SEC-API-06-08 · A device-scope key, a Platform user or any caller that is not a Tenant Admin gets 403 on a report route; A01 · AC-SEC-API-06-09 · {blue}A Viewer is refused on the report routes, whatever the console shows{/blue} |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S01/S02 of AC-SEC-API-06-08, AC-SEC-API-06-09 passes, and `@owasp A01 AC-SEC-API-06-08` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the register rule DR-20 is applied; class under 250 lines, method under 30 |

### ST-API06-006-BE-12 ReportRequestSchema (schema, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/schemas/reports/report_request_schema.py` (New) |
| Classes and methods | `ReportRequestSchema`: `check_lists` |
| What to do | **`ReportRequestSchema.check_lists`**<br>1. Control (A03, AC-SEC-API-06-11): `type` must be one of `ReportType` ({blue}checks, refusals_by_reason, usage{/blue}); `format` must be `csv` ({blue}Appendix B 3{/blue}); `from` and `to` are dates; `group_id` is optional and checked against the tenant's groups; any other name or hostile string gives 400 naming the field and creates no job. |
| Depends on | ST-API06-006-BE-10 (the story's tests are written first) |
| Test first | `TC-API06-006-S03` in `backend/tests/security/test_reports_tenant_boundary.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 slice E1, steps table |
| OWASP | A03 · AC-SEC-API-06-11 · Report type, period, format, sort name and free text are checked against lists and ranges; 400 names the field |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: `from` and `to` are dates read by the shared day helper; test at 23:00 local time; Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S03 of AC-SEC-API-06-11 passes, and `@owasp A03 AC-SEC-API-06-11` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-006-BE-13 ReportJobSchema (schema, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/reports/report_response_schema.py` (New) |
| Classes and methods | `ReportJobSchema`; `ReportStatusSchema` |
| What to do | 1. `ReportJobSchema`: job id, type, period, format, status.<br>2. `ReportStatusSchema`: job id, status, progress, and for `failed` a generic message only.<br>3. No file key, no storage address and no internal detail in either. |
| Depends on | ST-API06-006-BE-10 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/admin_api/schemas/reports/test_report_response_schema.py` (no case id of its own; carries US-API06-006). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 slice E1 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-006-BE-14 ReportPresenter (presenter, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/presenters/report_presenter.py` (New) |
| Classes and methods | `ReportPresenter`: `present_job`, `present_status` |
| What to do | 1. `ReportPresenter.present_job` and `.present_status` build the two replies from the schemas by allow-list.<br>2. The signed storage address is never part of these replies (the download route answers with a redirect). |
| Depends on | ST-API06-006-BE-10 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/admin_api/presenters/test_report_presenter.py` (no case id of its own; carries US-API06-006). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 slice E1 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-006-BE-15 ReportsRouter (router, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/monitoring/reports_router.py` (New) |
| Classes and methods | `ReportsRouter`: `request_report`, `get_report`, `download_report` |
| What to do | **`ReportsRouter.request_report`**<br>1. Guard: console session of a Tenant Admin (platform session and role guards of `admin_api`).<br>2. Control (A01, AC-SEC-API-06-08, -09): `RolePermissionPolicy.allows(role, reports.manage)`; a device-scope key, a Platform user, a Viewer {blue}(20002, Appendix B 10){/blue} or any other caller gets 403 `FORBIDDEN` and a security-log entry.<br>3. Validate with `ReportRequestSchema`; call `ReportRequestService.request` once; return `ReportPresenter.present_job`. |
| Depends on | Reuse `RolePermissionPolicy.allows` (EPIC-SEC-01); ST-API06-006-BE-12 `ReportRequestSchema`; ST-API06-006-BE-10 `ReportRequestService`; ST-API06-006-BE-14 `ReportPresenter`; ST-API06-006-BE-10 (the story's tests are written first) |
| Test first | `TC-API06-006-S01` in `backend/tests/security/test_reports_tenant_boundary.py`; `TC-API06-006-S02` in `backend/tests/security/test_reports_tenant_boundary.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 slice E1, steps table |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: job id in `GET /admin/v1/reports/{id}`: format a UUID; the shared id pipe refuses a bad one; the route is added to the hostile-input sweep and the company-scope manifest; Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-006-BE-16 ReportsMigration (migration, new)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/migrations/versions/0021_report_jobs_and_schedules.py` (New); LLD says `backend/migrations/versions/<revision>_reports.py` |
| Classes and methods | `ReportsMigration`: `upgrade`, `downgrade` |
| What to do | 1. Create `backend/migrations/versions/0021_report_jobs_and_schedules.py` (one migration for both groups of tables, number from DR-11) and write its first half here: table `report_jobs`, index `(tenant_id, created_at desc)`, `tenant_id` and the row-level security policy.<br>2. `upgrade` creates it; `downgrade` drops it. The schedule tables are added to the same file by ST-API06-009-BE-11. |
| Depends on | ST-API06-006-BE-10 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/migrations/versions/test_<revision>_reports.py` (no case id of its own; carries US-API06-006). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 slice E1 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the register rule DR-11 is applied; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API06-006-BE-01 | - | supporting | `backend/structure.config.json` | 6.5 slice E1 |
| ST-API06-006-BE-02 | - | supporting | `backend/libs/reports/__init__.py` | 6.5 slice E1 |
| ST-API06-006-BE-03 | - | supporting | `backend/libs/reports/enums/report_type_enum.py` | 6.5 slice E1 |
| ST-API06-006-BE-04 | - | supporting | `backend/libs/reports/enums/report_status_enum.py` | 6.5 slice E1 |
| ST-API06-006-BE-05 | - | supporting | `backend/libs/reports/models/report_job_model.py` | 6.5 slice E1 |
| ST-API06-006-BE-06 | - | supporting | `backend/libs/reports/repositories/report_job/contract.py` | 6.5 slice E1 |
| ST-API06-006-BE-07 | - | supporting | `backend/libs/reports/repositories/report_job/database.py` | 6.5 slice E1 |
| ST-API06-006-BE-08 | - | supporting | `backend/libs/reports/repositories/report_job/__init__.py` | 6.5 slice E1 |
| ST-API06-006-BE-09 | - | supporting | `backend/libs/reports/policies/report_period_policy.py` | 6.5 slice E1 |
| ST-API06-006-BE-10 | AC-API-06-10, AC-API-06-13, AC-SEC-API-06-13, AC-SEC-API-06-18 | TC-API06-006-C06, TC-API06-006-J01, TC-API06-006-J02, TC-API06-006-P01, TC-API06-006-P02, TC-API06-006-S01, TC-API06-006-S02, TC-API06-006-S03, TC-API06-006-S04, TC-API06-006-S05 | `backend/libs/reports/services/report_request_service.py` | 6.5 slice E1 |
| ST-API06-006-BE-11 | AC-SEC-API-06-08, AC-SEC-API-06-09 | TC-API06-006-S01, TC-API06-006-S02 | `backend/libs/access/policies/role_permission_policy.py` | 6.5 slice E1 |
| ST-API06-006-BE-12 | AC-SEC-API-06-11 | TC-API06-006-S03 | `backend/apps/admin_api/schemas/reports/report_request_schema.py` | 6.5 slice E1 |
| ST-API06-006-BE-13 | - | supporting | `backend/apps/admin_api/schemas/reports/report_response_schema.py` | 6.5 slice E1 |
| ST-API06-006-BE-14 | - | supporting | `backend/apps/admin_api/presenters/report_presenter.py` | 6.5 slice E1 |
| ST-API06-006-BE-15 | AC-SEC-API-06-08, AC-SEC-API-06-09 | TC-API06-006-S01, TC-API06-006-S02 | `backend/apps/admin_api/routers/monitoring/reports_router.py` | 6.5 slice E1 |
| ST-API06-006-BE-16 | - | supporting | `backend/migrations/versions/<revision>_reports.py` | 6.5 slice E1 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD steps; when pass 2 of the LLD exists the card gains the file path, and `@status` moves pseudo -> elaborated -> built.
- Test first: write the failing test of the card from the criterion's Given / When / Then, then the code, then run it green.
- Reuse the platform classes of EPIC-SEC-01 (and the owners named by the decision register); never build a copy.
- Limits: 250 lines a class, 30 lines a method; one job per class; the router stays thin.
- Update the LLD with the code when a file, class or method changes; the sub-task id never changes.
- No secret, key, image, template or token in a log line, a reply or a test fixture; use test values only.
- A control card is not marked built until its security test passes and `@owasp <code> <criterion>` is in the class block.

## 8. Open points

| # | Question | Suggested answer | Decision made |
|---|---|---|---|
| 1 | ST-API06-006-BE-09: the register DR-18 differs from the LLD. LLD says: suggested maximum 31 days and a row cap (blue, no number for the cap). | Follow the register: export limit 31 days and 100,000 rows. | Decided (DR-18) |
| 2 | ST-API06-006-BE-11: the register DR-20 differs from the LLD. LLD says: the Viewer refusal is blue (Appendix B 10). | Follow the register: Platform roles are refused on tenant routes; a Viewer reads lists read-only and has no export. | Decided (DR-20) |
| 3 | ST-API06-006-BE-16: the register DR-11 differs from the LLD. LLD says: `<revision>_reports.py`, a separate file for jobs. | Follow the register: migration 0021 `report_jobs_and_schedules` (API-06), one file. | Decided (DR-11) |
| 4 | Phase of reports: FRD says Phase 2; Annex D and HLD list the calls (LLD point 1) | {blue}Decide before slice E is planned: Phase 1 API only, or Phase 2. Until then slice E stays blue.{/blue} | Open: suggested answer applies |
| 5 | Report request fields, statuses, limits (LLD point 2) | {blue}`type` (checks, refusals_by_reason, usage), `from`, `to`, `format` (csv), optional `group_id`; maximum period and row count; statuses queued, running, done, failed, expired. Fix in the OpenAPI file.{/blue} | Open: suggested answer applies |
| 6 | Format: CSV or PDF (LLD point 3) | {blue}CSV only in Phase 1; PDF later.{/blue} | Open: suggested answer applies |
| 7 | Viewer and Platform Support on reports (LLD point 10) | {blue}Tenant Admin only; confirm with the console epics.{/blue} | Open: suggested answer applies |
| 8 | Report content and retention (3 months of logs; usage retention not stated) (LLD point 11) | {blue}Reports limited to retained data and say so; link, not file, by e-mail.{/blue} | Open: suggested answer applies |
| 9 | `libs/reports` layer and name (LLD point 16) | {blue}Core layer, beside `pipeline`; it uses ports for the real reads.{/blue} | Open: suggested answer applies |
| 10 | Method names of the platform classes (`is_public`, `assert_inventory`, `allows`, `record`, `mask`, `hit`) (LLD point 24) | {blue}Align this LLD with the LLD of EPIC-SEC-01 when it is published.{/blue} | Open: suggested answer applies |
| 11 | Slice E is blue until the phase decision (LLD Appendix B 1). | {blue}Build slice E only after the decision; the FR-025 stories do not depend on it.{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
