# Sub-tasks US-SEC01-001 Access control: guards on every route, public list and refuse when a check fails - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-001 Access control: guards on every route, public list and refuse when a check fails (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 10 (001-BE-01, 001-BE-02, 001-BE-03, 001-BE-04, 001-BE-05, 001-BE-06, 001-BE-07, 001-BE-08, 001-BE-09, 001-BE-10) |
| Cards changed by the register | 1 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a Platform Super Admin I want every route to have a guard unless it is on the written public list, and any error inside a check to end in a refusal, so that a caller without the permission is always refused and the refusal is logged.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-001-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-001-01 | AC-SEC-PLT-01 (security) | Given a caller without the permission, when they call any protected route, then the server refuses with the standard error and writes a security-log entry. No route is open unless it is on the written public list (health check, sign-in, set-password, forgot-password, second-factor). | TC-SEC01-001-S01 | `TC-SEC01-001-S01`: `backend/tests/security/test_route_inventory.py`, `backend/tests/security/test_fail_closed.py` (ST-SEC01-001-BE-10): `test_every_route_has_guard_or_public_entry` | ST-SEC01-001-BE-05, ST-SEC01-001-BE-10 |
| AC-SEC01-001-02 | AC-SEC-PLT-23 (security) | Given an error inside a security check (permission lookup, token check, key check), when the request is handled, then it is refused with the standard error, never allowed. | TC-SEC01-001-S02 | `TC-SEC01-001-S02`: `backend/tests/security/test_route_inventory.py`, `backend/tests/security/test_fail_closed.py` (ST-SEC01-001-BE-10): `test_each_check_failing_ends_in_refusal` | ST-SEC01-001-BE-04, ST-SEC01-001-BE-05, ST-SEC01-001-BE-10 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-005-BE-03 | US-SEC01-005 - IdentifierPolicy | ST-SEC01-001-BE-03 |
| ST-SEC01-009-BE-03 | US-SEC01-009 - KeyStatusPolicy | ST-SEC01-001-BE-03 |
| ST-SEC01-011-BE-05 | US-SEC01-011 - KeyCacheService | ST-SEC01-001-BE-03 |
| ST-SEC01-013-BE-04 | US-SEC01-013 - KeyVerificationService | ST-SEC01-001-BE-03 |
| ST-SEC01-014-BE-02 | US-SEC01-014 - AdminUserModel, UserRepository | ST-SEC01-001-BE-04 |
| ST-SEC01-015-BE-01 | US-SEC01-015 - SessionTimePolicy | ST-SEC01-001-BE-04 |
| ST-SEC01-015-BE-03 | US-SEC01-015 - SessionService | ST-SEC01-001-BE-04 |
| ST-SEC01-003-BE-02 | US-SEC01-003 - RolePermissionPolicy | ST-SEC01-001-BE-05, ST-SEC01-001-BE-07 |
| ST-SEC01-018-BE-03 | US-SEC01-018 - AuditService | ST-SEC01-001-BE-05 |
| ST-SEC01-019-BE-01 | US-SEC01-019 - MetricsService, TracingService | ST-SEC01-001-BE-05 |
| ST-SEC01-019-BE-02 | US-SEC01-019 - SecurityLogService, LogSinkPort | ST-SEC01-001-BE-05 |
| ST-SEC01-026-BE-02 | US-SEC01-026 - BaseApiException, ServiceUnavailableException | ST-SEC01-001-BE-05 |
| ST-SEC01-002-BE-02 | US-SEC01-002 - TenantScopeService | ST-SEC01-001-BE-07 |
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-001-BE-10 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-001-BE-10: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-001-BE-10 | TC-SEC01-001-S01, TC-SEC01-001-S02 (all cases of the story, as placeholders) | `backend/tests/security/helpers/route_inventory_helper.py` |
| 2 | ST-SEC01-001-BE-01 | unit file `test_principal_model.py` | Principal |
| 3 | ST-SEC01-001-BE-02 | unit file `test_public_route_policy.py` | PublicRoutePolicy |
| 4 | ST-SEC01-001-BE-03 | unit file `test_api_key_authentication_service.py` | ApiKeyAuthenticationService |
| 5 | ST-SEC01-001-BE-04 | TC-SEC01-001-S02; unit file `test_session_authentication_service.py` | SessionAuthenticationService |
| 6 | ST-SEC01-001-BE-05 | TC-SEC01-001-S01, TC-SEC01-001-S02; unit file `test_access_guard_service.py` | AccessGuardService |
| 7 | ST-SEC01-001-BE-06 | supporting test only | UnauthorizedException, ForbiddenException |
| 8 | ST-SEC01-001-BE-07 | supporting test only | (door) |
| 9 | ST-SEC01-001-BE-08 | unit file `test_api_key_dependency.py` | ApiKeyDependency |
| 10 | ST-SEC01-001-BE-09 | unit file `test_session_dependency.py` | SessionDependency |

## 5. The sub-tasks

### ST-SEC01-001-BE-01 - Principal

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/common/models/principal_model.py` - New<br>`backend/libs/common/models/test_principal_model.py` - New (unit test beside the class) |
| Classes and methods | **Principal**: `is_key()`, `is_user()`, `has_scope(name)` |
| What to do | 1. Write the unit test file `backend/libs/common/models/test_principal_model.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/common/models/principal_model.py`.<br>3. Build what the LLD names: Principal: `is_key()`, `is_user()`, `has_scope(name)`.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/common/models/test_principal_model.py` (supporting, no TC id; carries US-SEC01-001 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-001-BE-02 - PublicRoutePolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/access/policies/public_route_policy.py` - New (class owned by EPIC-LGN-01, DR-04)<br>`backend/libs/access/policies/test_public_route_policy.py` - New (unit test beside the class) |
| Classes and methods | **PublicRoutePolicy**: `is_public(method, path)`; the five public routes are one constant |
| What to do | 1. Write the unit test file `backend/libs/access/policies/test_public_route_policy.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/access/policies/public_route_policy.py`.<br>3. Build what the LLD names: PublicRoutePolicy: `is_public(method, path)`; the five public routes are one constant.<br>4. **Register DR-04:** The public list has six routes: health check, sign-in, set-password, forgot-password, second-factor, and the public redeem route for `auth_links` (route owned by EPIC-LGN-01). One constant, changed only by decision.<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/access/policies/test_public_route_policy.py` (supporting, no TC id; carries US-SEC01-001 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-001-BE-03 - ApiKeyAuthenticationService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/access/services/api_key_authentication_service.py` - New<br>`backend/libs/access/services/test_api_key_authentication_service.py` - New (unit test beside the class) |
| Classes and methods | **ApiKeyAuthenticationService**: `authenticate(raw_key)` |
| What to do | 1. Write the unit test file `backend/libs/access/services/test_api_key_authentication_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/access/services/api_key_authentication_service.py`.<br>3. Build what the LLD names: ApiKeyAuthenticationService: `authenticate(raw_key)`.<br>4. Steps of `ApiKeyAuthenticationService.authenticate` (LLD 6.1): 1. Split `key_id.secret`; a malformed value gives the same refusal as a wrong key 2. Read the cached identity (60 seconds); on a miss call the verifier 3. **control:** Compare the SHA-256 of the full key in constant time; an unknown `key_id` still does a dummy compare 4. **Refuse a revoked key** (cache evicted at once on revoke) 5. Return `Principal(kind=key, tenant_id, scope)`; the tenant is the key's tenant<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-001-BE-01 (Principal)<br>ST-SEC01-005-BE-03 (IdentifierPolicy) - story 005<br>ST-SEC01-009-BE-03 (KeyStatusPolicy) - story 009<br>ST-SEC01-011-BE-05 (KeyCacheService) - story 011<br>ST-SEC01-013-BE-04 (KeyVerificationService) - story 013 |
| Test first | Unit test beside the class: `backend/libs/access/services/test_api_key_authentication_service.py` (supporting, no TC id; carries US-SEC01-001 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table (`ApiKeyAuthenticationService.authenticate`) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 500, network failure, late call; one supporting case each (see ST-SEC01-001-BE-10); {blue}test_<branch> names are Suggested{/blue} |


### ST-SEC01-001-BE-04 - SessionAuthenticationService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/access/services/session_authentication_service.py` - New<br>`backend/libs/access/services/test_session_authentication_service.py` - New (unit test beside the class) |
| Classes and methods | **SessionAuthenticationService**: `authenticate(access_token)` |
| What to do | 1. Write the unit test file `backend/libs/access/services/test_session_authentication_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/access/services/session_authentication_service.py`.<br>3. Build what the LLD names: SessionAuthenticationService: `authenticate(access_token)`.<br>4. Steps of `SessionAuthenticationService.authenticate` (LLD 6.1): 1. Hash the cookie value, load the session 2. **control:** Refuse when idle over 15 minutes, token older than 15 minutes, or revoked 3. **Read the user and the role from the database on every request** (a role change applies at once; a locked user is refused) 4. Return `Principal(kind=user, role, tenant_id)`<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-001-BE-01 (Principal)<br>ST-SEC01-014-BE-02 (UserRepository) - story 014<br>ST-SEC01-015-BE-01 (SessionTimePolicy) - story 015<br>ST-SEC01-015-BE-03 (SessionService) - story 015 |
| Test first | Unit test beside the class: `backend/libs/access/services/test_session_authentication_service.py` (supporting, no TC id; carries US-SEC01-001 and the criterion).<br>`TC-SEC01-001-S02` (AC-SEC-PLT-23) in `backend/tests/security/test_route_inventory.py`, `backend/tests/security/test_fail_closed.py` (card ST-SEC01-001-BE-10) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table (`SessionAuthenticationService.authenticate`) |
| OWASP | A01 · AC-SEC-PLT-23 · An error inside a security check ends in refusal (second code of the criterion) (SessionAuthenticationService.authenticate) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-23` passes, and `@owasp A01 AC-SEC-PLT-23` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Branch table: 401, 403, 500, network failure, late call; one supporting case each (see ST-SEC01-001-BE-10); {blue}test_<branch> names are Suggested{/blue}<br>Late call: a call still on its way when the session ends or the key is revoked is refused with the same standard body; {blue}one supporting case{/blue} |


### ST-SEC01-001-BE-05 - AccessGuardService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/access/services/access_guard_service.py` - New<br>`backend/libs/access/services/test_access_guard_service.py` - New (unit test beside the class) |
| Classes and methods | **AccessGuardService**: `authorize_key(raw_key, permission)`, `authorize_session(token, permission, route_tenant_id)`, `refuse(reason, request_ctx)` |
| What to do | 1. Write the unit test file `backend/libs/access/services/test_access_guard_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/access/services/access_guard_service.py`.<br>3. Build what the LLD names: AccessGuardService: `authorize_key(raw_key, permission)`, `authorize_session(token, permission, route_tenant_id)`, `refuse(reason, request_ctx)`.<br>4. Steps of `AccessGuardService.authorize_key` and `authorize_session` (LLD 6.1): 1. Authenticate, then ask the role policy 2. **control:** Any exception inside steps 1 to 2 is caught: call `refuse` and raise `ServiceUnavailableException`; never return a principal<br>5. Steps of `AccessGuardService.refuse` (LLD 6.1): 1. Write the security-log line, the audit entry (best effort) and the counter 2. **control:** A failure of the log or audit write never turns a refusal into an allow<br>6. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-003-BE-02 (RolePermissionPolicy) - story 003<br>ST-SEC01-018-BE-03 (AuditService) - story 018<br>ST-SEC01-019-BE-01 (MetricsService) - story 019<br>ST-SEC01-019-BE-02 (SecurityLogService) - story 019<br>ST-SEC01-026-BE-02 (ServiceUnavailableException) - story 026 |
| Test first | Unit test beside the class: `backend/libs/access/services/test_access_guard_service.py` (supporting, no TC id; carries US-SEC01-001 and the criterion).<br>`TC-SEC01-001-S01` (AC-SEC-PLT-01) in `backend/tests/security/test_route_inventory.py`, `backend/tests/security/test_fail_closed.py` (card ST-SEC01-001-BE-10)<br>`TC-SEC01-001-S02` (AC-SEC-PLT-23) in `backend/tests/security/test_route_inventory.py`, `backend/tests/security/test_fail_closed.py` (card ST-SEC01-001-BE-10) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table (`AccessGuardService.authorize_key` and `authorize_session`, `AccessGuardService.refuse`) |
| OWASP | A01 · AC-SEC-PLT-01 · Every route has a guard or is on the five-route public list; a refusal is logged (AccessGuardService.authorize_key)<br>A04 · AC-SEC-PLT-23 · A check that cannot decide refuses and never allows (AccessGuardService.refuse) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-01` passes, and `@owasp A01 AC-SEC-PLT-01` is in the class block of the pseudo-code; the security test `S02` of `AC-SEC-PLT-23` passes, and `@owasp A04 AC-SEC-PLT-23` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Branch table: 401, 403, 500, network failure, late call; one supporting case each (see ST-SEC01-001-BE-10); {blue}test_<branch> names are Suggested{/blue} |


### ST-SEC01-001-BE-06 - UnauthorizedException, ForbiddenException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/errors/unauthorized_exception.py` - New<br>`backend/libs/common/errors/forbidden_exception.py` - New |
| Classes and methods | **UnauthorizedException**, **ForbiddenException**: reason codes `UNAUTHORIZED` (401), `FORBIDDEN` (403) |
| What to do | 1. Create `backend/libs/common/errors/unauthorized_exception.py`; Create `backend/libs/common/errors/forbidden_exception.py`.<br>2. Build what the LLD names: UnauthorizedException, ForbiddenException: reason codes `UNAUTHORIZED` (401), `FORBIDDEN` (403).<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-SEC01-001; the story's cases are closed in ST-SEC01-001-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-001-BE-07 - (door)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/access/__init__.py` - Extend (exists in skeleton) |
| Classes and methods | (door): `__all__` lists the classes above |
| What to do | 1. Open `backend/libs/access/__init__.py`. Replace the empty `__all__` with the public names of the library: `RolePermissionPolicy`, `PublicRoutePolicy`, `ApiKeyAuthenticationService`, `SessionAuthenticationService`, `TenantScopeService`, `AccessGuardService`, `UnauthorizedException`, `ForbiddenException`. |
| Depends on | ST-SEC01-003-BE-02 (RolePermissionPolicy) - story 003<br>ST-SEC01-001-BE-02 (PublicRoutePolicy)<br>ST-SEC01-001-BE-03 (ApiKeyAuthenticationService)<br>ST-SEC01-001-BE-04 (SessionAuthenticationService)<br>ST-SEC01-002-BE-02 (TenantScopeService) - story 002<br>ST-SEC01-001-BE-05 (AccessGuardService)<br>ST-SEC01-001-BE-06 (UnauthorizedException) |
| Test first | No test case of its own. Supporting test (no TC id): {blue}an import check that every name in `__all__` resolves{/blue} that carries US-SEC01-001; the story's cases are closed in ST-SEC01-001-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-001-BE-08 - ApiKeyDependency

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/dependencies/api_key_dependency.py` - New<br>`backend/apps/recognition_api/dependencies/test_api_key_dependency.py` - New (unit test beside the class) |
| Classes and methods | **ApiKeyDependency**: `__call__(request)` reads `X-API-Key`, one call to `AccessGuardService.authorize_key` |
| What to do | 1. Write the unit test file `backend/apps/recognition_api/dependencies/test_api_key_dependency.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/apps/recognition_api/dependencies/api_key_dependency.py`.<br>3. Build what the LLD names: ApiKeyDependency: `__call__(request)` reads `X-API-Key`, one call to `AccessGuardService.authorize_key`.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-001-BE-05 (AccessGuardService) |
| Test first | Unit test beside the class: `backend/apps/recognition_api/dependencies/test_api_key_dependency.py` (supporting, no TC id; carries US-SEC01-001 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 500, network failure, late call; one supporting case each (see ST-SEC01-001-BE-10); {blue}test_<branch> names are Suggested{/blue}<br>Identifiers in the path: format `^[A-Za-z0-9_-]{1,64}$` refused by `IdentifierPolicy` before the service; the route joins the hostile-input sweep and the company-scope manifest |


### ST-SEC01-001-BE-09 - SessionDependency

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/dependencies/session_dependency.py` - New<br>`backend/apps/admin_api/dependencies/test_session_dependency.py` - New (unit test beside the class) |
| Classes and methods | **SessionDependency**: `__call__(request)` reads the session cookie, calls `AccessGuardService.authorize_session` |
| What to do | 1. Write the unit test file `backend/apps/admin_api/dependencies/test_session_dependency.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/apps/admin_api/dependencies/session_dependency.py`.<br>3. Build what the LLD names: SessionDependency: `__call__(request)` reads the session cookie, calls `AccessGuardService.authorize_session`.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-001-BE-05 (AccessGuardService) |
| Test first | Unit test beside the class: `backend/apps/admin_api/dependencies/test_session_dependency.py` (supporting, no TC id; carries US-SEC01-001 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 500, network failure, late call; one supporting case each (see ST-SEC01-001-BE-10); {blue}test_<branch> names are Suggested{/blue}<br>Late call: a call still on its way when the session ends or the key is revoked is refused with the same standard body; {blue}one supporting case{/blue} |


### ST-SEC01-001-BE-10 - RouteInventoryHelper, TestRouteInventory, TestFailClosed

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/helpers/route_inventory_helper.py` - New<br>`backend/tests/security/test_route_inventory.py` - New<br>`backend/tests/security/test_fail_closed.py` - New |
| Classes and methods | **RouteInventoryHelper**, **TestRouteInventory**, **TestFailClosed**: `list_routes(app)`; `test_every_route_has_guard_or_public_entry`; `test_each_check_failing_ends_in_refusal` |
| What to do | 1. Create `backend/tests/security/helpers/route_inventory_helper.py`, `backend/tests/security/test_route_inventory.py`, `backend/tests/security/test_fail_closed.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-001-S01` (AC-SEC-PLT-01): `test_every_route_has_guard_or_public_entry`<br>`TC-SEC01-001-S02` (AC-SEC-PLT-23): `test_each_check_failing_ends_in_refusal`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| OWASP | A01 · AC-SEC-PLT-01 · Route inventory test fails when a route has no guard and is not public (RouteInventoryHelper.list_routes) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-001-S01, TC-SEC01-001-S02; the security test `S01` of `AC-SEC-PLT-01` passes, and `@owasp A01 AC-SEC-PLT-01` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Identifiers in the path: format `^[A-Za-z0-9_-]{1,64}$` refused by `IdentifierPolicy` before the service; the route joins the hostile-input sweep and the company-scope manifest |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-001-BE-01 | - | - | `backend/libs/common/models/principal_model.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-001-BE-02 | - | - | `backend/libs/access/policies/public_route_policy.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-001-BE-03 | - | - | `backend/libs/access/services/api_key_authentication_service.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-001-BE-04 | AC-SEC01-001-02 | TC-SEC01-001-S02 | `backend/libs/access/services/session_authentication_service.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-001-BE-05 | AC-SEC01-001-01, AC-SEC01-001-02 | TC-SEC01-001-S01, TC-SEC01-001-S02 | `backend/libs/access/services/access_guard_service.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-001-BE-06 | - | - | `backend/libs/common/errors/unauthorized_exception.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-001-BE-07 | - | - | `backend/libs/access/__init__.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-001-BE-08 | - | - | `backend/apps/recognition_api/dependencies/api_key_dependency.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-001-BE-09 | - | - | `backend/apps/admin_api/dependencies/session_dependency.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-001-BE-10 | AC-SEC01-001-01, AC-SEC01-001-02 | TC-SEC01-001-S01, TC-SEC01-001-S02 | `backend/tests/security/helpers/route_inventory_helper.py` | EPIC-SEC-01 LLD 6.1 |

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
| 1 | ST-SEC01-001-BE-02: register DR-04 applied. LLD says: five public routes. | {blue}Written as the register says: The public list has six routes: health check, sign-in, set-password, forgot-password, second-factor, and the public redeem route for `auth_links` (route owned by EPIC-LGN-01). One constant, changed only by decision.{/blue} | Register DR-04 (decided) |
| 2 | LLD point 6: Role read or cached per request | {blue}Read from the database on every request, no cache{/blue} | Open |
| 3 | LLD point 15: Same class name in both apps for the thin middleware and dependencies | {blue}Keep (apps never import each other); the two files stay under 25 lines{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
