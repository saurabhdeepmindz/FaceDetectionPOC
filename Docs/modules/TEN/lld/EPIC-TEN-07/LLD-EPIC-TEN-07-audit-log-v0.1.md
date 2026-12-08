# LLD EPIC-TEN-07 Audit log (FaceDetectAPI, Phase 1)

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; text in black is stated in the FRD, the HLD or a workflow, or agreed.{/blue}

## 1. Purpose, scope, status

This is the low-level design of EPIC-TEN-07 Audit log: the screen TEN-14 Audit Log Viewer (wireframe WF-14), the write side of the check log, its two read routes, the CSV export and the daily retention job. It serves FR-023.1 to FR-023.4 (module M007).

| Item | Count or value |
|---|---|
| User stories | 15 (6 back end, 7 front end, 2 integration and test pack) |
| Contracts | 6, all owned by this epic (C-TEN07-01 to C-TEN07-06) |
| Screens | 1 (TEN-14), 3 drawn states (main, no results, detail panel) plus the Viewer banner and the export toast of the high-fidelity page |
| Slices | 7 (A write side, B console read, C CSV export, D key-based read, E retention, F front end, G integration and security packs), on one thin shared foundation (6.0) |
| Files in the slice tables | 72 (one row per source file; a component folder row also stands for its `index.ts` and `*.test.tsx`) |
| Reserved sub-tasks | 72 (`ST-TEN07-<story>-<kind>-<nn>` (kind BE, FE or IN)) |
| Security criteria | 17 (`AC-SEC-TEN-14-01` to `-17`), all in the OWASP control table (7a) |
| Test cases counted from the stories | 108 (J 29, P 17, E 18, C 14, S 30) |

**Sources and versions:** epic v0.1 and stories v0.1 (`EPIC-TEN-07-audit-log`, 5 December 2026); HLD v0.9 with Annex C (data model), Annex D (API), Annex G (security); secure coding baseline v0.1 (`docs/foundation/SECURITY-BASELINE-v0.1.md`); project structure v0.2; the platform security classes of EPIC-SEC-01 (its LLD is written in parallel, so the classes are cited by the names of its section 9c); high-fidelity page `HF-TEN-14-audit-log-viewer.html`.

**Status:** draft v0.1 for review. Pass 1 only: no pseudo-code files yet.

**Test letters.** J is the unit test letter of the stories. For this Python back end it means a pytest unit test (the letter is kept; "Jest" in the skill is only an example). P is a pytest API test, E a Playwright end-to-end test, C a contract test, S a security test, UX a screen-state test.

**Not in scope:** Phase 2 reports, a screen for administrator actions, any edit or delete of an entry, any photo or face data, live gate monitoring.

## 2. Approach in plain words

* **Reuse first.** The sign-in, role guard, tenant filter, rate limit, standard error body, audit writer and no-store header are platform controls of EPIC-SEC-01. This epic names them and builds none of them again.
* **One store, two doors.** The console route `GET /admin/v1/logs` and the key-based route `GET /v1/telemetry/logs` call the same `CheckLogService.read`. The filter rules live once, in `LogFilterPolicy`.
* **Thin routers.** A router holds the route, the guard, the request schema and one service call. The query is built only in the repository.
* **The log cannot be changed by the application.** No update or delete method exists in the service or the repository. The application database role may only insert and select. Only the retention job (a separate role) drops whole monthly partitions.
* **Nothing sensitive is stored.** The write input `CheckFacts` has no field for a photo, template, password, key secret or token, so there is nothing to leak.
* **One owner per contract.** C-TEN07-01 to 06 are owned here. The key-based route is also listed in EPIC-API-05 (C-API05-08) as reference-only.
* **Assume, never block.** What other epics will build (group names, the shared filter bar, the step bar, the audit writer) is reached through a named port or a named shared component with a stand-in (section 8).

## 3. Reuse and change register

The skeleton under `source-code` was listed with `ls`. Only empty files exist for this epic: the two `logs_router.py` files, `libs/audit/__init__.py`, `features/monitoring/index.ts`, and the `.gitkeep` folders. Nothing else is claimed as existing.

### 3.1 Platform (reuse, not built here)

| Item | From | Used for | Action |
|---|---|---|---|
| `SessionAuthenticationService`, console session and role guards (`apps/admin_api/dependencies/`) | EPIC-SEC-01 (AC-SEC-PLT-01, 03, 38) | Who is calling, role check on the console route | Reuse |
| `ApiKeyAuthenticationService`, `api_key_dependency`, `rate_limit_dependency` (`apps/recognition_api/dependencies/`) | EPIC-SEC-01 (AC-SEC-PLT-01, 21, 23); key rules from EPIC-TEN-05 (`KeyVerificationService`, C-TEN05-07) | Key sign-in, admin scope, requests per minute | Reuse |
| `RolePermissionPolicy` | EPIC-SEC-01 (AC-SEC-PLT-03, 04) | Tenant Admin 20001 and Viewer 20002 may read; platform users 10001, 10002 refused | Reuse |
| `TenantScopeService` | EPIC-SEC-01 (AC-SEC-PLT-02) | Turns the session or key into the tenant filter | Reuse |
| `ExceptionHandler` and the standard failure body (C-SEC01-01) | EPIC-SEC-01 (AC-SEC-PLT-28) | One error body, no stack | Reuse |
| `AuditService` (append-only, hash chain, `record`) | EPIC-SEC-01 (US-SEC01-018, AC-SEC-PLT-45, 47) | Audit entry of an export | Reuse (built by EPIC-SEC-01 in `libs/audit/services/audit_service.py`; the epic 9c table calls it "existing", the skeleton shows it does not exist yet) |
| `RateLimitService`, `body_size_middleware`, no-store middleware | EPIC-SEC-01 (AC-SEC-PLT-10, 21) | Limits and headers | Reuse |
| `SessionService` of `libs/database` (sets `app.tenant_id` for row-level security) | EPIC-SEC-01 (US-SEC01-002) | Second lock on the table | Reuse |
| `DependencyAuditGate` (pipeline gates) | EPIC-SEC-01 (US-SEC01-023, AC-SEC-PLT-31 to 34) | Dependency audit in `make check` | Reuse |
| `TenantShell`, side menu, `Toast`, `Button`, `Input`, `Select`, `Pill`, `Alert` (`components/layout`, `components/ui`) | EPIC-LGN-01 and the first console epic | Frame and pieces of the page | Reuse; built by the first epic that needs them |
| `FilterBar` (`components/console/FilterBar`) | EPIC-TEN-02 | Row of filter inputs | Reuse; stand-in in 8.1 |
| `StepTimeBar` (`components/console`) | EPIC-TEN-10 | Stacked bar of times by step | Reuse; stand-in in 8.1 |
| `api-client.ts`, session store, `addressMap.ts`, `lib/time.ts` | Shared front-end foundation | HTTP, role, address, IST helper | Reuse; `addressMap.ts` and `lib/time.ts` are empty folders today, built by the first epic that needs them |

### 3.2 Domain (this epic)

| Item | Action | Why |
|---|---|---|
| `libs/audit` (`__init__.py` only today) | Extend | Holds the check log next to the audit writer: one library for records of what happened (project structure 1.3) |
| Check log service, repositories, policies, ports, errors (slices A, B, C, E) | New | None exists |
| Table `verification_logs` | New (Annex C.2) with 3 added columns | See 5.2 |
| `logs_router.py` of `admin_api/routers/monitoring` and of `recognition_api/routers/telemetry` | Extend | Skeleton with prefix `/logs` only |
| `apps/scheduler/tasks/log_retention_task.py`, `log_integrity_task.py` | New | `tasks/.gitkeep` only today |
| `features/monitoring` (front end) | Extend | The structure doc gives the module M007 console to `monitoring` (tenant dashboard and audit logs). {blue}The epic 9c says `features/audit-logs`; no such folder exists and the structure doc has none. Suggested: use `monitoring` (open point 12).{/blue} |
| `AuditSettings` in `config/audit.py` | New | `config/` is empty |
| EPIC-TEN-06 policy change records on this screen | Not built | Appendix B point 7; out of scope |

### 3.3 Platform vs domain change register

| Change | Platform or domain | Action |
|---|---|---|
| Row MAC and daily seal of `verification_logs` | Domain, uses the platform hash-chain rule | {blue}Epic-specific: `CheckLogSealService` calls the platform chain helper of `AuditService` for the daily seal. If EPIC-SEC-01 offers no helper, the seal is a local hash chain of the days. Open point 14.{/blue} |
| Signed cursor (`LogCursorService`) | Domain | {blue}Epic-specific; replace with the platform paging helper if EPIC-SEC-01 builds one (AC-SEC-PLT-21).{/blue} |
| Group names for rows | Domain port | `GroupNamePort` filled from `libs/sites` (EPIC-TEN-04) |

## 4. Architecture

### 4.1 Back end

```mermaid
flowchart LR
  subgraph apps
    ADM[admin_api logs_router]
    DEV[recognition_api telemetry logs_router]
    SCH[scheduler: LogRetentionTask, LogIntegrityTask]
    PIPE[pipeline: check path of EPIC-API-02]
  end
  subgraph libs_audit[libs/audit]
    SVC[CheckLogService]
    EXP[LogExportService]
    POL[LogFilterPolicy, LogOutcomePolicy, LogRetentionPolicy]
    SEAL[CheckLogSealService]
    PART[LogPartitionService]
    REPO[CheckLogRepository]
    AUD[AuditService EPIC-SEC-01]
  end
  DB[(PostgreSQL verification_logs, monthly partitions, row-level security)]
  PIPE -->|write| SVC
  ADM -->|read, read_one| SVC
  ADM -->|csv| EXP
  DEV -->|read| SVC
  SVC --> POL
  SVC --> REPO
  EXP --> SVC
  EXP --> AUD
  SCH --> PART
  SCH --> SEAL
  REPO --> DB
  PART --> DB
```

Layers (rule B3): the apps use `libs.audit` through its `__init__`. `libs/audit` is in the technical layer and imports only `common` and `database`. It does not import `libs/sites`; the group name comes through `GroupNamePort`, filled by the app (domain library `sites` is above `audit`).

### 4.2 Row life (status diagram)

```mermaid
stateDiagram-v2
  [*] --> Written: CheckLogService.write in the check transaction
  Written --> Sealed: LogIntegrityTask seals the day
  Sealed --> Readable: inside the retention period
  Written --> Readable
  Readable --> Dropped: LogRetentionTask drops the monthly partition
  Dropped --> [*]
  Readable --> Tampered: change behind the application
  Tampered --> Readable: detected by LogIntegrityTask, alert raised, row not repaired
```

### 4.3 Export (status diagram)

```mermaid
stateDiagram-v2
  [*] --> Idle
  Idle --> Exporting: Export CSV pressed, filters valid
  Exporting --> Done: file streamed, audit entry written
  Exporting --> Refused: period or rows over the limit (EXPORT_TOO_LARGE)
  Refused --> Idle
  Done --> Idle
```

### 4.4 Front-end folders

```text
frontend/src/
  app/(tenant)/monitoring/auditlogs/page.tsx        thin route
  constants/addressMap.ts                           ROUTES.monitoring.auditlogs
  lib/time.ts                                       UTC to IST helper
  features/monitoring/
    components/AuditLogsPage  LogFilterBar  LogTable  CheckDetailDrawer
               LogsEmptyState  RetentionNote  ViewerBanner
    hooks/useAuditLogs.ts  useCheckDetail.ts  useExportLogs.ts  monitoring.keys.ts
    services/logs.service.ts      schemas/logFilterSchema.ts
    types/log.types.ts            constants/logs.constants.ts      index.ts
```

## 5. Data

The schema is in HLD Annex C (C.2 table list, C.5 retention, C.6 transaction rule). It is not repeated here.

### 5.1 Read and write by story

| Story | Reads | Writes |
|---|---|---|
| US-TEN07-001 | none | `verification_logs` (insert only), seal rows of the day |
| US-TEN07-002 | `verification_logs` (tenant, retention window) | none |
| US-TEN07-003 | `verification_logs` by `(tenant_id, request_id)` | none |
| US-TEN07-004 | `verification_logs` (streamed) | `admin_audit_log` (one entry per export, through `AuditService`) |
| US-TEN07-005 | same as 002 | none |
| US-TEN07-006 | partition list | drops partitions older than the period; creates the next two |
| US-TEN07-007 to 013 | the replies of C-TEN07-01 to 03 | none (browser memory only) |
| US-TEN07-014, 015 | all of the above | test data in the test database only |

### 5.2 Columns used (against Annex C `verification_logs`)

| Contract field | Column | State |
|---|---|---|
| `check_id` | `request_id` | Exists in Annex C; index `(tenant_id, request_id)` added |
| `time` | `created_at` (UTC) | Exists |
| `key_prefix` | `key_prefix` | Exists |
| `employee_id` | `matched_user_id` (by value, no foreign key, T-D6) | Exists |
| `group` | `group_id`; name through `GroupNamePort` | Exists |
| `outcome` | `outcome` (matched, no-match, rejected, error) mapped by `LogOutcomePolicy` | Exists |
| `reason_code` | `error_code` | Exists |
| `score`, `match_score` | `similarity` | Exists |
| `liveness_score` | `liveness_score` | Exists |
| `duration_ms`, `total_ms` | `latency_ms` | Exists |
| `steps` | `stage_timings` (jsonb: decode, detect, liveness, embed, search, record) | Exists |
| `strictness` | {blue}`strictness_used` (double): the strictness used at the time of the check{/blue} | Added; stored with the check, not read from today's policy (story rule) |
| `pass_mark` | {blue}`liveness_pass_mark` (double){/blue} | Added |
| `photos_count` | {blue}`photos_count` (int){/blue} | Added |
| tamper | {blue}`row_mac` (text, HMAC-SHA256 of the row fields){/blue} | Added |

Indexes: `(tenant_id, created_at desc)` and `(tenant_id, outcome, created_at)` from Annex C, plus {blue}`(tenant_id, request_id)`{/blue}. Partitioned by month on `created_at`; primary key `(id, created_at)`.

## 6. Slices

Seven slices on one thin foundation. Each slice has a file table (real repo path, state, class and methods, story, contract, reserved sub-task), a steps table for each non-trivial method, and a diagram for the key flows. A file used by two stories has one row per story. Class limits hold: no service passes 250 lines, no method passes 30 lines (the long ones are split in the steps tables).

### 6.0 Foundation (shared, thin)

| Piece | What it gives | Where | State |
|---|---|---|---|
| Platform guards, tenant scope, standard error, audit writer, rate limit, no-store | Access, isolation, errors, audit | EPIC-SEC-01 classes (3.1) | Reuse |
| Shared frame | `TenantShell`, side menu (group Monitoring, page Audit Log Viewer), top bar | `components/layout` | Reuse |
| Ported stylesheet | Tokens of `HF-Mockups/.../assets/hf-tokens.css` into `frontend/tokens/`; component classes of `hf-ui.css` (`card`, `toolbar`, `tbl`, `badge`, `drawer`, `alert`, `toasts`) into Tailwind classes in `src/styles/` | listed once for the whole IA 02 | Reuse; built by the first console epic |
| `FilterBar`, `StepTimeBar` | Filter row, stacked time bar | `components/console` | Reuse (EPIC-TEN-02, EPIC-TEN-10) |
| `CheckLogRepository` and the table | The one reader and writer of `verification_logs` | slice A | New (all slices read through it) |
| `LogFilterPolicy` | One rule set for both read routes | slice B | New |

---

### 6.1 Slice A: write one row per check (US-TEN07-001, C-TEN07-05)

| File (real repo path) | State | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/migrations/versions/0005_verification_logs.py` | New | `upgrade`, `downgrade`: table `verification_logs` partitioned by month, indexes, row-level security, INSERT and SELECT only for the application role | US-TEN07-001 | C-TEN07-05 | `ST-TEN07-001-BE-01` |
| `backend/libs/audit/models/check_log_model.py` | New | `CheckLogModel` (columns of the table; no image, template or secret column) | US-TEN07-001 | C-TEN07-05 | `ST-TEN07-001-BE-02` |
| `backend/libs/audit/models/check_facts_model.py` | New | `CheckFacts` (frozen dataclass, the only input of `write`; plain data, not a table) | US-TEN07-001 | C-TEN07-05 | `ST-TEN07-001-BE-03` |
| `backend/libs/audit/repositories/check_log/contract.py` | New | `CheckLogRepository` (Protocol): `add`, `page`, `get_one`, `stream` | US-TEN07-001 | C-TEN07-05 | `ST-TEN07-001-BE-04` |
| `backend/libs/audit/repositories/check_log/database.py` | New | `DatabaseCheckLogRepository`: `add`, `page`, `get_one`, `stream` (the only code that touches the table; every method takes the tenant) | US-TEN07-001 | C-TEN07-05 | `ST-TEN07-001-BE-05` |
| `backend/libs/audit/repositories/check_log/__init__.py` | New | exports `CheckLogRepository`, `DatabaseCheckLogRepository` | US-TEN07-001 | C-TEN07-05 | `ST-TEN07-001-BE-06` |
| `backend/libs/audit/services/check_log_service.py` | New | `CheckLogService.write(tenant_id, facts)` (the read methods are rows of slice B) | US-TEN07-001 | C-TEN07-05 | `ST-TEN07-001-BE-07` |
| `backend/libs/audit/services/check_log_seal_service.py` | New | `CheckLogSealService`: `row_mac`, `seal_day`, `verify_day` | US-TEN07-001 | C-TEN07-05 | `ST-TEN07-001-BE-08` |
| `backend/libs/audit/errors/log_write_failed_exception.py` | New | `LogWriteFailedException` (code LOG_WRITE_FAILED) | US-TEN07-001 | C-TEN07-05 | `ST-TEN07-001-BE-09` |
| `backend/apps/scheduler/tasks/log_integrity_task.py` | New | `LogIntegrityTask.run`: daily check of yesterday's rows, seal of the day | US-TEN07-001 | C-TEN07-05 | `ST-TEN07-001-BE-10` |
| `backend/libs/audit/__init__.py` | Extend (skeleton, empty `__all__`) | `__all__` gets the public names of this epic | US-TEN07-001 | C-TEN07-05 | `ST-TEN07-001-BE-11` |

**Steps: `CheckLogService.write(tenant_id, facts)`** (called by the check pipeline of EPIC-API-02 inside its transaction)

| # | Step | Depends on |
|---|---|---|
| 1 | Take `facts` (a `CheckFacts` dataclass: request id, key prefix, endpoint, group id, outcome, reason code, scores, strictness used, pass mark, photos count, step times, matched employee id) | `CheckFacts` |
| 2 | Control step (A02): refuse the write when `facts` carries a field outside the allowed list, or a value that looks like an image, template or secret (length and prefix check); raise `LogWriteFailedException` | `_assert_plain_facts` |
| 3 | Build the row with `tenant_id`, `created_at` = now in UTC | `ClockService` (libs/common) |
| 4 | Compute `row_mac` over the fields and the tenant | `CheckLogSealService.row_mac` |
| 5 | Insert in the monthly partition on the caller's session (same transaction as the usage count) | `CheckLogRepository.add` |
| 6 | On any database error raise `LogWriteFailedException`; the pipeline decides the check outcome; no partial row remains because the transaction rolls back | pipeline of EPIC-API-02 |

**Steps: `CheckLogSealService`**

| Method | Steps |
|---|---|
| `row_mac(row)` | Join the fixed field list in a fixed order; HMAC-SHA256 with the key from `AuditSettings` (A08) |
| `seal_day(tenant_id, day)` | Read the day's `row_mac` values in order; hash them into one digest; write one seal entry through `AuditService.record` (chained by the platform) |
| `verify_day(tenant_id, day)` | Recompute each `row_mac` and the day digest; compare with the stored seal; return the list of differing row ids or a missing-rows flag |

`LogIntegrityTask.run` (daily, yesterday): for each tenant call `verify_day`; when it returns a difference raise an alert to the named owner (AC-SEC-PLT-49) and write an audit entry; then call `seal_day`. {blue}Suggested rule; see open point 14.{/blue}

**Migration `0005_verification_logs.py`:** creates the partitioned table and the first three partitions; enables row-level security with the policy `tenant_id = current_setting('app.tenant_id')`; grants INSERT and SELECT only to the application role and none of UPDATE, DELETE, TRUNCATE; creates the retention role that owns partition drops.

```mermaid
sequenceDiagram
  participant P as Check pipeline (EPIC-API-02)
  participant S as CheckLogService
  participant M as CheckLogSealService
  participant R as CheckLogRepository
  participant D as PostgreSQL
  P->>S: write(tenant_id, facts)
  S->>S: refuse unknown or image-like fields
  S->>M: row_mac(row)
  S->>R: add(tenant_id, row)
  R->>D: INSERT into monthly partition (same transaction as usage)
  D-->>R: ok
  R-->>S: ok
  S-->>P: done (error: LOG_WRITE_FAILED, rollback)
```

---

### 6.2 Slice B: read and filter, and detail (US-TEN07-002, 003; C-TEN07-01, 02)

| File (real repo path) | State | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/config/audit.py` | New | `AuditSettings` (retention months, deployment, page limits, export limits, cursor and row-seal keys read from the environment) | US-TEN07-002 | C-TEN07-01 | `ST-TEN07-002-BE-01` |
| `backend/libs/audit/policies/log_filter_policy.py` | New | `LogFilterPolicy.validate(raw, now)` returns `CheckLogFilter` | US-TEN07-002 | C-TEN07-01 | `ST-TEN07-002-BE-02` |
| `backend/libs/audit/policies/log_outcome_policy.py` | New | `LogOutcomePolicy`: `to_stored`, `to_view` | US-TEN07-002 | C-TEN07-01 | `ST-TEN07-002-BE-03` |
| `backend/libs/audit/policies/log_retention_policy.py` | New | `LogRetentionPolicy`: `months`, `oldest_available(now)` | US-TEN07-002 | C-TEN07-01 | `ST-TEN07-002-BE-04` |
| `backend/libs/audit/models/check_log_view_model.py` | New | `CheckLogFilter`, `CheckLogRowView`, `CheckLogDetailView`, `CheckLogPage` (read shapes, plain data) | US-TEN07-002 | C-TEN07-01 | `ST-TEN07-002-BE-05` |
| `backend/libs/audit/services/log_cursor_service.py` | New | `LogCursorService`: `encode`, `decode` (signed opaque cursor) | US-TEN07-002 | C-TEN07-01 | `ST-TEN07-002-BE-06` |
| `backend/libs/audit/services/check_log_service.py` | New (same file as `write`) | `CheckLogService.read(tenant_id, flt, group_names)` | US-TEN07-002 | C-TEN07-01 | `ST-TEN07-002-BE-07` |
| `backend/libs/audit/ports/group_name_port.py` | New | `GroupNamePort.names(tenant_id, group_ids)` (Protocol) | US-TEN07-002 | C-TEN07-01 | `ST-TEN07-002-BE-08` |
| `backend/apps/admin_api/dependencies/group_name_dependency.py` | New | `get_group_names` (fills the port from `libs.sites`; stand-in `IdAsNameGroupNames`) | US-TEN07-002 | C-TEN07-01 | `ST-TEN07-002-BE-09` |
| `backend/apps/admin_api/schemas/monitoring/log_query_schema.py` | New | `LogQuerySchema` (field types and lengths), `LogQuerySchema.to_filter` | US-TEN07-002 | C-TEN07-01 | `ST-TEN07-002-BE-10` |
| `backend/apps/admin_api/schemas/monitoring/log_page_schema.py` | New | `LogRowSchema`, `LogMetaSchema`, `LogPageSchema` (reply shapes) | US-TEN07-002 | C-TEN07-01 | `ST-TEN07-002-BE-11` |
| `backend/apps/admin_api/presenters/log_row_presenter.py` | New | `LogRowPresenter.present_page(page)` | US-TEN07-002 | C-TEN07-01 | `ST-TEN07-002-BE-12` |
| `backend/apps/admin_api/routers/monitoring/logs_router.py` | Extend (skeleton, `APIRouter(prefix="/logs")`) | `logs_router.list_logs` (guard, `LogQuerySchema`, one service call) | US-TEN07-002 | C-TEN07-01 | `ST-TEN07-002-BE-13` |
| `backend/apps/admin_api/main.py` | Extend (skeleton, `create_app` not built) | `create_app` includes the monitoring router | US-TEN07-002 | C-TEN07-01 | `ST-TEN07-002-BE-14` |
| `backend/libs/audit/services/check_log_service.py` | New (same file) | `CheckLogService.read_one(tenant_id, check_id, group_names)` | US-TEN07-003 | C-TEN07-02 | `ST-TEN07-003-BE-01` |
| `backend/libs/audit/errors/check_not_found_exception.py` | New | `CheckNotFoundException` (code NOT_FOUND, same body for unknown and foreign ids) | US-TEN07-003 | C-TEN07-02 | `ST-TEN07-003-BE-02` |
| `backend/apps/admin_api/schemas/monitoring/log_detail_schema.py` | New | `LogDetailSchema`, `LogStepsSchema` | US-TEN07-003 | C-TEN07-02 | `ST-TEN07-003-BE-03` |
| `backend/apps/admin_api/presenters/log_row_presenter.py` | New (same file) | `LogRowPresenter.present_detail(view)` | US-TEN07-003 | C-TEN07-02 | `ST-TEN07-003-BE-04` |
| `backend/apps/admin_api/routers/monitoring/logs_router.py` | Extend (same file) | `logs_router.get_log_detail` | US-TEN07-003 | C-TEN07-02 | `ST-TEN07-003-BE-05` |

**Steps: `logs_router.list_logs`** (thin)

| # | Step | Class.method |
|---|---|---|
| 1 | Guard: session valid and role 20001 or 20002; platform roles refused (A01) | `SessionAuthenticationService.authenticate`, `RolePermissionPolicy.allows` |
| 2 | Tenant from the session, never from the request | `TenantScopeService.scope_for` |
| 3 | Schema: types, lengths, characters, `limit` at most 200 | `LogQuerySchema` |
| 4 | Turn the schema into a checked filter | `LogQuerySchema.to_filter` |
| 5 | `format=csv` goes to slice C, otherwise one call | `CheckLogService.read` |
| 6 | Shape the reply, no secret | `LogRowPresenter.present_page` |

Only GET exists on the path. PUT, PATCH, POST and DELETE are not routed and answer 405 through the standard body; a Viewer who tries them is also refused by the guard.

**Steps: `LogQuerySchema.to_filter` and `LogFilterPolicy.validate(raw, now)`** (the control step of A03, A01 retention)

| # | Step |
|---|---|
| 1 | Accept only the names `from, to, employee_id, group_id, outcome, reason_code, limit, cursor, format`; any other name gives VALIDATION_ERROR naming it |
| 2 | `employee_id`: 1 to 64 characters of letters, digits, dash, underscore, dot; `reason_code`: `^[A-Z0-9_]{1,64}$`; `outcome` on the list of `LogOutcomePolicy` |
| 3 | `from`, `to` parsed as UTC ISO 8601; `to` not before `from`; otherwise VALIDATION_ERROR on the field |
| 4 | Clamp `from` to `LogRetentionPolicy.oldest_available(now)`; when `to` is before it the page is empty and `meta.oldest_available` says why (A01, AC-SEC-TEN-14-05) |
| 5 | `limit` default 50; above 200 is refused, not clamped (A04) |
| 6 | Return a frozen `CheckLogFilter`; values stay plain data and are passed only as query parameters |

**Steps: `CheckLogService.read(tenant_id, flt, group_names)`**

| # | Step | Depends on |
|---|---|---|
| 1 | Decode the cursor when given; a bad signature gives VALIDATION_ERROR on `cursor` | `LogCursorService.decode` |
| 2 | Map the outcome filter to the stored predicate | `LogOutcomePolicy.to_stored` |
| 3 | Run one parameterised query with the tenant, the period, the filters, order `created_at desc, id desc`, `limit + 1` rows (A01, A03) | `CheckLogRepository.page` |
| 4 | Resolve group names for the ids on the page in one call | `GroupNamePort.names` |
| 5 | Build `CheckLogRowView` rows (outcome mapped to the view value, employee empty when null) | `LogOutcomePolicy.to_view` |
| 6 | Make the next cursor from the last row when there is one more | `LogCursorService.encode` |
| 7 | Return `CheckLogPage` with `meta` (retention months, deployment, oldest available) | `LogRetentionPolicy` |

`CheckLogService.read_one(tenant_id, check_id, group_names)`: validate the id as text of at most 64 characters; `CheckLogRepository.get_one(tenant_id, check_id, not_before=oldest_available)`; no row (unknown, other tenant, expired) raises `CheckNotFoundException` with one and the same body; build `CheckLogDetailView` from stored values (strictness and pass mark as stored). The refused attempt is recorded by the platform guard audit (AC-SEC-PLT-47).

**Outcome mapping (`LogOutcomePolicy`)**

| Stored (`outcome`) | View value | Note |
|---|---|---|
| matched | verified | |
| rejected with a spoof code (for example SPOOF_SUSPECTED) | spoof_blocked | list of spoof codes held in the policy |
| rejected, other code; error | refused | |
| no-match | {blue}not_matched{/blue} | Shown on the row; the filter accepts it only after open point 3 is decided |

```mermaid
sequenceDiagram
  participant B as Browser (TEN-14)
  participant R as logs_router
  participant G as Platform guards
  participant S as CheckLogService
  participant P as LogFilterPolicy
  participant Q as CheckLogRepository
  B->>R: GET /admin/v1/logs?from&to&employee_id...
  R->>G: session, role, tenant
  G-->>R: tenant_id (or 401 / 403, attempt audited)
  R->>P: to_filter (names, values, retention)
  P-->>R: CheckLogFilter (or VALIDATION_ERROR)
  R->>S: read(tenant_id, filter, group_names)
  S->>Q: page(tenant_id, filter, cursor)
  Q-->>S: rows
  S-->>R: CheckLogPage
  R-->>B: data.rows, data.next_cursor, data.meta
```

---

### 6.3 Slice C: CSV export (US-TEN07-004, C-TEN07-03)

| File (real repo path) | State | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/libs/audit/services/log_export_service.py` | New | `LogExportService.export_csv(tenant_id, actor, flt)`, `_check_size` | US-TEN07-004 | C-TEN07-03 | `ST-TEN07-004-BE-01` |
| `backend/libs/audit/ports/large_export_port.py` | New | `LargeExportPort.submit` (Protocol; stand-in `RefuseLargeExport`) | US-TEN07-004 | C-TEN07-03 | `ST-TEN07-004-BE-02` |
| `backend/libs/audit/errors/export_too_large_exception.py` | New | `ExportTooLargeException` (code EXPORT_TOO_LARGE) | US-TEN07-004 | C-TEN07-03 | `ST-TEN07-004-BE-03` |
| `backend/apps/admin_api/presenters/log_csv_presenter.py` | New | `LogCsvPresenter`: `header_row`, `data_row`, `neutralise`, `response_headers` | US-TEN07-004 | C-TEN07-03 | `ST-TEN07-004-BE-04` |
| `backend/apps/admin_api/routers/monitoring/logs_router.py` | Extend (same file) | `logs_router.list_logs` branch `format=csv` calls `LogExportService.export_csv` | US-TEN07-004 | C-TEN07-03 | `ST-TEN07-004-BE-05` |

**Steps: `LogExportService.export_csv(tenant_id, actor, flt)`** (the 30-line method is split: `_check_size` and `_rows` are private helpers)

| # | Step | Class.method |
|---|---|---|
| 1 | Validate the filter as for the list (same schema and policy) | `LogFilterPolicy.validate` |
| 2 | Control step (A04): refuse when the period is over `export_max_days` or the counted rows are over `export_max_rows`; raise `ExportTooLargeException`. {blue}Start values 31 days and 100,000 rows (open point 15).{/blue} A larger export would go to `LargeExportPort.submit`; the stand-in refuses | `LogExportService._check_size`, `LargeExportPort.submit` |
| 3 | Stream rows in batches of 1,000 by keyset, so memory stays small and no long lock is held | `CheckLogRepository.stream` |
| 4 | For each row write the CSV line; every text cell goes through `neutralise` | `LogCsvPresenter.data_row` |
| 5 | Write one administrator audit entry: who, what (period and filters), when, result (A09). A refused export is written with result refused | `AuditService.record` |
| 6 | Return the stream with `Content-Type: text/csv`, `Cache-Control: no-store`, `Content-Disposition: attachment` (A02) | `LogCsvPresenter.response_headers` |

**`LogCsvPresenter.neutralise(cell)`:** when the text starts with `=`, `+`, `-` or `@` (or a tab or carriage return) put a single quote before it; double any quote and wrap in quotes when the text holds a comma, quote or line break. Numbers are written as numbers (negative numbers are written by the number path, not by the text path).

```mermaid
sequenceDiagram
  participant B as Browser
  participant R as logs_router
  participant X as LogExportService
  participant Q as CheckLogRepository
  participant A as AuditService
  B->>R: GET /admin/v1/logs?format=csv (filters)
  R->>X: export_csv(tenant_id, actor, filter)
  X->>X: _check_size (period, rows)
  X->>Q: stream(tenant_id, filter, batch 1000)
  Q-->>X: batches
  X->>A: record(actor, log.export, period+filters, ok)
  X-->>R: CSV stream
  R-->>B: 200 text/csv no-store attachment
```

---

### 6.4 Slice D: key-based read (US-TEN07-005, C-TEN07-04)

| File (real repo path) | State | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/apps/recognition_api/schemas/telemetry/log_query_schema.py` | New | `DeviceLogQuerySchema.to_filter` (same rules, calls the same `LogFilterPolicy`) | US-TEN07-005 | C-TEN07-04 | `ST-TEN07-005-BE-01` |
| `backend/apps/recognition_api/schemas/telemetry/log_page_schema.py` | New | `DeviceLogPageSchema` (envelope `data.rows[]`, `data.next_cursor`) | US-TEN07-005 | C-TEN07-04 | `ST-TEN07-005-BE-02` |
| `backend/apps/recognition_api/presenters/log_page_presenter.py` | New | `DeviceLogPagePresenter.present(page, request_id)` | US-TEN07-005 | C-TEN07-04 | `ST-TEN07-005-BE-03` |
| `backend/apps/recognition_api/dependencies/group_name_dependency.py` | New | `get_group_names` (same port, same stand-in) | US-TEN07-005 | C-TEN07-04 | `ST-TEN07-005-BE-04` |
| `backend/apps/recognition_api/routers/telemetry/logs_router.py` | Extend (skeleton) | `logs_router.list_logs` (key guard, admin scope, rate limit, one service call) | US-TEN07-005 | C-TEN07-04 | `ST-TEN07-005-BE-05` |
| `backend/apps/recognition_api/main.py` | Extend (skeleton) | `create_app` includes the telemetry logs router | US-TEN07-005 | C-TEN07-04 | `ST-TEN07-005-BE-06` |

**Steps: `logs_router.list_logs` (device API)**

| # | Step | Class.method |
|---|---|---|
| 1 | Key in `X-API-Key`; refuse missing, wrong, revoked (401); tenant and scope come from the key (A01) | `ApiKeyAuthenticationService.authenticate` (uses `KeyVerificationService.verify`, EPIC-TEN-05) |
| 2 | Require scope `admin`; a device-scope key gets 403 | `RolePermissionPolicy.allows` |
| 3 | Requests per minute per key; over the limit gives 429 with `Retry-After` (A04) | `RateLimitService.check` |
| 4 | Same schema rules and the same policy as the console | `DeviceLogQuerySchema.to_filter`, `LogFilterPolicy.validate` |
| 5 | Same query | `CheckLogService.read` |
| 6 | Reply in the EPIC-API-05 envelope with `request_id`; no image | `DeviceLogPagePresenter.present` |

{blue}Which scope may call the route is open point 1 (Suggested: administrator-scope key only).{/blue}

---

### 6.5 Slice E: retention (US-TEN07-006, C-TEN07-06)

| File (real repo path) | State | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/libs/audit/repositories/log_partition/contract.py` | New | `LogPartitionRepository` (Protocol): `list_partitions`, `create_partition`, `drop_partition` | US-TEN07-006 | C-TEN07-06 | `ST-TEN07-006-BE-01` |
| `backend/libs/audit/repositories/log_partition/database.py` | New | `DatabaseLogPartitionRepository` (DDL only, run by the retention role) | US-TEN07-006 | C-TEN07-06 | `ST-TEN07-006-BE-02` |
| `backend/libs/audit/repositories/log_partition/__init__.py` | New | exports | US-TEN07-006 | C-TEN07-06 | `ST-TEN07-006-BE-03` |
| `backend/libs/audit/services/log_partition_service.py` | New | `LogPartitionService`: `ensure_ahead(now)`, `drop_expired(now)` | US-TEN07-006 | C-TEN07-06 | `ST-TEN07-006-BE-04` |
| `backend/libs/audit/errors/log_job_failed_exception.py` | New | `LogJobFailedException` (code JOB_FAILED) | US-TEN07-006 | C-TEN07-06 | `ST-TEN07-006-BE-05` |
| `backend/apps/scheduler/tasks/log_retention_task.py` | New | `LogRetentionTask.run` | US-TEN07-006 | C-TEN07-06 | `ST-TEN07-006-BE-06` |
| `backend/apps/scheduler/main.py` | Extend (skeleton) | registers `LogRetentionTask` (daily) and `LogIntegrityTask` (daily) | US-TEN07-006 | C-TEN07-06 | `ST-TEN07-006-BE-07` |

**Steps: `LogPartitionService.drop_expired(now)`** (A08: only this job removes entries)

| # | Step | Class.method |
|---|---|---|
| 1 | Read the period (3 months; on premise the configured value, {blue}start value 3 months, open point 2{/blue}) | `LogRetentionPolicy.months` |
| 2 | List the partitions of `verification_logs` | `LogPartitionRepository.list_partitions` |
| 3 | A partition is dropped only when its whole month is older than the period | `LogRetentionPolicy.oldest_available` |
| 4 | Drop each one as the retention role; the application role cannot | `LogPartitionRepository.drop_partition` |
| 5 | Record the number removed in the job log and one audit entry (A09) | `AuditService.record` |
| 6 | On any failure raise `LogJobFailedException`; the scheduler alerts the named owner; nothing is retried in a way that could drop a wrong partition | `LogRetentionTask.run` |

`LogPartitionService.ensure_ahead(now)` creates the partitions of the next two months, so a write never fails on a missing partition. `LogRetentionTask.run` calls `ensure_ahead` first, then `drop_expired`. Dropping whole partitions leaves rows up to 3 months plus the part of a month; the read side hides rows older than the period, so a person never reads an expired row (AC-SEC-TEN-14-05).

---

### 6.6 Slice F: front end, screen TEN-14 (US-TEN07-007 to 013)

**HF page:** `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-14-audit-log-viewer.html` (states: `main`, `no-results`, `detail-panel-for-one-check`; the page also holds a hidden Viewer note and an export toast). Images: `EPIC-TEN-07-audit-log/images/TEN-14-audit-log-viewer_*.png`.

| File (real repo path) | State | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `frontend/src/app/(tenant)/monitoring/auditlogs/page.tsx` | New | `page.tsx` renders `AuditLogsPage` (thin, rule F1) | US-TEN07-007 | C-TEN07-01 | `ST-TEN07-007-FE-01` |
| `frontend/src/constants/addressMap.ts` | New or extend (shared file; folder holds `.gitkeep` only) | `ROUTES.monitoring.auditlogs` = `/monitoring/auditlogs` | US-TEN07-007 | - | `ST-TEN07-007-FE-02` |
| `frontend/src/lib/time.ts` | New or reuse (shared day helper, first epic to need it builds it) | `toUtcIso(istLocal)`, `formatIst(utcIso)`, `todayRangeIst()` | US-TEN07-007 | - | `ST-TEN07-007-FE-03` |
| `frontend/src/features/monitoring/types/log.types.ts` | New | `LogRow`, `LogPage`, `LogFilter`, `LogDetail` | US-TEN07-007 | C-TEN07-01 | `ST-TEN07-007-FE-04` |
| `frontend/src/features/monitoring/constants/logs.constants.ts` | New | `OUTCOME_OPTIONS`, `PAGE_SIZE` (50), `DEFAULT_RETENTION_TEXT` | US-TEN07-007 | C-TEN07-01 | `ST-TEN07-007-FE-05` |
| `frontend/src/features/monitoring/hooks/monitoring.keys.ts` | New or extend (shared with the tenant dashboard) | `monitoringKeys.logs(filter)`, `monitoringKeys.logDetail(id)` | US-TEN07-007 | - | `ST-TEN07-007-FE-06` |
| `frontend/src/features/monitoring/services/logs.service.ts` | New | `listLogs(filter, cursor)`, `getLog(checkId)`, `exportLogs(filter)` | US-TEN07-007 | C-TEN07-01 | `ST-TEN07-007-FE-07` |
| `frontend/src/features/monitoring/hooks/useAuditLogs.ts` | New | `useAuditLogs(filter)` (TanStack infinite query) | US-TEN07-007 | C-TEN07-01 | `ST-TEN07-007-FE-08` |
| `frontend/src/features/monitoring/components/AuditLogsPage/AuditLogsPage.tsx` | New | `AuditLogsPage`: `render` (states: loading, rows, no results, error) | US-TEN07-007 | C-TEN07-01 | `ST-TEN07-007-FE-09` |
| `frontend/src/features/monitoring/components/LogTable/LogTable.tsx` | New | `LogTable`: `render`, `onOpen(checkId)`; cells as text only | US-TEN07-007 | C-TEN07-01 | `ST-TEN07-007-FE-10` |
| `frontend/src/features/monitoring/schemas/logFilterSchema.ts` | New | `logFilterSchema` (zod: lengths, characters, end not before start) | US-TEN07-008 | C-TEN07-01 | `ST-TEN07-008-FE-01` |
| `frontend/src/features/monitoring/components/LogFilterBar/LogFilterBar.tsx` | New | `LogFilterBar`: `onChange`, `onClear`; built on the shared `FilterBar` | US-TEN07-008 | C-TEN07-01 | `ST-TEN07-008-FE-02` |
| `frontend/src/features/monitoring/components/LogsEmptyState/LogsEmptyState.tsx` | New | `LogsEmptyState`: message, Clear filters | US-TEN07-009 | C-TEN07-01 | `ST-TEN07-009-FE-01` |
| `frontend/src/features/monitoring/hooks/useCheckDetail.ts` | New | `useCheckDetail(checkId)` | US-TEN07-010 | C-TEN07-02 | `ST-TEN07-010-FE-01` |
| `frontend/src/features/monitoring/components/CheckDetailDrawer/CheckDetailDrawer.tsx` | New | `CheckDetailDrawer`: `render`, `onClose`; uses the shared `StepTimeBar` | US-TEN07-010 | C-TEN07-02 | `ST-TEN07-010-FE-02` |
| `frontend/src/features/monitoring/hooks/useExportLogs.ts` | New | `useExportLogs()` (one press, one export; disabled while running) | US-TEN07-011 | C-TEN07-03 | `ST-TEN07-011-FE-01` |
| `frontend/src/features/monitoring/components/LogFilterBar/LogFilterBar.tsx` | New (same file) | `LogFilterBar.onExport` | US-TEN07-011 | C-TEN07-03 | `ST-TEN07-011-FE-02` |
| `frontend/src/features/monitoring/components/RetentionNote/RetentionNote.tsx` | New | `RetentionNote.render(months)` | US-TEN07-012 | C-TEN07-01 | `ST-TEN07-012-FE-01` |
| `frontend/src/features/monitoring/components/ViewerBanner/ViewerBanner.tsx` | New | `ViewerBanner.render` (shown for role 20002) | US-TEN07-013 | C-TEN07-01 | `ST-TEN07-013-FE-01` |
| `frontend/src/features/monitoring/index.ts` | Extend (skeleton, `export {}`) | exports `AuditLogsPage` (rule F7) | US-TEN07-007 | - | `ST-TEN07-007-FE-11` |

**HF block to component**

| HF block (class in the page) | State | Component that draws it | Story |
|---|---|---|---|
| Page head (`page-head`, title and line) | main, no-results | `AuditLogsPage` | 007 |
| Read only note (`viewer-note` with `alert info`) | viewer | `ViewerBanner` | 013 |
| Filter row (`toolbar`: two `datetime-local`, Employee ID, Group, Outcome, Reason code) | main, no-results | `LogFilterBar` on `FilterBar` | 008 |
| Export CSV button (`data-csv`) and toast "CSV exported" | main | `LogFilterBar.onExport`, shared `Toast` | 011 |
| Table (`tbl`: Time, Key, Employee, Group, Outcome, Reason code, Score, Time taken) | main | `LogTable` (outcome drawn by shared `Pill`) | 007 |
| "deleted employee, ID only" small note on a row | main | {blue}`LogTable` shows the ID and no name for every row; the small note needs a stored flag that does not exist (open point 4){/blue} | 007 |
| Card foot (retention sentences) | main | `RetentionNote` | 012 |
| No-results block (message, Clear filters) | no-results | `LogsEmptyState` | 009 |
| Drawer (`drawer`, `dl`, step bar, legend, two muted lines) | detail panel | `CheckDetailDrawer` with `StepTimeBar` | 010 |

**Steps: front-end methods**

| Method | Steps |
|---|---|
| `AuditLogsPage.render` | 1 Read the role from the session store; 2 show `ViewerBanner` for 20002; 3 default filter = today 00:00 to 23:59 IST through `todayRangeIst`; 4 `useAuditLogs(filter)`; 5 loading shows a skeleton, error shows the message and Retry with no stale rows, empty shows `LogsEmptyState`, rows show `LogTable`; 6 a call after the session ended is not sent (the client sends the user to sign-in) |
| `LogFilterBar.onChange` | 1 Check the value with `logFilterSchema` (comfort only; the server decides); 2 show the message beside the field; 3 on a valid change convert IST input to UTC with `toUtcIso`; 4 update the filter, which reloads the list |
| `LogFilterBar.onExport` | 1 Disable the button; 2 `useExportLogs` sends the same filters as GET values; 3 on success save the file and show the toast; 4 EXPORT_TOO_LARGE shows "narrow the filters"; 5 enable the button |
| `LogTable.render` | One row per check; every cell is a React text node (no `dangerouslySetInnerHTML`); long employee ID cut with a tooltip; time shown in IST by `formatIst`; the time is a link that calls `onOpen(checkId)`; "More" reads the next page by cursor |
| `CheckDetailDrawer.render` | `useCheckDetail(checkId)`; fields as plain text; steps drawn by `StepTimeBar`; line "Total N ms" ({blue}the HF line "on average" is wrong for one check, open point 8{/blue}); NOT_FOUND shows "entry no longer available" |
| `RetentionNote.render(months)` | Three sentences; months from `meta.retention_months`, else 3 |

```mermaid
sequenceDiagram
  participant U as Admin or Viewer
  participant P as AuditLogsPage
  participant H as useAuditLogs
  participant S as logs.service
  participant API as GET /admin/v1/logs
  U->>P: opens Monitoring, Audit Log Viewer
  P->>H: filter = today (IST to UTC)
  H->>S: listLogs(filter)
  S->>API: GET with query values
  API-->>S: rows, next_cursor, meta
  S-->>P: LogPage
  U->>P: opens a time link
  P->>S: getLog(checkId) via useCheckDetail
  S-->>P: detail, drawer opens
```

Frontend security notes (A03): all values are text nodes; filter values go as GET query values and are not put in the address bar of the page; the check id of a row is held in memory and is not in the address; the browser checks are a convenience, the server decides.

---

### 6.7 Slice G: integration and security packs (US-TEN07-014, 015)

| File (real repo path) | State | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/tests/api/test_audit_log_journey.py` | New | journey: three checks, both routes, delete employee, compare rows, two tenants | US-TEN07-014 | C-TEN07-04 | `ST-TEN07-014-IN-01` |
| `frontend/tests/e2e/audit-log-journey.spec.ts` | New | Playwright: rows on the page match the API | US-TEN07-014 | C-TEN07-01 | `ST-TEN07-014-IN-02` |
| `backend/tests/security/test_audit_log_security.py` | New | cross-tenant, platform user, hostile strings, tamper attempts | US-TEN07-015 | C-TEN07-01 | `ST-TEN07-015-IN-01` |
| `scripts/check.sh` | Keep (exists; `make check` runs the dependency audit of EPIC-SEC-01) | `DependencyAuditGate.run` (platform gate; no library added by this epic) | US-TEN07-015 | - | `ST-TEN07-015-IN-02` |

**Journey (US-TEN07-014):** make a verified, a refused and a spoof-blocked check for tenant 1 and one check for tenant 2; read through both routes; delete the employee (EPIC-API-07, EPIC-TEN-02); read again (the ID stays, no face data); compare the rows between the routes; confirm tenant 2 sees none of tenant 1. **Security pack (US-TEN07-015):** cross-tenant list, detail and export; platform-user attempts; hostile strings; attempts to change or remove an entry through the application and behind it (a direct UPDATE as the application role fails; a change as an owner is found by `verify_day`); dependency audit in `make check`.

## 7. Contract ownership

All six contracts of the stories are owned by this epic. The tables of fields and errors are in `stories.json` and in the story pages; they are not repeated here.

| Contract | Route or call | Owner story | Slice | Notes |
|---|---|---|---|---|
| C-TEN07-01 | `GET /admin/v1/logs` (list, filter, page) | US-TEN07-002 | B | Console; Annex D.4 |
| C-TEN07-02 | `GET /admin/v1/logs/{check_id}` | US-TEN07-003 | B | {blue}Path suggested; Annex D is silent{/blue} |
| C-TEN07-03 | `GET /admin/v1/logs?format=csv` | US-TEN07-004 | C | {blue}Path and parameter suggested (open point 6, 19){/blue} |
| C-TEN07-04 | `GET /v1/telemetry/logs` | US-TEN07-005 | D | Annex D.3. EPIC-API-05 holds C-API05-08 for the same route as reference-only; owned by EPIC-TEN-07 (settled in `contract-overlaps.md`) |
| C-TEN07-05 | `check_log_service.write(check)` (internal) | US-TEN07-001 | A | Called by the check pipeline of EPIC-API-02 |
| C-TEN07-06 | `log_retention_task` (daily job) | US-TEN07-006 | E | Scheduler |

**Called, not owned:** C-TEN05-07 key verification (owned by EPIC-TEN-05, used by slice D through `ApiKeyAuthenticationService`; stand-in until it exists: a fake key store in `tests/`); C-SEC01-01 standard failure body (EPIC-SEC-01); the reply envelope of EPIC-API-05; the group list of EPIC-TEN-04 (through `GroupNamePort`).

## 7a. Security controls (OWASP control table)

Secure coding baseline of EPIC-SEC-01 (internal code letters A01 to A10; this is not a claim of compliance or certification). Controls built ahead of the change request keep the {blue}CR-baseline{/blue} mark of the epic. Platform classes are named with their epic; this epic builds no platform control.

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | Tenant comes from the session, every query filtered by tenant; foreign check or tenant id gives nothing | US-TEN07-002, 003 | CheckLogService.read | `ST-TEN07-002-BE-07` | AC-SEC-TEN-14-01 | Reuse TenantScopeService (EPIC-SEC-01) for the filter; New: the query in the repository and the cross-tenant test |
| A01 | Detail by id: unknown and foreign ids give the same NOT_FOUND | US-TEN07-003 | CheckLogService.read_one | `ST-TEN07-003-BE-01` | AC-SEC-TEN-14-01 | New |
| A01 | Viewer may read and export; no write route exists; any write is refused | US-TEN07-002 | RolePermissionPolicy.allows | `ST-TEN07-002-BE-13` | AC-SEC-TEN-14-02 | Reuse RolePermissionPolicy (EPIC-SEC-01) |
| A01 | Platform Super Admin and Support are refused on the tenant log | US-TEN07-002 | RolePermissionPolicy.allows | `ST-TEN07-002-BE-13` | AC-SEC-TEN-14-03 | Reuse RolePermissionPolicy (EPIC-SEC-01) |
| A01 | Key-based route: missing, wrong, revoked or device-scope key refused; tenant is the key's tenant | US-TEN07-005 | ApiKeyAuthenticationService.authenticate | `ST-TEN07-005-BE-05` | AC-SEC-TEN-14-04 | Reuse ApiKeyAuthenticationService (EPIC-SEC-01; key rules of EPIC-TEN-05) |
| A01 | Nothing older than the retention period is returned, even on a direct call | US-TEN07-002 | LogFilterPolicy.validate | `ST-TEN07-002-BE-02` | AC-SEC-TEN-14-05 | New |
| A02 | No photo, template, password, key secret or token in a row, reply, detail or export; key shows its prefix only | US-TEN07-001 | CheckLogService.write | `ST-TEN07-001-BE-07` | AC-SEC-TEN-14-12 | New: the write input has no such field and unknown fields are refused |
| A02 | Reply shapes carry only the allowed fields | US-TEN07-002, 003 | LogRowPresenter.present_page | `ST-TEN07-002-BE-12` | AC-SEC-TEN-14-12 | New |
| A02 | CSV reply tells browsers and proxies not to store it | US-TEN07-004 | LogCsvPresenter.response_headers | `ST-TEN07-004-BE-04` | AC-SEC-TEN-14-13 | Reuse no-store middleware (EPIC-SEC-01, AC-SEC-PLT-10); New: the header is also set by the presenter |
| A03 | Invalid filter value, unknown filter or sort name, end before start: refused naming the field | US-TEN07-002 | LogQuerySchema.to_filter | `ST-TEN07-002-BE-10` | AC-SEC-TEN-14-06 | Reuse request-schema rules (EPIC-SEC-01, AC-SEC-PLT-12, 16); New: the filter list of this log |
| A03 | Hostile strings are plain text: parameterised query only | US-TEN07-001 | DatabaseCheckLogRepository.page | `ST-TEN07-001-BE-05` | AC-SEC-TEN-14-07 | New |
| A03 | Markup or script in an employee ID or reason text is shown as text (table) | US-TEN07-007 | LogTable.render | `ST-TEN07-007-FE-10` | AC-SEC-TEN-14-08 | New |
| A03 | Same for the detail panel | US-TEN07-010 | CheckDetailDrawer.render | `ST-TEN07-010-FE-02` | AC-SEC-TEN-14-08 | New |
| A03 | {blue}Cells that start with = + - @ are neutralised in the CSV{/blue} | US-TEN07-004 | LogCsvPresenter.neutralise | `ST-TEN07-004-BE-04` | AC-SEC-TEN-14-09 | New |
| A04 | Page size above 200 refused; rate per minute limited (429 with the wait time) | US-TEN07-002, 005 | LogQuerySchema.to_filter | `ST-TEN07-002-BE-10` | AC-SEC-TEN-14-10 | Reuse RateLimitService (EPIC-SEC-01, AC-SEC-PLT-21); New: the page limit |
| A04 | Key-based route is rate limited per key | US-TEN07-005 | RateLimitService.check | `ST-TEN07-005-BE-05` | AC-SEC-TEN-14-10 | Reuse RateLimitService (EPIC-SEC-01) |
| A04 | {blue}Export limited by period and rows; very large exports go to the queue port, never run inline{/blue} | US-TEN07-004 | LogExportService.export_csv | `ST-TEN07-004-BE-01` | AC-SEC-TEN-14-11 | New |
| A05 | Any failure of the log routes gives the standard failure body: no stack, query or path | US-TEN07-002 | ExceptionHandler.handle | `ST-TEN07-002-BE-13` | AC-SEC-TEN-14-16 | Reuse ExceptionHandler (EPIC-SEC-01, C-SEC01-01) |
| A06 | {blue}Dependency audit stops the build on critical or high findings; no new library{/blue} | US-TEN07-015 | DependencyAuditGate.run | `ST-TEN07-015-IN-02` | AC-SEC-TEN-14-17 | Reuse DependencyAuditGate (EPIC-SEC-01, US-SEC01-023) |
| A07 | N/A | - | N/A | - | - | Sign-in, second factor, session and passwords are platform controls (EPIC-LGN-01, EPIC-SEC-01); this epic has no sign-in and no credential of its own, and no AC-SEC criterion of its stories names A07 |
| A08 | Existing entry cannot be changed or removed through the application; a change behind it is detected | US-TEN07-001 | CheckLogSealService.verify_day | `ST-TEN07-001-BE-08` | AC-SEC-TEN-14-14 | New: row MAC and daily seal; uses the platform chain rule |
| A08 | Application role has INSERT and SELECT only; no update or delete method exists | US-TEN07-001 | CheckLogRepository.add | `ST-TEN07-001-BE-04` | AC-SEC-TEN-14-14 | New |
| A08 | Only the retention job removes entries | US-TEN07-006 | LogPartitionService.drop_expired | `ST-TEN07-006-BE-04` | AC-SEC-TEN-14-14 | New |
| A09 | {blue}Export and refused requests are audited: who, what, when, result{/blue} | US-TEN07-004 | AuditService.record | `ST-TEN07-004-BE-01` | AC-SEC-TEN-14-15 | Reuse AuditService (EPIC-SEC-01, AC-SEC-PLT-47) |
| A10 | N/A | - | N/A | - | - | This epic makes no call to another address on a user's behalf: it reads its own table and returns the reply |

Notes for the table. A refused request on the log is written by the platform guards (AC-SEC-PLT-47); the export entry is written by `LogExportService.export_csv`. Blue text in a row is a suggestion that the criterion itself carries. The platform LLD (EPIC-SEC-01) names the exact classes; if a name differs there, this table is corrected, not the design.

**Control steps inside the methods** are in the steps tables of slices A to E (steps 2 of `write`, 1 and 4 of `to_filter`, 2 of `export_csv`, 4 of `drop_expired`).

## 8. Integration and Dependencies

### 8.1 What this epic needs from others

| Need | Owner | Status | Where used | How reached | Stand-in until it exists |
|---|---|---|---|---|---|
| Check pipeline calls `CheckLogService.write` | EPIC-API-02 | INTERNAL-CONFIRMED | Slice A | `libs.audit` public door | A pytest fake pipeline calls `write` in the tests of slice A and G |
| Console session, role guards, tenant scope | EPIC-LGN-01, EPIC-SEC-01 | INTERNAL-CONFIRMED | Slices B, C | Guards of `admin_api` | Test guard that fixes a tenant and role |
| Key verification and admin scope | EPIC-TEN-05 (C-TEN05-07), EPIC-SEC-01 | INTERNAL-CONFIRMED | Slice D | `ApiKeyAuthenticationService` | Fake key store in tests |
| Audit writer `AuditService` | EPIC-SEC-01 | INTERNAL-CONFIRMED | Slices A, C, E | `libs.audit` | `InMemoryAuditService` in `audit_fakes.py` |
| Group names (and group list for the filter) | EPIC-TEN-04 | INTERNAL-CONFIRMED | Slices B, D, F | Port `GroupNamePort`; front end calls the groups route of EPIC-TEN-04 | `IdAsNameGroupNames` returns the id as the name; the filter shows "All groups" only |
| Shared `FilterBar` | EPIC-TEN-02 | INTERNAL-CONFIRMED | Slice F | `components/console/FilterBar` | A local row of inputs in `LogFilterBar`, swapped when the shared one lands |
| Shared `StepTimeBar` | EPIC-TEN-10 | INTERNAL-CONFIRMED | Slice F | `components/console/StepTimeBar` | A local bar in `CheckDetailDrawer`, swapped later |
| Standard error body, envelope | EPIC-SEC-01, EPIC-API-05 | INTERNAL-CONFIRMED | B, D | Exception handler, envelope presenter | Plain JSON body in tests |
| Employee deletion keeps the ID by value | EPIC-API-07, EPIC-TEN-02 | INTERNAL-CONFIRMED | Slice A, G | No link; `matched_user_id` is text | none needed |
| Viewer role definition | EPIC-TEN-09 | INTERNAL-CONFIRMED | Slice F | Role code 20002 in the session | Role read from the test session |

### 8.2 TBD-Future of the stories: port and stand-in

| TBD-Future (from the stories) | Story | Port (named interface) | Stand-in | Resolution trigger |
|---|---|---|---|---|
| TBD-Future: tamper rule for verification_logs and erasure on request (Appendix B points 4 and 9) | 001 | `CheckLogSealService` (row MAC and daily seal) and a flag column reserved for erasure | Row MAC and daily seal as designed; no erasure | ABC counsel (4), architect (9) |
| TBD-Future: platform and Viewer rules (Appendix B point 5); outcome list (point 3) | 002 | `RolePermissionPolicy.allows`; `LogOutcomePolicy` | Platform roles refused; Viewer reads; list of three plus `not_matched` on the row only | Product owner |
| TBD-Future: detail path (Appendix B point 1) | 003 | Router path constant `LOG_DETAIL_PATH` | `/admin/v1/logs/{check_id}` | Architect |
| TBD-Future: CSV size limit and format parameter (Appendix B point 6) | 004 | `LargeExportPort.submit`, `AuditSettings.export_max_days`, `export_max_rows` | `RefuseLargeExport`; 31 days and 100,000 rows | Product owner |
| TBD-Future: which scope may call it (Appendix B point 1) | 005 | `RolePermissionPolicy.allows` (scope) | Administrator scope only | Architect |
| TBD-Future: on-premise retention (Q-003, Appendix B point 2); retention of administrator audit (point 7) | 006 | `LogRetentionPolicy.months` reading `AuditSettings.retention_months` | 3 months; 12 months for the administrator audit stays suggested and is not built here | ABC |
| TBD-Future: time-zone label and outcome list (Appendix B points 3 and 8) | 007 | `lib/time.ts` `formatIst`, `OUTCOME_OPTIONS` | Label "IST" (blue) in the column head; three options | Design, product owner |
| TBD-Future: outcome list (Appendix B point 3) | 008 | `OUTCOME_OPTIONS` | Three options | Product owner |
| TBD-Future: export size limit (Appendix B point 6) | 011 | Message for EXPORT_TOO_LARGE | Generic "narrow the filters" | Product owner |
| TBD-Future: on-premise retention (Q-003, Appendix B point 2) | 012 | `meta.retention_months` | 3 months text | ABC |
| TBD-Future: Viewer rule in the HLD role table (Appendix B point 5) | 013 | Role code in the session store | 20002 shows the banner | Product owner |
| EPIC-TEN-06 policy change records are not shown on this screen (INTERNAL-TBD-Future, Appendix B point 7) | epic | `AuditService` read side (not built) | Not shown; no tab | Product owner |

### 8.3 What other epics need from this one

| Epic | Needs | Provided by |
|---|---|---|
| EPIC-API-02 | `CheckLogService.write` inside the check transaction | Slice A (C-TEN07-05) |
| EPIC-API-05 | The route `GET /v1/telemetry/logs` (C-API05-08 references C-TEN07-04) | Slice D |
| EPIC-API-06 | Operations calls on the same telemetry group; no change to this route | Slice D |
| EPIC-TEN-10 | Rows of `verification_logs` to build `check_rollups` (read through `libs.audit` or the table, decided by EPIC-TEN-10) | Slice A |
| EPIC-TEN-08 | Nothing in code; navigation only | none |
| EPIC-API-07 | Rows keep the employee ID by value | Slice A (T-D6) |

### 8.4 Risks

| Risk | Effect | Handling |
|---|---|---|
| Console path and key-based call not aligned (point 1) | Two sign-ins for one data set | Both call `CheckLogService.read`; the path decision changes the router only |
| A row MAC on every insert adds time to the check | Slower check | One HMAC of a short string; measure in the load test (15 to 25 checks per second) |
| Export holds the table busy | Slower checks | Keyset batches, size limit, queue port |
| Partition missing on the 1st of a month | Write fails | `ensure_ahead` creates two months ahead; alert on failure |
| Old partitions kept up to one extra month | A reader could see an expired row | The read side clamps to `oldest_available` |

## 9. Build order (by dependency)

| Step | Build | Why first | Stories |
|---|---|---|---|
| 1 | `AuditSettings`, migration `0005_verification_logs`, `CheckLogModel`, `CheckFacts`, repository (contract, database), `CheckLogSealService`, `CheckLogService.write` | Everything reads what this writes; the check pipeline needs it | 001 |
| 2 | Policies (`LogFilterPolicy`, `LogOutcomePolicy`, `LogRetentionPolicy`), `LogCursorService`, read shapes, `GroupNamePort` with its stand-in | One rule set for both routes | 002 |
| 3 | `CheckLogService.read`, `read_one`, schemas, presenter, console router | First thing the page needs | 002, 003 |
| 4 | Partition service, `LogRetentionTask`, `LogIntegrityTask` | Needed before the first month ends | 006 (and 001 for the integrity task) |
| 5 | Key-based router | Same service, new door | 005 |
| 6 | Export service, CSV presenter, router branch | Needs the filter and read path | 004 |
| 7 | Front end: route, types, service, hooks, `LogTable`, `AuditLogsPage` | Needs step 3 | 007 |
| 8 | `LogFilterBar`, `LogsEmptyState`, `RetentionNote`, `ViewerBanner` | Page parts | 008, 009, 012, 013 |
| 9 | `CheckDetailDrawer` | Needs C-TEN07-02 | 010 |
| 10 | Export button | Needs step 6 | 011 |
| 11 | Journey and security packs | Last | 014, 015 |

Sprint allocation comes at sprint planning. The estimation workbook allows 48.0 h for this screen; the stories note that the total looks small (17 security criteria, two routes, export, retention, tamper rule). {blue}Suggested: review it after open points 1, 6 and 9 are decided.{/blue}

## 10. Test plan summary

Counts are taken from the test plans in `EPIC-TEN-07-audit-log-stories.html` (108 cases). Tools: pytest (back end), Vitest and Playwright (front end). Result folders follow the stories: `docs/releases/R<n>/sprints/S<nn>/test-results/<type>/`.

### 10.1 By test type

| Type | Letter | Tool | Count | Counted from |
|---|---|---|---|---|
| Unit | J | pytest (back end), Vitest (front end) | 29 | Stories' test plans |
| API | P | pytest with the test client | 17 | Stories' test plans |
| End to end | E | Playwright | 18 | Stories' test plans |
| Contract | C | pytest against the OpenAPI export (`docs/openapi/`) | 14 | Stories' test plans (one per story except 015) |
| Security | S | pytest in `tests/security`, one case per criterion at least | 30 | Stories' test plans; they cover the 17 criteria of 7a (the table adds no case that the stories do not have) |
| UX | UX | Playwright with screen comparison (`tests/ux`, `tests/visual`) | 5 | {blue}Suggested from the HF states, not in the stories: UX-TEN14-main, UX-TEN14-no-results, UX-TEN14-detail-panel, UX-TEN14-viewer, UX-TEN14-export-toast{/blue} |
| Workflow journey | WF | Playwright | 1 | WF-14 and workflow W10 (filter, read, export, go to usage) |
| Integration journey | IT | pytest and Playwright | 1 | US-TEN07-014 (check to log to both routes; 3 P and 3 E cases are in the 108) |

The dedicated OWASP, negative-case and performance suites (letters O, N, F) are listed here by name once their skills exist. A load case for the write path (row MAC cost at 15 to 25 checks per second) is {blue}suggested in `tests/load`{/blue}.

### 10.2 By story (from the stories' test plans)

| Story | J | P | E | C | S | Total |
|---|---|---|---|---|---|---|
| US-TEN07-001 | 4 | 4 | 0 | 1 | 2 | 11 |
| US-TEN07-002 | 4 | 4 | 0 | 1 | 8 | 17 |
| US-TEN07-003 | 2 | 2 | 0 | 1 | 2 | 7 |
| US-TEN07-004 | 1 | 1 | 0 | 1 | 5 | 8 |
| US-TEN07-005 | 1 | 1 | 0 | 1 | 2 | 5 |
| US-TEN07-006 | 2 | 2 | 0 | 1 | 1 | 6 |
| US-TEN07-007 | 3 | 0 | 3 | 1 | 1 | 8 |
| US-TEN07-008 | 2 | 0 | 2 | 1 | 1 | 6 |
| US-TEN07-009 | 2 | 0 | 2 | 1 | 0 | 5 |
| US-TEN07-010 | 2 | 0 | 2 | 1 | 1 | 6 |
| US-TEN07-011 | 1 | 0 | 1 | 1 | 1 | 4 |
| US-TEN07-012 | 3 | 0 | 3 | 1 | 0 | 7 |
| US-TEN07-013 | 2 | 0 | 2 | 1 | 1 | 6 |
| US-TEN07-014 | 0 | 3 | 3 | 1 | 0 | 7 |
| US-TEN07-015 | 0 | 0 | 0 | 0 | 5 | 5 |

The per-story figures add to 108. Coverage rules: every story has at least one C case except US-TEN07-015 (S only); every back-end story has J, P and S cases; every front-end story has E cases and J cases.

## 11. Open points with a suggested answer

Points 1 to 11 are Appendix B of the epic. Points 12 to 20 are design questions found while writing this LLD. Nothing here is decided by this document.

| No. | Open point | Suggested answer |
|---|---|---|
| 1 | Console path against key-based path (Appendix B 1) | {blue}Console uses `/admin/v1/logs`; `/v1/telemetry/logs` is for integrators with an administrator-scope key. Both call one service.{/blue} |
| 2 | On-premise retention (Appendix B 2; Q-003) | {blue}3 months start value in `AuditSettings`, changeable by ABC's administrator.{/blue} |
| 3 | Outcome list (Appendix B 3) | {blue}Add Not matched to the filter; the row already shows it.{/blue} |
| 4 | Rows after deletion and erasure on request (Appendix B 4) | {blue}Confirm T-D6; reserve a nullable erasure flag column now so no migration is needed later.{/blue} |
| 5 | Viewer and platform roles (Appendix B 5) | {blue}Add Viewer to the HLD roles; platform roles refused on the tenant log.{/blue} |
| 6 | CSV export and its limits (Appendix B 6) | {blue}Add `format=csv` to FR-023.2; 31 days and 100,000 rows to start.{/blue} |
| 7 | Administrator action log on TEN-14 (Appendix B 7) | {blue}Not on this screen in Phase 1; state that Deepmindz reads it; keep 12 months.{/blue} |
| 8 | Wording and time zone (Appendix B 8) | {blue}"Total 186 ms"; label times IST.{/blue} |
| 9 | Tamper rule for check logs (Appendix B 9) | {blue}Same append-only rule; see 14 for the design.{/blue} |
| 10 | Baseline as change request (Appendix B 10) | {blue}Keep and list as CR-baseline.{/blue} |
| 11 | TLS wording (Appendix B 11) | {blue}Align to TLS 1.2 or higher.{/blue} |
| 12 | Front-end feature folder: epic says `features/audit-logs`; structure v0.2 has no such folder and gives M007 to `features/monitoring` | {blue}Use `monitoring` (rules F6, F17). If the team prefers a separate feature, add it to the module map first.{/blue} |
| 13 | Annex C has no columns for strictness used, pass mark, photo count; `check_id` has no column | {blue}Add `strictness_used`, `liveness_pass_mark`, `photos_count`; use `request_id` as `check_id`. Update Annex C.{/blue} |
| 14 | Tamper design: a hash chain per row would make every check wait for the previous one | {blue}Row MAC at write plus a daily seal chained by the platform audit helper; a daily job verifies. Confirm with the architect.{/blue} |
| 15 | Export limits and queued export | {blue}31 days and 100,000 rows; queued export as a later item behind `LargeExportPort`.{/blue} |
| 16 | Group names: `audit` cannot import `sites` (layers) | {blue}`GroupNamePort` filled by the app; alternative is to store the group name with each row (then a renamed group would show the old name).{/blue} |
| 17 | Migration numbering: Annex C puts the log tables in revision 0005 together with usage tables | {blue}One revision file per table group (`0005_verification_logs`), same revision number prefix; confirm with the owner of the usage tables.{/blue} |
| 18 | Cursor format | {blue}Signed opaque cursor of created time and id; replace by the platform paging helper if one is built.{/blue} |
| 19 | Export on the same path with `format=csv` against its own path | {blue}Keep the same path as the contract says; the router branches on the validated `format` value.{/blue} |
| 20 | Retention role: who owns the partitions | {blue}A separate database role for the retention job (drop rights); the application role cannot drop. Confirm with operations.{/blue} |

## 12. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: 12 sections, 7 slices, OWASP control table, open points | Deepmindz |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.
