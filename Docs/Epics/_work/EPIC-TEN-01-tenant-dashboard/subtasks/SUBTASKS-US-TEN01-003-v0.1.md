# Sub-tasks US-TEN01-003 Tenant user: figures of the dashboard tiles for a period and gate

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN01-003** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN01-003 - Tenant user: figures of the dashboard tiles for a period and gate (BE) |
| Epic | EPIC-TEN-01 Tenant dashboard (screen TEN-03) |
| Built from | LLD EPIC-TEN-01 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN01-03 |
| High-fidelity page | not a screen story |
| Sub-tasks | 14 (closing the tests: ST-TEN01-003-BE-13) |
| Test cases | 20 named in section 2 (6 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN01-003-<letter><nn>`. Letters for this BE story: J (unit, pytest) and P (API, pytest); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| AC-US-TEN01-003-01 | AC-TEN-03-01 | Given a Tenant Admin or Viewer has signed in, when the console opens, then the figures of the tiles (checks this month, spoof attempts blocked, response time p95 against the 250 ms target and refused (all reasons)) are returned for the signed-in user's tenant. | TC-TEN01-003-J01, TC-TEN01-003-P01 | ST-TEN01-003-BE-02, ST-TEN01-003-BE-07, ST-TEN01-003-BE-10, ST-TEN01-003-BE-13 |
| AC-US-TEN01-003-02 | AC-TEN-03-03 | Given the user picks today, this week or this month and one gate, when the choice is applied, then the figures cover only that period and gate; with 'All gates' the figures of all gates of the tenant are added up. | TC-TEN01-003-J02, TC-TEN01-003-P02 | ST-TEN01-003-BE-02, ST-TEN01-003-BE-07, ST-TEN01-003-BE-10, ST-TEN01-003-BE-13 |
| {blue}AC-US-TEN01-003-03{/blue} | AC-TEN-03-04 | {blue}Given the user wants a period that is not today, week or month, when they choose a date range, then the figures cover that range.{/blue} | TC-TEN01-003-J03, TC-TEN01-003-P03 | ST-TEN01-003-BE-02, ST-TEN01-003-BE-07, ST-TEN01-003-BE-10, ST-TEN01-003-BE-13 |
| AC-US-TEN01-003-04 | AC-TEN-03-10 | Given the tenant has made no check yet, when the figures are read, then the reply says there is no data, so that the page can show 'No checks yet'. | TC-TEN01-003-J04, TC-TEN01-003-P04 | ST-TEN01-003-BE-02, ST-TEN01-003-BE-07, ST-TEN01-003-BE-10, ST-TEN01-003-BE-13 |
| AC-US-TEN01-003-05 | AC-TEN-03-11 | Given the platform administrator has suspended the tenant, when a tenant user reads the dashboard, then the figures can still be read and the reply states that the tenant is suspended; every call that changes data is refused (P-D4). | TC-TEN01-003-J05, TC-TEN01-003-P05 | ST-TEN01-003-BE-02, ST-TEN01-003-BE-07, ST-TEN01-003-BE-10, ST-TEN01-003-BE-13 |
| AC-US-TEN01-003-06 | AC-TEN-03-13 | Given a user with the Viewer role, when they read the dashboard, then they get the same figures as a Tenant Admin. | TC-TEN01-003-J06, TC-TEN01-003-P06 | ST-TEN01-003-BE-02, ST-TEN01-003-BE-07, ST-TEN01-003-BE-10, ST-TEN01-003-BE-13 |
| {blue}AC-US-TEN01-003-07{/blue} | AC-TEN-03-14 | {blue}Given the dashboard is open, when new checks arrive, then the reply carries the 'data to' time so the page shows how fresh the figures are.{/blue} | TC-TEN01-003-J07, TC-TEN01-003-P07 | ST-TEN01-003-BE-02, ST-TEN01-003-BE-07, ST-TEN01-003-BE-10, ST-TEN01-003-BE-13 |
| AC-US-TEN01-003-08 | AC-SEC-TEN-03-01 | Given a signed-in user of tenant A, when they change a tenant identifier, gate or any ID in a summary call to one of tenant B, then no figure of tenant B is returned and the answer is the standard refusal; the tenant always comes from the sign-in, never from the request. | TC-TEN01-003-S01 | ST-TEN01-003-BE-10 |
| AC-US-TEN01-003-09 | AC-SEC-TEN-03-02 | Given a caller with no valid sign-in or an expired one, when they call any dashboard data call, then the server refuses with the standard error, returns no figure and writes a security-log entry. | TC-TEN01-003-S02 | ST-TEN01-003-BE-13 |
| AC-US-TEN01-003-10 | AC-SEC-TEN-03-03 | Given a session idle for more than 15 minutes, when the user acts on the dashboard, then the request is refused; after sign-out the dashboard data calls are refused. | TC-TEN01-003-S03 | ST-TEN01-003-BE-10 |
| AC-US-TEN01-003-11 | AC-SEC-TEN-03-04 | Given a period or gate value that is wrong in type or range, when it is sent, then the server refuses it with the standard error naming the field and returns no data. | TC-TEN01-003-S04 | ST-TEN01-003-BE-08 |
| AC-US-TEN01-003-12 | AC-SEC-TEN-03-06 | Given any dashboard reply, when it is read, then it holds only counts, shares and times; it never holds a face image, a face template or an employee name. | TC-TEN01-003-S05 | ST-TEN01-003-BE-11 |
| {blue}AC-US-TEN01-003-13{/blue} | AC-SEC-TEN-03-09 | {blue}Given a signed-in platform user (Platform Super Admin 10001 or Platform Support 10002), when they call the tenant dashboard data of a tenant through the tenant routes, then the call is refused unless the owner decides otherwise (role rule not stated, Appendix B).{/blue} | TC-TEN01-003-S06 | ST-TEN01-003-BE-13 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN01-003-BE-13) carries all of them.

## 3. What must exist first

Cards of other stories of this epic that this story's cards call (build them first, or use the stand-in).

| Sub-task | What | Why this story needs it |
|---|---|---|
| ST-TEN01-001-BE-07 | `SummaryService` (service) | used by ST-TEN01-003-BE-10 |
| ST-TEN01-001-BE-06 | `GateScopeService` (service) | used by ST-TEN01-003-BE-10 |

Platform classes used, not rebuilt: Reuse RateLimitService (EPIC-SEC-01); Reuse shared validation (EPIC-SEC-01); Reuse session and role guard (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01).

Stand-ins named in the LLD for this story: ST-TEN01-003-BE-06 (Suspended flag of EPIC-PLT-01; stand-in always active.).

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN01-003-BE-13 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN01-003-BE-01 | TC-TEN01-003-{J01-J07} | OutcomeGroup (enum) |
| 3 | ST-TEN01-003-BE-02 | TC-TEN01-003-{J01-J07} | TelemetryPeriodPolicy (policy) |
| 4 | ST-TEN01-003-BE-03 | TC-TEN01-003-{J01-J07} | TelemetryLimitsSettings (settings) |
| 5 | ST-TEN01-003-BE-04 | TC-TEN01-003-{J01-J07} | InvalidRangeException (exception) |
| 6 | ST-TEN01-003-BE-05 | TC-TEN01-003-{J01-J07} | RangeTooLongException (exception) |
| 7 | ST-TEN01-003-BE-06 | TC-TEN01-003-{J01-J07} | TenantStatusPort (port) |
| 8 | ST-TEN01-003-BE-07 | TC-TEN01-003-{J01-J07} | TenantStatusAdapter (adapters) |
| 9 | ST-TEN01-003-BE-08 | TC-TEN01-003-{P01-P07, S04} | KpisQuerySchema (schema) |
| 10 | ST-TEN01-003-BE-09 | TC-TEN01-003-{P01-P07} | KpisReplySchema (schema) |
| 11 | ST-TEN01-003-BE-10 | TC-TEN01-003-{J01-J07, S01-S03} | DashboardStateService (service) |
| 12 | ST-TEN01-003-BE-11 | TC-TEN01-003-{P01-P07, S05} | KpisPresenter (presenter) |
| 13 | ST-TEN01-003-BE-12 | TC-TEN01-003-{P01-P07} | get_kpis_services (wiring) |
| 14 | ST-TEN01-003-BE-14 | TC-TEN01-003-{P01-P07} | create_app (registration line) |
| 15 | ST-TEN01-003-BE-13 (code part) | the cases are red; make them green | kpis_router; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN01-003-BE-01 OutcomeGroup (enum)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/enums/outcome_group_enum.py` - New |
| Classes and methods | OutcomeGroup (VERIFIED, SPOOF_BLOCKED, PASSERS_BY_FILTERED, NO_MATCH) |
| What to do | Create the enum `OutcomeGroup`. It holds only the fixed names listed in the LLD (OutcomeGroup (VERIFIED, SPOOF_BLOCKED, PASSERS_BY_FILTERED, NO_MATCH)). No value is ever put into a query as text.<br>LLD note: Shares of the outcome mix add up to 100%. |
| Depends on | ST-TEN01-003-BE-13 (the tests of the story, written first) |
| Test first | TC-TEN01-003-{J01-J07} in `backend/libs/telemetry/enums/test_outcome_group_enum.py` {blue}(Suggested name, beside the code){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0, file table row ST-TEN01-003-BE-01 (Foundation (shared, thin)) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-003-BE-02 TelemetryPeriodPolicy.check (policy)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/policies/telemetry_period_policy.py` - New |
| Classes and methods | TelemetryPeriodPolicy.check |
| What to do | Create the policy `TelemetryPeriodPolicy` with the method(s) listed (TelemetryPeriodPolicy.check). It decides and raises the matching exception; it does no database call.<br>Steps (from the LLD steps table):<br>1. Rate limit and range limit answer 429 with Retry-After [AC-SEC-TEN-03-07]<br>2. Validate from, to, gate; dates are IST days [AC-SEC-TEN-03-04]<br>LLD note: Real dates, from <= to, not in the future, within the longest range. |
| Depends on | Reuse RateLimitService (EPIC-SEC-01), ST-TEN01-003-BE-13 (the tests of the story, written first) |
| Test first | TC-TEN01-003-{J01-J07} in `backend/libs/telemetry/policies/test_telemetry_period_policy.py` {blue}(Suggested name, beside the code){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table "What happens (SummaryService.summary and SeriesService.series)"; 6.3 steps table "What happens (kpis_router.get_kpis, DashboardStateService.state_of)" (slice 6.0 Foundation (shared, thin)) |
| OWASP | A04 · AC-SEC-TEN-03-07 · Repeated export or series requests and ranges beyond the limit are limited or refused; other tenants stay served |
| Prevention checks | Date rule: day and week limits use the shared IST day helper; a test with the clock at 23:00 local time (supporting test) |
| Done when | the tests named in Test first pass; the security test  passes, and `@owasp A04 AC-SEC-TEN-03-07` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-003-BE-03 TelemetryLimitsSettings (settings)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/config/telemetry.py` - New (per DR-18; LLD has max_range_days 92 and export_per_minute only) |
| Classes and methods | TelemetryLimitsSettings (max_range_days, export_per_minute, latency_target_ms, latency_hist_edges_ms) |
| What to do | Register (DR-18): Add the export limits of DR-18 to the settings: export_max_days 31 and export_max_rows 100,000 (suggested values, in settings, not in code).<br>Create the settings class `TelemetryLimitsSettings`: TelemetryLimitsSettings (max_range_days, export_per_minute, latency_target_ms, latency_hist_edges_ms). Values live in settings, never in code. Read them through the settings object.<br>LLD note: B12. Suggested values: 92 days (3 months of log), 250 ms target. |
| Depends on | ST-TEN01-003-BE-13 (the tests of the story, written first) |
| Test first | TC-TEN01-003-{J01-J07} in `backend/config/test_telemetry.py` {blue}(Suggested name, beside the code){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0, file table row ST-TEN01-003-BE-03 (Foundation (shared, thin)) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-003-BE-04 InvalidRangeException (exception)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/errors/invalid_range_exception.py` - New |
| Classes and methods | InvalidRangeException |
| What to do | Create the exception `InvalidRangeException`. It extends the platform base exception, so the standard error body is built by the platform (EPIC-SEC-01, DR-10). Message names the field or the rule, never internal detail.<br>LLD note: 400 naming from or to. |
| Depends on | ST-TEN01-003-BE-13 (the tests of the story, written first) |
| Test first | TC-TEN01-003-{J01-J07} in `backend/libs/telemetry/errors/test_invalid_range_exception.py` {blue}(Suggested name, beside the code){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0, file table row ST-TEN01-003-BE-04 (Foundation (shared, thin)) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-003-BE-05 RangeTooLongException (exception)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/errors/range_too_long_exception.py` - New |
| Classes and methods | RangeTooLongException |
| What to do | Create the exception `RangeTooLongException`. It extends the platform base exception, so the standard error body is built by the platform (EPIC-SEC-01, DR-10). Message names the field or the rule, never internal detail.<br>LLD note: 400 or 429 with the stated limit. |
| Depends on | ST-TEN01-003-BE-13 (the tests of the story, written first) |
| Test first | TC-TEN01-003-{J01-J07} in `backend/libs/telemetry/errors/test_range_too_long_exception.py` {blue}(Suggested name, beside the code){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0, file table row ST-TEN01-003-BE-05 (Foundation (shared, thin)) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-003-BE-06 TenantStatusPort.status_of (port)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/ports/tenant_status_port.py` - New |
| Classes and methods | TenantStatusPort.status_of |
| What to do | Create the port `TenantStatusPort` as a small abstract interface with the methods listed (TenantStatusPort.status_of). Business code calls the port only. A stand-in or an adapter fills it (LLD section 8); the stand-in is bound only when stand-ins are allowed.<br>LLD note: Suspended flag of EPIC-PLT-01; stand-in always active. |
| Depends on | ST-TEN01-003-BE-13 (the tests of the story, written first) |
| Test first | TC-TEN01-003-{J01-J07} in `backend/libs/telemetry/ports/test_tenant_status_port.py` {blue}(Suggested name, beside the code){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0, file table row ST-TEN01-003-BE-06 (Foundation (shared, thin)) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-003-BE-07 TenantStatusAdapter.status_of (adapters)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/pipeline/services/dashboard_adapters_service.py` - New (core layer fills ports, structure 2.3) |
| Classes and methods | TenantStatusAdapter.status_of, GateDirectoryAdapter.list_gates, GateDirectoryAdapter.has_gate |
| What to do | Create the adapters (TenantStatusAdapter.status_of, GateDirectoryAdapter.list_gates, GateDirectoryAdapter.has_gate) that fill the ports from the public doors of the other libraries. No import of another library's inner files.<br>LLD note: Reads libs/tenants and libs/sites through their public doors. |
| Depends on | ST-TEN01-003-BE-13 (the tests of the story, written first) |
| Test first | TC-TEN01-003-{J01-J07} in `backend/libs/pipeline/services/test_dashboard_adapters_service.py` {blue}(Suggested name, beside the code){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0, file table row ST-TEN01-003-BE-07 (Foundation (shared, thin)) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-003-BE-08 KpisQuerySchema.validate_filters (schema)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/monitoring/kpis_query_schema.py` - New (reuses EPIC-SEC-01 shared validation) |
| Classes and methods | KpisQuerySchema.validate_filters |
| What to do | Create the request or reply class(es) `KpisQuerySchema` (KpisQuerySchema.validate_filters). Unknown fields are refused. A wrong value is refused with VALIDATION_FAILED naming the field. Reply classes carry only the fields listed in the LLD; no face image, template or vector.<br>Steps (from the LLD steps table):<br>1. Validate from, to, gate; dates are IST days [AC-SEC-TEN-03-04]<br>LLD note: from, to (IST days), gate. |
| Depends on | ST-TEN01-003-BE-02, Reuse shared validation (EPIC-SEC-01), ST-TEN01-003-BE-13 (the tests of the story, written first) |
| Test first | TC-TEN01-003-{P01-P07} in `backend/tests/api/test_kpis.py` {blue}(Suggested name){/blue}; TC-TEN01-003-{S04} in `backend/tests/security/test_kpis_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table "What happens (kpis_router.get_kpis, DashboardStateService.state_of)" (slice 6.3 Slice C - Console tiles and series) |
| OWASP | A03 · AC-SEC-TEN-03-04 · Wrong period, gate, step or range refused naming the field; no data returned |
| Prevention checks | Date rule: day and week limits use the shared IST day helper; a test with the clock at 23:00 local time (supporting test) |
| Done when | the tests named in Test first pass; the security test `S04` of `AC-SEC-TEN-03-04` passes, and `@owasp A03 AC-SEC-TEN-03-04` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-003-BE-09 KpisReplySchema (schema)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/monitoring/kpis_reply_schema.py` - New |
| Classes and methods | KpisReplySchema |
| What to do | Create the request or reply class(es) `KpisReplySchema` (KpisReplySchema). Unknown fields are refused. A wrong value is refused with VALIDATION_FAILED naming the field. Reply classes carry only the fields listed in the LLD; no face image, template or vector.<br>LLD note: checks, spoofs_blocked, refused, refused_percent, latency_p95_ms, target, has_data, tenant_status, gates, data_to. |
| Depends on | ST-TEN01-003-BE-13 (the tests of the story, written first) |
| Test first | TC-TEN01-003-{P01-P07} in `backend/tests/api/test_kpis.py` {blue}(Suggested name){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3, file table row ST-TEN01-003-BE-09 (Slice C - Console tiles and series) |
| Prevention checks | Date rule: day and week limits use the shared IST day helper; a test with the clock at 23:00 local time (supporting test) |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-003-BE-10 DashboardStateService.state_of (service)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/services/dashboard_state_service.py` - New |
| Classes and methods | DashboardStateService.state_of |
| What to do | Create `DashboardStateService` (DashboardStateService.state_of). Follow the steps below in order. Keep the file under 250 lines and every method under 30 lines.<br>Steps (from the LLD steps table):<br>1. Guard: session and role (Tenant Admin or Viewer); platform roles, ended or idle sessions refused (401 or 403, logged) [AC-SEC-TEN-03-02, 03, 09]<br>2. Validate from, to, gate; dates are IST days [AC-SEC-TEN-03-04]<br>3. Gate must be a group of the tenant [AC-SEC-TEN-03-01]<br>4. Sum the roll-ups: checks, spoofs blocked, refused with share, p95 against the target [AC-TEN-03-01]<br>5. Add tenant status, gate list, has_data and data_to [AC-TEN-03-10, 11, 14]<br>6. Shape: counts, shares, times only [AC-SEC-TEN-03-06]<br>LLD note: Tenant status, gate list, has_data, data_to for the tiles reply. |
| Depends on | ST-TEN01-001-BE-07, ST-TEN01-001-BE-06, ST-TEN01-003-BE-02, Reuse session and role guard (EPIC-SEC-01), ST-TEN01-003-BE-13 (the tests of the story, written first) |
| Test first | TC-TEN01-003-{J01-J07} in `backend/libs/telemetry/services/test_dashboard_state_service.py` (beside the code); TC-TEN01-003-{S01-S03} in `backend/tests/security/test_kpis_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table "What happens (kpis_router.get_kpis, DashboardStateService.state_of)" (slice 6.3 Slice C - Console tiles and series) |
| OWASP | A01 · AC-SEC-TEN-03-01 · Gate must be a group of the tenant; A07 · AC-SEC-TEN-03-03 · Guard: session and role (Tenant Admin or Viewer); platform roles, ended or idle sessions refused (401 or 403, logged) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the security test `S01` of `AC-SEC-TEN-03-01`, `S03` of `AC-SEC-TEN-03-03` passes, and `@owasp A01 AC-SEC-TEN-03-01`, `@owasp A07 AC-SEC-TEN-03-03` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-003-BE-11 KpisPresenter.present_kpis (presenter)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/presenters/monitoring/kpis_presenter.py` - New |
| Classes and methods | KpisPresenter.present_kpis, .present_series, .csv_headers |
| What to do | Create `KpisPresenter` (KpisPresenter.present_kpis, .present_series, .csv_headers). It copies only the whitelisted fields to the reply class: counts, shares and times. A field that is not on the list cannot leave.<br>Steps (from the LLD steps table):<br>1. Shape: counts, shares, times only [AC-SEC-TEN-03-06]<br>2. Return the file named from panel, period and gate, with Cache-Control no-store; rate limit answers 429 [AC-SEC-TEN-03-06, 07]<br>LLD note: Whitelist: counts, shares, times. |
| Depends on | ST-TEN01-003-BE-08, ST-TEN01-003-BE-09, ST-TEN01-003-BE-13 (the tests of the story, written first) |
| Test first | TC-TEN01-003-{P01-P07} in `backend/tests/api/test_kpis.py` {blue}(Suggested name){/blue}; TC-TEN01-003-{S05} in `backend/tests/security/test_kpis_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table "What happens (kpis_router.get_kpis, DashboardStateService.state_of)"; 6.4 steps table "What happens (CsvExportService.export_csv)" (slice 6.3 Slice C - Console tiles and series) |
| OWASP | A02 · AC-SEC-TEN-03-06 · Every reply, CSV and roll-up row holds only counts, shares and times; no image, template or employee name |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the security test `S05` of `AC-SEC-TEN-03-06` passes, and `@owasp A02 AC-SEC-TEN-03-06` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-003-BE-12 get_kpis_services (wiring)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/dependencies/monitoring_dependency.py` - New |
| Classes and methods | get_kpis_services |
| What to do | Create the wiring function(s) `get_kpis_services` (get_kpis_services). Thin: build the services, apply the platform guards (tenant, role, rate limit). No business rule here.<br>LLD note: Wiring; uses the tenant dependency, role guard, rate limit of EPIC-SEC-01. |
| Depends on | ST-TEN01-003-BE-10, ST-TEN01-003-BE-13 (the tests of the story, written first) |
| Test first | TC-TEN01-003-{P01-P07} in `backend/tests/api/test_kpis.py` {blue}(Suggested name){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3, file table row ST-TEN01-003-BE-12 (Slice C - Console tiles and series) |
| Prevention checks | Branch table: 401, 403, 404, 409 or 429, 5xx, network and late call each have one test (supporting tests that carry the story); guards answer with the standard body |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-003-BE-13 kpis_router.get_kpis (router)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/monitoring/kpis_router.py` - New |
| Classes and methods | kpis_router.get_kpis, kpis_router.get_kpi_series (JSON or CSV by format) |
| What to do | Add the handler(s) `kpis_router` (kpis_router.get_kpis, kpis_router.get_kpi_series (JSON or CSV by format)). Thin: guard, schema, one service call, presenter. No repository or database import in the router (rule B4). Add the route to the hostile-input sweep and to the company-scope manifest.<br>Steps (from the LLD steps table):<br>1. Guard: session and role (Tenant Admin or Viewer); platform roles, ended or idle sessions refused (401 or 403, logged) [AC-SEC-TEN-03-02, 03, 09]<br>2. Validate from, to, gate; dates are IST days [AC-SEC-TEN-03-04]<br>3. Gate must be a group of the tenant [AC-SEC-TEN-03-01]<br>4. Sum the roll-ups: checks, spoofs blocked, refused with share, p95 against the target [AC-TEN-03-01]<br>5. Add tenant status, gate list, has_data and data_to [AC-TEN-03-10, 11, 14]<br>6. Shape: counts, shares, times only [AC-SEC-TEN-03-06]<br>LLD note: Prefix /kpis. dashboard_router.py (stub, prefix /dashboard) is kept for EPIC-TEN-10. |
| Depends on | ST-TEN01-003-BE-11, ST-TEN01-003-BE-08, ST-TEN01-003-BE-10, ST-TEN01-003-BE-02, ST-TEN01-003-BE-09, ST-TEN01-003-BE-12, Reuse RolePermissionPolicy (EPIC-SEC-01), Reuse session and role guard (EPIC-SEC-01) |
| Test first | Write all of these first (this card closes the story's tests): TC-TEN01-003-{J01-J07} in the unit tests beside the code: `backend/libs/telemetry/policies/test_telemetry_period_policy.py`, `backend/libs/telemetry/services/test_dashboard_state_service.py`; TC-TEN01-003-{P01-P07} in `backend/tests/api/test_kpis.py` {blue}(Suggested name){/blue}; TC-TEN01-003-{S01-S06} in `backend/tests/security/test_kpis_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table "What happens (kpis_router.get_kpis, DashboardStateService.state_of)" (slice 6.3 Slice C - Console tiles and series) |
| OWASP | A01 · AC-SEC-TEN-03-02 · No valid sign-in or expired: refused with the standard error, no figure, security log entry; A01 · AC-SEC-TEN-03-09 · Platform roles (10001, 10002) are refused on the tenant routes |
| Prevention checks | Branch table: 400 TC-TEN01-003-S04; 401 TC-TEN01-003-S02; 403 TC-TEN01-003-S06; 404 TC-TEN01-003-S01; 429 supporting test (carries US-TEN01-003); 500 and network: supporting test (standard body, no internal detail).<br>Identifiers in the path: none (period, gate, metric are query values checked by the schema); route added to the hostile-input sweep and the company-scope manifest. |
| Done when | every test case of section 2 passes (20 cases); the security cases run in the security suite and save under `test-results/security/`; the security test `S02` of `AC-SEC-TEN-03-02`, `S06` of `AC-SEC-TEN-03-09` passes, and `@owasp A01 AC-SEC-TEN-03-02`, `@owasp A01 AC-SEC-TEN-03-09` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-003-BE-14 main.py (registration line)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/main.py` - Extend (skeleton stub) |
| Classes and methods | create_app (include kpis_router) |
| What to do | Add the one line that registers create_app (include kpis_router). Nothing else changes in this file.<br>LLD note: One include line. |
| Depends on | ST-TEN01-003-BE-13, ST-TEN01-003-BE-13 (the tests of the story, written first) |
| Test first | TC-TEN01-003-{P01-P07} in `backend/tests/api/test_kpis.py` {blue}(Suggested name){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3, file table row ST-TEN01-003-BE-14 (Slice C - Console tiles and series) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN01-003-BE-01 | supports the story | none of its own | `backend/libs/telemetry/enums/outcome_group_enum.py` | 6.0 Foundation (shared, thin) |
| ST-TEN01-003-BE-02 | AC-US-TEN01-003-01, AC-US-TEN01-003-02, AC-US-TEN01-003-03, AC-US-TEN01-003-04, AC-US-TEN01-003-05, AC-US-TEN01-003-06, AC-US-TEN01-003-07 | TC-TEN01-003-{J01-J07, P01-P07} | `backend/libs/telemetry/policies/telemetry_period_policy.py` | 6.0 Foundation (shared, thin) |
| ST-TEN01-003-BE-03 | supports the story | none of its own | `backend/config/telemetry.py` | 6.0 Foundation (shared, thin) |
| ST-TEN01-003-BE-04 | supports the story | none of its own | `backend/libs/telemetry/errors/invalid_range_exception.py` | 6.0 Foundation (shared, thin) |
| ST-TEN01-003-BE-05 | supports the story | none of its own | `backend/libs/telemetry/errors/range_too_long_exception.py` | 6.0 Foundation (shared, thin) |
| ST-TEN01-003-BE-06 | supports the story | none of its own | `backend/libs/telemetry/ports/tenant_status_port.py` | 6.0 Foundation (shared, thin) |
| ST-TEN01-003-BE-07 | AC-US-TEN01-003-01, AC-US-TEN01-003-02, AC-US-TEN01-003-03, AC-US-TEN01-003-04, AC-US-TEN01-003-05, AC-US-TEN01-003-06, AC-US-TEN01-003-07 | TC-TEN01-003-{J01-J07, P01-P07} | `backend/libs/pipeline/services/dashboard_adapters_service.py` | 6.0 Foundation (shared, thin) |
| ST-TEN01-003-BE-08 | AC-US-TEN01-003-11 | TC-TEN01-003-{S04} | `backend/apps/admin_api/schemas/monitoring/kpis_query_schema.py` | 6.3 Slice C - Console tiles and series |
| ST-TEN01-003-BE-09 | supports the story | none of its own | `backend/apps/admin_api/schemas/monitoring/kpis_reply_schema.py` | 6.3 Slice C - Console tiles and series |
| ST-TEN01-003-BE-10 | AC-US-TEN01-003-01, AC-US-TEN01-003-02, AC-US-TEN01-003-03, AC-US-TEN01-003-04, AC-US-TEN01-003-05, AC-US-TEN01-003-06, AC-US-TEN01-003-07, AC-US-TEN01-003-08, AC-US-TEN01-003-10 | TC-TEN01-003-{J01-J07, P01-P07, S01-S03} | `backend/libs/telemetry/services/dashboard_state_service.py` | 6.3 Slice C - Console tiles and series |
| ST-TEN01-003-BE-11 | AC-US-TEN01-003-12 | TC-TEN01-003-{S05} | `backend/apps/admin_api/presenters/monitoring/kpis_presenter.py` | 6.3 Slice C - Console tiles and series |
| ST-TEN01-003-BE-12 | supports the story | none of its own | `backend/apps/admin_api/dependencies/monitoring_dependency.py` | 6.3 Slice C - Console tiles and series |
| ST-TEN01-003-BE-13 | AC-US-TEN01-003-01, AC-US-TEN01-003-02, AC-US-TEN01-003-03, AC-US-TEN01-003-04, AC-US-TEN01-003-05, AC-US-TEN01-003-06, AC-US-TEN01-003-07, AC-US-TEN01-003-09, AC-US-TEN01-003-13 | TC-TEN01-003-{J01-J07, P01-P07, S02-S06} | `backend/apps/admin_api/routers/monitoring/kpis_router.py` | 6.3 Slice C - Console tiles and series |
| ST-TEN01-003-BE-14 | supports the story | none of its own | `backend/apps/admin_api/main.py` | 6.3 Slice C - Console tiles and series |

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
| 1 | ST-TEN01-003-BE-03: LLD has max_range_days 92 and export_per_minute only; the register value (DR-18) is written in the card | {blue}Follow the register; LLD v0.2 folds it in{/blue} | Register applies |
| 2 | `kpis_router.py` is one file with three cards (003-BE-13, 004-BE-03, 005-BE-02) and `dashboard_router.py` stays for EPIC-TEN-10 | {blue}Build the three handlers in the order of the work order; one pull request per card, same file.{/blue} | Open |
| 3 | The LLD security table (7a) names no card of this story for: AC-SEC-TEN-03-01 (on ST-TEN01-003-BE-10); AC-SEC-TEN-03-03 (on ST-TEN01-003-BE-10). The OWASP row is put on the card where the LLD steps table names the control (or on the card that closes the tests) | {blue}Confirm the card, or move the row in LLD v0.2{/blue} | Open |
| 4 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 5 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
