# Tasks R26 / S51 - EPIC-API: API02-009, API02-010

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Planned**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S50 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: Wire KeyVerificationService (EPIC-TEN-05) (P0)  [ST-API02-009-BE-01]
  - Story: US-API02-009 Integrator developer is refused unless the key, scope and tenant are right
  - Tests first: Writes all cases of the story first: TC-API02-009-S01, TC-API02-009-S02, TC-API02-009-S03, TC-API02-009-S04
  - Files: Wiring in api_key_dependency.require_api_key on both routers; built in EPIC-TEN-05 (KeyVerificationService; the LLD says backend/libs/access/services/api_key_authentication_service.py (EPIC-SEC-01)) (not changed here); also New (Suggested, the LLD names no test file for this story): `backend/tests/s
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A01, A07 · AC-SEC-API-02-01 · No key, unknown key, revoked key or a console cookie is refused 401 with the same body; no image is processed and no search is made / Key lookup compares a hash in constant time; unknown, revoked and malformed 
  - Depends on: none
  - Acceptance: the security test `S01` of `AC-SEC-API-02-01` passes, and `@owasp A01, A07 AC-SEC-API-02-01` is in the class block of the pseudo-code; every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-resul Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: Wire RolePermissionPolicy.allow_key_scope (P0)  [ST-API02-009-BE-02]
  - Story: US-API02-009 Integrator developer is refused unless the key, scope and tenant are right
  - Tests first: TC-API02-009-S02 (written first in ST-API02-009-BE-01)
  - Files: Wiring in api_key_dependency.require_api_key(scope=verify or identify); built in backend/libs/access/policies/ (EPIC-SEC-01; method suggested) (not changed here)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A01 · AC-SEC-API-02-02 · A key whose scope does not allow the route is refused 403 on the route itself
  - Depends on: none
  - Acceptance: the security test `S02` of `AC-SEC-API-02-02` passes, and `@owasp A01 AC-SEC-API-02-02` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: Wire TenantScopeService.scope_for_key (P0)  [ST-API02-009-BE-03]
  - Story: US-API02-009 Integrator developer is refused unless the key, scope and tenant are right
  - Tests first: TC-API02-009-S03 (written first in ST-API02-009-BE-01)
  - Files: Wiring in tenant_dependency.require_tenant; built in backend/libs/access/services/tenant_scope_service.py (EPIC-SEC-01) (not changed here)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A01 · AC-SEC-API-02-03 · The tenant comes from the key only; a tenant name or a foreign group in the body finds nothing
  - Depends on: none
  - Acceptance: the security test `S03` of `AC-SEC-API-02-03` passes, and `@owasp A01 AC-SEC-API-02-03` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: Wire RateLimitService.check_failed_auth (P0)  [ST-API02-009-BE-04]
  - Story: US-API02-009 Integrator developer is refused unless the key, scope and tenant are right
  - Tests first: TC-API02-009-S04 (written first in ST-API02-009-BE-01)
  - Files: Wiring in api_key_dependency.require_api_key; built in backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01; method suggested) (not changed here)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A07 · AC-SEC-API-02-12 · Repeated wrong keys are limited and alerted; the reply never says whether the key id exists; revoked key refused within 60 seconds
  - Depends on: none
  - Acceptance: the security test `S04` of `AC-SEC-API-02-12` passes, and `@owasp A07 AC-SEC-API-02-12` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-18 value above is used, not the LLD value. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: Wire AuditService.record_security_event (P0)  [ST-API02-009-BE-05]
  - Story: US-API02-009 Integrator developer is refused unless the key, scope and tenant are right
  - Tests first: TC-API02-009-S04 (written first in ST-API02-009-BE-01)
  - Files: Wiring in api_key_dependency.require_api_key; built in backend/libs/audit/services/audit_service.py (EPIC-SEC-01; method suggested) (not changed here)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A09 · AC-SEC-API-02-12 · Refused keys and scopes go to the security log and to the alert counter
  - Depends on: none
  - Acceptance: the security test `S04` of `AC-SEC-API-02-12` passes, and `@owasp A09 AC-SEC-API-02-12` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: TestRecognitionRequests.test_top_k_1_to_10 (P0)  [ST-API02-010-BE-03]
  - Story: US-API02-010 Integrator developer gets clean validation of every field and image
  - Tests first: Writes all cases of the story first: TC-API02-010-S01, TC-API02-010-S02, TC-API02-010-S03; named tests: TestRecognitionRequests.test_top_k_1_to_10; TestRecognitionRequests.test_threshold_range; TestRecognitionRequests.test_unknown_field_refused
  - Files: `backend/apps/recognition_api/schemas/recognition/test_recognition_request_schemas.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/schemas/recognition/test_recognition_request_schemas.py`
  - Depends on: none
  - Acceptance: every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: Regression and close of the sprint: re-run every test of S01 to S51, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
