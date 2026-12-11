# LLD EPIC-PLT-03 Platform overview and usage

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026


## 1. Purpose, scope and status

This LLD turns EPIC-PLT-03 into files, classes, methods and reserved sub-task ids. It covers the usage counter, the roll-up job, the platform usage report with CSV export, the platform overview figures and the two console screens PLT-02 and PLT-07 (IA 01, Platform Super Admin). Invoicing is outside the product.

| Item | Count or value |
|---|---|
| Stories | 14 (BE 5, FE 6, INT 3) |
| Contracts | 3 owned here (C-PLT03-01 to C-PLT03-03); none reference-only |
| Screens and states | 2 screens, 4 HF states (PLT-02 main and no tenants yet; PLT-07 main and no data for period) |
| Slices | 9 (6.0 foundation, then 6.1 to 6.8) |
| Reserved sub-tasks | 74 (one per file row) |
| Sources | Epic v0.1, stories v0.1, HLD v0.9 with annexes C, D and G, security baseline v0.1, project structure v0.2 |
| Status | Draft for review. Blue text is Suggested - to confirm. |

The letter J in the test plan means a back-end unit test (written with pytest). Other letters: P API, E end-to-end, C contract, S security, V front-end unit (Vitest), UX one case per screen state.


## 2. Approach in plain words

- Reuse first. Every guard, validator, audit writer, rate limiter and error body comes from EPIC-SEC-01; this epic names them and builds none of them again.
- Thin routers: guard, schema, one service call. Rules live in `libs/usage`. Only repositories touch the database (B5).
- One owner per contract. All three contracts are owned here. The route `GET /admin/v1/usage` has two scopes by role; this epic owns the platform scope and EPIC-TEN-08 owns the tenant scope (C-TEN08-01).
- The count is written inside the transaction of the check, so a check and its count cannot disagree (NFR-PLT3-02).
- {blue}Counter and roll-up (design choice): the counter adds one to the daily and monthly rows in the check transaction. The roll-up job never adds again. It locks the month row, sets the monthly figure to the sum of the daily rows and records the time up to which figures are complete. This avoids double counting and makes a rebuild safe (open point 1).{/blue}
- Assume, never block. Work of other epics (device API outcome names, tenant data, invoicing) is reached through a named port with a stand-in (section 8).
- Short classes: a service stops at 250 lines and a method at 30 lines; the steps tables show where a method is split.


## 3. Reuse and change register

| Item | Platform or domain | Action | Where | Note |
|---|---|---|---|---|
| Session and role guard of admin_api (platform roles only) | Platform (EPIC-SEC-01) | Reuse | apps/admin_api/dependencies/ (SEC-01 builds it) | Named PlatformRoleDependency in 9c; wired in usage_dependency.py |
| RolePermissionPolicy, SessionAuthenticationService, TenantScopeService | Platform (EPIC-SEC-01) | Reuse | libs/access | Called by the guard |
| AuditService, standard failure body, shared validation, RateLimitService | Platform (EPIC-SEC-01) | Reuse | libs/audit, libs/common, libs/cache | No change |
| ClockService (IST day helper) | Platform (libs/common) | New (named, absent) | libs/common/services | Add to platform; first use here |
| CsvSafeTextService | Platform (libs/common) | New, add to platform | libs/common/services | Why New: SEC-01 lists no CSV helper (AC-SEC-PLT-07-03 is not in the baseline catalogue). EPIC-TEN-01 reuses it |
| usage_router.py | Domain admin_api | Extend (skeleton stub) | routers/usage | Add the GET handler |
| overview_router.py | Domain admin_api | New | routers/usage | See open point 7 |
| create_app, scheduler main | Foundation | Extend (stubs) | apps/admin_api/main.py, apps/scheduler/main.py | Include and register only |
| libs/usage (models, repositories, services, policies, ports, errors, enums) | Domain | New (only __init__.py exists) | libs/usage | Public door extended |
| TenantDirectoryPort, AllowanceRulePort and their adapter | Domain (epic-specific) | New | libs/usage/ports, admin_api/dependencies | Tenant status and the 80% rule stay in EPIC-PLT-01 and EPIC-PLT-02 |
| UsageRollupTask | Domain scheduler | New | apps/scheduler/tasks | Folder has .gitkeep only |
| features/tenants (overview) and features/usage (report) | Domain front end | New components in existing feature folders | frontend/src/features | Both folders have index.ts and empty sub-folders |
| PlatformShell, SideMenu, TopBar | Platform front end | Reuse | components/layout | Not built here |
| EmptyState, Pill, MeterBar | Platform front end | New if absent (folders empty) | components/console, components/ui | Shared with other epics (F5) |
| Annex C tables usage_daily, usage_monthly | Data | Extend (outcome and photo columns) | migrations | Appendix B item 8 |


## 4. Architecture


### 4.1 Back end

```mermaid
flowchart LR
  DEV[libs/pipeline of recognition_api] -->|UsageRecorderPort| CNT[UsageCounterService]
  CNT --> RD[(usage_daily)]
  CNT --> RM[(usage_monthly)]
  JOB[scheduler UsageRollupTask] --> ROL[UsageRollupService]
  ROL --> RD
  ROL --> RM
  ROL --> RS[(usage_rollup_state)]
  UI[Console] --> RT1[usage_router.get_usage]
  UI --> RT2[overview_router.get_overview]
  RT1 --> G[Platform guard EPIC-SEC-01]
  RT2 --> G
  RT1 --> REP[UsageReportService and UsageExportService]
  RT2 --> OV[PlatformOverviewService]
  REP --> RM
  OV --> RM
  REP -->|TenantDirectoryPort| ADP[TenantDirectoryAdapter]
  OV -->|TenantDirectoryPort and AllowanceRulePort| ADP
  ADP --> TEN[libs/tenants EPIC-PLT-01 and 02]
  REP --> AUD[AuditService EPIC-SEC-01]
```


### 4.2 Status of the roll-up job

```mermaid
stateDiagram-v2
  [*] --> Idle
  Idle --> Running: every minute
  Running --> Done: months reconciled, complete_up_to written
  Running --> Failed: error, transaction undone
  Failed --> Idle: next run starts at last good time
  Done --> Idle
  Idle --> Rebuilding: rebuild command
  Rebuilding --> Done: one transaction commits
  Rebuilding --> Failed: rollback
```


### 4.3 Front end folders

```mermaid
flowchart TB
  A1["app/platform/overview/page.tsx"] --> F1[features/tenants PlatformOverviewPage]
  A2["app/platform/usage/platformusage/page.tsx"] --> F2[features/usage PlatformUsageRoute]
  F2 --> F3[PlatformUsagePage]
  F1 --> H1[usePlatformOverview] --> S1[overview.service.ts]
  F3 --> H2[usePlatformUsage and useUsageExport] --> S2[usage.service.ts]
  S1 --> API[lib/api-client.ts]
  S2 --> API
  F1 --> SH[console EmptyState, ui MeterBar and Pill]
  F3 --> SH
```


## 5. Data

Tables are described in HLD Annex C (usage_daily, usage_monthly, tenants, admin_audit_log). The schema is not repeated. Columns the stories add are suggested (matched, not_matched, refused, spoof, photos_received) and so is the one-row usage_rollup_state table.

| Story | Table or record | Read / write | Columns or note |
|---|---|---|---|
| US-PLT03-001 | usage_daily | write | tenant, day, checks, matched, not_matched, refused, spoof, photos_received |
| US-PLT03-001 | usage_monthly | write | tenant, month, same columns (Annex C; outcome columns suggested, Appendix B item 8) |
| US-PLT03-002 | usage_daily | read |  |
| US-PLT03-002 | usage_monthly | read and write | monthly totals and 'complete up to' time |
| US-PLT03-003 | usage_daily | read |  |
| US-PLT03-003 | usage_monthly | read |  |
| US-PLT03-003 | tenants | read | name, code, status |
| US-PLT03-004 | usage_daily | read |  |
| US-PLT03-004 | usage_monthly | read |  |
| US-PLT03-004 | admin_audit_log | write | export entry |
| US-PLT03-005 | tenants | read | status, name, code, monthly allowance |
| US-PLT03-005 | usage_monthly | read |  |
| US-PLT03-012 | usage_daily | read |  |
| US-PLT03-012 | usage_monthly | read |  |
| US-PLT03-012 | check log | read in the test |  |
| US-PLT03-013 | usage_monthly | read |  |
| US-PLT03-014 | admin_audit_log | read in the test |  |


## 6. Slices


### 6.0 Foundation (shared, thin)

Built once. The slices below add only what is specific to their stories.

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-PLT03-001-BE-01 | `backend/libs/common/services/clock_service.py` | New (named in structure doc 4.4; not in the skeleton) | ClockService.ist_day, ClockService.ist_month, ClockService.month_bounds | US-PLT03-001 | - | The shared day helper (IST day and month from a UTC time). First user is this epic. |
| ST-PLT03-004-BE-01 | `backend/libs/common/services/csv_safe_text_service.py` | New (add to platform) | CsvSafeTextService.safe_cell, CsvSafeTextService.write_row | US-PLT03-004 | C-PLT03-02 | Also reused by EPIC-TEN-01 and other CSV exports. Open point 3. |
| ST-PLT03-003-BE-01 | `backend/config/limits.py` | New | UsageLimitsSettings (max_period_months, export_per_minute, overview_refresh_seconds) | US-PLT03-003 | C-PLT03-01 | B12: settings only through config/. Values are suggested. |
| ST-PLT03-005-BE-01 | `backend/libs/usage/ports/tenant_directory_port.py` | New | TenantDirectoryPort.count_by_status, TenantDirectoryPort.list_tenants, TenantDirectoryPort.allowances | US-PLT03-005 | C-PLT03-03 | Port for EPIC-PLT-01 and EPIC-PLT-02 data (usage must not import tenants, rule B3). |
| ST-PLT03-005-BE-02 | `backend/libs/usage/ports/allowance_rule_port.py` | New | AllowanceRulePort.is_near_allowance | US-PLT03-005 | C-PLT03-03 | Port for the 80% rule owned by EPIC-PLT-02. |
| ST-PLT03-003-BE-02 | `backend/libs/usage/errors/invalid_period_exception.py` | New | InvalidPeriodException | US-PLT03-003 | C-PLT03-01 | 400 VALIDATION_FAILED naming from or to. |
| ST-PLT03-003-BE-03 | `backend/libs/usage/errors/period_too_long_exception.py` | New | PeriodTooLongException | US-PLT03-003 | C-PLT03-01 | 400 VALIDATION_FAILED; period over 24 months. |
| ST-PLT03-003-BE-04 | `backend/libs/usage/errors/unknown_tenant_filter_exception.py` | New | UnknownTenantFilterException | US-PLT03-003 | C-PLT03-01 | 400 VALIDATION_FAILED naming tenant. |
| ST-PLT03-001-BE-02 | `backend/libs/usage/__init__.py` | Extend (exists, empty) | __all__ (public door) | US-PLT03-001 | - | B17: exports UsageCounterService, UsageReportService, UsageExportService, PlatformOverviewService, ports, enums. |
| ST-PLT03-006-FE-01 | `frontend/tokens/ and frontend/src/styles/ (port of hf-tokens.css, hf-ui.css)` | New (shared by IA 01; ported once) | design tokens, base styles | US-PLT03-006 | - | Source: docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/assets. Tailwind tokens, no .module.css (F11). |
| ST-PLT03-006-FE-02 | `frontend/src/components/layout/PlatformShell/PlatformShell.tsx` | Reuse (shell of EPIC-LGN-01 or EPIC-PLT-01) | PlatformShell, SideMenu, TopBar | US-PLT03-006 | - | The HF frame (side menu, top bar, breadcrumb). Not drawn here. |
| ST-PLT03-007-FE-01 | `frontend/src/components/console/EmptyState/EmptyState.tsx` | New if absent (folder has .gitkeep only) | EmptyState | US-PLT03-007 | - | Shared by overview, report and EPIC-TEN-01. |
| ST-PLT03-006-FE-03 | `frontend/src/components/ui/MeterBar/MeterBar.tsx` | New (shared with EPIC-TEN-01 AllowanceMeter) | MeterBar | US-PLT03-006 | - | Bar with a percentage, used for share and used-of-allowance. |
| ST-PLT03-006-FE-04 | `frontend/src/components/ui/Pill/Pill.tsx` | New if absent | Pill (status pill) | US-PLT03-006 | - | Active, Suspended, Offboarded labels. |
| ST-PLT03-009-FE-12 | `frontend/src/constants/addressMap.ts` | Extend if present (folder has .gitkeep only) | ROUTES.overview, ROUTES.platformUsage | US-PLT03-009 | - | F18: one place for addresses. The foundation creates the file. |
| ST-PLT03-009-FE-13 | `frontend/src/lib/istDay.ts` | New | istDay, istMonthStart | US-PLT03-009 | - | Same IST rule as ClockService; a shared test case file keeps them equal. |

HF fidelity (once for IA 01): stylesheet port from `hf-tokens.css` and `hf-ui.css`; frame component PlatformShell (side menu, top bar). The pseudo-code header of every front-end file carries `@hf <screen id>`.


### 6.1 Slice A - Counter (US-PLT03-001, back end)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-PLT03-001-BE-03 | `backend/libs/usage/models/usage_daily_model.py` | New | UsageDailyModel | US-PLT03-001 | - | Key (tenant_id, day); columns checks, matched, not_matched, refused, spoof, photos_received. |
| ST-PLT03-001-BE-04 | `backend/libs/usage/models/usage_monthly_model.py` | New | UsageMonthlyModel | US-PLT03-001 | - | Key (tenant_id, month); same columns. |
| ST-PLT03-001-BE-05 | `backend/migrations/versions/<rev>_usage_counters.py` | New | upgrade, downgrade | US-PLT03-001 | - | Alembic. Part of Annex C group 0005 (operations). Adds the outcome and photo columns (Appendix B item 8). |
| ST-PLT03-001-BE-06 | `backend/libs/usage/repositories/usage_daily/contract.py` | New | UsageDailyRepository (Protocol): add_check, sum_range, sum_month | US-PLT03-001 | - | The promise services depend on (B5). |
| ST-PLT03-001-BE-07 | `backend/libs/usage/repositories/usage_daily/database.py` | New | DatabaseUsageDailyRepository.add_check, .sum_range, .sum_month | US-PLT03-001 | - | Upsert (insert, on conflict add). Tenant comes from the caller, never a body. |
| ST-PLT03-001-BE-08 | `backend/libs/usage/repositories/usage_monthly/contract.py` | New | UsageMonthlyRepository (Protocol): add_check, read_range, lock_month, set_month | US-PLT03-001 | - |  |
| ST-PLT03-001-BE-09 | `backend/libs/usage/repositories/usage_monthly/database.py` | New | DatabaseUsageMonthlyRepository.add_check, .read_range, .lock_month, .set_month | US-PLT03-001 | - | lock_month = SELECT ... FOR UPDATE on the month row. |
| ST-PLT03-001-BE-10 | `backend/libs/usage/enums/check_outcome_enum.py` | New | CheckOutcome (MATCHED, NOT_MATCHED, REFUSED, SPOOF) | US-PLT03-001 | - | Exactly one outcome per check. |
| ST-PLT03-001-BE-11 | `backend/libs/usage/policies/check_outcome_policy.py` | New | CheckOutcomePolicy.classify | US-PLT03-001 | - | Provisional mapping from pipeline result and reason code to the four outcomes (TBD-PLT03-01). |
| ST-PLT03-001-BE-12 | `backend/libs/usage/ports/usage_recorder_port.py` | New | UsageRecorderPort.record_check | US-PLT03-001 | - | What libs/pipeline calls for each processed check. |
| ST-PLT03-001-BE-13 | `backend/libs/usage/services/usage_counter_service.py` | New (named in structure doc) | UsageCounterService.record_check | US-PLT03-001 | - | test_usage_counter_service.py beside. Runs inside the caller transaction. |

Steps of `UsageCounterService.record_check` (30 lines or fewer; the classification is in `CheckOutcomePolicy`).

| Step | What happens | Calls | Control |
|---|---|---|---|
| 1 | Receive tenant id (from the device key), UTC time, pipeline result, reason code, photo count | UsageRecorderPort.record_check |  |
| 2 | Classify into exactly one outcome | CheckOutcomePolicy.classify | Four figures add up to checks (AC-US-PLT03-001-03) |
| 3 | Work out the IST day and month | ClockService.ist_day, ClockService.ist_month | Never a hand-made date |
| 4 | Add one check, the outcome and the photos to the daily row (create it if missing) | DatabaseUsageDailyRepository.add_check | Tenant from the credential, never a path |
| 5 | Add the same to the monthly row | DatabaseUsageMonthlyRepository.add_check | Same session, so same transaction |
| 6 | Return; the caller commits with the check or rolls both back | - | NFR-PLT3-02 |

```mermaid
sequenceDiagram
  participant P as libs/pipeline
  participant C as UsageCounterService
  participant O as CheckOutcomePolicy
  participant D as DatabaseUsageDailyRepository
  participant M as DatabaseUsageMonthlyRepository
  P->>C: record_check(tenant, time, result, reason, photos)
  C->>O: classify(result, reason)
  O-->>C: CheckOutcome
  C->>D: add_check(tenant, ist_day, outcome, photos)
  C->>M: add_check(tenant, ist_month, outcome, photos)
  C-->>P: done (caller commits or rolls back both)
```


### 6.2 Slice B - Roll-up and rebuild (US-PLT03-002, back end)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-PLT03-002-BE-01 | `backend/libs/usage/models/usage_rollup_state_model.py` | New | UsageRollupStateModel | US-PLT03-002 | - | One row: job name, complete_up_to. Suggested (open point 6). |
| ST-PLT03-002-BE-02 | `backend/libs/usage/repositories/usage_rollup_state/contract.py` | New | UsageRollupStateRepository (Protocol): read, write | US-PLT03-002 | - | database.py and __init__.py in the same folder (same sub-task). |
| ST-PLT03-002-BE-03 | `backend/libs/usage/services/usage_rollup_service.py` | New | UsageRollupService.roll_up, UsageRollupService.reconcile_month, UsageRollupService.rebuild_month | US-PLT03-002 | - | test_usage_rollup_service.py beside. |
| ST-PLT03-002-BE-04 | `backend/apps/scheduler/tasks/usage_rollup_task.py` | New (named in structure doc) | UsageRollupTask.run, UsageRollupTask.rebuild | US-PLT03-002 | - | Folder has .gitkeep only; delete it with the first file (G5). |
| ST-PLT03-002-BE-05 | `backend/apps/scheduler/main.py` | Extend (skeleton stub) | main (register the job, every minute) | US-PLT03-002 | - | Only the registration line. |

| Step | What happens (UsageRollupService.roll_up and reconcile_month) | Calls | Control |
|---|---|---|---|
| 1 | Read last good complete_up_to | UsageRollupStateRepository.read | Failure keeps earlier totals |
| 2 | Find months with daily rows touched since then | UsageDailyRepository.sum_range | Counts older than 3 months stay from counters |
| 3 | For each month, lock the monthly row | UsageMonthlyRepository.lock_month | Counts written meanwhile wait, none lost |
| 4 | Sum the daily rows of the month and set the monthly figures | UsageDailyRepository.sum_month, UsageMonthlyRepository.set_month | Overview and report read the same totals (AC-PLT-02-05) |
| 5 | Write the new complete_up_to in the same transaction | UsageRollupStateRepository.write | One transaction; rollback test |
| 6 | rebuild_month: recompute one month from the daily rows (and the check log for the last 3 months through a read port when EPIC-API-06 exists) | UsageRollupService.reconcile_month | Single transaction |

Months come from `ClockService`; a clock test fixes the month boundary at midnight IST. Failures are logged without personal data.


### 6.3 Slice C - Usage report API (US-PLT03-003, back end)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-PLT03-003-BE-05 | `backend/libs/usage/policies/usage_period_policy.py` | New | UsagePeriodPolicy.check | US-PLT03-003 | C-PLT03-01 | Dates real, from <= to, not in the future, at most 24 months. |
| ST-PLT03-003-BE-06 | `backend/apps/admin_api/schemas/usage/usage_query_schema.py` | New (reuses EPIC-SEC-01 shared validation) | UsageQuerySchema.validate_filters | US-PLT03-003 | C-PLT03-01 | Fields from, to, tenant, format. Also used by C-PLT03-02. |
| ST-PLT03-003-BE-07 | `backend/apps/admin_api/schemas/usage/usage_report_schema.py` | New | UsageReportSchema, UsageRowSchema | US-PLT03-003 | C-PLT03-01 | Reply shape; no price or invoice field. |
| ST-PLT03-003-BE-08 | `backend/libs/usage/services/usage_report_service.py` | New | UsageReportService.build_report, UsageReportService._check_sums | US-PLT03-003 | C-PLT03-01 | test_usage_report_service.py beside. Under 250 lines. |
| ST-PLT03-003-BE-09 | `backend/apps/admin_api/presenters/usage/usage_presenter.py` | New | UsagePresenter.present_report, .present_overview, .csv_headers | US-PLT03-003 | C-PLT03-01 | Whitelist: names, codes, counts only. |
| ST-PLT03-003-BE-10 | `backend/apps/admin_api/dependencies/usage_dependency.py` | New | get_usage_report_service, get_overview_service, get_export_service | US-PLT03-003 | C-PLT03-01 | Wiring only. Uses the platform guard and rate-limit dependency of EPIC-SEC-01. |
| ST-PLT03-003-BE-11 | `backend/apps/admin_api/dependencies/tenant_directory_dependency.py` | New | TenantDirectoryAdapter.count_by_status, .list_tenants, .allowances, .is_near_allowance | US-PLT03-003 | C-PLT03-01 | Fills both ports from libs/tenants through its public door; stand-in until PLT-01 and PLT-02 exist. |
| ST-PLT03-003-BE-12 | `backend/apps/admin_api/routers/usage/usage_router.py` | Extend (skeleton stub, prefix /usage) | usage_router.get_usage (JSON or CSV by format) | US-PLT03-003 | C-PLT03-01 | Thin: guard, schema, one service call. |

| Step | What happens (UsageReportService.build_report) | Calls | Control |
|---|---|---|---|
| 1 | Guard: platform role only; tenant credentials refused and the refusal audited | Reuse PlatformRoleDependency, RolePermissionPolicy, AuditService (EPIC-SEC-01) | AC-SEC-PLT-07-01 |
| 2 | Validate from, to, tenant, format with the shared validation | UsageQuerySchema.validate_filters | AC-SEC-PLT-07-02 |
| 3 | Check dates and the 24 month limit | UsagePeriodPolicy.check | AC-SEC-PLT-07-05 |
| 4 | Check the tenant code is on the platform list (never put into a query as text) | TenantDirectoryPort.list_tenants | AC-SEC-PLT-07-02 |
| 5 | Read monthly rows for whole months and daily rows for the edges of the period | UsageMonthlyRepository.read_range, UsageDailyRepository.sum_range | Counters, not the 3 month log |
| 6 | Add zero rows for tenants with no checks; add the total row | UsageReportService.build_report |  |
| 7 | Check that the four outcomes add up to checks for each row | UsageReportService._check_sums | AC-PLT-07-03 |
| 8 | Shape: names, codes, counts, the how-counted text; no price or invoice field | UsagePresenter.present_report | AC-SEC-PLT-07-04 |

```mermaid
sequenceDiagram
  participant U as Console PLT-07
  participant R as usage_router.get_usage
  participant G as Platform guard
  participant S as UsageReportService
  participant T as TenantDirectoryAdapter
  participant M as UsageMonthlyRepository
  U->>R: GET /admin/v1/usage?from&to&tenant
  R->>G: role and rate limit
  G-->>R: platform scope, or 401 or 403 (audited)
  R->>S: build_report(query)
  S->>T: list_tenants()
  S->>M: read_range(from, to)
  S-->>R: report (rows, total, tenant_options)
  R-->>U: 200 data via UsagePresenter
```


### 6.4 Slice D - CSV export (US-PLT03-004, back end)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-PLT03-004-BE-02 | `backend/libs/usage/services/usage_export_service.py` | New | UsageExportService.export, UsageExportService.build_csv | US-PLT03-004 | C-PLT03-02 | test_usage_export_service.py beside. Audit and file in one unit of work. |
| ST-PLT03-004-IN-01 | `backend/tests/security/test_usage_csv_safety.py` | New | TestUsageCsvSafety.test_formula_cells_made_safe, .test_no_store_header, .test_rate_limit | US-PLT03-004 | C-PLT03-02 | Belongs to the security criteria of story 004. |

| Step | What happens (UsageExportService.export) | Calls | Control |
|---|---|---|---|
| 1 | Same guard, schema and period checks as the report (format must be csv) | usage_router.get_usage | AC-SEC-PLT-07-01, 02 |
| 2 | Build the same rows | UsageReportService.build_report |  |
| 3 | Write BOM, header, one row per tenant, total row; make unsafe cells text | UsageExportService.build_csv, CsvSafeTextService.safe_cell | AC-SEC-PLT-07-03 |
| 4 | Write the audit entry (who, when, period, tenant filter) in the same unit of work; refuse the export if this fails | AuditService (EPIC-SEC-01) | AC-SEC-PLT-07-06 |
| 5 | Return file `platform-usage-<period>.csv` with Cache-Control no-store; the rate limit answers 429 | UsagePresenter.csv_headers | AC-SEC-PLT-07-04, 05 |

{blue}Empty period: header row only (open point 4). Support may export (open point 5).{/blue}


### 6.5 Slice E - Overview API (US-PLT03-005, back end)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-PLT03-005-BE-03 | `backend/apps/admin_api/schemas/usage/overview_response_schema.py` | New | OverviewResponseSchema | US-PLT03-005 | C-PLT03-03 |  |
| ST-PLT03-005-BE-04 | `backend/libs/usage/services/platform_overview_service.py` | New | PlatformOverviewService.build_overview, ._busiest, ._near_allowance | US-PLT03-005 | C-PLT03-03 | test_platform_overview_service.py beside. |
| ST-PLT03-005-BE-05 | `backend/apps/admin_api/routers/usage/overview_router.py` | New | overview_router.get_overview | US-PLT03-005 | C-PLT03-03 | Prefix /overview. 9c names usage_router; split because the path differs (open point 7). |
| ST-PLT03-005-BE-06 | `backend/apps/admin_api/main.py` | Extend (skeleton stub) | create_app (include the two routers) | US-PLT03-005 | C-PLT03-03 | Foundation owns create_app; one include line each. |

| Step | What happens (PlatformOverviewService.build_overview) | Calls | Control |
|---|---|---|---|
| 1 | Guard: platform role, reads only | Reuse PlatformRoleDependency (EPIC-SEC-01) | AC-SEC-PLT-02-01, 03 |
| 2 | Count tenants by status (rule of EPIC-PLT-01) | TenantDirectoryPort.count_by_status |  |
| 3 | This IST month: totals per tenant from the monthly rows | UsageMonthlyRepository.read_range | Same totals as the report |
| 4 | Busiest tenants (3 now, 5 suggested) with share of all checks | PlatformOverviewService._busiest | Tenants with no checks left out |
| 5 | Tenants at 80% or more of the allowance, highest first; tenants with no allowance left out | PlatformOverviewService._near_allowance, AllowanceRulePort.is_near_allowance | Rule of EPIC-PLT-02 |
| 6 | Read complete_up_to as data_to | UsageRollupStateRepository.read |  |
| 7 | Shape the reply: names, codes, counts only | UsagePresenter.present_overview | AC-SEC-PLT-02-02 |


### 6.6 Slice F - Overview page (US-PLT03-006, 007, 008, front end)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-PLT03-006-FE-05 | `frontend/src/app/(platform)/overview/page.tsx` | New | page (thin) | US-PLT03-006 | C-PLT03-03 | Renders PlatformOverviewPage. No URL parameter, so no Route wrapper (F3). |
| ST-PLT03-006-FE-06 | `frontend/src/features/tenants/components/PlatformOverviewPage/PlatformOverviewPage.tsx` | New (named in structure doc) | PlatformOverviewPage | US-PLT03-006 | C-PLT03-03 | Plus PlatformOverviewPage.test.tsx and index.ts. Chooses main, empty or error state from the reply. |
| ST-PLT03-006-FE-07 | `frontend/src/features/tenants/components/OverviewTiles/OverviewTiles.tsx` | New | OverviewTiles | US-PLT03-006 | C-PLT03-03 | Four tiles; each opens the tenant list or the usage report. |
| ST-PLT03-006-FE-08 | `frontend/src/features/tenants/components/BusiestTenantsCard/BusiestTenantsCard.tsx` | New | BusiestTenantsCard | US-PLT03-006 | C-PLT03-03 | Tenant, Checks, Share bar; note on P-D6. |
| ST-PLT03-006-FE-09 | `frontend/src/features/tenants/components/NearAllowanceCard/NearAllowanceCard.tsx` | New | NearAllowanceCard | US-PLT03-006 | C-PLT03-03 | Used of allowance, bar, Limits button (link to EPIC-PLT-02). |
| ST-PLT03-006-FE-10 | `frontend/src/features/tenants/hooks/usePlatformOverview.ts` | New | usePlatformOverview | US-PLT03-006 | C-PLT03-03 | TanStack Query (F8). Key file tenants.keys.ts is owned by EPIC-PLT-01; add one key. |
| ST-PLT03-006-FE-11 | `frontend/src/features/tenants/services/overview.service.ts` | New | getPlatformOverview | US-PLT03-006 | C-PLT03-03 | Calls the shared api-client. |
| ST-PLT03-006-FE-12 | `frontend/src/features/tenants/types/overview.types.ts` | New | PlatformOverview, BusiestTenant, NearAllowanceTenant | US-PLT03-006 | C-PLT03-03 |  |
| ST-PLT03-007-FE-02 | `frontend/src/features/tenants/components/NoTenantsCard/NoTenantsCard.tsx` | New | NoTenantsCard | US-PLT03-007 | C-PLT03-03 | Uses EmptyState; Create tenant button (link only, EPIC-PLT-01). |
| ST-PLT03-008-FE-01 | `frontend/src/features/tenants/components/ViewOnlyNote/ViewOnlyNote.tsx` | New | ViewOnlyNote | US-PLT03-008 | C-PLT03-03 | Support note; Create tenant hidden. |

HF screens and states: PLT-02 `main` and `no-tenants-yet` (file `HF-PLT-02-platform-overview.html`); the View-only Support variant is the `main` state with a role note. Stylesheet: the IA 01 port of section 6.0.

| HF block | Component that draws it | HF state |
|---|---|---|
| Title and subtitle | PlatformOverviewPage | main |
| Four tiles: Active, Suspended, Offboarded, Checks this month | OverviewTiles (Pill, links) | main, no-tenants-yet (all 0) |
| Checks this month: busiest tenants with share bar and P-D6 note | BusiestTenantsCard (MeterBar) | main |
| Close to their allowance with Limits button | NearAllowanceCard (MeterBar) | main |
| Usage report button | PlatformOverviewPage | main |
| No tenants yet card and Create tenant | NoTenantsCard (EmptyState) | no-tenants-yet |
| View-only Support note, Create tenant hidden | ViewOnlyNote | main (Support variant) |

Behaviour: the page decides nothing. It draws what `usePlatformOverview` returns; the empty state is chosen when the server returns zero tenants. Tenant text is rendered as text (never `dangerouslySetInnerHTML`). A 401 sends the page to sign-in; any other failure shows the standard message and no figures.


### 6.7 Slice G - Usage report page (US-PLT03-009, 010, 011, front end)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-PLT03-009-FE-01 | `frontend/src/app/(platform)/usage/platformusage/page.tsx` | New | page (thin) | US-PLT03-009 | C-PLT03-01 | Renders PlatformUsageRoute. |
| ST-PLT03-009-FE-02 | `frontend/src/features/usage/components/PlatformUsageRoute/PlatformUsageRoute.tsx` | New | PlatformUsageRoute | US-PLT03-009 | C-PLT03-01 | Reads from, to, tenant from the address (F3) and renders the page. |
| ST-PLT03-009-FE-03 | `frontend/src/features/usage/components/PlatformUsagePage/PlatformUsagePage.tsx` | New (named in project structure) | PlatformUsagePage | US-PLT03-009 | C-PLT03-01 | Main and error state; picks the empty state from the reply. |
| ST-PLT03-009-FE-04 | `frontend/src/features/usage/components/UsageFilter/UsageFilter.tsx` | New | UsageFilter | US-PLT03-009 | C-PLT03-01 | Period list (this month, earlier months, Choose dates) and tenant list. |
| ST-PLT03-009-FE-05 | `frontend/src/features/usage/components/UsageTable/UsageTable.tsx` | New | UsageTable | US-PLT03-009 | C-PLT03-01 | Seven columns and the All tenants total row; tenant text as plain text. |
| ST-PLT03-009-FE-06 | `frontend/src/features/usage/components/HowCountedBox/HowCountedBox.tsx` | New | HowCountedBox | US-PLT03-009 | C-PLT03-01 | The P-D6 and P-D9 box; says invoicing is outside the product. |
| ST-PLT03-009-FE-07 | `frontend/src/features/usage/hooks/usePlatformUsage.ts` | New | usePlatformUsage | US-PLT03-009 | C-PLT03-01 |  |
| ST-PLT03-009-FE-08 | `frontend/src/features/usage/services/usage.service.ts` | New | getPlatformUsage, downloadPlatformUsageCsv | US-PLT03-009 | C-PLT03-01, C-PLT03-02 | Only file that calls the api-client for usage (F8). |
| ST-PLT03-009-FE-09 | `frontend/src/features/usage/schemas/usageSchema.ts` | New | usageFilterSchema (zod) | US-PLT03-009 | C-PLT03-01 | Comfort check only; the server decides. |
| ST-PLT03-009-FE-10 | `frontend/src/features/usage/types/usage.types.ts` | New | PlatformUsageReport, UsageRow | US-PLT03-009 | C-PLT03-01 |  |
| ST-PLT03-009-FE-11 | `frontend/src/features/usage/utils/periodOptions.ts` | New | buildPeriodOptions | US-PLT03-009 | C-PLT03-01 | Uses src/lib/istDay.ts (new, front-end twin of ClockService). |
| ST-PLT03-010-FE-01 | `frontend/src/features/usage/components/UsageEmptyPeriod/UsageEmptyPeriod.tsx` | New | UsageEmptyPeriod | US-PLT03-010 | C-PLT03-01 | Uses EmptyState: No checks in this period. |
| ST-PLT03-011-FE-01 | `frontend/src/features/usage/components/ExportCsvButton/ExportCsvButton.tsx` | New | ExportCsvButton | US-PLT03-011 | C-PLT03-02 | Calls useUsageExport; shows the server message on 429. |
| ST-PLT03-011-FE-02 | `frontend/src/features/usage/hooks/useUsageExport.ts` | New | useUsageExport | US-PLT03-011 | C-PLT03-02 | Makes the browser download; no address data. |

| HF block | Component that draws it | HF state |
|---|---|---|
| Period list and tenant list | UsageFilter | main, no-data-for-period |
| Table: Tenant, Checks, Matched, Not matched, Refused, Spoof, Photos received, total row | UsageTable | main |
| How checks are counted (P-D6, P-D9) box | HowCountedBox | main |
| Export CSV button | ExportCsvButton | main, no-data-for-period |
| No checks in this period | UsageEmptyPeriod (EmptyState) | no-data-for-period |

```mermaid
sequenceDiagram
  participant A as PlatformUsageRoute
  participant H as usePlatformUsage
  participant S as usage.service.ts
  participant API as admin_api usage_router
  A->>H: from, to, tenant (from the address)
  H->>S: getPlatformUsage(filter)
  S->>API: GET /admin/v1/usage
  API-->>S: 200 rows, total, tenant_options, or 400 field message
  S-->>H: report or error
  H-->>A: table, empty state or field message
  A->>H: export pressed (useUsageExport)
  H->>S: downloadPlatformUsageCsv(filter)
  S->>API: GET /admin/v1/usage?format=csv
  API-->>S: file or 429
```

Behaviour: the page sends only from, to and tenant as query values (no credential, no personal data). It checks dates for comfort with `usageFilterSchema`; the server decides and a 400 shows its field message next to the field. The page offers no invoice, price or payment action.


### 6.8 Slice H - Test packs (US-PLT03-012, 013, 014, integration)

| Sub-task | File | Action | Class and methods | Story | Contract | Notes |
|---|---|---|---|---|---|---|
| ST-PLT03-012-IN-01 | `backend/tests/api/test_usage_counting.py` | New | TestUsageCounting.test_each_outcome_counted_once, .test_three_photos_one_check, .test_rollback_undoes_count, .test_midnight_ist_boundary | US-PLT03-012 | C-PLT03-01 | Fixed clock. Stand-in recorder until EPIC-API-02, 03, 04 exist. |
| ST-PLT03-013-IN-01 | `backend/tests/api/test_overview_usage_agree.py` | New | TestOverviewUsageAgree.test_totals_equal, .test_outcomes_add_up | US-PLT03-013 | C-PLT03-03 |  |
| ST-PLT03-013-IN-02 | `frontend/tests/e2e/platform-overview-usage.spec.ts` | New | overview to usage report journey | US-PLT03-013 | C-PLT03-03 | Playwright; compares shown totals. |
| ST-PLT03-014-IN-01 | `backend/tests/security/test_platform_usage_access.py` | New | TestPlatformRouteAccess.test_support_cannot_change_tenants, .test_tenant_roles_refused, .test_reads_only, .test_each_refusal_audited | US-PLT03-014 | C-PLT03-01 | Role matrix of callers. |

Packs carry no build hours (their effort is in the Testing line). Story 012 drives the counter with a stand-in recorder while EPIC-API-02, 03 and 04 are not built.


## 7. Contract ownership

| Contract | Route | Owner | Used by stories | Kind |
|---|---|---|---|---|
| C-PLT03-01 | GET `/admin/v1/usage` | EPIC-PLT-03 US-PLT03-003 | US-PLT03-003 (owner), US-PLT03-009, US-PLT03-010 | public |
| C-PLT03-02 | GET `/admin/v1/usage?format=csv` | EPIC-PLT-03 US-PLT03-004 | US-PLT03-004 (owner), US-PLT03-011 | public |
| C-PLT03-03 | GET `/admin/v1/overview` | EPIC-PLT-03 US-PLT03-005 | US-PLT03-005 (owner), US-PLT03-006, US-PLT03-007, US-PLT03-008 | public |

Request and reply tables are in the stories and are not repeated. C-PLT03-01 is the platform scope of `GET /admin/v1/usage`; the tenant scope is C-TEN08-01 (EPIC-TEN-08), which EPIC-TEN-01 calls.


## 7a. Security controls (OWASP control table)

Secure coding baseline, one row per control. The code letters are an internal tag. Platform classes are named with their epic; the LLD of EPIC-SEC-01 is written in parallel, so method names of platform classes are not repeated here.

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | Platform routes refuse tenant roles, tenant viewers and no session; tenant never taken from the request | US-PLT03-005, C-PLT03-03 | overview_router.get_overview | ST-PLT03-005-BE-05 | AC-SEC-PLT-02-01 | Reuse PlatformRoleDependency, RolePermissionPolicy (EPIC-SEC-01) |
| A01 | Same refusal on the platform usage route and the CSV; tenant credentials get nothing | US-PLT03-003, C-PLT03-01 | usage_router.get_usage | ST-PLT03-003-BE-12 | AC-SEC-PLT-07-01 | Reuse PlatformRoleDependency (EPIC-SEC-01) |
| A01 | View-only Support cannot call Create tenant or Limits change; the hidden button is not the control | US-PLT03-014 | TestPlatformRouteAccess.test_support_cannot_change_tenants | ST-PLT03-014-IN-01 | AC-SEC-PLT-02-03 | Reuse RolePermissionPolicy (EPIC-SEC-01); proved by the test here |
| A01 | Usage routes accept reads only; no write handler exists | US-PLT03-003, C-PLT03-01 | usage_router.get_usage | ST-PLT03-003-BE-12 | AC-SEC-PLT-07-07 | New (epic-specific: GET only) |
| A02 | Overview reply holds tenant names, codes and counts only (presenter whitelist) | US-PLT03-005, C-PLT03-03 | UsagePresenter.present_overview | ST-PLT03-003-BE-09 | AC-SEC-PLT-02-02 | Reuse presenter rule (EPIC-SEC-01); the whitelist is New |
| A02 | CSV holds counts and tenant names and codes only; file name without personal data; no-store header | US-PLT03-004, C-PLT03-02 | UsageExportService.build_csv | ST-PLT03-004-BE-02 | AC-SEC-PLT-07-04 | New (epic-specific) |
| A03 | Tenant name or code with markup is shown as text on the overview (also NearAllowanceCard.render) | US-PLT03-006 | BusiestTenantsCard.render | ST-PLT03-006-FE-08 | AC-SEC-PLT-02-04 | Reuse console output rule (EPIC-SEC-01) |
| A03 | Wrong date, start after end, tenant not on the list, quote characters: refused naming the field; no query altered | US-PLT03-003, C-PLT03-01 | UsageQuerySchema.validate_filters | ST-PLT03-003-BE-06 | AC-SEC-PLT-07-02 | Reuse shared validation (EPIC-SEC-01) |
| A03 | A cell starting with = + - or @ is made text in the CSV | US-PLT03-004, C-PLT03-02 | CsvSafeTextService.safe_cell | ST-PLT03-004-BE-01 | AC-SEC-PLT-07-03 | New (add to platform; not in baseline catalogue) |
| A04 | Period over 24 months refused; repeated exports limited with 429 and Retry-After | US-PLT03-003, 004 | UsagePeriodPolicy.check | ST-PLT03-003-BE-05 | AC-SEC-PLT-07-05 | New (period limit); rate limit Reuse RateLimitService (EPIC-SEC-01) |
| A05 | Any failure answers with the standard failure body: no stack, query or path | US-PLT03-003, 004 | usage_router.get_usage | ST-PLT03-003-BE-12 | AC-SEC-PLT-07-08 | Reuse base exception handler (EPIC-SEC-01) |
| A06 | No new library; a CSV library, if chosen, falls under the dependency audit of EPIC-SEC-01 | - | N/A | - | - | No library is added in this epic; the CSV is written with the standard library |
| A07 | Sign-in and session rules are built in EPIC-LGN-01 and EPIC-SEC-01; this epic adds no sign-in or session code | - | N/A | - | - | Epic has no criterion for A07; the guard of A01 already refuses ended sessions |
| A08 | No upload and no software update; the export is a download of counts | - | N/A | - | - | No file upload, plugin or update path in this epic |
| A09 | Refused calls to the overview and usage routes write an audit entry (who, when, route) | US-PLT03-005, C-PLT03-03 | overview_router.get_overview | ST-PLT03-005-BE-05 | AC-SEC-PLT-02-01 | Reuse AuditService (EPIC-SEC-01) |
| A09 | Every export writes who, when, period and tenant filter in the same unit of work; export refused if the entry cannot be written | US-PLT03-004, C-PLT03-02 | UsageExportService.export | ST-PLT03-004-BE-02 | AC-SEC-PLT-07-06 | Reuse AuditService (EPIC-SEC-01) |
| A10 | No call to another address is made from this epic; invoicing takes the CSV file outside the product | - | N/A | - | - | No outside call and no user-supplied address |


## 8. Integration and dependencies


### 8.1 What this epic needs from others

| Need | From | Status | Port or interface | Stand-in until it exists | TBD |
|---|---|---|---|---|---|
| Outcome names and one call per processed check, inside the check transaction | EPIC-API-02, 03, 04 | INTERNAL-TBD-Future | UsageRecorderPort.record_check, CheckOutcomePolicy.classify | Stand-in recorder in tests; provisional mapping table; counts start when the pipeline calls the port | TBD-PLT03-01 |
| Invoicing system takes the exported totals | ABC or Deepmindz finance | Outside the product, TBD-Future | The CSV file | No API; file only | TBD-PLT03-02 |
| Platform export route and CSV details (columns, byte-order mark, file name, daily breakdown, empty file) | Annex D (not yet listed) | TBD-Future | C-PLT03-02 `?format=csv` | Suggested design in this LLD | TBD-PLT03-03 |
| Overview route, refresh time and the contents of PLT-02 | Decision P-D1 and Annex D | TBD-Future | C-PLT03-03; setting overview_refresh_seconds | One minute refresh, top 3 tenants (5 suggested) | TBD-PLT03-04 |
| Longest period, future dates, day boundary | Annex D.1 | TBD-Future | UsagePeriodPolicy.check, UsageLimitsSettings | 24 months, IST day | TBD-PLT03-05 |
| Tenant status, names, allowances | EPIC-PLT-01, EPIC-PLT-02 | INTERNAL-CONFIRMED | TenantDirectoryPort, AllowanceRulePort | tenant_directory_fakes.py in tests; the adapter reads libs/tenants once it exports a reader | - |
| Guards, validation, audit, rate limit, error body | EPIC-SEC-01 | INTERNAL-CONFIRMED | Named platform classes (section 3) | Test doubles of the guard in unit tests | - |
| Check log for a rebuild of the last 3 months | EPIC-API-06 | INTERNAL-CONFIRMED | CheckLogReaderPort (read only) | Rebuild from the daily rows only until the port is filled | - |


### 8.2 What other epics need from this one

| Epic | Needs | Provided by |
|---|---|---|
| EPIC-TEN-08 | Same usage tables; the tenant scope of GET /admin/v1/usage | UsageMonthlyRepository, UsageReportService (reads) |
| EPIC-TEN-01 | CsvSafeTextService; MeterBar and EmptyState; the usage figure itself comes from EPIC-TEN-08 | Section 6.0 |
| EPIC-PLT-04 | Exports are one of the actions it records | Audit entry of UsageExportService.export |
| EPIC-API-02, 03, 04 | UsageRecorderPort to call for each check | libs/usage public door |
| EPIC-PLT-01, PLT-02 | Links from the overview (tenant list, create tenant, Limits) | ROUTES in addressMap.ts |


### 8.3 Risks

- What counts as one billable check is open (Q-001, Q-014): counts are kept by outcome so any rule can be applied later.
- A shared CSV helper owned here may be late for EPIC-TEN-01: it has a local stand-in.
- The workbook allowance (75.4 h for 14 stories) looks small against this design.


## 9. Build order

| Order | What | Why first | Stories |
|---|---|---|---|
| 1 | Foundation 6.0 (clock, config, ports, errors, front-end tokens, shell reuse) | Everything uses them | 001, 003, 005, 006 |
| 2 | Models, migration, repositories, counter | Data must exist before reports | 001 |
| 3 | Roll-up job | Report and overview read its totals | 002 |
| 4 | Report API, then CSV | Overview page links to it | 003, 004 |
| 5 | Overview API | Uses report data and ports | 005 |
| 6 | Overview page and states, then report page and export | Need the APIs | 006 to 011 |
| 7 | Test packs 012, 013, 014 | Need everything | 012 to 014 |

Sprint allocation comes at sprint planning.


## 10. Test plan summary

| Type | Tool | Count | How counted |
|---|---|---|---|
| J (unit, back end) | pytest, beside the code | 20 | Functional criteria of the 5 BE stories |
| P (API) | pytest, tests/api | 33 | All criteria of the 5 BE stories |
| C (contract) | pytest against docs/openapi | 3 | One per contract owned |
| S (security) | pytest, tests/security | 17 | AC-SEC criteria of the BE stories plus the security pack (story 014); section 7a is the list |
| V (front-end unit) | Vitest, beside the component | 22 | Criteria of the 6 FE stories |
| E (end to end) | Playwright, tests/e2e | 6 | Criteria of the integration stories 012 and 013 |
| UX per screen state | Playwright, tests/ux | 5 | HF states: HF-PLT-02-platform-overview.html main; HF-PLT-02-platform-overview.html main (View-only Support variant); HF-PLT-02-platform-overview.html no-tenants-yet; HF-PLT-07-platform-usage-report.html main; HF-PLT-07-platform-usage-report.html no-data-for-period |
| WF and IT journeys | Playwright and pytest | 2 | WF W14 path (overview to report) and IT counting and agreement (stories 012, 013) |

The stories carry acceptance criteria but no separate test lists, so the counts above are taken from the criteria (one case per criterion and layer). The dedicated O, N and F suites are named when their skills exist.


## 11. Open points with a suggested answer

| No. | Point | Suggested answer |
|---|---|---|
| 1 | Counter writes daily and monthly; the roll-up only reconciles and records complete_up_to (the story wording says the job adds monthly totals). | {blue}Reconcile by locking and setting, never adding.{/blue} |
| 2 | What counts as one billable check (Q-001, Q-014, P-D6). | {blue}Confirm P-D6; keep all outcomes visible.{/blue} |
| 3 | CsvSafeTextService is a platform class but not in the SEC-01 list. | {blue}Add it to EPIC-SEC-01; this LLD builds it first (sub-task of story 004).{/blue} |
| 4 | Empty period export. | {blue}Header-only file; keep the button visible as drawn.{/blue} |
| 5 | May View-only Support export? | {blue}Yes, read-only data (Appendix B item 4).{/blue} |
| 6 | Where the complete_up_to time lives. | {blue}A one-row usage_rollup_state table (a column on usage_monthly fails for tenants with no row).{/blue} |
| 7 | Overview route file: 9c puts it in usage_router.py, but the path /admin/v1/overview needs its own router. | {blue}overview_router.py in routers/usage.{/blue} |
| 8 | Busiest tenants: 3 on the screen. | {blue}Top 5; share of all tenants checks this month.{/blue} |
| 9 | No daily breakdown in the report. | {blue}Add one row per tenant and day to the CSV only.{/blue} |
| 10 | Retention: usage counts 24 months, offboarded usage 12 months (P-D5). | {blue}State one rule with EPIC-PLT-01.{/blue} |
| 11 | Role name View-only Support is not in HLD section 11 and Annex D. | {blue}Add it.{/blue} |
| 12 | ClockService is named in the structure document but absent from the skeleton. | {blue}Build it here, first use.{/blue} |
| 13 | Id format AC-SEC-PLT-02-nn next to baseline AC-SEC-PLT-02. | {blue}Keep, confirm.{/blue} |


## 12. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft, pass 1 (LLD document; no pseudo-code yet) |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.

## Change record R126 (11 Dec 2026)

Stories US-PLT03-020 and US-PLT03-021: the platform dashboard on the Platform Overview page. Two read-only routes `GET /admin/v1/platform/dashboard` and `/series` (tiles, decision mix, response-time and checks graphs, refusals by reason, busiest tenants; filters `from`, `to`, `tenant`, `step`), numbers only, Super Administrator and Support only. Library `libs/telemetry` (`platform_dashboard_read`, `platform_dashboard_service`), router `platform_dashboard_router`, console `PlatformDashboardPanel`, `OutcomeDonut`. No migration. Release note: `Docs/releases/R126/RELEASE.md`. HLD 20.7.
