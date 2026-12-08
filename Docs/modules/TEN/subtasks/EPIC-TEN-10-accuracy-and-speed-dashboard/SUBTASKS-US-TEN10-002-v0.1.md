# Sub-tasks US-TEN10-002 Live speed figures: response time, p95, throughput, server errors and time per step

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN10-002. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN10-002 Live speed figures: response time, p95, throughput, server errors and time per step (BE) |
| Epic | EPIC-TEN-10 (M007 Audit, Monitoring and Reporting and M012 Non-Functional Requirements (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md` slice(s) S2 (6.2); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 11 cards (ST-TEN10-002-BE-01 to ST-TEN10-002-BE-11) |
| Contracts | C-TEN10-03; uses none |
| Test cases | 13 (6 security) |
| Test-pack card | ST-TEN10-002-BE-11 |
| Register overrides on cards | 2 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN10-002.1 | AC-TEN-17-08 | Given the live check log, when latency is returned, then the average response time and the p95 are returned against the target of p95 under 250 ms, with the reference figures of about 32 ms, 61 ms and 104 ms (CPU) kept as the measured starting values; server errors under load are returned against none. | TC-TEN10-002-J01, TC-TEN10-002-P01 | ST-TEN10-002-BE-01, ST-TEN10-002-BE-04, ST-TEN10-002-BE-07, ST-TEN10-002-BE-08, ST-TEN10-002-BE-09, ST-TEN10-002-BE-10 |
| TEN10-002.2 | AC-TEN-17-09 | Given the busiest minute of the live log and the latest load-test run, when throughput is returned, then it is compared with the target of the server class in use (15 to 25 checks per second on an 8-core server, 40 to 60 on a T4 GPU server). | TC-TEN10-002-J02, TC-TEN10-002-P02 | ST-TEN10-002-BE-01, ST-TEN10-002-BE-07, ST-TEN10-002-BE-08, ST-TEN10-002-BE-09, ST-TEN10-002-BE-10 |
| TEN10-002.3 | AC-TEN-17-17 | {blue}Given the speed-by-step series, when it is returned, then it gives the average time of decode, detect, live-person check, embed, search and record from the live check log, and their total.{/blue} | TC-TEN10-002-J03, TC-TEN10-002-P03 | ST-TEN10-002-BE-01, ST-TEN10-002-BE-03, ST-TEN10-002-BE-07, ST-TEN10-002-BE-08, ST-TEN10-002-BE-09, ST-TEN10-002-BE-10 |
| TEN10-002.4 | AC-SEC-TEN-17-01 | Given a signed-in user of tenant A, when they send another tenant's identifier, gate or run id to the series call, then nothing of tenant B is returned, the standard error is returned and the attempt is recorded; every figure is limited to the tenant of the credential. Uses `tenant_scope_service.py`. | TC-TEN10-002-S01 | ST-TEN10-002-BE-11 |
| TEN10-002.5 | AC-SEC-TEN-17-06 | Given a metric name not on the allowed list, a period with start after end or beyond the data kept, a step other than hour or day, or a gate that is not the tenant's, when it is sent to the series call, then the server refuses it with the standard error naming the field. | TC-TEN10-002-S02 | ST-TEN10-002-BE-11 |
| TEN10-002.6 | AC-SEC-TEN-17-07 | Given hostile strings in the period or gate parameters of the series call, when they are sent, then they are plain text and no query is altered. | TC-TEN10-002-S03 | ST-TEN10-002-BE-11 |
| TEN10-002.7 | AC-SEC-TEN-17-09 | Given a series request for more points than the stated maximum or more requests than the rate limit, when it is sent, then it is refused or limited with the standard error and the wait time. | TC-TEN10-002-S04 | ST-TEN10-002-BE-07, ST-TEN10-002-BE-11 |
| TEN10-002.8 | AC-SEC-TEN-17-10 | Given any series reply, when it is read, then it holds no photo, no face template, no employee ID and no identifier of a test picture; figures appear only as counts, rates and times. | TC-TEN10-002-S05 | ST-TEN10-002-BE-11 |
| TEN10-002.9 | AC-SEC-TEN-17-15 | Given any failure of the series call, when the server answers, then the body is the standard failure body without stack, query or path. | TC-TEN10-002-S06 | ST-TEN10-002-BE-11 |

Contract tests:

| Contract | Test case | Made to pass by |
|---|---|---|
| C-TEN10-03 | TC-TEN10-002-C03 | ST-TEN10-002-BE-07, ST-TEN10-002-BE-10 |

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (no `ST-TEN10-000-..` ids). The prerequisites below are reached through platform classes and ports with stand-ins (LLD section 8).

| Prerequisite | Source | Stand-in until it exists |
|---|---|---|
| Port `CheckRollupRepository.speed_rows` (`speed_rows(tenant_id, period, gate)`) | EPIC-TEN-01 roll-up | `FakeCheckRollupRepository` (trigger: TEN-01 roll-up built) |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN10-002-BE-08 | TC-TEN10-002-J01, TC-TEN10-002-J02, TC-TEN10-002-J03 | the test file `backend/libs/telemetry/services/test_speed_metrics_service.py` itself (red) |
| 2 | ST-TEN10-002-BE-09 | TC-TEN10-002-J01, TC-TEN10-002-J02, TC-TEN10-002-J03 | the test file `backend/libs/telemetry/services/test_rollup_speed.py` itself (red) |
| 3 | ST-TEN10-002-BE-10 | TC-TEN10-002-P01, TC-TEN10-002-P02, TC-TEN10-002-P03, TC-TEN10-002-C03 | the test file `backend/tests/api/telemetry/test_kpi_speed_series_api.py` itself (red) |
| 4 | ST-TEN10-002-BE-11 | TC-TEN10-002-S01, TC-TEN10-002-S02, TC-TEN10-002-S03, TC-TEN10-002-S04, TC-TEN10-002-S05, TC-TEN10-002-S06 | the test file `backend/tests/security/telemetry/test_kpi_series_security.py` itself (red) |
| 5 | ST-TEN10-002-BE-06 | smoke case | `backend/migrations/versions/0017_check_rollup_speed_columns.py`: Alembic revision 0017 (DR-11): stage columns on check_rollups ... |
| 6 | ST-TEN10-002-BE-02 | smoke case | `backend/libs/telemetry/repositories/check_rollup/contract.py`: CheckRollupRepository (Protocol): speed_rows(tenant_id, period, gate) ... |
| 7 | ST-TEN10-002-BE-03 | TC-TEN10-002-J03 | `backend/libs/telemetry/repositories/check_rollup/database.py`: DatabaseCheckRollupRepository: speed_rows |
| 8 | ST-TEN10-002-BE-07 | TC-TEN10-002-J01, TC-TEN10-002-J02, TC-TEN10-002-J03, TC-TEN10-002-S04, TC-TEN10-002-C03 | `backend/apps/admin_api/schemas/telemetry/series_query_schema.py`: SeriesQuerySchema: check_metric (adds response_time_avg, ... |
| 9 | ST-TEN10-002-BE-01 | TC-TEN10-002-J01, TC-TEN10-002-P01, TC-TEN10-002-J02, TC-TEN10-002-P02, TC-TEN10-002-J03, TC-TEN10-002-P03 | `backend/libs/telemetry/services/speed_metrics_service.py`: SpeedMetricsService: live_figures, step_time, series_points, ... |
| 10 | ST-TEN10-002-BE-04 | TC-TEN10-002-J01, TC-TEN10-002-P01 | `backend/libs/telemetry/services/rollup_service.py`: RollupService: add_stage_times(rows) (the hourly latency histogram ... |
| 11 | ST-TEN10-002-BE-05 | smoke case | `backend/apps/scheduler/tasks/usage_rollup_task.py`: usage_rollup_task: run calls the two new RollupService methods |

## 5. The sub-tasks

### ST-TEN10-002-BE-01 SpeedMetricsService: live_figures, step_time, series_points, ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/services/speed_metrics_service.py` (New; Reads `check_rollups`; live, never from evaluation runs) |
| Classes and methods | `SpeedMetricsService`: `live_figures`, `step_time`, `series_points`, `_p95_from_bands`. Contract: C-TEN10-03 |
| What to do | 1. Create `backend/libs/telemetry/services/speed_metrics_service.py`.<br>2. Add the service `SpeedMetricsService`, `live_figures`, `step_time`, `series_points`, `_p95_from_bands`. Follow the numbered steps below; no class passes 250 lines and no method 30.<br>3. LLD S2, SpeedMetricsService.series_points, step 1: Check metric (on the allow-list), period, step (hour or day) and gate; refuse otherwise naming the field.<br>4. LLD S2, SpeedMetricsService.series_points, step 2: Read the hourly roll-up rows of the tenant for the period and gate.<br>5. LLD S2, SpeedMetricsService.series_points, step 3: Group to the step; compute the average, the p95 (read to one latency band) or the busiest-minute throughput or the error share.<br>6. LLD S2, SpeedMetricsService.series_points, step 4: For `step_time` return the six averages (decode, detect, live-person check, embed, search, record) and their total.<br>7. LLD S2, SpeedMetricsService.series_points, step 5: Cap the number of points (1,000, Suggested) and return counts and times only.<br>8. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-002-BE-07 (`SeriesQuerySchema.check_metric`); ST-TEN10-001-BE-08 (`TelemetryQueryPolicy.check_step`); ST-TEN10-002-BE-02 (`CheckRollupRepository.speed_rows`); ST-TEN10-002-BE-07 (`SeriesQuerySchema.check_max_points`); ST-TEN10-002-BE-11 (tests written first) |
| Test first | From the test pack ST-TEN10-002-BE-11: TC-TEN10-002-J01, TC-TEN10-002-P01, TC-TEN10-002-J02, TC-TEN10-002-P02, TC-TEN10-002-J03, TC-TEN10-002-P03. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), table `Steps: `SpeedMetricsService.series_points` and `step_time`` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-002-BE-02 CheckRollupRepository : speed_rows added

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/repositories/check_rollup/contract.py` (New; Folder created by EPIC-TEN-01 (US-TEN01-006); read method added here; not in the repo yet) |
| Classes and methods | `CheckRollupRepository` (Protocol): `speed_rows(tenant_id, period, gate)` added. Contract: C-TEN10-03 |
| What to do | 1. Create `backend/libs/telemetry/repositories/check_rollup/contract.py`.<br>2. Add the repository contract `CheckRollupRepository`, `speed_rows` (Protocol): names and signatures only; the tenant comes from the caller.<br>3. LLD S2, SpeedMetricsService.series_points, step 2: Read the hourly roll-up rows of the tenant for the period and gate.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-002-BE-11 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-002-BE-11; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), table `Steps: `SpeedMetricsService.series_points` and `step_time`` |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-002-BE-03 DatabaseCheckRollupRepository: speed_rows

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/repositories/check_rollup/database.py` (New) |
| Classes and methods | `DatabaseCheckRollupRepository`: `speed_rows`. Contract: C-TEN10-03 |
| What to do | 1. Create `backend/libs/telemetry/repositories/check_rollup/database.py`.<br>2. Add the database repository `DatabaseCheckRollupRepository`, `speed_rows`. Parameterised queries only, tenant filter on every read (row-level security is the second wall).<br>3. LLD S2, SpeedMetricsService.series_points, step 2: Read the hourly roll-up rows of the tenant for the period and gate.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-002-BE-02 (`CheckRollupRepository.speed_rows`); ST-TEN10-002-BE-11 (tests written first) |
| Test first | From the test pack ST-TEN10-002-BE-11: TC-TEN10-002-J03. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), table `Steps: `SpeedMetricsService.series_points` and `step_time`` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-002-BE-04 RollupService: add_stage_times

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/services/rollup_service.py` (New; Created by EPIC-TEN-01; this epic adds the speed columns to the roll-up). **Register DR-13:** The latency histogram per hour in `check_rollups` is EPIC-TEN-01's; this epic adds only the stage times. `add_latency_bands` is not built here. |
| Classes and methods | `RollupService`: `add_stage_times(rows)` (the hourly latency histogram belongs to EPIC-TEN-01). Contract: C-TEN10-03 (LLD says: `RollupService`: `add_latency_bands(rows)`, `add_stage_times(rows)` (bands 10 to 1,200 ms)) |
| What to do | 1. Register DR-13: The latency histogram per hour in `check_rollups` is EPIC-TEN-01's; this epic adds only the stage times. `add_latency_bands` is not built here.<br>2. Create `backend/libs/telemetry/services/rollup_service.py`.<br>3. Add the service `RollupService`, `add_stage_times`. Follow the numbered steps below; no class passes 250 lines and no method 30.<br>4. The LLD gives no separate steps for this file: build what the file row says (`RollupService`: `add_stage_times(rows)` (the hourly latency histogram belongs to EPIC-TEN-01)).<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-002-BE-11 (tests written first) |
| Test first | From the test pack ST-TEN10-002-BE-11: TC-TEN10-002-J01, TC-TEN10-002-P01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), file table row ST-TEN10-002-BE-04 |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-002-BE-05 usage_rollup_task: run calls the two new RollupService methods

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/scheduler/tasks/usage_rollup_task.py` (New; Created by EPIC-TEN-01 US-TEN01-006; `tasks/` has no file yet) |
| Classes and methods | `usage_rollup_task`: `run` calls the two new `RollupService` methods. Contract: C-TEN10-03 |
| What to do | 1. Create `backend/apps/scheduler/tasks/usage_rollup_task.py`.<br>2. Add the file as the LLD row says.<br>3. The LLD gives no separate steps for this file: build what the file row says (`usage_rollup_task`: `run` calls the two new `RollupService` methods).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-002-BE-11 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-002-BE-11; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), file table row ST-TEN10-002-BE-05 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-002-BE-06 0017_check_rollup_speed_columns.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/migrations/versions/0017_check_rollup_speed_columns.py` (New; Columns not in Annex C (Open point D-3); fold into 0005 if it is not yet released). **Register DR-11, DR-12, DR-13:** LLD says 0010 and four columns including `latency_bands`; the register gives number 0017 and makes the histogram EPIC-TEN-01's. |
| Classes and methods | Alembic revision 0017 (DR-11): stage columns on `check_rollups` (`stage_ms_sums`, `check_count`, `error_count`); the hourly latency histogram is in 0016 (EPIC-TEN-01). Contract: C-TEN10-03 (LLD says: Alembic revision: `latency_bands`, `stage_ms_sums`, `check_count`, `error_count` on `check_rollups`) |
| What to do | 1. Register DR-11, DR-12, DR-13: LLD says 0010 and four columns including `latency_bands`; the register gives number 0017 and makes the histogram EPIC-TEN-01's.<br>2. Create `backend/migrations/versions/0017_check_rollup_speed_columns.py`.<br>3. Write the Alembic revision `check_rollups`, `stage_ms_sums`, `check_count`, `error_count`. Include the downgrade and the row-level security policy where the table holds tenant data.<br>4. The LLD gives no separate steps for this file: build what the file row says (Alembic revision 0017 (DR-11): stage columns on `check_rollups` (`stage_ms_sums`, `check_count`, `error_count`); the hourly latency histogram is in 0016 (EPIC-TEN-01)).<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-002-BE-11 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-002-BE-11; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), file table row ST-TEN10-002-BE-06 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-002-BE-07 SeriesQuerySchema: check_metric , check_max_points

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/schemas/telemetry/series_query_schema.py` (New; Shared with EPIC-TEN-01: one allow-list; this epic adds the speed names) |
| Classes and methods | `SeriesQuerySchema`: `check_metric` (adds `response_time_avg`, `response_time_p95`, `throughput_busiest_minute`, `server_error_share`, `step_time`), `check_max_points` [security]. Contract: C-TEN10-03 |
| What to do | 1. Create `backend/apps/admin_api/schemas/telemetry/series_query_schema.py`.<br>2. Add the schema `SeriesQuerySchema`, `check_metric`, `response_time_avg`, `response_time_p95`, `throughput_busiest_minute`, `server_error_share`, `step_time`, `check_max_points`. Check every field on the server and name the field in the refusal; hostile text is refused, never passed on.<br>3. LLD S2, SpeedMetricsService.series_points, step 1: Check metric (on the allow-list), period, step (hour or day) and gate; refuse otherwise naming the field.<br>4. LLD S2, SpeedMetricsService.series_points, step 4: For `step_time` return the six averages (decode, detect, live-person check, embed, search, record) and their total.<br>5. LLD S2, SpeedMetricsService.series_points, step 5: Cap the number of points (1,000, Suggested) and return counts and times only.<br>6. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>7. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-001-BE-08 (`TelemetryQueryPolicy.check_step`); ST-TEN10-002-BE-11 (tests written first) |
| Test first | From the test pack ST-TEN10-002-BE-11: TC-TEN10-002-J01, TC-TEN10-002-J02, TC-TEN10-002-J03, TC-TEN10-002-S04, TC-TEN10-002-C03. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), table `Steps: `SpeedMetricsService.series_points` and `step_time`` |
| OWASP | A04 · AC-SEC-TEN-17-09 · A series request for more points than the maximum is refused |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN10-002-S04` of AC-SEC-TEN-17-09 pass, and `@owasp A04 AC-SEC-TEN-17-09` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-002-BE-08 test_speed_metrics_service.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/services/test_speed_metrics_service.py` (New) |
| Classes and methods | `TestSpeedMetricsService` (J: p95 band, busiest minute, error share, six step times and total). Contract: C-TEN10-03 |
| What to do | 1. Create `backend/libs/telemetry/services/test_speed_metrics_service.py` (New) before any code card is started.<br>2. Write these cases, red first: J: p95 band, busiest minute, error share, six step times and total.<br>3. Name each case with its id: TC-TEN10-002-J01, TC-TEN10-002-J02, TC-TEN10-002-J03.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/unit-backend-jest/. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-002-J01, TC-TEN10-002-J02, TC-TEN10-002-J03. Pack card: ST-TEN10-002-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), file table row ST-TEN10-002-BE-08 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-002-BE-09 test_rollup_speed.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/services/test_rollup_speed.py` (New) |
| Classes and methods | `TestRollupSpeed` (J: bands and stage sums are additive). Contract: C-TEN10-03 |
| What to do | 1. Create `backend/libs/telemetry/services/test_rollup_speed.py` (New) before any code card is started.<br>2. Write these cases, red first: J: bands and stage sums are additive.<br>3. Name each case with its id: TC-TEN10-002-J01, TC-TEN10-002-J02, TC-TEN10-002-J03.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/unit-backend-jest/. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-002-J01, TC-TEN10-002-J02, TC-TEN10-002-J03. Pack card: ST-TEN10-002-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), file table row ST-TEN10-002-BE-09 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-002-BE-10 test_kpi_speed_series_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/telemetry/test_kpi_speed_series_api.py` (New) |
| Classes and methods | `TestKpiSpeedSeriesApi` (P: metrics, step_time, point cap). Contract: C-TEN10-03 |
| What to do | 1. Create `backend/tests/api/telemetry/test_kpi_speed_series_api.py` (New) before any code card is started.<br>2. Write these cases, red first: P: metrics, step_time, point cap.<br>3. Name each case with its id: TC-TEN10-002-P01, TC-TEN10-002-P02, TC-TEN10-002-P03, TC-TEN10-002-C03.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/api-pytest/. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-002-P01, TC-TEN10-002-P02, TC-TEN10-002-P03, TC-TEN10-002-C03. Pack card: ST-TEN10-002-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), file table row ST-TEN10-002-BE-10 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-002-BE-11 test_kpi_series_security.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/telemetry/test_kpi_series_security.py` (New) |
| Classes and methods | `TestKpiSeriesSecurity` (S: tenant swap, metric list, hostile text, point cap and rate, no ids, failure body). Contract: C-TEN10-03 |
| What to do | 1. Create `backend/tests/security/telemetry/test_kpi_series_security.py` (New) before any code card is started.<br>2. Write these cases, red first: S: tenant swap, metric list, hostile text, point cap and rate, no ids, failure body.<br>3. Name each case with its id: TC-TEN10-002-S01, TC-TEN10-002-S02, TC-TEN10-002-S03, TC-TEN10-002-S04, TC-TEN10-002-S05, TC-TEN10-002-S06.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/security/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-002-S01, TC-TEN10-002-S02, TC-TEN10-002-S03, TC-TEN10-002-S04, TC-TEN10-002-S05, TC-TEN10-002-S06. Pack card: ST-TEN10-002-BE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2 (6.2), file table row ST-TEN10-002-BE-11 |
| OWASP | A01 · AC-SEC-TEN-17-01 · proves the control built in ST-TEN10-001-BE-03: A user of tenant A cannot read tenant B: the tenant comes from the session; another tenant's gate is refused; A03 · AC-SEC-TEN-17-06 · proves the control built in ST-TEN10-001-BE-08: Period, gate, panel, metric, step, run id and format are checked on the server; the error names the field; A03 · AC-SEC-TEN-17-07 · proves the control built in ST-TEN10-003-BE-08: Hostile text in the parameters is plain text; queries are parameterised; A04 · AC-SEC-TEN-17-09 · proves the control built in ST-TEN10-004-BE-04: Repeated exports above the rate are limited with the wait time; exports above the row cap are refused; A02 · AC-SEC-TEN-17-10 · proves the control built in ST-TEN10-001-BE-07: Replies and files hold counts, rates and times only: no photo, template, employee id or test picture id; A05 · AC-SEC-TEN-17-15 · proves the control built in ST-TEN10-001-BE-01: Any failure answers with the standard failure body, no stack, query or path |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN10-002-J01, TC-TEN10-002-P01, TC-TEN10-002-J02, TC-TEN10-002-P02, TC-TEN10-002-J03, TC-TEN10-002-P03, TC-TEN10-002-S01, TC-TEN10-002-S02, TC-TEN10-002-S03, TC-TEN10-002-S04, TC-TEN10-002-S05, TC-TEN10-002-S06, TC-TEN10-002-C03); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN10-002-BE-01 | TEN10-002.1, TEN10-002.2, TEN10-002.3 | TC-TEN10-002-J01, TC-TEN10-002-P01, TC-TEN10-002-J02, TC-TEN10-002-P02, TC-TEN10-002-J03, TC-TEN10-002-P03 | `backend/libs/telemetry/services/speed_metrics_service.py` | S2 (6.2) |
| ST-TEN10-002-BE-02 | - | - | `backend/libs/telemetry/repositories/check_rollup/contract.py` | S2 (6.2) |
| ST-TEN10-002-BE-03 | TEN10-002.3 | TC-TEN10-002-J03 | `backend/libs/telemetry/repositories/check_rollup/database.py` | S2 (6.2) |
| ST-TEN10-002-BE-04 | TEN10-002.1 | TC-TEN10-002-J01, TC-TEN10-002-P01 | `backend/libs/telemetry/services/rollup_service.py` | S2 (6.2) |
| ST-TEN10-002-BE-05 | - | - | `backend/apps/scheduler/tasks/usage_rollup_task.py` | S2 (6.2) |
| ST-TEN10-002-BE-06 | - | - | `backend/migrations/versions/0017_check_rollup_speed_columns.py` | S2 (6.2) |
| ST-TEN10-002-BE-07 | TEN10-002.1, TEN10-002.2, TEN10-002.3, TEN10-002.7, C-TEN10-03 | TC-TEN10-002-J01, TC-TEN10-002-J02, TC-TEN10-002-J03, TC-TEN10-002-S04, TC-TEN10-002-C03 | `backend/apps/admin_api/schemas/telemetry/series_query_schema.py` | S2 (6.2) |
| ST-TEN10-002-BE-08 | TEN10-002.1, TEN10-002.2, TEN10-002.3 | TC-TEN10-002-J01, TC-TEN10-002-J02, TC-TEN10-002-J03 | `backend/libs/telemetry/services/test_speed_metrics_service.py` | S2 (6.2) |
| ST-TEN10-002-BE-09 | TEN10-002.1, TEN10-002.2, TEN10-002.3 | TC-TEN10-002-J01, TC-TEN10-002-J02, TC-TEN10-002-J03 | `backend/libs/telemetry/services/test_rollup_speed.py` | S2 (6.2) |
| ST-TEN10-002-BE-10 | TEN10-002.1, TEN10-002.2, TEN10-002.3, C-TEN10-03 | TC-TEN10-002-P01, TC-TEN10-002-P02, TC-TEN10-002-P03, TC-TEN10-002-C03 | `backend/tests/api/telemetry/test_kpi_speed_series_api.py` | S2 (6.2) |
| ST-TEN10-002-BE-11 | TEN10-002.4, TEN10-002.5, TEN10-002.6, TEN10-002.7, TEN10-002.8, TEN10-002.9 | TC-TEN10-002-S01, TC-TEN10-002-S02, TC-TEN10-002-S03, TC-TEN10-002-S04, TC-TEN10-002-S05, TC-TEN10-002-S06 | `backend/tests/security/telemetry/test_kpi_series_security.py` | S2 (6.2) |

## 7. Rules for the developer

- Start from the pseudo-code once pass 2 exists; until then build from the LLD steps named on the card, and copy the pseudo-code into the file when it arrives.
- Test first: write the cases of the test-pack card as red tests, then build.
- Update the LLD with the code in the same change; `@status` goes pseudo -> elaborated -> built.
- Where the decision register differs from the LLD, the register wins; the card says which DR.
- No password, hash, token, link or secret in any log or reply; the secure coding baseline applies to every card.
- Reuse the platform class named on the card; never rebuild it.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | Appendix B point 6: throughput target depends on the server class in use | Point 6: 80 percent rule built as Suggested; two-sided targets: lower end for Met, upper end as the limit; throughput target from the server class setting. | Open |
| 2 | TBD-Future EPIC-API-09: load-test run for server errors and throughput | Port `LoadRunPort`, stand-in `FakeLoadRun`: throughput and error figures show as live only until a load run is stored. | Open |
| 3 | D-3: `check_rollups` has no latency or stage columns in Annex C | {blue}Add `latency_bands`, `stage_ms_sums`, `check_count`, `error_count` to Annex C.2; fold into migration 0005 if unreleased.{/blue} | Open |
| 4 | ST-TEN10-002-BE-06: Are `check_count` and `error_count` in EPIC-TEN-01's 0016 already? | Confirm with the TEN-01 owner; 0017 adds only the columns still missing after 0016. | Open |
| 5 | Register DR-13 over the LLD: ST-TEN10-002-BE-04: LLD says `RollupService`: `add_latency_bands(rows)`, `add_stage_times(rows)` (bands 10 to 1,200 ms) | {blue}The latency histogram per hour in `check_rollups` is EPIC-TEN-01's; this epic adds only the stage times. `add_latency_bands` is not built here.{/blue} | Decided by register DR-13 |
| 6 | Register DR-11, DR-12, DR-13 over the LLD: ST-TEN10-002-BE-06: LLD says `backend/migrations/versions/0010_check_rollup_speed_columns.py`, the register gives `backend/migrations/versions/0017_check_rollup_speed_columns.py` | {blue}LLD says 0010 and four columns including `latency_bands`; the register gives number 0017 and makes the histogram EPIC-TEN-01's.{/blue} | Decided by register DR-11, DR-12, DR-13 |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN10-002 (11 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
