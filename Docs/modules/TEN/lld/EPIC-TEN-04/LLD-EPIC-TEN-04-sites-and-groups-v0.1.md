# LLD EPIC-TEN-04 Sites and groups (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the FRD, the HLD or a workflow, or agreed. Paths are relative to `source-code/`. State words: keep (exists, unchanged), extend (exists, we add to it), replace, new.

## 1. Purpose, scope, status

This is the Low-Level Design of **EPIC-TEN-04 Sites and groups**: the Tenant Admin screen TEN-11 (WF-11) where sites and groups are added, renamed, deactivated and activated, and the small internal check that tells the recognition service whether a named group is active and belongs to the caller's tenant. The tenant model is flat: a site and a group are one kind of entry.

| Item | Count or value |
|---|---|
| Stories | 12 (5 back end US-TEN04-001 to 005, 5 front end 006 to 010, 2 integration and test 011 to 012) |
| Contracts | 5 (C-TEN04-01 to C-TEN04-05; C-TEN04-05 is an internal port, not an HTTP call), all owned here; none is reference-only |
| Screens | 1 (TEN-11) with 6 states: main, Add dialog, Rename dialog (no picture), Deactivate dialog, empty list, Viewer; plus a suggested Activate action |
| Slices | 11 (6.1 to 6.11) over one foundation list (6.0) |
| Sub-tasks reserved | 73 (back end 45, front end 23, integration 5) |
| Files in the slice tables | 68 |
| Classes and components named | 45 |
| Security criteria | 11 AC-SEC-TEN-11-nn, all in section 7a |
| Sources and versions | Epic EPIC-TEN-04 v0.1; stories v0.1 (5 Dec 2026); HLD v0.9 (Annex C, D, G); secure coding baseline v0.1; Project Structure v0.2; HF mock-up HF-TEN-11-sites-and-groups.html (5 Dec 2026) |
| Status | Draft v0.1, pass 1 (document only; no pseudo-code files yet) |

**Test-letter note (said once).** The letter **J** means a unit test: pytest for the back end, Vitest for the front end. P is a pytest API test, E a Playwright journey, C a contract check, S a security test, UX a screen-state check.

## 2. Approach in plain words

- **Reuse first.** Guards, validation rules, idempotency, audit, error body, fail-closed rule and no-store headers are EPIC-SEC-01 classes, used by name.

- **One flat entry.** There is one table of entries, `sites`. The identifier a terminal sends as `group_id` is the `site_id` of the entry (suggested, D-01). The `groups` table of Annex C is not used in Phase 1; this closes B-01 as 'flat' and needs an amendment of Annex D and A.3.

- **Thin routers.** `sites_router.py` has route, guard, schema and one service call per handler. The PATCH route has two meanings (rename or state), so a tiny `SitePatchService` chooses.

- **Small classes.** Add, rename and list sit in `SiteService`; the state change in `SiteStateService`; the check for recognition in `GroupStateService`. Rules are in small policy classes (name, limit, transition).

- **One owner per contract.** C-TEN04-01 to 05 are built here. The terminal-facing check route is owned by EPIC-API-02; it calls `GroupStateService.get_group_state`.

- **Fail closed.** The group state check returns `unknown` on any doubt (another tenant's group, a read error); the caller treats everything but `active` as refuse.

- **Effect at once.** No cache of the group state in Phase 1 (the read is by primary key); the port for a cache and its invalidation exist so a Redis adapter can be added without changing callers.

- **Assume, never block.** Other epics are reached through ports with stand-ins (section 8).

## 3. Reuse and change register

Platform items come from EPIC-SEC-01 (its LLD is written in parallel; class names are those of its epic section 9c; method names are placeholders, point D-07).

### 3.1 Platform items (reused, not redesigned)

| Item (platform class) | Epic | Action here | Used by |
|---|---|---|---|
| Session and role guards of the console API; SessionAuthenticationService.authenticate | EPIC-SEC-01 | Reuse | Routes of 6.1 to 6.4 (A01, A07) |
| TenantScopeService.scope_for | EPIC-SEC-01 | Reuse | Repository, group state check |
| RolePermissionPolicy.is_allowed | EPIC-SEC-01 | Reuse; extend with sites.read and sites.write (data only) | ST-TEN04-001-BE-06 |
| IdempotencyService.run_once | EPIC-SEC-01 | Reuse | Add group (AC-SEC-TEN-11-07) |
| UnitOfWork.begin | EPIC-SEC-01 | Reuse | Add, rename, state change |
| AuditService.record | EPIC-SEC-01 | Reuse | Add, rename, state change |
| Fail-closed rule (AC-SEC-PLT-23) and base exception handler | EPIC-SEC-01 | Reuse | GroupStateService |
| Request schema rules, presenter rule, NoStoreMiddleware, log masking | EPIC-SEC-01 | Reuse; route list extended | ST-TEN04-001-BE-07 |
| Row-level security on sites (migration 0006) | EPIC-SEC-01 | Reuse | Second layer under the tenant filter |
| ConfirmWithReason | EPIC-SEC-01 | Not needed (no reason is asked on this page) | - |

### 3.2 Domain items (this epic)

| Item | Exists today (checked with ls, 5 Dec 2026) | Action |
|---|---|---|
| backend/apps/admin_api/routers/workspace/sites_router.py | Yes: skeleton with the router object (prefix /sites) | Extend |
| backend/apps/admin_api/routers/workspace/{keys_router.py, policy_router.py} | Yes: skeletons of other epics | Keep; not touched |
| backend/libs/sites/__init__.py | Yes: empty public door | Extend |
| libs/sites/{services,repositories,models,ports,policies,errors,enums} | No: only `__init__.py` | New folders |
| backend/apps/admin_api/{schemas/workspace,presenters} | No | New folders |
| backend/libs/employees | Skeleton; folders created by EPIC-TEN-02 | One file added here: employee_count_service.py (adapter of EmployeeCountPort) |
| backend/config/ | Yes: empty | New: workspace_limits.py |
| backend/migrations/versions | Yes: empty | New revision 0003_sites (the sites part of Annex C migration 0003) |
| backend/tests/data/{datasets.json,seed_test_data.py} | Yes (`masters` has groups) | Keep; extend the seed (ST-TEN04-011-IN-03) |
| frontend/src/features/sites/{components,hooks,services,schemas,types} | Yes: folders with .gitkeep and `index.ts` (`export {}`) | Extend |
| frontend/src/{app,components,lib,styles,constants} | Yes: empty folders | New files; shared ones first-builder-wins |
| GroupService, GroupRepository, group_model, group_schema (epic 9c) | - | Not created: flat model. SiteService, SiteRepository, SiteModel and site_* schemas replace them (rename recorded here) |
| Group state check in the check pipeline (epic 9c) | - | Built as GroupStateService (libs/sites). The caller in libs/pipeline is EPIC-API-02's work |

## 4. Architecture

### 4.1 Back end

```mermaid
flowchart LR
  UI[Console TEN-11] -->|HTTPS /admin/v1/sites| R[sites_router]
  R --> G[Guards: session, role, tenant, idempotency]
  G --> SS[SiteService]
  G --> SP[SitePatchService]
  SP --> SS
  SP --> ST[SiteStateService]
  SS --> POL[SiteNamePolicy / SiteLimitPolicy]
  ST --> POL2[SiteStatePolicy]
  SS --> REPO[SiteRepository]
  ST --> REPO
  ST --> CACHE[[GroupStateCachePort]]
  SS --> CNT[[EmployeeCountPort]]
  CNT -.adapter.-> EMP[EmployeeCountService in libs/employees]
  SS --> AU[AuditService]
  ST --> AU
  REPO --> DB[(sites)]
  REC[recognition check EPIC-API-02] --> GS[GroupStateService.get_group_state]
  GS --> REPO
  GS --> CACHE
  EMPS[EPIC-TEN-02 and 03] --> GD[GroupDirectoryService]
  GD --> REPO
```

### 4.2 Site or group state (lifecycle)

```mermaid
stateDiagram-v2
  [*] --> active: POST add (audit entry)
  active --> deactivated: PATCH state=deactivated (cache cleared, audit entry)
  deactivated --> active: PATCH state=active (cache cleared, audit entry)
  active --> active: Activate again (INVALID_TRANSITION, no change)
  deactivated --> deactivated: Deactivate again (INVALID_TRANSITION, no change)
```

There is no delete (not in FR-007.1; B-02). Employees and face data are never touched by a change of state.

### 4.3 Front end folders

```text
frontend/src/
|-- app/(tenant)/sitesandkeys/sitesandgroups/page.tsx   thin, renders SitesAndGroupsPage
|-- components/console/{EmptyState,ViewerNote,ConfirmDialog}/   shared
|-- features/sites/
|   |-- components/{SitesAndGroupsPage,GroupTable,AddGroupDialog,RenameGroupDialog,DeactivateGroupDialog}/
|   |-- hooks/      useGroups.ts sites.keys.ts useActiveGroups.ts useAddGroup.ts useRenameGroup.ts useSetGroupState.ts
|   |-- services/   sites.service.ts
|   |-- schemas/    siteSchema.ts
|   |-- types/      site.types.ts
|   `-- index.ts    public door: SitesAndGroupsPage, useActiveGroups
```

## 5. Data

The schema is in the foundation data model (HLD Annex C and A.3); it is not repeated. Change made here: the table `sites` is the one entry table (columns of A.3 plus tenant_id, name_key, created_at, updated_at); `site_id` is shown to the API as a string; `employees.group_id` holds that string. The table `groups` is not used in Phase 1 (D-01).

| Story | Reads | Writes | Note |
|---|---|---|---|
| US-TEN04-001 list | sites of the tenant; employee count per group through EmployeeCountPort | none | Count is read at call time and never changes on deactivation |
| US-TEN04-002 add | sites (name_key exists? count) | sites (insert, active), admin_audit_log | One transaction; unique index (tenant_id, name_key) stops a race between two administrators |
| US-TEN04-003 rename | sites (one row) | sites (name, name_key), admin_audit_log (old and new name) | site_id, employees and records are not touched |
| US-TEN04-004 state | sites (one row) | sites.status, admin_audit_log | Cache entry cleared after commit |
| US-TEN04-005 port | sites (tenant_id, site_id) | none | No write; returns active, deactivated or unknown |
| US-TEN04-006 to 010 front end | none directly | none | Only through C-TEN04-01 to 04 |
| US-TEN04-011, 012 tests | sites, employees, audit of test tenants 1 and 2 | test data only | ENVIRONMENT must be test |

## 6. Slices

Each slice has a file table (one row per file, with the reserved sub-task ID), steps tables for non-trivial methods and diagrams for key flows. Control steps are written in the method they protect. Rows with sub-task `-` are reuse and carry no sub-task of their own.

### 6.0 Foundation (thin, shared)

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN04-001-BE-01 | backend/libs/sites/__init__.py | extend | public door: SiteService, SiteStateService, GroupStateService, GroupDirectoryService, GroupState, GroupStateCachePort | US-TEN04-001 | C-TEN04-01 |
| ST-TEN04-001-BE-02 | backend/libs/sites/models/site_model.py | new | SiteModel: site_id, tenant_id, name, name_key, status (active, deactivated), created_at, updated_at; unique (tenant_id, name_key) | US-TEN04-001 | C-TEN04-01 |
| ST-TEN04-001-BE-03 | backend/libs/sites/enums/group_state_enum.py | new | GroupState: active, deactivated, unknown | US-TEN04-001 | C-TEN04-05 |
| ST-TEN04-001-BE-04 | backend/migrations/versions/0003_sites.py | new (the sites part of Annex C migration 0003; api_keys and policy parts come from EPIC-TEN-05 and EPIC-TEN-06) | Alembic revision: table sites with status column, name_key and the unique index; row-level security is applied by EPIC-SEC-01 (migration 0006) | US-TEN04-001 | C-TEN04-01 |
| ST-TEN04-001-BE-05 | backend/libs/sites/errors/site_not_found_exception.py | new | SiteNotFoundException (NOT_FOUND, the same body for another tenant's id) | US-TEN04-001 | C-TEN04-03 |
| ST-TEN04-001-BE-06 | backend/libs/access/policies/role_permission_policy.py | extend (EPIC-SEC-01 owns; data rows only) | RolePermissionPolicy: add permissions sites.read (20001, 20002) and sites.write (20001 only); 10001 and 10002 have none | US-TEN04-001 | C-TEN04-01 |
| ST-TEN04-001-BE-07 | backend/apps/admin_api/middleware/no_store_middleware.py | extend (EPIC-SEC-01 owns; data row only) | NoStoreMiddleware: add /admin/v1/sites* to the sensitive route list | US-TEN04-001 | C-TEN04-01 |
| ST-TEN04-002-BE-01 | backend/config/workspace_limits.py | new | WorkspaceLimits: max_sites 100, name_min 3, name_max 60 (suggested, B-08) | US-TEN04-002 | C-TEN04-02 |
| ST-TEN04-002-BE-02 | backend/libs/sites/enums/site_audit_action_enum.py | new | SiteAuditAction: created, renamed, deactivated, activated, refused (action codes read by EPIC-TEN-07) | US-TEN04-002 | C-TEN04-02 |
| - | frontend/src/styles/hf-tokens.css, hf-ui.css; components/layout/TenantShell; lib/api-client.ts; components/console/{ViewerNote,EmptyState} | reuse (built by EPIC-TEN-02 slice 6.0 or by whichever epic comes first; same paths and names) | TenantShell, ViewerNote, EmptyState, api-client | US-TEN04-006 | - |
| ST-TEN04-006-FE-01 | frontend/src/constants/addressMap.ts | extend (shared) | ROUTES.tenant.sitesAndKeys.sitesAndGroups = /tenant/sitesandkeys/sitesandgroups (F18) | US-TEN04-006 | - |
| ST-TEN04-006-FE-02 | frontend/src/components/console/ConfirmDialog/ConfirmDialog.tsx (+ index.ts) | new (shared; first builder wins) | ConfirmDialog: title, text, Cancel, confirm; disabled while sending | US-TEN04-006 | - |

**HF fidelity.** The stylesheet port, TenantShell and api-client are those of EPIC-TEN-02 section 6.0. Classes used on TEN-11: app, side, main, topbar, content, crumbs, viewer-note, alert info, page-head, page-actions, btn btn-primary, card, table-wrap, tbl, num, act, badge b-success, btn-text, card-body, muted, scrim, modal, modal-head, modal-body, field, input, err, help, modal-foot, btn-neutral, toasts. Every front-end file header carries `@hf TEN-11`.

### 6.1 Slice 1 - List sites and groups (US-TEN04-001, C-TEN04-01)

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN04-001-BE-08 | backend/apps/admin_api/routers/workspace/sites_router.py | extend (skeleton: router object only) | sites_router: list_sites (GET /admin/v1/sites) | US-TEN04-001 | C-TEN04-01 |
| ST-TEN04-001-BE-09 | backend/apps/admin_api/schemas/workspace/site_list_query_schema.py | new | SiteListQuery: validate_state (active, deactivated, all) | US-TEN04-001 | C-TEN04-01 |
| ST-TEN04-001-BE-10 | backend/apps/admin_api/schemas/workspace/site_response_schema.py | new | SiteItem: site_id, name, employee_count, state; SiteListResponse: items | US-TEN04-001 | C-TEN04-01 |
| ST-TEN04-001-BE-11 | backend/apps/admin_api/presenters/site_presenter.py | new | SitePresenter: present_list, present_item | US-TEN04-001 | C-TEN04-01 |
| ST-TEN04-001-BE-12 | backend/libs/sites/services/site_service.py | new | SiteService: list_sites | US-TEN04-001 | C-TEN04-01 |
| ST-TEN04-001-BE-13 | backend/libs/sites/repositories/site/contract.py | new | SiteRepository: list_with_counts, get, insert, rename, set_state, count, name_key_exists | US-TEN04-001 | C-TEN04-01 |
| ST-TEN04-001-BE-14 | backend/libs/sites/repositories/site/database.py and __init__.py | new | DatabaseSiteRepository: list_with_counts, get (tenant filter on every method) | US-TEN04-001 | C-TEN04-01 |
| ST-TEN04-001-BE-15 | backend/libs/sites/ports/employee_count_port.py | new | EmployeeCountPort: count_by_group(scope) | US-TEN04-001 | C-TEN04-01 |
| ST-TEN04-001-BE-16 | backend/libs/employees/services/employee_count_service.py | new (the only file of this epic inside libs/employees; adapter of EmployeeCountPort) | EmployeeCountService: count_by_group (one grouped read of employees of the tenant) | US-TEN04-001 | C-TEN04-01 |
| ST-TEN04-001-BE-17 | backend/libs/sites/services/group_directory_service.py | new (adapter of GroupDirectoryPort declared by EPIC-TEN-02) | GroupDirectoryService: find_group_ids_by_name, names_for, get_group | US-TEN04-001 | C-TEN04-01 |
| ST-TEN04-001-BE-18 | backend/libs/sites/services/test_site_service.py | new | SiteServiceTests, GroupDirectoryServiceTests (J) | US-TEN04-001 | C-TEN04-01 |

**Steps: `sites_router.list_sites` and `SiteService.list_sites`**

| # | Step | Class.method | Control |
|---|---|---|---|
| 1 | Guard: valid session, role sites.read (Tenant Admin or Viewer); a platform user is refused with a security-log entry | SessionAuthenticationService.authenticate; RolePermissionPolicy.is_allowed | A01, A07: AC-SEC-TEN-11-04, 11-10 |
| 2 | Turn the tenant from the session into a scope object | TenantScopeService.scope_for | A01: never from the request |
| 3 | Validate `state` (active, deactivated, all; default all) | SiteListQuery.validate_state | A03: other value gives VALIDATION_FAILED |
| 4 | Read the tenant's entries ordered by name (bound parameters, tenant filter) | DatabaseSiteRepository.list_with_counts | A01 |
| 5 | Read employee counts per group in one grouped read and join them in memory | EmployeeCountPort.count_by_group | - |
| 6 | Shape the rows (site_id, name, employee_count, state) with no-store headers | SitePresenter.present_list; NoStoreMiddleware.dispatch | - |

`GroupDirectoryService` (find_group_ids_by_name, names_for, get_group) is the adapter of the port declared by EPIC-TEN-02. It reads `sites` through `SiteRepository` and returns `GroupInfo` (id, name, state) to the employees library without the employees library importing sites (rule B3).

### 6.2 Slice 2 - Add (US-TEN04-002, C-TEN04-02)

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN04-002-BE-03 | backend/apps/admin_api/routers/workspace/sites_router.py | extend | sites_router: add_site (POST /admin/v1/sites, Idempotency-Key) | US-TEN04-002 | C-TEN04-02 |
| ST-TEN04-002-BE-04 | backend/apps/admin_api/schemas/workspace/site_create_schema.py | new | SiteCreateRequest: validate_name, forbid unknown fields | US-TEN04-002 | C-TEN04-02 |
| ST-TEN04-002-BE-05 | backend/libs/sites/services/site_service.py | extend (same file as ST-TEN04-001-BE-12) | SiteService: add_site | US-TEN04-002 | C-TEN04-02 |
| ST-TEN04-002-BE-06 | backend/libs/sites/policies/site_name_policy.py | new | SiteNamePolicy: normalise (name_key: lower case, spaces removed), validate (3 to 60, allowed characters, not blank) | US-TEN04-002 | C-TEN04-02 |
| ST-TEN04-002-BE-07 | backend/libs/sites/policies/site_limit_policy.py | new | SiteLimitPolicy: check (at most WorkspaceLimits.max_sites) | US-TEN04-002 | C-TEN04-02 |
| ST-TEN04-002-BE-08 | backend/libs/sites/errors/duplicate_site_name_exception.py and site_limit_reached_exception.py | new | DuplicateSiteNameException: DUPLICATE_NAME 409; SiteLimitReachedException: LIMIT_REACHED | US-TEN04-002 | C-TEN04-02 |
| ST-TEN04-002-BE-09 | backend/libs/sites/repositories/site/database.py | extend (same file as ST-TEN04-001-BE-14) | DatabaseSiteRepository: insert, count, name_key_exists | US-TEN04-002 | C-TEN04-02 |
| ST-TEN04-002-BE-10 | backend/libs/sites/services/test_site_add.py | new | SiteAddTests: duplicate, limit, rollback with forced audit failure (J) | US-TEN04-002 | C-TEN04-02 |

**Steps: `SiteService.add_site`** (about 25 lines)

| # | Step | Class.method | Control |
|---|---|---|---|
| 1 | Guard: role sites.write (Tenant Admin only), tenant writable, Idempotency-Key; a repeat with the same key returns the first reply | RolePermissionPolicy.is_allowed; IdempotencyService.run_once | A01, A04: AC-SEC-TEN-11-01, 11-07 |
| 2 | Validate the name: 3 to 60 characters, letters, digits, space and . , - _ ( ) & / only, not blank; quotes, markup and statement separators are refused naming `name` | SiteCreateRequest.validate_name; SiteNamePolicy.validate | A03: AC-SEC-TEN-11-05 |
| 3 | Make the name key (lower case, spaces removed) and refuse when it exists in the tenant | SiteNamePolicy.normalise; DatabaseSiteRepository.name_key_exists | DuplicateSiteNameException (DUPLICATE_NAME) |
| 4 | Refuse when the tenant is at the maximum (100) | SiteLimitPolicy.check; DatabaseSiteRepository.count | A04: AC-SEC-TEN-11-11 (suggested) |
| 5 | One unit of work: insert the entry as active, write the audit entry (who, what, when); commit; the unique index turns a race into DUPLICATE_NAME | UnitOfWork.begin; DatabaseSiteRepository.insert; AuditService.record | A09: AC-SEC-TEN-11-08. If the audit write fails nothing is created |
| 6 | Reply 201 with the entry (employee_count 0) | SitePresenter.present_item | - |
| 7 | On a refusal write an audit entry (refused) in its own transaction | AuditService.record (SiteAuditAction.refused) | A09: 'also when refused' |

```mermaid
sequenceDiagram
  participant U as Admin (Add dialog)
  participant R as sites_router
  participant S as SiteService
  participant P as SiteRepository
  participant AU as AuditService
  U->>R: POST /admin/v1/sites {name} + Idempotency-Key
  R->>R: guard, role, tenant writable, key
  R->>S: add_site(scope, request)
  S->>S: SiteNamePolicy.validate and normalise
  S->>P: name_key_exists(scope, key), count(scope)
  S->>P: insert (unit of work)
  S->>AU: record(created) in the same unit of work
  S-->>U: 201 site_id, name, employee_count 0, state active
  U->>R: same request again (same key)
  R-->>U: 201 first reply, no second group
```

### 6.3 Slice 3 - Rename (US-TEN04-003, C-TEN04-03)

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN04-003-BE-01 | backend/apps/admin_api/routers/workspace/sites_router.py | extend | sites_router: patch_site (PATCH /admin/v1/sites/{site_id}; body is a rename or a state change) | US-TEN04-003 | C-TEN04-03 |
| ST-TEN04-003-BE-02 | backend/apps/admin_api/schemas/workspace/site_rename_schema.py | new | SiteRenameRequest: validate_name, forbid unknown fields | US-TEN04-003 | C-TEN04-03 |
| ST-TEN04-003-BE-03 | backend/libs/sites/services/site_patch_service.py | new | SitePatchService: apply (rename or state change by the body type) | US-TEN04-003 | C-TEN04-03 |
| ST-TEN04-003-BE-04 | backend/libs/sites/services/site_service.py | extend (same file as ST-TEN04-001-BE-12) | SiteService: rename_site | US-TEN04-003 | C-TEN04-03 |
| ST-TEN04-003-BE-05 | backend/libs/sites/repositories/site/database.py | extend (same file as ST-TEN04-001-BE-14) | DatabaseSiteRepository: rename | US-TEN04-003 | C-TEN04-03 |
| ST-TEN04-003-BE-06 | backend/libs/sites/services/test_site_rename.py | new | SiteRenameTests (J) | US-TEN04-003 | C-TEN04-03 |

**Steps: `SiteService.rename_site`.** (1) Guard as in 6.2 step 1 (no idempotency key needed: a repeat of the same rename has the same result). (2) Validate `site_id` in the path (opaque id of the server's form, else VALIDATION_FAILED before any lookup) and the new name as in 6.2 step 2. (3) Read the entry inside the tenant scope; another tenant's id gives the same NOT_FOUND as an unknown id (A01: AC-SEC-TEN-11-02). (4) Refuse a name key used by another entry (two administrators renaming at once: the unique index decides). (5) One unit of work: update name and name key, write the audit entry with the old and new name (A09: AC-SEC-TEN-11-08). (6) Reply the entry; `site_id`, employees and records are unchanged, so a terminal that sends the old id still works.

**Steps: `SitePatchService.apply`** (under 15 lines). The body is parsed as `SiteRenameRequest | SiteStateRequest`; both forbid unknown fields. A rename goes to `SiteService.rename_site`; a state change goes to `SiteStateService.set_state`. No other logic.

### 6.4 Slice 4 - Deactivate and activate (US-TEN04-004, C-TEN04-04)

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN04-004-BE-01 | backend/apps/admin_api/schemas/workspace/site_state_schema.py | new | SiteStateRequest: state (active or deactivated), forbid unknown fields | US-TEN04-004 | C-TEN04-04 |
| ST-TEN04-004-BE-02 | backend/libs/sites/services/site_state_service.py | new | SiteStateService: set_state (check transition, one transaction, clear the cached state) | US-TEN04-004 | C-TEN04-04 |
| ST-TEN04-004-BE-03 | backend/libs/sites/policies/site_state_policy.py | new | SiteStatePolicy: allowed (active to deactivated and back only) | US-TEN04-004 | C-TEN04-04 |
| ST-TEN04-004-BE-04 | backend/libs/sites/errors/invalid_site_transition_exception.py | new | InvalidSiteTransitionException (INVALID_TRANSITION, 409) | US-TEN04-004 | C-TEN04-04 |
| ST-TEN04-004-BE-05 | backend/libs/sites/ports/group_state_cache_port.py | new | GroupStateCachePort: get, put, invalidate | US-TEN04-004 | C-TEN04-04 |
| ST-TEN04-004-BE-06 | backend/libs/sites/services/no_group_state_cache_service.py | new (stand-in: no cache in Phase 1; replaced by a Redis adapter if load tests need it) | NoGroupStateCacheService: get (always a miss), put (nothing), invalidate (nothing) | US-TEN04-004 | C-TEN04-04 |
| ST-TEN04-004-BE-07 | backend/libs/sites/repositories/site/database.py | extend (same file as ST-TEN04-001-BE-14) | DatabaseSiteRepository: set_state | US-TEN04-004 | C-TEN04-04 |
| ST-TEN04-004-BE-08 | backend/libs/sites/services/test_site_state.py | new | SiteStateTests: transitions, both directions, rollback (J) | US-TEN04-004 | C-TEN04-04 |

**Steps: `SiteStateService.set_state`**

| # | Step | Class.method | Control |
|---|---|---|---|
| 1 | Guard as in 6.3 step 1; validate site_id and the wanted state (active or deactivated) | RolePermissionPolicy.is_allowed; SiteStateRequest | A01, A03: AC-SEC-TEN-11-01 |
| 2 | Read the entry inside the tenant scope | DatabaseSiteRepository.get | A01: AC-SEC-TEN-11-02 |
| 3 | Check the transition: only active to deactivated and back; anything else is refused and the state stays | SiteStatePolicy.allowed; InvalidSiteTransitionException | A04: AC-SEC-TEN-11-06 |
| 4 | One unit of work: set the status, write the audit entry (deactivated or activated); commit | UnitOfWork.begin; DatabaseSiteRepository.set_state; AuditService.record | A09: AC-SEC-TEN-11-08. Employees and face data are never touched |
| 5 | After the commit clear the cached state of this group so checks stop or resume at once | GroupStateCachePort.invalidate | B-09 suggested. The stand-in has no cache, so nothing to clear yet |
| 6 | Reply the entry with its employee count (unchanged) | SitePresenter.present_item | - |

Deactivating the last active entry of the tenant is allowed; the page warns first (suggested). A bulk upload already queued into the group continues for the rows already queued; the group state is checked when a bulk upload starts (EPIC-TEN-03 reads it through `GroupDirectoryService.get_group`).

### 6.5 Slice 5 - Group state port for recognition (US-TEN04-005, C-TEN04-05)

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN04-005-BE-01 | backend/libs/sites/services/group_state_service.py | new | GroupStateService: get_group_state(tenant_id, group_id) returns GroupState; any error returns unknown | US-TEN04-005 | C-TEN04-05 |
| ST-TEN04-005-BE-02 | backend/libs/sites/errors/group_inactive_exception.py | new | GroupInactiveException (GROUP_INACTIVE, suggested code, B-04); raised by the caller, not by the port | US-TEN04-005 | C-TEN04-05 |
| ST-TEN04-005-BE-03 | backend/libs/sites/services/test_group_state_service.py | new | GroupStateServiceTests: active, deactivated, unknown, foreign tenant, read error (J) | US-TEN04-005 | C-TEN04-05 |

**Steps: `GroupStateService.get_group_state(tenant_id, group_id)`** (about 15 lines). The caller is the check pipeline of EPIC-API-02; the tenant comes from the device key, never from the request body.

| # | Step | Class.method | Control |
|---|---|---|---|
| 1 | Try the cache (stand-in: always a miss) | GroupStateCachePort.get | - |
| 2 | Read the entry for (tenant_id, group_id) by primary key with the tenant filter | DatabaseSiteRepository.get | A01: AC-SEC-TEN-11-03. An entry of another tenant is not found, so the answer is `unknown` |
| 3 | Map the status to GroupState: active, deactivated; not found gives unknown | GroupStateService.get_group_state | - |
| 4 | On any error (database, cache, bad id) return `unknown` and never raise into an allow | GroupStateService.get_group_state | A04: AC-SEC-TEN-11-09 (fail closed, AC-SEC-PLT-23) |
| 5 | The caller treats everything but `active` as refuse and answers the terminal with the reason code (suggested GROUP_INACTIVE, B-04); the same answer for deactivated, unknown and foreign groups, so no hint that a foreign group exists | (EPIC-API-02) check pipeline; GroupInactiveException | A01 |

```mermaid
sequenceDiagram
  participant T as Terminal
  participant API as recognition_api (EPIC-API-02)
  participant GS as GroupStateService
  participant R as SiteRepository
  participant ST as SiteStateService
  participant A as Admin
  T->>API: identify(group_id=G) + device key (tenant from key)
  API->>GS: get_group_state(tenant, G)
  GS->>R: get(tenant, G)
  R-->>GS: active
  GS-->>API: active
  API-->>T: search runs in group G only
  A->>ST: PATCH state=deactivated
  ST->>R: set_state + audit (one transaction)
  T->>API: identify(group_id=G)
  API->>GS: get_group_state(tenant, G)
  GS-->>API: deactivated
  API-->>T: refused GROUP_INACTIVE, employees and counts unchanged
```

### 6.6 Slice 6 - Page and table (US-TEN04-006)

**HF screens and states:** TEN-11 main and empty list (`images/TEN-11-sites-and-groups_main.png`, `images/TEN-11-sites-and-groups_empty-list.png`, `HF-TEN-11-sites-and-groups.html`). Component per HF block:

| HF block | Component | Class names of the ported stylesheet |
|---|---|---|
| Frame, menu, top bar, breadcrumb | TenantShell (EPIC-TEN-02 6.0) | app, side, main, topbar, crumbs |
| Header 'Organise gates and locations...' and Add group button | SitesAndGroupsPage | page-head, page-actions, btn btn-primary |
| Table Name, Employees, State, Actions | GroupTable | table-wrap, tbl, num, badge b-success, act, btn-text |
| Empty list 'No sites or groups yet' | EmptyState | card-body, muted |
| Viewer banner | ViewerNote (6.10) | viewer-note, alert info |

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN04-006-FE-03 | frontend/src/app/(tenant)/sitesandkeys/sitesandgroups/page.tsx | new (thin, F1) | page: renders SitesAndGroupsPage | US-TEN04-006 | C-TEN04-01 |
| ST-TEN04-006-FE-04 | frontend/src/features/sites/components/SitesAndGroupsPage/SitesAndGroupsPage.tsx (+ index.ts) | new | SitesAndGroupsPage: header, Add group button, table, dialogs; role-aware (US-TEN04-010) | US-TEN04-006 | C-TEN04-01 |
| ST-TEN04-006-FE-05 | frontend/src/features/sites/components/GroupTable/GroupTable.tsx (+ index.ts) | new | GroupTable: Name, Employees, State (in words), row actions | US-TEN04-006 | C-TEN04-01 |
| ST-TEN04-006-FE-06 | frontend/src/components/console/EmptyState/EmptyState.tsx | reuse (same file as ST-TEN02-005-FE-10 of EPIC-TEN-02) | EmptyState: 'No sites or groups yet' with Add group | US-TEN04-006 | - |
| ST-TEN04-006-FE-07 | frontend/src/features/sites/hooks/useGroups.ts and sites.keys.ts | new | useGroups (TanStack Query); sitesKeys | US-TEN04-006 | C-TEN04-01 |
| ST-TEN04-006-FE-08 | frontend/src/features/sites/hooks/useActiveGroups.ts | new | useActiveGroups: id and name of active groups, for the forms of EPIC-TEN-02 and EPIC-TEN-03 | US-TEN04-006 | C-TEN04-01 |
| ST-TEN04-006-FE-09 | frontend/src/features/sites/services/sites.service.ts and types/site.types.ts | new | sitesService: listSites, addSite, renameSite, setSiteState; SiteRow type | US-TEN04-006 | C-TEN04-01 |
| ST-TEN04-006-FE-10 | frontend/src/features/sites/index.ts | extend (public door, F7) | index: export SitesAndGroupsPage, useActiveGroups | US-TEN04-006 | C-TEN04-01 |
| ST-TEN04-006-FE-11 | frontend/src/features/sites/components/GroupTable/GroupTable.test.tsx | new | GroupTableTests, SitesAndGroupsPageTests (J) | US-TEN04-006 | C-TEN04-01 |

**Steps: `useGroups` and `SitesAndGroupsPage`.** (1) On open ask C-TEN04-01. (2) Draw the table with state in words (Active, Deactivated); a deactivated entry keeps its employee count. (3) Names are plain text. (4) No identifier column: {blue}Suggested - to confirm: show the identifier read-only (B-06){/blue}. (5) Empty: EmptyState with Add group (not for a Viewer). (6) 401: sign-in and draw nothing (A07: AC-SEC-TEN-11-04). (7) 5xx or network: message and Retry. (8) `useActiveGroups` asks `state=active` and returns id and name for the forms of EPIC-TEN-02 and EPIC-TEN-03 through the public door of the feature (F7).

### 6.7 Slice 7 - Add dialog (US-TEN04-007)

**HF screens and states:** TEN-11 'Add a site or group' (`images/TEN-11-sites-and-groups_add-group.png`): Name*, the line 'The model is flat: a site and a group are the same kind of entry.', Cancel, Add group.

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN04-007-FE-01 | frontend/src/features/sites/components/AddGroupDialog/AddGroupDialog.tsx (+ index.ts) | new | AddGroupDialog: Name*, the flat-model line, Cancel, Add group; states closed, open, saving, error | US-TEN04-007 | C-TEN04-02 |
| ST-TEN04-007-FE-02 | frontend/src/features/sites/schemas/siteSchema.ts | new | siteSchema (zod): name 3 to 60, not blank (comfort check; shared by Add and Rename) | US-TEN04-007 | C-TEN04-02 |
| ST-TEN04-007-FE-03 | frontend/src/features/sites/hooks/useAddGroup.ts | new | useAddGroup: one idempotency key per attempt, reused on retry | US-TEN04-007 | C-TEN04-02 |
| ST-TEN04-007-FE-04 | frontend/src/features/sites/components/AddGroupDialog/AddGroupDialog.test.tsx | new | AddGroupDialogTests (J) | US-TEN04-007 | C-TEN04-02 |

**Steps.** Check length and blank with `siteSchema` for comfort; send C-TEN04-02 with one idempotency key per attempt, reused on retry; the button is off while the call runs so a second click sends nothing (AC-SEC-TEN-11-07). On 201 close and show the entry as Active. On DUPLICATE_NAME or VALIDATION_FAILED keep the dialog open with the server's message under the field. On LIMIT_REACHED show the server's message. On 401 go to sign-in.

### 6.8 Slice 8 - Rename dialog (US-TEN04-008)

**HF screens and states:** TEN-11 'Rename group'. No picture was supplied for the epic; the texts come from the story ('New name*', 'Changes the name only. Employees and records stay.').

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN04-008-FE-01 | frontend/src/features/sites/components/RenameGroupDialog/RenameGroupDialog.tsx (+ index.ts) | new | RenameGroupDialog: New name*, note 'Changes the name only. Employees and records stay.', Cancel, Rename | US-TEN04-008 | C-TEN04-03 |
| ST-TEN04-008-FE-02 | frontend/src/features/sites/hooks/useRenameGroup.ts | new | useRenameGroup | US-TEN04-008 | C-TEN04-03 |
| ST-TEN04-008-FE-03 | frontend/src/features/sites/components/RenameGroupDialog/RenameGroupDialog.test.tsx | new | RenameGroupDialogTests (J) | US-TEN04-008 | C-TEN04-03 |

**Steps.** Open with the current name; check with `siteSchema`; send C-TEN04-03; the table shows the new name while employee count and state stay; duplicate or blank: message in the dialog. Same controls as the Add dialog (the server checks every value).

### 6.9 Slice 9 - Deactivate and activate (US-TEN04-009)

**HF screens and states:** TEN-11 'Deactivate group' confirmation (`images/TEN-11-sites-and-groups_deactivate-confirmation.png`): 'Checks against this group stop. Its <n> employees are kept, and you can activate the group again.' Activate is not drawn (B-03); it is built as a suggested row action without a dialog.

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN04-009-FE-01 | frontend/src/features/sites/components/DeactivateGroupDialog/DeactivateGroupDialog.tsx (+ index.ts) | new | DeactivateGroupDialog: 'Deactivate <name>?', employee count, last-active-group warning (suggested), Cancel, Deactivate group | US-TEN04-009 | C-TEN04-04 |
| ST-TEN04-009-FE-02 | frontend/src/features/sites/hooks/useSetGroupState.ts | new | useSetGroupState: one call per click; shows the state the server returned | US-TEN04-009 | C-TEN04-04 |
| ST-TEN04-009-FE-03 | frontend/src/features/sites/components/GroupTable/GroupTable.tsx | extend (same file as ST-TEN04-006-FE-05) | GroupTable: row actions Rename, Deactivate or Activate (only the allowed one) | US-TEN04-009 | C-TEN04-04 |
| ST-TEN04-009-FE-04 | frontend/src/features/sites/components/DeactivateGroupDialog/DeactivateGroupDialog.test.tsx | new | DeactivateGroupDialogTests (J) | US-TEN04-009 | C-TEN04-04 |

**Steps.** Deactivate opens the dialog with the real employee count; confirm sends C-TEN04-04 once (button disabled while sending). The row then shows Deactivated and the action becomes Activate; Activate sends state active. Only the allowed action is offered per row (AC-SEC-TEN-11-06); a refused transition leaves the shown state unchanged and shows a message. If the entry is the last active one the dialog adds a warning line (suggested).

### 6.10 Slice 10 - Viewer state (US-TEN04-010)

**HF screens and states:** TEN-11 Viewer: 'Read only' badge and banner 'You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9).' There is no export button and no export requirement; export is out of scope here (point D-05).

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN04-010-FE-01 | frontend/src/features/sites/components/SitesAndGroupsPage/SitesAndGroupsPage.tsx | extend (same file as ST-TEN04-006-FE-04) | SitesAndGroupsPage: role from useCurrentRole (features/auth, EPIC-LGN-01; fixture until then); ViewerNote; no Add, Rename or Deactivate | US-TEN04-010 | C-TEN04-01 |

The role comes from the session through `useCurrentRole` (public door of `features/auth`), never from the address. Hiding is comfort only; the server refuses every change from a Viewer (AC-SEC-TEN-11-01).

### 6.11 Slice 11 - Hand-off and security tests (US-TEN04-011, 012)

| Sub-task | File (repo path under source-code/) | State | Class and methods | Story | Contract |
|---|---|---|---|---|---|
| ST-TEN04-011-IN-01 | backend/tests/api/test_group_state_in_checks.py | new | GroupStateJourney: identify in group A and B, deactivate A, foreign group, unreadable state (FakeRecognitionChecker until EPIC-API-02) | US-TEN04-011 | C-TEN04-05 |
| ST-TEN04-011-IN-02 | frontend/tests/e2e/sites/group-choices-active-only.spec.ts | new | GroupChoicesSpec: enrol form and Edit dialog offer active groups only | US-TEN04-011 | C-TEN04-01 |
| ST-TEN04-011-IN-03 | backend/tests/data/seed_test_data.py | extend (set masters, groups) | seed_test_data: two tenants, groups A and B and a foreign group | US-TEN04-011 | C-TEN04-05 |
| ST-TEN04-012-IN-01 | backend/tests/security/test_sites_role_and_tenant.py | new | SitesAccessMatrixTests: role x tenant matrix over C-TEN04-01 to C-TEN04-04 (S) | US-TEN04-012 | C-TEN04-01 |
| ST-TEN04-012-IN-02 | frontend/tests/e2e/sites/viewer-read-only.spec.ts | new | SitesViewerSpec: Viewer sees no change action; direct change refused | US-TEN04-012 | C-TEN04-02 |

**What each test proves.** 011: groups A and B in tenant 1 and a group in tenant 2; an employee in A; identify with A finds, with B does not; deactivate A and the same check is refused while the count stays; tenant 2's group with tenant 1's key is refused; an unreadable state is refused; the enrol form and the Edit dialog offer active groups only. 012: the role x tenant matrix over the four console contracts, including no sign-in and a platform user; every refusal leaves a security-log entry.

## 7. Contract ownership

| Contract | Method and path | Owner story | Other stories that use it | Built in | Note |
|---|---|---|---|---|---|
| C-TEN04-01 | GET /admin/v1/sites | US-TEN04-001 | 006, 010, 012; EPIC-TEN-02 and EPIC-TEN-03 for the group choices | 6.1, 6.6, 6.10 | Flat list; also feeds GroupDirectoryService |
| C-TEN04-02 | POST /admin/v1/sites | US-TEN04-002 | 007, 012 | 6.2, 6.7 | Needs Idempotency-Key |
| C-TEN04-03 | PATCH /admin/v1/sites/{site_id} (rename) | US-TEN04-003 | 008, 012 | 6.3, 6.8 | Same path as C-TEN04-04; the body type tells them apart |
| C-TEN04-04 | PATCH /admin/v1/sites/{site_id} (state) | US-TEN04-004 | 009, 011, 012 | 6.4, 6.9 | Activate added to FR-007.4 (B-03); DELETE of Annex D.4 is not used (B-02) |
| C-TEN04-05 | PORT libs/sites: get_group_state(tenant_id, group_id) | US-TEN04-005 | 011 | 6.5 | Internal port, not an HTTP call; the terminal-facing check path is owned by EPIC-API-02, which calls it. Stand-in for the caller until EPIC-API-02 exists: FakeRecognitionChecker in the tests |

Contracts with `owned_by` in this epic: none. One owner per contract: 5 of 5 built here. The route `/sites/{id}/policy` (Annex D.4) is owned by EPIC-TEN-06; this epic only keeps `site_id` stable for it.

## 7a. Security controls (OWASP control table)

Secure coding baseline only; the codes are an internal tag. The 11 criteria of the stories (AC-SEC-TEN-11-01 to 11) are all in the table. Criteria 10 and 11 are {blue}Suggested - to confirm{/blue}; all are built ahead of the security-testing decision (CR-baseline, G-2, Q-018).

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | A Viewer cannot add: the server refuses and writes a security-log entry | US-TEN04-002, C-TEN04-02 | RolePermissionPolicy.is_allowed | ST-TEN04-002-BE-03 | AC-SEC-TEN-11-01 | Reuse RolePermissionPolicy (EPIC-SEC-01) |
| A01 | A Viewer cannot rename, deactivate or activate | US-TEN04-003, 004, C-TEN04-03, 04 | RolePermissionPolicy.is_allowed | ST-TEN04-003-BE-01 | AC-SEC-TEN-11-01 | Reuse RolePermissionPolicy (EPIC-SEC-01) |
| A01 | The id of a site of tenant B in a rename or state call changes and returns nothing; same answer as 'not found' | US-TEN04-003, 004, C-TEN04-03, 04 | DatabaseSiteRepository.get | ST-TEN04-001-BE-14 | AC-SEC-TEN-11-02 | Reuse TenantScopeService (EPIC-SEC-01); filter applied in the new repository |
| A01 | A terminal key of tenant A that names a group of tenant B is refused; nothing of tenant B is searched | US-TEN04-005, C-TEN04-05 | GroupStateService.get_group_state | ST-TEN04-005-BE-01 | AC-SEC-TEN-11-03 | Reuse TenantScopeService (EPIC-SEC-01); new port |
| A01 | A call with no valid sign-in lists or changes nothing | US-TEN04-001, C-TEN04-01 | sites_router.list_sites | ST-TEN04-001-BE-08 | AC-SEC-TEN-11-04 | Reuse session and role guards (EPIC-SEC-01) |
| A01 | {blue}Platform users 10001 and 10002 are refused on a tenant's sites and groups (B-07){/blue} | US-TEN04-001, C-TEN04-01 | RolePermissionPolicy.is_allowed | ST-TEN04-001-BE-06 | AC-SEC-TEN-11-10 | Reuse RolePermissionPolicy (EPIC-SEC-01); permission rows are data only |
| A02 | N/A | - | N/A | - | - | Entries hold names of gates only, no personal or secret data; no-store headers come from EPIC-SEC-01 through the route list row ST-TEN04-001-BE-07; no epic criterion of its own |
| A03 | A name that is too long, too short, blank, with markup, quotes or statement separators is refused naming the field; the rest is plain text | US-TEN04-002, 003, C-TEN04-02, 03 | SiteNamePolicy.validate | ST-TEN04-002-BE-06 | AC-SEC-TEN-11-05 | Reuse Request schema rules (EPIC-SEC-01); new policy class |
| A04 | A change that is not an allowed transition (deactivate a deactivated entry) is refused and the state stays | US-TEN04-004, C-TEN04-04 | SiteStatePolicy.allowed | ST-TEN04-004-BE-03 | AC-SEC-TEN-11-06 | Reuse status-transition rule idea of EPIC-SEC-01; new policy class |
| A04 | Add sent twice (double click or retry) creates one entry | US-TEN04-002, C-TEN04-02 | IdempotencyService.run_once | ST-TEN04-002-BE-03 | AC-SEC-TEN-11-07 | Reuse IdempotencyService (EPIC-SEC-01) |
| A04 | If the state of a group cannot be read the check is refused, never allowed | US-TEN04-005, C-TEN04-05 | GroupStateService.get_group_state | ST-TEN04-005-BE-01 | AC-SEC-TEN-11-09 | Reuse fail-closed rule (EPIC-SEC-01); new port |
| A04 | {blue}A tenant at the maximum number of entries cannot add another{/blue} | US-TEN04-002, C-TEN04-02 | SiteLimitPolicy.check | ST-TEN04-002-BE-07 | AC-SEC-TEN-11-11 | New |
| A05 | N/A | - | N/A | - | - | No new setting, header or error-detail rule here: headers and the error body come from EPIC-SEC-01; the limits are typed settings (WorkspaceLimits) with fixed defaults |
| A06 | N/A | - | N/A | - | - | No new library in this epic; locked and scanned by the EPIC-SEC-01 pipeline gates (AC-SEC-PLT-31 to 35) |
| A07 | A call with no valid sign-in is refused; the page goes to sign-in and draws nothing | US-TEN04-001, 006, C-TEN04-01 | SessionAuthenticationService.authenticate | ST-TEN04-001-BE-08 | AC-SEC-TEN-11-04 | Reuse SessionAuthenticationService (EPIC-SEC-01) |
| A08 | N/A | - | N/A | - | - | No file, update package, queue message or stored object is read in this epic |
| A09 | Add writes who, what and when to the audit log (also when refused) | US-TEN04-002, C-TEN04-02 | SiteService.add_site | ST-TEN04-002-BE-05 | AC-SEC-TEN-11-08 | Reuse AuditService (EPIC-SEC-01); new action codes in SiteAuditAction |
| A09 | Rename writes the old and new name | US-TEN04-003, C-TEN04-03 | SiteService.rename_site | ST-TEN04-003-BE-04 | AC-SEC-TEN-11-08 | Reuse AuditService (EPIC-SEC-01) |
| A09 | Deactivate and activate write who, what and when | US-TEN04-004, C-TEN04-04 | SiteStateService.set_state | ST-TEN04-004-BE-02 | AC-SEC-TEN-11-08 | Reuse AuditService (EPIC-SEC-01) |
| A10 | N/A | - | N/A | - | - | No call to another address on a user's behalf: GroupStateService and the adapters are in-process |

Front-end controls (one call per click, plain-text names, only allowed actions offered, sign-in redirect) are described in slices 6.6 to 6.10 and proved by the S and E tests of section 10.

## 8. Integration and Dependencies

### 8.1 What this epic needs from others

| Need | From | Status | Where used | How reached | Stand-in until it exists |
|---|---|---|---|---|---|
| Sign-in, session, roles | EPIC-LGN-01, EPIC-TEN-09, EPIC-SEC-01 | INTERNAL-CONFIRMED | All routes; useCurrentRole | Guards (back end); features/auth public door (front end) | Test fixtures with a signed-in Tenant Admin and Viewer |
| Employee count per group | EPIC-TEN-02 (employees table) | INTERNAL-CONFIRMED | 6.1 | EmployeeCountPort, adapter EmployeeCountService built here in libs/employees | FixedEmployeeCounts in unit tests |
| Tenant suspended rule (P-D4) | EPIC-PLT-01 | INTERNAL-CONFIRMED | tenant_writable_dependency (EPIC-TEN-02 file) | TenantStatePort in libs/tenants | A fake that says writable |
| Platform security classes | EPIC-SEC-01 | INTERNAL-CONFIRMED | Section 3.1 | Public doors of the libs | Method names are placeholders until its LLD is accepted |
| Shared front-end items | EPIC-TEN-02 / first builder | INTERNAL-CONFIRMED | 6.6 to 6.10 | Same paths and names | Created here if absent |
| Outside systems | - | none | - | No call to an outside system | - |

### 8.2 TBD-Future references of the stories (each has a port or a rule, and a stand-in)

B-nn references are the open points of Appendix B of EPIC-TEN-04 (repeated in section 11).

| TBD reference | Story | What is assumed | Port or rule | Stand-in |
|---|---|---|---|---|
| EPIC-TEN-04 LLD (this document): group names and states for the filter | US-TEN02-001 (other epic), US-TEN04-001 | GroupDirectoryService adapts the port declared by EPIC-TEN-02 | GroupDirectoryPort | InMemoryGroupDirectory in the other epics' tests |
| B-01 (flat or two-level) and B-02 (group status, delete) | US-TEN04-001 | Flat; the table sites is the one entry table; no delete; status on the entry | SiteModel, migration 0003_sites; Annex D and A.3 amended | None needed if confirmed |
| B-08 (limits and name rules) | US-TEN04-002 | Maximum 100, name 3 to 60 | WorkspaceLimits, SiteNamePolicy, SiteLimitPolicy | Settings can change without code |
| B-02, B-03 (Activate) and B-09 (cache) | US-TEN04-004, 009 | Activate is a PATCH with state; cache cleared on change | GroupStateCachePort.invalidate | NoGroupStateCacheService (no cache) |
| EPIC-API-02 LLD (recognition calls the port); B-04 (reason code) | US-TEN04-005, 011 | Recognition asks GroupStateService.get_group_state for every check naming a group and refuses everything but `active`; code GROUP_INACTIVE suggested | C-TEN04-05 | FakeRecognitionChecker in test 011; does not block this epic |
| EPIC-TEN-06 (match strictness per site) | epic section 11 | Policy is kept per site; the site id is stable | site_id never changes on rename | None needed; no call |

### 8.3 What other epics need from this one

| Epic | Needs | Provided by |
|---|---|---|
| EPIC-API-02 recognition | GroupStateService.get_group_state(tenant_id, group_id); the rule 'everything but active is refused'; reason code GROUP_INACTIVE (B-04, to add to Annex D.5) | Slice 6.5 |
| EPIC-TEN-02 employee list and EPIC-TEN-03 photo upload | GroupDirectoryService (names, state) behind GroupDirectoryPort; useActiveGroups for the dropdowns; group state checked when a bulk upload starts | ST-TEN04-001-BE-17, ST-TEN04-006-FE-08 |
| EPIC-TEN-05 API keys | None: keys do not depend on groups | - |
| EPIC-TEN-06 policy | Stable site_id; an entry table to hang the site policy on | SiteModel |
| EPIC-TEN-07 audit log | Action codes of SiteAuditAction | ST-TEN04-002-BE-02 |
| EPIC-API-01 enrolment API | Enrolment names a group id; validation through GroupDirectoryService | ST-TEN04-001-BE-17 |

### 8.4 Risks

| Risk | Effect | Handling |
|---|---|---|
| {blue}Annex D and HLD A.3 say two levels (sites and groups); the FRD and the page say flat{/blue} | A two-level model is built by mistake | Decide flat before the sprint (B-01); amend Annex D and A.3 |
| {blue}Deactivation may take time to reach terminals if the state is cached{/blue} | Checks continue for a short time | No cache in Phase 1; invalidate on change if a cache is added |
| {blue}No Activate action is drawn{/blue} | A deactivated group could not be brought back | Draw and approve Activate (B-03); built as a suggested row action |
| {blue}Estimate{/blue} | Allowance is 55 h for 12 stories; the front end 23 h looks small | Review before sprint planning (D-08) |

## 9. Build order

By dependency, not by story number (sprint allocation comes at sprint planning).

| Step | What | Why first | Stories |
|---|---|---|---|
| 1 | EPIC-SEC-01 platform classes; EPIC-TEN-02 foundation (port, shell, shared components) | Everything calls them | - |
| 2 | Foundation 6.0: model, migration 0003_sites, enums, errors, permission rows, limits, audit codes | Shared by all slices | 001, 002 (6.0) |
| 3 | Slice 6.1 list with GroupDirectoryService and EmployeeCountService | EPIC-TEN-02 and EPIC-TEN-03 need the group choices; the page needs the list | US-TEN04-001 |
| 4 | Slice 6.2 add, then 6.3 rename, then 6.4 state | Rename and state share the PATCH route and the repository | US-TEN04-002 to 004 |
| 5 | Slice 6.5 group state port | EPIC-API-02 needs it; small | US-TEN04-005 |
| 6 | Slices 6.6 page, then 6.7, 6.8, 6.9 dialogs, then 6.10 Viewer | Each dialog needs the page and its contract | US-TEN04-006 to 010 |
| 7 | Slice 6.11 tests; swap FakeRecognitionChecker when EPIC-API-02 lands | Needs all contracts | US-TEN04-011, 012 |

## 10. Test plan summary

Counted from the test plans of the stories file (one J and one P or E per functional criterion, one S per security criterion, one C per contract or screen). Result folders: `docs/releases/R<n>/sprints/S<nn>/test-results/{unit-backend-pytest, unit-frontend-vitest, api-pytest, e2e-playwright, security}/`. Tools: pytest (back end), Vitest and Playwright (front end).

| Story | J unit | P API | E journey | C contract | S security | Total |
|---|---|---|---|---|---|---|
| US-TEN04-001 | 3 | 3 | 0 | 1 | 2 | 9 |
| US-TEN04-002 | 2 | 2 | 0 | 1 | 5 | 10 |
| US-TEN04-003 | 1 | 1 | 0 | 1 | 4 | 7 |
| US-TEN04-004 | 2 | 2 | 0 | 1 | 4 | 9 |
| US-TEN04-005 | 2 | 2 | 0 | 1 | 2 | 7 |
| US-TEN04-006 | 2 | 0 | 2 | 1 | 1 | 6 |
| US-TEN04-007 | 2 | 0 | 2 | 1 | 2 | 7 |
| US-TEN04-008 | 1 | 0 | 1 | 1 | 0 | 3 |
| US-TEN04-009 | 2 | 0 | 2 | 1 | 1 | 6 |
| US-TEN04-010 | 1 | 0 | 1 | 1 | 1 | 4 |
| US-TEN04-011 | 0 | 3 | 3 | 0 | 2 | 8 |
| US-TEN04-012 | 0 | 2 | 2 | 0 | 4 | 8 |
| **Total** | 18 | 15 | 13 | 10 | 28 | 84 |

The S tests are the ones behind the OWASP table (section 7a); a control class is 'built' only when its S test passes. The dedicated OWASP, negative-case and performance suites (letters O, N, F) are listed here by name once their skills exist: none is counted yet.

**UX tests (one per screen and state, in `frontend/tests/ux`; counted separately).**

| ID | Screen and state | HF source |
|---|---|---|
| UX-TEN11-01 | Sites and Groups main (table with name, employees, state) | images/TEN-11-sites-and-groups_main.png |
| UX-TEN11-02 | Add a site or group dialog | images/TEN-11-sites-and-groups_add-group.png |
| UX-TEN11-03 | Rename group dialog | HF page state, no picture in the epic |
| UX-TEN11-04 | Deactivate group confirmation | images/TEN-11-sites-and-groups_deactivate-confirmation.png |
| UX-TEN11-05 | Empty list 'No sites or groups yet' | images/TEN-11-sites-and-groups_empty-list.png |
| UX-TEN11-06 | Viewer: 'Read only' badge and banner, no actions | HF page state Viewer |
| UX-TEN11-07 | {blue}Deactivated row with the Activate action (suggested, not drawn){/blue} | none (B-03) |

**Workflow and integration journeys.**

| ID | Journey | Stories | Notes |
|---|---|---|---|
| WF-W3 | Set up the tenant workspace: add a group, enrol into it, create a key, a terminal checks inside the group | 002, 007, 011 | Playwright and pytest; the key step belongs to EPIC-TEN-05 |
| IT-TEN04-01 | Identify in group A finds, in group B does not; deactivate A refuses; foreign group refused; unreadable state refused | 005, 011 | pytest API; FakeRecognitionChecker until EPIC-API-02 |
| IT-TEN04-02 | Forms offer active groups only | 001, 011 | Playwright, with EPIC-TEN-02 and EPIC-TEN-03 |
| IT-TEN04-03 | Role and tenant matrix | 012 | pytest security suite |

## 11. Open points with a suggested answer

From Appendix B of the epic (B-01 to B-10) and design questions met while writing this LLD (D-01 onward). The suggested answers are {blue}Suggested - to confirm{/blue}; the owner decides.

| No. | Point | Suggested answer |
|---|---|---|
| B-01 | Flat model (FRD and page) against two levels (Annex D.4 and HLD A.3) | {blue}Flat for Phase 1: one table sites; amend Annex D and A.3{/blue} |
| B-02 | Group status and delete: HLD groups has no status; Annex D offers DELETE; FR-007.1 has no delete | {blue}Status on the one entry table; no DELETE{/blue} |
| B-03 | Activate again is promised by the dialog but not drawn or required | {blue}Add Activate to FR-007.4 and the page{/blue} |
| B-04 | Reason code for a check on a deactivated group is not in Annex D.5 | {blue}Add GROUP_INACTIVE{/blue} |
| B-05 | FR-007.2 says one or more groups; model and dialog have one | {blue}One group per employee in Phase 1{/blue} |
| B-06 | The page does not show the identifier terminals send | {blue}Show the identifier read-only; fix 'never changes on rename' in FR-007.1{/blue} |
| B-07 | Platform roles on a tenant's groups | {blue}No access; permission rows give none to 10001 and 10002{/blue} |
| B-08 | Limits, name rules and deactivating while a bulk upload runs | {blue}Maximum 100, name 3 to 60; rows already queued continue, new rows are refused{/blue} |
| B-09 | How fast a deactivation reaches the device API | {blue}At once: no cache in Phase 1; invalidate on change if a cache is added{/blue} |
| B-10 | CR-baseline of the security criteria (G-2, Q-018) | Project owner decides |
| D-01 | What is the identifier a terminal sends as group_id in the flat model? sites.site_id is a bigint; employees.group_id is text | {blue}The site_id as a string; employees.group_id holds it; the table groups stays unused in Phase 1; drop the 'default group' rule or create one entry named default per tenant{/blue} |
| D-02 | Counting employees per group needs data of the employees library | {blue}EmployeeCountPort with an adapter in libs/employees, not a join across libraries{/blue} |
| D-03 | Name characters: the criterion refuses quotes, markup and separators, but real names such as 'Pune Plant - Gate 1' must pass | {blue}Allow letters, digits, space and . , - _ ( ) & /; refuse the rest{/blue} |
| D-04 | Cache of the group state (Annex D mentions 60 s) | {blue}No cache in Phase 1; GroupStateCachePort exists so one can be added without changing callers{/blue} |
| D-05 | The Viewer banner says a Viewer can 'export' the list; there is no export requirement | {blue}Change the banner text or add an export requirement; no export is built here{/blue} |
| D-06 | Rename: two administrators at once | {blue}The unique index on (tenant_id, name_key) decides; the later one gets DUPLICATE_NAME if the name is taken, otherwise it wins (as the story says){/blue} |
| D-07 | Method names of platform classes are placeholders | {blue}Align when the EPIC-SEC-01 LLD is accepted{/blue} |
| D-08 | Estimate: front end 23 h for a table and three dialogs plus Activate looks small | {blue}Review against the estimation workbook before the sprint plan{/blue} |

## 12. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First LLD (pass 1: document only, no pseudo-code files yet) |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.
