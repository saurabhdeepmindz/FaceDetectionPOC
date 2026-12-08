# Sub-tasks US-API06-007 Report job, status and failure (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As a Tenant Admin I want to see the progress of my report and be told if it fails, so that I know when to download it.

| Item | Value |
|---|---|
| Story | US-API06-007 Report job, status and failure |
| Epic | EPIC-API-06 Operations and reports |
| Story type | BE (back end; no screen) |
| Built from | LLD EPIC-API-06 v0.1 (slices E2), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | C-API06-07 |
| Sub-tasks | 9 (ST-API06-007-BE-01 to ST-API06-007-BE-09) |
| Criteria | 3 (1 functional, 2 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API06-007-BE-01**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API06-007-01 | AC-API-06-12 | {blue}Given a report job that fails, when the job ends, then it is retried twice and then the requester is told the report failed, with no internal detail (HLD J5). | `TC-API06-007-J01`, `TC-API06-007-P01` | ST-API06-007-BE-08 |
| SC-API06-007-02 | AC-SEC-API-06-10 (security) | Given a report id that belongs to another tenant, when its status or download is requested, then `NOT_FOUND`; nothing of the other tenant is shown. | `TC-API06-007-S01` | ST-API06-007-BE-01 |
| SC-API06-007-03 | AC-SEC-API-06-15 (security) | Given a report job message in the queue, when the worker reads it, then it is plain data with a schema and carries no code or object type. | `TC-API06-007-S02` | ST-API06-007-BE-03 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API06-07 | `TC-API06-007-C07` | `backend/tests/api/test_reports_api.py` | ST-API06-007-BE-01 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-06 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| Reuse JobQueuePort (EPIC-SEC-01) | ST-API06-007-BE-03 | build it in its own epic first, or use the stand-in below |
| Reuse `JobNamesService` as built in EPIC-SEC-01 | ST-API06-007-BE-09 | build it in its own epic first, or use the stand-in below |
| Reuse `TenantScopeService.scope_for` (EPIC-SEC-01) | ST-API06-007-BE-01 | build it in its own epic first, or use the stand-in below |
| ST-API06-006-BE-06 `ReportJobRepository` | ST-API06-007-BE-01 | build that card first (LLD build order) |
| ST-API06-008-BE-02 `CsvWriterService` | ST-API06-007-BE-08 | build that card first (LLD build order) |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Guards, route registry, validator, repeat protection, audit, log masking, queue schema, no-store header, outside-call client | EPIC-SEC-01 | fakes in `tests/api/support` |
| TBD-Future: EPIC-TEN-07 and EPIC-TEN-08 delivered; check logs and usage counts of the caller's tenant | EPIC-TEN-07, EPIC-TEN-08, EPIC-PLT-03 | `EmptyReportDataService`; unit tests use an in-memory data set |
| Object storage for report files (HLD 19.4) | platform | a local folder adapter for tests |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API06-007-BE-01 | `TC-API06-007-C07`, `TC-API06-007-J01`, `TC-API06-007-P01`, `TC-API06-007-S01`, `TC-API06-007-S02` (the full list of the story) | service `report_status_service.py` (ReportStatusService) |
| 2 | ST-API06-007-BE-02 | supporting test (no case id) | policy `report_status_policy.py` (ReportStatusPolicy) |
| 3 | ST-API06-007-BE-03 | `TC-API06-007-S02` | model `report_job_message_model.py` (ReportJobMessage) |
| 4 | ST-API06-007-BE-04 | supporting test (no case id) | port `report_data_port.py` (ReportDataPort) |
| 5 | ST-API06-007-BE-05 | supporting test (no case id) | service `empty_report_data_service.py` (EmptyReportDataService) |
| 6 | ST-API06-007-BE-06 | supporting test (no case id) | port `report_storage_port.py` (ReportStoragePort) |
| 7 | ST-API06-007-BE-07 | supporting test (no case id) | service `report_builder_service.py` (ReportBuilderService) |
| 8 | ST-API06-007-BE-08 | `TC-API06-007-J01`, `TC-API06-007-P01` | task `export_report_task.py` (ExportReportTask) |
| 9 | ST-API06-007-BE-09 | supporting test (no case id) | service `job_names_service.py` (JobNamesService) |

## 5. The sub-tasks

### ST-API06-007-BE-01 ReportStatusService (service, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/reports/services/report_status_service.py` (New) |
| Classes and methods | `ReportStatusService`: `get` |
| What to do | **`ReportStatusService.get`**<br>1. Control (A01, AC-SEC-API-06-10): load the job with the tenant filter from the session (`TenantScopeService.scope_for`); a job of another tenant gives `NOT_FOUND` and nothing of it is shown.<br>2. Return status and progress; for `failed` only a generic message, no internal detail. |
| Depends on | ST-API06-006-BE-06 `ReportJobRepository`; Reuse `TenantScopeService.scope_for` (EPIC-SEC-01); this card writes the story's tests first |
| Test first | `TC-API06-007-C07` in `backend/tests/api/test_reports_api.py`; `TC-API06-007-J01` in `backend/libs/reports/services/test_report_services.py`; `TC-API06-007-P01` in `backend/tests/api/test_reports_api.py`; `TC-API06-007-S01` in `backend/tests/security/test_reports_tenant_boundary.py`; `TC-API06-007-S02` in `backend/tests/security/test_reports_tenant_boundary.py`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 slice E2, steps table |
| OWASP | A01 · AC-SEC-API-06-10 · A report id of another tenant gives NOT_FOUND on status and download |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S01 of AC-SEC-API-06-10 passes, and `@owasp A01 AC-SEC-API-06-10` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-007-BE-02 ReportStatusPolicy (policy, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/reports/policies/report_status_policy.py` (New) |
| Classes and methods | `ReportStatusPolicy`: `can_move` |
| What to do | 1. `ReportStatusPolicy.can_move(from, to)` holds the transition table: `queued` to `running`; `running` to `done`, `queued` (retry) or `failed`; `done` to `expired`; nothing leaves `failed` or `expired`.<br>2. Any other move returns false and the worker does not apply it. |
| Depends on | ST-API06-007-BE-01 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/reports/policies/test_report_status_policy.py` (no case id of its own; carries US-API06-007). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 slice E2 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-007-BE-03 ReportJobMessage (model, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/reports/models/report_job_message_model.py` (New) |
| Classes and methods | `ReportJobMessage`: `from_json`, `to_json` |
| What to do | **`ReportJobMessage.from_json`**<br>1. Control (A08, AC-SEC-API-06-15): the queue message is plain JSON with a schema (job id, tenant id); a message with any other field, code or object type is refused and the job is not run. |
| Depends on | Reuse JobQueuePort (EPIC-SEC-01); ST-API06-007-BE-01 (the story's tests are written first) |
| Test first | `TC-API06-007-S02` in `backend/tests/security/test_reports_tenant_boundary.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 slice E2, steps table |
| OWASP | A08 · AC-SEC-API-06-15 · A report job message in the queue is plain data with a schema and carries no code or object type |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S02 of AC-SEC-API-06-15 passes, and `@owasp A08 AC-SEC-API-06-15` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-007-BE-04 ReportDataPort (port, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/reports/ports/report_data_port.py` (New) |
| Classes and methods | `ReportDataPort`: `checks`, `refusals_by_reason`, `usage` |
| What to do | 1. Write the port `ReportDataPort` with `checks`, `refusals_by_reason` and `usage`, each taking tenant and period and returning rows without an image or template field.<br>2. The real reads come from EPIC-TEN-07 and EPIC-TEN-08 behind the port. |
| Depends on | ST-API06-007-BE-01 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/reports/ports/test_report_data_port.py` (no case id of its own; carries US-API06-007). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 slice E2 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-007-BE-05 EmptyReportDataService (service, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/reports/services/empty_report_data_service.py` (New) |
| Classes and methods | `EmptyReportDataService`: `checks`, `refusals_by_reason`, `usage` |
| What to do | 1. `EmptyReportDataService` implements the three reads and returns no rows (stand-in until EPIC-TEN-07 and EPIC-TEN-08 exist).<br>2. Unit tests use an in-memory data set instead. |
| Depends on | ST-API06-007-BE-01 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/reports/services/test_empty_report_data_service.py` (no case id of its own; carries US-API06-007). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 slice E2 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-007-BE-06 ReportStoragePort (port, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/reports/ports/report_storage_port.py` (New) |
| Classes and methods | `ReportStoragePort`: `put`, `signed_url`, `delete_older_than` |
| What to do | 1. Write the port `ReportStoragePort` with `put(tenant, job, bytes)`, `signed_url(tenant, job, seconds)` and `delete_older_than(days)`.<br>2. Files live at `tenant/<id>/exports/<job_id>.csv`; the object-storage client stays behind the port. |
| Depends on | ST-API06-007-BE-01 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/reports/ports/test_report_storage_port.py` (no case id of its own; carries US-API06-007). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 slice E2 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-007-BE-07 ReportBuilderService (service, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/reports/services/report_builder_service.py` (New) |
| Classes and methods | `ReportBuilderService`: `build`, `_rows_for` |
| What to do | **`ReportBuilderService.build`**<br>1. `_rows_for`: ask `ReportDataPort` for `checks`, `refusals_by_reason` or `usage` for the tenant and period (stand-in `EmptyReportDataService` until EPIC-TEN-07 and EPIC-TEN-08 exist).<br>2. Leave out test-key rows from usage and checks of the usage type (FR-033.2).<br>3. Add a line that says when the period is only partly covered by the retained data (AC-API-06-13). No image or template field exists in any row. |
| Depends on | ST-API06-007-BE-04 `ReportDataPort`; ST-API06-007-BE-01 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/reports/services/test_report_builder_service.py` (no case id of its own; carries US-API06-007). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 slice E2, steps table |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-007-BE-08 ExportReportTask (task, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/worker/tasks/export_report_task.py` (New) |
| Classes and methods | `ExportReportTask`: `run`, `_fail` |
| What to do | **`ExportReportTask.run`**<br>1. Read and validate the message with `ReportJobMessage.from_json`.<br>2. Mark `running` (`ReportStatusPolicy.can_move`).<br>3. Build the rows with `ReportBuilderService.build` for that tenant only; write the file with `CsvWriterService.write` and `ReportStoragePort.put` under `tenant/<id>/exports/`.<br>4. Mark `done` with `expires_at` 30 days ahead.<br>5. `_fail`: on an error retry up to twice (queue retry); then mark `failed` with a code and tell the requester that the report failed, with no internal detail (AC-API-06-12). |
| Depends on | ST-API06-007-BE-03 `ReportJobMessage`; ST-API06-007-BE-07 `ReportBuilderService`; ST-API06-008-BE-02 `CsvWriterService`; ST-API06-007-BE-06 `ReportStoragePort`; ST-API06-007-BE-02 `ReportStatusPolicy`; ST-API06-007-BE-01 (the story's tests are written first) |
| Test first | `TC-API06-007-J01` in `backend/libs/reports/services/test_report_services.py`; `TC-API06-007-P01` in `backend/tests/api/test_reports_api.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 slice E2, steps table |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: `expires_at` (30 days) from the shared helper; test at 23:00 local time; Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-007-BE-09 JobNamesService (service, extend)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/queues/services/job_names_service.py` (Extend) |
| Classes and methods | `JobNamesService` |
| What to do | 1. Add the job name `report_export` to `JobNamesService` (class built in EPIC-SEC-01) with its plain-data schema: job id and tenant id only.<br>2. The schema holds no code, object type, file or report content. |
| Depends on | Reuse `JobNamesService` as built in EPIC-SEC-01; ST-API06-007-BE-01 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/queues/services/test_job_names_service.py` (no case id of its own; carries US-API06-007). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 slice E2 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API06-007-BE-01 | AC-SEC-API-06-10 | TC-API06-007-C07, TC-API06-007-J01, TC-API06-007-P01, TC-API06-007-S01, TC-API06-007-S02 | `backend/libs/reports/services/report_status_service.py` | 6.6 slice E2 |
| ST-API06-007-BE-02 | - | supporting | `backend/libs/reports/policies/report_status_policy.py` | 6.6 slice E2 |
| ST-API06-007-BE-03 | AC-SEC-API-06-15 | TC-API06-007-S02 | `backend/libs/reports/models/report_job_message_model.py` | 6.6 slice E2 |
| ST-API06-007-BE-04 | - | supporting | `backend/libs/reports/ports/report_data_port.py` | 6.6 slice E2 |
| ST-API06-007-BE-05 | - | supporting | `backend/libs/reports/services/empty_report_data_service.py` | 6.6 slice E2 |
| ST-API06-007-BE-06 | - | supporting | `backend/libs/reports/ports/report_storage_port.py` | 6.6 slice E2 |
| ST-API06-007-BE-07 | - | supporting | `backend/libs/reports/services/report_builder_service.py` | 6.6 slice E2 |
| ST-API06-007-BE-08 | AC-API-06-12 | TC-API06-007-J01, TC-API06-007-P01 | `backend/apps/worker/tasks/export_report_task.py` | 6.6 slice E2 |
| ST-API06-007-BE-09 | - | supporting | `backend/libs/queues/services/job_names_service.py` | 6.6 slice E2 |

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
| 1 | Phase of reports: FRD says Phase 2; Annex D and HLD list the calls (LLD point 1) | {blue}Decide before slice E is planned: Phase 1 API only, or Phase 2. Until then slice E stays blue.{/blue} | Open: suggested answer applies |
| 2 | Report request fields, statuses, limits (LLD point 2) | {blue}`type` (checks, refusals_by_reason, usage), `from`, `to`, `format` (csv), optional `group_id`; maximum period and row count; statuses queued, running, done, failed, expired. Fix in the OpenAPI file.{/blue} | Open: suggested answer applies |
| 3 | Report content and retention (3 months of logs; usage retention not stated) (LLD point 11) | {blue}Reports limited to retained data and say so; link, not file, by e-mail.{/blue} | Open: suggested answer applies |
| 4 | Counting of checks and test-key traffic (LLD point 12) | {blue}Follow the answer to Q-014; leave test calls out of usage reports.{/blue} | Open: suggested answer applies |
| 5 | Object-storage client library (S3) (LLD point 18) | {blue}Add to the lock file and the dependency audit when slice E is built; the port keeps it out of the rest.{/blue} | Open: suggested answer applies |
| 6 | Plain value objects (`HealthStatus`, `ReportJobMessage`) in `libs/*/models/` (LLD point 23) | {blue}Allow them (no database import) or move to a `values/` folder; confirm with the structure checker.{/blue} | Open: suggested answer applies |
| 7 | Slice E is blue until the phase decision (LLD Appendix B 1). | {blue}Build slice E only after the decision; the FR-025 stories do not depend on it.{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
