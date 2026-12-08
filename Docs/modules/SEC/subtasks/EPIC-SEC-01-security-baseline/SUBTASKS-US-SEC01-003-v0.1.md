# Sub-tasks US-SEC01-003 Access control: hidden buttons are refused on direct calls - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-003 Access control: hidden buttons are refused on direct calls (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 4 (003-BE-01, 003-BE-02, 003-BE-03, 003-BE-04) |
| Cards changed by the register | 1 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a Viewer or Platform Support user I want an action hidden from my role to be refused when it is called directly so that hiding a button is never the only protection.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-003-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-003-01 | AC-SEC-PLT-03 (security) | Given a button hidden for a role (Platform Support 10002 and Viewer 20002 have no admin actions), when the same action is called directly on the API as that role, then it is refused. | TC-SEC01-003-S01 | `TC-SEC01-003-S01`: `backend/tests/security/test_role_direct_calls.py` (ST-SEC01-003-BE-04): `test_direct_call_refused` | ST-SEC01-003-BE-02, ST-SEC01-003-BE-04 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-001-BE-06 | US-SEC01-001 - UnauthorizedException, ForbiddenException | ST-SEC01-003-BE-02 |
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-003-BE-04 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-003-BE-04: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-003-BE-04 | TC-SEC01-003-S01 (all cases of the story, as placeholders) | `backend/tests/security/restricted_actions_register.py` |
| 2 | ST-SEC01-003-BE-01 | supporting test only | RoleCode, PermissionCode |
| 3 | ST-SEC01-003-BE-02 | TC-SEC01-003-S01; unit file `test_role_permission_policy.py` | RolePermissionPolicy |
| 4 | ST-SEC01-003-BE-03 | unit file `test_role_dependency.py` | RoleDependency |

## 5. The sub-tasks

### ST-SEC01-003-BE-01 - RoleCode, PermissionCode

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/enums/role_code_enum.py` - New<br>`backend/libs/common/enums/permission_code_enum.py` - New |
| Classes and methods | **RoleCode**, **PermissionCode**: `RoleCode.is_platform()`; `PermissionCode` = one member per protected action (each epic adds its own) |
| What to do | 1. Create `backend/libs/common/enums/role_code_enum.py`; Create `backend/libs/common/enums/permission_code_enum.py`.<br>2. Build what the LLD names: RoleCode, PermissionCode: `RoleCode.is_platform()`; `PermissionCode` = one member per protected action (each epic adds its own).<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-SEC01-003; the story's cases are closed in ST-SEC01-003-BE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-003-BE-02 - RolePermissionPolicy

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/access/policies/role_permission_policy.py` - New<br>`backend/libs/access/policies/test_role_permission_policy.py` - New (unit test beside the class) |
| Classes and methods | **RolePermissionPolicy**: `allows(role, permission)`, `require(role, permission)`, `permissions_for(role)` |
| What to do | 1. Write the unit test file `backend/libs/access/policies/test_role_permission_policy.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/access/policies/role_permission_policy.py`.<br>3. Build what the LLD names: RolePermissionPolicy: `allows(role, permission)`, `require(role, permission)`, `permissions_for(role)`.<br>4. Steps of `RolePermissionPolicy.require` (LLD 6.1): 1. Look up the role in the matrix 2. **Unknown role, unknown permission or a missing entry means refuse** (no allow by default) 3. Platform Support (10002) and Viewer (20002) hold read permissions only<br>5. **Register DR-20:** Matrix rule added: platform roles hold no tenant-data permission; Viewer reads lists read-only and has no export permission.<br>6. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-001-BE-06 (ForbiddenException) - story 001<br>ST-SEC01-003-BE-01 (RoleCode) |
| Test first | Unit test beside the class: `backend/libs/access/policies/test_role_permission_policy.py` (supporting, no TC id; carries US-SEC01-003 and the criterion).<br>`TC-SEC01-003-S01` (AC-SEC-PLT-03) in `backend/tests/security/test_role_direct_calls.py` (card ST-SEC01-003-BE-04) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 steps table (`RolePermissionPolicy.require`) |
| OWASP | A01 · AC-SEC-PLT-03 · Role check on the route itself, so a hidden button is not the only protection (RolePermissionPolicy.require) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-03` passes, and `@owasp A01 AC-SEC-PLT-03` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-003-BE-03 - RoleDependency

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/dependencies/role_dependency.py` - New<br>`backend/apps/admin_api/dependencies/test_role_dependency.py` - New (unit test beside the class) |
| Classes and methods | **RoleDependency**: `require(permission)` returns the route guard; the permission is named on the route itself |
| What to do | 1. Write the unit test file `backend/apps/admin_api/dependencies/test_role_dependency.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/apps/admin_api/dependencies/role_dependency.py`.<br>3. Build what the LLD names: RoleDependency: `require(permission)` returns the route guard; the permission is named on the route itself.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/apps/admin_api/dependencies/test_role_dependency.py` (supporting, no TC id; carries US-SEC01-003 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 500, network failure, late call; one supporting case each (see ST-SEC01-003-BE-04); {blue}test_<branch> names are Suggested{/blue}<br>Identifiers in the path: format `^[A-Za-z0-9_-]{1,64}$` refused by `IdentifierPolicy` before the service; the route joins the hostile-input sweep and the company-scope manifest |


### ST-SEC01-003-BE-04 - RestrictedActionRegister, TestRoleDirectCalls

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/restricted_actions_register.py` - New<br>`backend/tests/security/test_role_direct_calls.py` - New |
| Classes and methods | **RestrictedActionRegister**, **TestRoleDirectCalls**: `RestrictedActionRegister.add(route, method, forbidden_roles)` (each screen epic registers its actions, B-16); `test_direct_call_refused(action, role)` |
| What to do | 1. Create `backend/tests/security/restricted_actions_register.py`, `backend/tests/security/test_role_direct_calls.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-003-S01` (AC-SEC-PLT-03): `test_direct_call_refused`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-003-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-003-BE-01 | - | - | `backend/libs/common/enums/role_code_enum.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-003-BE-02 | AC-SEC01-003-01 | TC-SEC01-003-S01 | `backend/libs/access/policies/role_permission_policy.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-003-BE-03 | - | - | `backend/apps/admin_api/dependencies/role_dependency.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-003-BE-04 | AC-SEC01-003-01 | TC-SEC01-003-S01 | `backend/tests/security/restricted_actions_register.py` | EPIC-SEC-01 LLD 6.1 |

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
| 1 | ST-SEC01-003-BE-02: register DR-20 applied. LLD says: Support and Viewer hold read permissions only. | {blue}Written as the register says: Matrix rule added: platform roles hold no tenant-data permission; Viewer reads lists read-only and has no export permission.{/blue} | Register DR-20 (decided) |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
