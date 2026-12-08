# LLD EPIC-TEN-08 Tenant usage

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the stories, the HLD or the structure document.{/blue}


## 1. Purpose, scope, status

This is the Low-Level Design of **EPIC-TEN-08 Tenant usage** (module M002, Tenant Admin console). One screen, **TEN-15 Tenant Usage**, shows how many checks the tenant has used this month against its allowance, the checks and photos per day, and lets the Tenant Administrator or Viewer export the figures as CSV. The numbers are the same as the platform usage report (FR-010.2).

| Item | Count or value |
|---|---|
| User stories | 8 (2 back end, 4 front end, 2 integration) |
| Contracts | 2 (C-TEN08-01 usage JSON, C-TEN08-02 usage CSV); both owned here; the platform scope of the same path is EPIC-PLT-03 (C-PLT03-01) |
| Screens and states | 1 screen (TEN-15), 2 HF states (main, no usage yet) |
| Slices | 6 (S1 and S2 back end, S3 to S5 front end, S6 integration tests) over a thin foundation (6.0) |
| File rows / classes / sub-tasks | 61 file rows / about 94 named classes and functions / 61 reserved sub-tasks (ST-TEN08-nnn-BE\|FE\|IN-nn) |
| OWASP control table (7a) | 14 rows: 11 controls for the 11 `AC-SEC-TEN-15` criteria, 3 N/A with a reason (A07, A08, A10) |
| Test cases taken from the stories | 71 (J 19, P 10, E 11, C 7, S 24); plus 2 UX cases and 1 IT journey from this LLD |
| Sources and versions | Epic v0.1, stories v0.1, HLD v0.9 (and Annex C, D, E, G), secure coding baseline v0.1, project structure v0.2, HF mock-up of 5 Dec 2026 |
| Status | Draft v0.1 for review. Pass 1 only: the LLD document; pseudo-code files follow after acceptance. |

Not in scope: the platform usage report (EPIC-PLT-03), changing the allowance (EPIC-PLT-02), a chart of usage over time, invoices (epic section 16).


## 2. Approach in plain words

- **Reuse first.** The route file `usage_router.py` and the library `libs/usage` already exist as empty skeletons; they are extended, not replaced. Counting (`UsageCounterService`) and the tables belong to EPIC-API-02 and EPIC-PLT-03; this epic only reads them.
- **Thin router.** One route for JSON and CSV (`GET /admin/v1/usage`, `format=csv`): guards, query shape, one service call, presenter. No repository and no SQL in the router (B4).
- **Small classes.** Period rules, figures and export are three services; none passes 250 lines, no method passes 30 lines.
- **One owner per contract.** C-TEN08-01 is owned by US-TEN08-001 and C-TEN08-02 by US-TEN08-002. The front end only calls them.
- **The tenant comes from the session, never from the request.** Every query is limited to that tenant; row-level security is the second lock.
- **One day rule.** The IST day is decided by one helper shared with the platform report, so both reports show the same days (Appendix B point 5).
- **Assume, never block.** The 80 percent warning (EPIC-PLT-02) and the platform report (EPIC-PLT-03) are reached through ports with stand-ins (section 8).


## 3. Reuse and change register

State today is read from the repository (`source-code`) with `ls` on 5 Dec 2026. Platform = shared by all epics; domain = specific to usage.

| Item | Platform or domain | State today (seen) | Action | Note |
|---|---|---|---|---|
| `backend/apps/admin_api/routers/usage/usage_router.py` | Domain | Exists, skeleton (empty `APIRouter`) | Extend | Add `read_usage`, `refuse_write`, `_csv_reply` |
| `backend/libs/usage/__init__.py` | Domain | Exists, empty `__all__` | Extend | Public door; export the services and ports |
| `frontend/src/features/usage/index.ts` and its folders | Domain | Exists, `export {}`, subfolders with .gitkeep | Extend | Add components, hooks, services, schemas, types; delete the .gitkeep files (G5) |
| `backend/apps/admin_api/main.py` | Platform | Exists, `create_app` raises NotImplementedError | Extend | One `include_router` line; the app wiring is built by the platform work |
| `UsageCounterService`, usage models, write side of the repositories | Domain (other epic) | Not in the repo (only the `libs/usage` door) | Keep (EPIC-API-02, EPIC-PLT-03 build it) | This epic reads through the repository contracts; stand-in `FakeUsageDailyRepository` |
| `tenant_limits` reader (allowance) | Domain (other epic) | Not in the repo (`libs/tenants` has only the door) | Reuse (EPIC-PLT-02) | Through `AllowanceReaderPort`; stand-in `FixedAllowanceReader` |
| IST day helper | Platform | Not in the repo (`libs/common` has only the door) | New, shared | `IstDayService`; one rule for both usage reports |
| Guards, tenant scope, audit, rate limit, standard error, header middleware | Platform (EPIC-SEC-01) | Not in the repo | Reuse | Named in 7a and in section 8.1; never redesigned here |
| Console shell, ui kit, `EmptyState`, `ConfirmWithReason` | Platform (shell work, EPIC-SEC-01 for the console pieces) | Not in the repo (`components/` has only .gitkeep) | Reuse | Section 6.0 and Open point D-3 |
| `AllowanceMeter` | Domain | Not in the repo | New here, shared | EPIC-TEN-01 US-TEN01-016 reuses it from `features/usage` |
| `ReadOnlyNotice`, `RequestErrorNotice` | Platform (console pieces) | Not in the repo | New, shared | Needed by every screen; Open point D-4 (EPIC-TEN-01 calls the first `ViewerNote`) |
| Usage query service, period service, export service, CSV presenter, schemas, dependencies | Domain | Not in the repo | New | S1, S2 |


## 4. Architecture


### 4.1 Back end

```mermaid
flowchart LR
  B[Console browser] --> API[admin_api: usage_router]
  API --> DEP[dependencies: tenant scope, query check, export limit]
  DEP --> SCH[schemas: UsageQuerySchema]
  API --> SVC[libs/usage: UsageQueryService, UsageExportService]
  SVC --> PER[UsagePeriodService]
  PER --> DAY[libs/common: IstDayService]
  SVC --> REP[repositories: usage_daily, usage_monthly]
  SVC --> AP[ports: AllowanceReaderPort, AllowanceWarningPort]
  AP -.-> TEN[libs/tenants: tenant_limits]
  REP --> PG[(PostgreSQL 16, row-level security)]
  API --> PRE[presenters: TenantUsagePresenter, UsageCsvPresenter]
  DEP --> AUD[libs/audit: AuditService]
  DEP --> CACHE[libs/cache: RateLimitService]
```

Direction of imports (B3): `apps/admin_api` imports `libs/usage`, `libs/common`, `libs/audit`, `libs/cache`, `libs/access`; `libs/usage` imports `libs/common` and (through its door) `libs/tenants`; nothing imports upward. `libs/usage` and `libs/tenants` are in the same layer of `structure.config.json`; only the one-way import usage to tenants is used (Open point D-2).


### 4.2 Status

This epic has no stored lifecycle. The only states are the request states and the page states: see the status diagram in S3 (6.3).


### 4.3 Front end folders

```text
frontend/src/
  app/(tenant)/monitoring/tenantusage/page.tsx     route, thin
  constants/addressMap.ts                           ROUTES.tenantUsage
  components/console/ReadOnlyNotice, RequestErrorNotice
  features/usage/
    components/TenantUsagePage, AllowanceMeter, DailyUsageTable,
               NoUsageYetState, UsagePeriodPicker, UsageExportButton
    hooks/useTenantUsage.ts, useUsageExport.ts, usage.keys.ts
    services/tenantUsage.service.ts
    schemas/tenantUsageSchema.ts      types/tenantUsage.types.ts
    index.ts
```


## 5. Data

The data model is in HLD Annex C (C.2 keys, C.3 row-level security, C.5 retention). **This epic creates no table and no migration.** Tables `usage_daily`, `usage_monthly` and `tenant_limits` come from migrations 0001 and 0005 (EPIC-PLT-02, EPIC-PLT-03, EPIC-API-02).

| Story | Tables and access (from the story) |
|---|---|
| US-TEN08-001 | usage_daily (tenant_id, day: checks, photos) read only; usage_monthly (tenant_id, month) read only; tenant_limits (allowance) read only; admin_audit_log (refused or cross-tenant attempt) append only |
| US-TEN08-002 | usage_daily read only; admin_audit_log (export and refusal entries) append only |
| US-TEN08-003 | None written by this screen; the data is read or changed only through C-TEN08-01 (tables are described in the owner story). |
| US-TEN08-004 | None written by this screen; the data is read or changed only through C-TEN08-01 (tables are described in the owner story). |
| US-TEN08-005 | None written by this screen; the data is read or changed only through C-TEN08-02 (tables are described in the owner story). |
| US-TEN08-006 | None written by this screen; the data is read or changed only through C-TEN08-01, C-TEN08-02 (tables are described in the owner story). |
| US-TEN08-007 | usage_daily, usage_monthly read by both reports |
| US-TEN08-008 | Test data of two tenants; admin_audit_log read to confirm the entries |

Retention: `usage_daily` is dropped with the 3-month log, `usage_monthly` is kept 24 months (Annex C.5; Appendix B point 8). {blue}Suggested: the day-level window comes from `UsageSettings.day_retention_months` (default 3), so it changes with the decision and not with the code.{/blue}


## 6. Slices


### 6.0 Thin shared foundation (listed once)

The front end of every Tenant Admin screen shares the same frame and the same ported stylesheet. They are named here once and reused by every slice. This epic does not build them; it reserves no sub-task for them (Open point D-3).

| Foundation piece | Where | State today | Used by this epic for |
|---|---|---|---|
| Ported stylesheet: `hf-tokens.css` (colours, sizes) and `hf-ui.css` (`.page-head`, `.card`, `.card-head`, `.card-body`, `.table-wrap`, `.tbl`, `.alert`, `.btn`, `.crumbs`) | HF source `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/assets/`; target: brand tokens in `frontend/tokens/` and Tailwind classes in `frontend/src/styles/` (F11, no `.module.css`) | `tokens/` and `styles/` exist but are empty | Every HF block of TEN-15 |
| `TenantShell`, `SideMenu`, `TopBar`, `Breadcrumbs` | `frontend/src/components/layout/` and `app/(tenant)/layout.tsx` | Not in the repo | Frame around `TenantUsagePage`; menu entry Usage for Administrator and Viewer |
| `Button`, `Card`, `Table`, `Alert`, `PageHeader` | `frontend/src/components/ui/` (and `layout/` for `PageHeader`) | Not in the repo | Export button, the two cards, the daily table |
| `EmptyState` | `frontend/src/components/console/` | Not in the repo | No usage yet |
| Shared HTTP client `api-client.ts`, errors `errors.ts` | `frontend/src/lib/` | `lib/` has only .gitkeep | All calls (F8); 401 handling |
| Session store (role, tenant) | `frontend/src/store/` | Not in the repo | Role for the Viewer notice |


### 6.1 S1 Read the tenant usage (back end) - Tenant usage read: guards, period, figures, reply

One read-only route. The router checks the guards, takes the query shape and makes one service call. The tenant comes from the session only.

**Stories:** US-TEN08-001

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/usage/usage_router.py` | Extend (exists, skeleton). Skeleton has `router = APIRouter(prefix="/usage")` only; keep the prefix | `usage_router`: `read_usage` (GET, JSON), `refuse_write` (POST, PUT, PATCH, DELETE answer the guard then 405) | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-01 |
| `backend/apps/admin_api/dependencies/tenant_usage_scope_dependency.py` | New. folder has only .gitkeep (delete it) | `tenant_usage_scope_dependency`: `require_tenant_scope` [security] | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-02 |
| `backend/apps/admin_api/dependencies/usage_query_dependency.py` | New | `usage_query_dependency`: `parse_usage_query` [security] | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-03 |
| `backend/apps/admin_api/schemas/usage/usage_query_schema.py` | New. folder `schemas/` has only .gitkeep | `UsageQuerySchema`: `check_month`, `check_range`, `drop_unknown` [security] | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-04 |
| `backend/apps/admin_api/schemas/usage/usage_reply_schema.py` | New | `UsageReplySchema`, `UsageMonthItem`, `UsageDayItem` | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-05 |
| `backend/apps/admin_api/presenters/tenant_usage_presenter.py` | New | `TenantUsagePresenter`: `present` (dates and counts only) [security] | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-06 |
| `backend/libs/usage/services/usage_period_service.py` | New | `UsagePeriodService`: `resolve`, `oldest_day` | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-07 |
| `backend/libs/usage/services/usage_query_service.py` | New. Shares the counting with `UsageCounterService` (EPIC-API-02, EPIC-PLT-03; not in the repo yet) | `UsageQueryService`: `read_usage`, `list_days`, `_fill_gaps` | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-08 |
| `backend/libs/usage/ports/allowance_reader_port.py` | New. Port for the allowance of EPIC-PLT-02 | `AllowanceReaderPort`: `allowance_for(tenant_id)` | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-09 |
| `backend/libs/usage/services/tenant_limits_allowance_service.py` | New | `TenantLimitsAllowanceService`: `allowance_for` (reads `tenant_limits` through `libs.tenants`) | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-10 |
| `backend/libs/usage/ports/allowance_warning_port.py` | New | `AllowanceWarningPort`: `is_warning(used, allowance)` (TBD-Future EPIC-PLT-02) | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-11 |
| `backend/libs/usage/services/null_allowance_warning_service.py` | New | `NullAllowanceWarningService`: `is_warning` returns `None` until PLT-02 exists | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-12 |
| `backend/libs/usage/repositories/usage_daily/contract.py` | New. Read side only; the write side belongs to EPIC-PLT-03 US-PLT03-001 (same folder) | `UsageDailyRepository` (Protocol): `list_days` | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-13 |
| `backend/libs/usage/repositories/usage_daily/database.py` | New | `DatabaseUsageDailyRepository`: `list_days` (parameterised, tenant filter) | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-14 |
| `backend/libs/usage/repositories/usage_monthly/contract.py` | New | `UsageMonthlyRepository` (Protocol): `get_month` | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-15 |
| `backend/libs/usage/repositories/usage_monthly/database.py` | New | `DatabaseUsageMonthlyRepository`: `get_month` | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-16 |
| `backend/libs/usage/errors/invalid_period_exception.py` | New | `InvalidPeriodException` (field, reason, oldest day) | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-17 |
| `backend/libs/common/services/ist_day_service.py` | New. Shared with EPIC-PLT-03 and EPIC-API-02: one day rule; the first LLD to be built creates it | `IstDayService`: `today`, `day_of`, `first_day_of_month` | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-18 |
| `backend/config/usage.py` | New. `config/` has only .gitkeep | `UsageSettings`: `day_retention_months`, `export_per_minute`, `max_export_days` | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-19 |
| `backend/libs/usage/__init__.py` | Extend (exists, skeleton) | export `UsageQueryService`, `UsageExportService`, `UsagePeriodService`, ports (public door, B17) | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-20 |
| `backend/apps/admin_api/main.py` | Extend (exists, skeleton). `create_app` raises NotImplementedError today; the wiring is shared by all epics | `create_app`: include `usage_router` (one line) | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-21 |
| `backend/libs/usage/services/test_usage_period_service.py` | New | `TestUsagePeriodService` (clock at the IST day edge, retention edge, bad ranges) | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-22 |
| `backend/libs/usage/services/test_usage_query_service.py` | New | `TestUsageQueryService` (62 percent, empty, limit reached, allowance changed, gaps) | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-23 |
| `backend/apps/admin_api/schemas/usage/test_usage_query_schema.py` | New | `TestUsageQuerySchema` (formats, hostile strings, unknown names) | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-24 |
| `backend/libs/usage/ports/usage_fakes.py` | New. Location to confirm with `check_structure.py` (Open point D-5) | `FakeUsageDailyRepository`, `FakeUsageMonthlyRepository`, `FixedAllowanceReader`, `FixedWarning` (test stand-ins) | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-25 |
| `backend/tests/api/usage/test_tenant_usage_api.py` | New | `TestTenantUsageApi` (P: figures, days, month, range, empty, errors) | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-26 |
| `backend/tests/security/usage/test_usage_read_security.py` | New | `TestUsageReadSecurity` (S: tenant swap, no session, Viewer write, platform user, hostile strings, failure body) | US-TEN08-001 | C-TEN08-01 | ST-TEN08-001-BE-27 |

**Steps: `usage_router.read_usage` (thin, C-TEN08-01)**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Guards run before the handler: valid session, role allowed to read tenant usage, tenant taken from the session; a platform user, a missing or ended session is refused here and the refusal is audited (control A01). | `require_tenant_scope`, `SessionAuthenticationService.authenticate`, `RolePermissionPolicy.allows`, `TenantScopeService.tenant_for`, `AuditService.record` |
| 2 | The query is parsed and checked: `month`, `from`, `to`, `format`; any other name is dropped and logged, never used; hostile text is only text (control A03). | `parse_usage_query`, `UsageQuerySchema` |
| 3 | One service call with the tenant id and the period (JSON branch). | `UsageQueryService.read_usage` |
| 4 | The reply is shaped by the presenter: dates and counts only, standard shape `request_id`, `outcome`, `data`, `error`. | `TenantUsagePresenter.present` |
| 5 | Any failure goes to the platform handler: standard failure body, no stack, query or path (control A05). | Base exception and exception handler (EPIC-SEC-01) |

**Steps: `require_tenant_scope` [security]**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Authenticate the request; if the check itself fails, refuse (never allow). | `SessionAuthenticationService.authenticate` |
| 2 | Ask whether the role may read the tenant usage; platform roles (10001, 10002) get FORBIDDEN, Viewer and Administrator get through for GET. | `RolePermissionPolicy.allows` |
| 3 | Take the tenant from the session; a tenant id found in the path, query or body is ignored and the attempt is recorded. | `TenantScopeService.tenant_for`, `AuditService.record` |
| 4 | Return the tenant context to the router. | - |

**Steps: `UsageQueryService.read_usage` (max 30 lines per method; helpers split out)**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Resolve the period (default: the current IST month); refuse a bad period with the field name. | `UsagePeriodService.resolve`, `IstDayService.today` |
| 2 | Read the allowance of the tenant (a change by the platform administrator shows at the next call). | `AllowanceReaderPort.allowance_for` |
| 3 | Read the month row and the day rows of the tenant only (row-level security is the second lock). | `UsageMonthlyRepository.get_month`, `UsageDailyRepository.list_days` |
| 4 | {blue}Fill days with no check with zeros so the table has no gaps (Suggested; epic 9d to be decided).{/blue} | `UsageQueryService._fill_gaps` |
| 5 | Compute `share_percent` (whole percent, 62 for 186,400 of 300,000), `limit_reached` (true at or above the allowance, share shown as 100) and `empty` (no row at all). | `UsageQueryService.read_usage` |
| 6 | Ask the warning port; the stand-in answers none until EPIC-PLT-02 exists. | `AllowanceWarningPort.is_warning` |
| 7 | Return the view (dates and counts only). | - |

**Steps: `UsagePeriodService.resolve`**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | `month` and a range (`from`, `to`) are not sent together; a range needs both; `from` is not after `to`. | `UsageQuerySchema.check_range` |
| 2 | The month is real, not in the future and not older than the day-level data kept (3 months, Annex C.5). | `UsagePeriodService.oldest_day` |
| 3 | The span is not longer than the data kept; otherwise INVALID_REQUEST naming the field, with the oldest day available. | `InvalidPeriodException` |
| 4 | Default: the month of today by the one IST day rule. | `IstDayService.today` |

**Sequence: tenant reads the usage (C-TEN08-01)**

```mermaid
sequenceDiagram
  autonumber
  participant P as TenantUsagePage
  participant R as usage_router.read_usage
  participant G as require_tenant_scope
  participant Q as parse_usage_query
  participant S as UsageQueryService
  participant D as UsageDailyRepository
  participant M as UsageMonthlyRepository
  participant A as AllowanceReaderPort
  participant AU as AuditService
  P->>R: GET /admin/v1/usage?month=2026-12
  R->>G: guards (session, role, tenant from session)
  alt platform user, ended session or Viewer write
    G->>AU: record(refusal)
    G-->>P: 401 or 403 standard error, nothing returned
  end
  R->>Q: parse and check query
  alt period breaks a rule
    Q->>AU: record(refusal)
    Q-->>P: 400 INVALID_REQUEST names the field
  end
  R->>S: read_usage(tenant_id, period)
  S->>A: allowance_for(tenant_id)
  S->>M: get_month(tenant_id, month)
  S->>D: list_days(tenant_id, from, to)
  S-->>R: UsageView
  R-->>P: 200 standard reply (allowance, month, days, empty)
```


### 6.2 S2 Export the usage as CSV (back end) - CSV of a chosen period, no-store, audited, rate limited

The same path with `format=csv`. It reuses the guards and the query service of S1; it adds the file, the rate limit and the audit entry.

**Stories:** US-TEN08-002

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/usage/usage_router.py` | Extend (exists, skeleton). Same file as ST of S1; method added | `usage_router`: `_csv_reply` (branch of `read_usage` when `format=csv`); same file as S1 | US-TEN08-002 | C-TEN08-02 | ST-TEN08-002-BE-01 |
| `backend/apps/admin_api/dependencies/usage_export_limit_dependency.py` | New | `usage_export_limit_dependency`: `limit_usage_export` [security] | US-TEN08-002 | C-TEN08-02 | ST-TEN08-002-BE-02 |
| `backend/apps/admin_api/presenters/usage_csv_presenter.py` | New | `UsageCsvPresenter`: `render`, `headers`, `_safe_cell` [security] | US-TEN08-002 | C-TEN08-02 | ST-TEN08-002-BE-03 |
| `backend/libs/usage/services/usage_export_service.py` | New | `UsageExportService`: `export_rows`, `record_export` | US-TEN08-002 | C-TEN08-02 | ST-TEN08-002-BE-04 |
| `backend/libs/usage/services/test_usage_export_service.py` | New | `TestUsageExportService` (rows equal the page totals, audit written) | US-TEN08-002 | C-TEN08-02 | ST-TEN08-002-BE-05 |
| `backend/apps/admin_api/presenters/test_usage_csv_presenter.py` | New | `TestUsageCsvPresenter` (header row, no total row, no-store, safe cells) | US-TEN08-002 | C-TEN08-02 | ST-TEN08-002-BE-06 |
| `backend/tests/api/usage/test_usage_export_api.py` | New | `TestUsageExportApi` (P: file, attachment name, errors) | US-TEN08-002 | C-TEN08-02 | ST-TEN08-002-BE-07 |
| `backend/tests/security/usage/test_usage_export_security.py` | New | `TestUsageExportSecurity` (S: period rules, hostile text, rate limit, only dates and counts, audit, failure body) | US-TEN08-002 | C-TEN08-02 | ST-TEN08-002-BE-08 |

**Steps: `usage_router._csv_reply` (C-TEN08-02)**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Same guards as the JSON branch, then the rate limit of the export per user (429 with the wait time). | `require_tenant_scope`, `limit_usage_export`, `RateLimitService.hit` |
| 2 | `from`, `to` and `format=csv` are required; the same period rules as S1. | `UsageQuerySchema.check_range`, `UsagePeriodService.resolve` |
| 3 | Read the day rows for the period; no total row (the sum of the rows equals the page total). | `UsageExportService.export_rows` |
| 4 | Write the file: header `day,checks,photos`, one row per day; headers `Cache-Control: no-store` and `Content-Disposition: attachment`. | `UsageCsvPresenter.render`, `UsageCsvPresenter.headers` |
| 5 | Write the audit entry (who, period, when, result) for an allowed export; a refusal at the guard, the schema or the rate limit writes its own entry. | `UsageExportService.record_export`, `AuditService.record` |

**Sequence: Export CSV (C-TEN08-02)**

```mermaid
sequenceDiagram
  autonumber
  participant B as UsageExportButton
  participant R as usage_router._csv_reply
  participant L as limit_usage_export
  participant S as UsageExportService
  participant C as UsageCsvPresenter
  participant AU as AuditService
  B->>R: GET /admin/v1/usage?from=..&to=..&format=csv
  R->>L: rate limit per user
  alt above the rate
    L-->>B: 429 RATE_LIMITED + Retry-After
  end
  R->>S: export_rows(tenant_id, period)
  S-->>R: day rows
  R->>C: render(rows)
  C-->>R: bytes + no-store + attachment
  R->>AU: record_export(who, period, result)
  R-->>B: 200 text/csv
```


### 6.3 S3 Tenant Usage page: meter, daily table, empty state (front end) - TEN-15 main view and No usage yet

One page, `TenantUsagePage`, drawn from the HF page `HF-TEN-15-tenant-usage.html`. Data through a hook and a service only (F8).

**Stories:** US-TEN08-003, US-TEN08-004

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `frontend/src/app/(tenant)/monitoring/tenantusage/page.tsx` | New. `src/app` has only .gitkeep | `page.tsx`: thin, renders `TenantUsagePage` (F1) | US-TEN08-003 | C-TEN08-01 | ST-TEN08-003-FE-01 |
| `frontend/src/constants/addressMap.ts` | New. `constants/` has only .gitkeep; the file is created by the first screen epic, this epic adds one entry | `ROUTES.tenantUsage = '/monitoring/tenantusage'` (one entry; F18) | US-TEN08-003 | - | ST-TEN08-003-FE-02 |
| `frontend/src/features/usage/components/TenantUsagePage/` | New. Folder `components/` has only .gitkeep (delete it) | `TenantUsagePage`: loads the usage, chooses the state (loading, ready, empty, refused, error) | US-TEN08-003 | C-TEN08-01 | ST-TEN08-003-FE-03 |
| `frontend/src/features/usage/components/AllowanceMeter/` | New. Shared with EPIC-TEN-01 US-TEN01-016 (dashboard meter) | `AllowanceMeter`: bar, `checks_used`, share, allowance, full-meter words, optional `warning_80` line | US-TEN08-003 | C-TEN08-01 | ST-TEN08-003-FE-04 |
| `frontend/src/features/usage/components/DailyUsageTable/` | New | `DailyUsageTable`: Day, Checks (billable), Photos received; month total row | US-TEN08-004 | C-TEN08-01 | ST-TEN08-004-FE-01 |
| `frontend/src/features/usage/components/NoUsageYetState/` | New | `NoUsageYetState`: No usage yet text and the allowance (uses shared `EmptyState`) | US-TEN08-004 | C-TEN08-01 | ST-TEN08-004-FE-02 |
| `frontend/src/features/usage/components/UsagePeriodPicker/` | New | `UsagePeriodPicker`: month choice, optional range (Suggested, Appendix B point 2) | US-TEN08-004 | C-TEN08-01 | ST-TEN08-004-FE-03 |
| `frontend/src/features/usage/services/tenantUsage.service.ts` | New. Named apart from PLT-03's `usage.service.ts` (same feature, F17) | `getTenantUsage(params)` (calls the shared HTTP client) | US-TEN08-003 | C-TEN08-01 | ST-TEN08-003-FE-05 |
| `frontend/src/features/usage/hooks/useTenantUsage.ts` | New | `useTenantUsage(period)` (TanStack Query), keys in `usage.keys.ts` | US-TEN08-003 | C-TEN08-01 | ST-TEN08-003-FE-06 |
| `frontend/src/features/usage/hooks/usage.keys.ts` | New. Shared with EPIC-PLT-03 | `usageKeys` (query keys; shared with the platform report) | US-TEN08-003 | - | ST-TEN08-003-FE-07 |
| `frontend/src/features/usage/schemas/tenantUsageSchema.ts` | New | `tenantUsageReplySchema`, `usagePeriodSchema` (zod) | US-TEN08-003 | C-TEN08-01 | ST-TEN08-003-FE-08 |
| `frontend/src/features/usage/types/tenantUsage.types.ts` | New | `TenantUsage`, `UsageDay`, `UsagePeriod` | US-TEN08-003 | C-TEN08-01 | ST-TEN08-003-FE-09 |
| `frontend/src/features/usage/index.ts` | Extend (exists, skeleton) | export `TenantUsagePage`, `AllowanceMeter` (public door, F7) | US-TEN08-003 | - | ST-TEN08-003-FE-10 |
| `frontend/tests/e2e/tenant-usage/meter-and-table.spec.ts` | New | Playwright: meter 62 percent, days newest first, no usage yet, new allowance | US-TEN08-004 | C-TEN08-01 | ST-TEN08-004-FE-04 |
| `frontend/tests/ux/tenant-usage.ux.spec.ts` | New | Playwright and axe: one case per HF state (main, no usage yet); meter not by colour alone | US-TEN08-004 | C-TEN08-01 | ST-TEN08-004-FE-05 |

**Steps: `TenantUsagePage` states (stories US-TEN08-003, 004)**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Read the period from the picker (default: current month) and call the hook. | `useTenantUsage`, `tenantUsage.service.getTenantUsage` |
| 2 | Parse the reply with the zod schema; a reply of the wrong shape is shown as the plain error. | `tenantUsageReplySchema` |
| 3 | `empty` true: show `NoUsageYetState` with the allowance; no table. | `NoUsageYetState`, `EmptyState` (console) |
| 4 | Otherwise: `AllowanceMeter` with the figures and `DailyUsageTable` newest first with the month total. | `AllowanceMeter`, `DailyUsageTable` |
| 5 | `limit_reached`: the meter is full and says so in words, not by colour alone; no statement about further checks (Appendix B point 7). | `AllowanceMeter` |
| 6 | `warning_80` present: show the optional line (blue until ABC says where the warning is shown). | `AllowanceMeter` |

**Status: the usage page**

```mermaid
stateDiagram-v2
  [*] --> Loading
  Loading --> Ready: figures with days
  Loading --> NoUsageYet: empty is true
  Loading --> Refused: 403 (platform user or write refused)
  Loading --> SessionEnded: 401 (15-minute idle limit)
  Loading --> Failed: 400, 429, 503
  Ready --> Loading: month or range changed
  NoUsageYet --> Loading: month changed
  Refused --> [*]
  SessionEnded --> [*]: go to sign-in
  Failed --> Loading: try again
```

**HF screen, states and the component that draws each block** (`HF-TEN-15-tenant-usage.html`; pictures in `images/TEN-15-tenant-usage_main.png` and `_no-usage-yet.png`)

| HF block | State | Component | Story |
|---|---|---|---|
| Breadcrumb `Usage` | main | `Breadcrumbs` (console shell, section 6.0) | - |
| Page head: title Usage, text Checks against the monthly allowance | main, no usage yet | `PageHeader` (shared layout piece, 6.0) | US-TEN08-003 |
| Card Allowance this month: bar, 62%, 186,400 of 300,000 checks | main | `AllowanceMeter` in `ui/Card` | US-TEN08-003 |
| Card Checks per day: table Day, Checks (billable), Photos received; note on three photos | main | `DailyUsageTable` in `ui/Card`, `ui/Table` | US-TEN08-004 |
| Card No usage yet: text and allowance | no usage yet | `NoUsageYetState` using `EmptyState` | US-TEN08-004 |
| Month choice and month total (not on the HF page) | main | `UsagePeriodPicker` (Suggested, blue) | US-TEN08-004 |


### 6.4 S4 Export CSV button (front end) - Export CSV button and the wait after a limit

The button sits in the page head, as on the HF page. The period comes from the picker (default this month).

**Stories:** US-TEN08-005

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `frontend/src/features/usage/components/UsageExportButton/` | New | `UsageExportButton`: `onExport`, wait timer after 429, message for an invalid period | US-TEN08-005 | C-TEN08-02 | ST-TEN08-005-FE-01 |
| `frontend/src/features/usage/services/tenantUsage.service.ts` | New. Same file as the S3 service | `downloadUsageCsv(period)` (adds a method; same file as S3) | US-TEN08-005 | C-TEN08-02 | ST-TEN08-005-FE-02 |
| `frontend/src/features/usage/hooks/useUsageExport.ts` | New | `useUsageExport` (mutation; button off while it runs; `retryAfter` from the error) | US-TEN08-005 | C-TEN08-02 | ST-TEN08-005-FE-03 |
| `frontend/tests/e2e/tenant-usage/export.spec.ts` | New | Playwright: file downloads, totals equal the page, invalid period message, limit message with the wait | US-TEN08-005 | C-TEN08-02 | ST-TEN08-005-FE-04 |

**Steps: `UsageExportButton.onExport`**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Press: the button goes off at once (one call only). | `useUsageExport` |
| 2 | Call the export with `from`, `to`, `format=csv`; save the file the server sent; the page keeps no copy. | `tenantUsage.service.downloadUsageCsv` |
| 3 | 400: show the message naming the field; download nothing. | `RequestErrorNotice` (console) |
| 4 | 429: show the standard message with the wait time; the button stays off until the wait ends. | `useUsageExport` |


### 6.5 S5 Read-only view, refusals and end of session (front end) - Viewer notice, platform user message, session end, plain errors

No new data call. It decides what the page shows for a Viewer, a refused call and an ended session.

**Stories:** US-TEN08-006

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `frontend/src/components/console/ReadOnlyNotice/` | New. Shared console piece; EPIC-TEN-01 names the same block `ViewerNote`: Suggested one component (Open point D-4) | `ReadOnlyNotice`: the Viewer sentence (T-D9) | US-TEN08-006 | C-TEN08-01 | ST-TEN08-006-FE-01 |
| `frontend/src/components/console/RequestErrorNotice/` | New. Shared console piece | `RequestErrorNotice`: plain message and request id only | US-TEN08-006 | C-TEN08-01 | ST-TEN08-006-FE-02 |
| `frontend/src/features/usage/components/TenantUsagePage/` | New. Same folder as S3 | `TenantUsagePage`: `renderRefusal`, `renderViewerNotice`, 401 handling (same folder as S3) | US-TEN08-006 | C-TEN08-01, C-TEN08-02 | ST-TEN08-006-FE-03 |
| `frontend/tests/e2e/tenant-usage/viewer-and-refusals.spec.ts` | New | Playwright: Viewer notice and no change control, platform user message, session end, plain error | US-TEN08-006 | C-TEN08-01, C-TEN08-02 | ST-TEN08-006-FE-04 |

**Steps: `TenantUsagePage` refusal handling**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Role from the session store: Viewer sees `ReadOnlyNotice` and no control that changes data (there is none on this page). | `ReadOnlyNotice` |
| 2 | 403 from a platform user: plain message that the platform usage report is the place for all tenants; no tenant figure. | `RequestErrorNotice` |
| 3 | 401 or the 15-minute idle limit: go to sign-in; no figure stays on screen. | api client 401 handler (EPIC-LGN-01 `SessionExpiredNotice`) |
| 4 | Any other failure: only the plain message and `X-Request-Id`; never stack, query or path. | `RequestErrorNotice` |


### 6.6 S6 Equality with the platform report and the epic test pack (integration) - Same counts as the platform usage report; isolation, role and build checks

Test work only. No production class is added; the tests prove what the slices S1 to S5 build.

**Stories:** US-TEN08-007, US-TEN08-008

| File (repo path) | State today | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/tests/api/usage/test_usage_equals_platform_report_api.py` | New | `TestUsageEqualsPlatformReport` (P, S: same day rows, midnight IST edge, three-photo check, role split) | US-TEN08-007 | C-TEN08-01 | ST-TEN08-007-IN-01 |
| `frontend/tests/e2e/tenant-usage/equals-platform-report.spec.ts` | New | Playwright: tenant page equals platform report for the same period | US-TEN08-007 | C-TEN08-01 | ST-TEN08-007-IN-02 |
| `backend/tests/security/usage/test_tenant_usage_security.py` | New | `TestTenantIsolation`, `TestViewerWrites`, `TestUsageDependencyAudit` (two tenants, every write method, audit result) | US-TEN08-008 | C-TEN08-01, C-TEN08-02 | ST-TEN08-008-IN-01 |

**Steps: Epic test pack (US-TEN08-008)**

| # | Step | Depends on (Class.method) |
|---|---|---|
| 1 | Create two tenants with an Administrator and a Viewer each (shared test helpers of EPIC-SEC-01). | Test data helpers (EPIC-SEC-01), `backend/tests/data/seed_test_data.py` (exists) |
| 2 | Try each usage call with the other tenant's parameters; expect the standard error and an audit entry. | `TestTenantIsolation` |
| 3 | Try POST, PUT, PATCH, DELETE as Viewer; both calls as platform users and with no session. | `TestViewerWrites` |
| 4 | Run the dependency audit; critical and high findings with a fix stop the build. | `TestUsageDependencyAudit`, Pipeline gates (EPIC-SEC-01) |


## 7. Contract ownership

| Contract | Method and path | Owner (story or epic) | Used by (stories) | Note |
|---|---|---|---|---|
| C-TEN08-01 | GET `/admin/v1/usage` | US-TEN08-001 | US-TEN08-003, US-TEN08-004, US-TEN08-006 | Path from Annex D.4; parameters `month`, `from`, `to` and the field `warning_80` are Suggested (Appendix B points 3, 4). The platform scope of the same path is C-PLT03-01 (EPIC-PLT-03). |
| C-TEN08-02 | GET `/admin/v1/usage?format=csv` | US-TEN08-002 | US-TEN08-005, US-TEN08-006 | Path and `format=csv` Suggested (Appendix B point 3). Served by the same route function as C-TEN08-01, branch `_csv_reply`. |

Every contract has one owner. No contract of this epic is reference-only. Contracts of other epics used here: none (the front end calls only its own two). C-TEN01-06 of EPIC-TEN-01 is reference-only and points to C-TEN08-01.


### 7a. OWASP control table

Secure coding baseline rows for this epic. Codes A01 to A10 are an internal tag, not a claim of compliance. Platform controls are reused by name (EPIC-SEC-01), never rebuilt. {blue}CR-baseline{/blue} applies to all rows (Appendix B point 9).

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | A user of tenant A cannot reach tenant B: the tenant comes from the session, request identifiers are ignored and recorded | US-TEN08-001, C-TEN08-01 | tenant_usage_scope_dependency.require_tenant_scope | ST-TEN08-001-BE-02 | AC-SEC-TEN-15-01 | Reuse TenantScopeService (EPIC-SEC-01) |
| A01 | No valid session or after the 15-minute idle limit: refused, nothing returned | US-TEN08-001, 006 | tenant_usage_scope_dependency.require_tenant_scope | ST-TEN08-001-BE-02 | AC-SEC-TEN-15-02 | Reuse SessionAuthenticationService (EPIC-SEC-01) |
| A01 | A Viewer may read and export; every write method is refused by the server and recorded | US-TEN08-001, 008 | usage_router.refuse_write | ST-TEN08-001-BE-01 | AC-SEC-TEN-15-03 | Reuse RolePermissionPolicy (EPIC-SEC-01) |
| A01 | Platform Super Admin and Platform Support are refused on the tenant usage handler; they use the platform report | US-TEN08-001, 007 | tenant_usage_scope_dependency.require_tenant_scope | ST-TEN08-001-BE-02 | AC-SEC-TEN-15-04 | Reuse RolePermissionPolicy (EPIC-SEC-01) |
| A02 | Reply and CSV hold only dates and counts; CSV carries no-store | US-TEN08-002, C-TEN08-02 | UsageCsvPresenter.render | ST-TEN08-002-BE-03 | AC-SEC-TEN-15-08 | New (epic-specific CSV presenter; header rule is Reuse of no-store middleware, EPIC-SEC-01) |
| A03 | Period is checked for type, real date, order and span; the error names the field | US-TEN08-001, 002, 005 | UsageQuerySchema.check_range | ST-TEN08-001-BE-04 | AC-SEC-TEN-15-05 | Reuse request-schema rule (EPIC-SEC-01); New schema for this route |
| A03 | Hostile text in the period is plain text and refused as invalid; queries are parameterised | US-TEN08-001, 002 | DatabaseUsageDailyRepository.list_days | ST-TEN08-001-BE-14 | AC-SEC-TEN-15-06 | Reuse repositories rule (EPIC-SEC-01) |
| A04 | Repeated exports above the rate are limited with the wait time | US-TEN08-002, 005 | limit_usage_export.limit_usage_export | ST-TEN08-002-BE-02 | AC-SEC-TEN-15-07 | Reuse RateLimitService (EPIC-SEC-01) |
| A05 | Any failure answers with the standard failure body, no stack, query or path | US-TEN08-001, 002, 006 | usage_router.read_usage | ST-TEN08-001-BE-01 | AC-SEC-TEN-15-10 | Reuse Base exception and exception handler (EPIC-SEC-01) |
| A06 | Dependency audit stops the build on a critical or high finding with a fix; no new library in this epic | US-TEN08-003, 008 | TestUsageDependencyAudit.test_audit_blocks_critical | ST-TEN08-008-IN-01 | AC-SEC-TEN-15-11 | Reuse Pipeline gates (EPIC-SEC-01) |
| A07 | N/A | - | N/A | - | - | Sign-in, second factor and session are the shared platform controls (EPIC-LGN-01, EPIC-SEC-01); this epic has no sign-in |
| A08 | N/A | - | N/A | - | - | Read-only route: no upload, no update, no object accepted from the caller; the CSV is only produced |
| A09 | An export, a refused request and a cross-tenant attempt are audited (who, period, when, result) | US-TEN08-002, C-TEN08-02 | UsageExportService.record_export | ST-TEN08-002-BE-04 | AC-SEC-TEN-15-09 | Reuse AuditService (EPIC-SEC-01) |
| A10 | N/A | - | N/A | - | - | No outside call in this epic (no address is fetched on a user's behalf) |


## 8. Integration and Dependencies


### 8.1 What this epic needs from others

| Needs | From | Status | Where used | How reached | Stand-in until it exists |
|---|---|---|---|---|---|
| Usage figures written per check | EPIC-API-02 (metering), EPIC-PLT-03 (`UsageCounterService`, tables) | INTERNAL-CONFIRMED | S1, S2 | `UsageDailyRepository`, `UsageMonthlyRepository` contracts | `FakeUsageDailyRepository`, `FakeUsageMonthlyRepository` |
| Allowance of the tenant | EPIC-PLT-02 (`tenant_limits`) | INTERNAL-CONFIRMED | S1 | `AllowanceReaderPort` | `FixedAllowanceReader` (300,000) |
| 80 percent warning flag | EPIC-PLT-02 (`allowance_warning_task`) | INTERNAL-TBD-Future | S1, S3 | `AllowanceWarningPort.is_warning`; the reply field `warning_80` | `NullAllowanceWarningService` (no warning; the page shows no line) |
| Same counts as the platform report | EPIC-PLT-03 | INTERNAL-CONFIRMED | S6 | Shared `UsageDailyRepository` query shape and `IstDayService` | Test double of the platform report in `test_usage_equals_platform_report_api.py` |
| Guards, tenant scope, audit, rate limit, standard error, no-store header | EPIC-SEC-01 | INTERNAL-CONFIRMED | S1, S2, S5 | Platform classes below | Test fakes of the guards (`FakePrincipal`) until the platform LLD is built |
| Sign-in, session end, sign-in screen | EPIC-LGN-01 | INTERNAL-CONFIRMED | S5 | 401 handling of the HTTP client | A test that returns 401 |
| Viewer role | EPIC-TEN-09 | INTERNAL-CONFIRMED | S5 | Role in the session | Test principal with role 20002 |
| Console shell, ui kit | Shell work (Open point D-3) | INTERNAL-CONFIRMED | S3 to S5 | Components of 6.0 | Bare elements with the ported class names |

Assumed platform interfaces (names from EPIC-SEC-01 section 9c; methods assumed):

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


### 8.2 Ports and stand-ins (TBD-Future and customer inputs)

| Port (named interface) | Methods | Needed from | Stand-in | Resolution trigger |
|---|---|---|---|---|
| `AllowanceWarningPort` | `is_warning(used, allowance) -> bool or None` | EPIC-PLT-02 (FR-003.4) | `NullAllowanceWarningService` | ABC says where the 80 percent warning is shown (Appendix B point 4) |
| `AllowanceReaderPort` | `allowance_for(tenant_id) -> int` | EPIC-PLT-02 | `FixedAllowanceReader` | EPIC-PLT-02 builds `tenant_limits` reads |
| `UsageDailyRepository`, `UsageMonthlyRepository` (read) | `list_days`, `get_month` | EPIC-PLT-03, EPIC-API-02 | Fakes in `usage_fakes.py` | Tables and counter built |

**TBD and open-point references of the stories, each with its resolution here:**

| TBD or point (as in the stories) | Stories | Resolution in this LLD |
|---|---|---|
| TBD-Future EPIC-PLT-02: where the 80 percent warning is shown (Appendix B point 4) | US-TEN08-001 | Port `AllowanceWarningPort`, stand-in `NullAllowanceWarningService`; field `warning_80` omitted until the trigger. |
| Appendix B points 1, 7, 8: meaning of one check, behaviour at 100 percent, retention of day-level usage | US-TEN08-001 | Point 1: the page shows the counts as stored; point 7: no statement about further checks, `limit_reached` only; point 8: window from `UsageSettings.day_retention_months`. |
| Appendix B point 3: `format=csv` not in Annex D.4 (path suggested) | US-TEN08-002 | Path suggested and built as written; changed with Annex D.4. |
| Appendix B point 8: retention of day-level usage | US-TEN08-002 | Same setting as above; a longer period is refused with the oldest day available. |
| TBD-Future EPIC-PLT-02: the place of the 80 percent warning (Appendix B point 4) | US-TEN08-003 | Port `AllowanceWarningPort`, stand-in `NullAllowanceWarningService`; field `warning_80` omitted until the trigger. |
| Appendix B point 2: period control, month history and chart are not on the HF page | US-TEN08-004 | Month picker and range built as Suggested (blue) in `UsagePeriodPicker`; chart left out. |
| Appendix B points 2 and 3: no period control on the HF page; `format=csv` not in Annex D.4 | US-TEN08-005 | Period default is this month; export path as above. |
| Appendix B point 6: Viewer role missing from the HLD role table; platform roles on this screen not stated | US-TEN08-006 | Viewer reads and exports; platform roles refused (suggested); Viewer added to the HLD by the architect. |
| Appendix B point 5: one day rule (IST) and the same columns in both reports; EPIC-PLT-03 story set owns the platform call | US-TEN08-007 | `IstDayService` is the one day rule; same columns as the platform report. |


### 8.3 What other epics need from this epic

| Epic | Needs | Provided by |
|---|---|---|
| EPIC-TEN-01 Tenant dashboard | The allowance figure of the month (C-TEN01-06 points to C-TEN08-01) and the `AllowanceMeter` component | C-TEN08-01 (S1), `AllowanceMeter` (S3) |
| EPIC-PLT-03 Platform usage | One day rule and the same query shape | `IstDayService`, `UsageDailyRepository.list_days` |
| EPIC-TEN-09 Tenant users and roles | A page that applies the Viewer rule | `ReadOnlyNotice` use (S5) |


### 8.4 Risks

| Risk | Effect | Handling |
|---|---|---|
| Same path for two scopes (tenant here, all tenants in EPIC-PLT-03) | A refusal rule and a dispatch rule can disagree | Open point D-1; the tenant dependency refuses a platform session in every case |
| Meaning of one check not settled (Appendix B point 1) | Counts differ from the invoice | Both checks and photos are shown |
| Day boundary differs between reports | Figures disagree | One `IstDayService`, clock test at midnight IST |
| Platform LLD names differ from the assumed ones | Small renames | Names are blue and confirmed when EPIC-SEC-01 LLD lands |


## 9. Build order

By dependency, not by story number. Sprint allocation comes at sprint planning.

| Step | What | Needs | Stories | Stand-in used |
|---|---|---|---|---|
| 1 | `IstDayService`, `UsageSettings`, `InvalidPeriodException`, ports, repository read contracts and fakes | Nothing | US-TEN08-001 | - |
| 2 | `UsagePeriodService`, `UsageQueryService` (unit tests first) | Step 1 | US-TEN08-001 | Fakes for repositories, allowance, warning |
| 3 | `UsageQuerySchema`, `parse_usage_query`, `require_tenant_scope`, `TenantUsagePresenter`, `read_usage`, `refuse_write` | Step 2, platform guards | US-TEN08-001 | Test principals |
| 4 | `UsageExportService`, `UsageCsvPresenter`, `limit_usage_export`, `_csv_reply` | Step 3 | US-TEN08-002 | - |
| 5 | Front end foundation of this epic: route, address entry, service, schema, types, hook | Step 3 (contract), shell (6.0) | US-TEN08-003 | Mock server from the contract examples |
| 6 | `AllowanceMeter`, `DailyUsageTable`, `NoUsageYetState`, `UsagePeriodPicker` | Step 5 | US-TEN08-003, 004 | - |
| 7 | `UsageExportButton`, `useUsageExport` | Steps 4, 6 | US-TEN08-005 | - |
| 8 | `ReadOnlyNotice`, `RequestErrorNotice`, refusal handling | Step 6 | US-TEN08-006 | - |
| 9 | Equality test with the platform report; epic test pack; dependency audit | EPIC-PLT-03 report, all slices | US-TEN08-007, 008 | Platform report double |


## 10. Test plan summary

Test letters follow the stories' test plans: **J** unit (pytest for the back end, Vitest for the front end; the letter J is kept from the skill, where it stood for Jest), **P** API (pytest), **E** end to end (Playwright), **C** contract (pytest and Playwright), **S** security (pytest API or Playwright, one per `AC-SEC` criterion), **UX** one case per screen and state (Playwright, `tests/ux`, added by this LLD from the HF states).

Counts are taken from the test plans of the stories (`STORIES-TEN-08-tenant-usage.html`): **71 cases** (J 19, P 10, E 11, C 7, S 24). Tools: pytest (back end), Vitest and Playwright (front end). Result folders as in the stories: `docs/releases/R<n>/sprints/S<nn>/test-results/<tool>/`.

| Story | Type | J | P | E | C | S | All |
|---|---|---|---|---|---|---|---|
| US-TEN08-001 | BE | 7 | 7 | 0 | 1 | 7 | 22 |
| US-TEN08-002 | BE | 2 | 2 | 0 | 1 | 6 | 11 |
| US-TEN08-003 | FE | 3 | 0 | 3 | 1 | 1 | 8 |
| US-TEN08-004 | FE | 4 | 0 | 4 | 1 | 0 | 9 |
| US-TEN08-005 | FE | 2 | 0 | 2 | 1 | 2 | 7 |
| US-TEN08-006 | FE | 1 | 0 | 1 | 2 | 4 | 8 |
| US-TEN08-007 | INT | 0 | 1 | 1 | 0 | 1 | 3 |
| US-TEN08-008 | INT | 0 | 0 | 0 | 0 | 3 | 3 |
| Total |  | 19 | 10 | 11 | 7 | 24 | 71 |

**Security (S).** One case per `AC-SEC-TEN-15` criterion of every story that carries it (24 S cases in the stories), grouped by the code of 7a. The dedicated OWASP, negative-case and performance suites (letters O, N, F) are listed here by name once their skills exist.

**UX per screen and state** (added by this LLD from the HF states; Playwright with axe, `frontend/tests/ux/tenant-usage.ux.spec.ts`):

| Case | Screen and state | Check |
|---|---|---|
| UX-TEN15-01 | TEN-15 main | Blocks of the HF page present: page head, Export CSV, meter card, table card; meter reads 62 percent in words; table columns and number alignment |
| UX-TEN15-02 | TEN-15 no usage yet | No usage yet text, allowance sentence, no table, no Export CSV |

**Journeys.** WF: W10 Review logs and usage, step 4 (check usage against the monthly allowance); the journey is run with the audit log (EPIC-TEN-07); this epic provides step 4, and its case is counted where the journey is owned. IT: `IT-TEN08-01` tenant page equals platform report (US-TEN08-007: 1 E, 1 P, 1 S).


## 11. Open points with a suggested answer

Appendix B points of the epic (1 to 10) and design questions met while writing this LLD (D-1 to D-5). {blue}Blue = Suggested, to confirm.{/blue}

| # | Open point | Suggested answer | Owner |
|---|---|---|---|
| AB-1 | What counts as one billable check; checks or photos against 300,000 (OI-001, Q-001, Q-014) | {blue}Keep the rule: every processed check once, three photos one check; show photos received.{/blue} | ABC |
| AB-2 | No period control, no month history on the HF page (FR-010.1, .3) | {blue}Build the month picker and range as in S3; month total row; no chart in Phase 1.{/blue} | Product owner |
| AB-3 | Annex D.4 gives usage no `format=csv`; size and period limits not stated | {blue}Add `format=csv`; limit to the data kept; add `month`, `from`, `to` to Annex D.4.{/blue} | Deepmindz architect |
| AB-4 | Where the 80 percent warning is shown | {blue}On the meter and on the dashboard; field `warning_80` on the reply.{/blue} | ABC |
| AB-5 | Day boundary (UTC stored, IST shown) and outcome split on the platform report | {blue}One IST day rule in both reports; same columns; decide whether outcomes also show here.{/blue} | Product owner |
| AB-6 | Viewer role not in the HLD role table; platform roles on this screen | {blue}Add the Viewer to the HLD; platform roles use the platform report only.{/blue} | ABC / product owner |
| AB-7 | What happens at 100 percent of the allowance | {blue}State: refuse, allow with a warning, or bill beyond. The page says only that the meter is full.{/blue} | ABC |
| AB-8 | Day-level usage 3 months (Annex C.5) against 24 months monthly (HLD 19.8) | {blue}Keep `usage_daily` 24 months, or state daily 3 and monthly 24. The window is a setting.{/blue} | ABC / architect |
| AB-9 | Secure coding baseline treated as change request (Q-018) | {blue}Keep the criteria; list as CR-baseline on a later invoice.{/blue} | Project owner |
| AB-10 | TLS 1.3 (FR-044.2) against TLS 1.2 or higher (HLD 11, Annex G) | {blue}Align the wording.{/blue} | Deepmindz |
| D-1 | Two scopes on one path: AC-SEC-TEN-15-04 refuses a platform user on the tenant route; EPIC-PLT-03 serves platform users on the same path (`contract-overlaps.md`) | {blue}Keep one path. A small dispatch by role sends platform sessions to the PLT-03 handler and tenant sessions to this one; this epic's `require_tenant_scope` refuses a platform session whenever it is reached. Settle the dispatch file when the PLT-03 LLD lands.{/blue} | Deepmindz architect |
| D-2 | `libs/usage` imports `libs/tenants` (same layer in `structure.config.json`) | {blue}Allowed one way only; if `check_structure.py` refuses, wire `TenantLimitsAllowanceService` in an `admin_api` dependency instead.{/blue} | Deepmindz architect |
| D-3 | Who builds the console shell, ui kit and ported stylesheet (none exists in the repo) | {blue}One shell sub-task before the first screen epic; this epic only uses it.{/blue} | Deepmindz |
| D-4 | `ReadOnlyNotice` here, `ViewerNote` in EPIC-TEN-01: the same block | {blue}One component `ReadOnlyNotice` in `components/console`, built by whichever epic is built first.{/blue} | Deepmindz |
| D-5 | Place of test fakes (`usage_fakes.py` under `libs/usage/ports/`) and of the day helper (`libs/common/services/`) | {blue}Confirm with `check_structure.py`; move the fakes under `tests/` if needed.{/blue} | Deepmindz |


## 12. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First LLD (pass 1) for EPIC-TEN-08: 6 slices, 7a OWASP control table, ports and stand-ins, build order, test plan, open points. | Deepmindz |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.
