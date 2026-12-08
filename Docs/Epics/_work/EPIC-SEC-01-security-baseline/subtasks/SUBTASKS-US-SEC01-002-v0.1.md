# Sub-tasks US-SEC01-002 Access control: tenant scope and record isolation - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-002 Access control: tenant scope and record isolation (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 10 (002-BE-01, 002-BE-02, 002-BE-03, 002-BE-04, 002-BE-05, 002-BE-06, 002-BE-07, 002-BE-08, 002-BE-09, 002-BE-10) |
| Cards changed by the register | 2 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a Tenant Admin I want a changed id in a request to never return or change another user's or tenant's record so that tenants stay apart.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-002-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-002-01 | AC-SEC-PLT-02 (security) | Given a signed-in user, when they change an ID in the request to another user's or another tenant's record, then the record is not returned or changed. | TC-SEC01-002-S01 | `TC-SEC01-002-S01`: `backend/tests/security/test_tenant_boundary.py` (ST-SEC01-002-BE-08): `test_changed_id_returns_nothing`, `test_rls_second_lock` | ST-SEC01-002-BE-05, ST-SEC01-002-BE-07, ST-SEC01-002-BE-08 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-002-BE-08 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-002-BE-08: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-002-BE-08 | TC-SEC01-002-S01 (all cases of the story, as placeholders) | `backend/tests/security/test_tenant_boundary.py` |
| 2 | ST-SEC01-002-BE-01 | unit file `test_tenant_scope_model.py` | TenantScope |
| 3 | ST-SEC01-002-BE-03 | unit file `test_tenant_dependency.py` | TenantDependency |
| 4 | ST-SEC01-002-BE-04 | unit file `test_admin_tenant_dependency.py` | AdminTenantDependency |
| 5 | ST-SEC01-002-BE-06 | unit file `test_tenant_context_service.py` | TenantContextService |
| 6 | ST-SEC01-002-BE-02 | unit file `test_tenant_scope_service.py` | TenantScopeService |
| 7 | ST-SEC01-002-BE-05 | TC-SEC01-002-S01; unit file `test_tenant_scoped_query_service.py` | TenantScopedQueryService |
| 8 | ST-SEC01-002-BE-09 | supporting test only | (Alembic set-up) |
| 9 | ST-SEC01-002-BE-07 | TC-SEC01-002-S01 | RlsHelper |
| 10 | ST-SEC01-002-BE-10 | supporting test only | (migration) |

## 5. The sub-tasks

### ST-SEC01-002-BE-01 - TenantScope

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/common/models/tenant_scope_model.py` - New<br>`backend/libs/common/models/test_tenant_scope_model.py` - New (unit test beside the class) |
| Classes and methods | **TenantScope**: `for_tenant(tenant_id, actor_id)`, `platform_wide(actor_id)`, `require_same_tenant(other_id)` |
| What to do | 1. Write the unit test file `backend/libs/common/models/test_tenant_scope_model.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/common/models/tenant_scope_model.py`.<br>3. Build what the LLD names: TenantScope: `for_tenant(tenant_id, actor_id)`, `platform_wide(actor_id)`, `require_same_tenant(other_id)`.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/common/models/test_tenant_scope_model.py` (supporting, no TC id; carries US-SEC01-002 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-002-BE-02 - TenantScopeService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/access/services/tenant_scope_service.py` - New<br>`backend/libs/access/services/test_tenant_scope_service.py` - New (unit test beside the class) |
| Classes and methods | **TenantScopeService**: `scope_for(principal, route_tenant_id=None)` |
| What to do | 1. Write the unit test file `backend/libs/access/services/test_tenant_scope_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/access/services/tenant_scope_service.py`.<br>3. Build what the LLD names: TenantScopeService: `scope_for(principal, route_tenant_id=None)`.<br>4. Steps of `TenantScopeService.scope_for` (LLD 6.1): 1. Key principal: scope is the key's tenant 2. Tenant user: scope is the user's tenant; **a route tenant that differs is refused and logged** 3. Platform role with a tenant in the route: scope is that tenant, the audit entry names it 4. Platform role with no tenant: `platform_wide` scope, only for routes marked platform<br>5. **Register DR-20:** Platform Super Administrator and Platform Support are refused on tenant routes: step 3 of the LLD (platform role with a tenant in the route gets that tenant scope) is replaced by a refusal that is logged. `platform_wide` scope stays only for routes marked platform.<br>6. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-002-BE-01 (TenantScope)<br>ST-SEC01-002-BE-06 (TenantContextService) |
| Test first | Unit test beside the class: `backend/libs/access/services/test_tenant_scope_service.py` (supporting, no TC id; carries US-SEC01-002 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table (`TenantScopeService.scope_for`) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 500, network failure, late call; one supporting case each (see ST-SEC01-002-BE-08); {blue}test_<branch> names are Suggested{/blue}<br>Identifiers in the path: format `^[A-Za-z0-9_-]{1,64}$` refused by `IdentifierPolicy` before the service; the route joins the hostile-input sweep and the company-scope manifest |


### ST-SEC01-002-BE-03 - TenantDependency

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/dependencies/tenant_dependency.py` - New<br>`backend/apps/recognition_api/dependencies/test_tenant_dependency.py` - New (unit test beside the class) |
| Classes and methods | **TenantDependency**: `__call__(principal)` returns the `TenantScope` from the key |
| What to do | 1. Write the unit test file `backend/apps/recognition_api/dependencies/test_tenant_dependency.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/apps/recognition_api/dependencies/tenant_dependency.py`.<br>3. Build what the LLD names: TenantDependency: `__call__(principal)` returns the `TenantScope` from the key.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-002-BE-01 (TenantScope) |
| Test first | Unit test beside the class: `backend/apps/recognition_api/dependencies/test_tenant_dependency.py` (supporting, no TC id; carries US-SEC01-002 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 500, network failure, late call; one supporting case each (see ST-SEC01-002-BE-08); {blue}test_<branch> names are Suggested{/blue}<br>Identifiers in the path: format `^[A-Za-z0-9_-]{1,64}$` refused by `IdentifierPolicy` before the service; the route joins the hostile-input sweep and the company-scope manifest |


### ST-SEC01-002-BE-04 - AdminTenantDependency

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/dependencies/admin_tenant_dependency.py` - New<br>`backend/apps/admin_api/dependencies/test_admin_tenant_dependency.py` - New (unit test beside the class) |
| Classes and methods | **AdminTenantDependency**: `__call__(principal, tenant_id_from_route)` |
| What to do | 1. Write the unit test file `backend/apps/admin_api/dependencies/test_admin_tenant_dependency.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/apps/admin_api/dependencies/admin_tenant_dependency.py`.<br>3. Build what the LLD names: AdminTenantDependency: `__call__(principal, tenant_id_from_route)`.<br>4. **Register DR-20:** `AdminTenantDependency` passes a platform session on a tenant route to `TenantScopeService`, which refuses it (and the reverse for a tenant role on a platform route).<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/apps/admin_api/dependencies/test_admin_tenant_dependency.py` (supporting, no TC id; carries US-SEC01-002 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 500, network failure, late call; one supporting case each (see ST-SEC01-002-BE-08); {blue}test_<branch> names are Suggested{/blue}<br>Identifiers in the path: format `^[A-Za-z0-9_-]{1,64}$` refused by `IdentifierPolicy` before the service; the route joins the hostile-input sweep and the company-scope manifest |


### ST-SEC01-002-BE-05 - TenantScopedQueryService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/database/services/tenant_scoped_query_service.py` - New<br>`backend/libs/database/services/test_tenant_scoped_query_service.py` - New (unit test beside the class) |
| Classes and methods | **TenantScopedQueryService**: `apply(statement, model, scope)` adds the tenant filter and refuses a missing scope |
| What to do | 1. Write the unit test file `backend/libs/database/services/test_tenant_scoped_query_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/database/services/tenant_scoped_query_service.py`.<br>3. Build what the LLD names: TenantScopedQueryService: `apply(statement, model, scope)` adds the tenant filter and refuses a missing scope.<br>4. Steps of `TenantScopedQueryService.apply` (LLD 6.1): 1. Add `tenant_id = :tenant` to the statement; **refuse a call without a scope** 2. The service has set `app.tenant_id` for row-level security, the second lock<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-002-BE-01 (TenantScope)<br>ST-SEC01-002-BE-06 (TenantContextService) |
| Test first | Unit test beside the class: `backend/libs/database/services/test_tenant_scoped_query_service.py` (supporting, no TC id; carries US-SEC01-002 and the criterion).<br>`TC-SEC01-002-S01` (AC-SEC-PLT-02) in `backend/tests/security/test_tenant_boundary.py` (card ST-SEC01-002-BE-08) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table (`TenantScopedQueryService.apply`) |
| OWASP | A01 · AC-SEC-PLT-02 · Tenant filter on every query; tenant comes from the credential, never the body (TenantScopedQueryService.apply) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-02` passes, and `@owasp A01 AC-SEC-PLT-02` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-002-BE-06 - TenantContextService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/database/services/tenant_context_service.py` - New<br>`backend/libs/database/services/test_tenant_context_service.py` - New (unit test beside the class) |
| Classes and methods | **TenantContextService**: `bind(session, scope)` sets `app.tenant_id` per transaction; `bind_platform(session)` uses the audited platform role |
| What to do | 1. Write the unit test file `backend/libs/database/services/test_tenant_context_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/database/services/tenant_context_service.py`.<br>3. Build what the LLD names: TenantContextService: `bind(session, scope)` sets `app.tenant_id` per transaction; `bind_platform(session)` uses the audited platform role.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/database/services/test_tenant_context_service.py` (supporting, no TC id; carries US-SEC01-002 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-002-BE-07 - RlsHelper

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/migrations/rls_helper.py` - New |
| Classes and methods | **RlsHelper**: `enable_for_table(op, table)` switches row-level security on and adds the `tenant_isolation` policy (every epic's migration calls it) |
| What to do | 1. Create `backend/migrations/rls_helper.py`. Write `upgrade()` as described in the row above and a matching `downgrade()`. Run upgrade, downgrade, upgrade on an empty PostgreSQL; call `RlsHelper.enable_for_table` for each tenant table where the LLD says so. |
| Depends on | ST-SEC01-002-BE-09 (Alembic set-up) |
| Test first | `TC-SEC01-002-S01` (AC-SEC-PLT-02) in `backend/tests/security/test_tenant_boundary.py` (card ST-SEC01-002-BE-08) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| OWASP | A01 · AC-SEC-PLT-02 · Row-level security is the second lock under the repository filter (RlsHelper.enable_for_table) |
| Done when | the security test `S01` of `AC-SEC-PLT-02` passes, and `@owasp A01 AC-SEC-PLT-02` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-002-BE-08 - TestTenantBoundary

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_tenant_boundary.py` - New |
| Classes and methods | **TestTenantBoundary**: `test_changed_id_returns_nothing(resource)`, `test_rls_second_lock(table)` (two tenants, every table, every role) |
| What to do | 1. Create `backend/tests/security/test_tenant_boundary.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-002-S01` (AC-SEC-PLT-02): `test_changed_id_returns_nothing`, `test_rls_second_lock`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-002-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Identifiers in the path: format `^[A-Za-z0-9_-]{1,64}$` refused by `IdentifierPolicy` before the service; the route joins the hostile-input sweep and the company-scope manifest |


### ST-SEC01-002-BE-09 - (Alembic set-up)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/migrations/env.py` - New<br>`backend/alembic.ini` - New |
| Classes and methods | (Alembic set-up): `env.py` imports the models only through `libs.database`; runs as the owner role, never as `fdapi_app` |
| What to do | 1. Create `backend/migrations/env.py`. Write `upgrade()` as described in the row above and a matching `downgrade()`. Run upgrade, downgrade, upgrade on an empty PostgreSQL; call `RlsHelper.enable_for_table` for each tenant table where the LLD says so. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}an upgrade, downgrade, upgrade check on an empty database{/blue} that carries US-SEC01-002; the story's cases are closed in ST-SEC01-002-BE-08. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-002-BE-10 - (migration)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/migrations/versions/0004_row_level_security.py` - New |
| Classes and methods | (migration): `upgrade()` calls `RlsHelper.enable_for_table` for every tenant table above; `downgrade()` |
| What to do | 1. Create `backend/migrations/versions/0004_row_level_security.py`. Write `upgrade()` as described in the row above and a matching `downgrade()`. Run upgrade, downgrade, upgrade on an empty PostgreSQL; call `RlsHelper.enable_for_table` for each tenant table where the LLD says so. |
| Depends on | ST-SEC01-002-BE-07 (RlsHelper)<br>ST-SEC01-002-BE-09 (Alembic set-up) |
| Test first | No test case of its own. Supporting test (no TC id): {blue}an upgrade, downgrade, upgrade check on an empty database{/blue} that carries US-SEC01-002; the story's cases are closed in ST-SEC01-002-BE-08. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-002-BE-01 | - | - | `backend/libs/common/models/tenant_scope_model.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-002-BE-02 | - | - | `backend/libs/access/services/tenant_scope_service.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-002-BE-03 | - | - | `backend/apps/recognition_api/dependencies/tenant_dependency.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-002-BE-04 | - | - | `backend/apps/admin_api/dependencies/admin_tenant_dependency.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-002-BE-05 | AC-SEC01-002-01 | TC-SEC01-002-S01 | `backend/libs/database/services/tenant_scoped_query_service.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-002-BE-06 | - | - | `backend/libs/database/services/tenant_context_service.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-002-BE-07 | AC-SEC01-002-01 | TC-SEC01-002-S01 | `backend/migrations/rls_helper.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-002-BE-08 | AC-SEC01-002-01 | TC-SEC01-002-S01 | `backend/tests/security/test_tenant_boundary.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-002-BE-09 | - | - | `backend/migrations/env.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-002-BE-10 | - | - | `backend/migrations/versions/0004_row_level_security.py` | EPIC-SEC-01 LLD 6.1 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 adds it to each card). Until then use the LLD steps table named in the card.
- Write the test first. The test-pack card holds the cases; each other card starts by turning its own cases from placeholder to real.
- Reuse, do not rebuild: where a card says `Reuse <class> (EPIC-...)`, call the class and test only the behaviour (DR-01).
- Update the LLD with the code. Status values in the class block: `pseudo`, `elaborated`, `built`. A control class is not `built` before its security test passes and `@owasp <code> <criterion>` is in its block.
- No secret, key, token, image or template in a log line, a reply or a test report.
- Class under 250 lines, method under 30 lines. Where the decision register and the LLD differ, the register applies.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | ST-SEC01-002-BE-02: register DR-20 applied. LLD says: step 3: platform role with a route tenant gets that tenant's scope. | {blue}Written as the register says: Platform Super Administrator and Platform Support are refused on tenant routes: step 3 of the LLD (platform role with a tenant in the route gets that tenant scope) is replaced by a refusal that is logged. `platform_wide` scope stays only for routes marked platform.{/blue} | Register DR-20 (decided) |
| 2 | ST-SEC01-002-BE-04: register DR-20 applied. LLD says: platform role may act on a route tenant. | {blue}Written as the register says: `AdminTenantDependency` passes a platform session on a tenant route to `TenantScopeService`, which refuses it (and the reverse for a tenant role on a platform route).{/blue} | Register DR-20 (decided) |
| 3 | LLD point 14: Plain data classes under `libs/common/models` (the structure document uses `models/` for tables) | {blue}Allow plain data classes there, or move them to `libs/common/ports`; the checker only needs the suffix{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
