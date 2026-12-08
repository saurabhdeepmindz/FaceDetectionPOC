# Sub-tasks US-PLT02-008 Tenant administrator is warned when 80% of the monthly allowance is used (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT02-008. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT02-008 - Tenant administrator is warned when 80% of the monthly allowance is used (BE) |
| Epic | EPIC-PLT-02 Tenant limits and features |
| Built from | LLD `LLD-EPIC-PLT-02-limits-and-features-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 12: 008-BE-01 to 008-BE-12 |
| Acceptance criteria | 3 (1 security) |
| Contracts used | none |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT02-008-<letter><nn>`. J: unit test beside the code (pytest); P: pytest API or chain test in `backend/tests/api`; S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Unit test (J) | API test (P) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT02-008-01 | AC-PLT-06-12 | Given a tenant that has used 80% of its monthly allowance, when the check runs, then the tenant administrator is warned, and the tenant appears in the Close to their allowance list of the Platform Overview. | TC-PLT02-008-J01 | TC-PLT02-008-P01 | ST-PLT02-008-BE-01, ST-PLT02-008-BE-02, ST-PLT02-008-BE-03, ST-PLT02-008-BE-04, ST-PLT02-008-BE-06, ST-PLT02-008-BE-11; tests in ST-PLT02-008-BE-12 |
| AC-US-PLT02-008-02 | AC-PLT-06-13 | {blue}Given the 80% warning, when the month changes, then the warning can be raised again in the new month, once per month per tenant. How the tenant administrator is warned (message in the console, e-mail, or both) is not stated.{/blue} | TC-PLT02-008-J02 | TC-PLT02-008-P02 | ST-PLT02-008-BE-03, ST-PLT02-008-BE-08, ST-PLT02-008-BE-09, ST-PLT02-008-BE-10; tests in ST-PLT02-008-BE-12 |
| AC-US-PLT02-008-03 | AC-SEC-PLT-06-10 | {blue}Given the warning to the tenant administrator, when it is created or sent, then it shows only that tenant's figures and goes only to that tenant's administrators.{/blue} | TC-PLT02-008-S01 (security suite) | - | ST-PLT02-008-BE-02, ST-PLT02-008-BE-07; tests in ST-PLT02-008-BE-12 |

## 3. What must exist first

Foundation and stand-ins from LLD section 6.0 that this story's tests depend on. This epic reserves no foundation sub-task (no `ST-PLT02-000-..` ids); each item is built by the owner shown or replaced by the stand-in.

| Foundation item | Owner | Stand-in until it exists |
|---|---|---|
| Standard failure body and exception handler; UnitOfWork; AuditService | EPIC-SEC-01 | In-memory fakes in `tests/` only |

## 4. Work order (test first)

The test-pack card goes first; every other card starts by turning its own cases from that card into real tests, then writes the code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-PLT02-008-BE-12 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT02-008-BE-10 | TC-PLT02-008-J02, TC-PLT02-008-P02 | upgrade.create allowance_warnings |
| 3 | ST-PLT02-008-BE-09 | TC-PLT02-008-J02, TC-PLT02-008-P02 | AllowanceWarningModel |
| 4 | ST-PLT02-008-BE-03 | TC-PLT02-008-J01, TC-PLT02-008-P01, TC-PLT02-008-J02, TC-PLT02-008-P02 | AllowanceWarningPolicy.is_near, AllowanceWarningPolicy.should_warn |
| 5 | ST-PLT02-008-BE-04 | TC-PLT02-008-J01, TC-PLT02-008-P01 | WarningNotifierPort.notify |
| 6 | ST-PLT02-008-BE-05 | unit test beside the code | TenantAdminContactPort.admin_contacts |
| 7 | ST-PLT02-008-BE-08 | TC-PLT02-008-J02, TC-PLT02-008-P02 | AllowanceWarningRepository.insert_once, AllowanceWarningRepository.exists_for_month |
| 8 | ST-PLT02-008-BE-02 | TC-PLT02-008-J01, TC-PLT02-008-P01, TC-PLT02-008-S01 | AllowanceWarningService.evaluate_all, AllowanceWarningService.warn_tenant, AllowanceWarningService.notify_tenant_admins |
| 9 | ST-PLT02-008-BE-06 | TC-PLT02-008-J01, TC-PLT02-008-P01 | ConsoleFlagNotifier.notify |
| 10 | ST-PLT02-008-BE-07 | TC-PLT02-008-S01 | TenantAdminContactAdapter.admin_contacts |
| 11 | ST-PLT02-008-BE-11 | TC-PLT02-008-J01, TC-PLT02-008-P01 | main.register_jobs |
| 12 | ST-PLT02-008-BE-01 | TC-PLT02-008-J01, TC-PLT02-008-P01 | allowance_warning_task.run |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT02-008-BE-01 allowance_warning_task: run

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/scheduler/tasks/allowance_warning_task.py` - New (name from structure 2.3; the epic said allowance_alert_task.py) [not on disk yet] |
| Classes and methods | allowance_warning_task: run |
| What to do | 1. Create `backend/apps/scheduler/tasks/allowance_warning_task.py` with allowance_warning_task.run. The job only loops and calls the service; the rule sits in the policy. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-008-J01, TC-PLT02-008-P01. Closing card: ST-PLT02-008-BE-12. Own unit test beside the code: `backend/apps/scheduler/tasks/test_allowance_warning_task.py` (no TC id of its own; it carries story US-PLT02-008 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: the job runs once a day; a second run in the same month does nothing (`test_warns_once_per_month`). Others: not applicable. |

### ST-PLT02-008-BE-02 AllowanceWarningService: evaluate_all, warn_tenant, notify_tenant_admins

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/tenants/services/allowance_warning_service.py` - New [not on disk yet] |
| Classes and methods | AllowanceWarningService: evaluate_all, warn_tenant, notify_tenant_admins |
| What to do | 1. Create `backend/libs/tenants/services/allowance_warning_service.py` with AllowanceWarningService.evaluate_all, AllowanceWarningService.warn_tenant, AllowanceWarningService.notify_tenant_admins. Keep the class under 250 lines and each method under 30; call the repositories, ports and platform classes named in the steps below.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S4, steps of AllowanceWarningService.evaluate_all, step 1: Once a day read each active tenant's limits and its used count of this month.<br>- LLD S4, steps of AllowanceWarningService.evaluate_all, step 2: Apply the 80% rule; a tenant without an allowance is skipped.<br>- LLD S4, steps of AllowanceWarningService.evaluate_all, step 3: Insert the month's flag once; if it already exists nothing more happens (one warning per month).<br>- LLD S4, steps of AllowanceWarningService.evaluate_all, step 4: Notify only the administrators of this tenant, with this tenant's figures only (control step for AC-SEC-PLT-06-10).<br>- LLD S4, steps of AllowanceWarningService.evaluate_all, step 5: Write the audit entry; when the month changes the new month has no flag, so a new warning can come. |
| Depends on | ST-PLT01-002-BE-05 (TenantLimitsRepository, EPIC-PLT-01); ST-PLT02-006-BE-03 (Reuse UsageCounterService (EPIC-PLT-03)); ST-PLT02-008-BE-03 (AllowanceWarningPolicy); ST-PLT02-008-BE-08 (AllowanceWarningRepository); ST-PLT02-008-BE-05 (TenantAdminContactPort); ST-PLT02-008-BE-04 (WarningNotifierPort); ST-PLT02-004-BE-04 (Reuse AuditService (EPIC-SEC-01)) |
| Test first | Write first, in the closing card's file: TC-PLT02-008-J01, TC-PLT02-008-P01, TC-PLT02-008-S01. Closing card: ST-PLT02-008-BE-12. Own unit test beside the code: `backend/libs/tenants/services/test_allowance_warning_service.py` (no TC id of its own; it carries story US-PLT02-008 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: AllowanceWarningService.evaluate_all (US-PLT02-008)'. When pass 2 exists this row gains the file path. |
| OWASP | A01 · AC-SEC-PLT-06-10 · A warning goes only to that tenant's administrators and shows only that tenant's figures |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT02-008-S01` of `AC-SEC-PLT-06-10` passes, and `@owasp A01 AC-SEC-PLT-06-10` is in the class block of the pseudo-code. |
| Prevention checks | Date rule: the month key of the flag uses the shared day helper; tests `test_warns_once_per_month` and `test_resets_next_month` with the clock at 23:00 local time on the last day of the month. Others: not applicable. |

### ST-PLT02-008-BE-03 AllowanceWarningPolicy: is_near, should_warn

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/tenants/policies/allowance_warning_policy.py` - New (named in structure) [not on disk yet] |
| Classes and methods | AllowanceWarningPolicy: is_near, should_warn (80% rule in one place; PLT-03 and TEN-01 reuse is_near) |
| What to do | 1. Create `backend/libs/tenants/policies/allowance_warning_policy.py` with AllowanceWarningPolicy.is_near, AllowanceWarningPolicy.should_warn. The rule lives here as data or one small function, in one place.<br>2. LLD note: 80% rule in one place; PLT-03 and TEN-01 reuse is_near.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S4, steps of AllowanceWarningService.evaluate_all, step 2: Apply the 80% rule; a tenant without an allowance is skipped. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-008-J01, TC-PLT02-008-P01, TC-PLT02-008-J02, TC-PLT02-008-P02. Closing card: ST-PLT02-008-BE-12. Own unit test beside the code: `backend/libs/tenants/policies/test_allowance_warning_policy.py` (no TC id of its own; it carries story US-PLT02-008 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: AllowanceWarningService.evaluate_all (US-PLT02-008)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: the 80% rule compares figures of one calendar month only; the month comes from the shared day helper (test with the clock at 23:00 local time). Others: not applicable. |

### ST-PLT02-008-BE-04 WarningNotifierPort: notify

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/ports/warning_notifier_port.py` - New [not on disk yet] |
| Classes and methods | WarningNotifierPort: notify |
| What to do | 1. Create `backend/libs/tenants/ports/warning_notifier_port.py` with WarningNotifierPort.notify as a Protocol. The library calls the port; the adapter in the app wires the other library (layer rule B3).<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S4, steps of AllowanceWarningService.evaluate_all, step 4: Notify only the administrators of this tenant, with this tenant's figures only (control step for AC-SEC-PLT-06-10). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-008-J01, TC-PLT02-008-P01. Closing card: ST-PLT02-008-BE-12. Own unit test beside the code: `backend/libs/tenants/ports/test_warning_notifier_port.py` (no TC id of its own; it carries story US-PLT02-008 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: AllowanceWarningService.evaluate_all (US-PLT02-008)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-008-BE-05 TenantAdminContactPort: admin_contacts

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/ports/tenant_admin_contact_port.py` - New [not on disk yet] |
| Classes and methods | TenantAdminContactPort: admin_contacts (tenants and accounts are peers, so a port) |
| What to do | 1. Create `backend/libs/tenants/ports/tenant_admin_contact_port.py` with TenantAdminContactPort.admin_contacts as a Protocol. The library calls the port; the adapter in the app wires the other library (layer rule B3).<br>2. LLD note: tenants and accounts are peers, so a port.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S4, steps of AllowanceWarningService.evaluate_all, step 4: Notify only the administrators of this tenant, with this tenant's figures only (control step for AC-SEC-PLT-06-10). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: no TC id of its own (supporting card). Closing card: ST-PLT02-008-BE-12. Own unit test beside the code: `backend/libs/tenants/ports/test_tenant_admin_contact_port.py` (no TC id of its own; it carries story US-PLT02-008 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: AllowanceWarningService.evaluate_all (US-PLT02-008)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-008-BE-06 ConsoleFlagNotifier: notify

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/tenants/services/console_flag_notifier_service.py` - New (stand-in for the e-mail channel) [not on disk yet] |
| Classes and methods | ConsoleFlagNotifier: notify (flag only; the dashboard shows it) |
| What to do | 1. Create `backend/libs/tenants/services/console_flag_notifier_service.py` with ConsoleFlagNotifier.notify. Keep the class under 250 lines and each method under 30; call the repositories, ports and platform classes named in the steps below.<br>2. LLD note: flag only; the dashboard shows it. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-008-J01, TC-PLT02-008-P01. Closing card: ST-PLT02-008-BE-12. Own unit test beside the code: `backend/libs/tenants/services/test_console_flag_notifier_service.py` (no TC id of its own; it carries story US-PLT02-008 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-008-BE-07 TenantAdminContactAdapter: admin_contacts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/scheduler/utils/tenant_admin_contact_util.py` - New [not on disk yet] |
| Classes and methods | TenantAdminContactAdapter: admin_contacts (reads libs/accounts; only that tenant's administrators) |
| What to do | 1. Create `backend/apps/scheduler/utils/tenant_admin_contact_util.py` with TenantAdminContactAdapter.admin_contacts. The app wires the library port to the other library here (the app may import several libs).<br>2. LLD note: reads libs/accounts; only that tenant's administrators. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-008-S01. Closing card: ST-PLT02-008-BE-12. Own unit test beside the code: `backend/apps/scheduler/utils/test_tenant_admin_contact_util.py` (no TC id of its own; it carries story US-PLT02-008 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| OWASP | A02 · AC-SEC-PLT-06-10 · Contact addresses of tenant administrators are used only for that tenant's warning and never written to a log or another tenant's reply |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT02-008-S01` of `AC-SEC-PLT-06-10` passes, and `@owasp A02 AC-SEC-PLT-06-10` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-008-BE-08 AllowanceWarningRepository: insert_once, exists_for_month

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/tenants/repositories/allowance_warning/` - New [not on disk yet] |
| Classes and methods | AllowanceWarningRepository: insert_once, exists_for_month (contract.py, database.py, __init__.py) |
| What to do | 1. Create the repository folder `backend/libs/tenants/repositories/allowance_warning/` (contract.py, database.py, __init__.py) with AllowanceWarningRepository.insert_once, AllowanceWarningRepository.exists_for_month. Bound parameters only; no string-built query.<br>2. LLD note: contract.py, database.py, __init__.py.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S4, steps of AllowanceWarningService.evaluate_all, step 3: Insert the month's flag once; if it already exists nothing more happens (one warning per month). |
| Depends on | ST-PLT02-008-BE-09 (allowance_warning_model.py) |
| Test first | Write first, in the closing card's file: TC-PLT02-008-J02, TC-PLT02-008-P02. Closing card: ST-PLT02-008-BE-12. Own unit test beside the code: `backend/libs/tenants/repositories/allowance_warning/test_repository.py` (no TC id of its own; it carries story US-PLT02-008 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4, table 'Steps: AllowanceWarningService.evaluate_all (US-PLT02-008)' (steps that call this class). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: `insert_once` and `exists_for_month` take the month from the shared day helper; unique on (tenant, month) closes a double run. Others: not applicable. |

### ST-PLT02-008-BE-09 AllowanceWarningModel

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/models/allowance_warning_model.py` - New [not on disk yet] |
| Classes and methods | AllowanceWarningModel (unique (tenant_id, month)) |
| What to do | 1. Create `backend/libs/tenants/models/allowance_warning_model.py` with AllowanceWarningModel: the table columns as the data section of the LLD lists them.<br>2. LLD note: unique (tenant_id, month). |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-008-J02, TC-PLT02-008-P02. Closing card: ST-PLT02-008-BE-12. Own unit test beside the code: `backend/libs/tenants/models/test_allowance_warning_model.py` (no TC id of its own; it carries story US-PLT02-008 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-008-BE-10 0007_limits_extras.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/migrations/versions/0007_limits_extras.py` - Extend (same file as ST-PLT02-003-BE-08, per DR-11) (per DR-11; LLD says a second file `backend/migrations/versions/{rev}_plt02_allowance_warnings.py`) [made by an earlier sub-task; not on disk yet] |
| Classes and methods | upgrade: create allowance_warnings |
| What to do | 1. Extend the Alembic file `backend/migrations/versions/0007_limits_extras.py`: upgrade: create allowance_warnings. Additive only; write the downgrade; run it against an empty and a filled database.<br>2. Per DR-11: The register has one migration for this epic (0007), so `allowance_warnings` is added to the file that ST-PLT02-003-BE-08 creates, not to a second revision. Decided 5 Dec 2026: the file is `0007_limits_extras.py` and holds only PLT-02's own extras; `tenant_limits` and `tenant_features` are created in 0006 (EPIC-PLT-01). |
| Depends on | ST-PLT02-003-BE-08 (creates the same file) |
| Test first | Write first, in the closing card's file: TC-PLT02-008-J02, TC-PLT02-008-P02. Closing card: ST-PLT02-008-BE-12. No unit test of its own (declarations only); covered by the cases above. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | upgrade and downgrade both run on an empty and on a filled database, and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: the downgrade runs on a filled database. Others (branch table, date rule, path identifier, credential, late call): not applicable. |

### ST-PLT02-008-BE-11 main: register_jobs

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/scheduler/main.py` - Extend (skeleton) [exists on disk] |
| Classes and methods | main: register_jobs (J3 daily) |
| What to do | 1. Extend `backend/apps/scheduler/main.py` with main.register_jobs.<br>2. LLD note: J3 daily. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-008-J01, TC-PLT02-008-P01. Closing card: ST-PLT02-008-BE-12. Own unit test beside the code: `backend/apps/scheduler/test_main.py` (no TC id of its own; it carries story US-PLT02-008 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-008-BE-12 test_allowance_warning_task.py

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/apps/scheduler/tasks/test_allowance_warning_task.py` - New [not on disk yet] |
| Classes and methods | test_warns_once_per_month, test_resets_next_month, test_only_that_tenants_admins, test_lowered_allowance_warns_next_run |
| What to do | 1. Create `backend/apps/scheduler/tasks/test_allowance_warning_task.py` with the tests: test_warns_once_per_month, test_resets_next_month, test_only_that_tenants_admins, test_lowered_allowance_warns_next_run. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds test_warns_once_per_month, test_resets_next_month, test_only_that_tenants_admins, test_lowered_allowance_warns_next_run. Test cases of the story: TC-PLT02-008-S01, TC-PLT02-008-J01, TC-PLT02-008-P01, TC-PLT02-008-J02, TC-PLT02-008-P02. Each is written first as a placeholder from the Given / When / Then of section 2; the S cases run in the security suite and save under `test-results/security/`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT02-008-BE-01 | AC-US-PLT02-008-01 | TC-PLT02-008-J01, TC-PLT02-008-P01 | `backend/apps/scheduler/tasks/allowance_warning_task.py` | LLD S4 |
| ST-PLT02-008-BE-02 | AC-US-PLT02-008-01, AC-US-PLT02-008-03 | TC-PLT02-008-J01, TC-PLT02-008-P01, TC-PLT02-008-S01 | `backend/libs/tenants/services/allowance_warning_service.py` | LLD S4 |
| ST-PLT02-008-BE-03 | AC-US-PLT02-008-01, AC-US-PLT02-008-02 | TC-PLT02-008-J01, TC-PLT02-008-P01, TC-PLT02-008-J02, TC-PLT02-008-P02 | `backend/libs/tenants/policies/allowance_warning_policy.py` | LLD S4 |
| ST-PLT02-008-BE-04 | AC-US-PLT02-008-01 | TC-PLT02-008-J01, TC-PLT02-008-P01 | `backend/libs/tenants/ports/warning_notifier_port.py` | LLD S4 |
| ST-PLT02-008-BE-05 | - | - | `backend/libs/tenants/ports/tenant_admin_contact_port.py` | LLD S4 |
| ST-PLT02-008-BE-06 | AC-US-PLT02-008-01 | TC-PLT02-008-J01, TC-PLT02-008-P01 | `backend/libs/tenants/services/console_flag_notifier_service.py` | LLD S4 |
| ST-PLT02-008-BE-07 | AC-US-PLT02-008-03 | TC-PLT02-008-S01 | `backend/apps/scheduler/utils/tenant_admin_contact_util.py` | LLD S4 |
| ST-PLT02-008-BE-08 | AC-US-PLT02-008-02 | TC-PLT02-008-J02, TC-PLT02-008-P02 | `backend/libs/tenants/repositories/allowance_warning/` | LLD S4 |
| ST-PLT02-008-BE-09 | AC-US-PLT02-008-02 | TC-PLT02-008-J02, TC-PLT02-008-P02 | `backend/libs/tenants/models/allowance_warning_model.py` | LLD S4 |
| ST-PLT02-008-BE-10 | AC-US-PLT02-008-02 | TC-PLT02-008-J02, TC-PLT02-008-P02 | `backend/migrations/versions/0007_limits_extras.py` | LLD S4 |
| ST-PLT02-008-BE-11 | AC-US-PLT02-008-01 | TC-PLT02-008-J01, TC-PLT02-008-P01 | `backend/apps/scheduler/main.py` | LLD S4 |
| ST-PLT02-008-BE-12 | - | - | `backend/apps/scheduler/tasks/test_allowance_warning_task.py` | LLD S4 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists the card names the file. Until then the card's steps are the plan.
- Test first: write the cases of the card's Test first row before the code. The test-pack card closes the story's tests.
- Update the LLD with the code; `@status` moves pseudo -> elaborated -> built, and a class with an OWASP row is not marked built before its security test passes and `@owasp` is in the class block.
- Reuse the platform classes named on the cards (`Reuse <class> (EPIC-...)`); never build a copy (DR-01).
- Files stay under 250 lines a class and 30 lines a method. No secrets, passwords, links or e-mail addresses in logs.
- Wording: secure coding baseline; the OWASP codes are an internal tag, not a compliance claim.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | TBD-PLT02-05: How the tenant administrator is warned | {blue}Console flag by default; e-mail adapter behind `WarningNotifierPort`{/blue} |  |
| 2 | ST-PLT02-008-BE-10: register DR-11 differs from the LLD. LLD says a second file `backend/migrations/versions/{rev}_plt02_allowance_warnings.py` | The register wins: The register has one migration for this epic (0007), so `allowance_warnings` is added to the file that ST-PLT02-003-BE-08 creates, not to a second revision. |  |
| 3 | The warning channel (console flag, e-mail or both) is open; DR-04 gives the one MailSenderPort to EPIC-LGN-01. | {blue}Console flag now; e-mail adapter later through MailSenderPort.{/blue} |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
