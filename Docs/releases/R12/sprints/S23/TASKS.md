# Tasks R12 / S23 - EPIC-SEC-01 security baseline: stories 012, 013, 014, 015

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built** (7 December 2026).

- [x] Task 1: Baseline: run every test of S01 to S22 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Result (7 Dec 2026): baseline 1483 passed, 3 xfailed (Vitest 88, Playwright 2), the closing run of S22; `test-results/regression/2026-12-07_baseline/`.
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: (door) (P0)  [ST-SEC01-012-BE-03]
  - Result (7 Dec 2026): `libs/queues/__init__.py` is the door (JobQueuePort, JobNamesService, JobRejectedError), `@status` skeleton -> built; supporting test `libs/queues/test_queues_door.py` (2 tests): every name resolves and the list is exactly those three.
  - Story / criterion: US-SEC01-012 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an import check that every name in `__all__` resolves that carries US-SEC01-012; the story's cases are closed in ST-SEC01-012-BE-02.
  - Files: `backend/libs/queues/__init__.py` - Extend (exists in skeleton)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-012-BE-01 (JobQueuePort)
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: TestCredentialStorage, TestTokenRandomness (P0)  [ST-SEC01-013-BE-07]
  - Result (7 Dec 2026): TC-SEC01-013-S01 and S02 pass. `test_credential_storage.py` (5 tests): password and history rows hold Argon2id hashes with their own salt, API key and session values and link tokens are SHA-256 hashes, no table has a plain credential column, hash columns are hash-sized, the stored hash is not a usable key. `test_token_randomness.py` (8 tests): tokens and one-time numbers come from `secrets` (checked by watching the calls), 2000 tokens never repeat, 43+ characters, short sizes refused, tokens still work with the ordinary random module broken, the static rule refuses `random` in security code (3 forms), a scan of the real libraries finds none. The create path of an API key (KeyService) is S26. Helper `tests/security/helpers/memory_session_repository.py` added.
  - Story / criterion: US-SEC01-013 / AC-SEC01-013-01, AC-SEC01-013-02
  - Tests first: TC-SEC01-013-S01, TC-SEC01-013-S02; This card holds the tests; write them first.; `TC-SEC01-013-S01` (AC-SEC-PLT-07): `test_stored_password_and_key_are_hashes`; `TC-SEC01-013-S02` (AC-SEC-PLT-11): `test_token_length_and_source`; This is the test-pack card of the sto
  - Files: `backend/tests/security/test_credential_storage.py` - New; `backend/tests/security/test_token_randomness.py` - New
  - Pseudo-code: `backend/tests/security/test_credential_storage.py`; `backend/tests/security/test_token_randomness.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-013-S01, TC-SEC01-013-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: (migration) (P0)  [ST-SEC01-013-BE-08]
  - Result (7 Dec 2026): migration `0002_api_keys_and_idempotency.py` (file name kept) built: `api_keys` and `idempotency_keys` with their unique rules, checks and indexes, parent `0001`. 7 tests, written first: upgrade, downgrade, upgrade; each table equals its model; the database refuses an unknown key status, a repeated key id and a repeated key for the same tenant. Defect found in `0004` (DEF-SEC-006), not fixed here.
  - Story / criterion: US-SEC01-013 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an upgrade, downgrade, upgrade check on an empty database that carries US-SEC01-013; the story's cases are closed in ST-SEC01-013-BE-07.
  - Files: `backend/migrations/versions/0002_idempotency_records.py` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-010-BE-02 (IdempotencyKeyModel) - story 010; ST-SEC01-002-BE-09 (Alembic set-up) - story 002
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: PasswordPolicy, CommonPasswordPolicy (P0)  [ST-SEC01-014-BE-04]
  - Result (7 Dec 2026): `PasswordPolicy` and `CommonPasswordPolicy` built; 21 tests, written first. TC-SEC01-014-S02 (12 characters, not the user name, not one of the last 5, the sixth oldest allowed) and S03 (common list, any letter case, refusal states the rule) pass. The refusal never holds the password or a hash. The security-suite files `tests/security/test_lockout.py` and `test_password_policy.py` are the test-pack card of story 014 (a later sprint, S26); the unit tests carry the TC ids now.
  - Story / criterion: US-SEC01-014 / AC-SEC01-014-02, AC-SEC01-014-03
  - Tests first: TC-SEC01-014-S02, TC-SEC01-014-S03; Unit test beside the class: `backend/libs/accounts/policies/test_password_policy.py` (supporting, no TC id; carries US-SEC01-014 and the criterion).; `TC-SEC01-014-S02` (AC-SEC-PLT-37) in `backend/tests/security/test_lockout.py`, 
  - Files: `backend/libs/accounts/policies/password_policy.py` - New; `backend/libs/accounts/policies/common_password_policy.py` - New; `backend/libs/accounts/policies/test_password_policy.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/policies/password_policy.py`; `backend/libs/accounts/policies/test_password_policy.py`
  - Security: A07 AC-SEC-PLT-37; A07 AC-SEC-PLT-41
  - Depends on: ST-SEC01-014-BE-06 (PasswordHistoryRepository)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-37` passes, and `@owasp A07 AC-SEC-PLT-37` is in the class block of the pseudo-code; the security test `S03` of `AC-SEC-PLT-41` passes, and `@owasp A07 AC-SEC-PLT-41` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: InvitationLinkService, InvitationLinkModel, InvitationLinkRepository (P0)  [ST-SEC01-014-BE-07]
  - Result (7 Dec 2026): `InvitationLinkModel` (table `invitation_links`), `InvitationLinkRepository` (contract, database, door) and `InvitationLinkService` built; 27 tests, written first. TC-SEC01-014-S02 passes: a link works once, 7 days (not after), a resend cancels the earlier one, only the hash is kept, every refusal is the same, two uses at the same moment give one winner.
  - Story / criterion: US-SEC01-014 / AC-SEC01-014-02
  - Tests first: TC-SEC01-014-S02; Unit test beside the class: `backend/libs/accounts/services/test_invitation_link_service.py` (supporting, no TC id; carries US-SEC01-014 and the criterion).; `TC-SEC01-014-S02` (AC-SEC-PLT-37) in `backend/tests/security/test_locko
  - Files: `backend/libs/accounts/services/invitation_link_service.py` - New (class owned by EPIC-LGN-01, DR-04); `backend/libs/accounts/models/invitation_link_model.py` - New (class owned by EPIC-LGN-01, DR-04); `backend/libs/accounts/repositories/invitation_link/contract.py` - New (class owned by EPIC-LGN-01, DR-04); `backend/libs/accounts/repositories/invitation_link/database.py` - New (class owned by EPIC-LGN-01, DR-04); `backend/libs/accounts/repositories/invitation_link/__init__.py` - New (class owned by EPIC-LGN-01, DR-04); `backend/libs/accounts/services/test_invitation_link_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/models/invitation_link_model.py`; `backend/libs/accounts/services/invitation_link_service.py`; `backend/libs/accounts/services/test_invitation_link_service.py`
  - Security: A07 AC-SEC-PLT-37
  - Depends on: ST-SEC01-013-BE-01 (SecureTokenService) - story 013; ST-SEC01-014-BE-01 (ClockService)
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-37` passes, and `@owasp A07 AC-SEC-PLT-37` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: (migration) (P0)  [ST-SEC01-014-BE-12]
  - Result (7 Dec 2026): migration `0001_accounts_tables.py` built: `admin_users`, `admin_sessions`, `mfa_factors`, `password_history`, `invitation_links`; parent `0000`. 12 tests, written first: upgrade, downgrade, upgrade; each table equals its model (links to `tenants` and `admin_users` included); one name per user, one second factor per user, link purposes and repeated token hashes refused by the database. Still to run on PostgreSQL 16 (DEF-SEC-001/002).
  - Story / criterion: US-SEC01-014 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): an upgrade, downgrade, upgrade check on an empty database that carries US-SEC01-014; the story's cases are closed in ST-SEC01-014-BE-10.
  - Files: `backend/migrations/versions/0001_accounts_tables.py` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: ST-SEC01-016-BE-02 (MfaFactorModel) - story 016; ST-SEC01-014-BE-02 (AdminUserModel); ST-SEC01-015-BE-02 (AdminSessionModel) - story 015; ST-SEC01-014-BE-06 (PasswordHistoryModel); ST-SEC01-002-BE-09 (Alembic set-up) - story 002
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: SessionCookieService (P0)  [ST-SEC01-015-BE-04]
  - Result (7 Dec 2026): `SessionCookieService` built; 12 tests, written first. TC-SEC01-015-S02: both cookies HttpOnly, Secure, SameSite=Strict, `__Secure-` names, no Domain, access path `/admin/v1` 900 s, refresh path `/admin/v1/auth/refresh` 28800 s; a changed copy changes nothing; an unknown kind is refused; no environment setting can turn a flag off. `SessionCookiePresenter` (S19) works with it unchanged.
  - Story / criterion: US-SEC01-015 / AC-SEC01-015-02
  - Tests first: TC-SEC01-015-S02; Unit test beside the class: `backend/libs/accounts/services/test_session_cookie_service.py` (supporting, no TC id; carries US-SEC01-015 and the criterion).; `TC-SEC01-015-S02` (AC-SEC-PLT-40) in `backend/tests/security/test_sessio
  - Files: `backend/libs/accounts/services/session_cookie_service.py` - New; `backend/libs/accounts/services/test_session_cookie_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/services/session_cookie_service.py`; `backend/libs/accounts/services/test_session_cookie_service.py`
  - Security: A07 AC-SEC-PLT-40
  - Depends on: ST-SEC01-020-BE-01 (SecuritySettings) - story 020
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-40` passes, and `@owasp A07 AC-SEC-PLT-40` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 9: TestSessions, TestCookies (P0)  [ST-SEC01-015-BE-06]
  - Result (7 Dec 2026): `test_sessions.py` (13 tests + 1 named skip) and `test_cookies.py` (6 tests) pass. TC-SEC01-015-S01: idle 15 minutes, access value older than 15 minutes, no valid refresh after 8 hours, refresh values replaced, a replayed refresh value ends the session, sign-out ends it on the server. TC-SEC01-015-S02: cookie flags in the real Set-Cookie lines, values not in the body, sign-out cookies, no route sets a cookie by hand. Skipped by name: the full sign-in flow (SignInService, S26).
  - Story / criterion: US-SEC01-015 / AC-SEC01-015-01, AC-SEC01-015-02
  - Tests first: TC-SEC01-015-S01, TC-SEC01-015-S02; This card holds the tests; write them first.; `TC-SEC01-015-S01` (AC-SEC-PLT-38): `test_idle_and_old_token_refused`, `test_refresh_rotates_and_signout_ends_session`, `test_new_session_value_at_sign_in`; `TC-SEC01-015-S02` (AC-SEC-
  - Files: `backend/tests/security/test_sessions.py` - New; `backend/tests/security/test_cookies.py` - New
  - Pseudo-code: `backend/tests/security/test_cookies.py`; `backend/tests/security/test_sessions.py`
  - Depends on: ST-SEC01-028-IN-01 (SecurityTestKit) - story 028
  - Acceptance: every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-015-S01, TC-SEC01-015-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 10: Regression and close of the sprint: re-run every test of S01 to S23, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Result (7 Dec 2026): closing 1596 passed, 1 skipped (owned by S26), 3 xfailed, 0 failed; Vitest 88; Playwright 2; 113 more tests than the baseline, none lost; `test-results/regression/2026-12-07_closing/`, `test-results/summary.md`.
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
