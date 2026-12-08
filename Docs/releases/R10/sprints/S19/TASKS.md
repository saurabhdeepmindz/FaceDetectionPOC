# Tasks R10 / S19 - EPIC-SEC-01 security baseline: stories 013, 014, 015

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Built** (Task 5 closed 7 December 2026).

- [x] Task 1: Baseline: run every test of S01 to S18 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Result (6 Dec 2026): baseline 1071 passed, 2 xfailed (Vitest 58 passed), taken from the closing run of S18 because no code changed between the two; `test-results/regression/2026-12-06_baseline/`.
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: ApiKeyModel, ApiKeyRepository (P0)  [ST-SEC01-013-BE-02]
  - Result (6 Dec 2026): `ApiKeyModel` (table `api_keys`: unique key id and key hash, tenant, scopes, status active or revoked, no column for the key itself) and the repository (contract, PostgreSQL version, door): `get_by_key_id`, `insert`, `set_status` (names the tenant; the first revoke time is kept). 6 unit tests, written first. The SQL against PostgreSQL runs when migration 0002 exists (DEF-SEC-001).
  - Story / criterion: US-SEC01-013 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-013; the story's cases are closed in ST-SEC01-013-BE-07.
  - Files: `backend/libs/api_keys/models/api_key_model.py` - New (class owned by EPIC-TEN-05, DR-05); `backend/libs/api_keys/repositories/api_key/contract.py` - New (class owned by EPIC-TEN-05, DR-05); `backend/libs/api_keys/repositories/api_key/database.py` - New (class owned by EPIC-TEN-05, DR-05); `backend/libs/api_keys/repositories/api_key/__init__.py` - New (class owned by EPIC-TEN-05, DR-05)
  - Pseudo-code: `backend/libs/api_keys/models/api_key_model.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: PasswordHashService (P0)  [ST-SEC01-013-BE-06]
  - Result (6 Dec 2026): `PasswordHashService` built: Argon2id with a random salt per hash; `hash`, `verify` (False for a wrong password, an unknown account, a damaged hash or an oversize text, after the same work), `needs_rehash`. The three parameters are settings (`password_hash_time_cost` 3, `password_hash_memory_kib` 65536, `password_hash_parallelism` 4; above the OWASP minimum), added to `.env.example`. 16 unit tests, written first; `@owasp A02 AC-SEC-PLT-07` in the class block.
  - Story / criterion: US-SEC01-013 / AC-SEC01-013-01
  - Tests first: TC-SEC01-013-S01; Unit test beside the class: `backend/libs/accounts/services/test_password_hash_service.py` (supporting, no TC id; carries US-SEC01-013 and the criterion).; `TC-SEC01-013-S01` (AC-SEC-PLT-07) in `backend/tests/security/test_credent
  - Files: `backend/libs/accounts/services/password_hash_service.py` - New; `backend/libs/accounts/services/test_password_hash_service.py` - New (unit test beside the class)
  - Pseudo-code: `backend/libs/accounts/services/password_hash_service.py`; `backend/libs/accounts/services/test_password_hash_service.py`
  - Security: A02 AC-SEC-PLT-07
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-07` passes, and `@owasp A02 AC-SEC-PLT-07` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: SecretShownOnce (P0)  [ST-SEC01-013-FE-01]
  - Result (6 Dec 2026): `SecretShownOnce` built (dialog; the value is shown once; copy button with a result message; the value is dropped from state on close and when the component goes away; nothing is written to storage, a cookie or the address; the label is shown as text) with its gallery file `stories/console/SecretShownOnce.stories.tsx`. 8 unit tests, written first. `vitest.setup.ts` was added so each test starts with an empty page.
  - Story / criterion: US-SEC01-013 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `frontend/src/components/console/SecretShownOnce/SecretShownOnce.test.tsx` (supporting, no TC id; carries US-SEC01-013 and the criterion).
  - Files: `frontend/src/components/console/SecretShownOnce/SecretShownOnce.tsx` - New; `frontend/src/components/console/SecretShownOnce/index.ts` - New; `frontend/src/components/console/SecretShownOnce/SecretShownOnce.test.tsx` - New (unit test beside the class); `frontend/stories/console/SecretShownOnce.stories.tsx` - New
  - Pseudo-code: `frontend/src/components/console/SecretShownOnce/SecretShownOnce.tsx`; `frontend/stories/console/SecretShownOnce.stories.tsx`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: (data file) (P0)  [ST-SEC01-014-BE-05]
  - Result (7 Dec 2026): DONE. Owner approved the source on 7 Dec 2026 (B-15): the SecLists top-10,000 list (MIT licence) merged with the 433 starter entries gives 10,150 lower-case entries in `config/common_passwords.txt`; a fourth format test checks at least 10,000.
  - Story / criterion: US-SEC01-014 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-014; the story's cases are closed in ST-SEC01-014-BE-10.
  - Files: `backend/config/common_passwords.txt` - New
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: PasswordHistoryModel, PasswordHistoryRepository (P0)  [ST-SEC01-014-BE-06]
  - Result (6 Dec 2026): `PasswordHistoryModel` and repository built (table `password_history`, hashes only; `last_hashes(user_id, 5)` newest first; `add` stores a hash and drops all but the newest 5 of that user). 5 unit tests, written first.
  - Story / criterion: US-SEC01-014 / supporting card (no criterion of its own; serves the story)
  - Tests first: No test case of its own. Supporting test (no TC id): a pytest unit test beside the class that carries US-SEC01-014; the story's cases are closed in ST-SEC01-014-BE-10.
  - Files: `backend/libs/accounts/models/password_history_model.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/repositories/password_history/contract.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/repositories/password_history/database.py` - New (class owned by EPIC-LGN-01, DR-05); `backend/libs/accounts/repositories/password_history/__init__.py` - New (class owned by EPIC-LGN-01, DR-05)
  - Pseudo-code: `backend/libs/accounts/models/password_history_model.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: UnlockAccountCommand (P0)  [ST-SEC01-014-BE-09]
  - Result (6 Dec 2026): `UnlockAccountCommand.run(username)` built for the host: only a platform account with the Platform Super Administrator role is unlocked (returns `unlocked`, `not_found` or `not_super_admin`); the unlock runs in a unit of work and the audit entry (actor host) is written after it; a failure goes up and is never audited as a success. 8 unit tests, written first.
  - Story / criterion: US-SEC01-014 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/control_panel/commands/test_unlock_account_command.py` (supporting, no TC id; carries US-SEC01-014 and the criterion).
  - Files: `backend/apps/control_panel/commands/unlock_account_command.py` - New; `backend/apps/control_panel/commands/test_unlock_account_command.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/control_panel/commands/test_unlock_account_command.py`; `backend/apps/control_panel/commands/unlock_account_command.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: SessionCookiePresenter (P0)  [ST-SEC01-015-BE-05]
  - Result (6 Dec 2026): `SessionCookiePresenter` built: `attach(response, session)` sets the access and refresh cookies with the attributes of `SessionCookieService.attributes(kind)` (name, path, max age, HttpOnly, Secure, SameSite), never in the body; a half session sets nothing; `clear` expires both with the same path and flags. 9 unit tests, written first. The service (ST-SEC01-015-BE-04) is a later card; the presenter takes it as an argument (change item 24).
  - Story / criterion: US-SEC01-015 / supporting card (no criterion of its own; serves the story)
  - Tests first: Unit test beside the class: `backend/apps/admin_api/presenters/test_session_cookie_presenter.py` (supporting, no TC id; carries US-SEC01-015 and the criterion).
  - Files: `backend/apps/admin_api/presenters/session_cookie_presenter.py` - New; `backend/apps/admin_api/presenters/test_session_cookie_presenter.py` - New (unit test beside the class)
  - Pseudo-code: `backend/apps/admin_api/presenters/session_cookie_presenter.py`; `backend/apps/admin_api/presenters/test_session_cookie_presenter.py`
  - Depends on: none inside this epic; skeleton files only
  - Acceptance: the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S19, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Result (6 Dec 2026): closing 1118 passed, 2 xfailed, 0 failed (Vitest 66 passed); 47 new back-end and 8 new front-end tests, none lost; `test-results/regression/2026-12-06_closing/`, `summary.md`.
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
