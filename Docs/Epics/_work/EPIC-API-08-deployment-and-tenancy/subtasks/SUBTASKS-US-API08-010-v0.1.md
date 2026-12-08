# Sub-tasks US-API08-010: Same features in both delivery modes and same security controls

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API08-010. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API08-010 Same features in both delivery modes and same security controls (INT) |
| Epic | EPIC-API-08 |
| Built from | `LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md` (slice 6.10), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 4 |
| Criteria | 2 (1 functional, 1 security) |
| Register decisions applied | none changed a card in this story |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API08-010-<letter><nn>`. Letters: P = API test (pytest and httpx), E = end-to-end journey (pytest, DR-19), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API08-010-01 | AC-API-08-09 | Same features in both modes | Given the same release in the cloud and on-premise, when the route list of the generated OpenAPI file and the console menus are compared, then they are identical; only settings differ. | TC-API08-010-P01 and TC-API08-010-E01 | `test_mode_policy.py` `TestModePolicy` (010-IN-03) and `test_route_parity.py` `TestRouteParity` (010-IN-01) | ST-API08-010-BE-01, ST-API08-010-IN-01, ST-API08-010-IN-03 |
| AC-API08-010-02 | AC-SEC-API-08-11 | Same security controls | Given the on-premise instance, when the security tests of the cloud run against it, then the same refusals, tenant checks and error bodies result. | TC-API08-010-S01 | `test_onprem_security_suite.py` `TestOnPremSecuritySuite` (010-IN-02) | ST-API08-010-IN-02 |

The test-pack card of the story is **ST-API08-010-IN-03** (`backend/tests/api/test_mode_policy.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| None beyond the other cards of this story | - | - | - |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API08-010-IN-03 | P01, E01, S01 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API08-010-IN-01 | E01 | The test file itself (see Test first). |
| 3 | ST-API08-010-IN-02 | S01 | The test file itself (see Test first). |
| 4 | ST-API08-010-BE-01 | P01, E01 | `deployment_mode_policy.py` (DeploymentModePolicy, True) |

## 5. The sub-tasks

### ST-API08-010-BE-01 DeploymentModePolicy (deployment_mode_policy.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/deployment/policies/deployment_mode_policy.py` - New |
| Classes and methods | `DeploymentModePolicy`: `is_platform_console_enabled`. Stand-in answer: `True` in both modes; {blue}suggested{/blue}: on-premise ships one tenant and a local platform administrator (TBD-API08-B05) |
| What to do | 1. Create `backend/libs/deployment/policies/deployment_mode_policy.py`.<br>2. Write: `DeploymentModePolicy`: `is_platform_console_enabled`.<br>3. Rule from the LLD: Stand-in answer: `True` in both modes; {blue}suggested{/blue}: on-premise ships one tenant and a local platform administrator (TBD-API08-B05).<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-010-IN-03 (the story's tests are written first) |
| Test first | Write first, from ST-API08-010-IN-03 (`backend/tests/api/test_mode_policy.py`): TC-API08-010-P01, TC-API08-010-E01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.10 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-010-IN-01 Tests TestRouteParity

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/e2e/test_route_parity.py` - New |
| Classes and methods | `TestRouteParity`: `test_openapi_routes_identical_cloud_and_onprem`, `test_console_menus_identical` |
| What to do | 1. Create `backend/tests/e2e/test_route_parity.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_openapi_routes_identical_cloud_and_onprem`: openapi routes identical cloud and onprem.<br>3. Write `test_console_menus_identical`: console menus identical.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-010-IN-03 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API08-010-E01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.10 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-010-IN-02 Tests TestOnPremSecuritySuite

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_onprem_security_suite.py` - New |
| Classes and methods | `TestOnPremSecuritySuite`: `test_same_refusals_tenant_checks_and_error_bodies` |
| What to do | 1. Create `backend/tests/security/test_onprem_security_suite.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_same_refusals_tenant_checks_and_error_bodies`: same refusals tenant checks and error bodies.<br>3. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-010-IN-03 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API08-010-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.10 / file table row of this card |
| OWASP | A01 · AC-SEC-API-08-11 · The on-premise instance gives the same refusals and tenant checks as the cloud; A05 · AC-SEC-API-08-11 · Same security controls and error bodies in the on-premise instance |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); the security test `S01` (TC-API08-010-S01) of `AC-SEC-API-08-11` passes, and `@owasp A01 AC-SEC-API-08-11` is in the class block of the pseudo-code; the security test `S01` (TC-API08-010-S01) of `AC-SEC-API-08-11` passes, and `@owasp A05 AC-SEC-API-08-11` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-010-IN-03 Tests TestModePolicy

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_mode_policy.py` - New |
| Classes and methods | `TestModePolicy`: `test_only_settings_differ` |
| What to do | 1. Create `backend/tests/api/test_mode_policy.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_only_settings_differ`: only settings differ.<br>3. This is the test-pack card of the story: record every test case id of section 2 here (P01, E01, S01) as a placeholder, so each other card starts from it.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API08-010-P01, TC-API08-010-E01, TC-API08-010-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.10 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API08-010-BE-01 | AC-API08-010-01 | P01, E01 | `backend/libs/deployment/policies/deployment_mode_policy.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.10 |
| ST-API08-010-IN-01 | AC-API08-010-01 | E01 | `backend/tests/e2e/test_route_parity.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.10 |
| ST-API08-010-IN-02 | AC-API08-010-02 | S01 | `backend/tests/security/test_onprem_security_suite.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.10 |
| ST-API08-010-IN-03 | AC-API08-010-01 | P01, E01, S01 | `backend/tests/api/test_mode_policy.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.10 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API08-010-IN-03, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-010-01 | TBD-API08-B05: platform console on-premise (Appendix B B-05) | Stand-in: Returns true; {blue}suggested{/blue}: one tenant and a local platform administrator. Resolved when: ABC answers. | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
