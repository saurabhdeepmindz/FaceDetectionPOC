# LLD EPIC-TEN-10 Accuracy and speed dashboard

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the stories, the HLD or the structure document.{/blue}


## 1. Purpose, scope, status

Low-Level Design of **EPIC-TEN-10 Accuracy and speed dashboard** (module M002, Tenant Admin console). One screen, **TEN-17**: it answers "are we within the targets?" with a table of eight parameters (FAR, FRR, APCER, BPCER, response time, p95, throughput, server errors) with value, target and status set on the server, two curves from the latest evaluation run, the time of each step of a check, a Graph or Table switch and a CSV export. Accuracy comes only from evaluation runs on labelled pictures; speed is live.

| Item | Count or value |
|---|---|
| User stories | 14 (5 back end, 3 integration, 6 front end) |
| Contracts | 7: 6 owned here (C-TEN10-01, 02, 04, 05, 06, 07); 1 reference only (C-TEN10-03, owned by EPIC-TEN-01 C-TEN01-04) |
| Screens and states | 1 screen (TEN-17), 4 HF states (main, table view, no evaluation run yet, evaluation older than 90 days) |
| Slices | 11 (S1 to S5 back end, S6 and S7 integration, S8 to S11 front end) over a thin foundation (6.0) |
| File rows / classes / sub-tasks | 118 file rows / about 184 named classes and functions / 118 reserved sub-tasks (ST-TEN10-nnn-BE\|FE\|IN-nn) |
| OWASP control table (7a) | 16 criteria `AC-SEC-TEN-17-01` to `-16` in 19 control rows; A07 and A10 are N/A with a reason |
| Test cases taken from the stories | 146 (J 37, P 22, E 25, C 18, S 44); plus 4 UX cases from this LLD |
| Sources and versions | Epic v0.1, stories v0.1, HLD v0.9 (20.3, 20.4; Annex C, D, E, G), secure coding baseline v0.1, project structure v0.2, HF mock-up of 5 Dec 2026 |
| Status | Draft v0.1 for review. Pass 1 only: the LLD document; pseudo-code files follow after acceptance. |

Not in scope (epic section 16): running the evaluation from the console, the Tenant Dashboard itself (EPIC-TEN-01), the load and acceptance plan (EPIC-API-09), the customer's pictures.


## 2. Approach in plain words

- **Reuse first.** `libs/telemetry`, the admin `routers/monitoring/`, the device `routers/telemetry/`, `features/monitoring` and `apps/control_panel` exist as skeletons and are extended. The series route, the roll-up job, the CSV service and the Graph/Table switch belong to EPIC-TEN-01; this epic adds only the speed metrics, the three new panels and the two curves.
- **The server decides the status.** A pure function, `ParameterStatusService.status_of`, turns a value and a target into Met, Close to the limit or Not met. The page never computes it, and no request value reaches it.
- **Accuracy is never worked out from live traffic.** FAR, FRR, APCER and BPCER are read from a stored evaluation run only; a test proves live traffic does not move them.
- **The evaluation command is the only writer.** It stores counts, rates and points, writes a digest, and deletes the pictures and templates. The console and the API can only read.
- **One set of query rules** (`TelemetryQueryPolicy`) serves the console routes and the key-based routes, because an app never imports another app (B3).
- **Thin controllers, small classes.** Each router: guard, schema, one service call, presenter. No class passes 250 lines, no method 30.
- **Assume, never block.** The load-test figures (EPIC-API-09), the customer's pictures and the Tenant Dashboard pieces are reached through ports or shared files with stand-ins (section 8).


## 3. Reuse and change register

State today is read with `ls` on 5 Dec 2026 in `source-code`.

| Item | Platform or domain | State today (seen) | Action | Note |
|---|---|---|---|---|
| `backend/apps/admin_api/routers/monitoring/dashboard_router.py`, `logs_router.py` | Domain | Exist, skeleton | Keep | EPIC-TEN-01 and EPIC-TEN-07 extend them; the new `kpi_*` routers sit beside them |
| `backend/apps/recognition_api/routers/telemetry/logs_router.py`, `summary_router.py` | Domain | Exist, skeleton | Keep | Used by EPIC-TEN-07 and EPIC-TEN-01; three new files beside them |
| `backend/libs/telemetry/__init__.py` | Domain | Exists, empty `__all__` | Extend | Public door |
| `backend/apps/admin_api/main.py`, `recognition_api/main.py`, `control_panel/main.py` | Platform | Exist, `create_app` raises NotImplementedError | Extend | Router and command registration |
| `frontend/src/features/monitoring/index.ts` and folders | Domain | Exist, `export {}`, subfolders with .gitkeep | Extend | The epic's `features/dashboards` is not used (Open point D-2) |
| `backend/tests/accuracy/`, `backend/tests/load/`, `backend/tests/data/seed_test_data.py` | Platform test | Folders exist (.gitkeep); seed script exists | Extend (accuracy); Keep (load: EPIC-API-09) | Load scripts belong to EPIC-API-09 |
| Series route, `SeriesService`, `CheckRollupRepository`, `RollupService`, `usage_rollup_task`, `CsvExportService`, `KpiCsvPresenter`, `GraphTableSwitch`, `ExportCsvButton`, `useTelemetrySeries` | Domain (EPIC-TEN-01) | Not in the repo | Reuse; extend as listed in S2, S4, S10 | Stand-ins: `FakeCheckRollupRepository`, mocks of the series route |
| Evaluation tables, models, repositories, `EvaluationService`, scoring, recorder, command | Domain | Not in the repo | New | S3, S6; migration 0007 |
| `libs/policy` (match strictness) | Domain (EPIC-TEN-06) | Not in the repo (door only) | Reuse through `ChosenThresholdPort` | Stand-in `FixedThreshold` (0.42) |
| Guards, tenant scope, key guard, audit, rate limit, standard error, no-store middleware | Platform (EPIC-SEC-01) | Not in the repo | Reuse | Named in 7a and 8.1 |
| Console shell, ui kit, `EmptyState`, `ReadOnlyNotice`, `RequestErrorNotice` | Platform (console) | Not in the repo | Reuse | 6.0 and Open point D-7 |
| `recharts` | Library | No front-end manifest exists yet | New dependency | AC-SEC-TEN-17-16 |


## 4. Architecture


### 4.1 Back end

```mermaid
flowchart LR
  B[Console browser] --> A1[admin_api: kpi_parameters, kpi_evaluations, kpi_export routers]
  K[Integrator with API key] --> A2[recognition_api: /v1/telemetry routers]
  A1 --> G[dependencies: tenant_kpi_scope, export limit]
  A1 --> S[libs/telemetry services]
  A2 --> S
  S --> P1[ParametersService + ParameterStatusService]
  S --> P2[EvaluationService]
  S --> P3[SpeedMetricsService]
  S --> P4[CsvExportService]
  P3 --> R1[(check_rollups)]
  P2 --> R2[(evaluation_runs, _results, _points)]
  P2 -.-> TH[ChosenThresholdPort -> libs/policy]
  P1 -.-> LD[LoadRunPort EPIC-API-09]
  CMD[control_panel: EvaluateCommand] --> SC[EvaluationScoringService]
  CMD --> W[EvaluationRecorderService]
  CMD -.-> TR[TrialRunnerPort -> libs/pipeline]
  CMD -.-> DS[LabelledDatasetPort -> ABC pictures]
  W --> R2
  SCH[scheduler: usage_rollup_task] --> R1
```

Imports (B3): apps import `libs/telemetry` and `libs/audit`; `libs/telemetry` imports `libs/common`, `libs/database`, `libs/audit`; the pipeline and the policy library are reached through ports (adapters sit in `apps/control_panel/utils` and in `PolicyThresholdService`; `libs/policy` is in the same layer as `libs/telemetry`, one-way, Open point D-6). `onnxruntime` and `cv2` are not imported here (B16).


### 4.2 Status

There is no stored lifecycle. A run is immutable once stored. The page has four states (main, table view, no run, old run) and the status of a parameter has four values (met, close_to_limit, not_met, not_available):

```mermaid
stateDiagram-v2
  [*] --> NotAvailable: no value yet
  NotAvailable --> Met: value inside the target
  NotAvailable --> Close: value at 80 percent or more of the allowed value
  NotAvailable --> NotMet: value outside the target
  Met --> Close: next reading
  Close --> NotMet: next reading
  NotMet --> Met: next reading
```

(Each reading is a fresh computation by `ParameterStatusService.status_of`; the arrows only show that any value can follow any other.)


### 4.3 Front end folders

```text
frontend/src/
  app/(tenant)/monitoring/accuracy/page.tsx
  constants/addressMap.ts                   ROUTES.accuracySpeed
  components/console/ReadOnlyNotice, RequestErrorNotice (shared)
  features/monitoring/
    components/AccuracySpeedPage, SourceLine, ParameterStatusTable, StatusBadge,
               ThresholdCurveChart, SpoofCurveChart, StepTimeBar, GraphTableSwitch,
               ExportCsvButton, PanelTable, NoEvaluationState, EvaluationAgeBanner
    hooks/useKpiParameters, useKpiEvaluations, useKpiExport, useTelemetrySeries, monitoring.keys
    services/accuracy.service.ts      schemas/accuracySchema.ts
    types/accuracy.types.ts           index.ts
  frontend/package.json  (+ lock file)  recharts
```


## 5. Data

Data model: HLD Annex C (C.2 keys, C.3 row-level security, C.7 migrations). Tables: `check_rollups` (read), `evaluation_runs`, `evaluation_results`, `evaluation_points` (migration 0007, built here), `admin_audit_log` (append). Run on public benchmark pictures belongs to no tenant (Appendix B point 8).

{blue}Additions to Annex C (Suggested, Open points D-3 and D-4): on `evaluation_runs` a `kind` (accuracy, speed, load) and a `result_digest`; on `check_rollups` `latency_bands`, `stage_ms_sums`, `check_count`, `error_count`. The application database role may only select the three evaluation tables; the command role may only insert.{/blue}

| Story | Tables and access (from the story) |
|---|---|
| US-TEN10-001 | evaluation_runs, evaluation_results (value, target, status stored) read only; check_rollups read only; admin_audit_log (refusals) append only |
| US-TEN10-002 | check_rollups read only; evaluation_runs/evaluation_results (load-test run for throughput and errors) read only |
| US-TEN10-003 | evaluation_runs, evaluation_results, evaluation_points read only (migration 0007; row-level security); admin_audit_log append only |
| US-TEN10-004 | Same tables as the panel (read only); admin_audit_log append only |
| US-TEN10-005 | api_keys (key and scope) read; same tables as the console calls |
| US-TEN10-006 | evaluation_runs, evaluation_results, evaluation_points (insert only); admin_audit_log append only |
| US-TEN10-007 | None written; read-only checks |
| US-TEN10-008 | Test data of two tenants |
| US-TEN10-009 | None written by this screen; the data is read or changed only through C-TEN10-01 (tables are described in the owner story). |
| US-TEN10-010 | None written by this screen; the data is read or changed only through C-TEN10-02 (tables are described in the owner story). |
| US-TEN10-011 | None written by this screen; the data is read or changed only through C-TEN10-03 (tables are described in the owner story). |
| US-TEN10-012 | None written by this screen; the data is read or changed only through C-TEN10-01, C-TEN10-02, C-TEN10-03, C-TEN10-04 (tables are described in the owner story). |
| US-TEN10-013 | None written by this screen; the data is read or changed only through C-TEN10-01, C-TEN10-02 (tables are described in the owner story). |
| US-TEN10-014 | None written by this screen; the data is read or changed only through C-TEN10-01, C-TEN10-04 (tables are described in the owner story). |


## 6. Slices


### 6.0 Thin shared foundation (listed once)

Shared frame and ported stylesheet for every Tenant Admin screen. Not built by this epic (Open point D-7).

| Foundation piece | Where | State today | Used here for |
|---|---|---|---|
| Ported stylesheet `hf-tokens.css`, `hf-ui.css` (`.page-head`, `.card`, `.tbl`, `.alert`, `.btn`, `.pill`, chart colours) | HF source `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/assets/`; target `frontend/tokens/` and Tailwind classes (F11) | `tokens/`, `styles/` exist, empty | Every HF block of TEN-17 |
| `TenantShell`, `SideMenu` (Administrator and Viewer see Accuracy and speed), `TopBar`, `Breadcrumbs` | `frontend/src/components/layout/`, `app/(tenant)/layout.tsx` | Not in the repo | Frame |
| `Button`, `Card`, `Table`, `Alert`, `Pill`, `PageHeader` | `frontend/src/components/ui/` | Not in the repo | Cards, tables, banners |
| `EmptyState` | `frontend/src/components/console/` | Not in the repo | No evaluation run yet |
| `api-client.ts`, `errors.ts`; session store (role) | `frontend/src/lib/`, `frontend/src/store/` | Not in the repo | All calls; Viewer notice |


### 6.1 S1 Parameter table with the status set on the server (back end) - GET /admin/v1/kpis/parameters

Eight parameters, each with value, target and status. Accuracy values come only from the latest evaluation run; speed values are live. The status is computed on the server.

**Stories:** US-TEN10-001

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/monitoring/kpi_parameters_router.py` | New. Beside the existing `dashboard_router.py` and `logs_router.py` (kept) | `kpi_parameters_router`: `get_parameters` (GET `/admin/v1/kpis/parameters`) | US-TEN10-001 | C-TEN10-01 | ST-TEN10-001-BE-01 |
| `backend/apps/admin_api/routers/monitoring/kpi_write_refusal_router.py` | New | `kpi_write_refusal_router`: `refuse_write` (POST, PUT, PATCH, DELETE on `/kpis/*` answer the guard, then 405) [security] | US-TEN10-001 | C-TEN10-01 | ST-TEN10-001-BE-02 |
| `backend/apps/admin_api/dependencies/tenant_kpi_scope_dependency.py` | New. Shared with EPIC-TEN-01 (same guard for every `/kpis` route); the first LLD to be built creates it | `tenant_kpi_scope_dependency`: `require_kpi_reader` [security] | US-TEN10-001 | C-TEN10-01 | ST-TEN10-001-BE-03 |
| `backend/apps/admin_api/schemas/telemetry/parameters_query_schema.py` | New | `ParametersQuerySchema`: `check_period`, `check_gate`, `check_format` [security] | US-TEN10-001 | C-TEN10-01 | ST-TEN10-001-BE-04 |
| `backend/apps/admin_api/schemas/telemetry/parameters_reply_schema.py` | New | `ParametersReplySchema`, `ParameterItemSchema`, `SourceLineSchema` | US-TEN10-001 | C-TEN10-01 | ST-TEN10-001-BE-05 |
| `backend/apps/admin_api/presenters/kpi_presenter.py` | New | `KpiPresenter`: `present_parameters`, `present_evaluations`, `present_series` (standard shape) [security] | US-TEN10-001 | C-TEN10-01 | ST-TEN10-001-BE-06 |
| `backend/libs/telemetry/services/kpi_view_service.py` | New | `KpiViewService`: `allowed_fields(panel)`, `strip(panel, data)` (counts, rates, times only) [security] | US-TEN10-001 | C-TEN10-01 | ST-TEN10-001-BE-07 |
| `backend/libs/telemetry/policies/telemetry_query_policy.py` | New. One set of rules for both apps (B3: apps do not import each other) | `TelemetryQueryPolicy`: `check_period`, `check_metric`, `check_gate`, `check_step`, `check_format`, `check_run_id` [security] | US-TEN10-001 | C-TEN10-01 | ST-TEN10-001-BE-08 |
| `backend/libs/telemetry/policies/parameter_target_policy.py` | New | `ParameterTargetPolicy`: `target_for(metric, server_class)` (FR-043 table) | US-TEN10-001 | C-TEN10-01 | ST-TEN10-001-BE-09 |
| `backend/libs/telemetry/services/parameter_status_service.py` | New | `ParameterStatusService`: `status_of(value, target)` pure function [security] | US-TEN10-001 | C-TEN10-01 | ST-TEN10-001-BE-10 |
| `backend/libs/telemetry/services/parameters_service.py` | New | `ParametersService`: `get_parameters`, `_accuracy_rows`, `_speed_rows`, `_source_line` | US-TEN10-001 | C-TEN10-01 | ST-TEN10-001-BE-11 |
| `backend/libs/telemetry/errors/invalid_query_exception.py` | New | `InvalidQueryException` (field name; INVALID_REQUEST) | US-TEN10-001 | C-TEN10-01 | ST-TEN10-001-BE-12 |
| `backend/config/telemetry.py` | New. `config/` has only .gitkeep | `TelemetrySettings`: `close_ratio` (0.8), `evaluation_max_age_days` (90), `series_max_points` (1,000), `export_per_minute`, `export_max_rows`, `server_class` | US-TEN10-001 | C-TEN10-01 | ST-TEN10-001-BE-13 |
| `backend/libs/telemetry/ports/load_run_port.py` | New | `LoadRunPort`: `latest_load_results(tenant_id)` (TBD-Future EPIC-API-09) | US-TEN10-001 | C-TEN10-01 | ST-TEN10-001-BE-14 |
| `backend/libs/telemetry/__init__.py` | Extend (exists, skeleton) | export services, policies and ports (public door, B17) | US-TEN10-001 | C-TEN10-01 | ST-TEN10-001-BE-15 |
| `backend/apps/admin_api/main.py` | Extend (exists, skeleton). `create_app` raises NotImplementedError today | `create_app`: include the four `kpi_*` routers (before TEN-01's literal routes where paths overlap) | US-TEN10-001 | C-TEN10-01 | ST-TEN10-001-BE-16 |
| `backend/libs/telemetry/services/test_parameter_status_service.py` | New | `TestParameterStatusService` (J: inside, exactly on target, exactly 80 percent, outside, two-sided, no value) | US-TEN10-001 | C-TEN10-01 | ST-TEN10-001-BE-17 |
| `backend/libs/telemetry/services/test_parameters_service.py` | New | `TestParametersService` (J: no run, live figures only, targets not validated) | US-TEN10-001 | C-TEN10-01 | ST-TEN10-001-BE-18 |
| `backend/libs/telemetry/policies/test_telemetry_query_policy.py` | New | `TestTelemetryQueryPolicy` (J: period, metric, step, format, hostile text) | US-TEN10-001 | C-TEN10-01 | ST-TEN10-001-BE-19 |
| `backend/libs/telemetry/ports/telemetry_fakes.py` | New. Location to confirm with `check_structure.py` (Open point D-8) | `FakeLoadRun`, `FixedThreshold`, `SyntheticLabelledDataset`, `FakeTrialRunner`, `FakeCheckRollupRepository` (test stand-ins) | US-TEN10-001 | C-TEN10-01 | ST-TEN10-001-BE-20 |
| `backend/tests/api/telemetry/test_kpi_parameters_api.py` | New | `TestKpiParametersApi` (P: eight rows, no-run case, bad query) | US-TEN10-001 | C-TEN10-01 | ST-TEN10-001-BE-21 |
| `backend/tests/security/telemetry/test_kpi_parameters_security.py` | New | `TestKpiParametersSecurity` (S: tenant swap, platform user, server status, hostile text, failure body) | US-TEN10-001 | C-TEN10-01 | ST-TEN10-001-BE-22 |

**Steps: `kpi_parameters_router.get_parameters` (C-TEN10-01)**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Guards: session, role (Administrator or Viewer of a tenant), tenant from the session; platform users refused and audited; rate limit. | `require_kpi_reader`, `SessionAuthenticationService.authenticate`, `RolePermissionPolicy.allows`, `TenantScopeService.tenant_for`, `RateLimitService.hit` |
| 2 | Check period, gate (must belong to the tenant) and format (JSON or CSV); anything else is refused naming the field. | `ParametersQuerySchema.check_period`, `TelemetryQueryPolicy.check_gate` |
| 3 | One service call. | `ParametersService.get_parameters` |
| 4 | Present: counts, rates and times only; the standard shape. | `KpiPresenter.present_parameters`, `KpiViewService.strip` |
| 5 | POST, PUT, PATCH and DELETE on any `/kpis` path run the guard and answer FORBIDDEN or 405; no route stores or changes a run or a target. | `kpi_write_refusal_router.refuse_write` |

**Steps: `ParametersService.get_parameters` and `ParameterStatusService.status_of`**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Load the latest evaluation run of the tenant and its results (none: accuracy rows are `not_available`, no status). | `EvaluationService.latest_run` |
| 2 | Read the live average, p95, busiest-minute throughput and server-error share from the roll-ups for the period and gate. | `SpeedMetricsService.live_figures` |
| 3 | Read the load-test run for throughput and errors when one exists (TBD-Future EPIC-API-09); none: shown as live only. | `LoadRunPort.latest_load_results` |
| 4 | Targets from the FR-043 table, with the server class in use for throughput. | `ParameterTargetPolicy.target_for` |
| 5 | Status by the pure rule: Met inside the target; Close to the limit at 80 percent or more of the allowed value; Not met outside; two-sided targets use the lower end for Met and the upper end as the limit ({blue}Suggested, Appendix B point 6{/blue}). Request values never enter it. | `ParameterStatusService.status_of` |
| 6 | Build the source line (run date, number of people and trials, speed is live) and the flags `older_than_90_days`, `targets_validated`. | `ParametersService._source_line`, `EvaluationService.older_than_90_days` |

**Sequence: read the parameter table (C-TEN10-01)**

```mermaid
sequenceDiagram
  autonumber
  participant P as AccuracySpeedPage
  participant R as kpi_parameters_router.get_parameters
  participant G as require_kpi_reader
  participant S as ParametersService
  participant E as EvaluationService
  participant V as SpeedMetricsService
  participant T as ParameterStatusService
  P->>R: GET /admin/v1/kpis/parameters?period=..&gate=..
  R->>G: guards, tenant from session
  alt platform user or no session
    G-->>P: 403 or 401 standard error (audited)
  end
  R->>S: get_parameters(tenant_id, query)
  S->>E: latest_run(tenant_id)
  S->>V: live_figures(tenant_id, period, gate)
  loop each of the eight parameters
    S->>T: status_of(value, target)
  end
  S-->>R: source line, parameters, flags
  R-->>P: 200 standard reply
```


### 6.2 S2 Live speed figures and time per step (back end) - Series for the speed panels, shared with the dashboard

The series route `GET /admin/v1/kpis/series` is owned by EPIC-TEN-01 (C-TEN01-04). This slice builds what the accuracy and speed page needs behind it: the speed metrics, the step times and their allow-list entries.

**Stories:** US-TEN10-002

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/telemetry/services/speed_metrics_service.py` | New. Reads `check_rollups`; live, never from evaluation runs | `SpeedMetricsService`: `live_figures`, `step_time`, `series_points`, `_p95_from_bands` | US-TEN10-002 | C-TEN10-03 | ST-TEN10-002-BE-01 |
| `backend/libs/telemetry/repositories/check_rollup/contract.py` | New. Folder created by EPIC-TEN-01 (US-TEN01-006); read method added here; not in the repo yet | `CheckRollupRepository` (Protocol): `speed_rows(tenant_id, period, gate)` added | US-TEN10-002 | C-TEN10-03 | ST-TEN10-002-BE-02 |
| `backend/libs/telemetry/repositories/check_rollup/database.py` | New | `DatabaseCheckRollupRepository`: `speed_rows` | US-TEN10-002 | C-TEN10-03 | ST-TEN10-002-BE-03 |
| `backend/libs/telemetry/services/rollup_service.py` | New. Created by EPIC-TEN-01; this epic adds the speed columns to the roll-up | `RollupService`: `add_latency_bands(rows)`, `add_stage_times(rows)` (bands 10 to 1,200 ms) | US-TEN10-002 | C-TEN10-03 | ST-TEN10-002-BE-04 |
| `backend/apps/scheduler/tasks/usage_rollup_task.py` | New. Created by EPIC-TEN-01 US-TEN01-006; `tasks/` has no file yet | `usage_rollup_task`: `run` calls the two new `RollupService` methods | US-TEN10-002 | C-TEN10-03 | ST-TEN10-002-BE-05 |
| `backend/migrations/versions/0010_check_rollup_speed_columns.py` | New. Columns not in Annex C (Open point D-3); fold into 0005 if it is not yet released | Alembic revision: `latency_bands`, `stage_ms_sums`, `check_count`, `error_count` on `check_rollups` | US-TEN10-002 | C-TEN10-03 | ST-TEN10-002-BE-06 |
| `backend/apps/admin_api/schemas/telemetry/series_query_schema.py` | New. Shared with EPIC-TEN-01: one allow-list; this epic adds the speed names | `SeriesQuerySchema`: `check_metric` (adds `response_time_avg`, `response_time_p95`, `throughput_busiest_minute`, `server_error_share`, `step_time`), `check_max_points` [security] | US-TEN10-002 | C-TEN10-03 | ST-TEN10-002-BE-07 |
| `backend/libs/telemetry/services/test_speed_metrics_service.py` | New | `TestSpeedMetricsService` (J: p95 band, busiest minute, error share, six step times and total) | US-TEN10-002 | C-TEN10-03 | ST-TEN10-002-BE-08 |
| `backend/libs/telemetry/services/test_rollup_speed.py` | New | `TestRollupSpeed` (J: bands and stage sums are additive) | US-TEN10-002 | C-TEN10-03 | ST-TEN10-002-BE-09 |
| `backend/tests/api/telemetry/test_kpi_speed_series_api.py` | New | `TestKpiSpeedSeriesApi` (P: metrics, step_time, point cap) | US-TEN10-002 | C-TEN10-03 | ST-TEN10-002-BE-10 |
| `backend/tests/security/telemetry/test_kpi_series_security.py` | New | `TestKpiSeriesSecurity` (S: tenant swap, metric list, hostile text, point cap and rate, no ids, failure body) | US-TEN10-002 | C-TEN10-03 | ST-TEN10-002-BE-11 |

**Steps: `SpeedMetricsService.series_points` and `step_time`**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Check metric (on the allow-list), period, step (hour or day) and gate; refuse otherwise naming the field. | `SeriesQuerySchema.check_metric`, `TelemetryQueryPolicy.check_step` |
| 2 | Read the hourly roll-up rows of the tenant for the period and gate. | `CheckRollupRepository.speed_rows` |
| 3 | Group to the step; compute the average, the p95 (read to one latency band) or the busiest-minute throughput or the error share. | `SpeedMetricsService._p95_from_bands` |
| 4 | For `step_time` return the six averages (decode, detect, live-person check, embed, search, record) and their total. | `SpeedMetricsService.step_time` |
| 5 | Cap the number of points (1,000, Suggested) and return counts and times only. | `SeriesQuerySchema.check_max_points` |


### 6.3 S3 Evaluation runs, curves and the age of the latest run (back end) - GET /admin/v1/kpis/evaluations

Reads runs, results and curve points that only the evaluation command writes. Tables `evaluation_runs`, `evaluation_results`, `evaluation_points` (migration 0007).

**Stories:** US-TEN10-003

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/monitoring/kpi_evaluations_router.py` | New | `kpi_evaluations_router`: `get_evaluations` (GET `/admin/v1/kpis/evaluations`) | US-TEN10-003 | C-TEN10-02 | ST-TEN10-003-BE-01 |
| `backend/apps/admin_api/schemas/telemetry/evaluations_query_schema.py` | New | `EvaluationsQuerySchema`: `check_run_id`, `check_gate`, `check_format` [security] | US-TEN10-003 | C-TEN10-02 | ST-TEN10-003-BE-02 |
| `backend/apps/admin_api/schemas/telemetry/evaluations_reply_schema.py` | New | `EvaluationsReplySchema`, `RunItemSchema`, `CurvePointSchema` | US-TEN10-003 | C-TEN10-02 | ST-TEN10-003-BE-03 |
| `backend/libs/telemetry/services/evaluation_service.py` | New | `EvaluationService`: `latest_run`, `list_runs`, `get_run_detail`, `older_than_90_days`, `verify_digest` [security] | US-TEN10-003 | C-TEN10-02 | ST-TEN10-003-BE-04 |
| `backend/libs/telemetry/ports/chosen_threshold_port.py` | New. Value held by EPIC-TEN-06 (`libs/policy`) | `ChosenThresholdPort`: `chosen_threshold(tenant_id)` (default 0.42) | US-TEN10-003 | C-TEN10-02 | ST-TEN10-003-BE-05 |
| `backend/libs/telemetry/services/policy_threshold_service.py` | New | `PolicyThresholdService`: `chosen_threshold` (reads `libs.policy`) | US-TEN10-003 | C-TEN10-02 | ST-TEN10-003-BE-06 |
| `backend/libs/telemetry/repositories/evaluation_run/contract.py` | New | `EvaluationRunRepository` (Protocol): `list_runs`, `get_in_tenant`, `add_run` | US-TEN10-003 | C-TEN10-02 | ST-TEN10-003-BE-07 |
| `backend/libs/telemetry/repositories/evaluation_run/database.py` | New | `DatabaseEvaluationRunRepository`: `list_runs` (parameterised, tenant filter) [security] | US-TEN10-003 | C-TEN10-02 | ST-TEN10-003-BE-08 |
| `backend/libs/telemetry/repositories/evaluation_result/contract.py` | New | `EvaluationResultRepository` (Protocol): `for_run`, `add_results` | US-TEN10-003 | C-TEN10-02 | ST-TEN10-003-BE-09 |
| `backend/libs/telemetry/repositories/evaluation_result/database.py` | New | `DatabaseEvaluationResultRepository` | US-TEN10-003 | C-TEN10-02 | ST-TEN10-003-BE-10 |
| `backend/libs/telemetry/repositories/evaluation_point/contract.py` | New | `EvaluationPointRepository` (Protocol): `for_run`, `add_points` | US-TEN10-003 | C-TEN10-02 | ST-TEN10-003-BE-11 |
| `backend/libs/telemetry/repositories/evaluation_point/database.py` | New | `DatabaseEvaluationPointRepository` | US-TEN10-003 | C-TEN10-02 | ST-TEN10-003-BE-12 |
| `backend/libs/telemetry/models/evaluation_run_model.py` | New. Columns `result_digest` and `kind` not in Annex C (Open point D-4) | `EvaluationRunModel` (adds `result_digest`, `kind`: accuracy, speed, load) | US-TEN10-003 | C-TEN10-02 | ST-TEN10-003-BE-13 |
| `backend/libs/telemetry/models/evaluation_result_model.py` | New | `EvaluationResultModel` | US-TEN10-003 | C-TEN10-02 | ST-TEN10-003-BE-14 |
| `backend/libs/telemetry/models/evaluation_point_model.py` | New | `EvaluationPointModel` | US-TEN10-003 | C-TEN10-02 | ST-TEN10-003-BE-15 |
| `backend/migrations/versions/0007_evaluation.py` | New. Annex C.7 lists 0007; `versions/` has only .gitkeep | Alembic revision 0007: three tables, row-level security, grants: the application role may only select; the command role may only insert | US-TEN10-003 | C-TEN10-02 | ST-TEN10-003-BE-16 |
| `backend/libs/telemetry/errors/run_not_found_exception.py` | New | `RunNotFoundException` (same answer for unknown and for another tenant's run) | US-TEN10-003 | C-TEN10-02 | ST-TEN10-003-BE-17 |
| `backend/libs/telemetry/errors/evaluation_integrity_exception.py` | New | `EvaluationIntegrityException` (digest does not match; no detail outside) | US-TEN10-003 | C-TEN10-02 | ST-TEN10-003-BE-18 |
| `backend/libs/telemetry/services/test_evaluation_service.py` | New | `TestEvaluationService` (J: latest run, no run, day 90 clock test, strictness in force, digest mismatch) | US-TEN10-003 | C-TEN10-02 | ST-TEN10-003-BE-19 |
| `backend/tests/api/telemetry/test_kpi_evaluations_api.py` | New | `TestKpiEvaluationsApi` (P: runs, curves, no run, labels live or measured) | US-TEN10-003 | C-TEN10-02 | ST-TEN10-003-BE-20 |
| `backend/tests/security/telemetry/test_kpi_evaluations_security.py` | New | `TestKpiEvaluationsSecurity` (S: tenant swap, platform user, run id, hostile text, no picture ids, change refused, failure body) | US-TEN10-003 | C-TEN10-02 | ST-TEN10-003-BE-21 |

**Steps: `EvaluationService.get_run_detail` and `older_than_90_days`**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Read the runs of the tenant newest first; take the chosen run id if it is the tenant's, else the latest. A run id of another tenant answers like an unknown id. | `EvaluationRunRepository.get_in_tenant`, `RunNotFoundException` |
| 2 | Read results and curve points of the run. | `EvaluationResultRepository.for_run`, `EvaluationPointRepository.for_run` |
| 3 | Check the stored digest of the run against its results; a mismatch refuses the figures and is logged. | `EvaluationService.verify_digest`, `EvaluationIntegrityException` |
| 4 | Age: older than 90 days by the shared IST day rule (the 90th day is not yet old); the figures of the old run are still returned. | `EvaluationService.older_than_90_days`, `IstDayService.today` |
| 5 | Read the strictness in force as `chosen_threshold` (0.42 by default); mark runs made before a model change. | `ChosenThresholdPort.chosen_threshold` |
| 6 | Label every figure live or measured, with the run date and size for a measured one. | `KpiViewService.strip` |


### 6.4 S4 CSV of the table behind each panel (back end) - GET /admin/v1/kpis/{panel}?format=csv

One export entry for every panel. The route class matches only when the query has `format=csv`, so the JSON routes of S1 to S3 keep their paths.

**Stories:** US-TEN10-004

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/monitoring/kpi_export_router.py` | New | `kpi_export_router`: `export_panel` (GET `/admin/v1/kpis/{panel}?format=csv`) | US-TEN10-004 | C-TEN10-04 | ST-TEN10-004-BE-01 |
| `backend/apps/admin_api/utils/csv_only_route_util.py` | New. `utils/` is a folder the structure allows for an app; not in the repo | `CsvOnlyRoute(APIRoute)`: `matches` (true only when `format=csv`) | US-TEN10-004 | C-TEN10-04 | ST-TEN10-004-BE-02 |
| `backend/apps/admin_api/schemas/telemetry/kpi_export_query_schema.py` | New | `KpiExportQuerySchema`: `check_panel`, `check_period`, `check_run_id` [security] | US-TEN10-004 | C-TEN10-04 | ST-TEN10-004-BE-03 |
| `backend/apps/admin_api/dependencies/kpi_export_limit_dependency.py` | New | `kpi_export_limit_dependency`: `limit_kpi_export` [security] | US-TEN10-004 | C-TEN10-04 | ST-TEN10-004-BE-04 |
| `backend/apps/admin_api/presenters/kpi_csv_presenter.py` | New. Shared with EPIC-TEN-01 US-TEN01-005; the first LLD to be built creates it | `KpiCsvPresenter`: `render`, `headers`, `neutralise_cell` [security] | US-TEN10-004 | C-TEN10-04 | ST-TEN10-004-BE-05 |
| `backend/libs/telemetry/services/csv_export_service.py` | New. Created by EPIC-TEN-01 (US-TEN01-005); this epic adds the panels parameters, evaluations, step_time | `CsvExportService`: `rows_for_panel(panel, tenant_id, query)`, `record_export` | US-TEN10-004 | C-TEN10-04 | ST-TEN10-004-BE-06 |
| `backend/apps/admin_api/presenters/test_kpi_csv_presenter.py` | New | `TestKpiCsvPresenter` (J: header row, `=`, `+`, `-`, `@` cells, no ids) | US-TEN10-004 | C-TEN10-04 | ST-TEN10-004-BE-07 |
| `backend/tests/api/telemetry/test_kpi_export_api.py` | New | `TestKpiExportApi` (P: file equals the panel call) | US-TEN10-004 | C-TEN10-04 | ST-TEN10-004-BE-08 |
| `backend/tests/security/telemetry/test_kpi_export_security.py` | New | `TestKpiExportSecurity` (S: panel list, hostile text, neutral cells, rate and row cap, no ids, audit, no-store, failure body) | US-TEN10-004 | C-TEN10-04 | ST-TEN10-004-BE-09 |

**Steps: `kpi_export_router.export_panel` (C-TEN10-04)**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Guards and the export rate limit; tenant from the session. | `require_kpi_reader`, `limit_kpi_export`, `RateLimitService.hit` |
| 2 | Check the panel name (on the list), period, gate, run id and `format=csv`. | `KpiExportQuerySchema.check_panel` |
| 3 | Build the rows of the table behind the panel by calling the same service as the panel call; refuse above the row cap. | `CsvExportService.rows_for_panel` |
| 4 | Write the CSV: header row, one row per table row; a text cell that starts with `=`, `+`, `-` or `@` is made safe; headers `Cache-Control: no-store` and attachment name. | `KpiCsvPresenter.render`, `KpiCsvPresenter.neutralise_cell`, `KpiCsvPresenter.headers` |
| 5 | Write the audit entry (who, panel, period, when, result) for an export and for a refusal. | `CsvExportService.record_export`, `AuditService.record` |


### 6.5 S5 Key-based telemetry calls for integrators (back end) - GET /v1/telemetry/parameters, /evaluations, /series

The same services as the console calls, behind the device API key. Each call also accepts `format=csv`.

**Stories:** US-TEN10-005

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/recognition_api/routers/telemetry/parameters_router.py` | New. Beside the existing `logs_router.py` and `summary_router.py` (kept) | `parameters_router`: `get_parameters` (GET `/v1/telemetry/parameters`) | US-TEN10-005 | C-TEN10-05 | ST-TEN10-005-BE-01 |
| `backend/apps/recognition_api/routers/telemetry/evaluations_router.py` | New | `evaluations_router`: `get_evaluations` (GET `/v1/telemetry/evaluations`) | US-TEN10-005 | C-TEN10-06 | ST-TEN10-005-BE-02 |
| `backend/apps/recognition_api/routers/telemetry/series_router.py` | New. Also named by EPIC-TEN-01 (C-TEN01-02): one file; Open point D-1 | `series_router`: `get_series` (GET `/v1/telemetry/series`) | US-TEN10-005 | C-TEN10-07 | ST-TEN10-005-BE-03 |
| `backend/apps/recognition_api/schemas/telemetry/telemetry_query_schema.py` | New. `schemas/` has only .gitkeep | `TelemetryQuerySchema`: `check` (calls `TelemetryQueryPolicy`) [security] | US-TEN10-005 | C-TEN10-05, C-TEN10-06, C-TEN10-07 | ST-TEN10-005-BE-04 |
| `backend/apps/recognition_api/presenters/telemetry_presenter.py` | New. `presenters/` has only .gitkeep | `TelemetryPresenter`: `present` (calls `KpiViewService.strip`) [security] | US-TEN10-005 | C-TEN10-05, C-TEN10-06, C-TEN10-07 | ST-TEN10-005-BE-05 |
| `backend/apps/recognition_api/main.py` | Extend (exists, skeleton). `create_app` raises NotImplementedError today | `create_app`: include the three routers | US-TEN10-005 | C-TEN10-05 | ST-TEN10-005-BE-06 |
| `backend/tests/api/telemetry/test_v1_telemetry_api.py` | New | `TestV1TelemetryApi` (C: the three calls equal the console calls) | US-TEN10-005 | C-TEN10-05, C-TEN10-06, C-TEN10-07 | ST-TEN10-005-BE-07 |
| `backend/tests/security/telemetry/test_v1_telemetry_security.py` | New | `TestV1TelemetrySecurity` (S: missing, wrong, revoked, out-of-scope key; bad query) | US-TEN10-005 | C-TEN10-05, C-TEN10-06, C-TEN10-07 | ST-TEN10-005-BE-08 |

**Steps: `/v1/telemetry` calls**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Check the API key and its scope; the tenant is the tenant of the key. A missing, wrong, revoked or out-of-scope key is refused (401 or 403). | `ApiKeyAuthenticationService.authenticate` (EPIC-SEC-01, `api_key_dependency`) |
| 2 | Check the query with the same rules as the console. | `TelemetryQuerySchema.check`, `TelemetryQueryPolicy` |
| 3 | Call the shared service of the panel; present counts, rates and times only. | `ParametersService.get_parameters`, `EvaluationService.get_run_detail`, `SpeedMetricsService.series_points`, `TelemetryPresenter.present` |


### 6.6 S6 Evaluation run stored as counts only by the evaluation command (integration) - Command `evaluate` of the control panel

Run by the team, not by a console user. It runs labelled pictures through the real pipeline, stores the run, its results and its points, and deletes the pictures and templates.

**Stories:** US-TEN10-006

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/control_panel/commands/evaluate_command.py` | New. `commands/` has only .gitkeep | `EvaluateCommand`: `run(dataset, model_versions)`, `_score`, `_store`, `_cleanup` [security] | US-TEN10-006 | - | ST-TEN10-006-IN-01 |
| `backend/apps/control_panel/main.py` | Extend (exists, skeleton). Skeleton `create_app` raises NotImplementedError | register the `evaluate` command | US-TEN10-006 | - | ST-TEN10-006-IN-02 |
| `backend/apps/control_panel/utils/pipeline_trial_runner_util.py` | New. `libs.pipeline` has only its door today | `PipelineTrialRunner`: `run_trial(sample)` (adapter over `libs.pipeline`) | US-TEN10-006 | - | ST-TEN10-006-IN-03 |
| `backend/libs/telemetry/ports/trial_runner_port.py` | New | `TrialRunnerPort`: `run_trial(sample) -> score, decision` | US-TEN10-006 | - | ST-TEN10-006-IN-04 |
| `backend/libs/telemetry/ports/labelled_dataset_port.py` | New | `LabelledDatasetPort`: `read_trials()`, `describe()` (TBD-Future: ABC's pictures) | US-TEN10-006 | - | ST-TEN10-006-IN-05 |
| `backend/libs/telemetry/services/folder_labelled_dataset_service.py` | New | `FolderLabelledDatasetService`: `read_trials`, `describe` (folder of labelled pictures under a test agreement) | US-TEN10-006 | - | ST-TEN10-006-IN-06 |
| `backend/libs/telemetry/services/evaluation_scoring_service.py` | New | `EvaluationScoringService`: `score(trials, threshold)`, `curve_points(trials)` (pure functions) | US-TEN10-006 | - | ST-TEN10-006-IN-07 |
| `backend/libs/telemetry/services/evaluation_recorder_service.py` | New | `EvaluationRecorderService`: `store_run(run, results, points)` (one transaction, insert only, writes the digest) [security] | US-TEN10-006 | - | ST-TEN10-006-IN-08 |
| `backend/libs/telemetry/services/test_evaluation_scoring_service.py` | New | `TestEvaluationScoringService` (J: FAR, FRR, APCER, BPCER at the threshold; curves) | US-TEN10-006 | - | ST-TEN10-006-IN-09 |
| `backend/libs/telemetry/services/test_evaluation_recorder_service.py` | New | `TestEvaluationRecorderService` (J: rollback leaves no partial run; digest written) | US-TEN10-006 | - | ST-TEN10-006-IN-10 |
| `backend/tests/accuracy/test_evaluate_command_accuracy.py` | New. `tests/accuracy/` has only .gitkeep | `TestEvaluateCommandAccuracy` (P, E, S: synthetic labelled set through the command, nothing but counts stored, start audit entry) | US-TEN10-006 | - | ST-TEN10-006-IN-11 |

**Steps: `EvaluateCommand.run`**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Read the data set and the model versions; write the start audit entry (who started it, when, data set, model versions). | `LabelledDatasetPort.describe`, `AuditService.record` |
| 2 | Run every labelled trial through the pipeline. | `TrialRunnerPort.run_trial`, `PipelineTrialRunner.run_trial` |
| 3 | Count wrong acceptances, wrong rejections, accepted attacks and refused live people at the chosen threshold; sweep thresholds and live-person scores for the two curves. | `EvaluationScoringService.score`, `EvaluationScoringService.curve_points` |
| 4 | Open a transaction; insert the run, the results and the points with their digest; commit or roll back (no partial run). | `EvaluationRecorderService.store_run` |
| 5 | Delete the pictures and templates of the run; only counts, rates and points stay. | `EvaluateCommand._cleanup` |

**Sequence: the evaluation run**

```mermaid
sequenceDiagram
  autonumber
  participant T as Team (operator)
  participant C as EvaluateCommand
  participant D as LabelledDatasetPort
  participant R as TrialRunnerPort
  participant S as EvaluationScoringService
  participant W as EvaluationRecorderService
  participant A as AuditService
  T->>C: evaluate --dataset --models
  C->>D: describe()
  C->>A: record(start of run)
  loop every labelled trial
    C->>R: run_trial(sample)
    R-->>C: score and decision
  end
  C->>S: score and curve_points
  C->>W: store_run (one transaction)
  alt failure part way
    W-->>C: rollback, no partial run
  end
  C->>C: delete pictures and templates
  C-->>T: run id, counts only
```


### 6.7 S7 Same switch and CSV rules as the Tenant Dashboard; epic test pack (integration) - Shared behaviour on both dashboards; isolation, roles, no live accuracy, build checks

Test work only. No production class is added.

**Stories:** US-TEN10-007, US-TEN10-008

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `frontend/tests/e2e/monitoring/switch-and-csv-both-dashboards.spec.ts` | New | Playwright: Table, Graph, Export CSV on TEN-01 and TEN-17 give the same behaviour and file rules | US-TEN10-007 | C-TEN10-04 | ST-TEN10-007-IN-01 |
| `backend/tests/security/telemetry/test_accuracy_speed_role_matrix.py` | New | `TestAccuracySpeedRoleMatrix`, `TestNoLiveAccuracy`, `TestAccuracySpeedDependencyAudit` (two tenants, Viewer, platform roles, console and key calls; live traffic does not move FAR or FRR; dependency audit) | US-TEN10-008 | C-TEN10-01 to C-TEN10-07 | ST-TEN10-008-IN-01 |
| `frontend/tests/e2e/monitoring/accuracy-speed-isolation.spec.ts` | New | Playwright: other tenant's gate or run id gives a plain message and nothing else | US-TEN10-008 | C-TEN10-01, C-TEN10-02 | ST-TEN10-008-IN-02 |

**Steps: Epic test pack (US-TEN10-008)**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Seed two tenants and a run for each; add live data. | Test helpers (EPIC-SEC-01), `FakeCheckRollupRepository`, `backend/tests/data/seed_test_data.py` (exists) |
| 2 | Send live gate traffic with known outcomes; read the page figures; assert FAR, FRR, APCER and BPCER do not move. | `TestNoLiveAccuracy` |
| 3 | Run the role and tenant matrix over console and key calls; try every call that would store or change a run or a target. | `TestAccuracySpeedRoleMatrix` |
| 4 | Run the dependency audit with Recharts in the lock file and the bill of materials. | `TestAccuracySpeedDependencyAudit`, Pipeline gates (EPIC-SEC-01) |


### 6.8 S8 Accuracy and Speed page: source line and parameter table (front end) - TEN-17 main view: source line and Parameters against targets

Page `AccuracySpeedPage` from `HF-TEN-17-accuracy-and-speed-dashboard.html`. The epic names the feature folder `features/dashboards`; this LLD uses the existing `features/monitoring`, as EPIC-TEN-01 does (Open point D-2).

**Stories:** US-TEN10-009

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `frontend/src/app/(tenant)/monitoring/accuracy/page.tsx` | New. Route not in the project structure list (Appendix B point 9); `src/app` has only .gitkeep | `page.tsx`: thin, renders `AccuracySpeedPage` | US-TEN10-009 | C-TEN10-01 | ST-TEN10-009-FE-01 |
| `frontend/src/constants/addressMap.ts` | New. File created by the first screen epic | `ROUTES.accuracySpeed = '/monitoring/accuracy'` (one entry) | US-TEN10-009 | - | ST-TEN10-009-FE-02 |
| `frontend/src/features/monitoring/components/AccuracySpeedPage/` | New. Folder `components/` has only .gitkeep (delete it) | `AccuracySpeedPage`: period and gate choice, Graph or Table state, which panels to draw | US-TEN10-009 | C-TEN10-01 | ST-TEN10-009-FE-03 |
| `frontend/src/features/monitoring/components/SourceLine/` | New | `SourceLine`: run date, people and trials, speed is live | US-TEN10-009 | C-TEN10-01 | ST-TEN10-009-FE-04 |
| `frontend/src/features/monitoring/components/ParameterStatusTable/` | New | `ParameterStatusTable`: Parameter, Value, Target, Status (also its table view) | US-TEN10-009 | C-TEN10-01 | ST-TEN10-009-FE-05 |
| `frontend/src/features/monitoring/components/StatusBadge/` | New | `StatusBadge`: text and shape for Met, Close to the limit, Not met, Not available (not colour alone) | US-TEN10-009 | C-TEN10-01 | ST-TEN10-009-FE-06 |
| `frontend/src/features/monitoring/services/accuracy.service.ts` | New. Beside `telemetry.service.ts` of EPIC-TEN-01 | `getParameters`, `getEvaluations`, `exportPanelCsv` | US-TEN10-009 | C-TEN10-01 | ST-TEN10-009-FE-07 |
| `frontend/src/features/monitoring/hooks/useKpiParameters.ts` | New | `useKpiParameters(period, gate)` | US-TEN10-009 | C-TEN10-01 | ST-TEN10-009-FE-08 |
| `frontend/src/features/monitoring/hooks/monitoring.keys.ts` | New. Shared with EPIC-TEN-01 | `monitoringKeys` (shared with EPIC-TEN-01) | US-TEN10-009 | - | ST-TEN10-009-FE-09 |
| `frontend/src/features/monitoring/schemas/accuracySchema.ts` | New | `parametersReplySchema`, `evaluationsReplySchema` (zod) | US-TEN10-009 | C-TEN10-01 | ST-TEN10-009-FE-10 |
| `frontend/src/features/monitoring/types/accuracy.types.ts` | New | `Parameter`, `ParameterStatus`, `SourceLine`, `EvaluationRun`, `CurvePoint` | US-TEN10-009 | C-TEN10-01 | ST-TEN10-009-FE-11 |
| `frontend/src/features/monitoring/index.ts` | Extend (exists, skeleton) | export `AccuracySpeedPage` (public door, F7) | US-TEN10-009 | - | ST-TEN10-009-FE-12 |
| `frontend/tests/e2e/monitoring/accuracy-parameters.spec.ts` | New | Playwright: source line, eight rows, statuses from the server, targets as targets, live or measured labels | US-TEN10-009 | C-TEN10-01 | ST-TEN10-009-FE-13 |
| `frontend/tests/ux/accuracy-speed.ux.spec.ts` | New | Playwright and axe: one case per HF state (main, table view, no evaluation run yet, evaluation older than 90 days); status not by colour alone | US-TEN10-009 | C-TEN10-01 | ST-TEN10-009-FE-14 |

**Steps: `AccuracySpeedPage` (story US-TEN10-009)**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Load the parameters; parse with the zod schema. | `useKpiParameters`, `parametersReplySchema` |
| 2 | Draw the source line: date of the latest run and the number of people and trials; the speed figures are live. | `SourceLine` |
| 3 | Draw the eight rows with value and unit, the target text and the status from the server; the page computes no status. | `ParameterStatusTable`, `StatusBadge` |
| 4 | Targets are drawn as targets, not commitments, until a run on ABC's pictures exists. | `ParameterStatusTable` |

**HF screen, states and the component that draws each block** (`HF-TEN-17-accuracy-and-speed-dashboard.html`; pictures `images/TEN-17-accuracy-and-speed-dashboard_main.png`, `_table-view.png`, `_no-evaluation-run-yet.png`, `_evaluation-older-than-90-days.png`)

| HF block | State | Component | Story |
|---|---|---|---|
| Page head: Accuracy and Speed Dashboard, Are we within the targets? | main, table view, no run, older run | `PageHeader` (shared layout piece) | US-TEN10-009 |
| Source line: Accuracy figures: evaluation run of ..., Speed figures are live | main, table view, older run | `SourceLine` in `ui/Alert` | US-TEN10-009 |
| Card Parameters against targets: Parameter, Value, Target, Status | main, table view, older run | `ParameterStatusTable`, `StatusBadge` in `ui/Card`, `ui/Table` | US-TEN10-009 |


### 6.9 S9 Threshold curve, spoof-check curve and speed by step (front end) - TEN-17 charts

Two line charts with Recharts (MIT, HLD 20.4) and the stacked step bar. Recharts is the only new library: it enters the lock file and the bill of materials (AC-SEC-TEN-17-16).

**Stories:** US-TEN10-010, US-TEN10-011

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `frontend/src/features/monitoring/components/ThresholdCurveChart/` | New | `ThresholdCurveChart`: FAR and FRR against the match threshold, chosen threshold marked, measured-run label | US-TEN10-010 | C-TEN10-02 | ST-TEN10-010-FE-01 |
| `frontend/src/features/monitoring/components/SpoofCurveChart/` | New | `SpoofCurveChart`: APCER and BPCER against the live-person score | US-TEN10-010 | C-TEN10-02 | ST-TEN10-010-FE-02 |
| `frontend/src/features/monitoring/components/StepTimeBar/` | New. Shared with EPIC-TEN-01 and the audit log detail panel (all in `features/monitoring`) | `StepTimeBar`: six stage averages and the total, live label | US-TEN10-011 | C-TEN10-03 | ST-TEN10-011-FE-01 |
| `frontend/src/features/monitoring/hooks/useKpiEvaluations.ts` | New | `useKpiEvaluations(runId, gate)` | US-TEN10-010 | C-TEN10-02 | ST-TEN10-010-FE-03 |
| `frontend/src/features/monitoring/hooks/useTelemetrySeries.ts` | Reuse (EPIC-TEN-01), not in repo. Created by EPIC-TEN-01 US-TEN01-008; not in the repo | `useTelemetrySeries(metric, period, step, gate)` (EPIC-TEN-01; reused for `step_time`) | US-TEN10-011 | C-TEN10-03 | ST-TEN10-011-FE-02 |
| `frontend/package.json` | New. No manifest in the repo yet (the front end scaffold has `src`, `tests`, `tokens` only) | dependency `recharts` (MIT) from the approved registry | US-TEN10-010 | - | ST-TEN10-010-FE-04 |
| `frontend/package-lock.json` | New. Not in the repo | lock file entry for `recharts` and its tree (name of the lock file follows the package manager chosen) | US-TEN10-010 | - | ST-TEN10-010-FE-05 |
| `frontend/tests/e2e/monitoring/accuracy-charts.spec.ts` | New | Playwright: both curves, chosen threshold marked, run label; speed by step with total; speed panel stays without a run | US-TEN10-010 | C-TEN10-02, C-TEN10-03 | ST-TEN10-010-FE-06 |

**Steps: Charts (stories US-TEN10-010, 011)**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Read the evaluations reply: curve points and the chosen threshold; draw FAR and FRR against the match threshold with the chosen value marked. | `useKpiEvaluations`, `ThresholdCurveChart` |
| 2 | Draw APCER and BPCER against the live-person score. | `SpoofCurveChart` |
| 3 | Each curve panel says its figure is measured, with the run date and size. | `SourceLine` |
| 4 | Read the `step_time` series: six averages and the total as the server sends them; the page adds nothing up. | `useTelemetrySeries`, `StepTimeBar` |
| 5 | Colours and chart scales are open (Appendix B point 9): text labels and a table view carry the meaning, not colour. | `ThresholdCurveChart`, `SpoofCurveChart` |

| HF block | State | Component | Story |
|---|---|---|---|
| Panel Threshold curve: FAR and FRR against the match threshold; text chosen threshold 0.42 sits between 0.40 and 0.45 | main | `ThresholdCurveChart` in `ui/Card` | US-TEN10-010 |
| Panel Spoof-check errors: APCER and BPCER against the live-person score | main | `SpoofCurveChart` in `ui/Card` | US-TEN10-010 |
| Panel Speed by step: Decode, Detect, Live-person check, Embed, Search, Record; Total 186 ms on average | main, no run | `StepTimeBar` in `ui/Card` | US-TEN10-011 |


### 6.10 S10 Graph or table switch and Export CSV for every panel (front end) - TEN-17 switch and export

The same two components as the Tenant Dashboard (FR-024.5): one behaviour on both screens (Open point D-5).

**Stories:** US-TEN10-012

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `frontend/src/features/monitoring/components/GraphTableSwitch/` | New. Shared with EPIC-TEN-01 US-TEN01-012; the epic's name `GraphTableSwitch` is the same | `GraphTableSwitch`: Graph and Table buttons, state kept by the page | US-TEN10-012 | C-TEN10-01, C-TEN10-02, C-TEN10-03 | ST-TEN10-012-FE-01 |
| `frontend/src/features/monitoring/components/ExportCsvButton/` | New. Shared with EPIC-TEN-01 US-TEN01-013; the epic 9c calls it `CsvExportButton` | `ExportCsvButton`: `onExport`, wait after 429; button off while a call runs | US-TEN10-012 | C-TEN10-04 | ST-TEN10-012-FE-02 |
| `frontend/src/features/monitoring/components/PanelTable/` | New | `PanelTable`: table view of a curve or the step times (Threshold, FAR %, FRR %; APCER, BPCER; Step, Average ms) | US-TEN10-012 | C-TEN10-02, C-TEN10-03 | ST-TEN10-012-FE-03 |
| `frontend/src/features/monitoring/hooks/useKpiExport.ts` | New | `useKpiExport(panel)` (mutation; `retryAfter`) | US-TEN10-012 | C-TEN10-04 | ST-TEN10-012-FE-04 |
| `frontend/tests/e2e/monitoring/accuracy-switch-export.spec.ts` | New | Playwright: Table shows the same numbers, Graph returns, Export CSV equals the table, limit message with the wait | US-TEN10-012 | C-TEN10-04 | ST-TEN10-012-FE-05 |

**Steps: `GraphTableSwitch` and `ExportCsvButton.onExport`**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Table: every panel (parameters, both curves, speed by step) shows the same numbers as a table; Graph returns to the charts. | `GraphTableSwitch`, `PanelTable` |
| 2 | Export CSV: one call for the panel in view; save the file the server sent; the page keeps no copy. | `useKpiExport`, `accuracy.service.exportPanelCsv` |
| 3 | 429: the standard message with the wait time; the button stays off until it ends. | `ExportCsvButton` |

| HF block | State | Component | Story |
|---|---|---|---|
| Buttons Graph, Table, Export CSV in the page head | main, table view, older run | `GraphTableSwitch`, `ExportCsvButton` | US-TEN10-012 |
| Table view: sub-title The same numbers as tables.; tables Threshold / FAR % / FRR %, Step / Average (ms) | table view | `PanelTable` | US-TEN10-012 |


### 6.11 S11 No evaluation run, old run, Viewer and refusals (front end) - TEN-17 states

Three small states and the refusal handling.

**Stories:** US-TEN10-013, US-TEN10-014

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `frontend/src/features/monitoring/components/NoEvaluationState/` | New | `NoEvaluationState`: No evaluation run yet; no accuracy figure and no status; speed panel stays | US-TEN10-013 | C-TEN10-01, C-TEN10-02 | ST-TEN10-013-FE-01 |
| `frontend/src/features/monitoring/components/EvaluationAgeBanner/` | New | `EvaluationAgeBanner`: run date, new measurement every quarter and after any model change (no button; the team runs it) | US-TEN10-013 | C-TEN10-01, C-TEN10-02 | ST-TEN10-013-FE-02 |
| `frontend/src/components/console/ReadOnlyNotice/` | Reuse (shared console piece; New if built here first). Shared console piece; built by the first epic that needs it | `ReadOnlyNotice` (shared) | US-TEN10-014 | C-TEN10-01, C-TEN10-04 | ST-TEN10-014-FE-01 |
| `frontend/src/components/console/RequestErrorNotice/` | Reuse (shared console piece; New if built here first). Shared console piece | `RequestErrorNotice` (shared) | US-TEN10-014 | C-TEN10-01, C-TEN10-04 | ST-TEN10-014-FE-02 |
| `frontend/src/features/monitoring/components/AccuracySpeedPage/` | New. Same folder as S8 | `AccuracySpeedPage`: `renderRefusal`, `renderViewerNotice`, 401 handling (same folder as S8) | US-TEN10-014 | C-TEN10-01, C-TEN10-04 | ST-TEN10-014-FE-03 |
| `frontend/tests/e2e/monitoring/accuracy-states.spec.ts` | New | Playwright: no run, old run, Viewer notice and no change control, refusals, session end | US-TEN10-013 | C-TEN10-01, C-TEN10-02 | ST-TEN10-013-FE-03 |

**Steps: States of `AccuracySpeedPage` (stories US-TEN10-013, 014)**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | No run for the tenant: show `NoEvaluationState` (no accuracy figure, no status for FAR, FRR, APCER, BPCER, ABC supplies the pictures before go-live); keep the live speed panel. | `NoEvaluationState`, `StepTimeBar` |
| 2 | Run older than 90 days: show the banner with the run date; the figures of that run stay. | `EvaluationAgeBanner` |
| 3 | Viewer: `ReadOnlyNotice`; no control that stores, starts or changes a run or a target exists on the page; reading, switching and exporting work. | `ReadOnlyNotice` |
| 4 | 403 (other tenant's id, platform user): plain message and nothing else; 401: go to sign-in; other failures: plain message and request id only. | `RequestErrorNotice` |

| HF block | State | Component | Story |
|---|---|---|---|
| Card No evaluation run yet: text, ABC supplies about 200 employees' pictures; Speed figures below are live | no evaluation run yet | `NoEvaluationState` using `EmptyState` | US-TEN10-013 |
| Banner The last evaluation is older than 90 days: run of ... | evaluation older than 90 days | `EvaluationAgeBanner` in `ui/Alert` | US-TEN10-013 |
| Read only alert (Viewer) | all | `ReadOnlyNotice` | US-TEN10-014 |


## 7. Contract ownership

| Contract | Method and path | Owner (story or epic) | Used by (stories) | Note |
|---|---|---|---|---|
| C-TEN10-01 | GET `/admin/v1/kpis/parameters` | US-TEN10-001 | US-TEN10-009, US-TEN10-012, US-TEN10-013, US-TEN10-014 | Console path Suggested (Appendix B point 7); same service as C-TEN10-05. |
| C-TEN10-02 | GET `/admin/v1/kpis/evaluations` | US-TEN10-003 | US-TEN10-010, US-TEN10-012, US-TEN10-013 | Console path Suggested; same service as C-TEN10-06. |
| C-TEN10-03 | GET `/admin/v1/kpis/series` | Reference only: owned by EPIC-TEN-01 C-TEN01-04 | US-TEN10-011, US-TEN10-012 | Reference only. Stand-in until EPIC-TEN-01 builds the route: S2 builds `SpeedMetricsService` and the allow-list entries; the front end mocks the route from the contract. |
| C-TEN10-04 | GET `/admin/v1/kpis/{panel}?format=csv` | US-TEN10-004 | US-TEN10-012, US-TEN10-014 | Implemented by `CsvOnlyRoute` so JSON routes keep their paths. Overlaps C-TEN01-05 for the series panel: Open point D-1. |
| C-TEN10-05 | GET `/v1/telemetry/parameters` | US-TEN10-005 | - | Annex D.3; key-based. |
| C-TEN10-06 | GET `/v1/telemetry/evaluations` | US-TEN10-005 | - | Annex D.3; key-based. |
| C-TEN10-07 | GET `/v1/telemetry/series` | US-TEN10-005 | - | Annex D.3; also C-TEN01-02 of EPIC-TEN-01 (same path, not listed in `contract-overlaps.md`): Open point D-1. |

Every contract has one owner. C-TEN10-03 is reference only: owned by EPIC-TEN-01 C-TEN01-04.


### 7a. OWASP control table

Secure coding baseline rows. Codes A01 to A10 are an internal tag, not a claim of compliance. Platform controls are reused by name (EPIC-SEC-01). {blue}CR-baseline{/blue} applies to all rows (Appendix B point 12). Several criteria have two rows where two classes carry the control.

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | A user of tenant A cannot read tenant B: the tenant comes from the session; another tenant's gate is refused | US-TEN10-001 to 003, 005, 008, 014 | tenant_kpi_scope_dependency.require_kpi_reader | ST-TEN10-001-BE-03 | AC-SEC-TEN-17-01 | Reuse TenantScopeService (EPIC-SEC-01) |
| A01 | A run id of another tenant answers like an unknown id and is recorded | US-TEN10-003 | EvaluationService.get_run_detail | ST-TEN10-003-BE-04 | AC-SEC-TEN-17-01 | Reuse Repositories rule (EPIC-SEC-01); New service |
| A01 | Key-based calls are refused for a missing, wrong, revoked or out-of-scope key; the tenant is the tenant of the key | US-TEN10-005 | ApiKeyAuthenticationService.authenticate | ST-TEN10-005-BE-01 | AC-SEC-TEN-17-02 | Reuse ApiKeyAuthenticationService (EPIC-SEC-01) |
| A01 | A Viewer can read and export but no call stores, starts or changes a run or a target (none exists; write methods are refused) | US-TEN10-008, 014 | kpi_write_refusal_router.refuse_write | ST-TEN10-001-BE-02 | AC-SEC-TEN-17-03 | Reuse RolePermissionPolicy (EPIC-SEC-01) |
| A01 | Platform Super Admin and Platform Support are refused on the tenant routes until a decision gives them a right | US-TEN10-001, 003, 008, 014 | tenant_kpi_scope_dependency.require_kpi_reader | ST-TEN10-001-BE-03 | AC-SEC-TEN-17-04 | Reuse RolePermissionPolicy (EPIC-SEC-01) |
| A02 | Replies and files hold counts, rates and times only: no photo, template, employee id or test picture id | US-TEN10-002 to 004 | KpiViewService.strip | ST-TEN10-001-BE-07 | AC-SEC-TEN-17-10 | Reuse Presenters rule (EPIC-SEC-01); New allow-list |
| A02 | No test picture and no template made from it stays in the tenant's data after a run | US-TEN10-006 | EvaluateCommand.run | ST-TEN10-006-IN-01 | AC-SEC-TEN-17-11 | New (epic-specific) |
| A02 | A CSV download tells browsers and proxies not to store it | US-TEN10-004, 012 | KpiCsvPresenter.headers | ST-TEN10-004-BE-05 | AC-SEC-TEN-17-14 | Reuse no-store middleware (EPIC-SEC-01) |
| A03 | Period, gate, panel, metric, step, run id and format are checked on the server; the error names the field | US-TEN10-001 to 005 | TelemetryQueryPolicy.check_period | ST-TEN10-001-BE-08 | AC-SEC-TEN-17-06 | Reuse request schemas (EPIC-SEC-01); New rules |
| A03 | Hostile text in the parameters is plain text; queries are parameterised | US-TEN10-001 to 005 | DatabaseEvaluationRunRepository.list_runs | ST-TEN10-003-BE-08 | AC-SEC-TEN-17-07 | Reuse Repositories rule (EPIC-SEC-01) |
| A03 | A group name that begins with =, +, - or @ is neutralised in the CSV | US-TEN10-004 | KpiCsvPresenter.neutralise_cell | ST-TEN10-004-BE-05 | AC-SEC-TEN-17-08 | New (epic-specific; EPIC-TEN-01 shares it) |
| A04 | The status of a parameter is computed on the server from the stored value and target; no request value changes it | US-TEN10-001 | ParameterStatusService.status_of | ST-TEN10-001-BE-10 | AC-SEC-TEN-17-05 | New (epic-specific) |
| A04 | Repeated exports above the rate are limited with the wait time; exports above the row cap are refused | US-TEN10-004, 012 | kpi_export_limit_dependency.limit_kpi_export | ST-TEN10-004-BE-04 | AC-SEC-TEN-17-09 | Reuse RateLimitService (EPIC-SEC-01) |
| A04 | A series request for more points than the maximum is refused | US-TEN10-002 | SeriesQuerySchema.check_max_points | ST-TEN10-002-BE-07 | AC-SEC-TEN-17-09 | Reuse RateLimitService and size limits (EPIC-SEC-01); New cap |
| A05 | Any failure answers with the standard failure body, no stack, query or path | US-TEN10-001 to 004, 014 | kpi_parameters_router.get_parameters | ST-TEN10-001-BE-01 | AC-SEC-TEN-17-15 | Reuse Base exception and exception handler (EPIC-SEC-01) |
| A06 | Recharts comes only from the approved registry, is in the lock file and the bill of materials; critical and high findings with a fix stop the build | US-TEN10-008, 010 | TestAccuracySpeedDependencyAudit.test_audit_blocks_critical | ST-TEN10-008-IN-01 | AC-SEC-TEN-17-16 | Reuse Pipeline gates (EPIC-SEC-01) |
| A07 | N/A | - | N/A | - | - | Sign-in, second factor and session are the shared platform controls (EPIC-LGN-01, EPIC-SEC-01); this epic has no sign-in |
| A08 | Stored evaluation results cannot be changed through the console or the API; a change made behind the application is detected by a digest | US-TEN10-003, 006 | EvaluationRecorderService.store_run | ST-TEN10-006-IN-08 | AC-SEC-TEN-17-12 | New (epic-specific; insert-only database role) |
| A09 | A CSV export and a refused request are audited: who, panel, period, when, result | US-TEN10-004 | CsvExportService.record_export | ST-TEN10-004-BE-06 | AC-SEC-TEN-17-13 | Reuse AuditService (EPIC-SEC-01) |
| A09 | The start of an evaluation run is audited: who, when, data set, model versions | US-TEN10-006 | EvaluateCommand.run | ST-TEN10-006-IN-01 | AC-SEC-TEN-17-13 | Reuse AuditService (EPIC-SEC-01) |
| A10 | N/A | - | N/A | - | - | No outside call: the evaluation reads a local folder and the charts are bundled at build time from the approved registry |


## 8. Integration and Dependencies


### 8.1 What this epic needs from others

| Needs | From | Status | Where used | How reached | Stand-in until it exists |
|---|---|---|---|---|---|
| Check log roll-ups (hourly bands, stage times), roll-up job, series route | EPIC-API-02 (log), EPIC-TEN-01 (roll-up, series C-TEN01-04) | INTERNAL-CONFIRMED | S2, S9 | `CheckRollupRepository`, `RollupService`, the series route | `FakeCheckRollupRepository`; front-end mock of the series route |
| Evaluation runs on labelled pictures | Evaluate command (this epic), Annex E | INTERNAL-CONFIRMED | S3, S6 | Tables of migration 0007 | `SyntheticLabelledDataset` |
| Match strictness (chosen threshold) | EPIC-TEN-06 (default 0.42) | INTERNAL-CONFIRMED | S3 | `ChosenThresholdPort` | `FixedThreshold` (0.42) |
| Graph/Table switch and CSV rules (FR-024.5) | EPIC-TEN-01 | INTERNAL-CONFIRMED | S4, S10 | Shared components and services in `features/monitoring`, `libs/telemetry` | Build here first if TEN-01 is later; same file names |
| Load test run (throughput, server errors under load) | EPIC-API-09 (FR-042, FR-045.2) | INTERNAL-TBD-Future | S1 | `LoadRunPort.latest_load_results` | `FakeLoadRun` (no run: shown as live only) |
| ABC's labelled pictures (about 200 employees, attack set) | Customer and acceptance activity (Annex E.3, E.10) | INTERNAL-TBD-Future | S6 | `LabelledDatasetPort.read_trials` (folder under a test agreement) | `SyntheticLabelledDataset` |
| Pipeline for a trial | `libs/pipeline` (EPIC-API-02, 03, 04) | INTERNAL-CONFIRMED | S6 | `TrialRunnerPort` via `PipelineTrialRunner` | `FakeTrialRunner` |
| Guards, tenant scope, key guard, audit, rate limit, standard error, no-store header | EPIC-SEC-01 | INTERNAL-CONFIRMED | S1 to S6 | Platform classes below | Test principals and fakes |
| Role rules (Viewer) | EPIC-TEN-09 | INTERNAL-CONFIRMED | S11 | Role in the session | Test principal with role 20002 |
| Console shell, ui kit | Shell work (D-7) | INTERNAL-CONFIRMED | S8 to S11 | 6.0 components | Bare elements with the ported class names |

The LLD of EPIC-SEC-01 is written in parallel. Until it exists, this LLD cites the platform classes by the names of `EPIC-SEC-01-security-baseline/epic.json` section 9c. {blue}The method names in the second column are assumed (Suggested) and are confirmed or renamed when the platform LLD lands; no platform control is redesigned here.{/blue}

| Platform class | Assumed method | Used here for | Source |
|---|---|---|---|
| SessionAuthenticationService | `authenticate(request) -> Principal` (user id, role, tenant id; platform users have no tenant) | Valid session, 15-minute idle end; refuse when the check itself fails (AC-SEC-PLT-23) | EPIC-SEC-01 US-SEC01-001, 015 |
| TenantScopeService | `tenant_for(principal) -> tenant id` | The only source of the tenant filter; request identifiers are ignored (AC-SEC-PLT-02) | EPIC-SEC-01 US-SEC01-002 |
| RolePermissionPolicy | `allows(principal, action) -> bool` | Role rules for 10001, 10002, 20001, 20002; applied again on every direct call (AC-SEC-PLT-03) | EPIC-SEC-01 US-SEC01-001, 003 |
| RateLimitService | `hit(key, rule)` raises the rate-limit exception with the wait time | Per user or caller limits, 429 with Retry-After (AC-SEC-PLT-21) | EPIC-SEC-01 US-SEC01-011 |
| AuditService | `record(entry)` (who, what, target, when, result) | Append-only audit of actions and refusals (AC-SEC-PLT-45, 47) | EPIC-SEC-01 US-SEC01-018 |
| Base exception and exception handler | `handle(exc) -> standard failure body` | One failure body, no stack, query or path (AC-SEC-PLT-23, 28) | EPIC-SEC-01 US-SEC01-026 |
| Header, CORS and no-store middleware | applies headers to every reply | No-store on sensitive routes, header set (AC-SEC-PLT-10, 25) | EPIC-SEC-01 US-SEC01-021 |
| Request schemas rule and repositories rule | parameterised queries only, tenant filter plus row-level security | AC-SEC-PLT-12, 13, 16 | EPIC-SEC-01 US-SEC01-005, 006 |
| Pipeline gates | dependency audit, secrets scan, lock-file install | AC-SEC-PLT-31 to 35 | EPIC-SEC-01 US-SEC01-023 |
| ApiKeyAuthenticationService | `authenticate(key) -> Principal(tenant, scope)` | Key-based telemetry calls (AC-SEC-PLT-01, 02, 23) | EPIC-SEC-01 US-SEC01-001 |


### 8.2 Ports and stand-ins

| Port (named interface) | Methods | Needed from | Stand-in | Resolution trigger |
|---|---|---|---|---|
| `LoadRunPort` | `latest_load_results(tenant_id)` | EPIC-API-09 (load-test run stored as an evaluation run with throughput and error figures) | `FakeLoadRun` | ABC accepts the load and accuracy test plan (Annex E, Q-006) |
| `LabelledDatasetPort` | `read_trials()`, `describe()` | ABC pictures (Annex E.3, E.10) | `SyntheticLabelledDataset` | ABC names who supplies the pictures and when (Q-005) |
| `TrialRunnerPort` | `run_trial(sample)` | `libs/pipeline` | `FakeTrialRunner` | Pipeline built (EPIC-API-02) |
| `ChosenThresholdPort` | `chosen_threshold(tenant_id)` | EPIC-TEN-06 | `FixedThreshold` (0.42) | TEN-06 policy lib built |
| `CheckRollupRepository.speed_rows` | `speed_rows(tenant_id, period, gate)` | EPIC-TEN-01 roll-up | `FakeCheckRollupRepository` | TEN-01 roll-up built |

| TBD or point (as in the stories) | Stories (no.) | Resolution in this LLD |
|---|---|---|
| Appendix B point 1: targets on the HF page differ from FR-043 (the server uses FR-043) | TEN10-001 | Point 1: The server prints the FR-043 targets; the HF numbers are illustrative; shown values would be Not met against them. |
| Appendix B point 6: status side of two-sided targets and the 80 percent rule | TEN10-001 | Point 6: 80 percent rule built as Suggested; two-sided targets: lower end for Met, upper end as the limit; throughput target from the server class setting. |
| TBD-Future EPIC-API-09: load-test run for throughput and server errors | TEN10-001 | Port `LoadRunPort`, stand-in `FakeLoadRun`: throughput and error figures show as live only until a load run is stored. |
| Appendix B point 6: throughput target depends on the server class in use | TEN10-002 | Point 6: 80 percent rule built as Suggested; two-sided targets: lower end for Met, upper end as the limit; throughput target from the server class setting. |
| TBD-Future EPIC-API-09: load-test run for server errors and throughput | TEN10-002 | Port `LoadRunPort`, stand-in `FakeLoadRun`: throughput and error figures show as live only until a load run is stored. |
| Appendix B point 8: where a benchmark run belongs and whether platform roles may read a tenant's figures | TEN10-003 | Point 8: Platform roles refused; a benchmark run is shown to no tenant; Viewer reads and exports. |
| Appendix B point 3: sample sizes of Annex E | TEN10-003 | Point 3: The source line is worded as number of people and trials from the run, not 200 pictures. |
| Appendix B point 10: same CSV rules as the Tenant Dashboard (EPIC-TEN-01) | TEN10-004 | Point 10: Switch and CSV are built once and tested on both screens (S7). |
| TBD-Future (customer): ABC names who supplies the labelled pictures and when (Annex E.10, Q-005) | TEN10-006 | Port `LabelledDatasetPort`, stand-in `SyntheticLabelledDataset`; the real folder is read once ABC names the supplier. |
| TBD-Future EPIC-API-09: validation and load test under the acceptance plan (FR-045.2, Annex E) | TEN10-006 | Port `LoadRunPort`, stand-in `FakeLoadRun`: throughput and error figures show as live only until a load run is stored. |
| Appendix B point 11: test agreement for the pictures (Q-015) | TEN10-006 | Point 11: Pictures live only in the command's working folder under the test agreement and are deleted after the run. |
| EPIC-TEN-01 owns FR-024.5 and the shared components (Appendix B point 10); the Tenant Dashboard story ids are TBD-Future until that story set is final | TEN10-007 | Point 10: Switch and CSV are built once and tested on both screens (S7). Shared files with EPIC-TEN-01 (S4, S10); story ids of TEN-01 are filled in when its story set is final. |
| Appendix B point 1: the HF page shows weaker targets than FR-043 (the page prints the server's targets) | TEN10-009 | Point 1: The server prints the FR-043 targets; the HF numbers are illustrative; shown values would be Not met against them. |
| Appendix B point 2: HF table value differs from the curve at the chosen threshold | TEN10-009 | Point 2: The table value is the curve value at the chosen threshold; one source (`EvaluationService`) feeds both. |
| Appendix B point 3: source line worded as people and trials | TEN10-009 | Point 3: The source line is worded as number of people and trials from the run, not 200 pictures. |
| Appendix B point 2: HF curve and table disagree at the chosen threshold | TEN10-010 | Point 2: The table value is the curve value at the chosen threshold; one source (`EvaluationService`) feeds both. |
| Appendix B point 9: colours and chart scales are open | TEN10-010 | Point 9: Route added to the structure doc; colours and scales fixed with the design system; status carries text and shape. |
| Appendix B point 9: chart scales and colours | TEN10-011 | Point 9: Route added to the structure doc; colours and scales fixed with the design system; status carries text and shape. |
| Appendix B point 10: same switch and CSV rules as EPIC-TEN-01 (shared components) | TEN10-012 | Point 10: Switch and CSV are built once and tested on both screens (S7). |
| Appendix B point 4: no console control to start a measurement; the team runs it (the HF banner says Run a new measurement) | TEN10-013 | Point 4: No console control to start a run; `EvaluationAgeBanner` says the team runs it each quarter and after a model change. |
| Appendix B points 8 and 13: Viewer role and platform roles on this screen | TEN10-014 | Point 8: Platform roles refused; a benchmark run is shown to no tenant; Viewer reads and exports. Point 13: Role names aligned in the HLD. |


### 8.3 What other epics need from this epic

| Epic | Needs | Provided by |
|---|---|---|
| EPIC-TEN-01 Tenant dashboard | The same step bar and CSV rules; speed metric names on the series allow-list | `StepTimeBar`, `SeriesQuerySchema` (S2, S9) |
| EPIC-API-09 NFR and acceptance | A place to store the load-test and accuracy runs and a command that runs the evaluation | `EvaluationRecorderService.store_run`, `EvaluateCommand` (S6), tables of migration 0007 |
| EPIC-TEN-06 Match strictness | A page that marks the strictness in force on the curve | `ThresholdCurveChart` (S9) |


### 8.4 Risks

| Risk | Effect | Handling |
|---|---|---|
| Targets on the HF page differ from FR-043 | Shown values would be Not met | Server prints FR-043 targets; HF numbers are illustrative (point 1) |
| Accuracy needs ABC's pictures, not yet supplied (Q-005) | No accuracy figures at go-live | Page shows No evaluation run yet; synthetic set tests the command |
| Same path or file named by two epics (series call, CSV route, switch) | Two builds of one thing | Open points D-1, D-5 |
| Customer pictures are personal data | Privacy exposure | Test agreement first; pictures deleted after the run; counts only stored (point 11) |


## 9. Build order

| Step | What | Needs | Stories | Stand-in used |
|---|---|---|---|---|
| 1 | `TelemetrySettings`, `TelemetryQueryPolicy`, `ParameterTargetPolicy`, `ParameterStatusService`, exceptions, fakes | Nothing | US-TEN10-001 | - |
| 2 | Migration 0007, models, three evaluation repositories, `EvaluationService`, `PolicyThresholdService` | Step 1 | US-TEN10-003 | `FixedThreshold` |
| 3 | `EvaluationScoringService`, `EvaluationRecorderService`, `EvaluateCommand`, `PipelineTrialRunner`, dataset port | Step 2 | US-TEN10-006 | `SyntheticLabelledDataset`, `FakeTrialRunner` |
| 4 | `SpeedMetricsService`, roll-up columns and job additions, series allow-list | EPIC-TEN-01 roll-up | US-TEN10-002 | `FakeCheckRollupRepository` |
| 5 | `ParametersService`, `kpi_parameters_router`, `kpi_write_refusal_router`, scope dependency, presenter | Steps 2, 4 | US-TEN10-001 | `FakeLoadRun` |
| 6 | `kpi_evaluations_router` | Step 2 | US-TEN10-003 | - |
| 7 | CSV: route class, export router, presenter, limit, `CsvExportService` panels | Steps 5, 6 | US-TEN10-004 | - |
| 8 | Key-based routers, query schema, presenter | Steps 5, 6, 4 | US-TEN10-005 | - |
| 9 | Front end: route, service, schema, hook, page, source line, parameter table, states | Contracts of steps 5, 6; shell | US-TEN10-009, 013, 014 | Mock server |
| 10 | Recharts, curves, step bar, switch, export button, panel tables | Steps 7, 9 | US-TEN10-010, 011, 012 | Mock of the series route |
| 11 | Shared switch and CSV test on both dashboards; role matrix; dependency audit | All | US-TEN10-007, 008 | - |


## 10. Test plan summary

Test letters follow the stories' test plans: **J** unit (pytest for the back end, Vitest for the front end; the letter J is kept from the skill, where it stood for Jest), **P** API (pytest), **E** end to end (Playwright), **C** contract (pytest and Playwright), **S** security (pytest API or Playwright, one per `AC-SEC` criterion), **UX** one case per screen and state (Playwright, `tests/ux`, added by this LLD from the HF states).

Counts are taken from the stories' test plans (`STORIES-TEN-10-accuracy-and-speed-dashboard.html`): **146 cases** (J 37, P 22, E 25, C 18, S 44). Tools: pytest (back end), Vitest and Playwright (front end). Accuracy and load figures come from `tests/accuracy` and `tests/load` (EPIC-API-09).

| Story | Type | J | P | E | C | S | All |
|---|---|---|---|---|---|---|---|
| US-TEN10-001 | BE | 7 | 7 | 0 | 1 | 6 | 21 |
| US-TEN10-002 | BE | 3 | 3 | 0 | 1 | 6 | 13 |
| US-TEN10-003 | BE | 6 | 6 | 0 | 1 | 7 | 20 |
| US-TEN10-004 | BE | 1 | 1 | 0 | 1 | 8 | 11 |
| US-TEN10-005 | BE | 0 | 0 | 0 | 3 | 3 | 6 |
| US-TEN10-006 | INT | 0 | 2 | 2 | 0 | 3 | 7 |
| US-TEN10-007 | INT | 0 | 2 | 2 | 0 | 0 | 4 |
| US-TEN10-008 | INT | 0 | 1 | 1 | 0 | 4 | 6 |
| US-TEN10-009 | FE | 9 | 0 | 9 | 1 | 0 | 19 |
| US-TEN10-010 | FE | 3 | 0 | 3 | 1 | 1 | 8 |
| US-TEN10-011 | FE | 3 | 0 | 3 | 1 | 0 | 7 |
| US-TEN10-012 | FE | 2 | 0 | 2 | 4 | 2 | 10 |
| US-TEN10-013 | FE | 2 | 0 | 2 | 2 | 0 | 6 |
| US-TEN10-014 | FE | 1 | 0 | 1 | 2 | 4 | 8 |
| Total |  | 37 | 22 | 25 | 18 | 44 | 146 |

**Security (S).** One S case per `AC-SEC-TEN-17` criterion of every story that carries it (44 cases in the stories), grouped by the code of 7a. The dedicated OWASP, negative-case and performance suites (O, N, F) are listed here by name once their skills exist.

**UX per screen and state** (added by this LLD; Playwright with axe, `frontend/tests/ux/accuracy-speed.ux.spec.ts`):

| Case | Screen and state | Check |
|---|---|---|
| UX-TEN17-01 | TEN-17 main | Source line, eight rows with text and shape status, two curves with legends, step bar with total, Graph/Table/Export buttons, Viewer notice |
| UX-TEN17-02 | TEN-17 table view | The same numbers as tables for parameters, both curves and steps; sub-title; the table of the spoof curve is added |
| UX-TEN17-03 | TEN-17 no evaluation run yet | No accuracy figure and no status; ABC supplies the pictures sentence; speed panel stays |
| UX-TEN17-04 | TEN-17 evaluation older than 90 days | Banner with the run date; figures stay; no button to run a measurement |

**Journeys.** WF: none owned here (the page is reached from the menu). IT: shared switch and CSV rules on both dashboards (US-TEN10-007: 2 E, 2 P); isolation and roles (US-TEN10-008: 1 E, 1 P, 4 S); evaluation run (US-TEN10-006: 2 E, 2 P, 3 S).


## 11. Open points with a suggested answer

Appendix B points of the epic (AB-1 to AB-13) and design questions met while writing (D-1 to D-8). {blue}Blue = Suggested, to confirm.{/blue}

| # | Open point | Suggested answer | Owner |
|---|---|---|---|
| AB-1 | Targets on TEN-17 differ from FR-043 | {blue}Take the targets from FR-043; the HF numbers are illustrative; update the HF page.{/blue} | ABC / Deepmindz |
| AB-2 | Illustrative figures: curve (FAR 0.4%, FRR 1.3% at 0.42) and table (0.04%, 1.8%) disagree | {blue}Table value equals the curve value at the chosen threshold.{/blue} | Deepmindz design |
| AB-3 | Sample size: T-D7 says about 200 pictures; Annex E needs more trials | {blue}Ask ABC for the Annex E sizes; word the source line as people and trials.{/blue} | ABC / Deepmindz |
| AB-4 | Who supplies pictures, records attacks, runs the evaluation and when | {blue}Deepmindz runs it each quarter and after a model change; add dates to the acceptance plan.{/blue} | ABC |
| AB-5 | Validation on ABC's pictures is acceptance (EPIC-API-09); does a missed target stop go-live | {blue}Keep the split; the owner confirms the go-live gate.{/blue} | Project owner |
| AB-6 | 80 percent rule is Suggested; two-sided targets and the throughput server class | {blue}Confirm 80 percent; lower end for Met, upper end as the limit; server class from the deployment.{/blue} | ABC |
| AB-7 | Paths: `/v1/telemetry` (key) against `/admin/v1` (cookie) | {blue}Console counterparts under `/admin/v1/kpis/*` sharing one service.{/blue} | Deepmindz architect |
| AB-8 | Viewer role; platform roles; where a benchmark run belongs | {blue}Add the Viewer to the HLD; platform roles have no access; a benchmark run is shown to no tenant.{/blue} | ABC / product owner |
| AB-9 | Route `(tenant)/monitoring/accuracy` not in the structure list; colours and chart scales | {blue}Add the route; fix scales and colour rules with the design system.{/blue} | Deepmindz design |
| AB-10 | Switch and CSV are used here but owned by EPIC-TEN-01 | {blue}Build once as shared components; test on both screens.{/blue} | Deepmindz |
| AB-11 | Customer pictures are personal data; test agreement and scope open (OI-003, Q-015) | {blue}Sign the agreement before the first run; keep pictures out of the tenant's data.{/blue} | ABC counsel |
| AB-12 | Secure coding baseline treated as change request (Q-018) | {blue}Keep; list as CR-baseline on a later invoice.{/blue} | Project owner |
| AB-13 | TLS 1.3 against 1.2 or higher; auditor against Administrator and Viewer | {blue}Align wording and role names.{/blue} | Deepmindz |
| D-1 | Overlaps not in `contract-overlaps.md`: C-TEN10-07 equals C-TEN01-02 (`/v1/telemetry/series`); C-TEN10-04 (`/kpis/{panel}?format=csv`) covers C-TEN01-05 (series CSV) | {blue}EPIC-TEN-01 owns the series routes and the series CSV; EPIC-TEN-10 keeps the other panels. Both are built in one file, so only the owner line changes.{/blue} | Deepmindz architect |
| D-2 | The epic names the feature folder `features/dashboards` and `components/console` for shared pieces; the structure doc and EPIC-TEN-01 use `features/monitoring` | {blue}Use `features/monitoring`; keep all dashboard pieces there (F5, F17).{/blue} | Deepmindz |
| D-3 | `check_rollups` has no latency or stage columns in Annex C | {blue}Add `latency_bands`, `stage_ms_sums`, `check_count`, `error_count` to Annex C.2; fold into migration 0005 if unreleased.{/blue} | Deepmindz architect |
| D-4 | Annex C has no `kind` or `result_digest` on `evaluation_runs`; the A08 control needs the digest | {blue}Add both columns to Annex C.2 and migration 0007.{/blue} | Deepmindz architect |
| D-5 | Names differ between the epic (`CsvExportButton`) and EPIC-TEN-01 (`ExportCsvButton`) | {blue}Use `ExportCsvButton` and `GraphTableSwitch` of EPIC-TEN-01.{/blue} | Deepmindz |
| D-6 | `libs/telemetry` imports `libs/policy` (same layer in `structure.config.json`) | {blue}Allowed one way only through `ChosenThresholdPort`; if `check_structure.py` refuses, wire the adapter in `apps/control_panel` and the admin dependency.{/blue} | Deepmindz architect |
| D-7 | Who builds the console shell, ui kit, ported stylesheet, `ReadOnlyNotice`, `RequestErrorNotice` | {blue}One shell sub-task before the first screen epic; the first epic that needs a shared piece builds it.{/blue} | Deepmindz |
| D-8 | Test fakes location (`libs/telemetry/ports/telemetry_fakes.py`) | {blue}Confirm with `check_structure.py`; move under `tests/` if needed.{/blue} | Deepmindz |


## 12. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First LLD (pass 1) for EPIC-TEN-10: 11 slices, 7a OWASP control table, ports and stand-ins, build order, test plan, open points. | Deepmindz |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.
