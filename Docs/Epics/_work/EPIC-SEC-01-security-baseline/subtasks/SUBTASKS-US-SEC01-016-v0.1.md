# Sub-tasks US-SEC01-016 Session and credentials: sign-in rate limit with one message, and second factor - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-016 Session and credentials: sign-in rate limit with one message, and second factor (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 9 (016-BE-01, 016-BE-02, 016-BE-03, 016-BE-04, 016-BE-05, 016-BE-06, 016-BE-07, 016-FE-01, 016-FE-02) |
| Cards changed by the register | 4 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a Platform Super Admin I want repeated sign-in or reset requests to be limited with the same answer whether or not the account exists, and a second proof from the authenticator app at every sign-in for the two administrator roles.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-016-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-016-01 | AC-SEC-PLT-39 (security) | Given repeated sign-in or reset requests, when the limit is passed, then they are limited; the answer is the same whether or not the account exists. | TC-SEC01-016-S01 | `TC-SEC01-016-S01`: `backend/tests/security/test_sign_in_messages.py`, `backend/tests/security/test_mfa.py` (ST-SEC01-016-BE-07): `test_rate_limit_on_sign_in_and_reset` | ST-SEC01-016-BE-06, ST-SEC01-016-BE-07 |
| AC-SEC01-016-02 | AC-SEC-PLT-42 (security) | Given a Platform Super Admin or Tenant Admin, when they sign in, then a second proof from the authenticator app is required at every sign-in (L-D4); no text message and no recovery codes in Phase 1. | TC-SEC01-016-S02 | `TC-SEC01-016-S02`: `backend/tests/security/test_sign_in_messages.py`, `backend/tests/security/test_mfa.py` (ST-SEC01-016-BE-07): `test_second_proof_for_named_roles_every_time` | ST-SEC01-016-BE-04, ST-SEC01-016-BE-07 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-011-BE-04 | US-SEC01-011 - RateLimitService, RateLimitedException | ST-SEC01-016-BE-06 |
| ST-SEC01-013-BE-06 | US-SEC01-013 - PasswordHashService | ST-SEC01-016-BE-06 |
| ST-SEC01-014-BE-03 | US-SEC01-014 - AccountLockPolicy | ST-SEC01-016-BE-06 |
| ST-SEC01-015-BE-03 | US-SEC01-015 - SessionService | ST-SEC01-016-BE-06 |
| ST-SEC01-018-BE-03 | US-SEC01-018 - AuditService | ST-SEC01-016-BE-06 |
| ST-SEC01-019-BE-01 | US-SEC01-019 - MetricsService, TracingService | ST-SEC01-016-BE-06 |
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-016-BE-07, ST-SEC01-016-FE-02 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-016-BE-07: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-016-BE-07 | TC-SEC01-016-S01, TC-SEC01-016-S02 (all cases of the story, as placeholders) | `backend/tests/security/test_sign_in_messages.py` |
| 2 | ST-SEC01-016-FE-02 | - | `frontend/tests/e2e/session-storage.spec.ts` (tests only) |
| 3 | ST-SEC01-016-BE-01 | unit file `test_secret_cipher_service.py` | SecretCipherService |
| 4 | ST-SEC01-016-BE-02 | supporting test only | MfaFactorModel, MfaFactorRepository |
| 5 | ST-SEC01-016-BE-03 | unit file `test_mfa_requirement_policy.py` | MfaRequirementPolicy |
| 6 | ST-SEC01-016-BE-04 | TC-SEC01-016-S02; unit file `test_mfa_service.py` | MfaService |
| 7 | ST-SEC01-016-BE-05 | unit file `test_challenge_cache_service.py` | ChallengeCacheService |
| 8 | ST-SEC01-016-BE-06 | TC-SEC01-016-S01; unit file `test_sign_in_service.py` | SignInService |
| 9 | ST-SEC01-016-FE-01 | supporting test only | AuthService |

## 5. The sub-tasks

### ST-SEC01-016-BE-01 - SecretCipherService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/services/secret_cipher_service.py` - New<br>`backend/libs/common/services/test_secret_cipher_service.py` - New (unit test beside the class) |
| Classes and methods | **SecretCipherService**: `encrypt(plain)`, `decrypt(blob)` AES-256-GCM, key from settings (key service) |
| What to do | 1. Write the unit test file `backend/libs/common/services/test_secret_cipher_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/common/services/secret_cipher_service.py`.<br>3. Build what the LLD names: SecretCipherService: `encrypt(plain)`, `decrypt(blob)` AES-256-GCM, key from settings (key service).<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/common/services/test_secret_cipher_service.py` (supporting, no TC id; carries US-SEC01-016 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-016-BE-02 - MfaFactorModel, MfaFactorRepository

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/models/mfa_factor_model.py` - New (class owned by EPIC-LGN-01, DR-05)<br>`backend/libs/accounts/repositories/mfa_factor/contract.py` - New (class owned by EPIC-LGN-01, DR-05)<br>`backend/libs/accounts/repositories/mfa_factor/database.py` - New (class owned by EPIC-LGN-01, DR-05)<br>`backend/libs/accounts/repositories/mfa_factor/__init__.py` - New (class owned by EPIC-LGN-01, DR-05) |
| Classes and methods | **MfaFactorModel**, **MfaFactorRepository**: table `mfa_factors` (secret stored encrypted, `last_used_step`); `get`, `save`, `mark_used` |
| What to do | 1. Create `backend/libs/accounts/models/mfa_factor_model.py`; Create `backend/libs/accounts/repositories/mfa_factor/contract.py`; Create `backend/libs/accounts/repositories/mfa_factor/database.py`; Create `backend/libs/accounts/repositories/mfa_factor/__init__.py`.<br>2. Build what the LLD names: MfaFactorModel, MfaFactorRepository: table `mfa_factors` (secret stored encrypted, `last_used_step`); `get`, `save`, `mark_used`.<br>3. **Register DR-05:** Per DR-05 the flow class and its repository are owned by EPIC-LGN-01. This card builds the security rule methods and the tests named here in the file EPIC-LGN-01 creates; it does not build a second class (DR-01).<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-SEC01-016; the story's cases are closed in ST-SEC01-016-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-016-BE-03 - MfaRequirementPolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/accounts/policies/mfa_requirement_policy.py` - New<br>`backend/libs/accounts/policies/test_mfa_requirement_policy.py` - New (unit test beside the class) |
| Classes and methods | **MfaRequirementPolicy**: `is_required(role)` true for 10001 and 20001; the list is a setting (B-10) |
| What to do | 1. Write the unit test file `backend/libs/accounts/policies/test_mfa_requirement_policy.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/accounts/policies/mfa_requirement_policy.py`.<br>3. Build what the LLD names: MfaRequirementPolicy: `is_required(role)` true for 10001 and 20001; the list is a setting (B-10).<br>4. **Register DR-15:** Second factor is required for all four console roles by default (a setting that can be narrowed).<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/accounts/policies/test_mfa_requirement_policy.py` (supporting, no TC id; carries US-SEC01-016 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-016-BE-04 - MfaService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/mfa_service.py` - New (class owned by EPIC-LGN-01, DR-05)<br>`backend/libs/accounts/services/test_mfa_service.py` - New (unit test beside the class) |
| Classes and methods | **MfaService**: `begin_enrolment(user)`, `confirm_enrolment(user, code)`, `verify(user, code)` TOTP, one use per time step |
| What to do | 1. Write the unit test file `backend/libs/accounts/services/test_mfa_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/accounts/services/mfa_service.py`.<br>3. Build what the LLD names: MfaService: `begin_enrolment(user)`, `confirm_enrolment(user, code)`, `verify(user, code)` TOTP, one use per time step.<br>4. Steps of `MfaService.verify` (LLD 6.3): 1. Decrypt the secret, check TOTP with one step either side 2. **control:** Store `last_used_step`; a repeat inside the window is refused<br>5. **Register DR-05:** Per DR-05 the flow class and its repository are owned by EPIC-LGN-01. This card builds the security rule methods and the tests named here in the file EPIC-LGN-01 creates; it does not build a second class (DR-01).<br>6. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-016-BE-01 (SecretCipherService)<br>ST-SEC01-016-BE-02 (MfaFactorRepository) |
| Test first | Unit test beside the class: `backend/libs/accounts/services/test_mfa_service.py` (supporting, no TC id; carries US-SEC01-016 and the criterion).<br>`TC-SEC01-016-S02` (AC-SEC-PLT-42) in `backend/tests/security/test_sign_in_messages.py`, `backend/tests/security/test_mfa.py` (card ST-SEC01-016-BE-07) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table (`MfaService.verify`) |
| OWASP | A07 · AC-SEC-PLT-42 · Authenticator-app code at every sign-in for the named roles (MfaService.verify) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-42` passes, and `@owasp A07 AC-SEC-PLT-42` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue} |


### ST-SEC01-016-BE-05 - ChallengeCacheService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/cache/services/challenge_cache_service.py` - New<br>`backend/libs/cache/services/test_challenge_cache_service.py` - New (unit test beside the class) |
| Classes and methods | **ChallengeCacheService**: `put(challenge_id, user_id, ttl=300)`, `take(challenge_id)` read and delete in one step |
| What to do | 1. Write the unit test file `backend/libs/cache/services/test_challenge_cache_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/cache/services/challenge_cache_service.py`.<br>3. Build what the LLD names: ChallengeCacheService: `put(challenge_id, user_id, ttl=300)`, `take(challenge_id)` read and delete in one step.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/cache/services/test_challenge_cache_service.py` (supporting, no TC id; carries US-SEC01-016 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue} |


### ST-SEC01-016-BE-06 - SignInService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/sign_in_service.py` - New (class owned by EPIC-LGN-01, DR-05)<br>`backend/libs/accounts/services/test_sign_in_service.py` - New (unit test beside the class) |
| Classes and methods | **SignInService**: `sign_in(username, password, client)`, `complete_mfa(challenge_id, code, client)`, `sign_out(session_id)` |
| What to do | 1. Write the unit test file `backend/libs/accounts/services/test_sign_in_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/accounts/services/sign_in_service.py`.<br>3. Build what the LLD names: SignInService: `sign_in(username, password, client)`, `complete_mfa(challenge_id, code, client)`, `sign_out(session_id)`.<br>4. Steps of `SignInService.sign_in` (LLD 6.3): 1. **control:** Count the attempt per client and per user name; over the limit refuse (fail closed) 2. Find the user; **when unknown, run a dummy hash check so the time is the same** 3. **control:** Locked or wrong password: register the failure, count `failed_count`, answer with the one message 4. Role needs a second proof: store a challenge (5 minutes, one use) and return its id; otherwise create the session 5. **control:** Audit entry for success or failure<br>5. Steps of `SignInService.complete_mfa` (LLD 6.3): 1. Take the challenge (read and delete in one step) 2. **control:** Verify the code; refuse a time step already used 3. **control:** Issue a new session value; any earlier one for the browser no longer works<br>6. **Register DR-05:** Per DR-05 the flow class and its repository are owned by EPIC-LGN-01. This card builds the security rule methods and the tests named here in the file EPIC-LGN-01 creates; it does not build a second class (DR-01).<br>7. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-011-BE-04 (RateLimitService) - story 011<br>ST-SEC01-013-BE-06 (PasswordHashService) - story 013<br>ST-SEC01-014-BE-03 (AccountLockPolicy) - story 014<br>ST-SEC01-015-BE-03 (SessionService) - story 015<br>ST-SEC01-016-BE-03 (MfaRequirementPolicy)<br>ST-SEC01-016-BE-04 (MfaService)<br>ST-SEC01-016-BE-05 (ChallengeCacheService)<br>ST-SEC01-018-BE-03 (AuditService) - story 018<br>ST-SEC01-019-BE-01 (MetricsService) - story 019 |
| Test first | Unit test beside the class: `backend/libs/accounts/services/test_sign_in_service.py` (supporting, no TC id; carries US-SEC01-016 and the criterion).<br>`TC-SEC01-016-S01` (AC-SEC-PLT-39) in `backend/tests/security/test_sign_in_messages.py`, `backend/tests/security/test_mfa.py` (card ST-SEC01-016-BE-07) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table (`SignInService.complete_mfa`, `SignInService.sign_in`) |
| OWASP | A07 · AC-SEC-PLT-39 · Rate limit on sign-in and reset; one answer for unknown, wrong or locked account (SignInService.sign_in) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-39` passes, and `@owasp A07 AC-SEC-PLT-39` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Rollback test: {blue}a case that makes the second write fail and shows the first is undone{/blue} (supporting; runs in `TestRollback` where the story has one)<br>Late call: a call still on its way when the session ends or the key is revoked is refused with the same standard body; {blue}one supporting case{/blue} |


### ST-SEC01-016-BE-07 - TestSignInMessages, TestMfa

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_sign_in_messages.py` - New<br>`backend/tests/security/test_mfa.py` - New |
| Classes and methods | **TestSignInMessages**, **TestMfa**: `test_same_answer_unknown_wrong_locked`, `test_rate_limit_on_sign_in_and_reset`; `test_second_proof_for_named_roles_every_time` |
| What to do | 1. Create `backend/tests/security/test_sign_in_messages.py`, `backend/tests/security/test_mfa.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-016-S01` (AC-SEC-PLT-39): `test_rate_limit_on_sign_in_and_reset`<br>`TC-SEC01-016-S02` (AC-SEC-PLT-42): `test_second_proof_for_named_roles_every_time`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-016-S01, TC-SEC01-016-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-016-FE-01 - AuthService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/auth/services/auth.service.ts` - New<br>`frontend/src/features/auth/schemas/signInSchema.ts` - New<br>`frontend/src/features/auth/constants/signInMessages.ts` - New<br>`frontend/src/store/sessionStore.ts` - New |
| Classes and methods | **AuthService**: `signIn(form)`, `verifyMfa(code)`, `signOut()`, `refresh()`; one message `SIGN_IN_FAILED`; the store keeps user, role, tenant, expiry, never a token |
| What to do | 1. Create `frontend/src/features/auth/services/auth.service.ts`; Create `frontend/src/features/auth/schemas/signInSchema.ts`; Create `frontend/src/features/auth/constants/signInMessages.ts`; Create `frontend/src/store/sessionStore.ts`.<br>2. Build what the LLD names: AuthService: `signIn(form)`, `verifyMfa(code)`, `signOut()`, `refresh()`; one message `SIGN_IN_FAILED`; the store keeps user, role, tenant, expiry, never a token.<br>3. Steps of `AuthService.signIn` (LLD 6.8): 1. **control:** Any failure shows the one message `SIGN_IN_FAILED`, whatever the cause<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a Vitest unit test beside the file{/blue} that carries US-SEC01-016; the story's cases are closed in ST-SEC01-016-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 steps table (`AuthService.signIn`) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/01-Login/HF-LGN-01-admin-login.html`, state: sign-in and second-factor states (page drawn by EPIC-LGN-01). Test ids: UX-LGN01-sign-in, UX-LGN01-second-factor. This epic has no screen and no UX case (LLD section 10); the screen epic that shows the piece owns the UX test. |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. |
| Prevention checks | Branch table: 401, 403, 500, network failure, late call; one supporting case each (see ST-SEC01-016-BE-07); {blue}test_<branch> names are Suggested{/blue}<br>Credential question: yes, the sign-in form carries a password and a code; `method="post"` on the form and a markup test (the page is drawn by EPIC-LGN-01; the test sits in `SessionStorageSpec`)<br>Late call: a call still on its way when the session ends or the key is revoked is refused with the same standard body; {blue}one supporting case{/blue} |


### ST-SEC01-016-FE-02 - SessionStorageSpec

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/tests/e2e/session-storage.spec.ts` - New |
| Classes and methods | **SessionStorageSpec**: `no_token_in_script_or_storage`, `same_message_for_unknown_and_wrong_account` |
| What to do | 1. Create `frontend/tests/e2e/session-storage.spec.ts`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table row (no steps table for this card) |
| HF reference | Not applicable: no screen of its own; the piece appears inside the screens of other epics (LLD 6.8). No UX test id here. |
| Done when | every test named in this card exists and runs in the suite `security`; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. |
| Prevention checks | Credential question: yes, the sign-in form carries a password and a code; `method="post"` on the form and a markup test (the page is drawn by EPIC-LGN-01; the test sits in `SessionStorageSpec`) |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-016-BE-01 | - | - | `backend/libs/common/services/secret_cipher_service.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-016-BE-02 | - | - | `backend/libs/accounts/models/mfa_factor_model.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-016-BE-03 | - | - | `backend/libs/accounts/policies/mfa_requirement_policy.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-016-BE-04 | AC-SEC01-016-02 | TC-SEC01-016-S02 | `backend/libs/accounts/services/mfa_service.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-016-BE-05 | - | - | `backend/libs/cache/services/challenge_cache_service.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-016-BE-06 | AC-SEC01-016-01 | TC-SEC01-016-S01 | `backend/libs/accounts/services/sign_in_service.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-016-BE-07 | AC-SEC01-016-01, AC-SEC01-016-02 | TC-SEC01-016-S01, TC-SEC01-016-S02 | `backend/tests/security/test_sign_in_messages.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-016-FE-01 | - | - | `frontend/src/features/auth/services/auth.service.ts` | EPIC-SEC-01 LLD 6.8 |
| ST-SEC01-016-FE-02 | - | - | `frontend/tests/e2e/session-storage.spec.ts` | EPIC-SEC-01 LLD 6.8 |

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
| 1 | ST-SEC01-016-BE-02: register DR-05 applied. LLD says: MfaFactorModel and MfaFactorRepository is built by EPIC-SEC-01. | {blue}Written as the register says: Per DR-05 the flow class and its repository are owned by EPIC-LGN-01. This card builds the security rule methods and the tests named here in the file EPIC-LGN-01 creates; it does not build a second class (DR-01).{/blue} | Register DR-05 (decided) |
| 2 | ST-SEC01-016-BE-03: register DR-15 applied. LLD says: `is_required(role)` true for 10001 and 20001. | {blue}Written as the register says: Second factor is required for all four console roles by default (a setting that can be narrowed).{/blue} | Register DR-15 (decided) |
| 3 | ST-SEC01-016-BE-04: register DR-05 applied. LLD says: MfaService is built by EPIC-SEC-01. | {blue}Written as the register says: Per DR-05 the flow class and its repository are owned by EPIC-LGN-01. This card builds the security rule methods and the tests named here in the file EPIC-LGN-01 creates; it does not build a second class (DR-01).{/blue} | Register DR-05 (decided) |
| 4 | ST-SEC01-016-BE-06: register DR-05 applied. LLD says: SignInService is built by EPIC-SEC-01. | {blue}Written as the register says: Per DR-05 the flow class and its repository are owned by EPIC-LGN-01. This card builds the security rule methods and the tests named here in the file EPIC-LGN-01 creates; it does not build a second class (DR-01).{/blue} | Register DR-05 (decided) |
| 5 | TBD-SEC01-B10: second factor for Platform Support and Viewer (Appendix B B-10) | {blue}Use the Suggested stand-in of the LLD (section 8); change by setting only{/blue} | Open |
| 6 | LLD point 2: Rate limit when Redis is down | {blue}Device API: in-process fallback, sign-in: refuse (fail closed){/blue} | Open |
| 7 | LLD point 3: A locked account: same message or a "locked" message | {blue}Same message as for a wrong password (AC-SEC-PLT-39); the administrator unlocks; no hint of lock to an anonymous caller{/blue} | Open |
| 8 | LLD point 7: Second factor for Platform Support (10002) and Viewer (20002) (B-10) | {blue}Required for all four roles; the list is a setting so ABC can narrow it{/blue} | Open |
| 9 | LLD point 12: Sign-in and second-factor pages are in 9c of this epic, but the epic has no screen | {blue}EPIC-LGN-01 draws the pages from HF-LGN-01; this epic delivers `AuthService`, `signInSchema`, `ApiClient`, `sessionStore` and the server classes{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
