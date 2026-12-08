# Sub-tasks US-TEN04-001 Tenant Admin or Viewer reads the sites and groups of the tenant (server) (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the story, the LLD or the decision register. Paths are relative to `source-code/`. Sizes are relative; hours are shared out at sprint planning.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives the cards of one story: the file, the class and method, what to do, what it needs, the test written first and when it is done. The LLD reserved the IDs; none is changed here.

| Item | Value |
|---|---|
| Story | US-TEN04-001 Tenant Admin or Viewer reads the sites and groups of the tenant (server) (BE) |
| Epic | EPIC-TEN-04 |
| Built from | LLD-EPIC-TEN-04-sites-and-groups-v0.1.md (slices 6.0, 6.1); stories.json v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`) |
| Sub-tasks (cards) | 18 |
| Criteria | 5 (3 functional, 2 security) |
| Pseudo-code | Not yet written (pass 2). Each card points to the LLD steps; the pseudo-code is copied from the LLD when pass 2 exists |
| Version | v0.1 draft, 5 December 2026 |

**Test-letter note.** J is a unit test (pytest for the back end, Vitest for the front end), P a pytest API test, E a Playwright journey, S a security test, UX a screen-state check. A full test id is `TC-TEN04-001-<letter><nn>`.

## 2. Acceptance criteria and tests

One row per criterion. A functional criterion has the pair J (unit) and P (API); a security criterion has one security test S. The functional numbers count in order; security criteria are counted separately.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN04-001-A1 | AC-TEN-11-01 | Given a Tenant Admin or Viewer opens Sites and Groups, when the list is asked, then the reply holds the sites and groups of that tenant with name, number of employees and state. | TC-TEN04-001-J01, TC-TEN04-001-P01 | ST-TEN04-001-BE-12, ST-TEN04-001-BE-08 |
| TEN04-001-A2 | AC-TEN-11-08 | {blue}Given an employee is enrolled or edited, when the form asks for the group choices, then the list can be asked for active groups only, and only active groups of the tenant are offered.{/blue} | TC-TEN04-001-J02, TC-TEN04-001-P02 | ST-TEN04-001-BE-12, ST-TEN04-001-BE-16 |
| TEN04-001-A3 | AC-TEN-11-09 | Given two tenants, when each administrator lists sites and groups, then each sees only its own entries, and no tenant can own, list or change another tenant. | TC-TEN04-001-J03, TC-TEN04-001-P03 | ST-TEN04-001-BE-12, ST-TEN04-001-BE-14 |
| TEN04-001-A4 | AC-SEC-TEN-11-04 | Given a call with no valid sign-in, when it lists sites and groups, then it is refused with the standard error and returns nothing. | TC-TEN04-001-S01 | ST-TEN04-001-BE-08 |
| TEN04-001-A5 | AC-SEC-TEN-11-10 | {blue}Given a platform user (Platform Super Admin 10001 or Platform Support 10002), when they call sites and groups of a tenant through the tenant routes, then it is refused.{/blue} | TC-TEN04-001-S02 | ST-TEN04-001-BE-06 |

Test files. J: ST-TEN04-001-BE-18 (file named on the card).
P: {blue}`backend/tests/api/test_us_ten04_001.py`{/blue}. S: {blue}`backend/tests/security/test_us_ten04_001.py`{/blue}, saved under `.../test-results/security/`. File names are suggested; the LLD names only the J file.

## 3. What must exist first

| Needed | From | Why | Stand-in until it exists |
|---|---|---|---|
| Reuse Session and role guards of the console API; SessionAuthenticationService.authenticate | EPIC-SEC-01 | Routes of 6.1 to 6.4 (A01, A07); call it, do not rebuild it | Fake in the unit tests |
| Reuse TenantScopeService.scope_for | EPIC-SEC-01 | Repository, group state check; call it, do not rebuild it | Fake in the unit tests |
| Reuse RolePermissionPolicy.is_allowed | EPIC-SEC-01 | ST-TEN04-001-BE-06; call it, do not rebuild it | Fake in the unit tests |
| Reuse Request schema rules, presenter rule, NoStoreMiddleware, log masking | EPIC-SEC-01 | ST-TEN04-001-BE-07; call it, do not rebuild it | Fake in the unit tests |
| Sign-in, session, roles | EPIC-LGN-01, EPIC-TEN-09, EPIC-SEC-01 | INTERNAL-CONFIRMED; used in All routes; useCurrentRole; reached by Guards (back end); features/auth public door (front end) | Test fixtures with a signed-in Tenant Admin and Viewer |
| Employee count per group | EPIC-TEN-02 (employees table) | INTERNAL-CONFIRMED; used in 6.1; reached by EmployeeCountPort, adapter EmployeeCountService built here in libs/employees | FixedEmployeeCounts in unit tests |
| Shared front-end items | EPIC-TEN-02 / first builder | INTERNAL-CONFIRMED; used in 6.6 to 6.10; reached by Same paths and names | Created here if absent |
| Foundation cards of this story (slice 6.0): ST-TEN04-001-BE-01, ST-TEN04-001-BE-02, ST-TEN04-001-BE-03, ST-TEN04-001-BE-04, ST-TEN04-001-BE-05, ST-TEN04-001-BE-06, ST-TEN04-001-BE-07 | This story | Shared by the slices of the epic | - |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN04-001-BE-18 | all: J01, P01, J02, P02, J03, P03, S01, S02 | Test pack: write every test of the story from the criteria, as failing placeholders |
| 2 | ST-TEN04-001-BE-01 | none of its own | public door: SiteService, SiteStateService, GroupStateService, GroupDirectoryService, GroupState, GroupStateCachePort |
| 3 | ST-TEN04-001-BE-06 | S02 | RolePermissionPolicy: add permissions sites.read (20001, 20002) and sites.write (20001 only); 10001 and 10002 have none |
| 4 | ST-TEN04-001-BE-07 | none of its own | NoStoreMiddleware: add /admin/v1/sites* to the sensitive route list |
| 5 | ST-TEN04-001-BE-03 | none of its own | GroupState: active, deactivated, unknown |
| 6 | ST-TEN04-001-BE-02 | none of its own | SiteModel: site_id, tenant_id, name, name_key, status (active, deactivated), created_at, updated_at; unique (tenant_id, name_key) |
| 7 | ST-TEN04-001-BE-04 | none of its own | Alembic revision: table sites with status column, name_key and the unique index; row-level security is applied by EPIC-SEC-01 (migration 0006) |
| 8 | ST-TEN04-001-BE-15 | none of its own | EmployeeCountPort: count_by_group(scope) |
| 9 | ST-TEN04-001-BE-13 | none of its own | SiteRepository: list_with_counts, get, insert, rename, set_state, count, name_key_exists |
| 10 | ST-TEN04-001-BE-14 | J03, P03 | DatabaseSiteRepository: list_with_counts, get (tenant filter on every method) |
| 11 | ST-TEN04-001-BE-05 | none of its own | SiteNotFoundException (NOT_FOUND, the same body for another tenant's id) |
| 12 | ST-TEN04-001-BE-16 | J02, P02 | EmployeeCountService: count_by_group (one grouped read of employees of the tenant) |
| 13 | ST-TEN04-001-BE-17 | none of its own | GroupDirectoryService: find_group_ids_by_name, names_for, get_group |
| 14 | ST-TEN04-001-BE-09 | none of its own | SiteListQuery: validate_state (active, deactivated, all) |
| 15 | ST-TEN04-001-BE-10 | none of its own | SiteItem: site_id, name, employee_count, state; SiteListResponse: items |
| 16 | ST-TEN04-001-BE-12 | J01, P01, J02, P02, J03, P03 | SiteService: list_sites |
| 17 | ST-TEN04-001-BE-11 | none of its own | SitePresenter: present_list, present_item |
| 18 | ST-TEN04-001-BE-08 | J01, P01, S01 | sites_router: list_sites (GET /admin/v1/sites) |

## 5. The sub-tasks

### ST-TEN04-001-BE-01 public door: SiteService, SiteStateService, GroupStateService, GroupDirectorySer

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/sites/__init__.py` (Extend) |
| Classes and methods | public door: SiteService, SiteStateService, GroupStateService, GroupDirectoryService, GroupState, GroupStateCachePort |
| What to do | Add the public names to the library door: public door: SiteService, SiteStateService, GroupStateService, GroupDirectoryService, GroupState, GroupStateCachePort. Other libraries import only from here (rule B17).<br>Behaviour: as the LLD 6.0 class row says. |
| Depends on | ST-TEN04-001-BE-18 (tests first); Port GroupStateCachePort; stand-in: NoGroupStateCacheService (no cache) |
| Test first | No test id of its own. Written first in ST-TEN04-001-BE-18. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-001-BE-02 SiteModel: site_id, tenant_id, name, name_key, status (active, deactivated), cre

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/sites/models/site_model.py` (New) |
| Classes and methods | SiteModel: site_id, tenant_id, name, name_key, status (active, deactivated), created_at, updated_at; unique (tenant_id, name_key) |
| What to do | Write the model: SiteModel: site_id, tenant_id, name, name_key, status (active, deactivated), created_at, updated_at; unique (tenant_id, name_key).<br>DR-08: Flat model: the `sites` table is the one entry table; the group id a terminal sends is the site_id as text; no `groups` table (open points B-01, D-01 decided).<br>Behaviour: as the LLD 6.0 class row says. |
| Depends on | ST-TEN04-001-BE-18 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN04-001-BE-18. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-001-BE-03 GroupState: active, deactivated, unknown

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/sites/enums/group_state_enum.py` (New) |
| Classes and methods | GroupState: active, deactivated, unknown |
| What to do | Write the enum: GroupState: active, deactivated, unknown.<br>Behaviour: as the LLD 6.0 class row says. |
| Depends on | ST-TEN04-001-BE-18 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN04-001-BE-18. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-001-BE-04 Alembic revision: table sites with status column, name_key and the unique index;

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/migrations/versions/0008_sites.py` (New)<br>DR-11: LLD says `backend/migrations/versions/0003_sites.py`; the register wins. |
| Classes and methods | Alembic revision: table sites with status column, name_key and the unique index; row-level security is applied by EPIC-SEC-01 (migration 0004) |
| What to do | Write the Alembic revision: Alembic revision: table sites with status column, name_key and the unique index; row-level security is applied by EPIC-SEC-01 (migration 0004). Reversible; run it on an empty database and on one with data.<br>DR-11: Migration number 0008 `sites` (LLD says `0003_sites`). Row-level security is migration 0004 (LLD says 0006). api_keys is 0009 and site_policies 0010.<br>Behaviour: as the LLD 6.0 class row says. |
| Depends on | ST-TEN04-001-BE-18 (tests first); ST-TEN04-001-BE-02 |
| Test first | No test id of its own. Written first in ST-TEN04-001-BE-18. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-001-BE-05 SiteNotFoundException (NOT_FOUND, the same body for another tenant's id)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/sites/errors/site_not_found_exception.py` (New) |
| Classes and methods | SiteNotFoundException (NOT_FOUND, the same body for another tenant's id) |
| What to do | Write the exception class(es): SiteNotFoundException (NOT_FOUND, the same body for another tenant's id). The body carries a code and a hint only, never user data.<br>Behaviour: as the LLD 6.0 class row says. |
| Depends on | ST-TEN04-001-BE-18 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN04-001-BE-18. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-001-BE-06 RolePermissionPolicy: add permissions sites.read (20001, 20002) and sites.write 

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/access/policies/role_permission_policy.py` (Extend) (file of its owner, not yet in the skeleton) |
| Classes and methods | RolePermissionPolicy: add permissions sites.read (20001, 20002) and sites.write (20001 only); 10001 and 10002 have none |
| What to do | Add the data rows to the platform class that EPIC-SEC-01 owns: RolePermissionPolicy: add permissions sites.read (20001, 20002) and sites.write (20001 only); 10001 and 10002 have none. Rows only; no new logic.<br>DR-20: Platform roles 10001 and 10002 are refused on tenant routes (the blue criterion AC-SEC-TEN-11-10 is decided).<br>Behaviour: as the LLD 6.0 class row says.<br>Call the platform class; do not rebuild it: Reuse RolePermissionPolicy (EPIC-SEC-01). |
| Depends on | ST-TEN04-001-BE-18 (tests first); Reuse RolePermissionPolicy (EPIC-SEC-01) |
| Test first | TC-TEN04-001-S02. Written first in ST-TEN04-001-BE-18. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| OWASP | A01 · AC-SEC-TEN-11-10 · Platform users 10001 and 10002 are refused on a tenant's sites and groups (B-07) |
| Done when | the unit tests that touch this file pass; the security test S02 of AC-SEC-TEN-11-10 passes, and `@owasp A01 AC-SEC-TEN-11-10` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-001-BE-07 NoStoreMiddleware: add /admin/v1/sites* to the sensitive route list

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/middleware/no_store_middleware.py` (Extend) (file of its owner, not yet in the skeleton) |
| Classes and methods | NoStoreMiddleware: add /admin/v1/sites* to the sensitive route list |
| What to do | Add the data rows to the platform class that EPIC-SEC-01 owns: NoStoreMiddleware: add /admin/v1/sites* to the sensitive route list. Rows only; no new logic.<br>Behaviour: as the LLD 6.0 class row says. |
| Depends on | ST-TEN04-001-BE-18 (tests first); Reuse NoStoreMiddleware (EPIC-SEC-01) |
| Test first | No test id of its own. Written first in ST-TEN04-001-BE-18. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-001-BE-08 sites_router: list_sites (GET /admin/v1/sites)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/workspace/sites_router.py` (Extend) |
| Classes and methods | sites_router: list_sites (GET /admin/v1/sites) |
| What to do | Add the route handler in the router file. Keep it thin: guard, schema, one service call, presenter. No business rule here. Handler: sites_router: list_sites (GET /admin/v1/sites).<br>Steps, in order:<br>1. Guard: valid session, role sites.read (Tenant Admin or Viewer); a platform user is refused with a security-log entry (SessionAuthenticationService.authenticate; RolePermissionPolicy.is_allowed).<br>2. Turn the tenant from the session into a scope object (TenantScopeService.scope_for).<br>Call the platform class; do not rebuild it: Reuse SessionAuthenticationService (EPIC-SEC-01); Reuse session and role guards (EPIC-SEC-01). |
| Depends on | ST-TEN04-001-BE-18 (tests first); ST-TEN04-001-BE-09; ST-TEN04-001-BE-10; ST-TEN04-001-BE-11; ST-TEN04-001-BE-12; Reuse SessionAuthenticationService (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse TenantScopeService (EPIC-SEC-01); Reuse session and role guards (EPIC-SEC-01) |
| Test first | TC-TEN04-001-J01, TC-TEN04-001-P01, TC-TEN04-001-S01. Written first in ST-TEN04-001-BE-18. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table |
| OWASP | A01 · AC-SEC-TEN-11-04 · A call with no valid sign-in lists or changes nothing<br>A07 · AC-SEC-TEN-11-04 · A call with no valid sign-in is refused; the page goes to sign-in and draws nothing |
| Done when | tests J01, P01 pass; the security test S01 of AC-SEC-TEN-11-04 passes, and `@owasp A01 AC-SEC-TEN-11-04` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401: S01; 403: J01, S02; 404: J03; 500 and network: no internal text in the body; shared handler tests of EPIC-SEC-01 (no 500 branch is added here)<br>Not applicable: rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-001-BE-09 SiteListQuery: validate_state (active, deactivated, all)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/workspace/site_list_query_schema.py` (New) |
| Classes and methods | SiteListQuery: validate_state (active, deactivated, all) |
| What to do | Write the request or response model: SiteListQuery: validate_state (active, deactivated, all). Refuse unknown fields; validate before any work; a reply never holds a photo, a template or a secret.<br>Steps, in order:<br>1. Validate `state` (active, deactivated, all; default all) (SiteListQuery.validate_state). |
| Depends on | ST-TEN04-001-BE-18 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN04-001-BE-18. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-001-BE-10 SiteItem: site_id, name, employee_count, state; SiteListResponse: items

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/workspace/site_response_schema.py` (New) |
| Classes and methods | SiteItem: site_id, name, employee_count, state; SiteListResponse: items |
| What to do | Write the request or response model: SiteItem: site_id, name, employee_count, state; SiteListResponse: items. Refuse unknown fields; validate before any work; a reply never holds a photo, a template or a secret.<br>Behaviour: as the LLD 6.1 class row says. |
| Depends on | ST-TEN04-001-BE-18 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN04-001-BE-18. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-001-BE-11 SitePresenter: present_list, present_item

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/presenters/site_presenter.py` (New) |
| Classes and methods | SitePresenter: present_list, present_item |
| What to do | Write the presenter: SitePresenter: present_list, present_item. It shapes the reply and drops everything not listed.<br>Steps, in order:<br>1. Shape the rows (site_id, name, employee_count, state) with no-store headers (SitePresenter.present_list; NoStoreMiddleware.dispatch). |
| Depends on | ST-TEN04-001-BE-18 (tests first); ST-TEN04-001-BE-09; ST-TEN04-001-BE-10; Reuse NoStoreMiddleware (EPIC-SEC-01) |
| Test first | No test id of its own. Written first in ST-TEN04-001-BE-18. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-001-BE-12 SiteService: list_sites

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/sites/services/site_service.py` (New) |
| Classes and methods | SiteService: list_sites |
| What to do | Write the service: SiteService: list_sites. Keep each method under 30 lines and the class under 250.<br>Steps, in order:<br>1. Guard: valid session, role sites.read (Tenant Admin or Viewer); a platform user is refused with a security-log entry (SessionAuthenticationService.authenticate; RolePermissionPolicy.is_allowed).<br>2. Turn the tenant from the session into a scope object (TenantScopeService.scope_for).<br>3. Validate `state` (active, deactivated, all; default all) (SiteListQuery.validate_state).<br>4. Read the tenant's entries ordered by name (bound parameters, tenant filter) (DatabaseSiteRepository.list_with_counts).<br>5. Read employee counts per group in one grouped read and join them in memory (EmployeeCountPort.count_by_group).<br>6. Shape the rows (site_id, name, employee_count, state) with no-store headers (SitePresenter.present_list; NoStoreMiddleware.dispatch). |
| Depends on | ST-TEN04-001-BE-18 (tests first); ST-TEN04-001-BE-13; ST-TEN04-001-BE-05; ST-TEN04-001-BE-15; ST-TEN04-001-BE-02; ST-TEN04-001-BE-03; ST-TEN04-001-BE-16; ST-TEN04-001-BE-17; Reuse SessionAuthenticationService (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse TenantScopeService (EPIC-SEC-01); Reuse NoStoreMiddleware (EPIC-SEC-01); Port EmployeeCountPort (EPIC-TEN-02 (employees table)); stand-in: FixedEmployeeCounts in unit tests |
| Test first | TC-TEN04-001-J01, TC-TEN04-001-P01, TC-TEN04-001-J02, TC-TEN04-001-P02, TC-TEN04-001-J03, TC-TEN04-001-P03. Written first in ST-TEN04-001-BE-18. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table |
| Done when | tests J01, P01, J02, P02, J03, P03 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-001-BE-13 SiteRepository: list_with_counts, get, insert, rename, set_state, count, name_ke

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/sites/repositories/site/contract.py` (New) |
| Classes and methods | SiteRepository: list_with_counts, get, insert, rename, set_state, count, name_key_exists |
| What to do | Declare the repository contract (a Protocol): SiteRepository: list_with_counts, get, insert, rename, set_state, count, name_key_exists. Every method takes the tenant scope.<br>Steps, in order:<br>1. Read the tenant's entries ordered by name (bound parameters, tenant filter) (DatabaseSiteRepository.list_with_counts). |
| Depends on | ST-TEN04-001-BE-18 (tests first); ST-TEN04-001-BE-02 |
| Test first | No test id of its own. Written first in ST-TEN04-001-BE-18. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-001-BE-14 DatabaseSiteRepository: list_with_counts, get (tenant filter on every method)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/sites/repositories/site/database.py` (New)<br>`backend/libs/sites/repositories/site/__init__.py` (New) |
| Classes and methods | DatabaseSiteRepository: list_with_counts, get (tenant filter on every method) |
| What to do | Write the database repository: DatabaseSiteRepository: list_with_counts, get (tenant filter on every method). Bound parameters only, and the tenant filter on every method.<br>Steps, in order:<br>1. Read the tenant's entries ordered by name (bound parameters, tenant filter) (DatabaseSiteRepository.list_with_counts).<br>Call the platform class; do not rebuild it: Reuse TenantScopeService (EPIC-SEC-01). |
| Depends on | ST-TEN04-001-BE-18 (tests first); ST-TEN04-001-BE-13; ST-TEN04-001-BE-02; ST-TEN04-001-BE-04; Reuse TenantScopeService (EPIC-SEC-01) |
| Test first | TC-TEN04-001-J03, TC-TEN04-001-P03. Written first in ST-TEN04-001-BE-18. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table |
| OWASP | A01 · AC-SEC-TEN-11-02 · The id of a site of tenant B in a rename or state call changes and returns nothing; same answer as 'not found' |
| Done when | tests J03, P03 pass; the security test  of AC-SEC-TEN-11-02 passes, and `@owasp A01 AC-SEC-TEN-11-02` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-001-BE-15 EmployeeCountPort: count_by_group(scope)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/sites/ports/employee_count_port.py` (New) |
| Classes and methods | EmployeeCountPort: count_by_group(scope) |
| What to do | Declare the port: EmployeeCountPort: count_by_group(scope). The adapter and the stand-in implement it.<br>Steps, in order:<br>1. Read employee counts per group in one grouped read and join them in memory (EmployeeCountPort.count_by_group). |
| Depends on | ST-TEN04-001-BE-18 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN04-001-BE-18. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-001-BE-16 EmployeeCountService: count_by_group (one grouped read of employees of the tenan

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/employees/services/employee_count_service.py` (New) |
| Classes and methods | EmployeeCountService: count_by_group (one grouped read of employees of the tenant) |
| What to do | Write the adapter: EmployeeCountService: count_by_group (one grouped read of employees of the tenant). It implements the port named in the LLD and is the only place that touches the other library.<br>Behaviour: as the LLD 6.1 class row says. |
| Depends on | ST-TEN04-001-BE-18 (tests first); ST-TEN04-001-BE-15 |
| Test first | TC-TEN04-001-J02, TC-TEN04-001-P02. Written first in ST-TEN04-001-BE-18. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 |
| Done when | tests J02, P02 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-001-BE-17 GroupDirectoryService: find_group_ids_by_name, names_for, get_group

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/sites/services/group_directory_service.py` (New) |
| Classes and methods | GroupDirectoryService: find_group_ids_by_name, names_for, get_group |
| What to do | Write the adapter: GroupDirectoryService: find_group_ids_by_name, names_for, get_group. It implements the port named in the LLD and is the only place that touches the other library.<br>DR-08: One group per employee in Phase 1; the group id is the site_id as text (open point B-05 decided).<br>Behaviour: as the LLD 6.1 class row says. |
| Depends on | ST-TEN04-001-BE-18 (tests first); ST-TEN04-001-BE-15 |
| Test first | No test id of its own. Written first in ST-TEN04-001-BE-18. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-001-BE-18 SiteServiceTests, GroupDirectoryServiceTests (J)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/sites/services/test_site_service.py` (New) |
| Classes and methods | SiteServiceTests, GroupDirectoryServiceTests (J) |
| What to do | Write the tests of the story from the criteria in section 2: SiteServiceTests, GroupDirectoryServiceTests (J). Each test starts as a failing placeholder and becomes real as the cards are built.<br>Also create the P file `backend/tests/api/test_us_ten04_001.py` and the S file `backend/tests/security/test_us_ten04_001.py` (suggested names) for the P and S cases of section 2. |
| Depends on | Nothing in this story |
| Test first | This card is the test pack. Tests: J01, P01, J02, P02, J03, P03, S01, S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 |
| Done when | every test of the story exists, failed for the right reason before the code, and passes at the end; S tests are saved under `.../test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

## 6. Trace of the sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-TEN04-001-BE-01 | - | - | backend/libs/sites/__init__.py | 6.0 |
| ST-TEN04-001-BE-02 | - | - | backend/libs/sites/models/site_model.py | 6.0 |
| ST-TEN04-001-BE-03 | - | - | backend/libs/sites/enums/group_state_enum.py | 6.0 |
| ST-TEN04-001-BE-04 | - | - | backend/migrations/versions/0008_sites.py | 6.0 |
| ST-TEN04-001-BE-05 | - | - | backend/libs/sites/errors/site_not_found_exception.py | 6.0 |
| ST-TEN04-001-BE-06 | TEN04-001-A5 | S02 | backend/libs/access/policies/role_permission_policy.py | 6.0 |
| ST-TEN04-001-BE-07 | - | - | backend/apps/admin_api/middleware/no_store_middleware.py | 6.0 |
| ST-TEN04-001-BE-08 | TEN04-001-A1, TEN04-001-A4 | J01, P01, S01 | backend/apps/admin_api/routers/workspace/sites_router.py | 6.1 |
| ST-TEN04-001-BE-09 | - | - | backend/apps/admin_api/schemas/workspace/site_list_query_schema.py | 6.1 |
| ST-TEN04-001-BE-10 | - | - | backend/apps/admin_api/schemas/workspace/site_response_schema.py | 6.1 |
| ST-TEN04-001-BE-11 | - | - | backend/apps/admin_api/presenters/site_presenter.py | 6.1 |
| ST-TEN04-001-BE-12 | TEN04-001-A1, TEN04-001-A2, TEN04-001-A3 | J01, P01, J02, P02, J03, P03 | backend/libs/sites/services/site_service.py | 6.1 |
| ST-TEN04-001-BE-13 | - | - | backend/libs/sites/repositories/site/contract.py | 6.1 |
| ST-TEN04-001-BE-14 | TEN04-001-A3 | J03, P03 | backend/libs/sites/repositories/site/database.py and __init__.py | 6.1 |
| ST-TEN04-001-BE-15 | - | - | backend/libs/sites/ports/employee_count_port.py | 6.1 |
| ST-TEN04-001-BE-16 | TEN04-001-A2 | J02, P02 | backend/libs/employees/services/employee_count_service.py | 6.1 |
| ST-TEN04-001-BE-17 | - | - | backend/libs/sites/services/group_directory_service.py | 6.1 |
| ST-TEN04-001-BE-18 | - | - | backend/libs/sites/services/test_site_service.py | 6.1 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD when pass 2 exists; until then build from the LLD steps named on the card.
- Test first: write the tests of the test-pack card from the criteria, watch them fail, then write the code.
- Update the LLD in the same change when the code differs from it. Where the decision register and the LLD differ, the register wins.
- Status values in the class block: pseudo, then elaborated, then built. A control class is built only when its S test passes.
- No secret, photo, template or personal value in a log line, an error body or a test output.
- Reuse the platform classes of EPIC-SEC-01 by name; do not copy them. Their method names are placeholders until its LLD is accepted.
- Keep to the limits: no class over 250 lines, no method over 30.

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| B-01 | Flat model (FRD and page) against two levels (Annex D.4 and HLD A.3) | {blue}Flat for Phase 1: one table sites; amend Annex D and A.3{/blue} | Decided by the register: DR-08 |
| B-02 | Group status and delete: HLD groups has no status; Annex D offers DELETE; FR-007.1 has no delete | {blue}Status on the one entry table; no DELETE{/blue} | Not yet; the owner decides |
| B-06 | The page does not show the identifier terminals send | {blue}Show the identifier read-only; fix 'never changes on rename' in FR-007.1{/blue} | Not yet; the owner decides |
| B-07 | Platform roles on a tenant's groups | {blue}No access; permission rows give none to 10001 and 10002{/blue} | Decided by the register: DR-20 |
| B-08 | Limits, name rules and deactivating while a bulk upload runs | {blue}Maximum 100, name 3 to 60; rows already queued continue, new rows are refused{/blue} | Not yet; the owner decides |
| R-01 | ST-TEN04-001-BE-04: the LLD names `backend/migrations/versions/0003_sites.py` | Use `backend/migrations/versions/0008_sites.py` | Decided by the register: DR-11 |
| T-01 | The LLD names the J test file only; the P, E, S and UX test files of this story are not in its tables | {blue}Use the suggested names in section 2 and add them to the LLD v0.2{/blue} | Not yet; the owner decides |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First sub-task document, written from LLD v0.1 pass 1 (no pseudo-code files yet) |
