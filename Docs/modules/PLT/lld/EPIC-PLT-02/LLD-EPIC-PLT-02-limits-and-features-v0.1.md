# LLD EPIC-PLT-02 Tenant limits and features (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose, scope, status

**Purpose.** Design the back end, the front end and the tests for the screen PLT-06 *Tenant Limits and Features* and for the rules behind it: request limit per minute per key, monthly allowance, optional capabilities, the 429 reply, the allowance rule and the 80% warning (FR-003.1 to FR-003.4).

| Item | Count or value |
|---|---|
| Stories | 12 (8 BE, 2 FE, 2 INT) |
| Contracts | 3, all owned here (C-PLT02-01 to 03); none reference-only |
| Screens | 1 screen, 3 HF states (main, unsaved-changes, saved) |
| Slices | 6 (S1 to S6) |
| File rows / classes / sub-tasks | 87 file rows, 55 named classes or modules, 87 reserved sub-tasks (56 BE, 25 FE, 6 IN) |
| Sources and versions | Epic v0.1, stories v0.1 (5 Dec 2026), HLD v0.9 with Annexes C, D and G, secure coding baseline v0.1, project structure v0.2, HF pages of 5 Dec 2026 |
| Status | Draft for review. Pass 1 only: no pseudo-code files yet. |

**Scope.** In: the limits and features routes, the save in one unit of work, the reader the device API uses, the allowance rule, the capability check, the daily 80% job, the PLT-06 page, the test packs. Out: the 429 reply shape and headers (EPIC-API-05), the capability steps themselves (EPIC-API-03), the usage counting (EPIC-PLT-03, EPIC-API-02), the tenant dashboard warning panel (EPIC-TEN-01), a change-history view (EPIC-PLT-04). Allowed to build behind a setting: stop or warn at 100% of the allowance (TBD-PLT02-03).

**Letters used in section 10.** J is kept for back-end unit tests (pytest); the skill names Jest, which this project does not use.

## 2. Approach in plain words

| Rule | How it shows here |
|---|---|
| Reuse first | Guards, audit writer, rate limiter, unit-of-work helper, standard failure body come from EPIC-SEC-01 and EPIC-PLT-01. This epic writes only what is about limits. |
| Thin routers | `limits_router.py` has three routes and calls one service method each (B4). |
| Small classes | Limits are split by job: `LimitsService` (read, save), `LimitsChangeService` (audit, cache), `EffectiveLimitService` (the number the device API reads), `AllowanceService`, `FeatureCheckService`, `AllowanceWarningService`. None passes 250 lines; no method passes 30. |
| One contract owner | Each contract has one owner story; no contract here is shared (section 7). |
| Never block | Work that waits for EPIC-API-05, API-03, TEN-01 or the e-mail channel is reached through a named port with a stand-in (section 8). |
| Fail closed | A failed limit lookup or counter store refuses the call. A failed save changes nothing. |
| Applied at once | A save refreshes the cached values after commit; the next request reads the new value. Counters restart at the next minute (Suggested, point 15). |

## 3. Reuse and change register

Names of EPIC-SEC-01 classes are as listed in its epic section 9c; its LLD is written in parallel, so method names of platform classes are suggested and are checked when that LLD exists.

| Item | Layer | Exists now | Action | Owner epic | Note |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/tenants/tenants_router.py` | domain (app) | Yes, skeleton | Keep | EPIC-PLT-01 | Not touched here. Limits routes go in a new file. |
| `limits_router.py` | domain (app) | No | New | EPIC-PLT-02 | Named in structure 4.3. |
| `platform_role_dependency.py` | platform guard (app) | No | Reuse | EPIC-PLT-01 over RolePermissionPolicy (EPIC-SEC-01) | Guard file may be renamed by the SEC-01 LLD; rows then follow it. |
| RolePermissionPolicy, AuditService, UnitOfWork, RateLimitService, KeyCacheService, TenantScopeService, standard exception handler | platform | No (SEC-01 not built) | Reuse | EPIC-SEC-01 | Never redesigned here. |
| `rate_limit_dependency.py` (device API) | platform | No | Reuse | EPIC-SEC-01, EPIC-API-05 | We add only `limits_reader_dependency.py`. |
| `libs/tenants` (`__init__.py`) | domain | Yes, empty `__all__` | Extend | EPIC-PLT-01 first, then here | Export `LimitsService`, `EffectiveLimitService`, `AllowanceService`, `AllowanceWarningPolicy`, `FeatureCheckService` and the ports. |
| `tenant_limits` repository and model | domain | No | Extend (made by EPIC-PLT-01) | EPIC-PLT-01 | Here: `get`, `update_if_version`, column `version`. |
| `tenant_features` repository and model | domain | No | New | EPIC-PLT-02 | Table is in Annex C base revision. |
| `allowance_warnings` table | domain | No | New | EPIC-PLT-02 | {blue}Suggested: small table, unique (tenant, month){/blue}. |
| `libs/usage` month counts | domain | No | Reuse | EPIC-PLT-03, EPIC-API-02 | Read only. |
| `apps/scheduler/main.py` | app | Yes, skeleton | Extend | EPIC-PLT-02 | Registers job J3. |
| Front end: `features/tenants` (`index.ts` and empty folders) | feature | Yes, skeleton | Extend | EPIC-PLT-01 first | Other folders get files here. |
| `PlatformShell`, `Card`, `Alert`, `Button`, `Input`, `Select`, `Toast` | shared | No | Reuse | EPIC-PLT-03 (shell); first front-end epics for the rest | Listed in 6.0. Stand-in below. |
| `Switch` (ui) | shared | No | New (shared) | EPIC-PLT-02 | First needed here; later screens reuse it. |
| HF stylesheets `hf-tokens.css`, `hf-ui.css` | shared | No | Port once | EPIC-LGN-01 (first FE epic) | Ported to `frontend/src/styles/`; see 6.0. |

## 4. Architecture

```mermaid
flowchart LR
  subgraph Apps
    ADM[admin_api: limits_router]
    REC[recognition_api: limits_reader_dependency, rate_limit_dependency]
    SCH[scheduler: allowance_warning_task]
  end
  subgraph Core
    PIPE[pipeline - EPIC-API-02, 03]
  end
  subgraph Domain
    TEN[tenants: LimitsService, EffectiveLimitService, AllowanceService, FeatureCheckService, AllowanceWarningService]
    USG[usage: UsageCounterService]
    ACC[accounts - admin contacts]
  end
  subgraph Technical
    CAC[cache: RateLimitService]
    AUD[audit: AuditService]
    DB[(PostgreSQL: tenant_limits, tenant_features, allowance_warnings)]
  end
  ADM --> TEN
  REC --> TEN
  REC --> CAC
  SCH --> TEN
  SCH --> USG
  SCH -. TenantAdminContactPort .-> ACC
  PIPE --> TEN
  PIPE --> USG
  TEN --> AUD
  TEN --> DB
```

Layer rule (B3): `tenants`, `usage` and `accounts` are domain peers and do not import each other, so admin contacts come through `TenantAdminContactPort`. `tenants` does not import `cache` or `access`, so the cache refresh uses `LimitsCachePort` and the rate limiter gets its number from a thin dependency of the app.

**Status diagrams** are in slices S1 (limits version), S4 (warning flag) and S5 (page states).

**Front-end folders** (feature `tenants`, route group `(platform)`):

```text
frontend/src/
  app/(platform)/tenants/tenantlimits/page.tsx            menu entry, picker first (Suggested)
  app/(platform)/tenants/tenantlimits/[tenantId]/page.tsx  from the Tenant List
  features/tenants/
    components/TenantLimitsRoute, TenantLimitsPage, TenantPicker, LimitsForm, CapabilitySwitches, LimitsStatusBanners
    hooks/       useTenantLimits.ts useTenantPicker.ts useLimitsForm.ts useSaveLimits.ts tenants.keys.ts
    services/    limits.service.ts
    schemas/     limitsSchema.ts
    types/       limits.types.ts
    constants/   limits.constants.ts
  components/ui/Switch/
```

## 5. Data

Tables are described in HLD v0.9 Appendix A and Annex C: `tenants`, `tenant_limits`, `tenant_features`, `usage_monthly`, `admin_audit_log`. They are not repeated here. Changes by this epic:

| Change | Table | Why | Slice |
|---|---|---|---|
| Add column `version` int not null default 1 | tenant_limits | {blue}Stale-save check (Suggested); HLD A.1 has no version column{/blue} | S2 |
| New table `allowance_warnings` (tenant_id, month, raised_at; unique tenant and month) | allowance_warnings | {blue}One warning per month per tenant (Suggested){/blue} | S4 |
| No change | tenant_features | Table is in base revision 0001 of Annex C; only the model file is new here | S1 |

**Read and write per story** (from the stories):

| Story | Layer | Tables and data touched (from the story) |
|---|---|---|
| US-PLT02-001 | BE | tenant_limits: read; tenant_features: read |
| US-PLT02-002 | BE | tenants: read |
| US-PLT02-003 | BE | tenant_limits: write; tenant_features: write; admin_audit_log: write |
| US-PLT02-004 | BE | tenant_limits, tenant_features: read by the limiter and the feature check; admin_audit_log: append-only write |
| US-PLT02-005 | BE | Counter store (cache): requests per key per minute; tenant_limits: read |
| US-PLT02-006 | BE | usage_monthly: read; tenant_limits: read |
| US-PLT02-007 | BE | tenant_features: read |
| US-PLT02-008 | BE | usage_monthly: read; tenant_limits: read; warning flag (name by LLD): write; admin_audit_log: write |
| US-PLT02-009 | FE | No direct database access; the page works through C-PLT02-01 and C-PLT02-02 |
| US-PLT02-010 | FE | No direct database access; the page works through C-PLT02-03 |
| US-PLT02-011 | INT | Test data only: tenants, limits, switches, usage_monthly |
| US-PLT02-012 | INT | Test data only |

## 6. Slices

### 6.0 Foundation (thin, shared, not built here)

Every file row below has its test beside the code (`test_*.py`, `Name.test.tsx`, G7) under the same sub-task; those files are not listed again.

| Foundation item | Owner | Used by slice | Stand-in until it exists |
|---|---|---|---|
| Session guard `session_dependency.py` and platform role guard `platform_role_dependency.py` | EPIC-LGN-01 and EPIC-PLT-01 over EPIC-SEC-01 classes | S1, S2 | Test fixture that signs a fake platform session; no product stand-in |
| `TenantRepository`, `TenantNotFoundException`, `TenantPresenter`, `tenant_limits` folder with `create` | EPIC-PLT-01 | S1, S2 | None needed: build order puts PLT-01 first |
| Standard failure body and exception handler; UnitOfWork; AuditService | EPIC-SEC-01 | S2, S3, S4 | In-memory fakes in `tests/` only |
| Console shell `PlatformShell` (side menu, top bar, crumbs) | EPIC-PLT-03 | S5 | A minimal `PlatformShell` placeholder made by EPIC-LGN-01 or PLT-01 if PLT-03 is later |
| Ported HF stylesheet `frontend/src/styles/hf-tokens.css`, `hf-ui.css` (blocks used here: card, field, input, select, help, err, alert, btn, toasts) | EPIC-LGN-01 (first front-end epic) | S5 | Copy from `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/assets/` if not yet ported |
| Shared ui `Card`, `Alert`, `Button`, `Input`, `Select`, `Toast` | first front-end epics (LGN-01, PLT-01) | S5 | Plain markup with the HF classes |
| `frontend/src/lib/api-client.ts`, `store` with the session role | EPIC-LGN-01 | S5 | None; the role comes from the signed-in session |

### 6.1 Slice S1 - Read side: one tenant's limits and the picker (BE, stories 001 and 002)

Two read-only routes of `admin_api`. Thin router, one service call, a presenter that shapes the answer. The route `/admin/v1/tenants/picker` must be registered before `/admin/v1/tenants/{tenant_id}` so that the word picker is not read as an identifier.

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/tenants/limits_router.py` | New (named in structure 4.3) | limits_router: get_tenant_limits | US-PLT02-001 | C-PLT02-01 | ST-PLT02-001-BE-01 |
| `backend/apps/admin_api/schemas/tenants/limits_response_schema.py` | New | LimitsResponseSchema: model_validate | US-PLT02-001 | C-PLT02-01 | ST-PLT02-001-BE-02 |
| `backend/apps/admin_api/presenters/tenants/limits_presenter.py` | New | LimitsPresenter: present | US-PLT02-001 | C-PLT02-01 | ST-PLT02-001-BE-03 |
| `backend/libs/tenants/services/limits_service.py` | New (named in structure) | LimitsService: read_limits, list_picker_tenants | US-PLT02-001 | C-PLT02-01 | ST-PLT02-001-BE-04 |
| `backend/libs/tenants/repositories/tenant_limits/` | Extend (folder made by EPIC-PLT-01) | TenantLimitsRepository: get (contract.py, database.py, __init__.py) | US-PLT02-001 | C-PLT02-01 | ST-PLT02-001-BE-05 |
| `backend/libs/tenants/repositories/tenant_features/` | New | TenantFeaturesRepository: list_for_tenant, replace_all (contract.py, database.py, __init__.py) | US-PLT02-001 | C-PLT02-01 | ST-PLT02-001-BE-06 |
| `backend/libs/tenants/models/tenant_feature_model.py` | New | TenantFeatureModel | US-PLT02-001 | C-PLT02-01 | ST-PLT02-001-BE-07 |
| `backend/libs/tenants/enums/feature_enum.py` | New | Feature: INFRARED, STANDALONE_LIVENESS | US-PLT02-001 | C-PLT02-01 | ST-PLT02-001-BE-08 |
| `backend/tests/api/test_limits_read_api.py` | New | test_read_limits_ok, test_read_limits_tenant_role_refused, test_read_unknown_or_offboarded_404, test_support_may_read | US-PLT02-001 | C-PLT02-01 | ST-PLT02-001-BE-09 |
| `backend/apps/admin_api/routers/tenants/limits_router.py` | Extend (same file as above) | limits_router: get_tenant_picker | US-PLT02-002 | C-PLT02-02 | ST-PLT02-002-BE-01 |
| `backend/apps/admin_api/schemas/tenants/tenant_picker_schema.py` | New | TenantPickerItemSchema: model_validate | US-PLT02-002 | C-PLT02-02 | ST-PLT02-002-BE-02 |
| `backend/apps/admin_api/presenters/tenants/tenant_presenter.py` | Extend (file made by EPIC-PLT-01) | TenantPresenter: present_picker_item | US-PLT02-002 | C-PLT02-02 | ST-PLT02-002-BE-03 |
| `backend/libs/tenants/repositories/tenant/` | Extend (folder made by EPIC-PLT-01) | TenantRepository: list_selectable (Active and Suspended only, order by display code) | US-PLT02-002 | C-PLT02-02 | ST-PLT02-002-BE-04 |
| `backend/tests/api/test_tenant_picker_api.py` | New | test_picker_lists_active_and_suspended, test_picker_hides_offboarded, test_picker_empty_list | US-PLT02-002 | C-PLT02-02 | ST-PLT02-002-BE-05 |

**Steps: LimitsService.read_limits (US-PLT02-001)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | The guard has already checked the platform session and role (Super Administrator or View-only Support). | platform_role_dependency.require_platform_read |
| 2 | Check that the tenant identifier has the valid format; load the tenant; refuse an unknown or Offboarded tenant with NotFound. | TenantRepository.get_by_id (EPIC-PLT-01), TenantNotFoundException |
| 3 | Read limits and the switches of this tenant only. | TenantLimitsRepository.get, TenantFeaturesRepository.list_for_tenant |
| 4 | Answer with the presenter shape: name, code, status, requests_per_minute, monthly_allowance, one entry per Feature, version. | LimitsPresenter.present |

**Status of one tenant's limits record (version grows with every save)**

```mermaid
stateDiagram-v2
    [*] --> V1: tenant created (EPIC-PLT-01)
    V1 --> V2: save and apply
    V2 --> Vn: save and apply
    Vn --> Vn: stale save refused (409)
```

### 6.2 Slice S2 - Save limits and switches together (BE, story 003)

One combined call in one unit of work (Suggested, Appendix B point 9); the two Annex D calls stay as thin wrappers. The save carries the `version` read earlier: a stale version is refused (Suggested).

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/admin_api/routers/tenants/limits_router.py` | Extend (same file) | limits_router: put_limits_and_features, put_limits, put_features (put_limits and put_features are Annex D D.4 wrappers over the same service call) | US-PLT02-003 | C-PLT02-03 | ST-PLT02-003-BE-01 |
| `backend/apps/admin_api/schemas/tenants/limits_save_schema.py` | New | LimitsSaveSchema: validate_numbers, validate_features | US-PLT02-003 | C-PLT02-03 | ST-PLT02-003-BE-02 |
| `backend/apps/admin_api/dependencies/platform_role_dependency.py` | Reuse (EPIC-PLT-01) - wire and test | platform_role_dependency: require_super_admin (behaviour test only: View-only Support, tenant roles and no session refused with an audit entry) | US-PLT02-003 | C-PLT02-03 | ST-PLT02-003-BE-03 |
| `backend/libs/tenants/services/limits_service.py` | Extend (same file as S1) | LimitsService: save_limits_and_features, load_editable_tenant, compare_version | US-PLT02-003 | C-PLT02-03 | ST-PLT02-003-BE-04 |
| `backend/libs/tenants/repositories/tenant_limits/` | Extend (same folder) | TenantLimitsRepository: update_if_version (compare-and-set on version, raises StaleVersionException) | US-PLT02-003 | C-PLT02-03 | ST-PLT02-003-BE-05 |
| `backend/libs/tenants/errors/stale_version_exception.py` | New | StaleVersionException | US-PLT02-003 | C-PLT02-03 | ST-PLT02-003-BE-06 |
| `backend/libs/tenants/models/tenant_limits_model.py` | Extend (file made by EPIC-PLT-01) | TenantLimitsModel: version | US-PLT02-003 | C-PLT02-03 | ST-PLT02-003-BE-07 |
| `backend/migrations/versions/{rev}_plt02_limits_version.py` | New (Alembic, additive) | upgrade: add tenant_limits.version int not null default 1 | US-PLT02-003 | C-PLT02-03 | ST-PLT02-003-BE-08 |
| `backend/tests/api/test_limits_save_api.py` | New | test_save_ok, test_save_rollback_forced_failure, test_save_stale_version_409, test_save_validation_names_field, test_save_refused_for_non_super_admin, test_save_offboarded_404 | US-PLT02-003 | C-PLT02-03 | ST-PLT02-003-BE-09 |

**Steps: LimitsService.save_limits_and_features (US-PLT02-003)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | Guard: only a Platform Super Administrator passes; any other caller is refused and an audit entry is written (control step for AC-SEC-PLT-06-01). | platform_role_dependency.require_super_admin, RolePermissionPolicy.authorize, AuditService.record_event |
| 2 | Schema: every number whole and positive within the range, only known switches, true or false (control step for AC-SEC-PLT-06-02). Refuse naming the field. | LimitsSaveSchema.validate_numbers, LimitsSaveSchema.validate_features |
| 3 | Load the tenant; refuse an unknown or Offboarded tenant; a Suspended one is allowed (Suggested, point 10) (control step for AC-SEC-PLT-06-03). | LimitsService.load_editable_tenant, TenantRepository.get_by_id |
| 4 | Open one unit of work. Compare the posted version with the stored one while writing; a difference raises StaleVersionException (control step for AC-SEC-PLT-06-07). | UnitOfWork.run (EPIC-SEC-01), TenantLimitsRepository.update_if_version, LimitsService.compare_version |
| 5 | In the same unit of work replace the switches and write the audit entry with old and new values; a failure anywhere undoes both parts (control step for AC-SEC-PLT-06-08). | TenantFeaturesRepository.replace_all, LimitsChangeService.record_change |
| 6 | After the commit ask for the cache refresh (slice S3) and answer with the saved values, the new version and applied_from. | LimitsChangeService.refresh_after_commit, LimitsPresenter.present |

**Save and apply (key flow)**

```mermaid
sequenceDiagram
    participant UI as TenantLimitsPage
    participant R as limits_router
    participant G as platform_role_dependency
    participant S as LimitsService
    participant U as UnitOfWork
    participant C as LimitsChangeService
    UI->>R: PUT limits-and-features (values, version)
    R->>G: require_super_admin
    G-->>R: ok or 403 plus audit entry
    R->>S: save_limits_and_features
    S->>U: run
    U->>U: update_if_version, replace_all, record_change
    U-->>S: commit or rollback
    S->>C: refresh_after_commit
    S-->>R: saved values, version, applied_from
    R-->>UI: 200 or 400, 403, 404, 409
```

### 6.3 Slice S3 - A saved change applies from the next request (BE, stories 004, 005, 006, 007)

Enforcement lives on the device API; this epic gives it one reader of the limits. The library `tenants` cannot import `cache` or `access` upwards, and `cache` cannot import `tenants`: so the rate limiter gets the number through a thin dependency of `recognition_api` that calls `EffectiveLimitService`. If the lookup fails the call is refused (AC-SEC-PLT-06-09).

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/tenants/services/limits_change_service.py` | New | LimitsChangeService: record_change, refresh_after_commit | US-PLT02-004 | - | ST-PLT02-004-BE-01 |
| `backend/libs/tenants/ports/limits_cache_port.py` | New | LimitsCachePort: invalidate (Protocol; adapter in the app wiring) | US-PLT02-004 | - | ST-PLT02-004-BE-02 |
| `backend/apps/admin_api/dependencies/limits_wiring_dependency.py` | New | limits_wiring_dependency: build_limits_service, LimitsCacheAdapter.invalidate (adapter calls KeyCacheService of libs/cache) | US-PLT02-004 | - | ST-PLT02-004-BE-03 |
| `backend/libs/audit/services/audit_service.py` | Reuse (EPIC-SEC-01) - call and test | AuditService: record_event (no new code; behaviour test: entry with who, what, when, tenant, old and new values, result) | US-PLT02-004 | - | ST-PLT02-004-BE-04 |
| `backend/tests/api/test_limits_apply_api.py` | New | test_first_request_after_save_sees_new_value, test_audit_entry_has_old_and_new | US-PLT02-004 | - | ST-PLT02-004-BE-05 |
| `backend/libs/tenants/services/effective_limit_service.py` | New | EffectiveLimitService: rate_limit_for, allowance_for | US-PLT02-005 | - | ST-PLT02-005-BE-01 |
| `backend/libs/tenants/ports/limits_reader_port.py` | New | LimitsReaderPort: rate_limit_for, allowance_for (Protocol for EPIC-API-05) | US-PLT02-005 | - | ST-PLT02-005-BE-02 |
| `backend/libs/tenants/enums/limit_reply_code_enum.py` | New | LimitReplyCode: RATE_LIMIT_EXCEEDED, ALLOWANCE_EXCEEDED, FEATURE_NOT_ENABLED (the one place the codes are read (TBD-PLT02-01)) | US-PLT02-005 | - | ST-PLT02-005-BE-03 |
| `backend/libs/tenants/errors/limit_check_failed_exception.py` | New | LimitCheckFailedException | US-PLT02-005 | - | ST-PLT02-005-BE-04 |
| `backend/apps/recognition_api/dependencies/limits_reader_dependency.py` | New | limits_reader_dependency: read_effective_limit (fails closed) | US-PLT02-005 | - | ST-PLT02-005-BE-05 |
| `backend/apps/recognition_api/dependencies/rate_limit_dependency.py` | Reuse (EPIC-SEC-01, EPIC-API-05) - wire and test | rate_limit_dependency: apply_limit, set_limit_headers (headers carry only this key's limit, remaining, retry hint) | US-PLT02-005 | - | ST-PLT02-005-BE-06 |
| `backend/libs/cache/services/rate_limit_service.py` | Reuse (EPIC-SEC-01) | RateLimitService: check (count per key per minute; fail closed) | US-PLT02-005 | - | ST-PLT02-005-BE-07 |
| `backend/tests/api/test_rate_limit_api.py` | New | test_n_plus_one_is_429, test_headers_on_every_reply, test_tenant_b_not_slowed, test_counter_store_down_refuses | US-PLT02-005 | - | ST-PLT02-005-BE-08 |
| `backend/libs/tenants/services/allowance_service.py` | New | AllowanceService: is_exhausted, decide | US-PLT02-006 | - | ST-PLT02-006-BE-01 |
| `backend/config/limits.py` | New (structure 2.3 names limits) | LimitsSettings: allowance_enforcement, default_rate_limit_rpm (allowance_enforcement is stop or warn; default per Appendix B point 3) | US-PLT02-006 | - | ST-PLT02-006-BE-02 |
| `backend/libs/usage/services/usage_counter_service.py` | Reuse (EPIC-PLT-03, EPIC-API-02) | UsageCounterService: month_total (read only; stand-in rows in test data until the owner exists) | US-PLT02-006 | - | ST-PLT02-006-BE-03 |
| `backend/tests/api/test_allowance_api.py` | New | test_refused_when_used_up_in_stop_mode, test_warn_mode_lets_check_pass, test_lowered_allowance_refuses_next | US-PLT02-006 | - | ST-PLT02-006-BE-04 |
| `backend/libs/tenants/services/feature_check_service.py` | New | FeatureCheckService: is_enabled, require_enabled | US-PLT02-007 | - | ST-PLT02-007-BE-01 |
| `backend/libs/tenants/ports/feature_gate_port.py` | New | FeatureGatePort: is_enabled, require_enabled (Protocol for EPIC-API-03) | US-PLT02-007 | - | ST-PLT02-007-BE-02 |
| `backend/libs/tenants/errors/feature_not_enabled_exception.py` | New | FeatureNotEnabledException (code FEATURE_NOT_ENABLED is suggested (TBD-PLT02-07)) | US-PLT02-007 | - | ST-PLT02-007-BE-03 |
| `backend/tests/api/test_feature_check_api.py` | New | test_switch_off_refuses, test_body_flag_ignored, test_switch_on_after_save | US-PLT02-007 | - | ST-PLT02-007-BE-04 |

**Steps: EffectiveLimitService.rate_limit_for (US-PLT02-005)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | The tenant comes from the verified key, never from the body. | TenantScopeService.resolve_tenant (EPIC-SEC-01) |
| 2 | Read the tenant's requests_per_minute (default 600 when absent, Annex D.1). | TenantLimitsRepository.get, LimitsSettings.default_rate_limit_rpm |
| 3 | If the key carries its own lower value, use the lower; the tenant value is the ceiling (assumed, TBD-PLT02-08). | EffectiveLimitService.rate_limit_for |
| 4 | Any error in the lookup raises LimitCheckFailedException; the dependency refuses with the standard error (control step for AC-SEC-PLT-06-09). | limits_reader_dependency.read_effective_limit |
| 5 | RateLimitService counts the call for this key and this minute; over the limit gives 429 with the code from LimitReplyCode (control step for AC-SEC-PLT-06-04). | RateLimitService.check, rate_limit_dependency.set_limit_headers |

**Steps: AllowanceService.decide and FeatureCheckService.require_enabled (US-PLT02-006, 007)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | The pipeline asks with the tenant, the used count of this month and the capability it is about to run. | libs/pipeline (EPIC-API-02, EPIC-API-03) |
| 2 | Allowance: compare used with monthly_allowance; at or above gives the refusal when allowance_enforcement is stop, only a flag when it is warn. | AllowanceService.is_exhausted, LimitsSettings.allowance_enforcement |
| 3 | Switch: read the tenant's row for the capability; no row means the default (off, Suggested); off raises FeatureNotEnabledException (control step for AC-SEC-PLT-06-05). | FeatureCheckService.require_enabled, TenantFeaturesRepository.list_for_tenant |
| 4 | A capability flag in the request body is never read; only the server row decides. | FeatureCheckService.is_enabled |

**A call over the limit, with the counter store down (fail closed)**

```mermaid
sequenceDiagram
    participant T as Terminal
    participant D as rate_limit_dependency
    participant L as limits_reader_dependency
    participant E as EffectiveLimitService
    participant R as RateLimitService
    T->>D: call with key
    D->>L: read_effective_limit
    L->>E: rate_limit_for
    E-->>L: N
    D->>R: check (key, N)
    alt store down or lookup error
        R-->>D: error
        D-->>T: standard error, call refused
    else over N
        D-->>T: 429 plus limit, remaining, retry hint
    else within N
        D-->>T: call continues, headers added
    end
```

### 6.4 Slice S4 - Daily 80% warning (BE, story 008)

Job J3 of the scheduler. The rule sits in a policy; the job only loops. One warning per tenant per month, kept in a small table so a second run does nothing. The channel (console flag, e-mail, both) is open (TBD-PLT02-05): the default writes the flag only.

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/scheduler/tasks/allowance_warning_task.py` | New (name from structure 2.3; the epic said allowance_alert_task.py) | allowance_warning_task: run | US-PLT02-008 | - | ST-PLT02-008-BE-01 |
| `backend/libs/tenants/services/allowance_warning_service.py` | New | AllowanceWarningService: evaluate_all, warn_tenant, notify_tenant_admins | US-PLT02-008 | - | ST-PLT02-008-BE-02 |
| `backend/libs/tenants/policies/allowance_warning_policy.py` | New (named in structure) | AllowanceWarningPolicy: is_near, should_warn (80% rule in one place; PLT-03 and TEN-01 reuse is_near) | US-PLT02-008 | - | ST-PLT02-008-BE-03 |
| `backend/libs/tenants/ports/warning_notifier_port.py` | New | WarningNotifierPort: notify | US-PLT02-008 | - | ST-PLT02-008-BE-04 |
| `backend/libs/tenants/ports/tenant_admin_contact_port.py` | New | TenantAdminContactPort: admin_contacts (tenants and accounts are peers, so a port) | US-PLT02-008 | - | ST-PLT02-008-BE-05 |
| `backend/libs/tenants/services/console_flag_notifier_service.py` | New (stand-in for the e-mail channel) | ConsoleFlagNotifier: notify (flag only; the dashboard shows it) | US-PLT02-008 | - | ST-PLT02-008-BE-06 |
| `backend/apps/scheduler/utils/tenant_admin_contact_util.py` | New | TenantAdminContactAdapter: admin_contacts (reads libs/accounts; only that tenant's administrators) | US-PLT02-008 | - | ST-PLT02-008-BE-07 |
| `backend/libs/tenants/repositories/allowance_warning/` | New | AllowanceWarningRepository: insert_once, exists_for_month (contract.py, database.py, __init__.py) | US-PLT02-008 | - | ST-PLT02-008-BE-08 |
| `backend/libs/tenants/models/allowance_warning_model.py` | New | AllowanceWarningModel (unique (tenant_id, month)) | US-PLT02-008 | - | ST-PLT02-008-BE-09 |
| `backend/migrations/versions/{rev}_plt02_allowance_warnings.py` | New (Alembic, additive) | upgrade: create allowance_warnings | US-PLT02-008 | - | ST-PLT02-008-BE-10 |
| `backend/apps/scheduler/main.py` | Extend (skeleton) | main: register_jobs (J3 daily) | US-PLT02-008 | - | ST-PLT02-008-BE-11 |
| `backend/apps/scheduler/tasks/test_allowance_warning_task.py` | New | test_warns_once_per_month, test_resets_next_month, test_only_that_tenants_admins, test_lowered_allowance_warns_next_run | US-PLT02-008 | - | ST-PLT02-008-BE-12 |

**Steps: AllowanceWarningService.evaluate_all (US-PLT02-008)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | Once a day read each active tenant's limits and its used count of this month. | TenantLimitsRepository.get, UsageCounterService.month_total |
| 2 | Apply the 80% rule; a tenant without an allowance is skipped. | AllowanceWarningPolicy.should_warn |
| 3 | Insert the month's flag once; if it already exists nothing more happens (one warning per month). | AllowanceWarningRepository.insert_once |
| 4 | Notify only the administrators of this tenant, with this tenant's figures only (control step for AC-SEC-PLT-06-10). | AllowanceWarningService.notify_tenant_admins, TenantAdminContactPort.admin_contacts, WarningNotifierPort.notify |
| 5 | Write the audit entry; when the month changes the new month has no flag, so a new warning can come. | AuditService.record_event |

**Warning flag of one tenant**

```mermaid
stateDiagram-v2
    [*] --> None
    None --> Raised: 80% reached, once per month
    Raised --> Raised: later runs in the month do nothing
    Raised --> None: month changes
```

**Daily job J3**

```mermaid
sequenceDiagram
    participant J as allowance_warning_task
    participant S as AllowanceWarningService
    participant P as AllowanceWarningPolicy
    participant U as UsageCounterService
    participant N as WarningNotifierPort
    J->>S: evaluate_all
    loop each active tenant
        S->>U: month_total
        S->>P: should_warn
        alt near and not yet warned
            S->>N: notify (that tenant only)
        end
    end
```

### 6.5 Slice S5 - Screen PLT-06 Tenant Limits and Features (FE, stories 009 and 010)

HF page `HF-PLT-06-tenant-limits-and-features.html`, states `main`, `unsaved-changes`, `saved`. Components are in `features/tenants/components/<Name>/` with `Name.tsx` and `index.ts` (F2). Server data goes through hooks and one service (F8). Hidden Save is a convenience only; the server refusal is the control.

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `frontend/src/app/(platform)/tenants/tenantlimits/[tenantId]/page.tsx` | New (named in structure 2.2) | page: default export renders TenantLimitsRoute | US-PLT02-009 | C-PLT02-01 | ST-PLT02-009-FE-01 |
| `frontend/src/app/(platform)/tenants/tenantlimits/page.tsx` | New (Suggested: menu address with no tenant yet) | page: default export renders TenantLimitsRoute | US-PLT02-009 | C-PLT02-02 | ST-PLT02-009-FE-02 |
| `frontend/src/constants/addressMap.ts` | Extend (file made by the first front-end epic, EPIC-LGN-01) | ROUTES: tenantLimits, tenantLimitsFor | US-PLT02-009 | - | ST-PLT02-009-FE-03 |
| `frontend/src/features/tenants/components/TenantLimitsRoute/TenantLimitsRoute.tsx` | New | TenantLimitsRoute: render | US-PLT02-009 | C-PLT02-01 | ST-PLT02-009-FE-04 |
| `frontend/src/features/tenants/components/TenantLimitsPage/TenantLimitsPage.tsx` | New (named in structure 4.3) | TenantLimitsPage: render, canEdit (HF blocks page-head, card, alerts; canEdit is from the session role) | US-PLT02-009 | C-PLT02-01 | ST-PLT02-009-FE-05 |
| `frontend/src/features/tenants/components/TenantPicker/TenantPicker.tsx` | New | TenantPicker: render, onChoose (HF select with hint text) | US-PLT02-009 | C-PLT02-02 | ST-PLT02-009-FE-06 |
| `frontend/src/features/tenants/components/LimitsStatusBanners/LimitsStatusBanners.tsx` | New | LimitsStatusBanners: renderReadOnly, renderError (HF alert info and alert warning) | US-PLT02-009 | - | ST-PLT02-009-FE-07 |
| `frontend/src/features/tenants/hooks/useTenantLimits.ts` | New | useTenantLimits: query | US-PLT02-009 | C-PLT02-01 | ST-PLT02-009-FE-08 |
| `frontend/src/features/tenants/hooks/useTenantPicker.ts` | New | useTenantPicker: query | US-PLT02-009 | C-PLT02-02 | ST-PLT02-009-FE-09 |
| `frontend/src/features/tenants/hooks/tenants.keys.ts` | Extend (file made by EPIC-PLT-01) | tenantKeys: limits, picker | US-PLT02-009 | - | ST-PLT02-009-FE-10 |
| `frontend/src/features/tenants/services/limits.service.ts` | New (the epic said tenants.service.ts; a second file keeps both small) | limitsService: getLimits, getPicker | US-PLT02-009 | C-PLT02-01 | ST-PLT02-009-FE-11 |
| `frontend/src/features/tenants/types/limits.types.ts` | New | LimitsView, PickerItem, FeatureState | US-PLT02-009 | - | ST-PLT02-009-FE-12 |
| `frontend/src/features/tenants/constants/limits.constants.ts` | New | LIMITS_TEXT: HF wording (hints, 80% line, read-only note) | US-PLT02-009 | - | ST-PLT02-009-FE-13 |
| `frontend/tests/e2e/tenant-limits-open.spec.ts` | New | open from list, open from menu with picker, view-only read | US-PLT02-009 | C-PLT02-01 | ST-PLT02-009-FE-14 |
| `frontend/src/features/tenants/components/LimitsForm/LimitsForm.tsx` | New | LimitsForm: render, onSave, onCancel (react-hook-form with limitsSchema; HF fields rpm and allow, buttons Save and apply, Cancel) | US-PLT02-010 | C-PLT02-03 | ST-PLT02-010-FE-01 |
| `frontend/src/features/tenants/components/CapabilitySwitches/CapabilitySwitches.tsx` | New | CapabilitySwitches: render (HF switches cInfra and cLive) | US-PLT02-010 | C-PLT02-03 | ST-PLT02-010-FE-02 |
| `frontend/src/components/ui/Switch/Switch.tsx` | New (shared ui, first needed here) | Switch: render | US-PLT02-010 | - | ST-PLT02-010-FE-03 |
| `frontend/src/features/tenants/components/LimitsStatusBanners/LimitsStatusBanners.tsx` | Extend (same file as above) | LimitsStatusBanners: renderUnsaved, renderSaved, renderStale (HF alert warning and alert success) | US-PLT02-010 | - | ST-PLT02-010-FE-04 |
| `frontend/src/features/tenants/schemas/limitsSchema.ts` | New | limitsSchema: parse | US-PLT02-010 | C-PLT02-03 | ST-PLT02-010-FE-05 |
| `frontend/src/features/tenants/hooks/useLimitsForm.ts` | New | useLimitsForm: isDirty, reset | US-PLT02-010 | - | ST-PLT02-010-FE-06 |
| `frontend/src/features/tenants/hooks/useSaveLimits.ts` | New | useSaveLimits: mutate (disables Save while the call runs) | US-PLT02-010 | C-PLT02-03 | ST-PLT02-010-FE-07 |
| `frontend/src/features/tenants/services/limits.service.ts` | Extend (same file) | limitsService: saveLimitsAndFeatures | US-PLT02-010 | C-PLT02-03 | ST-PLT02-010-FE-08 |
| `frontend/tests/e2e/tenant-limits-save.spec.ts` | New | unsaved banner, cancel, save, stale reload, server field message | US-PLT02-010 | C-PLT02-03 | ST-PLT02-010-FE-09 |
| `frontend/tests/ux/tenant-limits.ux.spec.ts` | New | UX-PLT-06-main, UX-PLT-06-unsaved-changes, UX-PLT-06-saved (and read-only variant) | US-PLT02-010 | - | ST-PLT02-010-FE-10 |
| `frontend/tests/visual/tenant-limits.visual.spec.ts` | New | compare the three states with the HF page | US-PLT02-010 | - | ST-PLT02-010-FE-11 |

**Steps: TenantLimitsPage states (US-PLT02-009, 010)**

| Step | What happens | Depends on (Class.method) |
|---|---|---|
| 1 | Menu entry: no tenant id, show TenantPicker and an empty form; a Tenant List row opens the page for that tenant. | TenantLimitsRoute.render, useTenantPicker.query |
| 2 | Load the tenant's values; keep the `version` in form state. | useTenantLimits.query, limitsService.getLimits |
| 3 | Super Administrator: fields editable; other roles: fields disabled, Save hidden, read-only note shown. | TenantLimitsPage.canEdit, LimitsStatusBanners.renderReadOnly |
| 4 | An edit shows 'You have unsaved changes'; Cancel restores the saved values. | useLimitsForm.isDirty, useLimitsForm.reset, LimitsStatusBanners.renderUnsaved |
| 5 | Save and apply: check with limitsSchema, send once (button disabled), then show 'Saved, applied at once' or the server message under the field; stale version shows the reload message. | limitsSchema.parse, useSaveLimits.mutate, LimitsStatusBanners.renderSaved, LimitsStatusBanners.renderStale |

**Page states of PLT-06**

```mermaid
stateDiagram-v2
    [*] --> ChooseTenant: opened from the menu
    [*] --> Loaded: opened from the Tenant List
    ChooseTenant --> Loaded: tenant chosen
    Loaded --> Unsaved: a value edited
    Unsaved --> Loaded: Cancel
    Unsaved --> Saving: Save and apply
    Saving --> Saved: 200
    Saving --> Unsaved: 400 or 409 shown
    Saved --> Unsaved: another edit
    Loaded --> ReadOnly: View-only Support
```

### 6.6 Slice S6 - End to end and test packs (INT, stories 011 and 012)

No product code. The chain runs on stand-ins for EPIC-API-05, EPIC-API-03 and EPIC-TEN-01 until they exist, and is repeated on the real parts. The packs carry no build hours.

| File (repo path under source-code/) | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/tests/api/limits_chain_fakes.py` | New | FakeDeviceApi, FakeLivenessCaller, FakeDashboardReader (stand-ins; the code is read from LimitReplyCode) | US-PLT02-011 | - | ST-PLT02-011-IN-01 |
| `backend/tests/api/test_limits_chain_api.py` | New | test_limit_429_and_headers, test_switch_off_refused, test_80_percent_flag_and_overview | US-PLT02-011 | - | ST-PLT02-011-IN-02 |
| `frontend/tests/e2e/tenant-limits-chain.spec.ts` | New | save a low limit in the screen, then call the API | US-PLT02-011 | - | ST-PLT02-011-IN-03 |
| `backend/tests/security/test_limits_controls.py` | New | one test per AC-SEC-PLT-06-nn (see section 10) | US-PLT02-012 | - | ST-PLT02-012-IN-01 |
| `backend/tests/security/test_limit_fail_closed.py` | New | test_counter_store_down_refuses, test_permission_lookup_error_refuses | US-PLT02-012 | - | ST-PLT02-012-IN-02 |
| `backend/tests/load/test_limits_isolation.py` | New | test_tenant_a_overload_does_not_slow_b, test_default_600_vs_planning_load | US-PLT02-012 | - | ST-PLT02-012-IN-03 |

## 7. Contract ownership

Contract tables are in the stories and are not repeated. Each contract has one owner.

| Contract | Method and path | Owner story | Used by | Owner epic |
|---|---|---|---|---|
| C-PLT02-01 | GET /admin/v1/tenants/{tenant_id} | US-PLT02-001 | US-PLT02-009 | EPIC-PLT-02 (owned here) |
| C-PLT02-02 | GET /admin/v1/tenants/picker (path suggested) | US-PLT02-002 | US-PLT02-009 | EPIC-PLT-02 (owned here) |
| C-PLT02-03 | PUT /admin/v1/tenants/{tenant_id}/limits-and-features (path suggested) | US-PLT02-003 | US-PLT02-010 | EPIC-PLT-02 (owned here) |

Reference-only items: the 429 reply with headers of FR-003.2 is owned by EPIC-API-05 (no C- id yet); the stand-in is `FakeDeviceApi` in `limits_chain_fakes.py`. The Tenant List row action Limits is owned by EPIC-PLT-01 and only links here. Annex D wrappers `PUT /tenants/{id}/limits` and `/features` belong to C-PLT02-03.

## 7a. Security controls (OWASP control table)

The secure coding baseline. Codes are an internal tag; this is not a compliance claim. Reuse rows name the platform class and EPIC-SEC-01 as its source.

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | Only a Platform Super Administrator may change limits; any other caller is refused on the server and the refusal is written to the audit log | US-PLT02-003, C-PLT02-03 | platform_role_dependency.require_super_admin | ST-PLT02-003-BE-03 | AC-SEC-PLT-06-01 | Reuse platform_role_dependency (EPIC-PLT-01) over RolePermissionPolicy (EPIC-SEC-01) |
| A01 | The Save button is hidden for other roles; this is only a convenience, the server refusal is the control | US-PLT02-009 | TenantLimitsPage.canEdit | ST-PLT02-009-FE-05 | AC-SEC-PLT-06-01 | New |
| A01 | Unknown or Offboarded tenant identifier: standard not-found, nothing changes | US-PLT02-003 | LimitsService.load_editable_tenant | ST-PLT02-003-BE-04 | AC-SEC-PLT-06-03 | New |
| A01 | A capability switched off is refused on the server whatever the body or route says; a tenant cannot switch a capability on for itself | US-PLT02-007 | FeatureCheckService.require_enabled | ST-PLT02-007-BE-01 | AC-SEC-PLT-06-05 | New |
| A01 | A warning goes only to that tenant's administrators and shows only that tenant's figures | US-PLT02-008 | AllowanceWarningService.notify_tenant_admins | ST-PLT02-008-BE-02 | AC-SEC-PLT-06-10 | New |
| A02 | Contact addresses of tenant administrators are used only for that tenant's warning and never written to a log or another tenant's reply | US-PLT02-008 | TenantAdminContactAdapter.admin_contacts | ST-PLT02-008-BE-07 | AC-SEC-PLT-06-10 | New (adapter); logging masks by Logging filter (EPIC-SEC-01) |
| A03 | Every limit, allowance and switch is checked for type and range on the server; the field is named; nothing is saved | US-PLT02-003, C-PLT02-03 | LimitsSaveSchema.validate_numbers | ST-PLT02-003-BE-02 | AC-SEC-PLT-06-02 | New - follows Request schemas (EPIC-SEC-01) |
| A03 | The page checks the same rules before sending and shows the server message under the field | US-PLT02-010 | limitsSchema.parse | ST-PLT02-010-FE-05 | AC-SEC-PLT-06-02 | New |
| A04 | A call over the limit is refused with 429; the reply carries only this key's limit, remaining quota and retry hint | US-PLT02-005 | RateLimitService.check | ST-PLT02-005-BE-07 | AC-SEC-PLT-06-04 | Reuse RateLimitService (EPIC-SEC-01) |
| A04 | A save with an old version is refused so two administrators never overwrite each other silently | US-PLT02-003 | TenantLimitsRepository.update_if_version | ST-PLT02-003-BE-05 | AC-SEC-PLT-06-07 | New |
| A04 | The page shows a reload message on a stale save instead of overwriting | US-PLT02-010 | LimitsStatusBanners.renderStale | ST-PLT02-010-FE-04 | AC-SEC-PLT-06-07 | New |
| A04 | Limits and switches are saved in one unit of work; a failure leaves both unchanged | US-PLT02-003 | LimitsService.save_limits_and_features | ST-PLT02-003-BE-04 | AC-SEC-PLT-06-08 | New - uses UnitOfWork (EPIC-SEC-01) |
| A04 | The page sends one request and shows the standard error when the save fails | US-PLT02-010 | useSaveLimits.mutate | ST-PLT02-010-FE-07 | AC-SEC-PLT-06-08 | New |
| A04 | A failed limit lookup or counter store refuses the call and never allows it without a limit | US-PLT02-005 | limits_reader_dependency.read_effective_limit | ST-PLT02-005-BE-05 | AC-SEC-PLT-06-09 | New |
| A05 | Over-limit reply headers hold only limit, remaining and retry hint; no internal detail or other tenant's figure | US-PLT02-005 | rate_limit_dependency.set_limit_headers | ST-PLT02-005-BE-06 | AC-SEC-PLT-06-04 | Reuse rate_limit_dependency (EPIC-SEC-01, EPIC-API-05) |
| A06 | N/A | - | N/A | - | - | No library is added by this epic; dependency audit and lock files are EPIC-SEC-01 (AC-SEC-PLT-31 to 33) |
| A07 | N/A | - | N/A | - | - | No sign-in or session logic here; the platform session guard is EPIC-LGN-01 and EPIC-SEC-01 |
| A08 | N/A | - | N/A | - | - | No file, update or outside data enters; the append-only audit chain is EPIC-SEC-01 (AC-SEC-PLT-45) |
| A09 | Each change of limits or switches is recorded with who, what, when, tenant, old and new values and result; the entry cannot be changed unseen | US-PLT02-004 | LimitsChangeService.record_change | ST-PLT02-004-BE-01 | AC-SEC-PLT-06-06 | New - writes through AuditService (EPIC-SEC-01) |
| A09 | The new value is in force from the next request, and the first request after a save is tested to see it | US-PLT02-004 | LimitsChangeService.refresh_after_commit | ST-PLT02-004-BE-01 | AC-SEC-PLT-06-06 | New |
| A10 | N/A | - | N/A | - | - | No call to an address chosen by a user; the warning e-mail channel is open (TBD-PLT02-05) and, if chosen, uses the shared outside-call client (AC-SEC-PLT-52, 53) |

Wording note: every row is a control of the secure coding baseline built into the code. Controls built ahead of a change request keep the CR-baseline mark of the epic.

## 8. Integration and Dependencies

### 8.1 What this epic needs from others

| Needs | From | Status | Where used | How reached (port) | Stand-in until it exists |
|---|---|---|---|---|---|
| Platform guards, audit writer, unit of work, standard error body | EPIC-SEC-01, EPIC-LGN-01, EPIC-PLT-01 | INTERNAL-CONFIRMED | S1 to S4 | Direct reuse through each library door | Fakes in tests; no product stand-in |
| 429 reply code and headers on the device API (TBD-PLT02-01) | EPIC-API-05 | INTERNAL-TBD-Future | S3 | `LimitsReaderPort` (rate_limit_for, allowance_for) and `LimitReplyCode` | `FakeDeviceApi` in `limits_chain_fakes.py`; code RATE_LIMIT_EXCEEDED read from one enum |
| Capability steps that read the switches (TBD-PLT02-06, 07) | EPIC-API-03 | INTERNAL-TBD-Future | S3 | `FeatureGatePort` (is_enabled, require_enabled) | `FakeLivenessCaller`; code FEATURE_NOT_ENABLED is suggested |
| Monthly usage counts (TBD-PLT02-03, 04) | EPIC-PLT-03, EPIC-API-02 | INTERNAL-TBD-Future | S3, S4 | `UsageCounterService.month_total` (read) | Rows seeded in `usage_monthly` by test data |
| Warning panel and near-allowance list (TBD-PLT02-05) | EPIC-TEN-01, EPIC-PLT-03 | INTERNAL-TBD-Future | S4 | `WarningNotifierPort` and the `allowance_warnings` table, read by those epics | `ConsoleFlagNotifier` writes the flag only; `FakeDashboardReader` in tests |
| E-mail to tenant administrators (INT-04) | EPIC-LGN-01 e-mail sender, EPIC-SEC-01 outside-call client | EXTERNAL-CONFIRMED | S4 | `WarningNotifierPort` (e-mail adapter later) | Console flag only |
| Administrator contacts of a tenant | EPIC-LGN-01 / libs/accounts | INTERNAL-CONFIRMED | S4 | `TenantAdminContactPort` | Fixed list in test |
| Cache refresh of limits (TBD-PLT02-15) | EPIC-SEC-01 KeyCacheService, EPIC-API-05 | INTERNAL-TBD-Future | S3 | `LimitsCachePort.invalidate` | No cache: the reader reads the table every request (always correct, slower) |

### 8.2 What other epics need from this one

| Epic | Needs | Provided by |
|---|---|---|
| EPIC-API-05, EPIC-SEC-01 | The tenant's request limit, and the reply codes | `EffectiveLimitService.rate_limit_for` via `LimitsReaderPort`; `LimitReplyCode` |
| EPIC-API-02, EPIC-API-03 | Allowance decision; capability switches | `AllowanceService.decide`; `FeatureCheckService.require_enabled` via `FeatureGatePort` |
| EPIC-PLT-03, EPIC-TEN-01, EPIC-TEN-08 | The one 80% rule and the month's warning flag | `AllowanceWarningPolicy.is_near`; `AllowanceWarningRepository.exists_for_month` |
| EPIC-PLT-01 | A target for the Limits row action and the Review limits button | Route `/tenants/tenantlimits/{tenantId}` in `ROUTES.tenantLimitsFor` |
| EPIC-PLT-04 | Limit changes in the platform audit record | Entries from `LimitsChangeService.record_change` |

### 8.3 Risks

| Risk | Effect | Handling in this design |
|---|---|---|
| Default 600 per minute is below the 15 to 25 checks a second planning load (900 to 1,500 a minute) | Genuine checks refused | Test pack `test_default_600_vs_planning_load` reports it; default is a setting (TBD-PLT02-02) |
| Meaning of allowance (check or photo) open | Wrong refusals | Rule built behind `allowance_enforcement`; counted by the owner of usage (TBD-PLT02-03, 04) |
| Effort of shared controls may exceed the estimate | Change request | Controls tagged CR-baseline in the epic stay marked (baseline G-1) |

### 8.4 References to open decisions (TBD) and what the design does meanwhile

| Reference | Decision pending | Design meanwhile |
|---|---|---|
| TBD-PLT02-01 | Reply code RATE_LIMIT_EXCEEDED or RATE_LIMITED | One enum `LimitReplyCode`; default RATE_LIMIT_EXCEEDED |
| TBD-PLT02-02 | Defaults and allowed range of the limits | Range checks read from `LimitsSettings`; default 600; range {blue}1 to 100000 per minute (Suggested){/blue} |
| TBD-PLT02-03 | Stop at 100% or warn only | `allowance_enforcement` setting; story 006 is built behind it |
| TBD-PLT02-04 | What counts toward the allowance | `AllowanceService` takes the count from the usage owner; one check counts once (P-D6) |
| TBD-PLT02-05 | How the tenant administrator is warned | Console flag by default; e-mail adapter behind `WarningNotifierPort` |
| TBD-PLT02-06 | List of optional capabilities and defaults | `Feature` enum has two members; absent row means off |
| TBD-PLT02-07 | Reply for a switched-off capability | `FEATURE_NOT_ENABLED` in `LimitReplyCode` |
| TBD-PLT02-08 | Tenant limit or key limit | Tenant limit is the ceiling; the lower value wins |
| TBD-PLT02-10 | Change limits of a Suspended tenant | Read allowed; change allowed for Suspended, refused for Offboarded |
| TBD-PLT02-13 | Prompt before leaving with unsaved changes | Discard as the HF page says; a prompt is an add-on in `LimitsForm` |
| TBD-PLT02-15 | Time limit of 'applied at once' | Apply from the next request; counters restart at the next minute |

## 9. Build order

By dependency, not by story number. Sprint allocation comes at sprint planning.

| Step | What | Needs first |
|---|---|---|
| 1 | Migration `limits_version` and the `version` column; `tenant_feature_model`, `Feature` enum, feature repository | EPIC-PLT-01 tables and repositories |
| 2 | S1 read routes (001, 002) | Step 1; EPIC-PLT-01 guard and presenter |
| 3 | S2 save in one unit of work (003) | Step 2; UnitOfWork and AuditService (EPIC-SEC-01) |
| 4 | S3 apply: `LimitsChangeService`, `EffectiveLimitService`, ports, reader dependency (004, 005) | Step 3; `RateLimitService` (EPIC-SEC-01) |
| 5 | S3 allowance and feature check (006, 007) | Step 4; usage counts (stand-in rows) |
| 6 | S4 warning table, policy, service, job (008) | Step 5 |
| 7 | S5 screen: ui `Switch`, hooks, service, page, banners (009, 010) | Steps 2 and 3 for the routes; shell and HF stylesheet |
| 8 | S6 chain test and test packs (011, 012) | Steps 1 to 7; repeat on the real EPIC-API-05, API-03, TEN-01 when they exist |

## 10. Test plan summary

The stories carry no separate test-plan field. Counts are taken from the stories' acceptance criteria and from the file tables of section 6; the formula is in the table.

| Type | Tool | How counted | Count | Result folder |
|---|---|---|---|---|
| J | pytest unit (J = back-end unit tests; the letter is kept from the skill, which names Jest) | one test per new or extended method in the file tables (min. 1 each) | 93 | beside the code, test_*.py (G7) |
| P | pytest API (httpx against the app) | one test per functional criterion of a BE story | 14 | backend/tests/api |
| C | contract test against the committed OpenAPI | one per contract this epic owns (reference-only: none here) | 3 | backend/tests/api, docs/openapi |
| S | security (pytest, tests/security) | one per distinct AC-SEC criterion served by a BE or INT story; rows of the OWASP table | 10 | backend/tests/security |
| S-FE | security in the browser (Playwright) | one per AC-SEC criterion row of an FE story | 4 | frontend/tests/e2e |
| V | Vitest unit (front end) | one per new component, hook, schema or service file | 13 | beside the code, Name.test.tsx |
| E | Playwright journey | one per FE story | 2 | frontend/tests/e2e |
| UX | UX state test per HF screen state | one per screen state of stories.json (screens list) | 3 | frontend/tests/ux (+ tests/visual against the HF page) |
| WF/IT | workflow or integration journey | one per INT story (the test packs count here too) | 2 | backend/tests/api, tests/security, tests/load, frontend/tests/e2e |
| O, N, F | dedicated OWASP, negative-case and performance suites | named in the skill; not written yet. `test_limits_isolation.py` is the first performance file | 0 | - |

**Security tests by criterion (S).** One test per row of section 7a; the pack file is `backend/tests/security/test_limits_controls.py` (sub-task ST-PLT02-012-IN-01).

| Criterion | Stories | Test name |
|---|---|---|
| AC-SEC-PLT-06-01 | US-PLT02-003, US-PLT02-009 | test_ac_sec_plt_06_01 |
| AC-SEC-PLT-06-02 | US-PLT02-003, US-PLT02-010 | test_ac_sec_plt_06_02 |
| AC-SEC-PLT-06-03 | US-PLT02-003 | test_ac_sec_plt_06_03 |
| AC-SEC-PLT-06-04 | US-PLT02-005, US-PLT02-012 | test_ac_sec_plt_06_04 |
| AC-SEC-PLT-06-05 | US-PLT02-007 | test_ac_sec_plt_06_05 |
| AC-SEC-PLT-06-06 | US-PLT02-004 | test_ac_sec_plt_06_06 |
| AC-SEC-PLT-06-07 | US-PLT02-003, US-PLT02-010 | test_ac_sec_plt_06_07 |
| AC-SEC-PLT-06-08 | US-PLT02-003, US-PLT02-010 | test_ac_sec_plt_06_08 |
| AC-SEC-PLT-06-09 | US-PLT02-005, US-PLT02-012 | test_ac_sec_plt_06_09 |
| AC-SEC-PLT-06-10 | US-PLT02-008 | test_ac_sec_plt_06_10 |

**UX tests (one per screen state).** UX-PLT-06-main, UX-PLT-06-unsaved-changes, UX-PLT-06-saved, plus the read-only variant of main (View-only Support).

**Journeys.** IT-PLT02-01 limit 429 and headers; IT-PLT02-02 switch off; IT-PLT02-03 80% warning and Overview list (US-PLT02-011); IT-PLT02-04 isolation and fail-closed (US-PLT02-012). The 80% journey and the near-allowance list repeat when EPIC-PLT-03 and EPIC-TEN-01 exist.

## 11. Open points

From Appendix B of the epic (suggested answers in blue) and the design questions met while writing this LLD.

| # | Point (epic Appendix B) | Suggested answer |
|---|---|---|
| 1 | Reply code RATE_LIMIT_EXCEEDED (FRD) or RATE_LIMITED (Annex D.5) | {blue}Use RATE_LIMIT_EXCEEDED; correct Annex D{/blue} |
| 2 | No default or range for the limits; 600 in Annex D, 60 in the demo, 900 to 1,500 a minute needed | {blue}Default 600 as a setting; range 1 to 100,000; check against the planning load{/blue} |
| 3 | Stop at 100% of the allowance or warn only | {blue}Stop at 100%, ABC to confirm; built behind a setting{/blue} |
| 4 | What counts toward the allowance (check or photo) | {blue}One check counts once (P-D6); answer Q-001 and Q-014{/blue} |
| 5 | How the tenant administrator is warned | {blue}Console flag and e-mail, once a month; job runs daily{/blue} |
| 6 | Full list of optional capabilities and defaults | {blue}List every switch in the FRD; default off{/blue} |
| 7 | Reply for a switched-off capability | {blue}Add FEATURE_NOT_ENABLED to Annex D.5{/blue} |
| 8 | Tenant limit or key limit | {blue}Tenant limit is the ceiling; a key may be lower{/blue} |
| 9 | One Save but two Annex D calls | {blue}One combined call in one unit of work; keep the two Annex D calls as wrappers{/blue} |
| 10 | Change limits of a Suspended tenant | {blue}Allow read and change; refuse for Offboarded{/blue} |
| 11 | Allowance lowered below what is used | {blue}Allow; the tenant is over at once{/blue} |
| 12 | Change-history view | {blue}Decide with EPIC-PLT-04 (FR-005.4){/blue} |
| 13 | Prompt before leaving with unsaved changes | {blue}Ask before leaving{/blue} |
| 14 | View-only Support role is not in HLD section 11 or Annex D | {blue}Add the role to both{/blue} |
| 15 | Time limit of 'applied at once' | {blue}From the next request; counters restart at the next minute{/blue} |
| 16 | Id format AC-SEC-PLT-06-nn next to AC-SEC-PLT-nn | {blue}Confirm four blocks for screens; the checker script of the skill needs a one-line change to accept them{/blue} |
| 17 | Baseline gaps G-1 (effort) and G-2 (penetration test wording) | {blue}Project owner decides as in the baseline{/blue} |

**Design questions found while writing this LLD**

| # | Question | Suggested answer |
|---|---|---|
| D1 | `/admin/v1/tenants/picker` and `/admin/v1/tenants/{tenant_id}` can clash | {blue}Register picker first and also validate the identifier format; or rename to `/tenants/selectable`{/blue} |
| D2 | The tenant limits table has no `version` column (HLD A.1) | {blue}Add `version` int with a migration; the other choice is `updated_at`, which can repeat within a second{/blue} |
| D3 | The menu opens the screen with no tenant, but the structure has only `tenantlimits/[tenantId]` | {blue}Add `tenantlimits/page.tsx` and a `ROUTES` entry{/blue} |
| D4 | `tenants` cannot import `accounts`, `cache` or `access` (B3) | {blue}Three ports in `libs/tenants/ports` with adapters in the app; confirm{/blue} |
| D5 | Who builds the shared guard files and ui pieces (EPIC-SEC-01, LGN-01, PLT-01 all name them) | {blue}Build order decides: LGN-01 makes `session_dependency` and the HF port, PLT-01 makes `platform_role_dependency`; adjust when the SEC-01 LLD exists{/blue} |
| D6 | Epic file names differ from the structure (`allowance_alert_task.py`, `limits_schema.py`, `tenants.service.ts`) | {blue}Structure names kept; B8 asks one schema per file{/blue} |

## 12. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the epic LLD, pass 1 (no pseudo-code) | Deepmindz |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.
