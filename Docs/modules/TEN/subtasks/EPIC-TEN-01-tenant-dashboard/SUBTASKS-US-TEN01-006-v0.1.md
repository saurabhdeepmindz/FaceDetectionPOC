# Sub-tasks US-TEN01-006 Check log is rolled up every minute and feeds the dashboard

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN01-006** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN01-006 - Check log is rolled up every minute and feeds the dashboard (INT) |
| Epic | EPIC-TEN-01 Tenant dashboard (screen TEN-03) |
| Built from | LLD EPIC-TEN-01 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN01-01 |
| High-fidelity page | not a screen story |
| Sub-tasks | 11 (closing the tests: ST-TEN01-006-IN-01) |
| Test cases | 5 named in section 2 (1 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN01-006-<letter><nn>`. Letters for this INT story: P (API, pytest) and E (journey); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| {blue}AC-US-TEN01-006-01{/blue} | AC-TEN-03-14 | {blue}Given the dashboard is open, when new checks arrive, then the 'data to' time on the page shows how fresh the figures are and the figures are refreshed at a stated interval (the roll-up job runs every minute).{/blue} | TC-TEN01-006-P01, TC-TEN01-006-E01 | ST-TEN01-006-BE-01, ST-TEN01-006-BE-02, ST-TEN01-006-BE-03, ST-TEN01-006-BE-04, ST-TEN01-006-BE-05 and 6 more |
| AC-US-TEN01-006-02 | AC-TEN-03-02 | Given checks were made today, when the summary is read, then the figures equal the sum of the checks of the log for the same period, tenant and gate. | TC-TEN01-006-P02, TC-TEN01-006-E02 | ST-TEN01-006-BE-01, ST-TEN01-006-BE-02, ST-TEN01-006-BE-03, ST-TEN01-006-BE-04, ST-TEN01-006-BE-05 and 6 more |
| AC-US-TEN01-006-03 | AC-SEC-TEN-03-06 | Given a roll-up row, when it is read, then it holds only counts, shares and times; it never holds a face image, a face template or an employee name. | TC-TEN01-006-S01 | ST-TEN01-006-IN-01 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN01-006-IN-01) carries all of them.

## 3. What must exist first

No card of another story is needed: the cards of this story depend only on each other and on platform classes.

Platform classes used, not rebuilt: Reuse TenantScopeService (EPIC-SEC-01).

Stand-ins named in the LLD for this story: ST-TEN01-006-BE-01 (Read of verification_logs owned by EPIC-API-02 and EPIC-API-06; stand-in fake.).

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN01-006-IN-01 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN01-006-BE-01 | TC-TEN01-006-{P01-P02, E01-E02} | CheckLogReaderPort (port) |
| 3 | ST-TEN01-006-BE-02 | TC-TEN01-006-{P01-P02, E01-E02} | CheckRollupModel (model) |
| 4 | ST-TEN01-006-BE-03 | TC-TEN01-006-{P01-P02, E01-E02} | CheckRollupStateModel (model) |
| 5 | ST-TEN01-006-BE-04 | TC-TEN01-006-{P01-P02, E01-E02} | backend/migrations/versions/<rev>_check_rollups.py (migration) |
| 6 | ST-TEN01-006-BE-05 | TC-TEN01-006-{P01-P02, E01-E02} | CheckRollupRepository (repository contract) |
| 7 | ST-TEN01-006-BE-07 | TC-TEN01-006-{P01-P02, E01-E02} | CheckRollupStateRepository (repository contract) |
| 8 | ST-TEN01-006-BE-06 | TC-TEN01-006-{P01-P02, E01-E02} | DatabaseCheckRollupRepository (repository (database)) |
| 9 | ST-TEN01-006-BE-08 | TC-TEN01-006-{P01-P02, E01-E02} | CheckRollupService (service) |
| 10 | ST-TEN01-006-BE-09 | TC-TEN01-006-{P01-P02, E01-E02} | CheckRollupTask (scheduler task) |
| 11 | ST-TEN01-006-BE-10 | TC-TEN01-006-{P01-P02, E01-E02} | backend/apps/scheduler/main.py (registration line) |
| 12 | ST-TEN01-006-IN-01 (code part) | the cases are red; make them green | TestCheckRollup; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN01-006-BE-01 CheckLogReaderPort.read_since (port)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/ports/check_log_reader_port.py` - New |
| Classes and methods | CheckLogReaderPort.read_since |
| What to do | Create the port `CheckLogReaderPort` as a small abstract interface with the methods listed (CheckLogReaderPort.read_since). Business code calls the port only. A stand-in or an adapter fills it (LLD section 8); the stand-in is bound only when stand-ins are allowed.<br>Steps (from the LLD steps table):<br>1. Read log rows after it, already grouped by hour, gate, endpoint, outcome, reason, tier, with counts and latency histogram [Counts and times only; no image, template or name]<br>LLD note: Read of verification_logs owned by EPIC-API-02 and EPIC-API-06; stand-in fake. |
| Depends on | ST-TEN01-006-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-006-{P01-P02, E01-E02} in `backend/tests/api/test_check_rollup.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table "What happens (CheckRollupService.roll_up)" (slice 6.0 Foundation (shared, thin)) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-006-BE-02 CheckRollupModel (model)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/models/check_rollup_model.py` - New |
| Classes and methods | CheckRollupModel |
| What to do | Create the data model `CheckRollupModel` that maps the table. The tenant id is a column on every row; there is no image, template or employee-name column.<br>LLD note: Key (tenant_id, hour, group_id, endpoint, outcome, reason_code, liveness_tier); counts, latency count and sum, latency histogram, step sums. |
| Depends on | ST-TEN01-006-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-006-{P01-P02, E01-E02} in `backend/tests/api/test_check_rollup.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1, file table row ST-TEN01-006-BE-02 (Slice A - Check roll-up) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-006-BE-03 CheckRollupStateModel (model)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/models/check_rollup_state_model.py` - New |
| Classes and methods | CheckRollupStateModel |
| What to do | Create the data model `CheckRollupStateModel` that maps the table. The tenant id is a column on every row; there is no image, template or employee-name column.<br>LLD note: One row: complete_up_to (the data to time). |
| Depends on | ST-TEN01-006-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-006-{P01-P02, E01-E02} in `backend/tests/api/test_check_rollup.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1, file table row ST-TEN01-006-BE-03 (Slice A - Check roll-up) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-006-BE-04 0016_check_rollups.py (migration)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/migrations/versions/0016_check_rollups.py` - New (shared with EPIC-API-06) (per DR-11, DR-12, DR-13; LLD says `<rev>_check_rollups.py` in Annex C group 0005) |
| Classes and methods | upgrade, downgrade |
| What to do | Register (DR-11, DR-12, DR-13): Migration number is 0016 check_rollups (TEN-01) per DR-11, after 0004 row_level_security and 0013 verification_logs. It holds the latency histogram per hour (DR-12, DR-13) and the check_rollup_state watermark row.<br>Create the migration with upgrade and downgrade. Create the table(s) and the state row, the tenant index and row-level security, as in the LLD note. Test: upgrade then downgrade then upgrade again on an empty database.<br>LLD note: Create check_rollups and the state row, tenant index (tenant_id, hour desc), row-level security. |
| Depends on | ST-TEN01-006-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-006-{P01-P02, E01-E02} in `backend/tests/api/test_check_rollup.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1, file table row ST-TEN01-006-BE-04 (Slice A - Check roll-up) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-006-BE-05 CheckRollupRepository (repository contract)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/repositories/check_rollup/contract.py` - New |
| Classes and methods | CheckRollupRepository (Protocol): upsert_hours, sum_range, series, has_any |
| What to do | Declare the Protocol `CheckRollupRepository` with the methods listed (CheckRollupRepository (Protocol): upsert_hours, sum_range, series, has_any). No SQL here; it is the shape that services and tests depend on. |
| Depends on | ST-TEN01-006-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-006-{P01-P02, E01-E02} in `backend/tests/api/test_check_rollup.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1, file table row ST-TEN01-006-BE-05 (Slice A - Check roll-up) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-006-BE-06 DatabaseCheckRollupRepository.upsert_hours (repository (database))

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/repositories/check_rollup/database.py` - New |
| Classes and methods | DatabaseCheckRollupRepository.upsert_hours, .sum_range, .series, .has_any |
| What to do | Implement the methods of `DatabaseCheckRollupRepository` (DatabaseCheckRollupRepository.upsert_hours, .sum_range, .series, .has_any). Use bound parameters only. The tenant comes from TenantScopeService, never from the caller; every query filters by tenant, with row-level security as the second layer. One fixed query per allowed value, never built from text.<br>Steps (from the LLD steps table):<br>1. Upsert the hourly rows (add to the hour that is still open) [Tenant on every row; row-level security]<br>2. Sum or build points from the roll-ups; outcome shares add up to 100% [Fixed query per metric]<br>LLD note: Every method takes the tenant from TenantScopeService; filter plus row-level security. One fixed query per metric (allowed list). |
| Depends on | ST-TEN01-006-BE-05, Reuse TenantScopeService (EPIC-SEC-01), ST-TEN01-006-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-006-{P01-P02, E01-E02} in `backend/tests/api/test_check_rollup.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table "What happens (CheckRollupService.roll_up)"; 6.2 steps table "What happens (SummaryService.summary and SeriesService.series)" (slice 6.1 Slice A - Check roll-up) |
| OWASP | A01 · AC-SEC-TEN-03-01 · Tenant taken from the key or session, never the request; every roll-up query filtered by tenant (plus row-level security) |
| Prevention checks | Rollback test: the second write fails and the first is undone (`test_failure_keeps_earlier_rollups`, `test_rebuild_rollback`) |
| Done when | the tests named in Test first pass; the security test  passes, and `@owasp A01 AC-SEC-TEN-03-01` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-006-BE-07 CheckRollupStateRepository (repository contract)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/repositories/check_rollup_state/contract.py` - New |
| Classes and methods | CheckRollupStateRepository (Protocol): read, write |
| What to do | Declare the Protocol `CheckRollupStateRepository` with the methods listed (CheckRollupStateRepository (Protocol): read, write). No SQL here; it is the shape that services and tests depend on.<br>Steps (from the LLD steps table):<br>1. Read the last good complete_up_to [Failure keeps earlier roll-ups]<br>2. Write the new complete_up_to in the same transaction [One transaction; rollback test]<br>LLD note: database.py and __init__.py in the same folder. |
| Depends on | ST-TEN01-006-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-006-{P01-P02, E01-E02} in `backend/tests/api/test_check_rollup.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table "What happens (CheckRollupService.roll_up)" (slice 6.1 Slice A - Check roll-up) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-006-BE-08 CheckRollupService.roll_up (service)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/services/check_rollup_service.py` - New |
| Classes and methods | CheckRollupService.roll_up, CheckRollupService.rebuild |
| What to do | Create `CheckRollupService` (CheckRollupService.roll_up, CheckRollupService.rebuild). Follow the steps below in order. Keep the file under 250 lines and every method under 30 lines.<br>Steps (from the LLD steps table):<br>1. Read the last good complete_up_to [Failure keeps earlier roll-ups]<br>2. Read log rows after it, already grouped by hour, gate, endpoint, outcome, reason, tier, with counts and latency histogram [Counts and times only; no image, template or name]<br>3. Upsert the hourly rows (add to the hour that is still open) [Tenant on every row; row-level security]<br>4. Write the new complete_up_to in the same transaction [One transaction; rollback test]<br>5. A new reason code appears as its own row without a code change [Annex D.5]<br>6. rebuild: delete and recompute the hours of a range from the log in one transaction [Roll-ups older than the log (3 months) are kept]<br>LLD note: test_check_rollup_service.py beside. |
| Depends on | ST-TEN01-006-BE-07, ST-TEN01-006-BE-01, ST-TEN01-006-BE-06, ST-TEN01-006-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-006-{P01-P02, E01-E02} in `backend/tests/api/test_check_rollup.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table "What happens (CheckRollupService.roll_up)" (slice 6.1 Slice A - Check roll-up) |
| Prevention checks | Rollback test: the second write fails and the first is undone (`test_failure_keeps_earlier_rollups`, `test_rebuild_rollback`) |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-006-BE-09 CheckRollupTask.run (scheduler task)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/scheduler/tasks/check_rollup_task.py` - New (9c calls it usage_rollup_task; renamed) |
| Classes and methods | CheckRollupTask.run, CheckRollupTask.rebuild |
| What to do | Create the scheduler task `CheckRollupTask` (CheckRollupTask.run, CheckRollupTask.rebuild). It calls the service only; the service owns the rules and the transaction.<br>LLD note: Every minute (HLD 20.4). |
| Depends on | ST-TEN01-006-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-006-{P01-P02, E01-E02} in `backend/tests/api/test_check_rollup.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1, file table row ST-TEN01-006-BE-09 (Slice A - Check roll-up) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-006-BE-10 main.py (registration line)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/scheduler/main.py` - Extend (skeleton stub; shared with EPIC-PLT-03) |
| Classes and methods | main (register the job) |
| What to do | Add the one line that registers main (register the job). Nothing else changes in this file.<br>LLD note: One registration line. |
| Depends on | ST-TEN01-006-IN-01 (the tests of the story, written first) |
| Test first | TC-TEN01-006-{P01-P02, E01-E02} in `backend/tests/api/test_check_rollup.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1, file table row ST-TEN01-006-BE-10 (Slice A - Check roll-up) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-006-IN-01 test_check_rollup.py (tests)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_check_rollup.py` - New |
| Classes and methods | TestCheckRollup.test_sum_equals_log, .test_failure_keeps_earlier_rollups, .test_new_code_without_change, .test_rebuild_rollback |
| What to do | Write the test file with the test methods listed (TestCheckRollup.test_sum_equals_log, .test_failure_keeps_earlier_rollups, .test_new_code_without_change, .test_rebuild_rollback). Use a fixed clock and test tenants A and B. All cases start red and become green as the code cards are built.<br>LLD note: Fixed clock around hour and day boundaries. |
| Depends on | ST-TEN01-006-BE-01, ST-TEN01-006-BE-02, ST-TEN01-006-BE-03, ST-TEN01-006-BE-04, ST-TEN01-006-BE-05, ST-TEN01-006-BE-06, ST-TEN01-006-BE-07, ST-TEN01-006-BE-08, ST-TEN01-006-BE-09, ST-TEN01-006-BE-10 |
| Test first | Write all of these first (this card closes the story's tests): the test file of this card, `backend/tests/api/test_check_rollup.py`: TestCheckRollup.test_sum_equals_log, .test_failure_keeps_earlier_rollups, .test_new_code_without_change, .test_rebuild_rollback; TC-TEN01-006-{P01-P02} in `backend/tests/api/test_check_rollup.py` (LLD); TC-TEN01-006-{E01-E02} in `frontend/tests/e2e/tenant-dashboard.spec.ts` (LLD); TC-TEN01-006-{S01} in `backend/tests/security/test_story_006_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1, file table row ST-TEN01-006-IN-01 (Slice A - Check roll-up) |
| OWASP | A02 · AC-SEC-TEN-03-06 · proved by the security test TC-TEN01-006-S01 of this story (the security pack) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | every test case of section 2 passes (5 cases); the security cases run in the security suite and save under `test-results/security/`; the security test `S01` of `AC-SEC-TEN-03-06` passes, and `@owasp A02 AC-SEC-TEN-03-06` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN01-006-BE-01 | AC-US-TEN01-006-01, AC-US-TEN01-006-02 | TC-TEN01-006-{P01-P02, E01-E02} | `backend/libs/telemetry/ports/check_log_reader_port.py` | 6.0 Foundation (shared, thin) |
| ST-TEN01-006-BE-02 | AC-US-TEN01-006-01, AC-US-TEN01-006-02 | TC-TEN01-006-{P01-P02, E01-E02} | `backend/libs/telemetry/models/check_rollup_model.py` | 6.1 Slice A - Check roll-up |
| ST-TEN01-006-BE-03 | AC-US-TEN01-006-01, AC-US-TEN01-006-02 | TC-TEN01-006-{P01-P02, E01-E02} | `backend/libs/telemetry/models/check_rollup_state_model.py` | 6.1 Slice A - Check roll-up |
| ST-TEN01-006-BE-04 | AC-US-TEN01-006-01, AC-US-TEN01-006-02 | TC-TEN01-006-{P01-P02, E01-E02} | `backend/migrations/versions/0016_check_rollups.py` | 6.1 Slice A - Check roll-up |
| ST-TEN01-006-BE-05 | AC-US-TEN01-006-01, AC-US-TEN01-006-02 | TC-TEN01-006-{P01-P02, E01-E02} | `backend/libs/telemetry/repositories/check_rollup/contract.py` | 6.1 Slice A - Check roll-up |
| ST-TEN01-006-BE-06 | AC-US-TEN01-006-01, AC-US-TEN01-006-02 | TC-TEN01-006-{P01-P02, E01-E02} | `backend/libs/telemetry/repositories/check_rollup/database.py` | 6.1 Slice A - Check roll-up |
| ST-TEN01-006-BE-07 | AC-US-TEN01-006-01, AC-US-TEN01-006-02 | TC-TEN01-006-{P01-P02, E01-E02} | `backend/libs/telemetry/repositories/check_rollup_state/contract.py` | 6.1 Slice A - Check roll-up |
| ST-TEN01-006-BE-08 | AC-US-TEN01-006-01, AC-US-TEN01-006-02 | TC-TEN01-006-{P01-P02, E01-E02} | `backend/libs/telemetry/services/check_rollup_service.py` | 6.1 Slice A - Check roll-up |
| ST-TEN01-006-BE-09 | AC-US-TEN01-006-01, AC-US-TEN01-006-02 | TC-TEN01-006-{P01-P02, E01-E02} | `backend/apps/scheduler/tasks/check_rollup_task.py` | 6.1 Slice A - Check roll-up |
| ST-TEN01-006-BE-10 | AC-US-TEN01-006-01, AC-US-TEN01-006-02 | TC-TEN01-006-{P01-P02, E01-E02} | `backend/apps/scheduler/main.py` | 6.1 Slice A - Check roll-up |
| ST-TEN01-006-IN-01 | AC-US-TEN01-006-01, AC-US-TEN01-006-02, AC-US-TEN01-006-03 | TC-TEN01-006-{P01-P02, E01-E02, S01} | `backend/tests/api/test_check_rollup.py` | 6.1 Slice A - Check roll-up |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (when pass 2 exists, the card gains its file path). Until then build from the steps in the card.
- Test first: write the failing test of the card from the test-pack card, then the code.
- Update the LLD with the code in the same pull request; if code and LLD differ, the LLD is corrected first.
- Status values in the class block: `pseudo`, `elaborated`, `built`. A class with a security row is `built` only when its S test passes.
- Platform classes are reused, never copied (EPIC-SEC-01, EPIC-PLT-03, EPIC-LGN-01 as named in Depends on).
- No secret, name, image, template or token in any log line or test output.
- Where the LLD and the decision register differ, the register wins (it is named in the card).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | ST-TEN01-006-BE-04: LLD says `<rev>_check_rollups.py` in Annex C group 0005; the register value (DR-11, DR-12, DR-13) is written in the card | {blue}Follow the register; LLD v0.2 folds it in{/blue} | Register applies |
| 2 | DR-19 puts API-only journeys in `backend/tests/e2e` with httpx; the LLD names `backend/tests/api/test_check_rollup.py` | {blue}Keep the LLD file for the P tests and add the E journey (roll-up equals log) under `backend/tests/e2e`.{/blue} | Open |
| 3 | The LLD security table (7a) names no card of this story for: AC-SEC-TEN-03-06 (on ST-TEN01-006-IN-01). The OWASP row is put on the card where the LLD steps table names the control (or on the card that closes the tests) | {blue}Confirm the card, or move the row in LLD v0.2{/blue} | Open |
| 4 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 5 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
