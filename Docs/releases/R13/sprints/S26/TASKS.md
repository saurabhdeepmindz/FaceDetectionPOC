# Tasks R13 / S26 - EPIC-SEC-01 security baseline: stories 010, 013, 014, 016

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built** (7 December 2026); `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S25 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Result (7 Dec 2026): baseline 1740 passed, 3 skipped (all owned by S26), 3 xfailed; Vitest 120; Playwright 13 passed, 3 failed (standard-error.spec.ts, open since S24); the closing run of S25; `test-results/regression/2026-12-07_baseline/`.
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: KeyService (P0)  [ST-SEC01-013-BE-03]
  - Result (7 Dec 2026): `KeyService` built (`create`, `revoke`); 14 tests written first. TC-SEC01-013-S01: the key is returned once and only its SHA-256 is stored; the audit entry holds no secret; a made key verifies and a revoked one is refused; revoke drops the cache entry at once; a second revoke is a conflict with no audit entry; an unknown key and another tenant's key give the same refusal; bad label or scopes are 400 and nothing is stored. Change list item 62.
  - Story / criterion: US-SEC01-013 / AC-SEC01-013-01
  - Tests first: TC-SEC01-013-S01; Unit test beside the class: `backend/libs/api_keys/services/test_key_service.py` (supporting, no TC id; carries US-SEC01-013 and the criterion).; `TC-SEC01-013-S01` (AC-SEC-PLT-07) in `backend/tests/security/test_credential_storag
  - Files: `backend/libs/api_keys/services/key_service.py` - New (class owned by EPIC-TEN-05, DR-05); `backend/libs/api_keys/services/test_key_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/api_keys/services/key_service.py`; `backend/libs/api_keys/services/test_key_service.py`
  - Security: A02 AC-SEC-PLT-07
  - Depends on: ST-SEC01-009-BE-03 (KeyStatusPolicy) - story 009; ST-SEC01-011-BE-05 (KeyCacheService) - story 011; ST-SEC01-013-BE-01 (SecureTokenService); ST-SEC01-013-BE-02 (ApiKeyRepository); ST-SEC01-018-BE-03 (AuditService) - story 018
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-07` passes, and `@owasp A02 AC-SEC-PLT-07` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: (door) (P0)  [ST-SEC01-010-BE-07]
  - Result (7 Dec 2026): `libs.database` door extended with TenantContextService and UnitOfWorkService (SafeQueryService was added in S25); `test_database_door.py`.
  - Story / criterion: US-SEC01-010 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an import check that every name in `__all__` resolves that carries US-SEC01-010; the story's cases are closed in ST-SEC01-010-BE-06.
  - Files: `backend/libs/database/__init__.py` - Extend (exists in skeleton)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-002-BE-05 (TenantScopedQueryService) - story 002; ST-SEC01-002-BE-06 (TenantContextService) - story 002; ST-SEC01-006-BE-01 (SafeQueryService) - story 006; ST-SEC01-010-BE-01 (IdempotencyService); ST-SEC01-010-BE-02 (IdempotencyKeyModel); ST-SEC01-010-BE-03 (UnitOfWorkService)
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: (doors) (P0)  [ST-SEC01-013-BE-05]
  - Result (7 Dec 2026): `libs.api_keys` door (ApiKeyModel, ApiKeyRepository, ApiKeyDatabaseRepository, KeyService, KeyStatusPolicy, KeyVerificationService) and `libs.tenants` door (TenantStatusPolicy), each with a door test.
  - Story / criterion: US-SEC01-013 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an import check that every name in `__all__` resolves that carries US-SEC01-013; the story's cases are closed in ST-SEC01-013-BE-07.
  - Files: `backend/libs/api_keys/__init__.py` - Extend (exists in skeleton); `backend/libs/tenants/__init__.py` - Extend (exists in skeleton)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-009-BE-03 (KeyStatusPolicy) - story 009; ST-SEC01-013-BE-02 (ApiKeyModel); ST-SEC01-013-BE-03 (KeyService); ST-SEC01-013-BE-04 (KeyVerificationService)
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: AccountLockPolicy (P0)  [ST-SEC01-014-BE-03]
  - Result (7 Dec 2026): `AccountLockPolicy` built (`is_locked`, `register_failure`, `register_success`, `unlock`); 5 unit tests. The named skip in `test_lockout.py` is now a real test: five wrong tries lock, time does not open the account, a good password does not open a locked account, an unlock does. Change list item 63.
  - Story / criterion: US-SEC01-014 / AC-SEC01-014-01
  - Tests first: TC-SEC01-014-S01; Unit test beside the class: `backend/libs/accounts/policies/test_account_lock_policy.py` (supporting, no TC id; carries US-SEC01-014 and the criterion).; `TC-SEC01-014-S01` (AC-SEC-PLT-36) in `backend/tests/security/test_lockout.p
  - Files: `backend/libs/accounts/policies/account_lock_policy.py` - New; `backend/libs/accounts/policies/test_account_lock_policy.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/policies/account_lock_policy.py`; `backend/libs/accounts/policies/test_account_lock_policy.py`
  - Security: A07 AC-SEC-PLT-36
  - Depends on: ST-SEC01-004-BE-01 (UserService) - story 004; ST-SEC01-014-BE-02 (UserRepository); ST-SEC01-014-BE-09 (UnlockAccountCommand)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-36` passes, and `@owasp A07 AC-SEC-PLT-36` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: SignInService (P0)  [ST-SEC01-016-BE-06]
  - Result (7 Dec 2026): `SignInService` built (`sign_in`, `complete_mfa`, `sign_out`); 16 unit tests, and both named skips are now real: TC-SEC01-016-S01 (an unknown name, a wrong password and a locked account give the same refusal; the audit never holds the typed name or password; one password check is always done) and the sign-in flow part of TC-SEC01-015-S02 (a new session value at every sign-in). The limits answer 429 or, with the store down, 503 (fail closed). Change list item 64.
  - Story / criterion: US-SEC01-016 / AC-SEC01-016-01
  - Tests first: TC-SEC01-016-S01; Unit test beside the class: `backend/libs/accounts/services/test_sign_in_service.py` (supporting, no TC id; carries US-SEC01-016 and the criterion).; `TC-SEC01-016-S01` (AC-SEC-PLT-39) in `backend/tests/security/test_sign_in_messa
  - Files: `backend/libs/accounts/services/sign_in_service.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/services/test_sign_in_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/services/sign_in_service.py`; `backend/libs/accounts/services/test_sign_in_service.py`
  - Security: A07 AC-SEC-PLT-39
  - Depends on: ST-SEC01-011-BE-04 (RateLimitService) - story 011; ST-SEC01-013-BE-06 (PasswordHashService) - story 013; ST-SEC01-014-BE-03 (AccountLockPolicy) - story 014; ST-SEC01-015-BE-03 (SessionService) - story 015; ST-SEC01-016-BE-03 (MfaRequirementPolicy); ST-SEC01-016-BE-04 (MfaService); ST-SEC01-016-BE-05 (ChallengeCacheService); ST-SEC01-018-BE-03 (AuditService) - story 018; ST-SEC01-019-BE-01 (MetricsService) - story 019
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-39` passes, and `@owasp A07 AC-SEC-PLT-39` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: (door) (P0)  [ST-SEC01-014-BE-11]
  - Result (7 Dec 2026): `libs.accounts` door extended (policies, models, repositories, services); `test_accounts_door.py`.
  - Story / criterion: US-SEC01-014 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an import check that every name in `__all__` resolves that carries US-SEC01-014; the story's cases are closed in ST-SEC01-014-BE-10.
  - Files: `backend/libs/accounts/__init__.py` - Extend (exists in skeleton)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-004-BE-01 (UserService) - story 004; ST-SEC01-013-BE-06 (PasswordHashService) - story 013; ST-SEC01-014-BE-02 (AdminUserModel); ST-SEC01-014-BE-03 (AccountLockPolicy); ST-SEC01-014-BE-04 (PasswordPolicy); ST-SEC01-014-BE-06 (PasswordHistoryModel); ST-SEC01-014-BE-07 (InvitationLinkService); ST-SEC01-014-BE-08 (PasswordService); ST-SEC01-015-BE-01 (SessionTimePolicy) - story 015; ST-SEC01-015-BE-02 (AdminSessionModel) - story 015; ST-SEC01-015-BE-03 (SessionService) - story 015; ST-SEC01-015-BE-04 (SessionCookieService) - story 015; ST-SEC01-016-BE-02 (MfaFactorModel) - story 016; ST-SEC01-016-BE-03 (MfaRequirementPolicy) - story 016; ST-SEC01-016-BE-04 (MfaService) - story 016; ST-SEC01-016-BE-06 (SignInService) - story 016
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: Regression and close of the sprint: re-run every test of S01 to S26, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Result (7 Dec 2026): closing run 1804 passed, 0 skipped, 3 xfailed, 0 failed (back end); Vitest 120; Playwright 13 passed, 3 failed (same 3 as in S24 and S25, see summary). All three named skips of S25 are now real tests. None lost (+64 back-end tests).
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.

- [x] Task 9: Release gate R13: regression of all earlier releases and of this release, save to `releases/R13/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Result (7 Dec 2026): release gate R13: go (see `releases/R13/RELEASE.md`); regression saved to `releases/R13/test-results/regression/2026-12-07_release/`.
  - Acceptance: no open S1 or S2 defect; S-series cases pass; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.

- [x] Task 10: Defect trend and security defect report for R1 to R13 (rule 5 of `analyse-defect-trends`): update the register, run `defect_trend.py` and `security_report.py`, render, add the first lines to the gate table of `RELEASE.md` (P1)  [none]
  - Result (7 Dec 2026): reports written: `reports/defects/DEFECT-TREND-R13` and `reports/security/SECURITY-DEFECT-REPORT-R13` (md and html); PA-01 moved from Proposed to Planned so every S3 defect has a prevention action of at least Planned.
  - Acceptance: reports written; every S3 or higher defect has a prevention action at least Planned.
