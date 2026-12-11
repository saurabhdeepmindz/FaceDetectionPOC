# LLD EPIC-TEN-01 Tenant dashboard

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026


## 1. Purpose, scope and status

This LLD turns EPIC-TEN-01 into files, classes, methods and reserved sub-task ids. It covers the Tenant Dashboard TEN-03 (IA 02, landing page of the tenant console): tiles, outcome mix, refusals by reason, response time, the other FR-024.3 panels, graph and table views, CSV export of each table, the roll-up of the check log, the states no data yet, tenant suspended and Viewer, and the allowance meter that shows the figure owned by EPIC-TEN-08.

| Item | Count or value |
|---|---|
| Stories | 18 (BE 5, FE 10, INT 3: roll-up 006, usage stand-in 007, security pack 018) |
| Contracts | 6: 5 owned here (C-TEN01-01 to C-TEN01-05); 1 reference-only (C-TEN01-06, owned by EPIC-TEN-08 C-TEN08-01) |
| Screens and states | 1 screen, 4 HF states (main, table-view, no-data-yet, tenant-suspended) plus the Viewer variant |
| Slices | 9 (6.0 foundation, then 6.1 to 6.8) |
| Reserved sub-tasks | 87 (one per file row) |
| Sources | Epic v0.1, stories v0.1, HLD v0.9 with annexes C, D and G, security baseline v0.1, project structure v0.2 |
| Status | Draft for review. Blue text is Suggested - to confirm. |

The letter J in the test plan means a back-end unit test (written with pytest). Other letters: P API, E end-to-end, C contract, S security, V front-end unit (Vitest), UX one case per screen state.


## 2. Approach in plain words

- Reuse first. Guards, tenant scope, validation, rate limit, audit and the standard error body come from EPIC-SEC-01. The CSV safe-text helper comes from EPIC-PLT-03. The usage figure comes from EPIC-TEN-08. Nothing is rebuilt here.
- Two ways in to the same figures. Integrators read `GET /v1/telemetry/summary` and `/series` with a key (recognition_api). The console reads `GET /admin/v1/kpis` and `/kpis/series` with a session (admin_api). Both call the same `SummaryService` and `SeriesService`; only the guard differs (open point 4).
- Thin routers: guard, schema, one service call. All figures are read from hourly roll-ups of the tenant; no query ever touches the raw check log except the roll-up job.
- One owner per contract: 5 here; the usage read is reference-only (EPIC-TEN-08 owns it).
- The metric is an allowed list of eight names; a name is mapped to one fixed repository query and never put into SQL as text.
- The tenant comes from the key or the session, never from the request; a gate id is checked against the tenant own groups.
- {blue}Percentiles from hourly roll-ups: a p95 cannot be made from sums. The roll-up keeps a latency histogram per hour (fixed bucket edges in settings) and the p95 is read from the merged histogram (open point 1).{/blue}
- Assume, never block. The usage figure, the accuracy panels, the tenant status and the gate list are reached through ports or links with stand-ins (section 8).


## 3. Reuse and change register

| Item | Platform or domain | Action | Where | Note |
|---|---|---|---|---|
| api_key_dependency, tenant_dependency, rate_limit_dependency (device API) | Platform (EPIC-SEC-01) | Reuse | apps/recognition_api/dependencies | Guard of C-TEN01-01 and 02 |
| Session and role guard of admin_api (Tenant Admin, Viewer; platform roles refused) | Platform (EPIC-SEC-01) | Reuse | apps/admin_api/dependencies | Wired in monitoring_dependency.py |
| TenantScopeService, RolePermissionPolicy, SessionAuthenticationService, RateLimitService, AuditService, shared validation, standard failure body, security log | Platform (EPIC-SEC-01) | Reuse | libs/access, libs/cache, libs/audit, libs/common | No change |
| CsvSafeTextService | Platform (libs/common), built by EPIC-PLT-03 | Reuse | libs/common/services | Stand-in: a local safe_cell function until it exists |
| MeterBar, EmptyState, istDay, ports of the HF stylesheet | Platform front end, built by EPIC-PLT-03 first | Reuse | components/ui, components/console, lib | New here only if absent |
| TenantShell, SideMenu, TopBar | Platform front end | Reuse | components/layout | Not built here |
| summary_router.py | Domain recognition_api | Extend (skeleton stub) | routers/telemetry | Add the GET handler |
| series_router.py | Domain recognition_api | New | routers/telemetry | logs_router.py is not touched (EPIC-TEN-07) |
| kpis_router.py | Domain admin_api | New | routers/monitoring | dashboard_router.py (stub) is kept for EPIC-TEN-10; the path is /kpis |
| libs/telemetry (models, repositories, services, policies, ports, errors, enums) | Domain | New (only __init__.py exists) | libs/telemetry | Public door extended |
| TenantStatusAdapter, GateDirectoryAdapter | Core (libs/pipeline) | New | libs/pipeline/services | Fill the ports from libs/tenants and libs/sites |
| CheckRollupTask | Domain scheduler | New | apps/scheduler/tasks | 9c names it usage_rollup_task; that name is EPIC-PLT-03 job |
| features/monitoring (dashboard), features/usage AllowanceMeter | Domain front end | New components in existing feature folders | frontend/src/features | AllowanceMeter is shared with EPIC-TEN-08 |
| Annex C check_rollups | Data | New table and columns (latency histogram, step sums, state row) | migrations | Group 0005 |


## 4. Architecture


### 4.1 Back end

```mermaid
flowchart LR
  LOG[(verification_logs EPIC-API-02)] --> CLP[CheckLogReaderPort]
  JOB[scheduler CheckRollupTask] --> RS[CheckRollupService]
  RS --> CLP
  RS --> RR[(check_rollups)]
  RS --> ST[(check_rollup_state)]
  INT[Integrator with key] --> SR[summary_router and series_router]
  UI[Console TEN-03] --> KR[kpis_router]
  SR --> G1[Key guard EPIC-SEC-01]
  KR --> G2[Session and role guard EPIC-SEC-01]
  SR --> SS[SummaryService and SeriesService]
  KR --> SS
  KR --> CE[CsvExportService]
  KR --> DS[DashboardStateService]
  SS --> GS[GateScopeService]
  GS --> GP[GateDirectoryPort]
  DS --> TP[TenantStatusPort]
  SS --> RR
  DS --> RR
  CE --> SS
  CE --> CS[CsvSafeTextService EPIC-PLT-03]
  CE --> AUD[AuditService EPIC-SEC-01]
  GP --> AD[Adapters in libs/pipeline]
  TP --> AD
```


### 4.2 Status of the roll-up job

```mermaid
stateDiagram-v2
  [*] --> Idle
  Idle --> Running: every minute
  Running --> Done: hours upserted, complete_up_to written
  Running --> Failed: error, transaction undone
  Failed --> Idle: next run continues from last good time
  Done --> Idle
  Idle --> Rebuilding: rebuild command
  Rebuilding --> Done: one transaction commits
  Rebuilding --> Failed: rollback
```


### 4.3 Status of the dashboard page

```mermaid
stateDiagram-v2
  [*] --> Loading
  Loading --> Main: has_data true
  Loading --> NoDataYet: has_data false
  Loading --> Unauthorised: 401 or idle over 15 minutes
  Loading --> Failed: other error, standard message
  Main --> TableView: Graph or Table switch
  TableView --> Main: switch back
  Main --> Loading: period or gate changed
  Main --> Suspended: tenant_status suspended (banner added, figures stay)
  Suspended --> Main: reactivated at next load
  Unauthorised --> [*]: go to sign-in
```


### 4.4 Front end folders

```mermaid
flowchart TB
  A1["app/tenant/dashboard/page.tsx"] --> RT[DashboardRoute] --> PG[DashboardPage]
  PG --> KT[KpiTiles]
  PG --> PF[PeriodGateFilter]
  PG --> PN[PanelCard: OutcomeMixDonut, RefusalsByReasonList, ResponseTimeLineChart and four more]
  PN --> SW[GraphTableSwitch, SeriesTable, ExportCsvButton]
  PG --> AM[AllowanceMeter features/usage]
  PG --> ST[NoDataYetPanel, SuspendedBanner, ViewerNote]
  RT --> HK[useDashboardKpis, useTelemetrySeries, useSeriesExport] --> SV[telemetry.service.ts] --> API[lib/api-client.ts]
```


## 5. Data

Tables are in HLD Annex C: check_rollups, verification_logs (read by the job only), tenants, groups, admin_audit_log; usage_monthly is read through EPIC-TEN-08. The schema is not repeated. Suggested additions to check_rollups: latency count and sum, a latency histogram and step sums (jsonb), plus a one-row state table.

| Story | Table or record | Read / write | Columns or note |
|---|---|---|---|
| US-TEN01-001 | check_rollups | read | hourly roll-ups of the tenant |
| US-TEN01-002 | check_rollups | read |  |
| US-TEN01-003 | check_rollups | read |  |
| US-TEN01-003 | tenants | read | status |
| US-TEN01-003 | groups | read | names of gates |
| US-TEN01-004 | check_rollups | read |  |
| US-TEN01-005 | check_rollups | read |  |
| US-TEN01-005 | audit_log | write | export entry |
| US-TEN01-006 | check_rollups | write | hour, tenant, gate, outcome, reason, latency sums and counts |
| US-TEN01-006 | check log | read |  |
| US-TEN01-007 | usage_monthly | read (through the EPIC-TEN-08 service) |  |
| US-TEN01-018 | audit_log | read in the test |  |


## 6. Slices


### 6.0 Foundation (shared, thin)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-TEN01-002-BE-01 | `backend/libs/telemetry/enums/metric_name_enum.py` | New | MetricName (CHECKS, OUTCOME, REASON, LATENCY_AVG, LATENCY_P95, STEP_TIME, THROUGHPUT, ERRORS) | US-TEN01-002 | C-TEN01-02, C-TEN01-04 | The eight allowed metric names; never put into a query as text. |
| ST-TEN01-003-BE-01 | `backend/libs/telemetry/enums/outcome_group_enum.py` | New | OutcomeGroup (VERIFIED, SPOOF_BLOCKED, PASSERS_BY_FILTERED, NO_MATCH) | US-TEN01-003 | C-TEN01-03 | Shares of the outcome mix add up to 100%. |
| ST-TEN01-002-BE-02 | `backend/libs/telemetry/policies/metric_catalog_policy.py` | New | MetricCatalogPolicy.require_allowed | US-TEN01-002 | C-TEN01-02, C-TEN01-04 | Unknown metric: 400 naming metric. |
| ST-TEN01-003-BE-02 | `backend/libs/telemetry/policies/telemetry_period_policy.py` | New | TelemetryPeriodPolicy.check | US-TEN01-003 | C-TEN01-03 | Real dates, from <= to, not in the future, within the longest range. |
| ST-TEN01-003-BE-03 | `backend/config/telemetry.py` | New | TelemetryLimitsSettings (max_range_days, export_per_minute, latency_target_ms, latency_hist_edges_ms) | US-TEN01-003 | C-TEN01-03 | B12. Suggested values: 92 days (3 months of log), 250 ms target. |
| ST-TEN01-002-BE-03 | `backend/libs/telemetry/errors/unknown_metric_exception.py` | New | UnknownMetricException | US-TEN01-002 | C-TEN01-02 | 400 VALIDATION_FAILED naming metric. |
| ST-TEN01-003-BE-04 | `backend/libs/telemetry/errors/invalid_range_exception.py` | New | InvalidRangeException | US-TEN01-003 | C-TEN01-03 | 400 naming from or to. |
| ST-TEN01-003-BE-05 | `backend/libs/telemetry/errors/range_too_long_exception.py` | New | RangeTooLongException | US-TEN01-003 | C-TEN01-03 | 400 or 429 with the stated limit. |
| ST-TEN01-001-BE-01 | `backend/libs/telemetry/errors/gate_not_found_exception.py` | New | GateNotFoundException | US-TEN01-001 | C-TEN01-01 | 404 NOT_FOUND for a gate of another tenant. |
| ST-TEN01-003-BE-06 | `backend/libs/telemetry/ports/tenant_status_port.py` | New | TenantStatusPort.status_of | US-TEN01-003 | C-TEN01-03 | Suspended flag of EPIC-PLT-01; stand-in always active. |
| ST-TEN01-001-BE-02 | `backend/libs/telemetry/ports/gate_directory_port.py` | New | GateDirectoryPort.list_gates, GateDirectoryPort.has_gate | US-TEN01-001 | C-TEN01-01, C-TEN01-03 | A gate is a group (suggested, B-04); libs/sites fills it. |
| ST-TEN01-006-BE-01 | `backend/libs/telemetry/ports/check_log_reader_port.py` | New | CheckLogReaderPort.read_since | US-TEN01-006 | - | Read of verification_logs owned by EPIC-API-02 and EPIC-API-06; stand-in fake. |
| ST-TEN01-003-BE-07 | `backend/libs/pipeline/services/dashboard_adapters_service.py` | New (core layer fills ports, structure 2.3) | TenantStatusAdapter.status_of, GateDirectoryAdapter.list_gates, GateDirectoryAdapter.has_gate | US-TEN01-003 | C-TEN01-03 | Reads libs/tenants and libs/sites through their public doors. |
| ST-TEN01-001-BE-03 | `backend/libs/telemetry/__init__.py` | Extend (exists, empty) | __all__ (public door) | US-TEN01-001 | - | B17. |
| ST-TEN01-008-FE-01 | `frontend/tokens/ and frontend/src/styles/ (port of hf-tokens.css, hf-ui.css of 03-Tenant-Admin)` | New (IA 02, ported once) | design tokens, base styles | US-TEN01-008 | - | Source: docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/assets. |
| ST-TEN01-008-FE-02 | `frontend/src/components/layout/TenantShell/TenantShell.tsx` | Reuse (shell of EPIC-LGN-01 or EPIC-TEN-02) | TenantShell, SideMenu, TopBar | US-TEN01-008 | - | The HF frame; the dashboard is the landing page after sign-in. |
| ST-TEN01-014-FE-01 | `frontend/src/components/console/EmptyState/EmptyState.tsx` | Reuse (built by EPIC-PLT-03; new if absent) | EmptyState | US-TEN01-014 | - |  |
| ST-TEN01-016-FE-01 | `frontend/src/components/ui/MeterBar/MeterBar.tsx` | Reuse (built by EPIC-PLT-03; new if absent) | MeterBar | US-TEN01-016 | - |  |
| ST-TEN01-008-FE-03 | `frontend/src/constants/addressMap.ts` | Extend if present | ROUTES.dashboard (/dashboard), ROUTES.apiKeys link | US-TEN01-008 | - | F18. |
| ST-TEN01-008-FE-04 | `frontend/src/lib/istDay.ts` | Reuse (EPIC-PLT-03; extend with week) | istDay, istWeekStart, istMonthStart | US-TEN01-008 | - | Period presets are IST days. |

HF fidelity (once for IA 02): stylesheet port from `hf-tokens.css` and `hf-ui.css` of 03-Tenant-Admin; frame component TenantShell. The pseudo-code header of every front-end file carries `@hf TEN-03`.


### 6.1 Slice A - Check roll-up (US-TEN01-006, back end)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-TEN01-006-BE-02 | `backend/libs/telemetry/models/check_rollup_model.py` | New | CheckRollupModel | US-TEN01-006 | - | Key (tenant_id, hour, group_id, endpoint, outcome, reason_code, liveness_tier); counts, latency count and sum, latency histogram, step sums. |
| ST-TEN01-006-BE-03 | `backend/libs/telemetry/models/check_rollup_state_model.py` | New | CheckRollupStateModel | US-TEN01-006 | - | One row: complete_up_to (the data to time). |
| ST-TEN01-006-BE-04 | `backend/migrations/versions/<rev>_check_rollups.py` | New (Annex C group 0005; shared with EPIC-API-06) | upgrade, downgrade | US-TEN01-006 | - | Create check_rollups and the state row, tenant index (tenant_id, hour desc), row-level security. |
| ST-TEN01-006-BE-05 | `backend/libs/telemetry/repositories/check_rollup/contract.py` | New | CheckRollupRepository (Protocol): upsert_hours, sum_range, series, has_any | US-TEN01-006 | - |  |
| ST-TEN01-006-BE-06 | `backend/libs/telemetry/repositories/check_rollup/database.py` | New | DatabaseCheckRollupRepository.upsert_hours, .sum_range, .series, .has_any | US-TEN01-006 | C-TEN01-01 to 05 | Every method takes the tenant from TenantScopeService; filter plus row-level security. One fixed query per metric (allowed list). |
| ST-TEN01-006-BE-07 | `backend/libs/telemetry/repositories/check_rollup_state/contract.py` | New | CheckRollupStateRepository (Protocol): read, write | US-TEN01-006 | - | database.py and __init__.py in the same folder. |
| ST-TEN01-006-BE-08 | `backend/libs/telemetry/services/check_rollup_service.py` | New | CheckRollupService.roll_up, CheckRollupService.rebuild | US-TEN01-006 | - | test_check_rollup_service.py beside. |
| ST-TEN01-006-BE-09 | `backend/apps/scheduler/tasks/check_rollup_task.py` | New (9c calls it usage_rollup_task; renamed) | CheckRollupTask.run, CheckRollupTask.rebuild | US-TEN01-006 | - | Every minute (HLD 20.4). |
| ST-TEN01-006-BE-10 | `backend/apps/scheduler/main.py` | Extend (skeleton stub; shared with EPIC-PLT-03) | main (register the job) | US-TEN01-006 | - | One registration line. |
| ST-TEN01-006-IN-01 | `backend/tests/api/test_check_rollup.py` | New | TestCheckRollup.test_sum_equals_log, .test_failure_keeps_earlier_rollups, .test_new_code_without_change, .test_rebuild_rollback | US-TEN01-006 | - | Fixed clock around hour and day boundaries. |

| Step | What happens (CheckRollupService.roll_up) | Calls | Control |
|---|---|---|---|
| 1 | Read the last good complete_up_to | CheckRollupStateRepository.read | Failure keeps earlier roll-ups |
| 2 | Read log rows after it, already grouped by hour, gate, endpoint, outcome, reason, tier, with counts and latency histogram | CheckLogReaderPort.read_since | Counts and times only; no image, template or name |
| 3 | Upsert the hourly rows (add to the hour that is still open) | DatabaseCheckRollupRepository.upsert_hours | Tenant on every row; row-level security |
| 4 | Write the new complete_up_to in the same transaction | CheckRollupStateRepository.write | One transaction; rollback test |
| 5 | A new reason code appears as its own row without a code change | - | Annex D.5 |
| 6 | rebuild: delete and recompute the hours of a range from the log in one transaction | CheckRollupService.rebuild | Roll-ups older than the log (3 months) are kept |

Hour and day boundaries use the IST helper `ClockService` of EPIC-PLT-03 with a fixed-clock test.


### 6.2 Slice B - Integrator summary and series (US-TEN01-001, 002, back end)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-TEN01-001-BE-04 | `backend/apps/recognition_api/schemas/telemetry/summary_query_schema.py` | New (reuses EPIC-SEC-01 shared validation) | SummaryQuerySchema.validate_filters | US-TEN01-001 | C-TEN01-01 | period, optional gate. |
| ST-TEN01-001-BE-05 | `backend/apps/recognition_api/schemas/telemetry/summary_reply_schema.py` | New | SummaryReplySchema | US-TEN01-001 | C-TEN01-01 | checks, matched, refused, spoofs_blocked, roaming_filtered, latency figures, data_to. |
| ST-TEN01-002-BE-04 | `backend/apps/recognition_api/schemas/telemetry/series_query_schema.py` | New | SeriesQuerySchema.validate_filters | US-TEN01-002 | C-TEN01-02 | metric, from, to, gate, step. |
| ST-TEN01-002-BE-05 | `backend/apps/recognition_api/schemas/telemetry/series_reply_schema.py` | New | SeriesReplySchema | US-TEN01-002 | C-TEN01-02 | points. |
| ST-TEN01-001-BE-06 | `backend/libs/telemetry/services/gate_scope_service.py` | New | GateScopeService.require_gate | US-TEN01-001 | C-TEN01-01, C-TEN01-03 | Gate id checked against the tenant own groups; others are 404. |
| ST-TEN01-001-BE-07 | `backend/libs/telemetry/services/summary_service.py` | New | SummaryService.summary | US-TEN01-001 | C-TEN01-01, C-TEN01-03 | test_summary_service.py beside. |
| ST-TEN01-002-BE-06 | `backend/libs/telemetry/services/series_service.py` | New | SeriesService.series | US-TEN01-002 | C-TEN01-02, C-TEN01-04 | test_series_service.py beside; dispatches by MetricName. |
| ST-TEN01-002-BE-07 | `backend/libs/telemetry/services/series_point_builder_service.py` | New | SeriesPointBuilder.build_counts, .build_outcome, .build_reason, .build_latency, .build_step_time | US-TEN01-002 | C-TEN01-02, C-TEN01-04 | Split from SeriesService to stay under 250 lines and 30 lines a method. |
| ST-TEN01-001-BE-08 | `backend/apps/recognition_api/presenters/telemetry_presenter.py` | New | TelemetryPresenter.present_summary, .present_series | US-TEN01-001 | C-TEN01-01, C-TEN01-02 | Counts, shares, times only. |
| ST-TEN01-001-BE-09 | `backend/apps/recognition_api/dependencies/telemetry_dependency.py` | New | get_summary_service, get_series_service | US-TEN01-001 | C-TEN01-01, C-TEN01-02 | Wiring; uses api_key_dependency, tenant_dependency, rate_limit_dependency of EPIC-SEC-01 and the admin-scope check. |
| ST-TEN01-001-BE-10 | `backend/apps/recognition_api/routers/telemetry/summary_router.py` | Extend (skeleton stub) | summary_router.get_summary | US-TEN01-001 | C-TEN01-01 | Thin. Key with admin scope; tenant from the key. |
| ST-TEN01-002-BE-08 | `backend/apps/recognition_api/routers/telemetry/series_router.py` | New | series_router.get_series | US-TEN01-002 | C-TEN01-02 | Annex D.3 lists format=csv here; the console CSV is C-TEN01-05 (open point 4). |

| Step | What happens (SummaryService.summary and SeriesService.series) | Calls | Control |
|---|---|---|---|
| 1 | Guard: key and admin scope; tenant from the key (a revoked key is 401, a small scope is 403, audited) | Reuse api_key_dependency, tenant_dependency (EPIC-SEC-01) | AC-SEC-TEN-03-01, 02 |
| 2 | Validate period or metric, dates, gate, step against the allowed values and the longest range | SummaryQuerySchema.validate_filters, SeriesQuerySchema.validate_filters, MetricCatalogPolicy.require_allowed | AC-SEC-TEN-03-04 |
| 3 | Check the gate belongs to the tenant (else 404) | GateScopeService.require_gate | AC-SEC-TEN-03-01 |
| 4 | Sum or build points from the roll-ups; outcome shares add up to 100% | DatabaseCheckRollupRepository.sum_range, SeriesPointBuilder.build_outcome | Fixed query per metric |
| 5 | Shape: counts, shares, times only | TelemetryPresenter.present_summary | AC-SEC-TEN-03-06 |
| 6 | Rate limit and range limit answer 429 with Retry-After | Reuse RateLimitService (EPIC-SEC-01), TelemetryPeriodPolicy.check | AC-SEC-TEN-03-07 |


### 6.3 Slice C - Console tiles and series (US-TEN01-003, 004, back end)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-TEN01-003-BE-08 | `backend/apps/admin_api/schemas/monitoring/kpis_query_schema.py` | New (reuses EPIC-SEC-01 shared validation) | KpisQuerySchema.validate_filters | US-TEN01-003 | C-TEN01-03 | from, to (IST days), gate. |
| ST-TEN01-003-BE-09 | `backend/apps/admin_api/schemas/monitoring/kpis_reply_schema.py` | New | KpisReplySchema | US-TEN01-003 | C-TEN01-03 | checks, spoofs_blocked, refused, refused_percent, latency_p95_ms, target, has_data, tenant_status, gates, data_to. |
| ST-TEN01-004-BE-01 | `backend/apps/admin_api/schemas/monitoring/kpi_series_query_schema.py` | New | KpiSeriesQuerySchema.validate_filters | US-TEN01-004 | C-TEN01-04, C-TEN01-05 | metric, from, to, gate, step, format. |
| ST-TEN01-004-BE-02 | `backend/apps/admin_api/schemas/monitoring/kpi_series_reply_schema.py` | New | KpiSeriesReplySchema | US-TEN01-004 | C-TEN01-04 | metric, step, points, data_to. |
| ST-TEN01-003-BE-10 | `backend/libs/telemetry/services/dashboard_state_service.py` | New | DashboardStateService.state_of | US-TEN01-003 | C-TEN01-03 | Tenant status, gate list, has_data, data_to for the tiles reply. |
| ST-TEN01-003-BE-11 | `backend/apps/admin_api/presenters/monitoring/kpis_presenter.py` | New | KpisPresenter.present_kpis, .present_series, .csv_headers | US-TEN01-003 | C-TEN01-03 to 05 | Whitelist: counts, shares, times. |
| ST-TEN01-003-BE-12 | `backend/apps/admin_api/dependencies/monitoring_dependency.py` | New | get_kpis_services | US-TEN01-003 | C-TEN01-03 | Wiring; uses the tenant dependency, role guard, rate limit of EPIC-SEC-01. |
| ST-TEN01-003-BE-13 | `backend/apps/admin_api/routers/monitoring/kpis_router.py` | New | kpis_router.get_kpis, kpis_router.get_kpi_series (JSON or CSV by format) | US-TEN01-003 | C-TEN01-03 to 05 | Prefix /kpis. dashboard_router.py (stub, prefix /dashboard) is kept for EPIC-TEN-10. |
| ST-TEN01-003-BE-14 | `backend/apps/admin_api/main.py` | Extend (skeleton stub) | create_app (include kpis_router) | US-TEN01-003 | C-TEN01-03 | One include line. |
| ST-TEN01-004-BE-03 | `backend/apps/admin_api/routers/monitoring/kpis_router.py` | Same file as the kpis_router row | kpis_router.get_kpi_series (method row) | US-TEN01-004 | C-TEN01-04 | Series route. |

| Step | What happens (kpis_router.get_kpis, DashboardStateService.state_of) | Calls | Control |
|---|---|---|---|
| 1 | Guard: session and role (Tenant Admin or Viewer); platform roles, ended or idle sessions refused (401 or 403, logged) | Reuse session and role guard (EPIC-SEC-01) | AC-SEC-TEN-03-02, 03, 09 |
| 2 | Validate from, to, gate; dates are IST days | KpisQuerySchema.validate_filters, TelemetryPeriodPolicy.check | AC-SEC-TEN-03-04 |
| 3 | Gate must be a group of the tenant | GateScopeService.require_gate | AC-SEC-TEN-03-01 |
| 4 | Sum the roll-ups: checks, spoofs blocked, refused with share, p95 against the target | SummaryService.summary | AC-TEN-03-01 |
| 5 | Add tenant status, gate list, has_data and data_to | DashboardStateService.state_of | AC-TEN-03-10, 11, 14 |
| 6 | Shape: counts, shares, times only | KpisPresenter.present_kpis | AC-SEC-TEN-03-06 |

```mermaid
sequenceDiagram
  participant U as DashboardPage
  participant R as kpis_router.get_kpis
  participant G as Session and role guard
  participant S as SummaryService
  participant D as DashboardStateService
  participant DB as CheckRollupRepository
  U->>R: GET /admin/v1/kpis?from&to&gate
  R->>G: tenant and role from the session
  G-->>R: tenant scope, or 401 or 403 (logged)
  R->>S: summary(scope, from, to, gate)
  S->>DB: sum_range(tenant, from, to, gate)
  R->>D: state_of(scope)
  D-->>R: tenant_status, gates, has_data, data_to
  R-->>U: 200 data via KpisPresenter
```

`kpis_router.get_kpi_series` does the same steps with `KpiSeriesQuerySchema`, `MetricCatalogPolicy.require_allowed` and `SeriesService.series`; one reply feeds the graph and its table.


### 6.4 Slice D - CSV export of a panel (US-TEN01-005, back end)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-TEN01-005-BE-01 | `backend/libs/telemetry/services/csv_export_service.py` | New | CsvExportService.export_csv | US-TEN01-005 | C-TEN01-05 | test_csv_export_service.py beside. Uses CsvSafeTextService (EPIC-PLT-03). |
| ST-TEN01-005-BE-02 | `backend/apps/admin_api/routers/monitoring/kpis_router.py` | Same file as the kpis_router row | kpis_router.get_kpi_series with format=csv (method row) | US-TEN01-005 | C-TEN01-05 | Same path as the series route; one handler, format decides. |
| ST-TEN01-005-BE-03 | `backend/libs/common/services/csv_safe_text_service.py` | Reuse (owned by EPIC-PLT-03; stand-in: local safe_cell function) | CsvSafeTextService.safe_cell (reused) | US-TEN01-005 | C-TEN01-05 | Not built here. |

| Step | What happens (CsvExportService.export_csv) | Calls | Control |
|---|---|---|---|
| 1 | Same session, role and parameter checks as the series call; format must be csv | kpis_router.get_kpi_series | AC-SEC-TEN-03-01, 04 |
| 2 | Read the series of the panel | SeriesService.series |  |
| 3 | Write the header and the rows; a cell starting with = + - or @ is made text | Reuse CsvSafeTextService.safe_cell (EPIC-PLT-03) | AC-SEC-TEN-03-05 |
| 4 | Write the audit entry (who, panel, period, gate, time) in the same unit of work; refuse the export if this fails | Reuse AuditService (EPIC-SEC-01) | AC-SEC-TEN-03-08 |
| 5 | Return the file named from panel, period and gate, with Cache-Control no-store; rate limit answers 429 | KpisPresenter.csv_headers | AC-SEC-TEN-03-06, 07 |

{blue}Empty period: header-only file. A Viewer and a suspended tenant may export (read only).{/blue}


### 6.5 Slice E - Allowance figure (US-TEN01-007, integration)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-TEN01-007-IN-01 | `frontend/src/features/usage/hooks/useTenantUsage.ts` | Reuse (owned by EPIC-TEN-08); stand-in returns no data if the route is missing | useTenantUsage | US-TEN01-007 | C-TEN01-06 | Reference-only contract; the meter hides until the call works. |

The contract C-TEN01-06 is the own-tenant scope of `GET /admin/v1/usage`, owned by EPIC-TEN-08 (C-TEN08-01); this epic only calls it. Until it exists `useTenantUsage` answers "no data" and the meter is hidden, so the rest of the page works. The dashboard never calculates usage.


### 6.6 Slice F - Dashboard page, tiles and filter (US-TEN01-008, front end)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-TEN01-008-FE-05 | `frontend/src/app/(tenant)/dashboard/page.tsx` | New | page (thin) | US-TEN01-008 | C-TEN01-03 | Renders DashboardRoute. |
| ST-TEN01-008-FE-06 | `frontend/src/features/monitoring/components/DashboardRoute/DashboardRoute.tsx` | New | DashboardRoute, DashboardRoute.handleUnauthorised | US-TEN01-008 | C-TEN01-03 | Reads period, gate (and range) from the address; a 401 goes to sign-in. 9c puts DashboardPage in app; F1 moves it to the feature. |
| ST-TEN01-008-FE-07 | `frontend/src/features/monitoring/components/DashboardPage/DashboardPage.tsx` | New | DashboardPage | US-TEN01-008 | C-TEN01-03 | Chooses main, table view, no data, suspended, error from the tiles reply. |
| ST-TEN01-008-FE-08 | `frontend/src/features/monitoring/components/KpiTiles/KpiTiles.tsx` | New | KpiTiles | US-TEN01-008 | C-TEN01-03 | Four tiles; target met or not. |
| ST-TEN01-008-FE-09 | `frontend/src/features/monitoring/components/PeriodGateFilter/PeriodGateFilter.tsx` | New | PeriodGateFilter | US-TEN01-008 | C-TEN01-03 | Today, This week, This month, a date range (suggested); All gates or one. |
| ST-TEN01-008-FE-10 | `frontend/src/features/monitoring/hooks/useDashboardKpis.ts` | New | useDashboardKpis | US-TEN01-008 | C-TEN01-03 | TanStack Query (F8); refetch on load and by a button. |
| ST-TEN01-008-FE-11 | `frontend/src/features/monitoring/hooks/useDashboardFilter.ts` | New | useDashboardFilter | US-TEN01-008 | C-TEN01-03 | Period and gate kept in the address. |
| ST-TEN01-008-FE-12 | `frontend/src/features/monitoring/hooks/monitoring.keys.ts` | New | monitoringKeys | US-TEN01-008 | C-TEN01-03 |  |
| ST-TEN01-008-FE-13 | `frontend/src/features/monitoring/services/telemetry.service.ts` | New | getKpis, getKpiSeries, downloadSeriesCsv | US-TEN01-008 | C-TEN01-03 to 05 | Only file that calls the api-client for these routes. |
| ST-TEN01-008-FE-14 | `frontend/src/features/monitoring/schemas/telemetrySchema.ts` | New | dashboardFilterSchema, kpisReplySchema (zod) | US-TEN01-008 | C-TEN01-03 | Comfort check and reply shape; server decides. |
| ST-TEN01-008-FE-15 | `frontend/src/features/monitoring/types/telemetry.types.ts` | New | KpisReply, SeriesReply, MetricName | US-TEN01-008 | C-TEN01-03 |  |
| ST-TEN01-008-FE-16 | `frontend/src/features/monitoring/utils/periodPresets.ts` | New | buildPeriodPresets | US-TEN01-008 | C-TEN01-03 | Uses src/lib/istDay.ts. |
| ST-TEN01-008-IN-01 | `frontend/tests/e2e/tenant-dashboard.spec.ts` | New | dashboard journeys and UX per state (Playwright) | US-TEN01-008 | C-TEN01-03 to 05 | Also frontend/tests/ux/tenant-dashboard.ux.spec.ts for the four states. |

| HF block | Component that draws it | HF state |
|---|---|---|
| Title, subtitle, month and data to line | DashboardPage | main |
| Period list and gate list | PeriodGateFilter | main, table-view |
| Four tiles: Checks this month, Spoof attempts blocked, Response time p95 against 250 ms, Refused (all reasons) | KpiTiles | main |
| Graph or Table switch | GraphTableSwitch | main, table-view |

Behaviour: the page sends only period and gate; both stay in the address. A 401 or an idle session over 15 minutes goes to sign-in (`DashboardRoute.handleUnauthorised`). Gate and reason names are plain text. A p95 above the target shows "target not met" (wording to confirm).


### 6.7 Slice G - Panels, switch, export and states (US-TEN01-009 to 017, front end)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-TEN01-009-FE-01 | `frontend/src/features/monitoring/components/OutcomeMixDonut/OutcomeMixDonut.tsx` | New | OutcomeMixDonut | US-TEN01-009 | C-TEN01-04 | Verified, passers-by filtered, no match, spoof blocked; contrast AA, light and dark. |
| ST-TEN01-009-FE-02 | `frontend/src/features/monitoring/components/RefusalsByReasonList/RefusalsByReasonList.tsx` | New | RefusalsByReasonList | US-TEN01-009 | C-TEN01-04 | Reason code as plain text. |
| ST-TEN01-009-FE-03 | `frontend/src/features/monitoring/hooks/useTelemetrySeries.ts` | New | useTelemetrySeries | US-TEN01-009 | C-TEN01-04 | One call per metric; graph and table share the reply. |
| ST-TEN01-010-FE-01 | `frontend/src/features/monitoring/components/ResponseTimeLineChart/ResponseTimeLineChart.tsx` | New | ResponseTimeLineChart | US-TEN01-010 | C-TEN01-04 | Average and p95 per hour and the 250 ms target line. |
| ST-TEN01-011-FE-01 | `frontend/src/features/monitoring/components/ChecksOverTimePanel/ChecksOverTimePanel.tsx` | New (panel not drawn in HF) | ChecksOverTimePanel | US-TEN01-011 | C-TEN01-04 |  |
| ST-TEN01-011-FE-02 | `frontend/src/features/monitoring/components/SpoofsByReasonPanel/SpoofsByReasonPanel.tsx` | New (panel not drawn in HF) | SpoofsByReasonPanel | US-TEN01-011 | C-TEN01-04 | metric reason filtered to spoof reasons. |
| ST-TEN01-011-FE-03 | `frontend/src/features/monitoring/components/BusiestMinutePanel/BusiestMinutePanel.tsx` | New (panel not drawn in HF) | BusiestMinutePanel | US-TEN01-011 | C-TEN01-04 | metric throughput. |
| ST-TEN01-011-FE-04 | `frontend/src/features/monitoring/components/ServerErrorsPanel/ServerErrorsPanel.tsx` | New (panel not drawn in HF) | ServerErrorsPanel | US-TEN01-011 | C-TEN01-04 | metric errors. |
| ST-TEN01-012-FE-01 | `frontend/src/features/monitoring/components/PanelCard/PanelCard.tsx` | New | PanelCard.render | US-TEN01-012 | C-TEN01-04 | Frame of every panel: title, graph or table, Export CSV; text as plain text. |
| ST-TEN01-012-FE-02 | `frontend/src/features/monitoring/components/GraphTableSwitch/GraphTableSwitch.tsx` | New | GraphTableSwitch | US-TEN01-012 | C-TEN01-04 | Same reply, no second call. |
| ST-TEN01-012-FE-03 | `frontend/src/features/monitoring/components/SeriesTable/SeriesTable.tsx` | New | SeriesTable | US-TEN01-012 | C-TEN01-04 | Outcome and Share; Hour, Average, p95; Reason code and Share. |
| ST-TEN01-013-FE-01 | `frontend/src/features/monitoring/components/ExportCsvButton/ExportCsvButton.tsx` | New | ExportCsvButton | US-TEN01-013 | C-TEN01-05 | Shows the 429 message with the retry time. |
| ST-TEN01-013-FE-02 | `frontend/src/features/monitoring/hooks/useSeriesExport.ts` | New | useSeriesExport | US-TEN01-013 | C-TEN01-05 |  |
| ST-TEN01-014-FE-02 | `frontend/src/features/monitoring/components/NoDataYetPanel/NoDataYetPanel.tsx` | New | NoDataYetPanel | US-TEN01-014 | C-TEN01-03 | Uses EmptyState; Go to API Keys (EPIC-TEN-05). |
| ST-TEN01-015-FE-01 | `frontend/src/features/monitoring/components/SuspendedBanner/SuspendedBanner.tsx` | New | SuspendedBanner | US-TEN01-015 | C-TEN01-03 | Follows tenant_status. |
| ST-TEN01-016-FE-02 | `frontend/src/features/usage/components/AllowanceMeter/AllowanceMeter.tsx` | New (shared with EPIC-TEN-08) | AllowanceMeter | US-TEN01-016 | C-TEN01-06 | Used of allowance, unit shown (checks); the 80% warning is a suggestion. |
| ST-TEN01-017-FE-01 | `frontend/src/features/monitoring/components/ViewerNote/ViewerNote.tsx` | New | ViewerNote | US-TEN01-017 | C-TEN01-03 | Read-only note, T-D9. |

| HF block | Component that draws it | HF state |
|---|---|---|
| Outcome mix donut | OutcomeMixDonut in PanelCard | main |
| Refusals by reason bars | RefusalsByReasonList in PanelCard | main |
| Response time over time line chart with the 250 ms line | ResponseTimeLineChart in PanelCard | main |
| The three tables (Outcome and Share; Hour, Average, p95; Reason code and Share) | SeriesTable | table-view |
| Export CSV button | ExportCsvButton | main, table-view |
| No checks yet and Go to API Keys | NoDataYetPanel (EmptyState) | no-data-yet |
| This tenant is suspended banner | SuspendedBanner | tenant-suspended |
| Allowance card with meter and 80% note | AllowanceMeter (MeterBar) | main |
| Read only note | ViewerNote | main (Viewer variant) |
| Checks over time, spoofs by reason, busiest minute, server errors (not drawn in HF) | four panels in PanelCard | main (to be drawn) |

```mermaid
sequenceDiagram
  participant P as DashboardPage
  participant H as useTelemetrySeries
  participant S as telemetry.service.ts
  participant API as kpis_router
  P->>H: metric, from, to, gate
  H->>S: getKpiSeries(params)
  S->>API: GET /admin/v1/kpis/series
  API-->>S: points, data_to
  S-->>H: reply
  H-->>P: graph (or table, same reply)
  P->>S: Export CSV (downloadSeriesCsv)
  S->>API: GET /admin/v1/kpis/series?format=csv
  API-->>S: file or 429
```


### 6.8 Slice H - Security test pack (US-TEN01-018, integration)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-TEN01-018-IN-01 | `backend/tests/security/test_dashboard_access.py` | New | TestDashboardAccess.test_tenant_b_ids_refused, .test_no_or_expired_session_refused, .test_idle_session_refused, .test_wrong_values_refused, .test_platform_roles_refused | US-TEN01-018 | C-TEN01-01 to 05 | Role matrix of callers and routes. |

The pack carries no build hours. It calls summary, series, kpis, kpis series and export as tenant A with tenant B identifiers, with no, expired and signed-out sessions, as a platform user, and with wrong values, and checks that no reply holds anything beyond counts, shares and times.


## 7. Contract ownership

| Contract | Route | Owner | Used by stories | Kind |
|---|---|---|---|---|
| C-TEN01-01 | GET `/v1/telemetry/summary` | EPIC-TEN-01 US-TEN01-001 | US-TEN01-001 (owner) | internal |
| C-TEN01-02 | GET `/v1/telemetry/series` | EPIC-TEN-01 US-TEN01-002 | US-TEN01-002 (owner) | internal |
| C-TEN01-03 | GET `/admin/v1/kpis` | EPIC-TEN-01 US-TEN01-003 | US-TEN01-003 (owner), US-TEN01-008, US-TEN01-014, US-TEN01-015, US-TEN01-017 | public |
| C-TEN01-04 | GET `/admin/v1/kpis/series` | EPIC-TEN-01 US-TEN01-004 | US-TEN01-004 (owner), US-TEN01-009, US-TEN01-010, US-TEN01-011, US-TEN01-012 | public |
| C-TEN01-05 | GET `/admin/v1/kpis/series?format=csv` | EPIC-TEN-01 US-TEN01-005 | US-TEN01-005 (owner), US-TEN01-013 | public |
| C-TEN01-06 | GET `/admin/v1/usage` | owned by EPIC-TEN-08 C-TEN08-01; this epic only calls it; stand-in until it exists | US-TEN01-007 (calls), US-TEN01-016 | internal |

Request and reply tables are in the stories and are not repeated. C-TEN01-04 and C-TEN01-05 are the single owners of `GET /admin/v1/kpis/series`; EPIC-TEN-10 keeps a reference-only contract (C-TEN10-03). C-TEN01-06 is owned by EPIC-TEN-08 C-TEN08-01; stand-in until it exists is `useTenantUsage` (section 8).


## 7a. Security controls (OWASP control table)

Secure coding baseline, one row per control. The code letters are an internal tag. Platform classes are named with their epic; the LLD of EPIC-SEC-01 is written in parallel, so method names of platform classes are not repeated here.

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | Tenant taken from the key or session, never the request; every roll-up query filtered by tenant (plus row-level security) | US-TEN01-001 to 005 | DatabaseCheckRollupRepository.sum_range | ST-TEN01-006-BE-06 | AC-SEC-TEN-03-01 | Reuse TenantScopeService (EPIC-SEC-01) |
| A01 | A gate id of another tenant is refused as not found; no figure returned | US-TEN01-001, 003 | GateScopeService.require_gate | ST-TEN01-001-BE-06 | AC-SEC-TEN-03-01 | New (epic-specific; uses GateDirectoryPort) |
| A01 | No valid sign-in or expired: refused with the standard error, no figure, security log entry | US-TEN01-003, C-TEN01-03 | kpis_router.get_kpis | ST-TEN01-003-BE-13 | AC-SEC-TEN-03-02 | Reuse session and role guard (EPIC-SEC-01) |
| A07 | A revoked or missing key is 401 on the integrator calls | US-TEN01-001, C-TEN01-01 | summary_router.get_summary | ST-TEN01-001-BE-10 | AC-SEC-TEN-03-02 | Reuse api_key_dependency (EPIC-SEC-01) |
| A07 | A session idle over 15 minutes is refused and the user goes to sign-in; after sign-out the data calls are refused | US-TEN01-008 | DashboardRoute.handleUnauthorised | ST-TEN01-008-FE-06 | AC-SEC-TEN-03-03 | Reuse SessionAuthenticationService (EPIC-SEC-01) |
| A03 | Wrong period, gate, step or range refused naming the field; no data returned | US-TEN01-001 to 005 | KpisQuerySchema.validate_filters | ST-TEN01-003-BE-08 | AC-SEC-TEN-03-04 | Reuse shared validation (EPIC-SEC-01) |
| A03 | A metric name not on the allowed list of eight is refused; names map to fixed queries | US-TEN01-002, 004 | MetricCatalogPolicy.require_allowed | ST-TEN01-002-BE-02 | AC-SEC-TEN-03-04 | New (epic-specific allowed list) |
| A03 | Gate name or reason text with markup, quotes or = + - @ is shown as plain text on the page | US-TEN01-008, 009 | PanelCard.render | ST-TEN01-012-FE-01 | AC-SEC-TEN-03-05 | Reuse console output rule (EPIC-SEC-01) |
| A03 | The same text in the CSV opens as text, not as a formula | US-TEN01-005, C-TEN01-05 | CsvExportService.export_csv | ST-TEN01-005-BE-01 | AC-SEC-TEN-03-05 | Reuse CsvSafeTextService (EPIC-PLT-03, add to platform) |
| A02 | Every reply, CSV and roll-up row holds only counts, shares and times; no image, template or employee name | US-TEN01-001 to 006 | KpisPresenter.present_kpis | ST-TEN01-003-BE-11 | AC-SEC-TEN-03-06 | Reuse presenter rule (EPIC-SEC-01); whitelist is New |
| A04 | Repeated export or series requests and ranges beyond the limit are limited or refused; other tenants stay served | US-TEN01-002, 004, 005 | TelemetryPeriodPolicy.check | ST-TEN01-003-BE-02 | AC-SEC-TEN-03-07 | New (range limit); rate limit Reuse RateLimitService (EPIC-SEC-01) |
| A09 | Every CSV export writes who, panel, period, gate, time in the same unit of work; export refused if the entry cannot be written | US-TEN01-005, C-TEN01-05 | CsvExportService.export_csv | ST-TEN01-005-BE-01 | AC-SEC-TEN-03-08 | Reuse AuditService (EPIC-SEC-01) |
| A01 | Platform roles (10001, 10002) are refused on the tenant routes | US-TEN01-003, C-TEN01-03 | kpis_router.get_kpis | ST-TEN01-003-BE-13 | AC-SEC-TEN-03-09 | Reuse RolePermissionPolicy (EPIC-SEC-01) |
| A05 | Headers and the standard failure body are platform controls of EPIC-SEC-01; this epic has no criterion of its own | - | N/A | - | - | No epic criterion for A05; routes use the platform handler unchanged |
| A06 | No library is added by the back end; a chart library for the page is chosen at build and falls under the dependency audit of EPIC-SEC-01 | - | N/A | - | - | No epic criterion for A06; chart library goes through the dependency audit |
| A08 | No upload and no update path; reads and downloads of counts only | - | N/A | - | - | No file upload or update path in this epic |
| A10 | No call to another address from this epic; the usage figure is an internal route of EPIC-TEN-08 | - | N/A | - | - | No outside call and no user-supplied address |


## 8. Integration and dependencies


### 8.1 What this epic needs from others

| Need | From | Status | Port or interface | Stand-in until it exists | TBD |
|---|---|---|---|---|---|
| Checks used and monthly allowance of the tenant for the meter (C-TEN01-06) | EPIC-TEN-08 (C-TEN08-01) | INTERNAL-TBD-Future | useTenantUsage over GET /admin/v1/usage (own tenant) | Hook answers no data; the meter is hidden; page works | TBD-TEN01-01 |
| Date range besides today, week, month (B-01) | FRD FR-024.7 vs HF page | TBD-Future | TelemetryPeriodPolicy.check, PeriodGateFilter | Range accepted by the server; the page offers it as suggested | TBD-TEN01-02 |
| Gate definition and refresh rule (B-04, B-06) | Annex C and HLD | TBD-Future | GateDirectoryPort.has_gate; refresh on load and by a button; data_to shown | A gate is a group; one minute freshness from the job | TBD-TEN01-03 |
| Which calls the console uses: /admin/v1/kpis, not /v1/telemetry (B-05) | Annex D.3 and D.4 | TBD-Future | Same services behind two routers | Both routers built; integrator routes internal | TBD-TEN01-04 |
| Panels of FR-024.3 not drawn in the HF page (B-02) | HF review | TBD-Future | Same series call; four panel components | Built in the same PanelCard; drawn after review | TBD-TEN01-05 |
| Accuracy and speed panels (FR-024.4, FR-024.6, step split) | EPIC-TEN-10 | INTERNAL-TBD-Future | A link constant ROUTES.accuracy | Link hidden until the page exists | - |
| Tenant suspended flag | EPIC-PLT-01 | INTERNAL-CONFIRMED | TenantStatusPort.status_of | Fake returns active | - |
| One log row per check; log retention | EPIC-API-02, EPIC-API-06 | INTERNAL-CONFIRMED | CheckLogReaderPort.read_since | Fake log in tests | - |
| Sign-in, roles, session rules | EPIC-LGN-01, EPIC-TEN-09, EPIC-SEC-01 | INTERNAL-CONFIRMED | Named platform classes (section 3) | Test doubles | - |


### 8.2 What other epics need from this one

| Epic | Needs | Provided by |
|---|---|---|
| EPIC-TEN-10 | Same series route with its own metrics; reference-only contract C-TEN10-03; check_rollups and step sums | kpis_router.get_kpi_series, DatabaseCheckRollupRepository |
| EPIC-TEN-08 | AllowanceMeter shared component | features/usage/components/AllowanceMeter |
| EPIC-TEN-07 | The export entry is listed in the audit log (suggested) | Audit entry of CsvExportService.export_csv |
| EPIC-API-06 | Roll-up and retention jobs share check_rollups | CheckRollupTask, migration |
| EPIC-TEN-05 | Go to API Keys link target | ROUTES.apiKeys |


### 8.3 Risks

- What counts as one check (Q-001, Q-014) changes the unit on the tiles and the meter: the unit is shown on the tile.
- Five FR-024.3 panels are not drawn on the HF page: effort and review needed (B-02).
- The p95 from histograms is an approximation within the bucket width; the 250 ms target is still to be validated on ABC pictures (OI-005).
- The workbook allowance (48.0 h for 18 stories) looks small against this design.


## 9. Build order

| Order | What | Why first | Stories |
|---|---|---|---|
| 1 | Foundation 6.0 (enums, policies, ports, config, adapters, front-end tokens) | Everything uses them | 001 to 003, 008 |
| 2 | Roll-up: models, migration, repositories, job | No figure exists without roll-ups | 006 |
| 3 | Services and integrator routes | Same services feed the console | 001, 002 |
| 4 | Console tiles and series, then CSV | Page needs them | 003, 004, 005 |
| 5 | Dashboard page, tiles, filter, then the three drawn panels | Landing page | 008, 009, 010 |
| 6 | Switch, export, states, Viewer note | Need the panels | 012 to 015, 017 |
| 7 | Allowance meter (after EPIC-TEN-08 call exists, or hidden) | Does not block | 007, 016 |
| 8 | Four panels not drawn, security pack | After review of the missing panels | 011, 018 |

Sprint allocation comes at sprint planning.


## 10. Test plan summary

| Type | Tool | Count | How counted |
|---|---|---|---|
| J (unit, back end) | pytest, beside the code | 13 | Functional criteria of the 5 BE stories |
| P (API) | pytest, tests/api | 39 | All criteria of the 5 BE stories |
| C (contract) | pytest against docs/openapi | 5 | One per contract owned (the reference-only C-TEN01-06 is not counted) |
| S (security) | pytest, tests/security | 31 | AC-SEC criteria of the BE stories plus the security pack (story 018); section 7a is the list |
| V (front-end unit) | Vitest, beside the component | 18 | Criteria of the 10 FE stories |
| E (end to end) | pytest and Playwright | 4 | Criteria of the integration stories 006 and 007 |
| UX per screen state | Playwright, tests/ux | 6 | HF states: HF-TEN-03-tenant-dashboard.html main; HF-TEN-03-tenant-dashboard.html main (Viewer variant); HF-TEN-03-tenant-dashboard.html main (panels not drawn); HF-TEN-03-tenant-dashboard.html no-data-yet; HF-TEN-03-tenant-dashboard.html table-view; HF-TEN-03-tenant-dashboard.html tenant-suspended |
| WF and IT journeys | Playwright and pytest | 3 | WF W16 (sign in, read, switch, export), W11 (read refusals before changing strictness, link only), IT roll-up equals log (story 006) |

The stories carry acceptance criteria but no separate test lists, so the counts are taken from the criteria (one case per criterion and layer). The dedicated O, N and F suites are named when their skills exist.


## 11. Open points with a suggested answer

| No. | Point | Suggested answer |
|---|---|---|
| 1 | A p95 cannot be made from hourly sums; Annex C lists counts only. | {blue}Store a latency histogram per hour (fixed edges) and read p95 from the merged histogram; step sums for the step split.{/blue} |
| 2 | Custom date range (B-01). | {blue}Add it to the page; the server already accepts it.{/blue} |
| 3 | Missing FR-024.3 panels (B-02). | {blue}Draw them on TEN-03 in the same PanelCard; step split stays on the accuracy screen.{/blue} |
| 4 | Integrator calls and console calls (B-05). | {blue}Console uses /admin/v1/kpis; /v1/telemetry stays for integrators; both call the same services.{/blue} |
| 5 | A gate is a group (B-04). | {blue}Yes; GateDirectoryPort reads the groups.{/blue} |
| 6 | Platform roles on a tenant dashboard (B-07). | {blue}Refused on the tenant routes; platform usage is EPIC-PLT-03.{/blue} |
| 7 | Every export audited (B-08). | {blue}Yes.{/blue} |
| 8 | Refresh rule (B-06). | {blue}On page load and by a Refresh button; data_to shows freshness.{/blue} |
| 9 | Longest range for series and summary. | {blue}92 days (the 3 months of log) and 20 exports a minute; settings in config/telemetry.py.{/blue} |
| 10 | Two state tables for watermarks (usage_rollup_state in EPIC-PLT-03, check_rollup_state here). | {blue}One shared job_watermark table later; two for now.{/blue} |
| 11 | Chart library for the front end is not chosen. | {blue}A small charting library chosen at build, passed through the dependency audit of EPIC-SEC-01.{/blue} |
| 12 | CsvSafeTextService is built by EPIC-PLT-03. | {blue}Reuse; local stand-in function if this epic is built first.{/blue} |
| 13 | Roll-up job name: 9c says usage_rollup_task. | {blue}check_rollup_task.py, to keep EPIC-PLT-03 job name free.{/blue} |
| 14 | Unit of the allowance (checks or photos, OI-001, Q-001). | {blue}Show the unit on the tile and the meter.{/blue} |
| 15 | Id format AC-SEC-TEN-03-nn. The shipped check_owasp.py cannot read this four-part id. | {blue}Keep the format and widen the checker pattern (done in a copy for this run).{/blue} |


## 12. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft, pass 1 (LLD document; no pseudo-code yet) |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.

## Change record R127 (11 Dec 2026)

Stories US-TEN01-030 (check keeps the matched person's outside ID and score; migration 0038; erasure clears the ID), US-TEN01-031 (new tiles Enrolled profiles and Roaming filtered, Security decision mix, Recent checks with person and match %, filters and search) and US-TEN01-032 (Registered directory with search, Add person and Delete with confirmation; Viewer read-only). Back end: `libs/pipeline` (writes the person and score), `libs/audit` (`person`, `match_percent`, `kind`, `search`), `libs/telemetry` (`roaming_filtered`, `enrolled_profiles`, `decision_mix`), `libs/employees` (erasure clears the ID), `libs/common` (`ROAMING_CODES`). Console: `AuditTrailPanel`, `DirectoryPanel`, `DashboardPage`, page `/dashboard`. Release note: `Docs/releases/R127/RELEASE.md`. HLD 20.8 and 20.9.
