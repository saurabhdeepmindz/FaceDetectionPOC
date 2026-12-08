# Sub-tasks US-SEC01-014 Session and credentials: lock-out, password rules and password list - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-014 Session and credentials: lock-out, password rules and password list (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 12 (014-BE-12, 014-BE-01, 014-BE-02, 014-BE-03, 014-BE-04, 014-BE-05, 014-BE-06, 014-BE-07, 014-BE-08, 014-BE-09, 014-BE-10, 014-BE-11) |
| Cards changed by the register | 5 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a Tenant Admin I want an account locked after 5 wrong sign-ins until an administrator unlocks it, passwords of at least 12 characters not repeating the last 5 and not on a common list, and links that work once and expire after 7 days.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-014-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-014-01 | AC-SEC-PLT-36 (security) | Given 5 wrong sign-ins in a row, when another is tried, then the account is locked until an administrator unlocks it (T-D2). | TC-SEC01-014-S01 | `TC-SEC01-014-S01`: `backend/tests/security/test_lockout.py`, `backend/tests/security/test_password_policy.py`, `backend/tests/security/test_reset_links.py` (ST-SEC01-014-BE-10): `test_fifth_wrong_attempt_locks_until_admin_unlocks` | ST-SEC01-014-BE-03, ST-SEC01-014-BE-10 |
| AC-SEC01-014-02 | AC-SEC-PLT-37 (security) | Given a new password that is shorter than 12 characters or repeats one of the last 5, when it is set, then it is refused; a reset or invitation link works once, expires after 7 days (T-D8), and a resend cancels the earlier link. | TC-SEC01-014-S02 | `TC-SEC01-014-S02`: `backend/tests/security/test_lockout.py`, `backend/tests/security/test_password_policy.py`, `backend/tests/security/test_reset_links.py` (ST-SEC01-014-BE-10): `test_link_once_7_days_resend_cancels` | ST-SEC01-014-BE-04, ST-SEC01-014-BE-07, ST-SEC01-014-BE-10 |
| AC-SEC01-014-03 | AC-SEC-PLT-41 (security) | {blue}Given a new password that is on the list of common or breached passwords, when it is set, then it is refused with the standard error and the rule is stated to the user (list source to be confirmed).{/blue} | TC-SEC01-014-S03 | `TC-SEC01-014-S03`: `backend/tests/security/test_lockout.py`, `backend/tests/security/test_password_policy.py`, `backend/tests/security/test_reset_links.py` (ST-SEC01-014-BE-10): `test_short_repeat_and_common_refused` | ST-SEC01-014-BE-04, ST-SEC01-014-BE-10 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-016-BE-02 | US-SEC01-016 - MfaFactorModel, MfaFactorRepository | ST-SEC01-014-BE-11, ST-SEC01-014-BE-12 |
| ST-SEC01-015-BE-02 | US-SEC01-015 - AdminSessionModel, SessionRepository | ST-SEC01-014-BE-11, ST-SEC01-014-BE-12 |
| ST-SEC01-002-BE-09 | US-SEC01-002 -  | ST-SEC01-014-BE-12 |
| ST-SEC01-004-BE-01 | US-SEC01-004 - UserService | ST-SEC01-014-BE-03, ST-SEC01-014-BE-11 |
| ST-SEC01-013-BE-01 | US-SEC01-013 - SecureTokenService | ST-SEC01-014-BE-07 |
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-014-BE-10 |
| ST-SEC01-013-BE-06 | US-SEC01-013 - PasswordHashService | ST-SEC01-014-BE-11 |
| ST-SEC01-015-BE-01 | US-SEC01-015 - SessionTimePolicy | ST-SEC01-014-BE-11 |
| ST-SEC01-015-BE-03 | US-SEC01-015 - SessionService | ST-SEC01-014-BE-11 |
| ST-SEC01-015-BE-04 | US-SEC01-015 - SessionCookieService | ST-SEC01-014-BE-11 |
| ST-SEC01-016-BE-03 | US-SEC01-016 - MfaRequirementPolicy | ST-SEC01-014-BE-11 |
| ST-SEC01-016-BE-04 | US-SEC01-016 - MfaService | ST-SEC01-014-BE-11 |
| ST-SEC01-016-BE-06 | US-SEC01-016 - SignInService | ST-SEC01-014-BE-11 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-014-BE-10: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-014-BE-10 | TC-SEC01-014-S01, TC-SEC01-014-S02, TC-SEC01-014-S03 (all cases of the story, as placeholders) | `backend/tests/security/test_lockout.py` |
| 2 | ST-SEC01-014-BE-01 | unit file `test_clock_service.py` | ClockService |
| 3 | ST-SEC01-014-BE-02 | supporting test only | AdminUserModel, UserRepository |
| 4 | ST-SEC01-014-BE-05 | supporting test only | (data file) |
| 5 | ST-SEC01-014-BE-06 | supporting test only | PasswordHistoryModel, PasswordHistoryRepository |
| 6 | ST-SEC01-014-BE-12 | supporting test only | (migration) |
| 7 | ST-SEC01-014-BE-04 | TC-SEC01-014-S02, TC-SEC01-014-S03; unit file `test_password_policy.py` | PasswordPolicy, CommonPasswordPolicy |
| 8 | ST-SEC01-014-BE-07 | TC-SEC01-014-S02; unit file `test_invitation_link_service.py` | InvitationLinkService, InvitationLinkModel, InvitationLinkRepository |
| 9 | ST-SEC01-014-BE-08 | unit file `test_password_service.py` | PasswordService |
| 10 | ST-SEC01-014-BE-09 | unit file `test_unlock_account_command.py` | UnlockAccountCommand |
| 11 | ST-SEC01-014-BE-03 | TC-SEC01-014-S01; unit file `test_account_lock_policy.py` | AccountLockPolicy |
| 12 | ST-SEC01-014-BE-11 | supporting test only | (door) |

## 5. The sub-tasks

### ST-SEC01-014-BE-12 - (migration)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/migrations/versions/0001_accounts_tables.py` - New |
| Classes and methods | (migration): `upgrade()` `admin_users`, `admin_sessions`, `mfa_factors`, `password_history`, `invitation_links`; `downgrade()` |
| What to do | 1. Create `backend/migrations/versions/0001_accounts_tables.py`. Write `upgrade()` as described in the row above and a matching `downgrade()`. Run upgrade, downgrade, upgrade on an empty PostgreSQL; call `RlsHelper.enable_for_table` for each tenant table where the LLD says so.<br>2. **Register DR-11:** File `0001_accounts_tables.py` holds `admin_users` (with `status`, DR-12), `admin_sessions`, `mfa_factors`, `password_history`. No `invitation_links` (DR-04: `auth_links` is migration 0005 of EPIC-LGN-01). |
| Depends on | ST-SEC01-016-BE-02 (MfaFactorModel) - story 016<br>ST-SEC01-014-BE-02 (AdminUserModel)<br>ST-SEC01-015-BE-02 (AdminSessionModel) - story 015<br>ST-SEC01-014-BE-06 (PasswordHistoryModel)<br>ST-SEC01-002-BE-09 (Alembic set-up) - story 002 |
| Test first | No test case of its own. Supporting test (no TC id): {blue}an upgrade, downgrade, upgrade check on an empty database{/blue} that carries US-SEC01-014; the story's cases are closed in ST-SEC01-014-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-014-BE-01 - ClockService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/services/clock_service.py` - New<br>`backend/libs/common/services/test_clock_service.py` - New (unit test beside the class) |
| Classes and methods | **ClockService**: `now_utc()`, `add_days(moment, n)`, `FakeClock` for clock tests |
| What to do | 1. Write the unit test file `backend/libs/common/services/test_clock_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/common/services/clock_service.py`.<br>3. Build what the LLD names: ClockService: `now_utc()`, `add_days(moment, n)`, `FakeClock` for clock tests.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/common/services/test_clock_service.py` (supporting, no TC id; carries US-SEC01-014 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue} |


### ST-SEC01-014-BE-02 - AdminUserModel, UserRepository

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/models/admin_user_model.py` - New (class owned by EPIC-LGN-01, DR-05)<br>`backend/libs/accounts/repositories/user/contract.py` - New (class owned by EPIC-LGN-01, DR-05)<br>`backend/libs/accounts/repositories/user/database.py` - New (class owned by EPIC-LGN-01, DR-05)<br>`backend/libs/accounts/repositories/user/__init__.py` - New (class owned by EPIC-LGN-01, DR-05) |
| Classes and methods | **AdminUserModel**, **UserRepository**: table `admin_users` (+ `failed_count`, `locked_at`, `role_code`); `get_by_username`, `get`, `save_failure`, `reset_failures`, `set_role` |
| What to do | 1. Create `backend/libs/accounts/models/admin_user_model.py`; Create `backend/libs/accounts/repositories/user/contract.py`; Create `backend/libs/accounts/repositories/user/database.py`; Create `backend/libs/accounts/repositories/user/__init__.py`.<br>2. Build what the LLD names: AdminUserModel, UserRepository: table `admin_users` (+ `failed_count`, `locked_at`, `role_code`); `get_by_username`, `get`, `save_failure`, `reset_failures`, `set_role`.<br>3. **Register DR-05:** Per DR-05 the flow class and its repository are owned by EPIC-LGN-01. This card builds the security rule methods and the tests named here in the file EPIC-LGN-01 creates; it does not build a second class (DR-01).<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-SEC01-014; the story's cases are closed in ST-SEC01-014-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-014-BE-03 - AccountLockPolicy

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/policies/account_lock_policy.py` - New<br>`backend/libs/accounts/policies/test_account_lock_policy.py` - New (unit test beside the class) |
| Classes and methods | **AccountLockPolicy**: `is_locked(user)`, `register_failure(user)` (5th wrong attempt locks), `unlock(user)` |
| What to do | 1. Write the unit test file `backend/libs/accounts/policies/test_account_lock_policy.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/accounts/policies/account_lock_policy.py`.<br>3. Build what the LLD names: AccountLockPolicy: `is_locked(user)`, `register_failure(user)` (5th wrong attempt locks), `unlock(user)`.<br>4. Steps of `AccountLockPolicy.register_failure` (LLD 6.3): 1. Add one to `failed_count`; **at 5 set `locked_at`**; a correct sign-in resets the count 2. **Locked until `unlock`** by an administrator (`UserService.unlock_account`) or the host command<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-004-BE-01 (UserService) - story 004<br>ST-SEC01-014-BE-02 (UserRepository)<br>ST-SEC01-014-BE-09 (UnlockAccountCommand) |
| Test first | Unit test beside the class: `backend/libs/accounts/policies/test_account_lock_policy.py` (supporting, no TC id; carries US-SEC01-014 and the criterion).<br>`TC-SEC01-014-S01` (AC-SEC-PLT-36) in `backend/tests/security/test_lockout.py`, `backend/tests/security/test_password_policy.py`, `backend/tests/security/test_reset_links.py` (card ST-SEC01-014-BE-10) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table (`AccountLockPolicy.register_failure`) |
| OWASP | A07 · AC-SEC-PLT-36 · Lock after 5 wrong sign-ins until an administrator unlocks (AccountLockPolicy.register_failure) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-36` passes, and `@owasp A07 AC-SEC-PLT-36` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue} |


### ST-SEC01-014-BE-04 - PasswordPolicy, CommonPasswordPolicy

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/policies/password_policy.py` - New<br>`backend/libs/accounts/policies/common_password_policy.py` - New<br>`backend/libs/accounts/policies/test_password_policy.py` - New (unit test beside the class) |
| Classes and methods | **PasswordPolicy**, **CommonPasswordPolicy**: `check(new_password, history_hashes, username)` (12 characters, last 5); `is_common(password)` over the bundled list |
| What to do | 1. Write the unit test file `backend/libs/accounts/policies/test_password_policy.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/accounts/policies/password_policy.py`; Create `backend/libs/accounts/policies/common_password_policy.py`.<br>3. Build what the LLD names: PasswordPolicy, CommonPasswordPolicy: `check(new_password, history_hashes, username)` (12 characters, last 5); `is_common(password)` over the bundled list.<br>4. Steps of `PasswordPolicy.check` (LLD 6.3): 1. **control:** At least 12 characters; not equal to the user name; not one of the last 5 hashes 2. **control:** Not on the common list; the refusal states the rule<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-014-BE-06 (PasswordHistoryRepository) |
| Test first | Unit test beside the class: `backend/libs/accounts/policies/test_password_policy.py` (supporting, no TC id; carries US-SEC01-014 and the criterion).<br>`TC-SEC01-014-S02` (AC-SEC-PLT-37) in `backend/tests/security/test_lockout.py`, `backend/tests/security/test_password_policy.py`, `backend/tests/security/test_reset_links.py` (card ST-SEC01-014-BE-10)<br>`TC-SEC01-014-S03` (AC-SEC-PLT-41) in `backend/tests/security/test_lockout.py`, `backend/tests/security/test_password_policy.py`, `backend/tests/security/test_reset_links.py` (card ST-SEC01-014-BE-10) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table (`PasswordPolicy.check`) |
| OWASP | A07 · AC-SEC-PLT-37 · Password of 12 characters, not one of the last 5 (PasswordPolicy.check)<br>{blue}A07 · AC-SEC-PLT-41 · Common and breached passwords refused (CommonPasswordPolicy.is_common){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-37` passes, and `@owasp A07 AC-SEC-PLT-37` is in the class block of the pseudo-code; the security test `S03` of `AC-SEC-PLT-41` passes, and `@owasp A07 AC-SEC-PLT-41` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-014-BE-05 - (data file)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/config/common_passwords.txt` - New |
| Classes and methods | (data file): one password per line, loaded once at start-up; source to be confirmed (B-15) |
| What to do | 1. Create `backend/config/common_passwords.txt`.<br>2. Build what the LLD names: (data file): one password per line, loaded once at start-up; source to be confirmed (B-15). |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-SEC01-014; the story's cases are closed in ST-SEC01-014-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-014-BE-06 - PasswordHistoryModel, PasswordHistoryRepository

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/models/password_history_model.py` - New (class owned by EPIC-LGN-01, DR-05)<br>`backend/libs/accounts/repositories/password_history/contract.py` - New (class owned by EPIC-LGN-01, DR-05)<br>`backend/libs/accounts/repositories/password_history/database.py` - New (class owned by EPIC-LGN-01, DR-05)<br>`backend/libs/accounts/repositories/password_history/__init__.py` - New (class owned by EPIC-LGN-01, DR-05) |
| Classes and methods | **PasswordHistoryModel**, **PasswordHistoryRepository**: table `password_history`; `last_hashes(user_id, 5)`, `add(user_id, hash)` |
| What to do | 1. Create `backend/libs/accounts/models/password_history_model.py`; Create `backend/libs/accounts/repositories/password_history/contract.py`; Create `backend/libs/accounts/repositories/password_history/database.py`; Create `backend/libs/accounts/repositories/password_history/__init__.py`.<br>2. Build what the LLD names: PasswordHistoryModel, PasswordHistoryRepository: table `password_history`; `last_hashes(user_id, 5)`, `add(user_id, hash)`.<br>3. **Register DR-05:** Per DR-05 the flow class and its repository are owned by EPIC-LGN-01. This card builds the security rule methods and the tests named here in the file EPIC-LGN-01 creates; it does not build a second class (DR-01).<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-SEC01-014; the story's cases are closed in ST-SEC01-014-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-014-BE-07 - InvitationLinkService, InvitationLinkModel, InvitationLinkRepository

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/invitation_link_service.py` - New (class owned by EPIC-LGN-01, DR-04)<br>`backend/libs/accounts/models/invitation_link_model.py` - New (class owned by EPIC-LGN-01, DR-04)<br>`backend/libs/accounts/repositories/invitation_link/contract.py` - New (class owned by EPIC-LGN-01, DR-04)<br>`backend/libs/accounts/repositories/invitation_link/database.py` - New (class owned by EPIC-LGN-01, DR-04)<br>`backend/libs/accounts/repositories/invitation_link/__init__.py` - New (class owned by EPIC-LGN-01, DR-04)<br>`backend/libs/accounts/services/test_invitation_link_service.py` - New (unit test beside the class) |
| Classes and methods | **InvitationLinkService**, **InvitationLinkModel**, **InvitationLinkRepository**: `issue(user_id, purpose)` (7 days, hashed, cancels the earlier link), `consume(raw_token)` (one use); table `invitation_links` |
| What to do | 1. Write the unit test file `backend/libs/accounts/services/test_invitation_link_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/accounts/services/invitation_link_service.py`; Create `backend/libs/accounts/models/invitation_link_model.py`; Create `backend/libs/accounts/repositories/invitation_link/contract.py`; Create `backend/libs/accounts/repositories/invitation_link/database.py`; Create `backend/libs/accounts/repositories/invitation_link/__init__.py`.<br>3. Build what the LLD names: InvitationLinkService, InvitationLinkModel, InvitationLinkRepository: `issue(user_id, purpose)` (7 days, hashed, cancels the earlier link), `consume(raw_token)` (one use); table `invitation_links`.<br>4. Steps of `InvitationLinkService.issue` (LLD 6.3): 1. **control:** Cancel the earlier open link of the user, then store the hash of a new token with an expiry 7 days ahead<br>5. Steps of `InvitationLinkService.consume` (LLD 6.3): 1. **control:** Find by hash; refuse when used, cancelled or expired; mark used in the same step<br>6. **Register DR-04:** One link table `auth_links` and one `MailSenderPort` are owned by EPIC-LGN-01 (migration 0005). This card keeps only the rules (7 days, one use, a resend cancels the earlier link) and their tests, against the LGN-01 class. The `invitation_links` table is not built here.<br>7. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-013-BE-01 (SecureTokenService) - story 013<br>ST-SEC01-014-BE-01 (ClockService) |
| Test first | Unit test beside the class: `backend/libs/accounts/services/test_invitation_link_service.py` (supporting, no TC id; carries US-SEC01-014 and the criterion).<br>`TC-SEC01-014-S02` (AC-SEC-PLT-37) in `backend/tests/security/test_lockout.py`, `backend/tests/security/test_password_policy.py`, `backend/tests/security/test_reset_links.py` (card ST-SEC01-014-BE-10) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table (`InvitationLinkService.consume`, `InvitationLinkService.issue`) |
| OWASP | A07 · AC-SEC-PLT-37 · Reset and invitation link works once, 7 days, resend cancels the earlier (InvitationLinkService.consume) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-37` passes, and `@owasp A07 AC-SEC-PLT-37` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Rollback test: {blue}a case that makes the second write fail and shows the first is undone{/blue} (supporting; runs in `TestRollback` where the story has one)<br>Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue} |


### ST-SEC01-014-BE-08 - PasswordService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/password_service.py` - New (class owned by EPIC-LGN-01, DR-05)<br>`backend/libs/accounts/services/test_password_service.py` - New (unit test beside the class) |
| Classes and methods | **PasswordService**: `set_password(user, new_password, link)`, `request_reset(username)` (same answer always), `change_password(user, old, new)` |
| What to do | 1. Write the unit test file `backend/libs/accounts/services/test_password_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/accounts/services/password_service.py`.<br>3. Build what the LLD names: PasswordService: `set_password(user, new_password, link)`, `request_reset(username)` (same answer always), `change_password(user, old, new)`.<br>4. Steps of `PasswordService.request_reset` (LLD 6.3): 1. **Answer is always the same, whether the account exists or not**; a link is issued only when it exists<br>5. **Register DR-05:** Per DR-05 the flow class and its repository are owned by EPIC-LGN-01. This card builds the security rule methods and the tests named here in the file EPIC-LGN-01 creates; it does not build a second class (DR-01).<br>6. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-014-BE-07 (InvitationLinkService) |
| Test first | Unit test beside the class: `backend/libs/accounts/services/test_password_service.py` (supporting, no TC id; carries US-SEC01-014 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table (`PasswordService.request_reset`) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: {blue}a case that makes the second write fail and shows the first is undone{/blue} (supporting; runs in `TestRollback` where the story has one) |


### ST-SEC01-014-BE-09 - UnlockAccountCommand

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/control_panel/commands/unlock_account_command.py` - New<br>`backend/apps/control_panel/commands/test_unlock_account_command.py` - New (unit test beside the class) |
| Classes and methods | **UnlockAccountCommand**: `run(username)` host-side unlock of the only Super Admin (B-11), writes the audit entry |
| What to do | 1. Write the unit test file `backend/apps/control_panel/commands/test_unlock_account_command.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/apps/control_panel/commands/unlock_account_command.py`.<br>3. Build what the LLD names: UnlockAccountCommand: `run(username)` host-side unlock of the only Super Admin (B-11), writes the audit entry.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/apps/control_panel/commands/test_unlock_account_command.py` (supporting, no TC id; carries US-SEC01-014 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: {blue}a case that makes the second write fail and shows the first is undone{/blue} (supporting; runs in `TestRollback` where the story has one) |


### ST-SEC01-014-BE-10 - TestLockout, TestPasswordPolicy, TestResetLinks

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_lockout.py` - New<br>`backend/tests/security/test_password_policy.py` - New<br>`backend/tests/security/test_reset_links.py` - New |
| Classes and methods | **TestLockout**, **TestPasswordPolicy**, **TestResetLinks**: `test_fifth_wrong_attempt_locks_until_admin_unlocks`; `test_short_repeat_and_common_refused`; `test_link_once_7_days_resend_cancels` (fake clock) |
| What to do | 1. Create `backend/tests/security/test_lockout.py`, `backend/tests/security/test_password_policy.py`, `backend/tests/security/test_reset_links.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028<br>ST-SEC01-014-BE-04 (PasswordPolicy) |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-014-S01` (AC-SEC-PLT-36): `test_fifth_wrong_attempt_locks_until_admin_unlocks`<br>`TC-SEC01-014-S02` (AC-SEC-PLT-37): `test_link_once_7_days_resend_cancels`<br>`TC-SEC01-014-S03` (AC-SEC-PLT-41): `test_short_repeat_and_common_refused`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-014-S01, TC-SEC01-014-S02, TC-SEC01-014-S03; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-014-BE-11 - (door)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/__init__.py` - Extend (exists in skeleton) |
| Classes and methods | (door): `__all__` |
| What to do | 1. Open `backend/libs/accounts/__init__.py`. Replace the empty `__all__` with the public names of the library: `UserService`, `PasswordHashService`, `AdminUserModel`, `UserRepository`, `AccountLockPolicy`, `PasswordPolicy`, `CommonPasswordPolicy`, `PasswordHistoryModel`, `PasswordHistoryRepository`, `InvitationLinkService`, `InvitationLinkModel`, `InvitationLinkRepository`, `PasswordService`, `SessionTimePolicy`, `AdminSessionModel`, `SessionRepository`, `SessionService`, `SessionCookieService`, `MfaFactorModel`, `MfaFactorRepository`, `MfaRequirementPolicy`, `MfaService`, `SignInService`. |
| Depends on | ST-SEC01-004-BE-01 (UserService) - story 004<br>ST-SEC01-013-BE-06 (PasswordHashService) - story 013<br>ST-SEC01-014-BE-02 (AdminUserModel)<br>ST-SEC01-014-BE-03 (AccountLockPolicy)<br>ST-SEC01-014-BE-04 (PasswordPolicy)<br>ST-SEC01-014-BE-06 (PasswordHistoryModel)<br>ST-SEC01-014-BE-07 (InvitationLinkService)<br>ST-SEC01-014-BE-08 (PasswordService)<br>ST-SEC01-015-BE-01 (SessionTimePolicy) - story 015<br>ST-SEC01-015-BE-02 (AdminSessionModel) - story 015<br>ST-SEC01-015-BE-03 (SessionService) - story 015<br>ST-SEC01-015-BE-04 (SessionCookieService) - story 015<br>ST-SEC01-016-BE-02 (MfaFactorModel) - story 016<br>ST-SEC01-016-BE-03 (MfaRequirementPolicy) - story 016<br>ST-SEC01-016-BE-04 (MfaService) - story 016<br>ST-SEC01-016-BE-06 (SignInService) - story 016 |
| Test first | No test case of its own. Supporting test (no TC id): {blue}an import check that every name in `__all__` resolves{/blue} that carries US-SEC01-014; the story's cases are closed in ST-SEC01-014-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-014-BE-12 | - | - | `backend/migrations/versions/0001_accounts_tables.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-014-BE-01 | - | - | `backend/libs/common/services/clock_service.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-014-BE-02 | - | - | `backend/libs/accounts/models/admin_user_model.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-014-BE-03 | AC-SEC01-014-01 | TC-SEC01-014-S01 | `backend/libs/accounts/policies/account_lock_policy.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-014-BE-04 | AC-SEC01-014-02, AC-SEC01-014-03 | TC-SEC01-014-S02, TC-SEC01-014-S03 | `backend/libs/accounts/policies/password_policy.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-014-BE-05 | - | - | `backend/config/common_passwords.txt` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-014-BE-06 | - | - | `backend/libs/accounts/models/password_history_model.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-014-BE-07 | AC-SEC01-014-02 | TC-SEC01-014-S02 | `backend/libs/accounts/services/invitation_link_service.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-014-BE-08 | - | - | `backend/libs/accounts/services/password_service.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-014-BE-09 | - | - | `backend/apps/control_panel/commands/unlock_account_command.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-014-BE-10 | AC-SEC01-014-01, AC-SEC01-014-02, AC-SEC01-014-03 | TC-SEC01-014-S01, TC-SEC01-014-S02, TC-SEC01-014-S03 | `backend/tests/security/test_lockout.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-014-BE-11 | - | - | `backend/libs/accounts/__init__.py` | EPIC-SEC-01 LLD 6.3 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 adds it to each card). Until then use the LLD steps table named in the card.
- Write the test first. The test-pack card holds the cases; each other card starts by turning its own cases from placeholder to real.
- Reuse, do not rebuild: where a card says `Reuse <class> (EPIC-...)`, call the class and test only the behaviour (DR-01).
- Update the LLD with the code. Status values in the class block: `pseudo`, `elaborated`, `built`. A control class is not `built` before its security test passes and `@owasp <code> <criterion>` is in its block.
- No secret, key, token, image or template in a log line, a reply or a test report.
- Class under 250 lines, method under 30 lines. Where the decision register and the LLD differ, the register applies.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | ST-SEC01-014-BE-12: register DR-11 applied. LLD says: 0001 also creates `invitation_links`. | {blue}Written as the register says: File `0001_accounts_tables.py` holds `admin_users` (with `status`, DR-12), `admin_sessions`, `mfa_factors`, `password_history`. No `invitation_links` (DR-04: `auth_links` is migration 0005 of EPIC-LGN-01).{/blue} | Register DR-11 (decided) |
| 2 | ST-SEC01-014-BE-02: register DR-05 applied. LLD says: AdminUserModel and UserRepository is built by EPIC-SEC-01. | {blue}Written as the register says: Per DR-05 the flow class and its repository are owned by EPIC-LGN-01. This card builds the security rule methods and the tests named here in the file EPIC-LGN-01 creates; it does not build a second class (DR-01).{/blue} | Register DR-05 (decided) |
| 3 | ST-SEC01-014-BE-06: register DR-05 applied. LLD says: PasswordHistoryModel and PasswordHistoryRepository is built by EPIC-SEC-01. | {blue}Written as the register says: Per DR-05 the flow class and its repository are owned by EPIC-LGN-01. This card builds the security rule methods and the tests named here in the file EPIC-LGN-01 creates; it does not build a second class (DR-01).{/blue} | Register DR-05 (decided) |
| 4 | ST-SEC01-014-BE-07: register DR-04 applied. LLD says: InvitationLinkService, InvitationLinkModel and table `invitation_links` are built here. | {blue}Written as the register says: One link table `auth_links` and one `MailSenderPort` are owned by EPIC-LGN-01 (migration 0005). This card keeps only the rules (7 days, one use, a resend cancels the earlier link) and their tests, against the LGN-01 class. The `invitation_links` table is not built here.{/blue} | Register DR-04 (decided) |
| 5 | ST-SEC01-014-BE-08: register DR-05 applied. LLD says: PasswordService is built by EPIC-SEC-01. | {blue}Written as the register says: Per DR-05 the flow class and its repository are owned by EPIC-LGN-01. This card builds the security rule methods and the tests named here in the file EPIC-LGN-01 creates; it does not build a second class (DR-01).{/blue} | Register DR-05 (decided) |
| 6 | TBD-SEC01-B11: unlock of sole Super Admin (Appendix B B-11) | {blue}Use the Suggested stand-in of the LLD (section 8); change by setting only{/blue} | Open |
| 7 | LLD point 4: Source of the common-password list (B-15, AC-SEC-PLT-41) | {blue}A bundled list of the 10,000 most common passwords in `config/common_passwords.txt`; no outside breach-check call in Phase 1 (it would be an A10 call){/blue} | Open |
| 8 | LLD point 8: Who unlocks a locked sole Super Admin (B-11) | {blue}The host runs `UnlockAccountCommand`; the audit entry is written{/blue} | Open |
| 9 | LLD point 13: Owner of `admin_users`, `admin_sessions`, `mfa_factors`, `tenants` (minimal) | {blue}This epic creates the security tables and a minimal `tenants`; EPIC-PLT-01, PLT-04, TEN-09 and LGN-01 add columns by their own migrations{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
