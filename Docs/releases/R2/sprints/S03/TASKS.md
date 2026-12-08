# Tasks R2 / S03 - EPIC-SEC-01 security baseline: stories 009, 011, 013, 014, 015

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built** (built in the combined run of 6 December 2026, see the note below).

- [x] Task 1: Baseline: run every test of S01 to S02 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Result (6 Dec 2026): not run on its own. The 14 sprints S01 to S14 were built in one combined run on 6 December 2026 (waves W1 to W3 and the lead); the baseline is the empty one in `releases/R1/test-results/2026-12-06_combined-build/regression/`.

- [x] Task 2: ConflictException (card ST-SEC01-009-BE-04, story US-SEC01-009 and 010), supporting test only (P0)  [ST-SEC01-009-BE-04]
  - Why: KeyStatusPolicy (Task 13) imports it; the card was outside the closure computed for this sprint, so it was added by the lead. S02 loses one Small card.
  - Result (6 Dec 2026): built with its test (`libs/common/errors/conflict_exception.py`).

- [x] Task 3: KeyCacheService (P0)  [ST-SEC01-011-BE-05]
  - Result (6 Dec 2026): built, tests passing; packet W1P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P2/`
  - Story / criterion: US-SEC01-011 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/cache/services/test_key_cache_service.py` (supporting, no TC id; carries US-SEC01-011 and the criterion).
  - Files: `backend/libs/cache/services/key_cache_service.py` - New (class owned by EPIC-TEN-05, DR-05); `backend/libs/cache/services/test_key_cache_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/cache/services/key_cache_service.py`; `backend/libs/cache/services/test_key_cache_service.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 4: SecureTokenService (P0)  [ST-SEC01-013-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P2/`
  - Story / criterion: US-SEC01-013 / AC-SEC01-013-02
  - Tests first: TC-SEC01-013-S02; Unit test beside the class: `backend/libs/common/services/test_secure_token_service.py` (supporting, no TC id; carries US-SEC01-013 and the criterion).; `TC-SEC01-013-S02` (AC-SEC-PLT-11) in `backend/tests/security/test_credential
  - Files: `backend/libs/common/services/secure_token_service.py` - New; `backend/libs/common/services/test_secure_token_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/services/secure_token_service.py`; `backend/libs/common/services/test_secure_token_service.py`
  - Security: A02 AC-SEC-PLT-11
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-11` passes, and `@owasp A02 AC-SEC-PLT-11` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 5: ClockService (P0)  [ST-SEC01-014-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P2/`
  - Story / criterion: US-SEC01-014 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/common/services/test_clock_service.py` (supporting, no TC id; carries US-SEC01-014 and the criterion).
  - Files: `backend/libs/common/services/clock_service.py` - New; `backend/libs/common/services/test_clock_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/common/services/clock_service.py`; `backend/libs/common/services/test_clock_service.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 6: AdminUserModel, UserRepository (P0)  [ST-SEC01-014-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W1P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P2/`
  - Story / criterion: US-SEC01-014 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-014; the story's cases are closed in ST-SEC01-014-BE-10.
  - Files: `backend/libs/accounts/models/admin_user_model.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/repositories/user/contract.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/repositories/user/database.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/repositories/user/__init__.py` - New (class owned by EPIC-LGN-01, DR-05)
  - Pseudo-code: `backend/libs/accounts/models/admin_user_model.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 7: SessionTimePolicy (P0)  [ST-SEC01-015-BE-01]
  - Result (6 Dec 2026): built, tests passing; packet W1P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P2/`
  - Story / criterion: US-SEC01-015 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/libs/accounts/policies/test_session_time_policy.py` (supporting, no TC id; carries US-SEC01-015 and the criterion).
  - Files: `backend/libs/accounts/policies/session_time_policy.py` - New; `backend/libs/accounts/policies/test_session_time_policy.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/policies/session_time_policy.py`; `backend/libs/accounts/policies/test_session_time_policy.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 8: AdminSessionModel, SessionRepository (P0)  [ST-SEC01-015-BE-02]
  - Result (6 Dec 2026): built, tests passing; packet W1P2; results `releases/R1/test-results/2026-12-06_combined-build/pytest/2026-12-06_W1P2/`
  - Story / criterion: US-SEC01-015 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-015; the story's cases are closed in ST-SEC01-015-BE-06.
  - Files: `backend/libs/accounts/models/admin_session_model.py` - New; `backend/libs/accounts/repositories/session/contract.py` - New; `backend/libs/accounts/repositories/session/database.py` - New; `backend/libs/accounts/repositories/session/__init__.py` - New
  - Pseudo-code: `backend/libs/accounts/models/admin_session_model.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `releases/R1/test-results/2026-12-06_combined-build/`.

- [x] Task 9: Regression and close of the sprint: re-run the sprint tests with the baseline and write `test-results/summary.md` (P0)  [none]
  - Result (6 Dec 2026): the sprint was not run on its own. Closing run of the combined build: 929 passed, 2 expected xfail (owner actions), 0 failed, 0 skipped; `releases/R1/test-results/2026-12-06_combined-build/regression/2026-12-06_closing/`.
