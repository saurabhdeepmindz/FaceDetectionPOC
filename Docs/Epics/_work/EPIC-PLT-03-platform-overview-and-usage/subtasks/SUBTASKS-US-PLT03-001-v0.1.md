# Sub-tasks US-PLT03-001 Platform administrator: every processed check is counted per tenant, day and month

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT03-001 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT03-001 Platform administrator: every processed check is counted per tenant, day and month (BE) |
| Epic | EPIC-PLT-03 Platform overview and usage |
| Goal | As a Platform Super Administrator, I want every processed check counted for its tenant, its day and its month with its outcome and the photos received, so that any period can be summed and the numbers can be trusted for invoicing outside the product. |
| Built from | `LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT03-001; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: none; uses: none |
| Sub-tasks | 13 cards (001-BE-01, 001-BE-02, 001-BE-03, 001-BE-04, 001-BE-05, 001-BE-06, 001-BE-07, 001-BE-08, 001-BE-09, 001-BE-10, 001-BE-11, 001-BE-12, 001-BE-13) |
| Security criteria | 0 of 3 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT03-001-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (pytest) | API test P (pytest) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT03-001-01 | AC-PLT-07-06 | Given a processed check, when it is stored, then it is counted for its tenant, its day and its month, so that any period can be summed. | `TC-PLT03-001-J01` | `TC-PLT03-001-P01` | - | `ST-PLT03-001-BE-13` |
| AC-US-PLT03-001-02 | AC-PLT-07-04 | {blue}Given a check of several photos, when it is counted, then it counts as one check and the number of photos received is also recorded.{/blue} | `TC-PLT03-001-J02` | `TC-PLT03-001-P02` | - | `ST-PLT03-001-BE-13` |
| AC-US-PLT03-001-03 | AC-PLT-07-03 | {blue}Given a counted check, when it is stored, then it is counted under exactly one of matched, not matched, refused or spoof, so that the four figures add up to the checks.{/blue} | `TC-PLT03-001-J03` | `TC-PLT03-001-P03` | - | `ST-PLT03-001-BE-13` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `backend/libs/usage/services/test_usage_counter_service.py` | |
| P | `backend/tests/api/test_usage_counter_001_api.py` | Suggested name (not in the LLD). |

## 3. What must exist first

Sub-tasks of other stories of this epic that these cards use (build them first, or use the stand-in named on the card):

| Sub-task | What | Needed by |
|---|---|---|
| `ST-PLT03-003-BE-08` | `backend/libs/usage/services/usage_report_service.py` (UsageReportService) | `ST-PLT03-001-BE-02` |
| `ST-PLT03-004-BE-02` | `backend/libs/usage/services/usage_export_service.py` (UsageExportService) | `ST-PLT03-001-BE-02` |
| `ST-PLT03-005-BE-04` | `backend/libs/usage/services/platform_overview_service.py` (PlatformOverviewService) | `ST-PLT03-001-BE-02` |

Platform and other-epic classes reused (not rebuilt here; each card names what it calls):

- Reuse the check transaction of libs/pipeline (the caller commits)

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT03-001-BE-13` | every test case of this story as a placeholder: J01, P01, J02, P02, J03, P03 | tests only (`backend/libs/usage/services/usage_counter_service.py` and the files of section 2) |
| 1 | `ST-PLT03-001-BE-10` | supporting test beside the file | check_outcome_enum.py: CheckOutcome (MATCHED, NOT_MATCHED, REFUSED, SPOOF) |
| 2 | `ST-PLT03-001-BE-12` | supporting test beside the file | usage_recorder_port.py: UsageRecorderPort.record_check |
| 3 | `ST-PLT03-001-BE-03` | supporting test beside the file | usage_daily_model.py: UsageDailyModel |
| 4 | `ST-PLT03-001-BE-04` | supporting test beside the file | usage_monthly_model.py: UsageMonthlyModel |
| 5 | `ST-PLT03-001-BE-05` | supporting test beside the file | 0015_usage_rollups.py: upgrade, downgrade |
| 6 | `ST-PLT03-001-BE-06` | supporting test beside the file | contract.py: UsageDailyRepository (Protocol): add_check, sum_range, sum_month |
| 7 | `ST-PLT03-001-BE-08` | supporting test beside the file | contract.py: UsageMonthlyRepository (Protocol): add_check, read_range, lock_month, set_month |
| 8 | `ST-PLT03-001-BE-07` | supporting test beside the file | database.py: DatabaseUsageDailyRepository.add_check, .sum_range, .sum_month |
| 9 | `ST-PLT03-001-BE-09` | supporting test beside the file | database.py: DatabaseUsageMonthlyRepository.add_check, .read_range, .lock_month, .set_month |
| 10 | `ST-PLT03-001-BE-11` | supporting test beside the file | check_outcome_policy.py: CheckOutcomePolicy.classify |
| 11 | `ST-PLT03-001-BE-01` | supporting test beside the file | clock_service.py: ClockService.ist_day, ClockService.ist_month, ClockService.month_bounds |
| 12 | `ST-PLT03-001-BE-02` | supporting test beside the file | __init__.py: __all__ (public door) |
| 13 | `ST-PLT03-001-BE-13` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT03-001-BE-13`. The card order below is the LLD order.

### ST-PLT03-001-BE-01 ClockService

| Row | Detail |
|---|---|
| Relative size | Large (0 steps, 3 method(s)) |
| Files | `backend/libs/common/services/clock_service.py` - Extend (file owned by EPIC-SEC-01, ST-SEC01-014-BE-01) |
| Classes and methods | ClockService.ist_day, ClockService.ist_month, ClockService.month_bounds |
| What to do | 1. Add `ist_day(utc_time)`, `ist_month(utc_time)` and `month_bounds(month)` to the `ClockService` of EPIC-SEC-01 in `clock_service.py`. Do not create a second `ClockService` (DR-01).<br>2. ist_day: convert a UTC time to the IST calendar day (UTC+5:30, no daylight saving). ist_month: the first day of that IST month. month_bounds: the start (inclusive) and end (exclusive) of an IST month in UTC.<br>3. Tests with the fixed clock (`FakeClock`): 18:29 and 18:30 UTC on the last day of a month (midnight IST), 23:00 local time, a leap day.<br>4. This is the one day and month rule of the whole epic; the front-end twin `istDay.ts` (ST-PLT03-009-FE-13) is tested against the same case file. |
| Depends on | `ST-PLT03-001-BE-03`; `ST-PLT03-001-BE-04`; `ST-PLT03-001-BE-06`; `ST-PLT03-001-BE-08`; `ST-PLT03-001-BE-10`; `ST-PLT03-001-BE-11`; `ST-PLT03-001-BE-12` |
| Test first | Supporting test with no TC id of its own: `backend/libs/common/services/test_clock_service.py`; it carries story US-PLT03-001 and the criteria of the cards that use it. The card is covered by `ST-PLT03-001-BE-13`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT03-001-BE-01); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Date rule: uses the shared day helper ClockService (back end), no hand-made date; a test with the clock at 23:00 local time (18:30 UTC) and one across midnight IST; Not applicable here: branch table, rollback, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-001-BE-02 __all__

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/usage/__init__.py` - Extend (exists in the skeleton) |
| Classes and methods | __all__ (public door) |
| What to do | 1. Fill `__all__` in `backend/libs/usage/__init__.py` with the public classes named in the LLD (rule B17). B17: exports UsageCounterService, UsageReportService, UsageExportService, PlatformOverviewService, ports, enums.<br>2. Other libraries import only from this file. Add only names that exist when this card is closed. |
| Depends on | `ST-PLT03-001-BE-13`; `ST-PLT03-003-BE-08`; `ST-PLT03-004-BE-02`; `ST-PLT03-005-BE-04` |
| Test first | Supporting test with no TC id of its own: `backend/libs/usage/test___init__.py`; it carries story US-PLT03-001 and the criteria of the cards that use it. The card is covered by `ST-PLT03-001-BE-13`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT03-001-BE-02); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-001-BE-03 UsageDailyModel

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/usage/models/usage_daily_model.py` - New (not in the skeleton) |
| Classes and methods | UsageDailyModel |
| What to do | 1. Write `UsageDailyModel` in `usage_daily_model.py` as the table model. Key (tenant_id, day); columns checks, matched, not_matched, refused, spoof, photos_received.<br>2. Names and types must match the migration card exactly (the model test compares them).<br>3. No query and no rule in the model. |
| Depends on | `ST-PLT03-001-BE-05` |
| Test first | Supporting test with no TC id of its own: `backend/libs/usage/models/test_usage_daily_model.py`; it carries story US-PLT03-001 and the criteria of the cards that use it. The card is covered by `ST-PLT03-001-BE-13`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (row ST-PLT03-001-BE-03); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-001-BE-04 UsageMonthlyModel

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/usage/models/usage_monthly_model.py` - New (not in the skeleton) |
| Classes and methods | UsageMonthlyModel |
| What to do | 1. Write `UsageMonthlyModel` in `usage_monthly_model.py` as the table model. Key (tenant_id, month); same columns.<br>2. Names and types must match the migration card exactly (the model test compares them).<br>3. No query and no rule in the model. |
| Depends on | `ST-PLT03-001-BE-05` |
| Test first | Supporting test with no TC id of its own: `backend/libs/usage/models/test_usage_monthly_model.py`; it carries story US-PLT03-001 and the criteria of the cards that use it. The card is covered by `ST-PLT03-001-BE-13`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (row ST-PLT03-001-BE-04); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-001-BE-05 0015_usage_rollups

| Row | Detail |
|---|---|
| Relative size | Medium (needs a test database or several parts) |
| Files | `backend/migrations/versions/0015_usage_rollups.py` - New (register number 0015). LLD says `<rev>_usage_counters.py` in Annex C group 0005 (operations); the register wins (DR-11, DR-12) |
| Classes and methods | upgrade, downgrade |
| What to do | 1. Create `0015_usage_rollups.py`. Its parent revision is 0014 (employee_edit_columns); the next file, 0016 (check_rollups, EPIC-TEN-01), builds on it.<br>2. upgrade: create or extend `usage_daily` (key tenant_id, day) and `usage_monthly` (key tenant_id, month) with the columns checks, matched, not_matched, refused, spoof, photos_received (outcome and photo columns are the Appendix B item 8 suggestion).<br>3. upgrade: also create the one-row `usage_rollup_state` table (job name, complete_up_to), the watermark row of DR-12. The LLD gives the model (ST-PLT03-002-BE-01) but no migration row for it, so it is created here.<br>4. downgrade: drop in the opposite order. Add the tenant foreign key and the (tenant, day) and (tenant, month) unique keys.<br>5. Test: upgrade then downgrade on an empty database; the model test compares column names and types with the models of ST-PLT03-001-BE-03, -04 and ST-PLT03-002-BE-01. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/tests/data/test_usage_rollups.py (Suggested folder)`; it carries story US-PLT03-001 and the criteria of the cards that use it. The card is covered by `ST-PLT03-001-BE-13`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (row ST-PLT03-001-BE-05); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-001-BE-06 UsageDailyRepository

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/usage/repositories/usage_daily/contract.py` - New (not in the skeleton) |
| Classes and methods | UsageDailyRepository (Protocol): add_check, sum_range, sum_month |
| What to do | 1. Write the Protocol `UsageDailyRepository` with `the methods named in the LLD`: signatures and short doc only.<br>2. Note from the LLD: The promise services depend on (B5).<br>3. Services depend on this Protocol (rule B5); the database class is the next card. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/usage/repositories/usage_daily/test_contract.py`; it carries story US-PLT03-001 and the criteria of the cards that use it. The card is covered by `ST-PLT03-001-BE-13`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (row ST-PLT03-001-BE-06); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-001-BE-07 DatabaseUsageDailyRepository

| Row | Detail |
|---|---|
| Relative size | Medium (needs a test database or several parts) |
| Files | `backend/libs/usage/repositories/usage_daily/database.py` - New (not in the skeleton) |
| Classes and methods | DatabaseUsageDailyRepository.add_check, .sum_range, .sum_month |
| What to do | 1. Implement `DatabaseUsageDailyRepository.add_check, DatabaseUsageDailyRepository.sum_range, DatabaseUsageDailyRepository.sum_month` in `database.py`: the only place that touches the database for this table (rule B5).<br>2. Note from the LLD: Upsert (insert, on conflict add). Tenant comes from the caller, never a body.<br>3. Bind every value as a parameter; the tenant or user comes from the caller, never from a request body.<br>4. Write one test per method against the test database (Docker Postgres). |
| Depends on | `ST-PLT03-001-BE-06` |
| Test first | Supporting test with no TC id of its own: `backend/libs/usage/repositories/usage_daily/test_database.py`; it carries story US-PLT03-001 and the criteria of the cards that use it. The card is covered by `ST-PLT03-001-BE-13`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (row ST-PLT03-001-BE-07); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-001-BE-08 UsageMonthlyRepository

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/usage/repositories/usage_monthly/contract.py` - New (not in the skeleton) |
| Classes and methods | UsageMonthlyRepository (Protocol): add_check, read_range, lock_month, set_month |
| What to do | 1. Write the Protocol `UsageMonthlyRepository` with `the methods named in the LLD`: signatures and short doc only.<br>2. Note from the LLD: <br>3. Services depend on this Protocol (rule B5); the database class is the next card. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/usage/repositories/usage_monthly/test_contract.py`; it carries story US-PLT03-001 and the criteria of the cards that use it. The card is covered by `ST-PLT03-001-BE-13`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (row ST-PLT03-001-BE-08); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-001-BE-09 DatabaseUsageMonthlyRepository

| Row | Detail |
|---|---|
| Relative size | Medium (needs a test database or several parts) |
| Files | `backend/libs/usage/repositories/usage_monthly/database.py` - New (not in the skeleton) |
| Classes and methods | DatabaseUsageMonthlyRepository.add_check, .read_range, .lock_month, .set_month |
| What to do | 1. Implement `DatabaseUsageMonthlyRepository.add_check, DatabaseUsageMonthlyRepository.read_range, DatabaseUsageMonthlyRepository.lock_month, DatabaseUsageMonthlyRepository.set_month` in `database.py`: the only place that touches the database for this table (rule B5).<br>2. Note from the LLD: lock_month = SELECT ... FOR UPDATE on the month row.<br>3. Bind every value as a parameter; the tenant or user comes from the caller, never from a request body.<br>4. Write one test per method against the test database (Docker Postgres). |
| Depends on | `ST-PLT03-001-BE-08` |
| Test first | Supporting test with no TC id of its own: `backend/libs/usage/repositories/usage_monthly/test_database.py`; it carries story US-PLT03-001 and the criteria of the cards that use it. The card is covered by `ST-PLT03-001-BE-13`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (row ST-PLT03-001-BE-09); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: uses the shared day helper ClockService (back end), no hand-made date; a test with the clock at 23:00 local time (18:30 UTC) and one across midnight IST; Not applicable here: branch table, rollback, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-001-BE-10 CheckOutcome

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/usage/enums/check_outcome_enum.py` - New (not in the skeleton) |
| Classes and methods | CheckOutcome (MATCHED, NOT_MATCHED, REFUSED, SPOOF) |
| What to do | 1. Create `check_outcome_enum.py` with `CheckOutcome`: Exactly one outcome per check.<br>2. Constants only. No logic and no import from another library (rule B3).<br>3. List it in the public door of the library (the `__init__.py` card of this epic). |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/usage/enums/test_check_outcome_enum.py`; it carries story US-PLT03-001 and the criteria of the cards that use it. The card is covered by `ST-PLT03-001-BE-13`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (row ST-PLT03-001-BE-10); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-001-BE-11 CheckOutcomePolicy

| Row | Detail |
|---|---|
| Relative size | Small (one short rule file) |
| Files | `backend/libs/usage/policies/check_outcome_policy.py` - New (not in the skeleton) |
| Classes and methods | CheckOutcomePolicy.classify |
| What to do | 1. Write `CheckOutcomePolicy.classify` as a pure rule: input in, decision out, no database and no clock call inside (the clock is passed in).<br>2. Note from the LLD: Provisional mapping from pipeline result and reason code to the four outcomes (TBD-PLT03-01).<br>3. Table-driven unit test: one row per accepted case and per refused case, each refusal naming the reason. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/usage/policies/test_check_outcome_policy.py`; it carries story US-PLT03-001 and the criteria of the cards that use it. The card is covered by `ST-PLT03-001-BE-13`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (row ST-PLT03-001-BE-11); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-001-BE-12 UsageRecorderPort

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/usage/ports/usage_recorder_port.py` - New (not in the skeleton) |
| Classes and methods | UsageRecorderPort.record_check |
| What to do | 1. Write the Protocol `UsageRecorderPort` in `usage_recorder_port.py` with the method signatures `record_check`: names, typed arguments, typed result, no body.<br>2. Note from the LLD: What libs/pipeline calls for each processed check.<br>3. Services depend on this port, never on the adapter (rule B3). Write the stand-in (fake) for tests so work does not wait for the other epic. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/usage/ports/test_usage_recorder_port.py`; it carries story US-PLT03-001 and the criteria of the cards that use it. The card is covered by `ST-PLT03-001-BE-13`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table (row ST-PLT03-001-BE-12); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-001-BE-13 UsageCounterService

| Row | Detail |
|---|---|
| Relative size | Large (6 steps, 1 method(s)) |
| Files | `backend/libs/usage/services/usage_counter_service.py` - New (not in the skeleton). Test beside: `test_usage_counter_service.py` |
| Classes and methods | UsageCounterService.record_check |
| What to do | 1. Write `UsageCounterService` in `usage_counter_service.py` with `record_check`. test_usage_counter_service.py beside. Runs inside the caller transaction.<br>2. Keep the class under 250 lines and every method under 30 lines (split into private helpers as the steps show).<br>3. Follow the LLD 6.1 steps of `UsageCounterService.record_check` in this order:<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 1: Receive tenant id (from the device key), UTC time, pipeline result, reason code, photo count. Calls: UsageRecorderPort.record_check.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 2: Classify into exactly one outcome. Calls: CheckOutcomePolicy.classify. Control: Four figures add up to checks (AC-US-PLT03-001-03).<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 3: Work out the IST day and month. Calls: ClockService.ist_day, ClockService.ist_month. Control: Never a hand-made date.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 4: Add one check, the outcome and the photos to the daily row (create it if missing). Calls: DatabaseUsageDailyRepository.add_check. Control: Tenant from the credential, never a path.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 5: Add the same to the monthly row. Calls: DatabaseUsageMonthlyRepository.add_check. Control: Same session, so same transaction.<br>&nbsp;&nbsp;&nbsp;&nbsp;Step 6: Return; the caller commits with the check or rolls both back. Calls: -. Control: NFR-PLT3-02. |
| Depends on | `ST-PLT03-001-BE-01`; `ST-PLT03-001-BE-07`; `ST-PLT03-001-BE-09`; `ST-PLT03-001-BE-11`; `ST-PLT03-001-BE-12`; `ST-PLT03-001-BE-03`; `ST-PLT03-001-BE-04`; `ST-PLT03-001-BE-06`; `ST-PLT03-001-BE-08`; `ST-PLT03-001-BE-10`; Reuse the check transaction of libs/pipeline (the caller commits); Port `UsageRecorderPort` - stand-in: Stand-in recorder in tests; provisional mapping table; counts start when the pipeline calls the port |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT03-001-J01`, `TC-PLT03-001-J02`, `TC-PLT03-001-J03` in `backend/libs/usage/services/test_usage_counter_service.py`; P: `TC-PLT03-001-P01`, `TC-PLT03-001-P02`, `TC-PLT03-001-P03` in `backend/tests/api/test_usage_counter_001_api.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps of `UsageCounterService.record_check` |
| Done when | the tests J01, P01, J02, P02, J03, P03 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Rollback test: a test makes the second write fail and shows the first is undone (LLD names `test_rollback_undoes_count` for the counter); Date rule: uses the shared day helper ClockService (back end), no hand-made date; a test with the clock at 23:00 local time (18:30 UTC) and one across midnight IST; Not applicable here: branch table, identifiers in the path, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT03-001-BE-01` | - | supporting | `backend/libs/common/services/clock_service.py` | 6.0 Foundation (shared, thin) |
| `ST-PLT03-001-BE-02` | - | supporting | `backend/libs/usage/__init__.py` | 6.0 Foundation (shared, thin) |
| `ST-PLT03-001-BE-03` | - | supporting | `backend/libs/usage/models/usage_daily_model.py` | 6.1 Slice A - Counter (US-PLT03-001, back end) |
| `ST-PLT03-001-BE-04` | - | supporting | `backend/libs/usage/models/usage_monthly_model.py` | 6.1 Slice A - Counter (US-PLT03-001, back end) |
| `ST-PLT03-001-BE-05` | - | supporting | `backend/migrations/versions/0015_usage_rollups.py` | 6.1 Slice A - Counter (US-PLT03-001, back end) |
| `ST-PLT03-001-BE-06` | - | supporting | `backend/libs/usage/repositories/usage_daily/contract.py` | 6.1 Slice A - Counter (US-PLT03-001, back end) |
| `ST-PLT03-001-BE-07` | - | supporting | `backend/libs/usage/repositories/usage_daily/database.py` | 6.1 Slice A - Counter (US-PLT03-001, back end) |
| `ST-PLT03-001-BE-08` | - | supporting | `backend/libs/usage/repositories/usage_monthly/contract.py` | 6.1 Slice A - Counter (US-PLT03-001, back end) |
| `ST-PLT03-001-BE-09` | - | supporting | `backend/libs/usage/repositories/usage_monthly/database.py` | 6.1 Slice A - Counter (US-PLT03-001, back end) |
| `ST-PLT03-001-BE-10` | - | supporting | `backend/libs/usage/enums/check_outcome_enum.py` | 6.1 Slice A - Counter (US-PLT03-001, back end) |
| `ST-PLT03-001-BE-11` | - | supporting | `backend/libs/usage/policies/check_outcome_policy.py` | 6.1 Slice A - Counter (US-PLT03-001, back end) |
| `ST-PLT03-001-BE-12` | - | supporting | `backend/libs/usage/ports/usage_recorder_port.py` | 6.1 Slice A - Counter (US-PLT03-001, back end) |
| `ST-PLT03-001-BE-13` | AC-US-PLT03-001-01, AC-US-PLT03-001-02, AC-US-PLT03-001-03 | J01, P01, J02, P02, J03, P03 | `backend/libs/usage/services/usage_counter_service.py` | 6.1 Slice A - Counter (US-PLT03-001, back end) |

## 7. Rules for the developer

- Start each card from the copied pseudo-code once pass 2 exists; until then build from the LLD steps table named on the card.
- Test first: write the card's tests from the test pack, see them fail, then write the code.
- Update the LLD with the code: a changed file, class or method is written back to `LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md` (next version) in the same change.
- Status values of the pseudo-code header: pseudo, elaborated, built. A security card is not built until its `S` test passes and `@owasp` is in the class block.
- No secret, password, link, personal value or full e-mail address in a log, a test name or a failure body (mask e-mail addresses).
- Classes stay under 250 lines and methods under 30; only repositories touch the database; read settings only through `config/`.
- One owner per class and per route (DR-01): where a card says Reuse, call the owner's class; never copy it.

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | `clock_service.py`: the LLD says New (named, absent). The EPIC-SEC-01 LLD also builds `ClockService` (`now_utc`, `add_days`, `FakeClock`) in the same file, and DR-01 allows one owner per class. | {blue}EPIC-SEC-01 owns the class; this card adds only `ist_day`, `ist_month`, `month_bounds` to it. If SEC-01 is not built yet, create the file with its three methods and let SEC-01 add its own.{/blue} | - |
| 2 | `ST-PLT03-001-BE-05`: LLD says `<rev>_usage_counters.py` in Annex C group 0005 (operations); the register (DR-11, DR-12) says the file is `0015_usage_rollups.py` (PLT-03), after 0014 employee_edit_columns and before 0016 check_rollups. | {blue}Follow the register; the LLD v0.2 folds it in.{/blue} | - |
| 3 | The `usage_rollup_state` table has no migration row in the LLD; it is created in 0015 (DR-11, DR-12) by ST-PLT03-001-BE-05. | {blue}Keep it in 0015 so a rebuild and the overview find it.{/blue} | - |
| 4 | TBD-PLT03-01: Outcome names and one call per processed check, inside the check transaction (from EPIC-API-02, 03, 04). | {blue}Stand-in until it exists: Stand-in recorder in tests; provisional mapping table; counts start when the pipeline calls the port{/blue} | - |
| 5 | LLD open point 12: ClockService is named in the structure document but absent from the skeleton. | Build it here, first use. | - |
| 6 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
