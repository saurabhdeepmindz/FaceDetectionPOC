# Sub-tasks US-API08-002: Tenants are kept apart on every call

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API08-002. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API08-002 Tenants are kept apart on every call (BE) |
| Epic | EPIC-API-08 |
| Built from | `LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md` (slice 6.2), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 5 |
| Criteria | 3 (1 functional, 2 security) |
| Register decisions applied | none changed a card in this story |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API08-002-<letter><nn>`. Letters: J = unit test (pytest), P = API test (pytest and httpx), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API08-002-01 | AC-API-08-01 | Tenants kept apart | Given tenants A and B in the cloud service, when each calls the device and console APIs with its own credential, then each sees only its own employees, logs, keys and figures, and no call of A returns data of B. | TC-API08-002-J01 and TC-API08-002-P01 | `test_session_tenant_setting.py` `TestSessionTenantSetting` (002-BE-01) and `test_two_tenants_cloud.py` `TestTwoTenantsCloud` (002-BE-05) | ST-API08-002-BE-01, ST-API08-002-BE-02, ST-API08-002-BE-05 |
| AC-API08-002-02 | AC-SEC-API-08-01 | Tenant comes from the credential | Given a key or session of tenant A, when the request carries another tenant's id in the path, query or body, then the id is ignored or refused and only tenant A's data is touched. | TC-API08-002-S01 | `test_tenant_isolation.py` `TestTenantIsolation` (002-BE-03) | ST-API08-002-BE-03 |
| AC-API08-002-03 | AC-SEC-API-08-02 | Row-level safety net | Given a repository query written without the tenant filter, when it runs against the database, then row-level security returns no row of another tenant. | TC-API08-002-S02 | `test_tenant_isolation.py` `TestTenantIsolation` (002-BE-03) | ST-API08-002-BE-04 |

The test-pack card of the story is **ST-API08-002-BE-05** (`backend/tests/api/test_two_tenants_cloud.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| `SessionService` | EPIC-SEC-01 | 002-BE-01 | Fakes in `*_fakes.py` (LLD 8.1) |

- Migration 0004 `row_level_security` (EPIC-SEC-01, DR-11) must be applied before any test that reads tenant rows.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API08-002-BE-05 | J01, P01, S01, S02 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API08-002-BE-01 | J01 | The test file itself (see Test first). |
| 3 | ST-API08-002-BE-02 | S01, S02 | The test file itself (see Test first). |
| 4 | ST-API08-002-BE-03 | S01, S02 | The test file itself (see Test first). |
| 5 | ST-API08-002-BE-04 | S01, S02 | The test file itself (see Test first). |

## 5. The sub-tasks

### ST-API08-002-BE-01 Tests TestSessionTenantSetting

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/database/services/test_session_tenant_setting.py` - New |
| Classes and methods | `TestSessionTenantSetting`: `test_tenant_is_set_per_transaction`. Unit test of the contract with `SessionService.begin_for_tenant` (EPIC-SEC-01) |
| What to do | 1. Create `backend/libs/database/services/test_session_tenant_setting.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_tenant_is_set_per_transaction`: tenant is set per transaction.<br>3. LLD note: Unit test of the contract with `SessionService.begin_for_tenant` (EPIC-SEC-01).<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-002-BE-05 (the story's tests are written first); Reuse SessionService (EPIC-SEC-01) |
| Test first | This card is a test file. Cases it holds: TC-API08-002-J01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-002-BE-02 Tests in unfiltered_query_util.py

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/unfiltered_query_util.py` - New |
| Classes and methods | `UnfilteredQuery`: `run`. Runs a query written without the tenant filter, to prove the second lock |
| What to do | 1. Create `backend/tests/security/unfiltered_query_util.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write: `UnfilteredQuery`: `run`.<br>3. LLD note: Runs a query written without the tenant filter, to prove the second lock.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-002-BE-05 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API08-002-S01, TC-API08-002-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-002-BE-03 Tests TestTenantIsolation

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_tenant_isolation.py` - New |
| Classes and methods | `TestTenantIsolation`: `test_other_tenant_id_in_path_query_body_ignored_or_refused`, `test_each_api_returns_only_own_data` |
| What to do | 1. Create `backend/tests/security/test_tenant_isolation.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_other_tenant_id_in_path_query_body_ignored_or_refused`: other tenant id in path query body ignored or refused.<br>3. Write `test_each_api_returns_only_own_data`: each api returns only own data.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-002-BE-05 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API08-002-S01, TC-API08-002-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 / file table row of this card |
| OWASP | A01 · AC-SEC-API-08-01 · Tenant comes from the credential; a tenant id in path, query or body is ignored or refused |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); the security test `S01` (TC-API08-002-S01) of `AC-SEC-API-08-01` passes, and `@owasp A01 AC-SEC-API-08-01` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-002-BE-04 Tests TestRowLevelSafetyNet

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_row_level_safety_net.py` - New |
| Classes and methods | `TestRowLevelSafetyNet`: `test_unfiltered_query_returns_no_foreign_row` |
| What to do | 1. Create `backend/tests/security/test_row_level_safety_net.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_unfiltered_query_returns_no_foreign_row`: unfiltered query returns no foreign row.<br>3. Run it before any code exists: it must fail for the right reason, not by a typing mistake.<br>4. Follow these method steps (LLD steps table of `TestRowLevelSafetyNet.test_unfiltered_query_returns_no_foreign_row`):<br>&nbsp;&nbsp;1. Create tenants A and B with rows in every tenant table. Uses: tests/data seed (guard: test or staging only).<br>&nbsp;&nbsp;2. Open a session for tenant A through `SessionService.begin_for_tenant`. Uses: SessionService (EPIC-SEC-01).<br>&nbsp;&nbsp;3. Run `UnfilteredQuery.run` on each table (no tenant condition). Uses: UnfilteredQuery.run.<br>&nbsp;&nbsp;4. Assert that no row of tenant B returns (control A01: row-level security is the second lock). Uses: migration 0006. |
| Depends on | ST-API08-002-BE-05 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API08-002-S01, TC-API08-002-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 / steps table of `TestRowLevelSafetyNet.test_unfiltered_query_returns_no_foreign_row` |
| OWASP | A01 · AC-SEC-API-08-02 · Row-level security is the second lock when a query has no tenant filter |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); the security test `S02` (TC-API08-002-S02) of `AC-SEC-API-08-02` passes, and `@owasp A01 AC-SEC-API-08-02` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-002-BE-05 Tests TestTwoTenantsCloud

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_two_tenants_cloud.py` - New |
| Classes and methods | `TestTwoTenantsCloud`: `test_tenants_a_and_b_see_only_own_employees_logs_keys_figures` |
| What to do | 1. Create `backend/tests/api/test_two_tenants_cloud.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_tenants_a_and_b_see_only_own_employees_logs_keys_figures`: tenants a and b see only own employees logs keys figures.<br>3. This is the test-pack card of the story: record every test case id of section 2 here (J01, P01, S01, S02) as a placeholder, so each other card starts from it.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API08-002-J01, TC-API08-002-P01, TC-API08-002-S01, TC-API08-002-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API08-002-BE-01 | AC-API08-002-01 | J01 | `backend/libs/database/services/test_session_tenant_setting.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.2 |
| ST-API08-002-BE-02 | AC-API08-002-01 | S01, S02 | `backend/tests/security/unfiltered_query_util.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.2 |
| ST-API08-002-BE-03 | AC-API08-002-02 | S01, S02 | `backend/tests/security/test_tenant_isolation.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.2 |
| ST-API08-002-BE-04 | AC-API08-002-03 | S01, S02 | `backend/tests/security/test_row_level_safety_net.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.2 |
| ST-API08-002-BE-05 | AC-API08-002-01 | J01, P01, S01, S02 | `backend/tests/api/test_two_tenants_cloud.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.2 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API08-002-BE-05, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-002-01 | ST-API08-002-BE-01: the LLD uses `SessionService.begin_for_tenant`. | EPIC-SEC-01 `SessionService` is the sign-in session; the database tenant binding is `TenantContextService.bind`. {blue}Use the platform name once the EPIC-SEC-01 LLD is final; the behaviour is the same.{/blue} | Open |
| OP-002-02 | ST-API08-002-BE-04: the LLD uses `SessionService.begin_for_tenant`. | EPIC-SEC-01 `SessionService` is the sign-in session; the database tenant binding is `TenantContextService.bind`. {blue}Use the platform name once the EPIC-SEC-01 LLD is final; the behaviour is the same.{/blue} | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
