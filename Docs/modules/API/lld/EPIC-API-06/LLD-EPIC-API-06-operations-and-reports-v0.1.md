# LLD EPIC-API-06 Operations and reports (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Letter J keeps its meaning of back-end unit test (here pytest, beside the code); P is an API test in `tests/api`, E end-to-end, C contract, S security.

## 1. Purpose, scope and status

This is the low-level design of the means to run FDAPI: health routes (alive, ready), the metrics route, a request id and a process time on every reply, stage timings in each recognition reply, and ready-made downloadable reports with optional scheduled delivery. It is back end only. No screen belongs to this epic (the log and usage views are in EPIC-TEN-07 and EPIC-TEN-08).

| Item | Count or value |
|---|---|
| Stories | 11 (9 back end, 2 integration; US-API06-011 is the test pack) |
| Contracts | 10 (all owned here) |
| Screens | 0 (API-only epic) |
| Slices | 7 (A health routes, B metrics, C request id and process time, D stage timings, E reports in four parts E1 to E4, F monitoring hook-up, G test pack) |
| File rows | 70 |
| Classes (distinct) | 58 |
| Reserved sub-tasks | 70 |
| Criteria | 33 (15 functional AC-API-06, 18 security AC-SEC-API-06) |
| Phase note | FR-025 (slices A to D, F) is Phase 1 and stated. {blue}FR-026 (slice E, reports and schedule) is Phase 2 in the FRD; its stories and criteria stay blue until the owner decides (Appendix B 1). The slice is designed now so that it can be built or postponed as a block.{/blue} |
| Sources and versions | Epic v0.1 and stories v0.1 (5 Dec 2026); HLD v0.9 (5.3 J5, 5.5, 15, 19.4); Annex C, D, G; security baseline v0.1; Project Structure v0.2; EPIC-SEC-01 epic and stories v0.1 (its LLD is written in parallel; its classes are cited by the names of its section 9c) |
| Status | Draft for review. Pass 1 (LLD document). Pseudo-code comes after acceptance. |

## 2. Approach in plain words

- **Reuse first.** Guards, request validator, repeat protection, audit, log masking, queue schema, no-store header and outside-call client belong to EPIC-SEC-01. Reports and health only use them.
- **Probes are tiny and honest.** Alive means the process runs and nothing else is tested. Ready means models loaded and database reachable; any doubt gives 503. The body is a status word only.
- **One place for the request id.** `TracingService` makes or accepts the id and sets the log context; the middleware puts it and the process time on every reply, also on 401, 413, 429 and 503. The header rule itself is the `SafeHeaderService` of EPIC-API-05.
- **Metrics without people.** Labels are route templates, status classes and stage names. Never a tenant, key, employee name or id.
- **Reports are jobs.** A request creates a job and returns its id; the worker builds a CSV in the tenant's own export folder; the download is a short-lived signed link; files go after 30 days. Every row comes from one tenant.
- **Libraries do not import each other.** The app joins them (the readiness probes), or a port does (report data, report storage, tenant users).
- **Never block.** Check logs and usage (EPIC-TEN-07, -08), tenant users (EPIC-TEN-09) and the e-mail sender (EPIC-LGN-01 and -TEN-09) are reached through ports with stand-ins (section 8). Class limits hold: 250 lines a class, 30 lines a method.

## 3. Reuse and change register

Skeleton facts (seen with `ls` on 5 Dec 2026): `apps/recognition_api/routers/health/health_router.py` exists with an empty `APIRouter(prefix="/health")`. `apps/admin_api/routers/monitoring/` holds `dashboard_router.py` and `logs_router.py` stubs; `admin_api` has no `routers/health/` folder. `libs/observability/__init__.py` exists and is empty; so are all other libraries. `libs/reports` does not exist. `apps/worker/tasks`, `apps/scheduler/tasks`, `backend/config`, `recognition_api/dependencies` and `middleware` hold only `.gitkeep`. `backend/Dockerfile` copies apps, libs and config and has no HEALTHCHECK. `backend/migrations/versions` holds `.gitkeep`.

| Item | Platform or domain | In the skeleton today | Action | Story |
|---|---|---|---|---|
| `HealthRouter` in `recognition_api` | domain (module M007) | empty router stub | extend | 001 to 003 |
| Health router in `admin_api` | domain | folder missing | {blue}new (Appendix B 8: same routes on both apps){/blue} | 001 to 003 |
| `libs/observability` services, ports, policies, models | technical layer | empty `__init__.py` | extend: add files | 002 to 004 |
| `RequestIdMiddleware` | platform (EPIC-SEC-01) | not built | extend: process-time header, error paths, header rule | 004 |
| `SafeHeaderService` | EPIC-API-05 | not built | reuse | 004 |
| `CheckPipelineService`, stage timing call sites | EPIC-API-02 | not built | reuse; this epic adds `StageTimerService` and the reply block | 005 |
| `libs/reports` (new library) | core layer | does not exist | {blue}new; add `reports` to the core layer of `structure.config.json` (it joins telemetry, usage and audit through ports){/blue} | 006 to 009 |
| `reports_router.py`, `report_schedules_router.py` | domain | `routers/monitoring/` has two other stubs | new | 006, 009 |
| `RolePermissionPolicy` | platform (EPIC-SEC-01) | not built | extend: one permission row `reports.manage` (Tenant Admin 20001 only) | 006 |
| `AuditService`, `LogMaskingService`, `RateLimitService`, public route policy, `SecurityHeadersMiddleware`, repeat-protection helper, `OutsideCallService` | platform (EPIC-SEC-01) | not built | reuse; named in steps | 001 to 009 |
| Queue job contract, `JobNamesService` | platform (EPIC-SEC-01) | not built | extend: job name `report_export` (J5) | 007 |
| `export_report_task.py`, `report_retention_task.py`, `scheduled_report_task.py` | domain | `tasks/` folders hold `.gitkeep` | new | 007 to 009 |
| Check-log and usage reads | EPIC-TEN-07, EPIC-TEN-08 | not built | reuse through `ReportDataPort`; stand-in returns empty data | 007 |
| Tenant users list | EPIC-TEN-09 | not built | reuse through `TenantUsersPort` | 009 |
| E-mail sender port | EPIC-LGN-01, EPIC-TEN-09 (`email_sender_port.py`) | not built | reuse | 009 |
| `backend/Dockerfile` | platform | exists, no HEALTHCHECK | extend | 010 |

**Platform change register.** (1) One permission row `reports.manage` in `RolePermissionPolicy`. (2) Job name `report_export` in `JobNamesService`. (3) {blue}An object-storage client library (S3, HLD 7) enters the lock file and the dependency audit when slice E is built (section 11 point 18).{/blue}

## 4. Architecture

### 4.1 Back-end structure

```mermaid
flowchart LR
  LB[Load balancer and monitoring] -->|live, ready, metrics| HR[HealthRouter]
  HR --> HS[HealthService]
  HR --> MS[MetricsService]
  HS --> PR[ReadinessProbePort]
  PR -.-> P1[ModelsLoadedProbe]
  PR -.-> P2[DatabaseProbe]
  ANY[Every call] --> RM[RequestIdMiddleware]
  RM --> TS[TracingService]
  PL[CheckPipelineService EPIC-API-02] --> ST[StageTimerService]
  ST --> MS
  TA[Tenant Admin session] --> RR[ReportsRouter]
  RR --> RQ[ReportRequestService]
  RQ --> Q[Queue J5 report_export]
  Q --> WT[ExportReportTask]
  WT --> RB[ReportBuilderService]
  RB --> DP[ReportDataPort EPIC-TEN-07 and -08]
  RB --> CS[CsvWriterService with CsvCellPolicy]
  CS --> SP[ReportStoragePort]
  RR --> DL[ReportDownloadService]
  DL --> SP
  SC[ScheduledReportTask] --> RQ
  SC --> ML[ReportMailService]
```

Layers (rule B3): `observability` is technical (layer 1) and imports no peer; the app passes the probes in. `reports` is in the core layer so that it may use `audit`, `usage`, `telemetry` and `accounts`, but the real reads go through ports so that nothing blocks.

### 4.2 Status diagram: instance readiness

```mermaid
stateDiagram-v2
  [*] --> Starting
  Starting --> Warming: process up (live answers 200)
  Warming --> Ready: models loaded and database reachable
  Ready --> NotReady: a probe fails or times out
  NotReady --> Ready: all probes good again
  Ready --> [*]: stop
```

`/health/live` answers 200 in every state except stopped. `/health/ready` answers 200 only in `Ready`; in `Starting`, `Warming` and `NotReady` it answers 503 (HLD 15.2 risk 5).

### 4.3 Status diagram: report job

{blue}Statuses are suggested (Appendix B 2); the transition table is `ReportStatusPolicy.can_move`.{/blue}

```mermaid
stateDiagram-v2
  [*] --> queued: POST /admin/v1/reports
  queued --> running: worker takes the job
  running --> done: file written
  running --> queued: failure, retry (twice)
  running --> failed: failure after the second retry
  done --> expired: 30 days passed, file removed
  failed --> [*]
  expired --> [*]
```

### 4.4 Front-end folders

None. There is no screen. Report screens of the web application are Phase 2 and not designed (FRD OI-008).

## 5. Data

The schema is not repeated; see HLD Appendix A and Annex C (`verification_logs`, `usage_daily`, `usage_monthly`, `admin_audit_log`). R means read, W means write.

| Story | Table or store | R/W | Note |
|---|---|---|---|
| 001, 002, 003, 004, 005, 010, 011 | none | - | probes, metrics (in memory), headers, timings in the reply; no table |
| 002 | database (ping only) | R | one trivial query with a short timeout; nothing stored |
| 004 | log stream | W | request id and tenant id on every log row; masked |
| 006 | `report_jobs` | W | {blue}new table: `id`, `tenant_id`, `requested_by`, `type`, `from_date`, `to_date`, `format`, `group_id`, `status`, `progress`, `file_key`, `error_code`, `idempotency_key`, `created_at`, `finished_at`, `expires_at`{/blue}; index `(tenant_id, created_at desc)` |
| 006 | `admin_audit_log` | W | one row per request, in the same transaction as the job row |
| 007 | `verification_logs`, `usage_daily`, `usage_monthly` | R | through `ReportDataPort`, tenant filter, retained data only (3 months of logs, cloud option); no image or template column is ever selected |
| 007, 008 | object storage `tenant/<id>/exports/<job_id>.csv` | W/R | signed and short-lived access; removed after 30 days |
| 009 | `report_schedules`, `report_schedule_recipients` | W/R | {blue}new tables: schedule (`tenant_id`, `type`, `group_id`, `format`, `cadence`, `next_run_at`, `created_by`, `active`) and recipients (`schedule_id`, `user_id`){/blue} |
| 009 | `admin_audit_log` | W | schedule create, change and delete |

Both new groups of tables carry `tenant_id`, are filtered in the repository from the credential and are covered by row-level security (Annex C.3). Two Alembic migrations create them (`<revision>_reports.py`, `<revision>_report_schedules.py`). Job and schedule rows are removed with the tenant at offboarding (EPIC-API-07 rules). Test-key traffic is marked in the log and left out of usage reports (edge case of the epic; FR-033.2).

## 6. Slices

### 6.0 Shared foundation

No front-end foundation. The back-end foundation is small: `ObservabilitySettings` (slice B), `TracingService` (slice C) and the `reports` library door with its enums and job model (slice E1). The pipeline stage names (slice D) are shared with EPIC-API-02.

### 6.1 Slice A - Liveness and readiness routes (US-API06-001, US-API06-002; C-API06-01, C-API06-02)

Two public routes. Liveness never looks at a dependency. Readiness looks at the models and the database and fails closed.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/apps/recognition_api/routers/health/health_router.py` | `HealthRouter`: `live`, `ready`, `metrics` | US-API06-001 | C-API06-01, C-API06-02, C-API06-03 | ST-API06-001-BE-01 | extend (stub with an empty `APIRouter` exists) |
| `backend/apps/recognition_api/dependencies/public_route_limit_dependency.py` | `PublicRouteLimitDependency`: `__call__` | US-API06-001 | C-API06-01 | ST-API06-001-BE-02 | new (blue: AC-SEC-API-06-06) |
| `backend/apps/admin_api/routers/health/health_router.py` | `AdminHealthRouter`: `live`, `ready`, `metrics` | US-API06-001 | C-API06-01, C-API06-02, C-API06-03 | ST-API06-001-BE-03 | new (blue: same routes on admin_api, Appendix B 8) |
| `backend/libs/observability/models/health_status_model.py` | `HealthStatus`: `as_body` | US-API06-002 | C-API06-02 | ST-API06-002-BE-01 | new |
| `backend/libs/observability/ports/readiness_probe_port.py` | `ReadinessProbePort`: `name`, `check` | US-API06-002 | C-API06-02 | ST-API06-002-BE-02 | new |
| `backend/libs/observability/services/health_service.py` | `HealthService`: `liveness`, `readiness`, `_run_probe` | US-API06-002 | C-API06-02 | ST-API06-002-BE-03 | new |
| `backend/apps/recognition_api/utils/readiness_probes_util.py` | `ModelsLoadedProbe`: `check`; `DatabaseProbe`: `check` | US-API06-002 | C-API06-02 | ST-API06-002-BE-04 | new (the app joins the libraries: libs may not import each other) |
| `backend/apps/admin_api/utils/readiness_probes_util.py` | `AdminDatabaseProbe`: `check` | US-API06-002 | C-API06-02 | ST-API06-002-BE-05 | new (blue: admin_api probes) |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `HealthRouter.live` | 1. Control (A01, A05, AC-SEC-API-06-01): the route is on the written public list (`PublicRoutePolicy.is_public`); no key or session is needed.<br>2. Apply `PublicRouteLimitDependency` ({blue}per source address, AC-SEC-API-06-06{/blue}).<br>3. Call `HealthService.liveness`; return 200 and the body of `HealthStatus.as_body` (status only: no version, host name, dependency address or error text). | `PublicRoutePolicy.is_public`, `PublicRouteLimitDependency.__call__`, `HealthService.liveness` |
| `HealthRouter.ready` | 1. Same guard and limit as `live`.<br>2. Call `HealthService.readiness`; 200 with the status body when ready, 503 with the same short body when not (never a stack or a dependency name). | `HealthService.readiness` |
| `PublicRouteLimitDependency.__call__` | 1. {blue}Take the caller address from the trusted proxy header only; call `RateLimitService.hit(source, bucket public_health)`; over the limit gives 429 `RATE_LIMITED` (suggested 60 per source per minute).{/blue} Control (A04, AC-SEC-API-06-06). | `RateLimitService.hit` |
| `HealthService.readiness` | 1. Run each probe of the list `ReadinessProbePort.check` with a short timeout (`_run_probe`, {blue}1 second each{/blue}).<br>2. Control (A04, AC-SEC-API-06-07): a probe that returns false, raises or times out makes the answer not ready; an error inside the check itself is also not ready, never ready by default.<br>3. Return `HealthStatus(ready)`. Detail (which probe failed) goes to the log with the request id, not to the body (Appendix B 6). | `ReadinessProbePort.check`, `LogMaskingService.filter` |
| `ModelsLoadedProbe.check` | 1. Ask `libs.ml_runtime` through its door whether the detector, pose, embedder and live-person models are loaded and their checksums matched at start-up. False while warming (AC-API-06-03). | `ModelIntegrityCheck.verify` (EPIC-SEC-01) |
| `DatabaseProbe.check` | 1. Run one trivial query through `libs.database` with a short timeout; any error is false. | - |

```mermaid
sequenceDiagram
  participant L as Load balancer
  participant R as HealthRouter
  participant H as HealthService
  participant P as Probes (models, database)
  L->>R: GET /health/ready
  R->>H: readiness()
  H->>P: check() each, with timeout
  alt all true
    P-->>H: true, true
    H-->>R: ready
    R-->>L: 200 status
  else any false, error or timeout
    P-->>H: false
    H-->>R: not ready
    R-->>L: 503 status (no detail)
  end
```

{blue}Redis and the queue are not part of readiness in this design (Appendix B 6): the device API still serves checks with Redis down (keys go to the database; burst limits fail closed). Their state is logged and shown on the internal route only.{/blue}

### 6.2 Slice B - Metrics route (US-API06-003; C-API06-03)

Counters and histograms are kept in memory and rendered in the Prometheus text format. Access is restricted.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/config/observability.py` | `ObservabilitySettings` | US-API06-003 | C-API06-03 | ST-API06-003-BE-01 | new (folder holds .gitkeep only) |
| `backend/libs/observability/services/metrics_service.py` | `MetricsService`: `observe_request`, `observe_stage`, `count_spoof`, `render` | US-API06-003 | C-API06-03 | ST-API06-003-BE-02 | new |
| `backend/libs/observability/policies/metrics_access_policy.py` | `MetricsAccessPolicy`: `allows` | US-API06-003 | C-API06-03 | ST-API06-003-BE-03 | new (blue: AC-SEC-API-06-02) |
| `backend/apps/recognition_api/dependencies/metrics_access_dependency.py` | `MetricsAccessDependency`: `__call__` | US-API06-003 | C-API06-03 | ST-API06-003-BE-04 | new (blue) |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `MetricsService.observe_request` | 1. Count a request by route template (never the raw path), method and status class; count errors by route and code.<br>2. Control (A02, AC-SEC-API-06-04): the label names are a fixed list; a tenant id, key id, employee name or id is never a label or a value. | - |
| `MetricsService.observe_stage` | 1. Record a stage time in the histogram `fdapi_stage_seconds`, label `stage` from `StageName` only (AC-API-06-09). `count_spoof` counts spoof refusals by code. | `StageName` |
| `MetricsService.render` | 1. Render all counters and histograms as Prometheus text; nothing else is added (no host name, no environment detail). | - |
| `MetricsAccessPolicy.allows` | 1. {blue}Control (A01, A05, AC-SEC-API-06-02): allow when the source address is inside `metrics_allowed_networks`, or the request carries the monitoring credential (a bearer value compared in constant time with the value from the environment). Otherwise 403 `FORBIDDEN` (or 401 with no credential) and a security-log entry.{/blue} | `AuditService.record` |
| `MetricsAccessDependency.__call__` | 1. {blue}Call the policy; the route `/metrics` answers only on its own path.{/blue}<br>2. Production profile: no `/metrics` on any other path (AC-SEC-API-06-05). | `MetricsAccessPolicy.allows` |

### 6.3 Slice C - Request id and process time on every reply (US-API06-004; C-API06-04)

One middleware, outermost, so that every reply path carries both headers.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/libs/observability/services/tracing_service.py` | `TracingService`: `accept_or_create`, `bind_context`, `bind_tenant` | US-API06-004 | C-API06-04 | ST-API06-004-BE-01 | new |
| `backend/apps/recognition_api/middleware/request_id_middleware.py` | `RequestIdMiddleware`: `dispatch` | US-API06-004 | C-API06-04 | ST-API06-004-BE-02 | extend (first version built in EPIC-SEC-01) |
| `backend/apps/admin_api/middleware/request_id_middleware.py` | `AdminRequestIdMiddleware`: `dispatch` | US-API06-004 | C-API06-04 | ST-API06-004-BE-03 | new (blue: same rule on admin_api) |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `TracingService.accept_or_create` | 1. Read the caller's `X-Request-Id`; give it to `SafeHeaderService.clean_request_id` (EPIC-API-05).<br>2. Control (A03, A09, AC-SEC-API-06-03): a value with a line break, over 64 characters or with unsafe characters is replaced by a new id (`req_` plus a random token from the platform secure-token helper); no extra header or log line can appear.<br>3. Return the id. | `SafeHeaderService.clean_request_id` |
| `TracingService.bind_context` | 1. Set the id in the logging context (a context variable) so every log row of the request carries it (AC-API-06-07). `bind_tenant` adds the tenant id after the key check. | `LogMaskingService.filter` |
| `RequestIdMiddleware.dispatch` | 1. Start a timer; call `accept_or_create` and `bind_context`; store the id in the request state so that the envelope presenter writes `request_id` in the body (same value as the header, AC-API-06-06).<br>2. Call the next layer inside a guard so that an exception still produces a response (the handler of EPIC-API-05).<br>3. Set `X-Request-Id` and `X-Process-Time-Ms` on the response, whatever the status (401, 413, 429, 503 included, AC-API-06-05). {blue}Time is the whole server time in milliseconds with one decimal (Appendix B 9).{/blue} | `TracingService.accept_or_create`, `TracingService.bind_context` |

### 6.4 Slice D - Stage timings in each recognition reply (US-API06-005; C-API06-05)

The pipeline times each stage; the reply carries the block; the same values feed the histogram. The pipeline itself is EPIC-API-02's (TBD-Future: EPIC-API-02 pipeline written; Appendix B 7).

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/libs/pipeline/enums/stage_name_enum.py` | `StageName` | US-API06-005 | C-API06-05 | ST-API06-005-BE-01 | new (names suggested, Appendix B 7) |
| `backend/libs/pipeline/services/stage_timer_service.py` | `StageTimerService`: `time`, `snapshot` | US-API06-005 | C-API06-05 | ST-API06-005-BE-02 | new (file in the pipeline lib of EPIC-API-02) |
| `backend/apps/recognition_api/schemas/faces/stage_timings_schema.py` | `StageTimingsSchema` | US-API06-005 | C-API06-05 | ST-API06-005-BE-03 | new |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `StageTimerService.time` | 1. A context manager: start a timer for a `StageName`, stop it on exit, even when the stage raises.<br>2. Send the value to `MetricsService.observe_stage` and keep it for `snapshot`. | `MetricsService.observe_stage` |
| `StageTimerService.snapshot` | 1. Return the stage names with milliseconds and the total, as `StageTimingsSchema` (verify, identify and liveness replies; {blue}suggested names: decode, gate, liveness, embed, match, decide{/blue}). | `StageTimingsSchema` |

### 6.5 Slice E1 - Request a report (US-API06-006; C-API06-06)

{blue}Phase 2 in the FRD (Appendix B 1); all of slice E is blue until decided.{/blue} A Tenant Admin asks for a report; a job is accepted and its id returned.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/structure.config.json` | configuration, no class | US-API06-006 | C-API06-06 | ST-API06-006-BE-01 | extend (add `reports` to the core layer) |
| `backend/libs/reports/__init__.py` | public door (rule B17) | US-API06-006 | C-API06-06 | ST-API06-006-BE-02 | new (blue: new library, Project Structure 3.2) |
| `backend/libs/reports/enums/report_type_enum.py` | `ReportType` | US-API06-006 | C-API06-06 | ST-API06-006-BE-03 | new |
| `backend/libs/reports/enums/report_status_enum.py` | `ReportStatus` | US-API06-006 | C-API06-06 | ST-API06-006-BE-04 | new |
| `backend/libs/reports/models/report_job_model.py` | `ReportJobModel` | US-API06-006 | C-API06-06 | ST-API06-006-BE-05 | new |
| `backend/libs/reports/repositories/report_job/contract.py` | `ReportJobRepository`: `add`, `get`, `find_by_idempotency`, `mark` | US-API06-006 | C-API06-06 | ST-API06-006-BE-06 | new |
| `backend/libs/reports/repositories/report_job/database.py` | `DatabaseReportJobRepository`: `add`, `get`, `find_by_idempotency`, `mark` | US-API06-006 | C-API06-06 | ST-API06-006-BE-07 | new |
| `backend/libs/reports/repositories/report_job/__init__.py` | exports the contract and the database version | US-API06-006 | C-API06-06 | ST-API06-006-BE-08 | new |
| `backend/libs/reports/policies/report_period_policy.py` | `ReportPeriodPolicy`: `clamp`, `retention_note` | US-API06-006 | C-API06-06 | ST-API06-006-BE-09 | new |
| `backend/libs/reports/services/report_request_service.py` | `ReportRequestService`: `request`, `_find_repeat` | US-API06-006 | C-API06-06 | ST-API06-006-BE-10 | new |
| `backend/libs/access/policies/role_permission_policy.py` | `RolePermissionPolicy`: `allows` | US-API06-006 | C-API06-06 | ST-API06-006-BE-11 | extend (built in EPIC-SEC-01; one permission row `reports.manage`) |
| `backend/apps/admin_api/schemas/reports/report_request_schema.py` | `ReportRequestSchema`: `check_lists` | US-API06-006 | C-API06-06 | ST-API06-006-BE-12 | new |
| `backend/apps/admin_api/schemas/reports/report_response_schema.py` | `ReportJobSchema`; `ReportStatusSchema` | US-API06-006 | C-API06-06 | ST-API06-006-BE-13 | new |
| `backend/apps/admin_api/presenters/report_presenter.py` | `ReportPresenter`: `present_job`, `present_status` | US-API06-006 | C-API06-06 | ST-API06-006-BE-14 | new |
| `backend/apps/admin_api/routers/monitoring/reports_router.py` | `ReportsRouter`: `request_report`, `get_report`, `download_report` | US-API06-006 | C-API06-06, C-API06-07, C-API06-08 | ST-API06-006-BE-15 | new (folder holds dashboard and logs routers) |
| `backend/migrations/versions/<revision>_reports.py` | `ReportsMigration`: `upgrade`, `downgrade` | US-API06-006 | C-API06-06 | ST-API06-006-BE-16 | new (revision id set when the file is created) |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `ReportsRouter.request_report` | 1. Guard: console session of a Tenant Admin (platform session and role guards of `admin_api`).<br>2. Control (A01, AC-SEC-API-06-08, -09): `RolePermissionPolicy.allows(role, reports.manage)`; a device-scope key, a Platform user, a Viewer {blue}(20002, Appendix B 10){/blue} or any other caller gets 403 `FORBIDDEN` and a security-log entry.<br>3. Validate with `ReportRequestSchema`; call `ReportRequestService.request` once; return `ReportPresenter.present_job`. | `RolePermissionPolicy.allows`, `ReportRequestSchema.check_lists`, `ReportRequestService.request`, `ReportPresenter.present_job` |
| `ReportRequestSchema.check_lists` | 1. Control (A03, AC-SEC-API-06-11): `type` must be one of `ReportType` ({blue}checks, refusals_by_reason, usage{/blue}); `format` must be `csv` ({blue}Appendix B 3{/blue}); `from` and `to` are dates; `group_id` is optional and checked against the tenant's groups; any other name or hostile string gives 400 naming the field and creates no job. | - |
| `ReportRequestService.request` | 1. Take the tenant from the session only.<br>2. `ReportPeriodPolicy.clamp`: limit the period ({blue}suggested maximum 31 days and a row cap{/blue}); `retention_note` marks a period older than the log retention as partial (AC-API-06-13).<br>3. Control (A04, AC-SEC-API-06-13): `_find_repeat` looks for a job with the same `Idempotency-Key` (or same tenant, type, period, format within one minute); a repeat returns the first job id and creates nothing.<br>4. Control (A09, AC-SEC-API-06-18): in one transaction add the job row (`queued`) and `AuditService.record` (who, what, when; no report content).<br>5. After commit queue the job message `report_export` and return the id. | `ReportPeriodPolicy.clamp`, `ReportJobRepository.find_by_idempotency`, `ReportJobRepository.add`, `AuditService.record`, `JobQueuePort.enqueue` |

### 6.6 Slice E2 - Report job, status and failure (US-API06-007; C-API06-07)

The worker builds the file. Rows come from the ports; the status is kept in the job row.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/libs/reports/services/report_status_service.py` | `ReportStatusService`: `get` | US-API06-007 | C-API06-07 | ST-API06-007-BE-01 | new |
| `backend/libs/reports/policies/report_status_policy.py` | `ReportStatusPolicy`: `can_move` | US-API06-007 | C-API06-07 | ST-API06-007-BE-02 | new |
| `backend/libs/reports/models/report_job_message_model.py` | `ReportJobMessage`: `from_json`, `to_json` | US-API06-007 | C-API06-07 | ST-API06-007-BE-03 | new |
| `backend/libs/reports/ports/report_data_port.py` | `ReportDataPort`: `checks`, `refusals_by_reason`, `usage` | US-API06-007 | C-API06-07 | ST-API06-007-BE-04 | new |
| `backend/libs/reports/services/empty_report_data_service.py` | `EmptyReportDataService`: `checks`, `refusals_by_reason`, `usage` | US-API06-007 | C-API06-07 | ST-API06-007-BE-05 | new (stand-in) |
| `backend/libs/reports/ports/report_storage_port.py` | `ReportStoragePort`: `put`, `signed_url`, `delete_older_than` | US-API06-007 | C-API06-07 | ST-API06-007-BE-06 | new |
| `backend/libs/reports/services/report_builder_service.py` | `ReportBuilderService`: `build`, `_rows_for` | US-API06-007 | C-API06-07 | ST-API06-007-BE-07 | new |
| `backend/apps/worker/tasks/export_report_task.py` | `ExportReportTask`: `run`, `_fail` | US-API06-007 | C-API06-07 | ST-API06-007-BE-08 | new (queue job J5; `tasks/` holds .gitkeep only) |
| `backend/libs/queues/services/job_names_service.py` | `JobNamesService` | US-API06-007 | C-API06-07 | ST-API06-007-BE-09 | extend (built in EPIC-SEC-01; adds the job name `report_export`) |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `ReportStatusService.get` | 1. Control (A01, AC-SEC-API-06-10): load the job with the tenant filter from the session (`TenantScopeService.scope_for`); a job of another tenant gives `NOT_FOUND` and nothing of it is shown.<br>2. Return status and progress; for `failed` only a generic message, no internal detail. | `ReportJobRepository.get`, `TenantScopeService.scope_for` |
| `ReportJobMessage.from_json` | 1. Control (A08, AC-SEC-API-06-15): the queue message is plain JSON with a schema (job id, tenant id); a message with any other field, code or object type is refused and the job is not run. | `JobQueuePort` (EPIC-SEC-01) |
| `ExportReportTask.run` | 1. Read and validate the message with `ReportJobMessage.from_json`.<br>2. Mark `running` (`ReportStatusPolicy.can_move`).<br>3. Build the rows with `ReportBuilderService.build` for that tenant only; write the file with `CsvWriterService.write` and `ReportStoragePort.put` under `tenant/<id>/exports/`.<br>4. Mark `done` with `expires_at` 30 days ahead.<br>5. `_fail`: on an error retry up to twice (queue retry); then mark `failed` with a code and tell the requester that the report failed, with no internal detail (AC-API-06-12). | `ReportJobMessage.from_json`, `ReportBuilderService.build`, `CsvWriterService.write`, `ReportStoragePort.put`, `ReportStatusPolicy.can_move` |
| `ReportBuilderService.build` | 1. `_rows_for`: ask `ReportDataPort` for `checks`, `refusals_by_reason` or `usage` for the tenant and period (stand-in `EmptyReportDataService` until EPIC-TEN-07 and EPIC-TEN-08 exist).<br>2. Leave out test-key rows from usage and checks of the usage type (FR-033.2).<br>3. Add a line that says when the period is only partly covered by the retained data (AC-API-06-13). No image or template field exists in any row. | `ReportDataPort.checks`, `ReportDataPort.refusals_by_reason`, `ReportDataPort.usage` |

```mermaid
sequenceDiagram
  participant A as Tenant Admin
  participant R as ReportsRouter
  participant S as ReportRequestService
  participant Q as Queue (J5)
  participant W as ExportReportTask
  participant B as ReportBuilderService
  participant O as Object storage
  A->>R: POST /admin/v1/reports
  R->>S: request(params)
  S-->>R: job id (queued)
  S->>Q: report_export message
  Q->>W: run
  W->>B: build(job)
  B-->>W: rows (that tenant only)
  W->>O: put tenant/id/exports/job.csv
  W-->>W: status done
  A->>R: GET /admin/v1/reports/id
  R-->>A: status and progress
```

### 6.7 Slice E3 - Download a report file safely (US-API06-008; C-API06-08)

Cells are made safe when the file is written. The download is a short-lived signed link; old files are removed.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/libs/reports/policies/csv_cell_policy.py` | `CsvCellPolicy`: `neutralise` | US-API06-008 | C-API06-08 | ST-API06-008-BE-01 | new |
| `backend/libs/reports/services/csv_writer_service.py` | `CsvWriterService`: `write` | US-API06-008 | C-API06-08 | ST-API06-008-BE-02 | new |
| `backend/libs/reports/services/object_storage_adapter_service.py` | `ObjectStorageAdapterService`: `put`, `signed_url`, `delete_older_than` | US-API06-008 | C-API06-08 | ST-API06-008-BE-03 | new (adapter of the storage port) |
| `backend/libs/reports/services/report_download_service.py` | `ReportDownloadService`: `link_for` | US-API06-008 | C-API06-08 | ST-API06-008-BE-04 | new |
| `backend/apps/scheduler/tasks/report_retention_task.py` | `ReportRetentionTask`: `run` | US-API06-008 | C-API06-08 | ST-API06-008-BE-05 | new (`tasks/` holds .gitkeep only) |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `CsvCellPolicy.neutralise` | 1. {blue}Control (A03, AC-SEC-API-06-12): a text cell that starts with `=`, `+`, `-` or `@` (also after a tab or space) is written with a leading apostrophe-style prefix, so a spreadsheet shows it as plain text and runs no formula. Numbers are left as numbers.{/blue} | - |
| `CsvWriterService.write` | 1. Write the header and the rows; run each text cell through `CsvCellPolicy.neutralise`; quote per RFC 4180; no image, template, key or password is ever a column. | `CsvCellPolicy.neutralise` |
| `ReportDownloadService.link_for` | 1. Load the job with the tenant filter; another tenant's job or a missing file gives `NOT_FOUND`; an expired job gives `NOT_FOUND` (AC-API-06-14).<br>2. Control (A02, A01, AC-SEC-API-06-14): ask `ReportStoragePort.signed_url` for a link that lives {blue}5 minutes{/blue} and points into the tenant's own export folder.<br>3. `ReportsRouter.download_report` answers a 307 redirect to that link with `Cache-Control: no-store` (the platform `SecurityHeadersMiddleware`), so browsers and proxies do not keep it.<br>4. `AuditService.record` writes who downloaded which report (AC-SEC-API-06-18). | `ReportJobRepository.get`, `ReportStoragePort.signed_url`, `AuditService.record` |
| `ReportRetentionTask.run` | 1. Daily: mark `done` jobs older than 30 days `expired`; call `ReportStoragePort.delete_older_than` for the tenant folders; the download then answers `NOT_FOUND`. {blue}An object-storage lifecycle rule of 30 days is a second safety net (section 11 point 19).{/blue} | `ReportStoragePort.delete_older_than`, `ReportJobRepository.mark` |

### 6.8 Slice E4 - Schedule a report for named users (US-API06-009; C-API06-09, C-API06-10)

{blue}Scheduled delivery is to be confirmed with ABC (Appendix B 4). Built last; may be postponed alone.{/blue} Only users of the same tenant may receive a report, and the mail carries a link, not the file.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/libs/reports/models/report_schedule_model.py` | `ReportScheduleModel`; `ReportScheduleRecipientModel` | US-API06-009 | C-API06-09, C-API06-10 | ST-API06-009-BE-01 | new |
| `backend/libs/reports/repositories/report_schedule/contract.py` | `ReportScheduleRepository`: `add`, `delete`, `list_due` | US-API06-009 | C-API06-09, C-API06-10 | ST-API06-009-BE-02 | new |
| `backend/libs/reports/repositories/report_schedule/database.py` | `DatabaseReportScheduleRepository`: `add`, `delete`, `list_due` | US-API06-009 | C-API06-09, C-API06-10 | ST-API06-009-BE-03 | new |
| `backend/libs/reports/repositories/report_schedule/__init__.py` | exports the contract and the database version | US-API06-009 | C-API06-09, C-API06-10 | ST-API06-009-BE-04 | new |
| `backend/libs/reports/ports/tenant_users_port.py` | `TenantUsersPort`: `emails_of` | US-API06-009 | C-API06-09 | ST-API06-009-BE-05 | new |
| `backend/libs/reports/services/report_schedule_service.py` | `ReportScheduleService`: `create`, `delete`, `validate_recipients` | US-API06-009 | C-API06-09, C-API06-10 | ST-API06-009-BE-06 | new |
| `backend/libs/reports/services/report_mail_service.py` | `ReportMailService`: `send_link` | US-API06-009 | C-API06-09 | ST-API06-009-BE-07 | new |
| `backend/apps/admin_api/schemas/reports/report_schedule_schema.py` | `ReportScheduleSchema`: `check_recipients` | US-API06-009 | C-API06-09 | ST-API06-009-BE-08 | new |
| `backend/apps/admin_api/routers/monitoring/report_schedules_router.py` | `ReportSchedulesRouter`: `create_schedule`, `delete_schedule` | US-API06-009 | C-API06-09, C-API06-10 | ST-API06-009-BE-09 | new |
| `backend/apps/scheduler/tasks/scheduled_report_task.py` | `ScheduledReportTask`: `run` | US-API06-009 | C-API06-09 | ST-API06-009-BE-10 | new |
| `backend/migrations/versions/<revision>_report_schedules.py` | `ReportSchedulesMigration`: `upgrade`, `downgrade` | US-API06-009 | C-API06-09, C-API06-10 | ST-API06-009-BE-11 | new (revision id set when the file is created) |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `ReportScheduleService.create` | 1. Same role guard as slice E1 (`RolePermissionPolicy.allows`, `reports.manage`).<br>2. `validate_recipients`: {blue}Control (A02, A01, AC-SEC-API-06-16): every recipient must be a user of the caller's tenant (`TenantUsersPort.emails_of`) and, to match the download rule, a Tenant Admin (Appendix B 10); an outside address is refused with 400 naming the field.{/blue}<br>3. In one transaction save the schedule and recipients and `AuditService.record`. {blue}Cadence is daily, weekly or monthly at 07:00 IST (suggested; Appendix B 4 gives none).{/blue} | `TenantUsersPort.emails_of`, `ReportScheduleRepository.add`, `AuditService.record` |
| `ReportScheduleService.delete` | 1. Load with the tenant filter (`NOT_FOUND` for another tenant's schedule); delete or set inactive; write the audit entry. Further sends stop at once (AC-API-06-15). | `ReportScheduleRepository.delete`, `AuditService.record` |
| `ScheduledReportTask.run` | 1. Every 15 minutes list due schedules (`list_due`).<br>2. For each, call `ReportRequestService.request` (the same path as a manual request, with a stored requester) and set `next_run_at`.<br>3. When the job is `done`, `ReportMailService.send_link` for each recipient. | `ReportScheduleRepository.list_due`, `ReportRequestService.request`, `ReportMailService.send_link` |
| `ReportMailService.send_link` | 1. Control (A10, AC-SEC-API-06-17): build the mail with a {blue}link to the console report page (the recipient must sign in; the signed storage link is never mailed){/blue} and send through `EmailSenderPort.send` (the shared adapter over `OutsideCallService`: timeout, growing retry, breaker).<br>2. On failure record the failure with the schedule and request id; return no internal detail. | `EmailSenderPort.send`, `OutsideCallService.call` |

### 6.9 Slice F - Monitoring hook-up (US-API06-010)

Integration story: a probe and a scrape work against the real routes, and the alert owner is named. No production class.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/Dockerfile` | container file: adds a HEALTHCHECK on `/health/live` | US-API06-010 | C-API06-01, C-API06-02 | ST-API06-010-IN-01 | extend (exists; no HEALTHCHECK yet) |
| `docs/ops/MONITORING-HOOKUP-v0.1.md` | document: probe paths, scrape interval, alert owner | US-API06-010 | C-API06-01 to C-API06-03 | ST-API06-010-IN-02 | new |
| `backend/tests/e2e/test_monitoring_hookup.py` | test file | US-API06-010 | C-API06-01 to C-API06-03 | ST-API06-010-IN-03 | new |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `test_monitoring_hookup` | 1. Start the container cold: `/health/live` is 200 at once; `/health/ready` is 503 until warm-up ends, then 200 (AC-API-06-03).<br>2. Run a scrape of `/metrics` from the allowed network; check the text format and that a probe from outside is refused.<br>3. Record the alert owner in the runbook (Requires Customer Input). | `HealthService.readiness`, `MetricsAccessPolicy.allows` |

### 6.10 Slice G - Test pack (US-API06-011)

Integration story. Each story's own J, P, C and S cases are written into these files by the TDD sub-tasks of slices A to E4; this slice reserves the files.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/tests/api/test_health_routes.py` | test file | US-API06-011 | C-API06-01 to C-API06-03 | ST-API06-011-IN-01 | new |
| `backend/tests/api/test_request_headers.py` | test file | US-API06-011 | C-API06-04, C-API06-05 | ST-API06-011-IN-02 | new |
| `backend/tests/api/test_reports_api.py` | test file | US-API06-011 | C-API06-06 to C-API06-10 | ST-API06-011-IN-03 | new |
| `backend/tests/security/test_ops_security.py` | test file (S tests of the operations criteria) | US-API06-011 | C-API06-01 to C-API06-04 | ST-API06-011-IN-04 | new |
| `backend/tests/security/test_reports_tenant_boundary.py` | test file (S tests of the report criteria) | US-API06-011 | C-API06-06 to C-API06-10 | ST-API06-011-IN-05 | new |
| `backend/libs/observability/services/test_health_service.py` | test file | US-API06-011 | C-API06-02 | ST-API06-011-IN-06 | new |
| `backend/libs/reports/policies/test_csv_cell_policy.py` | test file | US-API06-011 | C-API06-08 | ST-API06-011-IN-07 | new |
| `backend/libs/reports/services/test_report_services.py` | test file | US-API06-011 | C-API06-06, C-API06-07 | ST-API06-011-IN-08 | new |

## 7. Contract ownership

The contract tables are not repeated (see `stories.json` and Annex D.1, D.3, D.4). All ten contracts have an owner story here; none is reference only. Route overlap from `contract-overlaps.md`: `GET /health/live`, `/health/ready` and `/metrics` are owned here (EPIC-API-08 refers to them).

| Contract | Call | Owner story | Note |
|---|---|---|---|
| C-API06-01 | `GET /health/live` | US-API06-001 | slice A; public route |
| C-API06-02 | `GET /health/ready` | US-API06-002 | slice A; public route |
| C-API06-03 | `GET /metrics` | US-API06-003 | slice B; {blue}restricted access{/blue} |
| C-API06-04 | reply headers on every call | US-API06-004 | slice C |
| C-API06-05 | stage timings in recognition replies | US-API06-005 | slice D; the reply shapes of verify and identify are owned by EPIC-API-02 and EPIC-API-05 |
| C-API06-06 | `POST /admin/v1/reports` | US-API06-006 | {blue}slice E1; Phase 2 question{/blue} |
| C-API06-07 | `GET /admin/v1/reports/{id}` | US-API06-007 | {blue}slice E2{/blue} |
| C-API06-08 | `GET /admin/v1/reports/{id}/download` | US-API06-008 | {blue}slice E3{/blue} |
| C-API06-09 | `POST /admin/v1/reports/schedules` (path suggested) | US-API06-009 | {blue}slice E4{/blue} |
| C-API06-10 | `DELETE /admin/v1/reports/schedules/{id}` (path suggested) | US-API06-009 | {blue}slice E4{/blue} |

## 7a. Security controls (OWASP control table)

The secure coding baseline of the project. Controls reuse the platform classes of EPIC-SEC-01 (names from its section 9c; method names are to be aligned when its LLD is published). The code letters are an internal tag.

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | The health routes are on the written public list; the body holds only a status | US-API06-001 / C-API06-01 | PublicRoutePolicy.is_public | ST-API06-001-BE-01 | AC-SEC-API-06-01 | Reuse PublicRoutePolicy (EPIC-SEC-01) |
| A01 | {blue}`/metrics` is refused unless the call comes from the monitoring network or carries the monitoring credential{/blue} | US-API06-003 / C-API06-03 | MetricsAccessPolicy.allows | ST-API06-003-BE-03 | AC-SEC-API-06-02 | {blue}New: metrics access rule{/blue} |
| A01 | A device-scope key, a Platform user or any caller that is not a Tenant Admin gets 403 on a report route | US-API06-006 / C-API06-06 | RolePermissionPolicy.allows | ST-API06-006-BE-11 | AC-SEC-API-06-08 | Reuse RolePermissionPolicy (EPIC-SEC-01); one permission row added |
| A01 | {blue}A Viewer is refused on the report routes, whatever the console shows{/blue} | US-API06-006 / C-API06-06 | RolePermissionPolicy.allows | ST-API06-006-BE-11 | AC-SEC-API-06-09 | {blue}Reuse RolePermissionPolicy (EPIC-SEC-01){/blue} |
| A01 | A report id of another tenant gives NOT_FOUND on status and download | US-API06-007 / C-API06-07 | ReportStatusService.get | ST-API06-007-BE-01 | AC-SEC-API-06-10 | New: report lookup with the tenant filter of TenantScopeService (EPIC-SEC-01) |
| A01 | {blue}A schedule may name only users of the same tenant; an outside address is refused{/blue} | US-API06-009 / C-API06-09 | ReportScheduleService.validate_recipients | ST-API06-009-BE-06 | AC-SEC-API-06-16 | {blue}New: recipient rule{/blue} |
| A02 | No image, template, key, token, employee name or id appears in metrics, headers or logs | US-API06-003 / C-API06-03 | MetricsService.render | ST-API06-003-BE-02 | AC-SEC-API-06-04 | New: fixed label list on top of the log and label masking (EPIC-SEC-01) |
| A02 | A download link is short-lived, tenant-scoped and marked not to be stored | US-API06-008 / C-API06-08 | ReportDownloadService.link_for | ST-API06-008-BE-04 | AC-SEC-API-06-14 | New: signed link rule; reuses SecurityHeadersMiddleware (EPIC-SEC-01) |
| A03 | A caller-supplied X-Request-Id with line breaks, over the length or unsafe is replaced by a generated id | US-API06-004 / C-API06-04 | TracingService.accept_or_create | ST-API06-004-BE-01 | AC-SEC-API-06-03 | New: reuses SafeHeaderService (EPIC-API-05) |
| A03 | Report type, period, format, sort name and free text are checked against lists and ranges; 400 names the field | US-API06-006 / C-API06-06 | ReportRequestSchema.check_lists | ST-API06-006-BE-12 | AC-SEC-API-06-11 | New: schema rule on top of the shared validator (EPIC-SEC-01) |
| A03 | {blue}A report cell that starts with =, +, - or @ is written as plain text{/blue} | US-API06-008 / C-API06-08 | CsvCellPolicy.neutralise | ST-API06-008-BE-01 | AC-SEC-API-06-12 | {blue}New: formula neutralising{/blue} |
| A04 | {blue}Many calls to the public health routes from one source are limited with 429{/blue} | US-API06-001 / C-API06-01 | PublicRouteLimitDependency.__call__ | ST-API06-001-BE-02 | AC-SEC-API-06-06 | {blue}New: uses RateLimitService (EPIC-SEC-01){/blue} |
| A04 | A failure inside the readiness check answers not ready (503), never ready by default | US-API06-002 / C-API06-02 | HealthService.readiness | ST-API06-002-BE-03 | AC-SEC-API-06-07 | New: fail-closed readiness |
| A04 | The same report request sent twice creates one job | US-API06-006 / C-API06-06 | ReportRequestService.request | ST-API06-006-BE-10 | AC-SEC-API-06-13 | New: uses the repeat-protection helper (EPIC-SEC-01) |
| A05 | The health routes answer with a status only (no version, host name, address or error text); no debug route or default credential in production | US-API06-001 / C-API06-01 | PublicRoutePolicy.assert_inventory | ST-API06-001-BE-01 | AC-SEC-API-06-05 | Reuse PublicRoutePolicy (EPIC-SEC-01), route inventory test |
| A06 | N/A | - | N/A | - | - | No new library beyond the platform's in this design; the object-storage client of slice E enters the platform lock-file audit (AC-SEC-PLT-31, 32) when it is added |
| A07 | N/A | - | N/A | - | - | This epic has no sign-in, session or password of its own: reports use the console session guard of EPIC-SEC-01, health routes are public by list, and the metrics credential is an access rule listed under A01 |
| A08 | A report job message in the queue is plain data with a schema and carries no code or object type | US-API06-007 / C-API06-07 | ReportJobMessage.from_json | ST-API06-007-BE-03 | AC-SEC-API-06-15 | New: reuses the queue job contract (EPIC-SEC-01) |
| A09 | Metrics, headers and logs carry no secret, and every log row carries the request id | US-API06-004 / C-API06-04 | LogMaskingService.filter | ST-API06-004-BE-01 | AC-SEC-API-06-04 | Reuse LogMaskingService (EPIC-SEC-01) |
| A09 | A report request, download, schedule change or failure leaves an audit entry (who, what, when, result; no report content) | US-API06-006 / C-API06-06 | AuditService.record | ST-API06-006-BE-10 | AC-SEC-API-06-18 | Reuse AuditService (EPIC-SEC-01) |
| A10 | A scheduled-report mail times out, retries with growing wait, records the failure and returns no internal detail | US-API06-009 / C-API06-09 | ReportMailService.send_link | ST-API06-009-BE-07 | AC-SEC-API-06-17 | New: reuses OutsideCallService and EmailSenderPort (EPIC-SEC-01, EPIC-TEN-09) |

Criteria: all 18 `AC-SEC-API-06-01` to `-18` are in the table. {blue}Rows for -02, -06, -09, -12 and -16 are suggestions from the epic.{/blue} Controls built ahead of a change request keep the CR-baseline mark of the epic. Pseudo-code tags `@owasp` follow in pass 2.

## 8. Integration and Dependencies

### 8.1 What this epic needs from others

| Needs | From | Status | Where used | How reached | Stand-in until it exists |
|---|---|---|---|---|---|
| Guards, route registry, validator, repeat protection, audit, log masking, queue schema, no-store header, outside-call client | EPIC-SEC-01 | INTERNAL-CONFIRMED (epic exists) | all slices | platform classes of its section 9c | fakes in `tests/api/support` |
| TBD-Future: EPIC-API-02 pipeline written; Appendix B 7; stage timing in the check pipeline | EPIC-API-02 | INTERNAL-TBD-Future | slice D | `StageTimerService.time` is called by the pipeline | a fake pipeline that times two dummy stages |
| TBD-Future: EPIC-TEN-07 and EPIC-TEN-08 delivered; check logs and usage counts of the caller's tenant | EPIC-TEN-07, EPIC-TEN-08, EPIC-PLT-03 | INTERNAL-TBD-Future | slice E2 | `ReportDataPort` | `EmptyReportDataService`; unit tests use an in-memory data set |
| TBD-Future: EPIC-TEN-09 delivered; users of the tenant with e-mail | EPIC-TEN-09 | INTERNAL-TBD-Future | slice E4 | `TenantUsersPort.emails_of` | a fixed list in tests; in the build the schedule route refuses until the port is bound |
| E-mail service (INT-04), used only if scheduled delivery is confirmed | EPIC-LGN-01, EPIC-TEN-09 (`EmailSenderPort`) | EXTERNAL-CONFIRMED (provider by host) | slice E4 | `EmailSenderPort.send` | recording fake |
| Object storage for report files (HLD 19.4) | platform | INTERNAL-CONFIRMED | slices E2, E3 | `ReportStoragePort` | a local folder adapter for tests |
| Monitoring tool and load balancer; alert owner | platform operations | INTERNAL-CONFIRMED; owner open | slices A, B, F | Prometheus scrape; probes | none needed |
| Header safety helper | EPIC-API-05 | INTERNAL-TBD-Future | slice C | `SafeHeaderService.clean_request_id` | a private pattern check in `TracingService` until it exists |
| Phase decision for reports (Appendix B 1) | ABC and Deepmindz | open | slice E | - | slice E is designed as a block; FR-025 does not depend on it |

### 8.2 What other epics need from this one

| Epic | Needs | Provided by |
|---|---|---|
| EPIC-SEC-01 | route inventory including the three public paths | `HealthRouter`; the route list of the app |
| EPIC-API-01 to -05, -07 | request id and process time on every reply; stage timings in replies | `RequestIdMiddleware`, `StageTimerService`, `StageTimingsSchema` |
| EPIC-API-02 | stage timer for the pipeline | `StageTimerService.time` |
| EPIC-API-08 deployment | probe paths for the container and the load balancer | `/health/live`, `/health/ready`; `HEALTHCHECK` in the Dockerfile |
| EPIC-API-09 acceptance | p95 timings per stage, metrics for the acceptance run | `/metrics`; `fdapi_stage_seconds` |
| EPIC-TEN-07, EPIC-TEN-08, EPIC-TEN-10 | the same request id for support search; `format=csv` stays on telemetry calls | request id on log rows |

### 8.3 Risks

| Risk | Mitigation in this design |
|---|---|
| Reports built in Phase 1 although the FRD says Phase 2 | slice E is separate and blue; FR-025 is built first (build order) |
| `/metrics` open to the internet | {blue}network and credential rule (`MetricsAccessPolicy`); no personal labels{/blue} |
| False ready while models are cold | readiness needs loaded models; fail closed |
| A report with personal data sent by e-mail | {blue}mail carries a link to a page that needs sign-in; recipients limited to tenant admins{/blue} |
| Report job on a huge period | `ReportPeriodPolicy.clamp` and a row cap |

## 9. Build order

By dependency, not by story number. Sprint allocation comes at sprint planning. FR-025 first; FR-026 only after the phase decision.

| Step | Build | Stories | Why first |
|---|---|---|---|
| 1 | `ObservabilitySettings`, `TracingService`, `RequestIdMiddleware` extension | 004 | every other slice logs with the request id |
| 2 | `HealthStatus`, `ReadinessProbePort`, `HealthService`, probes, `HealthRouter` (live, ready) | 001, 002 | small and needed by the container |
| 3 | `MetricsService`, `MetricsAccessPolicy`, `MetricsAccessDependency`, metrics route | 003 | needs the settings of step 1 |
| 4 | `StageName`, `StageTimerService`, `StageTimingsSchema` | 005 | needs the metrics service; pipeline wiring waits for EPIC-API-02 |
| 5 | Dockerfile HEALTHCHECK, runbook, hook-up test | 010 | after steps 2 and 3 |
| 6 | {blue}`reports` library: enums, job model, repository, period policy, request service, permission row, schema, router, migration{/blue} | 006 | Phase 2 decision needed |
| 7 | {blue}Port stand-ins, builder, worker task, status service, storage port, queue name{/blue} | 007 | needs step 6 |
| 8 | {blue}CSV writer and cell policy, storage adapter, download service, retention task{/blue} | 008 | needs step 7 |
| 9 | {blue}Schedule tables, service, mail service, scheduler task, routes{/blue} | 009 | needs steps 6 to 8 and EPIC-TEN-09 or the stand-in |
| 10 | Test pack completion | 011 | run as each piece exists; completed last |

## 10. Test plan summary

Tools: pytest for J and P (back end), Playwright for E and C (contract checks run through the API client), pytest in `tests/security` for S. Results go to `docs/releases/R<n>/sprints/S<nn>/test-results/<tool>/` as the stories state. There is no screen, so UX cases are 0.

Counts are taken from the test plans of the eleven stories (`STORIES-API-06-operations-and-reports.html`, section 16 of each story).

| Story | J unit (pytest) | P API (pytest) | E end-to-end | C contract | S security | UX | All |
|---|---|---|---|---|---|---|---|
| US-API06-001 | 1 | 1 | 0 | 1 | 3 | 0 | 6 |
| US-API06-002 | 2 | 2 | 0 | 1 | 1 | 0 | 6 |
| US-API06-003 | 2 | 2 | 0 | 1 | 2 | 0 | 7 |
| US-API06-004 | 3 | 3 | 0 | 1 | 2 | 0 | 9 |
| US-API06-005 | 1 | 1 | 0 | 1 | 0 | 0 | 3 |
| US-API06-006 | 2 | 2 | 0 | 1 | 5 | 0 | 10 |
| US-API06-007 | 1 | 1 | 0 | 1 | 2 | 0 | 5 |
| US-API06-008 | 2 | 2 | 0 | 1 | 2 | 0 | 7 |
| US-API06-009 | 1 | 1 | 0 | 2 | 2 | 0 | 6 |
| US-API06-010 | 0 | 2 | 2 | 3 | 0 | 0 | 7 |
| US-API06-011 | 0 | 3 | 3 | 7 | 2 | 0 | 15 |
| **Total** | 15 | 20 | 5 | 20 | 21 | 0 | 81 |

Total 81 cases: J 15, P 20, E 5, C 20, S 21. The 18 security criteria of section 7a each have at least one S case (21 S cases in all, because some criteria have several cases). Cases for slice E are blue until the phase is decided. The dedicated OWASP, negative-case and performance suites (letters O, N, F) are named here once their skills exist.

| Journey | Covered by | Note |
|---|---|---|
| Operations workflow | none: no workflow is drawn for FR-025 or FR-026 (Appendix B 14) | the E cases of US-API06-010 and -011 cover cold start, probe and scrape |
| WF- and IT- journeys | none assigned in the stories | the request-id and timing tests run through the check journeys of EPIC-API-01 to -03 |

## 11. Open points

Each has a suggested answer (blue) until confirmed. Points 1 to 15 repeat Appendix B of the epic (same numbers); points 16 to 24 are design questions met while writing this LLD.

| # | Question | Suggested answer | Source |
|---|---|---|---|
| 1 | Phase of reports: FRD says Phase 2; Annex D and HLD list the calls | {blue}Decide before slice E is planned: Phase 1 API only, or Phase 2. Until then slice E stays blue.{/blue} | Appendix B 1 |
| 2 | Report request fields, statuses, limits | {blue}`type` (checks, refusals_by_reason, usage), `from`, `to`, `format` (csv), optional `group_id`; maximum period and row count; statuses queued, running, done, failed, expired. Fix in the OpenAPI file.{/blue} | Appendix B 2 |
| 3 | Format: CSV or PDF | {blue}CSV only in Phase 1; PDF later.{/blue} | Appendix B 3 |
| 4 | Scheduled delivery with ABC | {blue}Ask ABC; if kept: schedule calls, tenant-admin recipients, mail with a link, cadence daily, weekly or monthly.{/blue} | Appendix B 4 |
| 5 | Who may read `/metrics` | {blue}Monitoring network or a monitoring credential; add `/metrics` to the baseline with this rule.{/blue} | Appendix B 5 |
| 6 | What readiness checks | {blue}Models loaded and database reachable; Redis and the queue shown on an internal route only.{/blue} | Appendix B 6 |
| 7 | Metric names, label rules, stage names; timings for identify and liveness | {blue}Labels: route template, status class, stage; stages decode, gate, liveness, embed, match, decide; add the block to identify and liveness in Annex D.3; names fixed in the OpenAPI file.{/blue} | Appendix B 7 |
| 8 | Probes on `admin_api` as well | {blue}Same three routes on both apps (rows in slice A are blue).{/blue} | Appendix B 8 |
| 9 | `X-Process-Time-Ms` unit; request id rule | {blue}Milliseconds, whole server time, one decimal; request id up to 64 safe characters.{/blue} | Appendix B 9 |
| 10 | Viewer and Platform Support on reports | {blue}Tenant Admin only; confirm with the console epics.{/blue} | Appendix B 10 |
| 11 | Report content and retention (3 months of logs; usage retention not stated) | {blue}Reports limited to retained data and say so; link, not file, by e-mail.{/blue} | Appendix B 11 |
| 12 | Counting of checks and test-key traffic | {blue}Follow the answer to Q-014; leave test calls out of usage reports.{/blue} | Appendix B 12 |
| 13 | `format=csv` on telemetry calls against report jobs | {blue}Keep csv for dashboard tables, jobs for reports; confirm with EPIC-TEN-10.{/blue} | Appendix B 13 |
| 14 | No workflow for FR-025 or FR-026 | {blue}Add an operations workflow if ABC wants one.{/blue} | Appendix B 14 |
| 15 | Independent security testing not included | {blue}Keep as written (CR-baseline).{/blue} | Appendix B 15 |
| 16 | `libs/reports` layer and name | {blue}Core layer, beside `pipeline`; it uses ports for the real reads.{/blue} | design question |
| 17 | Download: redirect or stream, and the mailed link | {blue}307 redirect to a 5-minute signed link; the mailed link goes to a console page that needs sign-in.{/blue} | design question |
| 18 | Object-storage client library (S3) | {blue}Add to the lock file and the dependency audit when slice E is built; the port keeps it out of the rest.{/blue} | design question |
| 19 | Removal after 30 days: task or storage rule | {blue}Both: `ReportRetentionTask` and a 30-day lifecycle rule.{/blue} | design question |
| 20 | Rate limit of the public health routes | {blue}60 per source per minute; ABC or operations to confirm.{/blue} | design question |
| 21 | Where the request-id rule lives | {blue}`SafeHeaderService` of EPIC-API-05 is the one owner; `TracingService` calls it.{/blue} | design question |
| 22 | Metric names and the histogram buckets | {blue}Names `fdapi_requests_total`, `fdapi_errors_total`, `fdapi_spoof_total`, `fdapi_stage_seconds`; buckets chosen at the first load test (EPIC-API-09).{/blue} | design question |
| 23 | Plain value objects (`HealthStatus`, `ReportJobMessage`) in `libs/*/models/` | {blue}Allow them (no database import) or move to a `values/` folder; confirm with the structure checker.{/blue} | design question |
| 24 | Method names of the platform classes (`is_public`, `assert_inventory`, `allows`, `record`, `mask`, `hit`) | {blue}Align this LLD with the LLD of EPIC-SEC-01 when it is published.{/blue} | design question |

## 12. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft (pass 1): sections 1 to 12, 7a control table | Deepmindz |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.
