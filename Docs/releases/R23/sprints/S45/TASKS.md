# Tasks R23 / S45 - EPIC-API: API01-007, API01-008

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done** (7 December 2026).

- [x] Task 1: Baseline: run every test of S01 to S44 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Result (7 Dec 2026): baseline 2144 passed, 3 xfailed = closing of S44 (copied unchanged).
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: TestGuardOrder.test_key_before_body_before_images (P0)  [ST-API01-007-BE-01]
  - Result (7 Dec 2026): `TestGuardOrder`: a wrong or missing key is 401 before the body is read (the guard is the only step that runs), a bad body is 400 before any image is decoded, a good call decodes after the guard. `TC-API01-007-J01`, `-S01`.
  - Story: US-API01-007 Integrator developer is refused unless the key, scope and tenant are right
  - Tests first: Writes all cases of the story first: TC-API01-007-J01/TC-API01-007-P01, TC-API01-007-S01, TC-API01-007-S02, TC-API01-007-S03, TC-API01-007-S04; named tests: TestGuardOrder.test_key_before_body_before_images
  - Files: `backend/apps/recognition_api/dependencies/test_enroll_guard_order.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/dependencies/test_enroll_guard_order.py`
  - Depends on: none
  - Acceptance: every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: Wire KeyVerificationService (EPIC-TEN-05) (P0)  [ST-API01-007-BE-02]
  - Result (7 Dec 2026): real chain wired in a test in front of the enrol route: `ApiKeyDependency` > `AccessGuardService` > `ApiKeyAuthenticationService` > `KeyVerificationService`; unknown, wrong, revoked, malformed, empty and missing keys give one identical 401. The LLD names differ from the built names (see change item 83). `tests/api/test_enroll_guard_wiring.py`.
  - Story: US-API01-007 Integrator developer is refused unless the key, scope and tenant are right
  - Tests first: TC-API01-007-S01 (written first in ST-API01-007-BE-01)
  - Files: Wiring in api_key_dependency.require_api_key on faces_router.enroll; built in EPIC-TEN-05 (KeyVerificationService; the LLD says backend/libs/access/services/api_key_authentication_service.py (EPIC-SEC-01)) (not changed here)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A01, A07 · AC-SEC-API-01-01 · No key, unknown key, revoked key or only a console cookie is refused with the same 401 body / Key lookup compares a hash in constant time; the reply never says whether the key id exists
  - Depends on: none
  - Acceptance: the security test `S01` of `AC-SEC-API-01-01` passes, and `@owasp A01, A07 AC-SEC-API-01-01` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-05 value above is used, not the LLD value. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: Wire RolePermissionPolicy.allow_key_scope (P0)  [ST-API01-007-BE-03]
  - Result (7 Dec 2026): the enrol scope is checked by `AccessGuardService.authorize_key` (`has_scope`); a key with only the recognise scope is 403 and nothing runs. `TC-API01-007-S03`.
  - Story: US-API01-007 Integrator developer is refused unless the key, scope and tenant are right
  - Tests first: TC-API01-007-S02 (written first in ST-API01-007-BE-01)
  - Files: Wiring in api_key_dependency.require_api_key(scope=enroll); built in backend/libs/access/policies/ (EPIC-SEC-01; method suggested) (not changed here)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A01 · AC-SEC-API-01-02 · A key with no scope for this route is refused 403; the scope is checked on the route itself, not by the caller's software
  - Depends on: none
  - Acceptance: the security test `S02` of `AC-SEC-API-01-02` passes, and `@owasp A01 AC-SEC-API-01-02` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: Wire TenantScopeService.scope_for_key (P0)  [ST-API01-007-BE-04]
  - Result (7 Dec 2026): `TenantDependency` takes the tenant from the key only; a `tenant_id` in the body is 400. `TC-API01-007-P01`.
  - Story: US-API01-007 Integrator developer is refused unless the key, scope and tenant are right
  - Tests first: TC-API01-007-J01, TC-API01-007-P01, TC-API01-007-S03 (written first in ST-API01-007-BE-01)
  - Files: Wiring in tenant_dependency.require_tenant (also refuses TENANT_SUSPENDED); built in backend/libs/access/services/tenant_scope_service.py (EPIC-SEC-01) (not changed here)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A01 · AC-SEC-API-01-03 · The tenant is taken from the key only; a tenant name or foreign group in the body is refused or finds nothing
  - Depends on: none
  - Acceptance: the security test `S03` of `AC-SEC-API-01-03` passes, and `@owasp A01 AC-SEC-API-01-03` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: Wire RateLimitService.check_failed_auth (P0)  [ST-API01-007-BE-05]
  - Result (7 Dec 2026): new `FailedKeyGuardService` (libs/access): 20 wrong keys in 5 minutes from one source (kept as a short hash) are stopped with 429 and Retry-After, the alert fires once, a broken store refuses 503; `ApiKeyDependency` now passes the caller address. 7 unit tests; `TC-API01-007-S02`. Defaults are a decision row (WV-33).
  - Story: US-API01-007 Integrator developer is refused unless the key, scope and tenant are right
  - Tests first: TC-API01-007-S04 (written first in ST-API01-007-BE-01)
  - Files: Wiring in api_key_dependency.require_api_key (failed-key counter and the 5-minute alert); built in backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01; method suggested) (not changed here)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A07 · AC-SEC-API-01-12 · Unknown, revoked and malformed keys get one identical reply; a revoked key is refused within 60 seconds; repeated wrong keys are limited and alerted
  - Depends on: none
  - Acceptance: the security test `S04` of `AC-SEC-API-01-12` passes, and `@owasp A07 AC-SEC-API-01-12` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-18 value above is used, not the LLD value. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: Wire AuditService.record_security_event (P0)  [ST-API01-007-BE-06]
  - Result (7 Dec 2026): refusals (401, 403) are written to the audit log and the security log by reason and route only; the key never appears. `TC-API01-007-S04`.
  - Story: US-API01-007 Integrator developer is refused unless the key, scope and tenant are right
  - Tests first: TC-API01-007-S04 (written first in ST-API01-007-BE-01)
  - Files: Wiring in api_key_dependency.require_api_key (401 and 403 are logged); built in backend/libs/audit/services/audit_service.py (EPIC-SEC-01; method suggested) (not changed here)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A09 · AC-SEC-API-01-12 · Refused keys and scopes are written to the security log and counted for the alert
  - Depends on: none
  - Acceptance: the security test `S04` of `AC-SEC-API-01-12` passes, and `@owasp A09 AC-SEC-API-01-12` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: TestEnrollLimits.test_oversize_413_before_read (P0)  [ST-API01-008-BE-01]
  - Result (7 Dec 2026): `TestEnrollLimits`: the body-size limit (image cap as text plus 64 KB) was not installed on the device API; it is now (`BodySizeMiddleware` in `create_app`). A body one byte over is 413 in the standard body before the key check and before any work. `TC-API01-008-J01`.
  - Story: US-API01-008 Integrator developer is protected by size, image-type and rate limits
  - Tests first: Writes all cases of the story first: TC-API01-008-J01/TC-API01-008-P01, TC-API01-008-S01, TC-API01-008-S02; named tests: TestEnrollLimits.test_oversize_413_before_read
  - Files: `backend/apps/recognition_api/middleware/test_enroll_limits.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/middleware/test_enroll_limits.py`
  - Depends on: none
  - Acceptance: every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S45, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Result (7 Dec 2026): closing 2165 passed, 3 expected xfail, 0 failed; gates pass; `test-results/regression/2026-12-07_closing/`.
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
