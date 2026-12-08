# Sub-tasks US-TEN06-001 Read the tenant's policy values and allowed ranges (server)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As the server, return the tenant's own values and the ranges they must stay inside, and nobody else's. This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN06-001 Read the tenant's policy values and allowed ranges (server) |
| Epic | EPIC-TEN-06 Match strictness and policy |
| Story type and size | BE (back end), size Medium |
| Actor and trigger | Tenant Administrator (through the console). The Match Strictness and Policy page loads. |
| Built from | `stories.json` (US-TEN06-001); LLD `LLD-EPIC-TEN-06-match-strictness-and-policy-v0.1.md` (6.1 Slice A); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns C-TEN06-01; uses C-TEN06-04 |
| FRD | FR-009.1, FR-009.2, FR-009.3 |
| Sub-tasks | 12 (BE-01 to BE-12) |
| Acceptance criteria | 7 (3 functional, 4 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN06-001-<letter><nn>`. J = unit test (pytest), P = API test (pytest); S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN06-001-AC01 | AC-TEN-13-01 | Given a Tenant Administrator, when the policy is read, then the reply holds the tenant's current match strictness (the platform default 0.42 until changed), the allowed range, the presence limits and the live-person pass mark. | TC-TEN06-001-J01, TC-TEN06-001-P01 | BE-06, BE-07, BE-08, BE-10 |
| TEN06-001-AC02 | AC-TEN-13-08 | {blue}Given that ABC has not asked for per-group values, when the policy is read, then the scope is the whole tenant only; a group or site identifier in the request is not accepted (decision T-D5). | TC-TEN06-001-J02, TC-TEN06-001-P02 | BE-07, BE-08 |
| TEN06-001-AC03 | AC-TEN-13-12 | {blue}Given a Viewer who reaches the page, when the policy is read, then the values are returned for reading (suggested; Appendix B point 4 may withdraw it). | TC-TEN06-001-J03, TC-TEN06-001-P03 | BE-09 |
| TEN06-001-AC04 | AC-SEC-TEN-13-01 | Given a signed-in administrator of tenant A, when they read the policy and put another tenant's identifier or site in the request, then the server returns nothing of tenant B, refuses with the standard error and records the attempt; the tenant is always taken from the session. | TC-TEN06-001-S01 (security) | BE-09 |
| TEN06-001-AC05 | AC-SEC-TEN-13-03 | Given a Platform Super Admin or Platform Support user, when they call the tenant policy read or save, then the server refuses it with the standard error until a decision gives them a right (Appendix B point 5). | TC-TEN06-001-S02 (security) | BE-09 |
| TEN06-001-AC06 | AC-SEC-TEN-13-04 | Given a request without a valid session or after the 15-minute idle limit, when it calls the policy routes, then it is refused and nothing is returned or saved. | TC-TEN06-001-S03 (security) | BE-09 |
| TEN06-001-AC07 | AC-SEC-TEN-13-10 | Given any failure of the policy routes, when the server answers, then the body is the standard failure body without stack, query or library names. | TC-TEN06-001-S04 (security) | BE-10 |

Contract checks (C): the LLD test plan counts 2 for this story, named `TC-TEN06-001-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN06-001-BE-10. LLD counts for this story: J 3, P 3, E 0, C 2, S 4.

## 3. What must exist first

This epic reserves no foundation sub-task (story number 000). What every slice stands on is the thin foundation of LLD section 6.0. Each item is built by another epic, so it is not a card here; until it exists the stand-in below is used in the tests.

| Item | Owner | Stand-in until it exists |
|---|---|---|
| `TenantScopeService` (tenant from session), `SessionAuthenticationService` | EPIC-SEC-01 (US-SEC01-001, 002), EPIC-LGN-01 | Fake session with a tenant and a role in tests |
| `RolePermissionPolicy` (roles 10001, 10002, 20001, 20002) | EPIC-SEC-01 (US-SEC01-001, 003) | Permission table in the test fake |

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN06-001-BE-10: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN06-001-BE-10 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN06-001-BE-01 | supporting test beside the file | `backend/libs/policy/models/policy_value_model.py`: PolicyValueModel |
| 3 | ST-TEN06-001-BE-02 | supporting test beside the file | `backend/migrations/versions/0010_site_policies.py`: Alembic revision for the table |
| 4 | ST-TEN06-001-BE-03 | supporting test beside the file | `backend/libs/policy/repositories/policy_value/contract.py`: PolicyValueRepository |
| 5 | ST-TEN06-001-BE-04 | supporting test beside the file | `backend/libs/policy/repositories/policy_value/database.py`: DatabasePolicyValueRepository |
| 6 | ST-TEN06-001-BE-05 | supporting test beside the file | `backend/libs/policy/repositories/policy_value/__init__.py`: package exports |
| 7 | ST-TEN06-001-BE-06 | TC-TEN06-001-J01, TC-TEN06-001-P01 | `backend/libs/policy/services/policy_service.py`: PolicyService |
| 8 | ST-TEN06-001-BE-07 | TC-TEN06-001-J01, TC-TEN06-001-J02, TC-TEN06-001-P01, TC-TEN06-001-P02 | `backend/apps/admin_api/schemas/workspace/policy_response_schema.py`: PolicyResponseSchema |
| 9 | ST-TEN06-001-BE-08 | TC-TEN06-001-J01, TC-TEN06-001-J02, TC-TEN06-001-P01, TC-TEN06-001-P02 | `backend/apps/admin_api/presenters/policy_presenter.py`: PolicyPresenter |
| 10 | ST-TEN06-001-BE-09 | TC-TEN06-001-J03, TC-TEN06-001-P03, TC-TEN06-001-S01, TC-TEN06-001-S02, TC-TEN06-001-S03 | `backend/apps/admin_api/dependencies/policy_dependency.py`: PolicyAccessDependency |
| 11 | ST-TEN06-001-BE-10 | TC-TEN06-001-J01, TC-TEN06-001-P01, TC-TEN06-001-S04 | `backend/apps/admin_api/routers/workspace/policy_router.py`: policy_router |
| 12 | ST-TEN06-001-BE-11 | supporting test beside the file | `backend/apps/admin_api/main.py`: create_app |
| 13 | ST-TEN06-001-BE-12 | supporting test beside the file | `backend/libs/policy/__init__.py`: public door |

## 5. The sub-tasks

### ST-TEN06-001-BE-01 PolicyValueModel

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/policy/models/policy_value_model.py` (New) |
| Classes and methods | PolicyValueModel |
| What to do | Create the file named above. Table `site_policies` (HLD A.3). {blue}Adds `tenant_id` (flat tenant model, FR-007.3) and the two screen columns `min_face_px`, `max_head_angle_deg` next to the HLD columns (Appendix B points 2 and 3).{/blue} Per DR-12 the table also carries `centre_zone_pct`, `dominance_ratio` and `min_face_px`; EPIC-TEN-06 owns them and EPIC-API-04 reads them. The screen does not edit the first two.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-001-BE-10 |
| Test first | no case of its own (file `backend/libs/policy/models/test_policy_value_model.py`); supporting tests without their own id carry story US-TEN06-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN06-001-BE-02 Alembic revision for the table

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/migrations/versions/0010_site_policies.py` (New) |
| Classes and methods | (Alembic revision): `upgrade`, `downgrade` |
| What to do | Create the file named above. Creates or extends `site_policies` with a tenant-level row. If EPIC-TEN-04 writes revision 0003 first, this becomes the next revision.<br>Write `upgrade` and `downgrade`; run both on an empty database; `downgrade` removes only what `upgrade` made. |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-001-BE-10 |
| Test first | no case of its own (file `backend/migrations/versions/test_0010_site_policies.py`); supporting tests without their own id carry story US-TEN06-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN06-001-BE-03 PolicyValueRepository

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/policy/repositories/policy_value/contract.py` (New) |
| Classes and methods | PolicyValueRepository (Protocol): `get_by_tenant`, `upsert` |
| What to do | Create the file named above. The promise the service depends on; every method takes `tenant_id` from the verified caller.<br>Write only the promise (methods and types), no logic (rule B5). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-001-BE-10 |
| Test first | no case of its own (file `backend/libs/policy/repositories/policy_value/test_contract.py`); supporting tests without their own id carry story US-TEN06-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN06-001-BE-04 DatabasePolicyValueRepository

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/policy/repositories/policy_value/database.py` (New) |
| Classes and methods | DatabasePolicyValueRepository: `get_by_tenant`, `upsert` |
| What to do | Create the file named above. Parameterised SQLAlchemy only; tenant filter on every query (reuses the platform repository rules).<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-001-BE-10 |
| Test first | no case of its own (file `backend/libs/policy/repositories/policy_value/test_database.py`); supporting tests without their own id carry story US-TEN06-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN06-001-BE-05 package exports

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/policy/repositories/policy_value/__init__.py` (New) |
| Classes and methods | (exports) |
| What to do | Create the file named above. <br>Export only the names listed; nothing else leaves the folder (rule B17). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-001-BE-10 |
| Test first | no case of its own; supporting tests without their own id carry story US-TEN06-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN06-001-BE-06 PolicyService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/policy/services/policy_service.py` (New) |
| Classes and methods | PolicyService: `read` |
| What to do | Create the file named above. Class file is shared with `save` (story 002); limit 250 lines.<br>Method steps (from the LLD, plain words):<br>1. `PolicyValueRepository.get_by_tenant(tenant_id)`.<br>2. If no row, take `PolicySettings` defaults (0.42 and others).<br>3. `LimitsRangePort.get_ranges(tenant_id)`; on missing range use the platform default ranges and set `ranges_are_default` (suggested).<br>4. Ask for the latest change (`AuditService.latest_for_target`).<br>5. Return values, defaults, ranges, last change.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | ST-TEN06-001-BE-03 (PolicyValueRepository); ST-TEN06-003-BE-01 (LimitsRangePort); Reuse AuditService (EPIC-SEC-01); stand-in until it exists: `FakeAuditService` in the policy tests |
| Test first | TC-TEN06-001-J01, TC-TEN06-001-P01 (file `backend/libs/policy/services/test_policy_service.py`); supporting tests without their own id carry story US-TEN06-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, steps table `PolicyService.read` |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN06-001-J01, TC-TEN06-001-P01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN06-001-BE-07 PolicyResponseSchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/workspace/policy_response_schema.py` (New) |
| Classes and methods | PolicyResponseSchema: `from_values` |
| What to do | Create the file named above. Reply shape: policy, scope, defaults, ranges, last_change.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-001-BE-10 |
| Test first | TC-TEN06-001-J01, TC-TEN06-001-J02, TC-TEN06-001-P01, TC-TEN06-001-P02 (file `backend/apps/admin_api/schemas/workspace/test_policy_response_schema.py`); supporting tests without their own id carry story US-TEN06-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN06-001-J01, TC-TEN06-001-J02, TC-TEN06-001-P01, TC-TEN06-001-P02 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN06-001-BE-08 PolicyPresenter

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/presenters/policy_presenter.py` (New) |
| Classes and methods | PolicyPresenter: `present_read` |
| What to do | Create the file named above. Shapes the reply; leaves out internal ids and the `tenant_id`.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-001-BE-10 |
| Test first | TC-TEN06-001-J01, TC-TEN06-001-J02, TC-TEN06-001-P01, TC-TEN06-001-P02 (file `backend/apps/admin_api/presenters/test_policy_presenter.py`); supporting tests without their own id carry story US-TEN06-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN06-001-J01, TC-TEN06-001-J02, TC-TEN06-001-P01, TC-TEN06-001-P02 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN06-001-BE-09 PolicyAccessDependency

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/apps/admin_api/dependencies/policy_dependency.py` (New) |
| Classes and methods | PolicyAccessDependency: `read`, `write` |
| What to do | Create the file named above. Thin guard: calls the platform session guard, `RolePermissionPolicy` and `TenantScopeService`; also holds the function `build_policy_service` that wires the ports. Per DR-15 the session is opaque and kept on the server; per DR-20 platform roles 10001 and 10002 are refused on tenant routes and a Viewer reads read-only.<br>Method steps (from the LLD, plain words):<br>1. (read) `SessionAuthenticationService` checks the cookie and the 15-minute idle limit (refuse, 401).<br>2. (read) `TenantScopeService` returns the tenant id.<br>3. (read) `RolePermissionPolicy` allows `policy:read` to 20001 and, suggested, 20002; platform roles 10001 and 10002 get 403 and a refusal record (AC-SEC-TEN-13-03).<br>4. (read) Return the verified caller (tenant id, role, user id).<br>5. (write) As `read` steps 1 and 2.<br>6. (write) `RolePermissionPolicy` allows `policy:write` to 20001 only; otherwise 403, write a refusal record, store nothing (AC-SEC-TEN-13-02, 03).<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | Reuse SessionAuthenticationService (EPIC-SEC-01); Reuse TenantScopeService (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse AuditService.record (EPIC-SEC-01); stand-in until it exists: `FakeAuditService` in the policy tests |
| Test first | TC-TEN06-001-J03, TC-TEN06-001-P03, TC-TEN06-001-S01, TC-TEN06-001-S02, TC-TEN06-001-S03 (file `backend/apps/admin_api/dependencies/test_policy_dependency.py`); supporting tests without their own id carry story US-TEN06-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, steps table `PolicyAccessDependency.read, PolicyAccessDependency.write` |
| OWASP | A01 · AC-SEC-TEN-13-01 · Tenant taken from the session only; identifier in path, query or body refused; nothing of tenant B returned; A01 · AC-SEC-TEN-13-02 · Viewer cannot save even by calling the API; refusal recorded; A01 · AC-SEC-TEN-13-03 · Platform Super Admin and Platform Support are refused on read and save; A01 · AC-SEC-TEN-13-04 · No valid session or 15-minute idle: refused, nothing returned or saved |
| Prevention checks | Branch table (answer class -> test id): another tenant's id: nothing returned -> TC-TEN06-001-S01; 403 FORBIDDEN -> TC-TEN06-001-S02; 401 UNAUTHORIZED -> TC-TEN06-001-S03; 503 SERVICE_UNAVAILABLE and late call: refused with the standard body -> supporting test. Other prevention rows: not applicable to this card. |
| Done when | tests TC-TEN06-001-J03, TC-TEN06-001-P03, TC-TEN06-001-S01, TC-TEN06-001-S02, TC-TEN06-001-S03 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S01` of `AC-SEC-TEN-13-01`, of `AC-SEC-TEN-13-02`, `S02` of `AC-SEC-TEN-13-03`, `S03` of `AC-SEC-TEN-13-04` passes, and `@owasp A01 AC-SEC-TEN-13-01`, `@owasp A01 AC-SEC-TEN-13-02`, `@owasp A01 AC-SEC-TEN-13-03`, `@owasp A01 AC-SEC-TEN-13-04` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that. |

### ST-TEN06-001-BE-10 policy_router

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/workspace/policy_router.py` (Extend) (skeleton, `APIRouter(prefix="/policy")` exists) |
| Classes and methods | policy_router: `get_policy` |
| What to do | Extend the file named above. One service call. Mounted as `/admin/v1/policy`.<br>Method steps (from the LLD, plain words):<br>1. Guard runs (`PolicyAccessDependency.read`: session valid, role Tenant Admin or Viewer, tenant from session; any identifier in path, query or body is refused and the attempt is recorded).<br>2. One call `PolicyService.read`.<br>3. Return `PolicyPresenter.present_read`.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7).<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | ST-TEN06-001-BE-09 (PolicyAccessDependency.read); ST-TEN06-001-BE-06 (PolicyService.read); ST-TEN06-001-BE-08 (PolicyPresenter.present_read) |
| Test first | All cases: TC-TEN06-001-J01, TC-TEN06-001-P01, TC-TEN06-001-J02, TC-TEN06-001-P02, TC-TEN06-001-J03, TC-TEN06-001-P03, TC-TEN06-001-S01, TC-TEN06-001-S02, TC-TEN06-001-S03, TC-TEN06-001-S04; contract checks TC-TEN06-001-C01 to C02. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `backend/tests/e2e/`, security cases (S) in `backend/tests/security/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, steps table `policy_router.get_policy` |
| OWASP | A05 · AC-SEC-TEN-13-10 · any failure of the route leaves through the standard failure body of EPIC-SEC-01: no stack, query or library names |
| Prevention checks | Identifiers in the path: none (the tenant comes from the session; a tenant or site id in path, query or body is refused); the route is added to the hostile-input sweep and to the company-scope manifest. Other prevention rows: not applicable to this card. |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S04` of `AC-SEC-TEN-13-10` passes, and `@owasp A05 AC-SEC-TEN-13-10` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that; the results are saved under `test-results/`. |

### ST-TEN06-001-BE-11 create_app

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/main.py` (Extend) (skeleton, `create_app` raises NotImplementedError) |
| Classes and methods | create_app: `include policy router` |
| What to do | Extend the file named above. Only the one line that mounts the router; the rest belongs to EPIC-SEC-01 and EPIC-LGN-01.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-001-BE-10 |
| Test first | no case of its own (file `backend/apps/admin_api/test_main.py`); supporting tests without their own id carry story US-TEN06-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN06-001-BE-12 public door

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/policy/__init__.py` (Extend) (skeleton, empty `__all__`) |
| Classes and methods | (public door): `__all__` |
| What to do | Extend the file named above. Exports PolicyService, PolicyReaderService, PolicyReadPort, LimitsRangePort, PolicyValues, PolicyRanges, ValueOutOfRangeException.<br>Export only the names listed; nothing else leaves the folder (rule B17). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-001-BE-10 |
| Test first | no case of its own; supporting tests without their own id carry story US-TEN06-001 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN06-001-BE-01 | - | - | `backend/libs/policy/models/policy_value_model.py` | 6.1 Slice A |
| ST-TEN06-001-BE-02 | - | - | `backend/migrations/versions/0010_site_policies.py` | 6.1 Slice A |
| ST-TEN06-001-BE-03 | - | - | `backend/libs/policy/repositories/policy_value/contract.py` | 6.1 Slice A |
| ST-TEN06-001-BE-04 | - | - | `backend/libs/policy/repositories/policy_value/database.py` | 6.1 Slice A |
| ST-TEN06-001-BE-05 | - | - | `backend/libs/policy/repositories/policy_value/__init__.py` | 6.1 Slice A |
| ST-TEN06-001-BE-06 | TEN06-001-AC01 | TC-TEN06-001-J01, TC-TEN06-001-P01 | `backend/libs/policy/services/policy_service.py` | 6.1 Slice A |
| ST-TEN06-001-BE-07 | TEN06-001-AC01, TEN06-001-AC02 | TC-TEN06-001-J01, TC-TEN06-001-J02, TC-TEN06-001-P01, TC-TEN06-001-P02 | `backend/apps/admin_api/schemas/workspace/policy_response_schema.py` | 6.1 Slice A |
| ST-TEN06-001-BE-08 | TEN06-001-AC01, TEN06-001-AC02 | TC-TEN06-001-J01, TC-TEN06-001-J02, TC-TEN06-001-P01, TC-TEN06-001-P02 | `backend/apps/admin_api/presenters/policy_presenter.py` | 6.1 Slice A |
| ST-TEN06-001-BE-09 | TEN06-001-AC03, TEN06-001-AC04, TEN06-001-AC05, TEN06-001-AC06 | TC-TEN06-001-J03, TC-TEN06-001-P03, TC-TEN06-001-S01, TC-TEN06-001-S02, TC-TEN06-001-S03 | `backend/apps/admin_api/dependencies/policy_dependency.py` | 6.1 Slice A |
| ST-TEN06-001-BE-10 | TEN06-001-AC01, TEN06-001-AC07 | TC-TEN06-001-J01, TC-TEN06-001-P01, TC-TEN06-001-S04 | `backend/apps/admin_api/routers/workspace/policy_router.py` | 6.1 Slice A |
| ST-TEN06-001-BE-11 | - | - | `backend/apps/admin_api/main.py` | 6.1 Slice A |
| ST-TEN06-001-BE-12 | - | - | `backend/libs/policy/__init__.py` | 6.1 Slice A |

## 7. Rules for the developer

- Start each card from the copied pseudo-code of the LLD steps table named in the card (pass 2 files, when they exist); until then build from the numbered steps in the card.
- Test first: write the cases of section 2 from the test-pack card, see them fail, then write the code.
- Update the LLD with the code in the same change (class, method and file names must match).
- Status values of a class: pseudo -> elaborated -> built. A control class is not built until its security test passes.
- No secret, key, password or token in a log, an audit entry, an error body or a test report.
- Reuse the platform classes named in the cards (EPIC-SEC-01); never write a second copy. Stand-ins are used only in tests and local wiring.
- One owner per class and route: where this document and the LLD differ, the decision register applies.

## 8. Open points

| No. | Open point | Suggested answer | Decision made |
|---|---|---|---|
| B1 | Range fields are not on PLT-06 | Add lowest and highest of the four values to PLT-06 and EPIC-PLT-02; until then `DefaultRangeService` serves fixed ranges | Open |
| B2 | One tenant value against a per-site table and path | Tenant-level row in `site_policies`; path `/admin/v1/policy`; fix Annex D.4 | Open |
| B3 | Units and ranges (pixels or percent, one angle or three, pass mark 0.85 or 0.58) | Keep pixels and one angle on the screen; store the HLD columns too; state the three ranges | Open |
| B4 | May a Viewer open TEN-13 | No: server refuses read and write; remove the notice. The design has one switch (`policy:read` for 20002) | Open |
| B5 | Platform users on tenant policy | No access (tenant data stays with the tenant) | Open |
| DR-12, DR-11 | ST-TEN06-001-BE-01: the LLD says columns `tenant_id`, `min_face_px`, `max_head_angle_deg` next to the HLD columns | Written as the register says (DR-12, DR-11): also `centre_zone_pct`, `dominance_ratio`, `min_face_px` (EPIC-TEN-06 owns them, EPIC-API-04 reads them). | Decided: the register applies (5 Dec 2026) |
| DR-11 | ST-TEN06-001-BE-02: the LLD says 0003_workspace_policy.py (shared revision, or next revision if EPIC-TEN-04 comes first) | Written as the register says (DR-11): 0010 site_policies, a revision of this epic alone; it runs after 0008 sites (EPIC-TEN-04) and 0009 api_keys. | Decided: the register applies (5 Dec 2026) |
| T-5 | The LLD does not say whether `centre_zone_pct` and `dominance_ratio` (DR-12) are part of `PolicyValues` | Suggested: columns only in Phase 1; `PolicyValues` keeps the four screen values until EPIC-API-04 asks for more. | Open |
| P-1 | Pseudo-code (pass 2 of the LLD) does not exist yet | Cards point to the LLD steps tables; add the pseudo-code file path to each card when pass 2 is accepted. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of the story, written from the LLD v0.1 and the decision register. | Deepmindz |
