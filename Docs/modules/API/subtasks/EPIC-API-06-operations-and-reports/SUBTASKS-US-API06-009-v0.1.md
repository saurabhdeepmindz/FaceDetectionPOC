# Sub-tasks US-API06-009 Schedule a report for named users (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As a Tenant Admin I want a report sent to named users on a schedule, so that managers get it without a weekly manual step.

| Item | Value |
|---|---|
| Story | US-API06-009 Schedule a report for named users |
| Epic | EPIC-API-06 Operations and reports |
| Story type | BE (back end; no screen) |
| Built from | LLD EPIC-API-06 v0.1 (slices E4), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | C-API06-09, C-API06-10 |
| Sub-tasks | 11 (ST-API06-009-BE-01 to ST-API06-009-BE-11) |
| Criteria | 3 (1 functional, 2 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API06-009-BE-06**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API06-009-01 | AC-API-06-15 | {blue}Given a Tenant Admin who sets a schedule for a report and names users of the tenant, when the time arrives, then the named users receive the report (a link, Appendix B 4); a change or removal of the schedule stops further sends. | `TC-API06-009-J01`, `TC-API06-009-P01` | ST-API06-009-BE-06 |
| SC-API06-009-02 | AC-SEC-API-06-16 (security) | {blue}Given a schedule that names an address outside the tenant's users, when it is saved, then it is refused; only named users of the same tenant may receive a report, and the e-mail carries a link, not the file. | `TC-API06-009-S01` | ST-API06-009-BE-06 |
| SC-API06-009-03 | AC-SEC-API-06-17 (security) | Given the e-mail service is slow or down, when a scheduled report is sent, then the call times out, is retried with growing wait, the failure is recorded and no internal detail is returned. | `TC-API06-009-S02` | ST-API06-009-BE-07 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API06-09 | `TC-API06-009-C09` | `backend/tests/api/test_reports_api.py` | ST-API06-009-BE-06 |
| C-API06-10 | `TC-API06-009-C10` | `backend/tests/api/test_reports_api.py` | ST-API06-009-BE-06 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-06 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| Reuse `AuditService.record` (EPIC-SEC-01) | ST-API06-009-BE-06 | build it in its own epic first, or use the stand-in below |
| Reuse `MailSenderPort` (EPIC-LGN-01, per DR-04) | ST-API06-009-BE-07 | build it in its own epic first, or use the stand-in below |
| Reuse `OutsideCallService.call` (EPIC-SEC-01) | ST-API06-009-BE-07 | build it in its own epic first, or use the stand-in below |
| ST-API06-006-BE-10 `ReportRequestService` | ST-API06-009-BE-10 | build that card first (LLD build order) |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Guards, route registry, validator, repeat protection, audit, log masking, queue schema, no-store header, outside-call client | EPIC-SEC-01 | fakes in `tests/api/support` |
| TBD-Future: EPIC-TEN-09 delivered; users of the tenant with e-mail | EPIC-TEN-09 | a fixed list in tests; in the build the schedule route refuses until the port is bound |
| E-mail service (INT-04), used only if scheduled delivery is confirmed | EPIC-LGN-01, EPIC-TEN-09 (`EmailSenderPort`) | recording fake |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API06-009-BE-06 | `TC-API06-009-C09`, `TC-API06-009-C10`, `TC-API06-009-J01`, `TC-API06-009-P01`, `TC-API06-009-S01`, `TC-API06-009-S02` (the full list of the story) | service `report_schedule_service.py` (ReportScheduleService) |
| 2 | ST-API06-009-BE-01 | supporting test (no case id) | model `report_schedule_model.py` (ReportScheduleModel, ReportScheduleRecipientModel) |
| 3 | ST-API06-009-BE-02 | supporting test (no case id) | repo `contract.py` (ReportScheduleRepository) |
| 4 | ST-API06-009-BE-03 | supporting test (no case id) | repo `database.py` (DatabaseReportScheduleRepository) |
| 5 | ST-API06-009-BE-04 | supporting test (no case id) | init `__init__.py` |
| 6 | ST-API06-009-BE-05 | supporting test (no case id) | port `tenant_users_port.py` (TenantUsersPort) |
| 7 | ST-API06-009-BE-07 | `TC-API06-009-S02` | service `report_mail_service.py` (ReportMailService) |
| 8 | ST-API06-009-BE-08 | supporting test (no case id) | schema `report_schedule_schema.py` (ReportScheduleSchema) |
| 9 | ST-API06-009-BE-09 | supporting test (no case id) | router `report_schedules_router.py` (ReportSchedulesRouter) |
| 10 | ST-API06-009-BE-10 | supporting test (no case id) | task `scheduled_report_task.py` (ScheduledReportTask) |
| 11 | ST-API06-009-BE-11 | supporting test (no case id) | migration `<revision>_report_schedules.py` (ReportSchedulesMigration) |

## 5. The sub-tasks

### ST-API06-009-BE-01 ReportScheduleModel (model, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/reports/models/report_schedule_model.py` (New) |
| Classes and methods | `ReportScheduleModel`; `ReportScheduleRecipientModel` |
| What to do | 1. `ReportScheduleModel` for {blue}table `report_schedules`: `tenant_id`, `type`, `group_id`, `format`, `cadence`, `next_run_at`, `created_by`, `active`{/blue}.<br>2. `ReportScheduleRecipientModel` for {blue}table `report_schedule_recipients`: `schedule_id`, `user_id`{/blue}.<br>3. Both carry the tenant and are covered by row-level security. |
| Depends on | ST-API06-009-BE-06 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/reports/models/test_report_schedule_model.py` (no case id of its own; carries US-API06-009). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 slice E4 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-009-BE-02 ReportScheduleRepository (repo, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/reports/repositories/report_schedule/contract.py` (New) |
| Classes and methods | `ReportScheduleRepository`: `add`, `delete`, `list_due` |
| What to do | 1. Write the contract `ReportScheduleRepository` with `add`, `delete` and `list_due(now)`.<br>2. Interface only: no database import. |
| Depends on | ST-API06-009-BE-01 (model); ST-API06-009-BE-06 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/reports/repositories/report_schedule/test_contract.py` (no case id of its own; carries US-API06-009). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 slice E4 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-009-BE-03 DatabaseReportScheduleRepository (repo, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/reports/repositories/report_schedule/database.py` (New) |
| Classes and methods | `DatabaseReportScheduleRepository`: `add`, `delete`, `list_due` |
| What to do | 1. Implement `DatabaseReportScheduleRepository.add`, `.delete` and `.list_due` against the two schedule tables.<br>2. The tenant filter comes from the credential; `list_due` reads active schedules whose `next_run_at` has passed. |
| Depends on | ST-API06-009-BE-02 (same repository folder); ST-API06-009-BE-01 (model); ST-API06-009-BE-06 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/reports/repositories/report_schedule/test_database.py` (no case id of its own; carries US-API06-009). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 slice E4 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-009-BE-04 __init__.py (init, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/reports/repositories/report_schedule/__init__.py` (New) |
| Classes and methods | exports the contract and the database version |
| What to do | 1. Export the contract and the database version from `repositories/report_schedule/__init__.py`. |
| Depends on | ST-API06-009-BE-02 (same repository folder); ST-API06-009-BE-03 (same repository folder); ST-API06-009-BE-01 (model); ST-API06-009-BE-06 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/reports/repositories/report_schedule/test___init__.py` (no case id of its own; carries US-API06-009). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 slice E4 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-009-BE-05 TenantUsersPort (port, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/reports/ports/tenant_users_port.py` (New) |
| Classes and methods | `TenantUsersPort`: `emails_of` |
| What to do | 1. Write the port `TenantUsersPort` with `emails_of(tenant)` returning the users of that tenant with their role and e-mail.<br>2. The real list comes from EPIC-TEN-09; until then the port is bound to a fixed list in tests and the schedule route refuses. |
| Depends on | ST-API06-009-BE-06 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/reports/ports/test_tenant_users_port.py` (no case id of its own; carries US-API06-009). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 slice E4 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-009-BE-06 ReportScheduleService (service, new)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/reports/services/report_schedule_service.py` (New) |
| Classes and methods | `ReportScheduleService`: `create`, `delete`, `validate_recipients` |
| What to do | **`ReportScheduleService.create`**<br>1. Same role guard as slice E1 (`RolePermissionPolicy.allows`, `reports.manage`).<br>2. `validate_recipients`: {blue}Control (A02, A01, AC-SEC-API-06-16): every recipient must be a user of the caller's tenant (`TenantUsersPort.emails_of`) and, to match the download rule, a Tenant Admin (Appendix B 10); an outside address is refused with 400 naming the field.{/blue}<br>3. In one transaction save the schedule and recipients and `AuditService.record`. {blue}Cadence is daily, weekly or monthly at 07:00 IST (suggested; Appendix B 4 gives none).{/blue}<br>**`ReportScheduleService.delete`**<br>1. Load with the tenant filter (`NOT_FOUND` for another tenant's schedule); delete or set inactive; write the audit entry. Further sends stop at once (AC-API-06-15). |
| Depends on | ST-API06-009-BE-05 `TenantUsersPort`; ST-API06-009-BE-02 `ReportScheduleRepository`; Reuse `AuditService.record` (EPIC-SEC-01); this card writes the story's tests first |
| Test first | `TC-API06-009-C09` in `backend/tests/api/test_reports_api.py`; `TC-API06-009-C10` in `backend/tests/api/test_reports_api.py`; `TC-API06-009-J01` in `backend/libs/reports/services/test_report_schedule_service.py`; `TC-API06-009-P01` in `backend/tests/api/test_reports_api.py`; `TC-API06-009-S01` in `backend/tests/security/test_reports_tenant_boundary.py`; `TC-API06-009-S02` in `backend/tests/security/test_reports_tenant_boundary.py`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 slice E4, steps table |
| OWASP | A01 · AC-SEC-API-06-16 · {blue}A schedule may name only users of the same tenant; an outside address is refused{/blue} |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: make the audit write fail; neither schedule nor recipients are left; Date rule: cadence at 07:00 IST (suggested) from the shared helper; test at 23:00 local time; Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S01 of AC-SEC-API-06-16 passes, and `@owasp A01 AC-SEC-API-06-16` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-009-BE-07 ReportMailService (service, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/reports/services/report_mail_service.py` (New) |
| Classes and methods | `ReportMailService`: `send_link` |
| What to do | **`ReportMailService.send_link`**<br>1. Control (A10, AC-SEC-API-06-17): build the mail with a {blue}link to the console report page (the recipient must sign in; the signed storage link is never mailed){/blue} and send through `EmailSenderPort.send` (the shared adapter over `OutsideCallService`: timeout, growing retry, breaker).<br>2. On failure record the failure with the schedule and request id; return no internal detail.<br>Per DR-04 the sender is the one `MailSenderPort` of EPIC-LGN-01 (the LLD calls it `EmailSenderPort`); align the method name with that owner. |
| Depends on | Reuse `MailSenderPort` (EPIC-LGN-01, per DR-04); Reuse `OutsideCallService.call` (EPIC-SEC-01); ST-API06-009-BE-06 (the story's tests are written first) |
| Test first | `TC-API06-009-S02` in `backend/tests/security/test_reports_tenant_boundary.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 slice E4, steps table |
| OWASP | A10 · AC-SEC-API-06-17 · A scheduled-report mail times out, retries with growing wait, records the failure and returns no internal detail |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S02 of AC-SEC-API-06-17 passes, and `@owasp A10 AC-SEC-API-06-17` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the register rule DR-04 is applied; class under 250 lines, method under 30 |

### ST-API06-009-BE-08 ReportScheduleSchema (schema, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/reports/report_schedule_schema.py` (New) |
| Classes and methods | `ReportScheduleSchema`: `check_recipients` |
| What to do | 1. `ReportScheduleSchema.check_recipients`: `type`, `format` and `cadence` (daily, weekly, monthly) from fixed lists; recipients as a list of user ids of limited length; any other name or hostile string gives 400 naming the field. |
| Depends on | ST-API06-009-BE-06 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/admin_api/schemas/reports/test_report_schedule_schema.py` (no case id of its own; carries US-API06-009). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 slice E4 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-009-BE-09 ReportSchedulesRouter (router, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/monitoring/report_schedules_router.py` (New) |
| Classes and methods | `ReportSchedulesRouter`: `create_schedule`, `delete_schedule` |
| What to do | 1. `ReportSchedulesRouter.create_schedule` (POST `/admin/v1/reports/schedules`) and `delete_schedule` (DELETE `/admin/v1/reports/schedules/{id}`); paths are suggested.<br>2. Each handler is thin: Tenant Admin session guard, schema, one service call.<br>3. The schedule id in the path is checked by the shared id pipe. |
| Depends on | ST-API06-009-BE-06 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/admin_api/routers/monitoring/test_report_schedules_router.py` (no case id of its own; carries US-API06-009). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 slice E4 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: schedule id in `DELETE /admin/v1/reports/schedules/{id}`: format a UUID; the shared id pipe refuses a bad one; the route is added to the hostile-input sweep and the company-scope manifest; Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-009-BE-10 ScheduledReportTask (task, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/scheduler/tasks/scheduled_report_task.py` (New) |
| Classes and methods | `ScheduledReportTask`: `run` |
| What to do | **`ScheduledReportTask.run`**<br>1. Every 15 minutes list due schedules (`list_due`).<br>2. For each, call `ReportRequestService.request` (the same path as a manual request, with a stored requester) and set `next_run_at`.<br>3. When the job is `done`, `ReportMailService.send_link` for each recipient. |
| Depends on | ST-API06-009-BE-02 `ReportScheduleRepository`; ST-API06-006-BE-10 `ReportRequestService`; ST-API06-009-BE-07 `ReportMailService`; ST-API06-009-BE-06 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/scheduler/tasks/test_scheduled_report_task.py` (no case id of its own; carries US-API06-009). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 slice E4, steps table |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: `next_run_at` from the shared helper; test at 23:00 local time; Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-009-BE-11 ReportSchedulesMigration (migration, new)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/migrations/versions/0021_report_jobs_and_schedules.py` (Extend (file created by ST-API06-006-BE-16; this card adds the schedule tables to it)); LLD says `backend/migrations/versions/<revision>_report_schedules.py` |
| Classes and methods | `ReportSchedulesMigration`: `upgrade`, `downgrade` |
| What to do | 1. Add the schedule tables to the one migration `0021_report_jobs_and_schedules.py` (DR-11): `report_schedules` and `report_schedule_recipients`, their tenant columns and row-level security.<br>2. `downgrade` drops them before `report_jobs`.<br>3. LLD names a second file `_report_schedules.py`; the register gives one migration. |
| Depends on | ST-API06-009-BE-06 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/migrations/versions/test_<revision>_report_schedules.py` (no case id of its own; carries US-API06-009). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 slice E4 |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the register rule DR-11 is applied; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API06-009-BE-01 | - | supporting | `backend/libs/reports/models/report_schedule_model.py` | 6.8 slice E4 |
| ST-API06-009-BE-02 | - | supporting | `backend/libs/reports/repositories/report_schedule/contract.py` | 6.8 slice E4 |
| ST-API06-009-BE-03 | - | supporting | `backend/libs/reports/repositories/report_schedule/database.py` | 6.8 slice E4 |
| ST-API06-009-BE-04 | - | supporting | `backend/libs/reports/repositories/report_schedule/__init__.py` | 6.8 slice E4 |
| ST-API06-009-BE-05 | - | supporting | `backend/libs/reports/ports/tenant_users_port.py` | 6.8 slice E4 |
| ST-API06-009-BE-06 | AC-API-06-15, AC-SEC-API-06-16 | TC-API06-009-C09, TC-API06-009-C10, TC-API06-009-J01, TC-API06-009-P01, TC-API06-009-S01, TC-API06-009-S02 | `backend/libs/reports/services/report_schedule_service.py` | 6.8 slice E4 |
| ST-API06-009-BE-07 | AC-SEC-API-06-17 | TC-API06-009-S02 | `backend/libs/reports/services/report_mail_service.py` | 6.8 slice E4 |
| ST-API06-009-BE-08 | - | supporting | `backend/apps/admin_api/schemas/reports/report_schedule_schema.py` | 6.8 slice E4 |
| ST-API06-009-BE-09 | - | supporting | `backend/apps/admin_api/routers/monitoring/report_schedules_router.py` | 6.8 slice E4 |
| ST-API06-009-BE-10 | - | supporting | `backend/apps/scheduler/tasks/scheduled_report_task.py` | 6.8 slice E4 |
| ST-API06-009-BE-11 | - | supporting | `backend/migrations/versions/<revision>_report_schedules.py` | 6.8 slice E4 |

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
| 1 | ST-API06-009-BE-07: the register DR-04 differs from the LLD. LLD says: `EmailSenderPort`. | Follow the register: one `MailSenderPort`, owned by EPIC-LGN-01. | Decided (DR-04) |
| 2 | ST-API06-009-BE-11: the register DR-11 differs from the LLD. LLD says: `<revision>_report_schedules.py`, a second file. | Follow the register: migration 0021 `report_jobs_and_schedules` is one file; the schedule tables join it. | Decided (DR-11) |
| 3 | Phase of reports: FRD says Phase 2; Annex D and HLD list the calls (LLD point 1) | {blue}Decide before slice E is planned: Phase 1 API only, or Phase 2. Until then slice E stays blue.{/blue} | Open: suggested answer applies |
| 4 | Scheduled delivery with ABC (LLD point 4) | {blue}Ask ABC; if kept: schedule calls, tenant-admin recipients, mail with a link, cadence daily, weekly or monthly.{/blue} | Open: suggested answer applies |
| 5 | Viewer and Platform Support on reports (LLD point 10) | {blue}Tenant Admin only; confirm with the console epics.{/blue} | Open: suggested answer applies |
| 6 | Download: redirect or stream, and the mailed link (LLD point 17) | {blue}307 redirect to a 5-minute signed link; the mailed link goes to a console page that needs sign-in.{/blue} | Open: suggested answer applies |
| 7 | Slice E is blue until the phase decision (LLD Appendix B 1). | {blue}Build slice E only after the decision; the FR-025 stories do not depend on it.{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
