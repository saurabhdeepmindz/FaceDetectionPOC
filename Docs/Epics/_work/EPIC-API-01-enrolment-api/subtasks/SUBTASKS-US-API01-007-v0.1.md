# Sub-tasks US-API01-007: Integrator developer is refused unless the key, scope and tenant are right

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As an integrator developer, I want the enrolment route to accept only a valid device key of an active tenant, so that no one can enrol faces into another company's account.*

| Item | Value |
|---|---|
| Story | US-API01-007 Integrator developer is refused unless the key, scope and tenant are right (BE) |
| Epic | EPIC-API-01 Enrolment API |
| Built from | LLD-EPIC-API-01-enrolment-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API01-01 |
| Sub-tasks (cards) | 6 (BE-01, BE-02, BE-03, BE-04, BE-05, BE-06) |
| Test-pack card | ST-API01-007-BE-01 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API01-007-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API01-007-01 | AC-API-01-16 | Given the tenant is suspended, when an enrolment is sent, then it is refused with TENANT_SUSPENDED and nothing is stored. | TC-API01-007-J01 (unit, `backend/apps/recognition_api/dependencies/test_enroll_guard_order.py`); TC-API01-007-P01 (API, `backend/tests/api/test_enroll.py` (class per story; file owned by ST-API01-013-IN-01)) | ST-API01-007-BE-04, ST-API01-007-BE-01 |
| AC-US-API01-007-02 | AC-SEC-API-01-01 | Given a call to POST /v1/faces/enroll with no key, an unknown key, a revoked key or only a console session cookie, when it is sent, then the server answers 401 UNAUTHORIZED with the standard failure body, nothing is stored, and writes a security-log entry; a key that is revoked is refused within 60 seconds and at once when the revoke call returns. | TC-API01-007-S01 (security test, `backend/tests/security/`) | ST-API01-007-BE-02, ST-API01-007-BE-01 |
| AC-US-API01-007-03 | AC-SEC-API-01-02 | Given a key whose scope does not allow this call (for example a key of another scope), when the call is made, then the server answers 403 FORBIDDEN, nothing is stored and the refusal is logged; the check is done on the route itself, not only by the caller's software. | TC-API01-007-S02 (security test, `backend/tests/security/`) | ST-API01-007-BE-03, ST-API01-007-BE-01 |
| AC-US-API01-007-04 | AC-SEC-API-01-03 | Given two tenants, when a key of tenant A sends POST /v1/faces/enroll (including a tenant name, a group of tenant B or an ID that exists only in tenant B in the body), then the tenant is taken from the key only, the employee is created or replaced only inside the tenant of the key, and nothing of tenant B is read, changed or described in the reply. | TC-API01-007-S03 (security test, `backend/tests/security/`) | ST-API01-007-BE-04, ST-API01-007-BE-01 |
| AC-US-API01-007-05 | AC-SEC-API-01-12 | Given repeated calls with wrong keys or a sudden jump in refusals from one key, when the stated threshold is passed, then the calls are limited, the reply does not say whether the key ID exists, and an alert goes to the operations list. | TC-API01-007-S04 (security test, `backend/tests/security/`) | ST-API01-007-BE-05, ST-API01-007-BE-06, ST-API01-007-BE-01 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

No card of another story is needed first.

Platform classes this story reuses and does not rebuild:

| Platform class | Used by |
|---|---|
| Reuse KeyVerificationService (EPIC-TEN-05) | ST-API01-007-BE-02 |
| Reuse RolePermissionPolicy.allow_key_scope (EPIC-SEC-01) | ST-API01-007-BE-03 |
| Reuse TenantScopeService.scope_for_key (EPIC-SEC-01) | ST-API01-007-BE-04 |
| Reuse RateLimitService.check_failed_auth (EPIC-SEC-01) | ST-API01-007-BE-05 |
| Reuse AuditService.record_security_event (EPIC-SEC-01) | ST-API01-007-BE-06 |

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API01-007-BE-01 | all cases of the story as placeholders: TC-API01-007-J01/TC-API01-007-P01, TC-API01-007-S01, TC-API01-007-S02, TC-API01-007-S03, TC-API01-007-S04 | tests of backend/apps/recognition_api/dependencies/test_enroll_guard_order.py |
| 2 | ST-API01-007-BE-02 | TC-API01-007-S01 | ApiKeyAuthenticationService.authenticate |
| 3 | ST-API01-007-BE-03 | TC-API01-007-S02 | RolePermissionPolicy.allow_key_scope |
| 4 | ST-API01-007-BE-04 | TC-API01-007-J01, TC-API01-007-P01, TC-API01-007-S03 | TenantScopeService.scope_for_key |
| 5 | ST-API01-007-BE-05 | TC-API01-007-S04 | RateLimitService.check_failed_auth |
| 6 | ST-API01-007-BE-06 | TC-API01-007-S04 | AuditService.record_security_event |

## 5. The sub-tasks

### ST-API01-007-BE-01 TestGuardOrder.test_key_before_body_before_images

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/dependencies/test_enroll_guard_order.py` (New) |
| Classes and methods | TestGuardOrder.test_key_before_body_before_images |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API01-007-J01/TC-API01-007-P01, TC-API01-007-S01, TC-API01-007-S02, TC-API01-007-S03, TC-API01-007-S04; named tests: TestGuardOrder.test_key_before_body_before_images |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-007-BE-02 Wire KeyVerificationService (EPIC-TEN-05)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Wiring in api_key_dependency.require_api_key on faces_router.enroll; built in EPIC-TEN-05 (KeyVerificationService; the LLD says backend/libs/access/services/api_key_authentication_service.py (EPIC-SEC-01)) (not changed here) |
| Classes and methods | KeyVerificationService (EPIC-TEN-05) per DR-05; the LLD says ApiKeyAuthenticationService.authenticate (platform class; contract C-API01-01) |
| What to do | Do not rebuild `KeyVerificationService` (EPIC-TEN-05). Call it from api_key_dependency.require_api_key on faces_router.enroll. The card is the wiring and the test that proves the control (the LLD named `ApiKeyAuthenticationService.authenticate`).<br>**Per DR-05:** Key verification is owned by EPIC-TEN-05 (KeyVerificationService, KeyCacheService); EPIC-SEC-01 only supplies SecureTokenService. Call KeyVerificationService; do not build a key class here. |
| Depends on | Reuse KeyVerificationService (EPIC-TEN-05) |
| Test first | TC-API01-007-S01 (written first in ST-API01-007-BE-01) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 reuse table (wiring row of ApiKeyAuthenticationService.authenticate) |
| OWASP | A01, A07 · AC-SEC-API-01-01 · No key, unknown key, revoked key or only a console cookie is refused with the same 401 body / Key lookup compares a hash in constant time; the reply never says whether the key id exists |
| Prevention checks | Branch table: 401 (no key, unknown, revoked, malformed, console cookie only: one identical body); 503 when the check itself fails (never allow); network or cache down: refuse; one case each (TC-API01-007-S01). |
| Done when | the security test `S01` of `AC-SEC-API-01-01` passes, and `@owasp A01, A07 AC-SEC-API-01-01` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-05 value above is used, not the LLD value. |

### ST-API01-007-BE-03 Wire RolePermissionPolicy.allow_key_scope

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Wiring in api_key_dependency.require_api_key(scope=enroll); built in backend/libs/access/policies/ (EPIC-SEC-01; method suggested) (not changed here) |
| Classes and methods | RolePermissionPolicy.allow_key_scope (platform class; contract C-API01-01) |
| What to do | Do not rebuild `RolePermissionPolicy.allow_key_scope`. Call it from api_key_dependency.require_api_key(scope=enroll) (built by backend/libs/access/policies/ (EPIC-SEC-01; method suggested)). The card is the wiring and the test that proves the control.<br>Controls to prove: A key with no scope for this route is refused 403; the scope is checked on the route itself, not by the caller's software |
| Depends on | Reuse RolePermissionPolicy.allow_key_scope (EPIC-SEC-01) |
| Test first | TC-API01-007-S02 (written first in ST-API01-007-BE-01) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 reuse table (wiring row of RolePermissionPolicy.allow_key_scope) |
| OWASP | A01 · AC-SEC-API-01-02 · A key with no scope for this route is refused 403; the scope is checked on the route itself, not by the caller's software |
| Prevention checks | Branch table: 403 (scope does not allow the route); 401 not reached; one case each (TC-API01-007-S02). |
| Done when | the security test `S02` of `AC-SEC-API-01-02` passes, and `@owasp A01 AC-SEC-API-01-02` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-007-BE-04 Wire TenantScopeService.scope_for_key

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Wiring in tenant_dependency.require_tenant (also refuses TENANT_SUSPENDED); built in backend/libs/access/services/tenant_scope_service.py (EPIC-SEC-01) (not changed here) |
| Classes and methods | TenantScopeService.scope_for_key (platform class; contract C-API01-01) |
| What to do | Do not rebuild `TenantScopeService.scope_for_key`. Call it from tenant_dependency.require_tenant (also refuses TENANT_SUSPENDED) (built by backend/libs/access/services/tenant_scope_service.py (EPIC-SEC-01)). The card is the wiring and the test that proves the control.<br>Controls to prove: The tenant is taken from the key only; a tenant name or foreign group in the body is refused or finds nothing |
| Depends on | Reuse TenantScopeService.scope_for_key (EPIC-SEC-01) |
| Test first | TC-API01-007-J01, TC-API01-007-P01, TC-API01-007-S03 (written first in ST-API01-007-BE-01) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 reuse table (wiring row of TenantScopeService.scope_for_key) |
| OWASP | A01 · AC-SEC-API-01-03 · The tenant is taken from the key only; a tenant name or foreign group in the body is refused or finds nothing |
| Prevention checks | Branch table: 403 TENANT_SUSPENDED and foreign tenant or group: finds nothing; 401 before it; one case each (TC-API01-007-J01, TC-API01-007-P01, TC-API01-007-S03). |
| Done when | the security test `S03` of `AC-SEC-API-01-03` passes, and `@owasp A01 AC-SEC-API-01-03` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-007-BE-05 Wire RateLimitService.check_failed_auth

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Wiring in api_key_dependency.require_api_key (failed-key counter and the 5-minute alert); built in backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01; method suggested) (not changed here) |
| Classes and methods | RateLimitService.check_failed_auth (platform class; contract -) |
| What to do | Do not rebuild `RateLimitService.check_failed_auth`. Call it from api_key_dependency.require_api_key (failed-key counter and the 5-minute alert) (built by backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01; method suggested)). The card is the wiring and the test that proves the control.<br>Controls to prove: Unknown, revoked and malformed keys get one identical reply; a revoked key is refused within 60 seconds; repeated wrong keys are limited and alerted<br>**Per DR-18:** The alert fires at 20 refusals from one key in 5 minutes; the value is a setting, not a constant. |
| Depends on | Reuse RateLimitService.check_failed_auth (EPIC-SEC-01) |
| Test first | TC-API01-007-S04 (written first in ST-API01-007-BE-01) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 reuse table (wiring row of RateLimitService.check_failed_auth) |
| OWASP | A07 · AC-SEC-API-01-12 · Unknown, revoked and malformed keys get one identical reply; a revoked key is refused within 60 seconds; repeated wrong keys are limited and alerted |
| Prevention checks | Branch table: 401 stays identical while the failed-key counter runs; 429 after the limit; alert at the setting; cache down: in-process counter; one case each (TC-API01-007-S04). |
| Done when | the security test `S04` of `AC-SEC-API-01-12` passes, and `@owasp A07 AC-SEC-API-01-12` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-18 value above is used, not the LLD value. |

### ST-API01-007-BE-06 Wire AuditService.record_security_event

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Wiring in api_key_dependency.require_api_key (401 and 403 are logged); built in backend/libs/audit/services/audit_service.py (EPIC-SEC-01; method suggested) (not changed here) |
| Classes and methods | AuditService.record_security_event (platform class; contract -) |
| What to do | Do not rebuild `AuditService.record_security_event`. Call it from api_key_dependency.require_api_key (401 and 403 are logged) (built by backend/libs/audit/services/audit_service.py (EPIC-SEC-01; method suggested)). The card is the wiring and the test that proves the control.<br>Controls to prove: Refused keys and scopes are written to the security log and counted for the alert |
| Depends on | Reuse AuditService.record_security_event (EPIC-SEC-01) |
| Test first | TC-API01-007-S04 (written first in ST-API01-007-BE-01) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 reuse table (wiring row of AuditService.record_security_event) |
| OWASP | A09 · AC-SEC-API-01-12 · Refused keys and scopes are written to the security log and counted for the alert |
| Prevention checks | Branch table: 401 and 403 each write one security-log row; a log failure never allows the call; one case each (TC-API01-007-S04). |
| Done when | the security test `S04` of `AC-SEC-API-01-12` passes, and `@owasp A09 AC-SEC-API-01-12` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API01-007-BE-01 | supporting | covered by ST-API01-007-BE-01 | backend/apps/recognition_api/dependencies/test_enroll_guard_order.py | 6.4 |
| ST-API01-007-BE-02 | AC-US-API01-007-02 | TC-API01-007-S01 | ApiKeyAuthenticationService.authenticate | 6.4 |
| ST-API01-007-BE-03 | AC-US-API01-007-03 | TC-API01-007-S02 | RolePermissionPolicy.allow_key_scope | 6.4 |
| ST-API01-007-BE-04 | AC-US-API01-007-01, AC-US-API01-007-04 | TC-API01-007-J01, TC-API01-007-P01, TC-API01-007-S03 | TenantScopeService.scope_for_key | 6.4 |
| ST-API01-007-BE-05 | AC-US-API01-007-05 | TC-API01-007-S04 | RateLimitService.check_failed_auth | 6.4 |
| ST-API01-007-BE-06 | AC-US-API01-007-05 | TC-API01-007-S04 | AuditService.record_security_event | 6.4 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 gives the file; until then use the LLD method steps named on the card). `@status` moves pseudo -> elaborated -> built; `/dev` does not mark a class built before its security test passes.
- Test first: the test-pack card writes every case of the story as a placeholder; each other card starts by making its own cases real.
- Update the LLD with the code when a name, path or step changes; the register of decisions wins over the LLD.
- A method stays under 30 lines and a service under 250 lines; split as the card says.
- No secrets, photos, templates or vectors in logs, errors or replies (secure coding baseline). Reuse the platform classes; do not copy them.
- The routes have no identifier in the path; the credential question (forms) and the late call after a sign-out do not apply to this API-only story.
- Sizes are relative; hours are shared out at sprint planning.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | LLD open point 13: Roles. No console role calls this route. Role rules for Platform Support (read-only) and Viewer (no admin actions) do not apply to /v1 calls; the creation of the key is in EPIC-TEN-05. | {blue}State in the contract that /v1 accepts keys only.{/blue} | |
| 2 | ST-API01-007-BE-02: LLD says ApiKeyAuthenticationService (EPIC-SEC-01). The register (DR-05) is used on the card. | {blue}Fold DR-05 into LLD v0.2{/blue} | |
| 3 | The LLD names no API-test file for this story; its P cases go in `backend/tests/api/test_enroll.py` (owned by ST-API01-013-IN-01), one class per story. | {blue}Keep one API test file per epic with a class per story{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
