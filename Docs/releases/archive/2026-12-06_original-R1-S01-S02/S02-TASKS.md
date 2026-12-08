# Tasks R1 / S02 - Security foundation, remainder (EPIC-SEC-01)

Draft v0.1 - written by `/prd` (S28 method, sprint 2 of release R1), 6 December 2026. Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: nothing built; `/dev` takes the first open task.

Order: baseline, carry-in tasks from S01 (A1 to A4), then the 71 cards by dependency layer (layer 0 first), then the closing regression and the release gate for R1. Every card task is "tests first, see them fail, then build".

- [ ] Task 0: Baseline. Run every test of S01 (929 passed, 2 expected xfail that wait for owner actions, 275 security tests) with the same commands as `sprints/S01/test-results/regression/2026-12-06_closing/`, and save to `sprints/S02/test-results/regression/<date>_baseline/` (P0)  [none]
  - Acceptance: the S01 counts are reproduced exactly (929 passed, 2 xfailed, 0 failed, 0 skipped); if not, the sprint stops and the failure is reported.

- [ ] Task A1: Front-end project set-up: `package.json`, TypeScript, Vitest, Playwright, ESLint and the structure check in `frontend/`, so the front-end cards of this sprint can run (P0)  [DEF-SEC-003 / S01 carry-in]
  - Why: S01 could run only a node shim for `security-headers.ts`; `standard-error.spec.ts` and the e2e specs were never run. The 9 front-end cards of this sprint (SafeLink, SafeText, csv-safe, ConfirmWithReason, SecretShownOnce, session store, api-client, sign-in schema and messages) need a real runner.
  - Acceptance: `npm test` (Vitest) and `npx playwright test` run; the S01 front-end tests (`security-headers`, `standard-error`) run and pass or are reported; versions saved in the baseline folder.

- [ ] Task A2: PostgreSQL 16 test run for S01 data code (prevention action PA-01, defects DEF-SEC-001 and DEF-SEC-002) (P0)  [DEF-SEC-001, DEF-SEC-002]
  - Do: start PostgreSQL 16 with pgvector (compose service), create the role `fdapi_platform` before migration 0004, run migrations 0000 to the latest, the RLS tests and the sign-in lookup test with the platform role; add the PostgreSQL step to the gate preflight.
  - Acceptance: RLS, REVOKE and the retention trigger are proven on PostgreSQL 16; the sign-in lookup of platform users works under RLS; the two defects are set to Fixed with the run folder, or reported with the output. Needs a container runtime (owner: port 6379 on this machine is used by another project, use another port).

- [ ] Task A3: Build tools and lock files (prevention action PA-02, defect DEF-SEC-003) (P1)  [DEF-SEC-003]
  - Do: install `cyclonedx-py`, npm and uv on the build host; create `backend/uv.lock` and the front-end lock file; run the `sbom` and `locked-install` gates of the pipeline.
  - Acceptance: component list (SBOM) written; locked install reproduces; DEF-SEC-003 closed.

- [ ] Task A4: Owner rows that make the 2 expected-failure tests pass: record the dated incident-plan walk-through and the dated threat-note review (P1)  [ST-SEC01-019 and ST-SEC01-025 follow-up]
  - Acceptance: the owner writes the two dated rows; the two xfail tests turn into passes in the closing run. If the owner has not done it by the closing task, the two stay xfail and are listed in the release gate as open owner actions.

- [ ] Task 1: InvalidRequestException (P0)  [ST-SEC01-005-BE-05]
  - Story / criterion: US-SEC01-005 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-005; the story's cases are closed in ST-SEC01-005-BE-07.
  - Files: `backend/libs/common/errors/invalid_request_exception.py` - New
  - Pseudo-code: `backend/libs/common/errors/invalid_request_exception.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 2: MailHeaderService (P0)  [ST-SEC01-006-BE-03]
  - Story / criterion: US-SEC01-006 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/common/services/test_mail_header_service.py` (supporting, no TC id; carries US-SEC01-006 and the criterion).
  - Files: `backend/libs/common/services/mail_header_service.py` - New; `backend/libs/common/services/test_mail_header_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/services/mail_header_service.py`; `backend/libs/common/services/test_mail_header_service.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 3: SafeText, SafeLink (P0)  [ST-SEC01-007-FE-01]
  - Story / criterion: US-SEC01-007 / AC-SEC01-007-01
  - Tests first: TC-SEC01-007-S01; Unit test beside the class: `frontend/src/components/ui/SafeText/SafeText.test.tsx` (supporting, no TC id; carries US-SEC01-007 and the criterion).; `TC-SEC01-007-S01` (AC-SEC-PLT-14) in `frontend/tests/e2e/script-strings.spec.ts`
  - Files: `frontend/src/components/ui/SafeText/SafeText.tsx` - New; `frontend/src/components/ui/SafeText/index.ts` - New; `frontend/src/components/ui/SafeText/SafeText.test.tsx` - New (unit test beside the class); `frontend/src/components/ui/SafeLink/SafeLink.tsx` - New; `frontend/src/components/ui/SafeLink/index.ts` - New; `frontend/src/components/ui/SafeLink/SafeLink.test.tsx` - New (unit test beside the class)
  - Pseudo-code: `frontend/src/components/ui/SafeLink/SafeLink.tsx`; `frontend/src/components/ui/SafeText/SafeText.tsx`
  - Security: A03 AC-SEC-PLT-14
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-14` passes, and `@owasp A03 AC-SEC-PLT-14` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes; no UX state of its own; the screen epic proves the states. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 4: escapeCsvCell (P0)  [ST-SEC01-007-FE-02]
  - Story / criterion: US-SEC01-007 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `frontend/src/lib/csv-safe.test.ts` (supporting, no TC id; carries US-SEC01-007 and the criterion).
  - Files: `frontend/src/lib/csv-safe.ts` - New; `frontend/src/lib/csv-safe.test.ts` - New (unit test beside the class)
  - Pseudo-code: `frontend/src/lib/csv-safe.ts`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 5: (lint rules) (P0)  [ST-SEC01-007-FE-03]
  - Story / criterion: US-SEC01-007 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a Vitest unit test beside the file that carries US-SEC01-007; the story's cases are closed in ST-SEC01-007-FE-04.
  - Files: `frontend/eslint.config.mjs` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 6: PayloadTooLargeException, InvalidImageException (P0)  [ST-SEC01-008-BE-03]
  - Story / criterion: US-SEC01-008 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-008; the story's cases are closed in ST-SEC01-008-BE-04.
  - Files: `backend/libs/common/errors/payload_too_large_exception.py` - New; `backend/libs/ml_runtime/errors/invalid_image_exception.py` - New
  - Pseudo-code: `backend/libs/common/errors/payload_too_large_exception.py`; `backend/libs/ml_runtime/errors/invalid_image_exception.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 7: TenantStatusPolicy (P0)  [ST-SEC01-009-BE-02]
  - Story / criterion: US-SEC01-009 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/tenants/policies/test_tenant_status_policy.py` (supporting, no TC id; carries US-SEC01-009 and the criterion).
  - Files: `backend/libs/tenants/policies/tenant_status_policy.py` - New; `backend/libs/tenants/policies/test_tenant_status_policy.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/tenants/policies/tenant_status_policy.py`; `backend/libs/tenants/policies/test_tenant_status_policy.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 8: ConflictException (P0)  [ST-SEC01-009-BE-04]
  - Story / criterion: US-SEC01-009 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-009; the story's cases are closed in ST-SEC01-009-BE-05.
  - Files: `backend/libs/common/errors/conflict_exception.py` - New
  - Pseudo-code: `backend/libs/common/errors/conflict_exception.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 9: IdempotencyKeyModel, IdempotencyKeyRepository (P0)  [ST-SEC01-010-BE-02]
  - Story / criterion: US-SEC01-010 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-010; the story's cases are closed in ST-SEC01-010-BE-06.
  - Files: `backend/libs/database/models/idempotency_key_model.py` - New; `backend/libs/database/repositories/idempotency_key/contract.py` - New; `backend/libs/database/repositories/idempotency_key/database.py` - New; `backend/libs/database/repositories/idempotency_key/__init__.py` - New
  - Pseudo-code: `backend/libs/database/models/idempotency_key_model.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 10: IdempotencyDependency (P0)  [ST-SEC01-010-BE-05]
  - Story / criterion: US-SEC01-010 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/admin_api/dependencies/test_idempotency_dependency.py` (supporting, no TC id; carries US-SEC01-010 and the criterion).
  - Files: `backend/apps/admin_api/dependencies/idempotency_dependency.py` - New; `backend/apps/admin_api/dependencies/test_idempotency_dependency.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/admin_api/dependencies/idempotency_dependency.py`; `backend/apps/admin_api/dependencies/test_idempotency_dependency.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 11: BodySizeMiddleware (P0)  [ST-SEC01-011-BE-02]
  - Story / criterion: US-SEC01-011 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/recognition_api/middleware/test_body_size_middleware.py` (supporting, no TC id; carries US-SEC01-011 and the criterion).
  - Files: `backend/apps/recognition_api/middleware/body_size_middleware.py` - New; `backend/apps/recognition_api/middleware/test_body_size_middleware.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/recognition_api/middleware/body_size_middleware.py`; `backend/apps/recognition_api/middleware/test_body_size_middleware.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 12: AdminBodySizeMiddleware (P0)  [ST-SEC01-011-BE-03]
  - Story / criterion: US-SEC01-011 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/admin_api/middleware/test_admin_body_size_middleware.py` (supporting, no TC id; carries US-SEC01-011 and the criterion).
  - Files: `backend/apps/admin_api/middleware/admin_body_size_middleware.py` - New; `backend/apps/admin_api/middleware/test_admin_body_size_middleware.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/admin_api/middleware/admin_body_size_middleware.py`; `backend/apps/admin_api/middleware/test_admin_body_size_middleware.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 13: RateLimitDependency (P0)  [ST-SEC01-011-BE-06]
  - Story / criterion: US-SEC01-011 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/recognition_api/dependencies/test_rate_limit_dependency.py` (supporting, no TC id; carries US-SEC01-011 and the criterion).
  - Files: `backend/apps/recognition_api/dependencies/rate_limit_dependency.py` - New; `backend/apps/recognition_api/dependencies/test_rate_limit_dependency.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/recognition_api/dependencies/rate_limit_dependency.py`; `backend/apps/recognition_api/dependencies/test_rate_limit_dependency.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 14: JobQueuePort, JobNamesService (P0)  [ST-SEC01-012-BE-01]
  - Story / criterion: US-SEC01-012 / AC-SEC01-012-01
  - Tests first: TC-SEC01-012-S01; Unit test beside the class: `backend/libs/queues/ports/test_job_queue_port.py` (supporting, no TC id; carries US-SEC01-012 and the criterion).; `TC-SEC01-012-S01` (AC-SEC-PLT-46) in `backend/tests/security/test_job_payloads.py` (c
  - Files: `backend/libs/queues/ports/job_queue_port.py` - New; `backend/libs/queues/services/job_names_service.py` - New; `backend/libs/queues/ports/test_job_queue_port.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/queues/ports/job_queue_port.py`; `backend/libs/queues/ports/test_job_queue_port.py`; `backend/libs/queues/services/job_names_service.py`
  - Security: A08 AC-SEC-PLT-46
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-46` passes, and `@owasp A08 AC-SEC-PLT-46` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 15: ApiKeyModel, ApiKeyRepository (P0)  [ST-SEC01-013-BE-02]
  - Story / criterion: US-SEC01-013 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-013; the story's cases are closed in ST-SEC01-013-BE-07.
  - Files: `backend/libs/api_keys/models/api_key_model.py` - New (class owned by EPIC-TEN-05, DR-05); `backend/libs/api_keys/repositories/api_key/contract.py` - New (class owned by EPIC-TEN-05, DR-05); `backend/libs/api_keys/repositories/api_key/database.py` - New (class owned by EPIC-TEN-05, DR-05); `backend/libs/api_keys/repositories/api_key/__init__.py` - New (class owned by EPIC-TEN-05, DR-05)
  - Pseudo-code: `backend/libs/api_keys/models/api_key_model.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 16: PasswordHashService (P0)  [ST-SEC01-013-BE-06]
  - Story / criterion: US-SEC01-013 / AC-SEC01-013-01
  - Tests first: TC-SEC01-013-S01; Unit test beside the class: `backend/libs/accounts/services/test_password_hash_service.py` (supporting, no TC id; carries US-SEC01-013 and the criterion).; `TC-SEC01-013-S01` (AC-SEC-PLT-07) in `backend/tests/security/test_credent
  - Files: `backend/libs/accounts/services/password_hash_service.py` - New; `backend/libs/accounts/services/test_password_hash_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/services/password_hash_service.py`; `backend/libs/accounts/services/test_password_hash_service.py`
  - Security: A02 AC-SEC-PLT-07
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-07` passes, and `@owasp A02 AC-SEC-PLT-07` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 17: SecretShownOnce (P0)  [ST-SEC01-013-FE-01]
  - Story / criterion: US-SEC01-013 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `frontend/src/components/console/SecretShownOnce/SecretShownOnce.test.tsx` (supporting, no TC id; carries US-SEC01-013 and the criterion).
  - Files: `frontend/src/components/console/SecretShownOnce/SecretShownOnce.tsx` - New; `frontend/src/components/console/SecretShownOnce/index.ts` - New; `frontend/src/components/console/SecretShownOnce/SecretShownOnce.test.tsx` - New (unit test beside the class); `frontend/stories/console/SecretShownOnce.stories.tsx` - New
  - Pseudo-code: `frontend/src/components/console/SecretShownOnce/SecretShownOnce.tsx`; `frontend/stories/console/SecretShownOnce.stories.tsx`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 18: (data file) (P0)  [ST-SEC01-014-BE-05]
  - Story / criterion: US-SEC01-014 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-014; the story's cases are closed in ST-SEC01-014-BE-10.
  - Files: `backend/config/common_passwords.txt` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 19: PasswordHistoryModel, PasswordHistoryRepository (P0)  [ST-SEC01-014-BE-06]
  - Story / criterion: US-SEC01-014 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-014; the story's cases are closed in ST-SEC01-014-BE-10.
  - Files: `backend/libs/accounts/models/password_history_model.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/repositories/password_history/contract.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/repositories/password_history/database.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/repositories/password_history/__init__.py` - New (class owned by EPIC-LGN-01, DR-05)
  - Pseudo-code: `backend/libs/accounts/models/password_history_model.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 20: UnlockAccountCommand (P0)  [ST-SEC01-014-BE-09]
  - Story / criterion: US-SEC01-014 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/control_panel/commands/test_unlock_account_command.py` (supporting, no TC id; carries US-SEC01-014 and the criterion).
  - Files: `backend/apps/control_panel/commands/unlock_account_command.py` - New; `backend/apps/control_panel/commands/test_unlock_account_command.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/control_panel/commands/test_unlock_account_command.py`; `backend/apps/control_panel/commands/unlock_account_command.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 21: SessionCookiePresenter (P0)  [ST-SEC01-015-BE-05]
  - Story / criterion: US-SEC01-015 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/admin_api/presenters/test_session_cookie_presenter.py` (supporting, no TC id; carries US-SEC01-015 and the criterion).
  - Files: `backend/apps/admin_api/presenters/session_cookie_presenter.py` - New; `backend/apps/admin_api/presenters/test_session_cookie_presenter.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/admin_api/presenters/session_cookie_presenter.py`; `backend/apps/admin_api/presenters/test_session_cookie_presenter.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 22: SecretCipherService (P0)  [ST-SEC01-016-BE-01]
  - Story / criterion: US-SEC01-016 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/common/services/test_secret_cipher_service.py` (supporting, no TC id; carries US-SEC01-016 and the criterion).
  - Files: `backend/libs/common/services/secret_cipher_service.py` - New; `backend/libs/common/services/test_secret_cipher_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/services/secret_cipher_service.py`; `backend/libs/common/services/test_secret_cipher_service.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 23: MfaFactorModel, MfaFactorRepository (P0)  [ST-SEC01-016-BE-02]
  - Story / criterion: US-SEC01-016 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-016; the story's cases are closed in ST-SEC01-016-BE-07.
  - Files: `backend/libs/accounts/models/mfa_factor_model.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/repositories/mfa_factor/contract.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/repositories/mfa_factor/database.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/repositories/mfa_factor/__init__.py` - New (class owned by EPIC-LGN-01, DR-05)
  - Pseudo-code: `backend/libs/accounts/models/mfa_factor_model.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 24: MfaRequirementPolicy (P0)  [ST-SEC01-016-BE-03]
  - Story / criterion: US-SEC01-016 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/accounts/policies/test_mfa_requirement_policy.py` (supporting, no TC id; carries US-SEC01-016 and the criterion).
  - Files: `backend/libs/accounts/policies/mfa_requirement_policy.py` - New; `backend/libs/accounts/policies/test_mfa_requirement_policy.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/policies/mfa_requirement_policy.py`; `backend/libs/accounts/policies/test_mfa_requirement_policy.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 25: ChallengeCacheService (P0)  [ST-SEC01-016-BE-05]
  - Story / criterion: US-SEC01-016 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/cache/services/test_challenge_cache_service.py` (supporting, no TC id; carries US-SEC01-016 and the criterion).
  - Files: `backend/libs/cache/services/challenge_cache_service.py` - New; `backend/libs/cache/services/test_challenge_cache_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/cache/services/challenge_cache_service.py`; `backend/libs/cache/services/test_challenge_cache_service.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 26: AuthService (P0)  [ST-SEC01-016-FE-01]
  - Story / criterion: US-SEC01-016 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a Vitest unit test beside the file that carries US-SEC01-016; the story's cases are closed in ST-SEC01-016-BE-07.
  - Files: `frontend/src/features/auth/services/auth.service.ts` - New; `frontend/src/features/auth/schemas/signInSchema.ts` - New; `frontend/src/features/auth/constants/signInMessages.ts` - New; `frontend/src/store/sessionStore.ts` - New
  - Pseudo-code: `frontend/src/features/auth/constants/signInMessages.ts`; `frontend/src/features/auth/schemas/signInSchema.ts`; `frontend/src/features/auth/services/auth.service.ts`; `frontend/src/store/sessionStore.ts`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 27: StrictRequestModel (P0)  [ST-SEC01-005-BE-01]
  - Story / criterion: US-SEC01-005 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/common/models/test_strict_request_model.py` (supporting, no TC id; carries US-SEC01-005 and the criterion).
  - Files: `backend/libs/common/models/strict_request_model.py` - New; `backend/libs/common/models/test_strict_request_model.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/models/strict_request_model.py`; `backend/libs/common/models/test_strict_request_model.py`
  - Depends on: ST-SEC01-005-BE-03 (IdentifierPolicy)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 28: ValidationErrorService (P0)  [ST-SEC01-005-BE-04]
  - Story / criterion: US-SEC01-005 / AC-SEC01-005-01
  - Tests first: TC-SEC01-005-S01; Unit test beside the class: `backend/libs/common/services/test_validation_error_service.py` (supporting, no TC id; carries US-SEC01-005 and the criterion).; `TC-SEC01-005-S01` (AC-SEC-PLT-12) in `backend/tests/security/test_input_
  - Files: `backend/libs/common/services/validation_error_service.py` - New; `backend/libs/common/services/test_validation_error_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/services/test_validation_error_service.py`; `backend/libs/common/services/validation_error_service.py`
  - Security: A03 AC-SEC-PLT-12
  - Depends on: ST-SEC01-005-BE-05 (InvalidRequestException)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-12` passes, and `@owasp A03 AC-SEC-PLT-12` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 29: SchemaNegativeCaseHelper, TestInputValidation, TestListContracts (P0)  [ST-SEC01-005-BE-07]
  - Story / criterion: US-SEC01-005 / AC-SEC01-005-01, AC-SEC01-005-02
  - Tests first: TC-SEC01-005-S01, TC-SEC01-005-S02; This card holds the tests; write them first.; `TC-SEC01-005-S01` (AC-SEC-PLT-12): `test_bad_field_refused_and_nothing_saved`; `TC-SEC01-005-S02` (AC-SEC-PLT-16): `test_unlisted_sort_or_filter_refused`; This is the test-pack card o
  - Files: `backend/tests/security/helpers/schema_negative_case_helper.py` - New; `backend/tests/security/test_input_validation.py` - New; `backend/tests/security/test_list_contracts.py` - New
  - Pseudo-code: `backend/tests/security/helpers/schema_negative_case_helper.py`; `backend/tests/security/test_input_validation.py`; `backend/tests/security/test_list_contracts.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-005-S01, TC-SEC01-005-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 30: TestInjection, TestLineBreaks (P0)  [ST-SEC01-006-BE-04]
  - Story / criterion: US-SEC01-006 / AC-SEC01-006-01, AC-SEC01-006-02
  - Tests first: TC-SEC01-006-S01, TC-SEC01-006-S02; This card holds the tests; write them first.; `TC-SEC01-006-S01` (AC-SEC-PLT-13): `test_hostile_string_is_plain_text`; `TC-SEC01-006-S02` (AC-SEC-PLT-17): `test_no_extra_header_log_entry_or_recipient`; This is the test-pack card o
  - Files: `backend/tests/data/hostile_strings.json` - New; `backend/tests/security/test_injection.py` - New; `backend/tests/security/test_line_breaks.py` - New
  - Pseudo-code: `backend/tests/security/test_injection.py`; `backend/tests/security/test_line_breaks.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-006-S01, TC-SEC01-006-S02, TC-SEC01-006-S03; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 31: ScriptStringsSpec (P0)  [ST-SEC01-007-FE-04]
  - Story / criterion: US-SEC01-007 / AC-SEC01-007-01
  - Tests first: TC-SEC01-007-S01; This card holds the tests; write them first.; `TC-SEC01-007-S01` (AC-SEC-PLT-14): `shows_script_strings_as_text`; This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started
  - Files: `frontend/tests/e2e/script-strings.spec.ts` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-007-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 32: ImageCheckService, CheckedImage (P0)  [ST-SEC01-008-BE-02]
  - Story / criterion: US-SEC01-008 / AC-SEC01-008-01
  - Tests first: TC-SEC01-008-S01; Unit test beside the class: `backend/libs/ml_runtime/services/test_image_check_service.py` (supporting, no TC id; carries US-SEC01-008 and the criterion).; `TC-SEC01-008-S01` (AC-SEC-PLT-15) in `backend/tests/security/test_image_u
  - Files: `backend/libs/ml_runtime/services/image_check_service.py` - New; `backend/libs/ml_runtime/models/checked_image_model.py` - New; `backend/libs/ml_runtime/services/test_image_check_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/ml_runtime/models/checked_image_model.py`; `backend/libs/ml_runtime/services/image_check_service.py`; `backend/libs/ml_runtime/services/test_image_check_service.py`
  - Security: A03 AC-SEC-PLT-15; A08 AC-SEC-PLT-15
  - Depends on: ST-SEC01-008-BE-03 (PayloadTooLargeException)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-15` passes, and `@owasp A03 AC-SEC-PLT-15` is in the class block of the pseudo-code; the security test `S01` of `AC-SEC-PLT-15` passes, and `@owasp A08 AC-SEC-PLT-15` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 33: UploadTestSetBuilder, TestImageUpload (P0)  [ST-SEC01-008-BE-04]
  - Story / criterion: US-SEC01-008 / AC-SEC01-008-01
  - Tests first: TC-SEC01-008-S01; This card holds the tests; write them first.; `TC-SEC01-008-S01` (AC-SEC-PLT-15): `build`, `test_each_case_refused_or_accepted_in_memory`; This is the test-pack card of the story: it closes the story's tests and lists every case (
  - Files: `backend/tests/data/images/make_upload_test_set.py` - New; `backend/tests/security/test_image_upload.py` - New
  - Pseudo-code: `backend/tests/data/images/make_upload_test_set.py`; `backend/tests/security/test_image_upload.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-008-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 34: StatusTransitionPolicy (P0)  [ST-SEC01-009-BE-01]
  - Story / criterion: US-SEC01-009 / AC-SEC01-009-01
  - Tests first: TC-SEC01-009-S01; Unit test beside the class: `backend/libs/common/policies/test_status_transition_policy.py` (supporting, no TC id; carries US-SEC01-009 and the criterion).; `TC-SEC01-009-S01` (AC-SEC-PLT-19) in `backend/tests/security/test_status
  - Files: `backend/libs/common/policies/status_transition_policy.py` - New; `backend/libs/common/policies/test_status_transition_policy.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/policies/status_transition_policy.py`; `backend/libs/common/policies/test_status_transition_policy.py`
  - Security: A04 AC-SEC-PLT-19
  - Depends on: ST-SEC01-009-BE-02 (TenantStatusPolicy); ST-SEC01-009-BE-03 (KeyStatusPolicy); ST-SEC01-009-BE-04 (ConflictException)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-19` passes, and `@owasp A04 AC-SEC-PLT-19` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 35: TestStatusTransitions (P0)  [ST-SEC01-009-BE-05]
  - Story / criterion: US-SEC01-009 / AC-SEC01-009-01
  - Tests first: TC-SEC01-009-S01; This card holds the tests; write them first.; `TC-SEC01-009-S01` (AC-SEC-PLT-19): `test_every_pair`; This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and cl
  - Files: `backend/tests/security/test_status_transitions.py` - New
  - Pseudo-code: `backend/tests/security/test_status_transitions.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-009-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 36: (migration) (P0)  [ST-SEC01-009-BE-06]
  - Story / criterion: US-SEC01-009 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an upgrade, downgrade, upgrade check on an empty database that carries US-SEC01-009; the story's cases are closed in ST-SEC01-009-BE-05.
  - Files: `backend/migrations/versions/0000_tenants_base.py` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-002-BE-09 (Alembic set-up) - story 002
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 37: IdempotencyService (P0)  [ST-SEC01-010-BE-01]
  - Story / criterion: US-SEC01-010 / AC-SEC01-010-01
  - Tests first: TC-SEC01-010-S01; Unit test beside the class: `backend/libs/database/services/test_idempotency_service.py` (supporting, no TC id; carries US-SEC01-010 and the criterion).; `TC-SEC01-010-S01` (AC-SEC-PLT-20) in `backend/tests/security/test_idempoten
  - Files: `backend/libs/database/services/idempotency_service.py` - New; `backend/libs/database/services/test_idempotency_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/database/services/idempotency_service.py`; `backend/libs/database/services/test_idempotency_service.py`
  - Security: A04 AC-SEC-PLT-20
  - Depends on: ST-SEC01-009-BE-04 (ConflictException) - story 009; ST-SEC01-010-BE-02 (IdempotencyKeyRepository)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-20` passes, and `@owasp A04 AC-SEC-PLT-20` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 38: MultiStepActionRegister, TestIdempotency, TestRollback (P0)  [ST-SEC01-010-BE-06]
  - Story / criterion: US-SEC01-010 / AC-SEC01-010-01, AC-SEC01-010-02
  - Tests first: TC-SEC01-010-S01, TC-SEC01-010-S02; This card holds the tests; write them first.; `TC-SEC01-010-S01` (AC-SEC-PLT-20): `test_second_request_has_no_second_effect`; `TC-SEC01-010-S02` (AC-SEC-PLT-24): `test_forced_failure_at_each_step_undoes_all`; This is the test-pack
  - Files: `backend/tests/security/multi_step_actions_register.py` - New; `backend/tests/security/test_idempotency.py` - New; `backend/tests/security/test_rollback.py` - New
  - Pseudo-code: `backend/tests/security/multi_step_actions_register.py`; `backend/tests/security/test_idempotency.py`; `backend/tests/security/test_rollback.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-010-S01, TC-SEC01-010-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 39: RequestLimitService (P0)  [ST-SEC01-011-BE-01]
  - Story / criterion: US-SEC01-011 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/common/services/test_request_limit_service.py` (supporting, no TC id; carries US-SEC01-011 and the criterion).; `TC-SEC01-008-S01` (AC-SEC-PLT-15, story of the criterion owner) runs in the
  - Files: `backend/libs/common/services/request_limit_service.py` - New; `backend/libs/common/services/test_request_limit_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/services/request_limit_service.py`; `backend/libs/common/services/test_request_limit_service.py`
  - Security: A04 AC-SEC-PLT-15
  - Depends on: ST-SEC01-008-BE-03 (PayloadTooLargeException) - story 008
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-15` passes, and `@owasp A04 AC-SEC-PLT-15` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 40: RateLimitService, RateLimitedException (P0)  [ST-SEC01-011-BE-04]
  - Story / criterion: US-SEC01-011 / AC-SEC01-011-01
  - Tests first: TC-SEC01-011-S01; Unit test beside the class: `backend/libs/cache/services/test_rate_limit_service.py` (supporting, no TC id; carries US-SEC01-011 and the criterion).; `TC-SEC01-011-S01` (AC-SEC-PLT-21) in `backend/tests/security/test_limits.py` (c
  - Files: `backend/libs/cache/services/rate_limit_service.py` - New; `backend/libs/cache/errors/rate_limited_exception.py` - New; `backend/libs/cache/services/test_rate_limit_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/cache/errors/rate_limited_exception.py`; `backend/libs/cache/services/rate_limit_service.py`; `backend/libs/cache/services/test_rate_limit_service.py`
  - Security: A04 AC-SEC-PLT-21
  - Depends on: ST-SEC01-011-BE-06 (RateLimitDependency); ST-SEC01-020-BE-01 (SecuritySettings) - story 020
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-21` passes, and `@owasp A04 AC-SEC-PLT-21` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 41: TestLimits (P0)  [ST-SEC01-011-BE-07]
  - Story / criterion: US-SEC01-011 / AC-SEC01-011-01
  - Tests first: TC-SEC01-011-S01; This card holds the tests; write them first.; `TC-SEC01-011-S01` (AC-SEC-PLT-21): `test_oversize_body_413`, `test_page_size_capped`, `test_rate_limit_429_with_retry_after`; This is the test-pack card of the story: it closes the st
  - Files: `backend/tests/security/test_limits.py` - New
  - Pseudo-code: `backend/tests/security/test_limits.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-011-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 42: TestJobPayloads (P0)  [ST-SEC01-012-BE-02]
  - Story / criterion: US-SEC01-012 / AC-SEC01-012-01
  - Tests first: TC-SEC01-012-S01; This card holds the tests; write them first.; `TC-SEC01-012-S01` (AC-SEC-PLT-46): `test_crafted_payload_refused`; This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started
  - Files: `backend/tests/security/test_job_payloads.py` - New
  - Pseudo-code: `backend/tests/security/test_job_payloads.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-012-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 43: (door) (P0)  [ST-SEC01-012-BE-03]
  - Story / criterion: US-SEC01-012 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an import check that every name in `__all__` resolves that carries US-SEC01-012; the story's cases are closed in ST-SEC01-012-BE-02.
  - Files: `backend/libs/queues/__init__.py` - Extend (exists in skeleton)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-012-BE-01 (JobQueuePort)
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 44: TestCredentialStorage, TestTokenRandomness (P0)  [ST-SEC01-013-BE-07]
  - Story / criterion: US-SEC01-013 / AC-SEC01-013-01, AC-SEC01-013-02
  - Tests first: TC-SEC01-013-S01, TC-SEC01-013-S02; This card holds the tests; write them first.; `TC-SEC01-013-S01` (AC-SEC-PLT-07): `test_stored_password_and_key_are_hashes`; `TC-SEC01-013-S02` (AC-SEC-PLT-11): `test_token_length_and_source`; This is the test-pack card of the sto
  - Files: `backend/tests/security/test_credential_storage.py` - New; `backend/tests/security/test_token_randomness.py` - New
  - Pseudo-code: `backend/tests/security/test_credential_storage.py`; `backend/tests/security/test_token_randomness.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-013-S01, TC-SEC01-013-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 45: (migration) (P0)  [ST-SEC01-013-BE-08]
  - Story / criterion: US-SEC01-013 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an upgrade, downgrade, upgrade check on an empty database that carries US-SEC01-013; the story's cases are closed in ST-SEC01-013-BE-07.
  - Files: `backend/migrations/versions/0002_idempotency_records.py` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-010-BE-02 (IdempotencyKeyModel) - story 010; ST-SEC01-002-BE-09 (Alembic set-up) - story 002
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 46: PasswordPolicy, CommonPasswordPolicy (P0)  [ST-SEC01-014-BE-04]
  - Story / criterion: US-SEC01-014 / AC-SEC01-014-02, AC-SEC01-014-03
  - Tests first: TC-SEC01-014-S02, TC-SEC01-014-S03; Unit test beside the class: `backend/libs/accounts/policies/test_password_policy.py` (supporting, no TC id; carries US-SEC01-014 and the criterion).; `TC-SEC01-014-S02` (AC-SEC-PLT-37) in `backend/tests/security/test_lockout.py`, 
  - Files: `backend/libs/accounts/policies/password_policy.py` - New; `backend/libs/accounts/policies/common_password_policy.py` - New; `backend/libs/accounts/policies/test_password_policy.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/policies/password_policy.py`; `backend/libs/accounts/policies/test_password_policy.py`
  - Security: A07 AC-SEC-PLT-37; A07 AC-SEC-PLT-41
  - Depends on: ST-SEC01-014-BE-06 (PasswordHistoryRepository)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-37` passes, and `@owasp A07 AC-SEC-PLT-37` is in the class block of the pseudo-code; the security test `S03` of `AC-SEC-PLT-41` passes, and `@owasp A07 AC-SEC-PLT-41` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 47: InvitationLinkService, InvitationLinkModel, InvitationLinkRepository (P0)  [ST-SEC01-014-BE-07]
  - Story / criterion: US-SEC01-014 / AC-SEC01-014-02
  - Tests first: TC-SEC01-014-S02; Unit test beside the class: `backend/libs/accounts/services/test_invitation_link_service.py` (supporting, no TC id; carries US-SEC01-014 and the criterion).; `TC-SEC01-014-S02` (AC-SEC-PLT-37) in `backend/tests/security/test_locko
  - Files: `backend/libs/accounts/services/invitation_link_service.py` - New (class owned by EPIC-LGN-01, DR-04); `backend/libs/accounts/models/invitation_link_model.py` - New (class owned by EPIC-LGN-01, DR-04); `backend/libs/accounts/repositories/invitation_link/contract.py` - New (class owned by EPIC-LGN-01, DR-04); `backend/libs/accounts/repositories/invitation_link/database.py` - New (class owned by EPIC-LGN-01, DR-04); `backend/libs/accounts/repositories/invitation_link/__init__.py` - New (class owned by EPIC-LGN-01, DR-04); `backend/libs/accounts/services/test_invitation_link_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/models/invitation_link_model.py`; `backend/libs/accounts/services/invitation_link_service.py`; `backend/libs/accounts/services/test_invitation_link_service.py`
  - Security: A07 AC-SEC-PLT-37
  - Depends on: ST-SEC01-013-BE-01 (SecureTokenService) - story 013; ST-SEC01-014-BE-01 (ClockService)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-37` passes, and `@owasp A07 AC-SEC-PLT-37` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 48: (migration) (P0)  [ST-SEC01-014-BE-12]
  - Story / criterion: US-SEC01-014 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an upgrade, downgrade, upgrade check on an empty database that carries US-SEC01-014; the story's cases are closed in ST-SEC01-014-BE-10.
  - Files: `backend/migrations/versions/0001_accounts_tables.py` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-016-BE-02 (MfaFactorModel) - story 016; ST-SEC01-014-BE-02 (AdminUserModel); ST-SEC01-015-BE-02 (AdminSessionModel) - story 015; ST-SEC01-014-BE-06 (PasswordHistoryModel); ST-SEC01-002-BE-09 (Alembic set-up) - story 002
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 49: SessionCookieService (P0)  [ST-SEC01-015-BE-04]
  - Story / criterion: US-SEC01-015 / AC-SEC01-015-02
  - Tests first: TC-SEC01-015-S02; Unit test beside the class: `backend/libs/accounts/services/test_session_cookie_service.py` (supporting, no TC id; carries US-SEC01-015 and the criterion).; `TC-SEC01-015-S02` (AC-SEC-PLT-40) in `backend/tests/security/test_sessio
  - Files: `backend/libs/accounts/services/session_cookie_service.py` - New; `backend/libs/accounts/services/test_session_cookie_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/services/session_cookie_service.py`; `backend/libs/accounts/services/test_session_cookie_service.py`
  - Security: A07 AC-SEC-PLT-40
  - Depends on: ST-SEC01-020-BE-01 (SecuritySettings) - story 020
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-40` passes, and `@owasp A07 AC-SEC-PLT-40` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 50: TestSessions, TestCookies (P0)  [ST-SEC01-015-BE-06]
  - Story / criterion: US-SEC01-015 / AC-SEC01-015-01, AC-SEC01-015-02
  - Tests first: TC-SEC01-015-S01, TC-SEC01-015-S02; This card holds the tests; write them first.; `TC-SEC01-015-S01` (AC-SEC-PLT-38): `test_idle_and_old_token_refused`, `test_refresh_rotates_and_signout_ends_session`, `test_new_session_value_at_sign_in`; `TC-SEC01-015-S02` (AC-SEC-
  - Files: `backend/tests/security/test_sessions.py` - New; `backend/tests/security/test_cookies.py` - New
  - Pseudo-code: `backend/tests/security/test_cookies.py`; `backend/tests/security/test_sessions.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-015-S01, TC-SEC01-015-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 51: MfaService (P0)  [ST-SEC01-016-BE-04]
  - Story / criterion: US-SEC01-016 / AC-SEC01-016-02
  - Tests first: TC-SEC01-016-S02; Unit test beside the class: `backend/libs/accounts/services/test_mfa_service.py` (supporting, no TC id; carries US-SEC01-016 and the criterion).; `TC-SEC01-016-S02` (AC-SEC-PLT-42) in `backend/tests/security/test_sign_in_messages.
  - Files: `backend/libs/accounts/services/mfa_service.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/services/test_mfa_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/services/mfa_service.py`; `backend/libs/accounts/services/test_mfa_service.py`
  - Security: A07 AC-SEC-PLT-42
  - Depends on: ST-SEC01-016-BE-01 (SecretCipherService); ST-SEC01-016-BE-02 (MfaFactorRepository)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-42` passes, and `@owasp A07 AC-SEC-PLT-42` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 52: TestSignInMessages, TestMfa (P0)  [ST-SEC01-016-BE-07]
  - Story / criterion: US-SEC01-016 / AC-SEC01-016-01, AC-SEC01-016-02
  - Tests first: TC-SEC01-016-S01, TC-SEC01-016-S02; This card holds the tests; write them first.; `TC-SEC01-016-S01` (AC-SEC-PLT-39): `test_rate_limit_on_sign_in_and_reset`; `TC-SEC01-016-S02` (AC-SEC-PLT-42): `test_second_proof_for_named_roles_every_time`; This is the test-pack ca
  - Files: `backend/tests/security/test_sign_in_messages.py` - New; `backend/tests/security/test_mfa.py` - New
  - Pseudo-code: `backend/tests/security/test_mfa.py`; `backend/tests/security/test_sign_in_messages.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-016-S01, TC-SEC01-016-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 53: SessionStorageSpec (P0)  [ST-SEC01-016-FE-02]
  - Story / criterion: US-SEC01-016 / supporting card (no criterion of its own; serves the story)
  - Tests first: This card holds the tests; write them first.
  - Files: `frontend/tests/e2e/session-storage.spec.ts` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 54: ListQueryModel (P0)  [ST-SEC01-005-BE-02]
  - Story / criterion: US-SEC01-005 / AC-SEC01-005-02
  - Tests first: TC-SEC01-005-S02; Unit test beside the class: `backend/libs/common/models/test_list_query_model.py` (supporting, no TC id; carries US-SEC01-005 and the criterion).; `TC-SEC01-005-S02` (AC-SEC-PLT-16) in `backend/tests/security/test_input_validation
  - Files: `backend/libs/common/models/list_query_model.py` - New; `backend/libs/common/models/test_list_query_model.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/models/list_query_model.py`; `backend/libs/common/models/test_list_query_model.py`
  - Security: A03 AC-SEC-PLT-16
  - Depends on: ST-SEC01-011-BE-01 (RequestLimitService) - story 011
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-16` passes, and `@owasp A03 AC-SEC-PLT-16` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 55: ImagePayloadSchema (P0)  [ST-SEC01-008-BE-01]
  - Story / criterion: US-SEC01-008 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-008; the story's cases are closed in ST-SEC01-008-BE-04.
  - Files: `backend/apps/recognition_api/schemas/common/image_payload_schema.py` - New
  - Pseudo-code: `backend/apps/recognition_api/schemas/common/image_payload_schema.py`
  - Depends on: ST-SEC01-005-BE-01 (StrictRequestModel) - story 005
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 56: (door) (P0)  [ST-SEC01-008-BE-05]
  - Story / criterion: US-SEC01-008 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an import check that every name in `__all__` resolves that carries US-SEC01-008; the story's cases are closed in ST-SEC01-008-BE-04.
  - Files: `backend/libs/ml_runtime/__init__.py` - Extend (exists in skeleton)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-008-BE-02 (ImageCheckService); ST-SEC01-008-BE-03 (PayloadTooLargeException); ST-SEC01-024-BE-04 (ModelIntegrityService) - story 024
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 57: IdempotencyDependency (P0)  [ST-SEC01-010-BE-04]
  - Story / criterion: US-SEC01-010 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/recognition_api/dependencies/test_idempotency_dependency.py` (supporting, no TC id; carries US-SEC01-010 and the criterion).
  - Files: `backend/apps/recognition_api/dependencies/idempotency_dependency.py` - New; `backend/apps/recognition_api/dependencies/test_idempotency_dependency.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/recognition_api/dependencies/idempotency_dependency.py`; `backend/apps/recognition_api/dependencies/test_idempotency_dependency.py`
  - Depends on: ST-SEC01-010-BE-01 (IdempotencyService)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 58: (door) (P0)  [ST-SEC01-011-BE-08]
  - Story / criterion: US-SEC01-011 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an import check that every name in `__all__` resolves that carries US-SEC01-011; the story's cases are closed in ST-SEC01-011-BE-07.
  - Files: `backend/libs/cache/__init__.py` - Extend (exists in skeleton)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-011-BE-04 (RateLimitService); ST-SEC01-011-BE-05 (KeyCacheService); ST-SEC01-016-BE-05 (ChallengeCacheService) - story 016
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 59: PasswordService (P0)  [ST-SEC01-014-BE-08]
  - Story / criterion: US-SEC01-014 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/accounts/services/test_password_service.py` (supporting, no TC id; carries US-SEC01-014 and the criterion).
  - Files: `backend/libs/accounts/services/password_service.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/services/test_password_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/services/password_service.py`; `backend/libs/accounts/services/test_password_service.py`
  - Depends on: ST-SEC01-014-BE-07 (InvitationLinkService)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 60: TestLockout, TestPasswordPolicy, TestResetLinks (P0)  [ST-SEC01-014-BE-10]
  - Story / criterion: US-SEC01-014 / AC-SEC01-014-01, AC-SEC01-014-02, AC-SEC01-014-03
  - Tests first: TC-SEC01-014-S01, TC-SEC01-014-S02, TC-SEC01-014-S03; This card holds the tests; write them first.; `TC-SEC01-014-S01` (AC-SEC-PLT-36): `test_fifth_wrong_attempt_locks_until_admin_unlocks`; `TC-SEC01-014-S02` (AC-SEC-PLT-37): `test_link_once_7_days_resend_cancels`; `TC-SEC01-014-S03`
  - Files: `backend/tests/security/test_lockout.py` - New; `backend/tests/security/test_password_policy.py` - New; `backend/tests/security/test_reset_links.py` - New
  - Pseudo-code: `backend/tests/security/test_lockout.py`; `backend/tests/security/test_password_policy.py`; `backend/tests/security/test_reset_links.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028; ST-SEC01-014-BE-04 (PasswordPolicy)
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-014-S01, TC-SEC01-014-S02, TC-SEC01-014-S03; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 61: ApiClient (P0)  [ST-SEC01-015-FE-01]
  - Story / criterion: US-SEC01-015 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a Vitest unit test beside the file that carries US-SEC01-015; the story's cases are closed in ST-SEC01-015-BE-06.
  - Files: `frontend/src/lib/api-client.ts` - New; `frontend/src/lib/api-error.ts` - New
  - Pseudo-code: `frontend/src/lib/api-client.ts`; `frontend/src/lib/api-error.ts`
  - Depends on: ST-SEC01-021-BE-03 (OriginAllowListMiddleware) - story 021
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 62: PageQuerySchema (P0)  [ST-SEC01-005-BE-06]
  - Story / criterion: US-SEC01-005 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-005; the story's cases are closed in ST-SEC01-005-BE-07.
  - Files: `backend/apps/admin_api/schemas/common/page_query_schema.py` - New
  - Pseudo-code: `backend/apps/admin_api/schemas/common/page_query_schema.py`
  - Depends on: ST-SEC01-005-BE-02 (ListQueryModel)
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 63: (door) (P0)  [ST-SEC01-005-BE-08]
  - Story / criterion: US-SEC01-005 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an import check that every name in `__all__` resolves that carries US-SEC01-005; the story's cases are closed in ST-SEC01-005-BE-07.
  - Files: `backend/libs/common/__init__.py` - Extend (exists in skeleton)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-002-BE-01 (TenantScope) - story 002; ST-SEC01-001-BE-01 (Principal) - story 001; ST-SEC01-003-BE-01 (RoleCode) - story 003; ST-SEC01-005-BE-01 (StrictRequestModel); ST-SEC01-005-BE-02 (ListQueryModel); ST-SEC01-005-BE-03 (IdentifierPolicy); ST-SEC01-005-BE-04 (ValidationErrorService); ST-SEC01-005-BE-05 (InvalidRequestException); ST-SEC01-006-BE-02 (LineBreakSanitizerService) - story 006; ST-SEC01-006-BE-03 (MailHeaderService) - story 006; ST-SEC01-008-BE-03 (PayloadTooLargeException) - story 008; ST-SEC01-009-BE-01 (StatusTransitionPolicy) - story 009; ST-SEC01-009-BE-04 (ConflictException) - story 009; ST-SEC01-011-BE-01 (RequestLimitService) - story 011; ST-SEC01-013-BE-01 (SecureTokenService) - story 013; ST-SEC01-016-BE-01 (SecretCipherService) - story 016; ST-SEC01-014-BE-01 (ClockService) - story 014; ST-SEC01-017-BE-01 (SensitiveFieldPolicy) - story 017; ST-SEC01-020-BE-02 (TransportGuardService) - story 020; ST-SEC01-021-BE-01 (SecurityHeaderService) - story 021; ST-SEC01-026-BE-02 (BaseApiException) - story 026; ST-SEC01-026-BE-03 (ErrorBodyModel) - story 026; ST-SEC01-027-BE-01 (OutsideCallService) - story 027; ST-SEC01-027-BE-02 (CircuitBreakerService) - story 027; ST-SEC01-027-BE-03 (OutsideSystemPort) - story 027
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 64: SafeQueryService (P0)  [ST-SEC01-006-BE-01]
  - Story / criterion: US-SEC01-006 / AC-SEC01-006-01
  - Tests first: TC-SEC01-006-S01; Unit test beside the class: `backend/libs/database/services/test_safe_query_service.py` (supporting, no TC id; carries US-SEC01-006 and the criterion).; `TC-SEC01-006-S01` (AC-SEC-PLT-13) in `backend/tests/security/test_injection.
  - Files: `backend/libs/database/services/safe_query_service.py` - New; `backend/libs/database/services/test_safe_query_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/database/services/safe_query_service.py`; `backend/libs/database/services/test_safe_query_service.py`
  - Security: A03 AC-SEC-PLT-13
  - Depends on: ST-SEC01-005-BE-02 (ListQueryModel) - story 005
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-13` passes, and `@owasp A03 AC-SEC-PLT-13` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 65: ConfirmWithReason (P0)  [ST-SEC01-010-FE-01]
  - Story / criterion: US-SEC01-010 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `frontend/src/components/console/ConfirmWithReason/ConfirmWithReason.test.tsx` (supporting, no TC id; carries US-SEC01-010 and the criterion).
  - Files: `frontend/src/components/console/ConfirmWithReason/ConfirmWithReason.tsx` - New; `frontend/src/components/console/ConfirmWithReason/index.ts` - New; `frontend/src/components/console/ConfirmWithReason/ConfirmWithReason.test.tsx` - New (unit test beside the class); `frontend/stories/console/ConfirmWithReason.stories.tsx` - New
  - Pseudo-code: `frontend/src/components/console/ConfirmWithReason/ConfirmWithReason.tsx`; `frontend/stories/console/ConfirmWithReason.stories.tsx`
  - Depends on: ST-SEC01-015-FE-01 (ApiClient) - story 015
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 66: KeyService (P0)  [ST-SEC01-013-BE-03]
  - Story / criterion: US-SEC01-013 / AC-SEC01-013-01
  - Tests first: TC-SEC01-013-S01; Unit test beside the class: `backend/libs/api_keys/services/test_key_service.py` (supporting, no TC id; carries US-SEC01-013 and the criterion).; `TC-SEC01-013-S01` (AC-SEC-PLT-07) in `backend/tests/security/test_credential_storag
  - Files: `backend/libs/api_keys/services/key_service.py` - New (class owned by EPIC-TEN-05, DR-05); `backend/libs/api_keys/services/test_key_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/api_keys/services/key_service.py`; `backend/libs/api_keys/services/test_key_service.py`
  - Security: A02 AC-SEC-PLT-07
  - Depends on: ST-SEC01-009-BE-03 (KeyStatusPolicy) - story 009; ST-SEC01-011-BE-05 (KeyCacheService) - story 011; ST-SEC01-013-BE-01 (SecureTokenService); ST-SEC01-013-BE-02 (ApiKeyRepository); ST-SEC01-018-BE-03 (AuditService) - story 018
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-07` passes, and `@owasp A02 AC-SEC-PLT-07` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 67: (door) (P0)  [ST-SEC01-010-BE-07]
  - Story / criterion: US-SEC01-010 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an import check that every name in `__all__` resolves that carries US-SEC01-010; the story's cases are closed in ST-SEC01-010-BE-06.
  - Files: `backend/libs/database/__init__.py` - Extend (exists in skeleton)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-002-BE-05 (TenantScopedQueryService) - story 002; ST-SEC01-002-BE-06 (TenantContextService) - story 002; ST-SEC01-006-BE-01 (SafeQueryService) - story 006; ST-SEC01-010-BE-01 (IdempotencyService); ST-SEC01-010-BE-02 (IdempotencyKeyModel); ST-SEC01-010-BE-03 (UnitOfWorkService)
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 68: (doors) (P0)  [ST-SEC01-013-BE-05]
  - Story / criterion: US-SEC01-013 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an import check that every name in `__all__` resolves that carries US-SEC01-013; the story's cases are closed in ST-SEC01-013-BE-07.
  - Files: `backend/libs/api_keys/__init__.py` - Extend (exists in skeleton); `backend/libs/tenants/__init__.py` - Extend (exists in skeleton)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-009-BE-03 (KeyStatusPolicy) - story 009; ST-SEC01-013-BE-02 (ApiKeyModel); ST-SEC01-013-BE-03 (KeyService); ST-SEC01-013-BE-04 (KeyVerificationService)
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 69: AccountLockPolicy (P0)  [ST-SEC01-014-BE-03]
  - Story / criterion: US-SEC01-014 / AC-SEC01-014-01
  - Tests first: TC-SEC01-014-S01; Unit test beside the class: `backend/libs/accounts/policies/test_account_lock_policy.py` (supporting, no TC id; carries US-SEC01-014 and the criterion).; `TC-SEC01-014-S01` (AC-SEC-PLT-36) in `backend/tests/security/test_lockout.p
  - Files: `backend/libs/accounts/policies/account_lock_policy.py` - New; `backend/libs/accounts/policies/test_account_lock_policy.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/policies/account_lock_policy.py`; `backend/libs/accounts/policies/test_account_lock_policy.py`
  - Security: A07 AC-SEC-PLT-36
  - Depends on: ST-SEC01-004-BE-01 (UserService) - story 004; ST-SEC01-014-BE-02 (UserRepository); ST-SEC01-014-BE-09 (UnlockAccountCommand)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-36` passes, and `@owasp A07 AC-SEC-PLT-36` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 70: SignInService (P0)  [ST-SEC01-016-BE-06]
  - Story / criterion: US-SEC01-016 / AC-SEC01-016-01
  - Tests first: TC-SEC01-016-S01; Unit test beside the class: `backend/libs/accounts/services/test_sign_in_service.py` (supporting, no TC id; carries US-SEC01-016 and the criterion).; `TC-SEC01-016-S01` (AC-SEC-PLT-39) in `backend/tests/security/test_sign_in_messa
  - Files: `backend/libs/accounts/services/sign_in_service.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/services/test_sign_in_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/services/sign_in_service.py`; `backend/libs/accounts/services/test_sign_in_service.py`
  - Security: A07 AC-SEC-PLT-39
  - Depends on: ST-SEC01-011-BE-04 (RateLimitService) - story 011; ST-SEC01-013-BE-06 (PasswordHashService) - story 013; ST-SEC01-014-BE-03 (AccountLockPolicy) - story 014; ST-SEC01-015-BE-03 (SessionService) - story 015; ST-SEC01-016-BE-03 (MfaRequirementPolicy); ST-SEC01-016-BE-04 (MfaService); ST-SEC01-016-BE-05 (ChallengeCacheService); ST-SEC01-018-BE-03 (AuditService) - story 018; ST-SEC01-019-BE-01 (MetricsService) - story 019
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-39` passes, and `@owasp A07 AC-SEC-PLT-39` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 71: (door) (P0)  [ST-SEC01-014-BE-11]
  - Story / criterion: US-SEC01-014 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an import check that every name in `__all__` resolves that carries US-SEC01-014; the story's cases are closed in ST-SEC01-014-BE-10.
  - Files: `backend/libs/accounts/__init__.py` - Extend (exists in skeleton)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-004-BE-01 (UserService) - story 004; ST-SEC01-013-BE-06 (PasswordHashService) - story 013; ST-SEC01-014-BE-02 (AdminUserModel); ST-SEC01-014-BE-03 (AccountLockPolicy); ST-SEC01-014-BE-04 (PasswordPolicy); ST-SEC01-014-BE-06 (PasswordHistoryModel); ST-SEC01-014-BE-07 (InvitationLinkService); ST-SEC01-014-BE-08 (PasswordService); ST-SEC01-015-BE-01 (SessionTimePolicy) - story 015; ST-SEC01-015-BE-02 (AdminSessionModel) - story 015; ST-SEC01-015-BE-03 (SessionService) - story 015; ST-SEC01-015-BE-04 (SessionCookieService) - story 015; ST-SEC01-016-BE-02 (MfaFactorModel) - story 016; ST-SEC01-016-BE-03 (MfaRequirementPolicy) - story 016; ST-SEC01-016-BE-04 (MfaService) - story 016; ST-SEC01-016-BE-06 (SignInService) - story 016
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [ ] Task 72: Regression and close of the sprint. Re-run every test of S01 and S02, save to `sprints/S02/test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: all S01 cases still pass, none newly skipped; all S-series cases of the 12 stories pass; the OWASP control check (`check_owasp.py --require`) passes for all classes of EPIC-SEC-01 (the 20 classes listed as "not yet in this sprint" are now present).

- [ ] Task 73: Defect trend and security defect report for R1 (rule 5 of `analyse-defect-trends`) (P1)  [none]
  - Do: update `defects/DEFECT-REGISTER.csv` with every finding of S02, then run `defect_trend.py` and `security_report.py --upto R1`, render, and add the first lines to the gate table of `RELEASE.md`.
  - Acceptance: reports written; every S3 or higher defect has a prevention action at least Planned.

- [ ] Task 74: Release gate of R1: regression of ALL earlier releases (none) and of S01 and S02, save to `releases/R1/test-results/regression/<date>_release/`, write the result and the go / no-go into `RELEASE.md` (P0)  [none]
  - Acceptance: open S1 and S2 defects: none; S-series cases pass; go / no-go written. A failure blocks the client UAT week until fixed or accepted in writing by the owner.
