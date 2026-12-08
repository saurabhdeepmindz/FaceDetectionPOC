# Sub-tasks US-SEC01-013 Session and credentials: secrets stored as salted hashes and tokens from a secure random source - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-013 Session and credentials: secrets stored as salted hashes and tokens from a secure random source (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 9 (013-BE-08, 013-BE-01, 013-BE-02, 013-BE-03, 013-BE-04, 013-BE-05, 013-BE-06, 013-BE-07, 013-FE-01) |
| Cards changed by the register | 5 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a security reviewer I want a saved password or API key to be a salted hash, never the original, and every token, link and one-time value to come from the secure random source, so that a database leak does not give away credentials.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-013-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-013-01 | AC-SEC-PLT-07 (security) | Given the database after a password or API key is saved, when the stored value is read, then it is a salted hash, never the original. | TC-SEC01-013-S01 | `TC-SEC01-013-S01`: `backend/tests/security/test_credential_storage.py`, `backend/tests/security/test_token_randomness.py` (ST-SEC01-013-BE-07): `test_stored_password_and_key_are_hashes` | ST-SEC01-013-BE-06, ST-SEC01-013-BE-03, ST-SEC01-013-BE-07 |
| AC-SEC01-013-02 | AC-SEC-PLT-11 (security) | {blue}Given a token, session value, reset link or one-time value, when it is created, then it comes from the platform's secure random source and is long enough to be guessed only by chance; a non-secure random call in security code is refused by the static rule.{/blue} | TC-SEC01-013-S02 | `TC-SEC01-013-S02`: `backend/tests/security/test_credential_storage.py`, `backend/tests/security/test_token_randomness.py` (ST-SEC01-013-BE-07): `test_token_length_and_source` | ST-SEC01-013-BE-01, ST-SEC01-013-BE-07 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-010-BE-02 | US-SEC01-010 - IdempotencyKeyModel, IdempotencyKeyRepository | ST-SEC01-013-BE-08 |
| ST-SEC01-002-BE-09 | US-SEC01-002 -  | ST-SEC01-013-BE-08 |
| ST-SEC01-009-BE-03 | US-SEC01-009 - KeyStatusPolicy | ST-SEC01-013-BE-03, ST-SEC01-013-BE-05 |
| ST-SEC01-011-BE-05 | US-SEC01-011 - KeyCacheService | ST-SEC01-013-BE-03 |
| ST-SEC01-018-BE-03 | US-SEC01-018 - AuditService | ST-SEC01-013-BE-03 |
| ST-SEC01-001-BE-01 | US-SEC01-001 - Principal | ST-SEC01-013-BE-04 |
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-013-BE-07 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-013-BE-07: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-013-BE-07 | TC-SEC01-013-S01, TC-SEC01-013-S02 (all cases of the story, as placeholders) | `backend/tests/security/test_credential_storage.py` |
| 2 | ST-SEC01-013-BE-08 | supporting test only | (migration) |
| 3 | ST-SEC01-013-BE-01 | TC-SEC01-013-S02; unit file `test_secure_token_service.py` | SecureTokenService |
| 4 | ST-SEC01-013-BE-02 | supporting test only | ApiKeyModel, ApiKeyRepository |
| 5 | ST-SEC01-013-BE-03 | TC-SEC01-013-S01; unit file `test_key_service.py` | KeyService |
| 6 | ST-SEC01-013-BE-04 | unit file `test_key_verification_service.py` | KeyVerificationService |
| 7 | ST-SEC01-013-BE-05 | supporting test only | (doors) |
| 8 | ST-SEC01-013-BE-06 | TC-SEC01-013-S01; unit file `test_password_hash_service.py` | PasswordHashService |
| 9 | ST-SEC01-013-FE-01 | unit file `SecretShownOnce.test.tsx` | SecretShownOnce |

## 5. The sub-tasks

### ST-SEC01-013-BE-08 - (migration)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/migrations/versions/0002_idempotency_records.py` - New |
| Classes and methods | (migration): `upgrade()` `api_keys` (unique `key_id`, `key_hash`), `idempotency_keys` (unique tenant, key); `downgrade()` |
| What to do | 1. Create `backend/migrations/versions/0002_idempotency_records.py`. Write `upgrade()` as described in the row above and a matching `downgrade()`. Run upgrade, downgrade, upgrade on an empty PostgreSQL; call `RlsHelper.enable_for_table` for each tenant table where the LLD says so.<br>2. **Register DR-11:** File is `0002_idempotency_records.py` and holds only the idempotency table; `api_keys` is not here (migration 0009 of EPIC-TEN-05). |
| Depends on | ST-SEC01-010-BE-02 (IdempotencyKeyModel) - story 010<br>ST-SEC01-002-BE-09 (Alembic set-up) - story 002 |
| Test first | No test case of its own. Supporting test (no TC id): {blue}an upgrade, downgrade, upgrade check on an empty database{/blue} that carries US-SEC01-013; the story's cases are closed in ST-SEC01-013-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-013-BE-01 - SecureTokenService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/services/secure_token_service.py` - New<br>`backend/libs/common/services/test_secure_token_service.py` - New (unit test beside the class) |
| Classes and methods | **SecureTokenService**: `new_token(nbytes=32)` over `secrets`; `new_digits(n)` for the second-factor challenge id; minimum length enforced |
| What to do | 1. Write the unit test file `backend/libs/common/services/test_secure_token_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/common/services/secure_token_service.py`.<br>3. Build what the LLD names: SecureTokenService: `new_token(nbytes=32)` over `secrets`; `new_digits(n)` for the second-factor challenge id; minimum length enforced.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/common/services/test_secure_token_service.py` (supporting, no TC id; carries US-SEC01-013 and the criterion).<br>`TC-SEC01-013-S02` (AC-SEC-PLT-11) in `backend/tests/security/test_credential_storage.py`, `backend/tests/security/test_token_randomness.py` (card ST-SEC01-013-BE-07) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| OWASP | {blue}A02 · AC-SEC-PLT-11 · Tokens and one-time values from the secure random source only (SecureTokenService.new_token){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-11` passes, and `@owasp A02 AC-SEC-PLT-11` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue} |


### ST-SEC01-013-BE-02 - ApiKeyModel, ApiKeyRepository

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/models/api_key_model.py` - New (class owned by EPIC-TEN-05, DR-05)<br>`backend/libs/api_keys/repositories/api_key/contract.py` - New (class owned by EPIC-TEN-05, DR-05)<br>`backend/libs/api_keys/repositories/api_key/database.py` - New (class owned by EPIC-TEN-05, DR-05)<br>`backend/libs/api_keys/repositories/api_key/__init__.py` - New (class owned by EPIC-TEN-05, DR-05) |
| Classes and methods | **ApiKeyModel**, **ApiKeyRepository**: table `api_keys` (Annex C); `get_by_key_id`, `insert`, `set_status` |
| What to do | 1. Create `backend/libs/api_keys/models/api_key_model.py`; Create `backend/libs/api_keys/repositories/api_key/contract.py`; Create `backend/libs/api_keys/repositories/api_key/database.py`; Create `backend/libs/api_keys/repositories/api_key/__init__.py`.<br>2. Build what the LLD names: ApiKeyModel, ApiKeyRepository: table `api_keys` (Annex C); `get_by_key_id`, `insert`, `set_status`.<br>3. **Register DR-05:** Per DR-05 the class is owned by EPIC-TEN-05 (key classes). This card does not build a second copy (DR-01): it builds only the security behaviour and test named here, in the file EPIC-TEN-05 creates, and reuses the class when EPIC-TEN-05 has built it.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-SEC01-013; the story's cases are closed in ST-SEC01-013-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-013-BE-03 - KeyService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/api_keys/services/key_service.py` - New (class owned by EPIC-TEN-05, DR-05)<br>`backend/libs/api_keys/services/test_key_service.py` - New (unit test beside the class) |
| Classes and methods | **KeyService**: `create(scope, label, key_scope)` returns the secret once; `revoke(actor, key_id)` (status table, cache evict, audit) |
| What to do | 1. Write the unit test file `backend/libs/api_keys/services/test_key_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/api_keys/services/key_service.py`.<br>3. Build what the LLD names: KeyService: `create(scope, label, key_scope)` returns the secret once; `revoke(actor, key_id)` (status table, cache evict, audit).<br>4. Steps of `KeyService.create` (LLD 6.3): 1. Build `key_id` and a 32-byte secret 2. **Store only the SHA-256 of the full key**; the full key is returned once to the caller 3. Audit entry `KEY_CREATED` (no secret in it)<br>5. Steps of `KeyService.revoke` (LLD 6.3): 1. **control:** Check `active` to `revoked` in the status table 2. Save, then **evict the cache entry at once** (a revoked key is refused within 60 seconds at most, at once on this node) 3. Audit entry `KEY_REVOKED`<br>6. **Register DR-05:** Per DR-05 the class is owned by EPIC-TEN-05 (key classes). This card does not build a second copy (DR-01): it builds only the security behaviour and test named here, in the file EPIC-TEN-05 creates, and reuses the class when EPIC-TEN-05 has built it.<br>7. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-009-BE-03 (KeyStatusPolicy) - story 009<br>ST-SEC01-011-BE-05 (KeyCacheService) - story 011<br>ST-SEC01-013-BE-01 (SecureTokenService)<br>ST-SEC01-013-BE-02 (ApiKeyRepository)<br>ST-SEC01-018-BE-03 (AuditService) - story 018 |
| Test first | Unit test beside the class: `backend/libs/api_keys/services/test_key_service.py` (supporting, no TC id; carries US-SEC01-013 and the criterion).<br>`TC-SEC01-013-S01` (AC-SEC-PLT-07) in `backend/tests/security/test_credential_storage.py`, `backend/tests/security/test_token_randomness.py` (card ST-SEC01-013-BE-07) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table (`KeyService.create`, `KeyService.revoke`) |
| OWASP | A02 · AC-SEC-PLT-07 · API keys stored as SHA-256 hashes, secret shown once (KeyService.create) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-07` passes, and `@owasp A02 AC-SEC-PLT-07` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Rollback test: {blue}a case that makes the second write fail and shows the first is undone{/blue} (supporting; runs in `TestRollback` where the story has one)<br>Identifiers in the path: format `^[A-Za-z0-9_-]{1,64}$` refused by `IdentifierPolicy` before the service; the route joins the hostile-input sweep and the company-scope manifest<br>Late call: a call still on its way when the session ends or the key is revoked is refused with the same standard body; {blue}one supporting case{/blue} |


### ST-SEC01-013-BE-04 - KeyVerificationService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/services/key_verification_service.py` - New (class owned by EPIC-TEN-05, DR-05)<br>`backend/libs/api_keys/services/test_key_verification_service.py` - New (unit test beside the class) |
| Classes and methods | **KeyVerificationService**: `verify(raw_key)` looks up by `key_id`, compares the SHA-256 in constant time, returns a `Principal` |
| What to do | 1. Write the unit test file `backend/libs/api_keys/services/test_key_verification_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/api_keys/services/key_verification_service.py`.<br>3. Build what the LLD names: KeyVerificationService: `verify(raw_key)` looks up by `key_id`, compares the SHA-256 in constant time, returns a `Principal`.<br>4. **Register DR-05:** Per DR-05 the class is owned by EPIC-TEN-05 (key classes). This card does not build a second copy (DR-01): it builds only the security behaviour and test named here, in the file EPIC-TEN-05 creates, and reuses the class when EPIC-TEN-05 has built it.<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-001-BE-01 (Principal) - story 001 |
| Test first | Unit test beside the class: `backend/libs/api_keys/services/test_key_verification_service.py` (supporting, no TC id; carries US-SEC01-013 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-013-BE-05 - (doors)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/__init__.py` - Extend (exists in skeleton)<br>`backend/libs/tenants/__init__.py` - Extend (exists in skeleton) |
| Classes and methods | (doors): `__all__` |
| What to do | 1. Open `backend/libs/api_keys/__init__.py`. Replace the empty `__all__` with the public names of the library: `KeyStatusPolicy`, `ApiKeyModel`, `ApiKeyRepository`, `KeyService`, `KeyVerificationService`.<br>2. **Register DR-05:** The door of `libs/api_keys` lists the classes EPIC-TEN-05 builds (DR-05); this card only adds `SecureTokenService` use and keeps the door in step. |
| Depends on | ST-SEC01-009-BE-03 (KeyStatusPolicy) - story 009<br>ST-SEC01-013-BE-02 (ApiKeyModel)<br>ST-SEC01-013-BE-03 (KeyService)<br>ST-SEC01-013-BE-04 (KeyVerificationService) |
| Test first | No test case of its own. Supporting test (no TC id): {blue}an import check that every name in `__all__` resolves{/blue} that carries US-SEC01-013; the story's cases are closed in ST-SEC01-013-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-013-BE-06 - PasswordHashService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/password_hash_service.py` - New<br>`backend/libs/accounts/services/test_password_hash_service.py` - New (unit test beside the class) |
| Classes and methods | **PasswordHashService**: `hash(password)` Argon2id with salt, `verify(password, stored)`, `needs_rehash(stored)` |
| What to do | 1. Write the unit test file `backend/libs/accounts/services/test_password_hash_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/accounts/services/password_hash_service.py`.<br>3. Build what the LLD names: PasswordHashService: `hash(password)` Argon2id with salt, `verify(password, stored)`, `needs_rehash(stored)`.<br>4. Steps of `PasswordHashService.hash` (LLD 6.3): 1. Argon2id with a random salt; parameters in settings; `needs_rehash` on sign-in<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/accounts/services/test_password_hash_service.py` (supporting, no TC id; carries US-SEC01-013 and the criterion).<br>`TC-SEC01-013-S01` (AC-SEC-PLT-07) in `backend/tests/security/test_credential_storage.py`, `backend/tests/security/test_token_randomness.py` (card ST-SEC01-013-BE-07) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table (`PasswordHashService.hash`) |
| OWASP | A02 · AC-SEC-PLT-07 · Passwords stored as Argon2id hashes (PasswordHashService.hash) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-07` passes, and `@owasp A02 AC-SEC-PLT-07` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-013-BE-07 - TestCredentialStorage, TestTokenRandomness

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_credential_storage.py` - New<br>`backend/tests/security/test_token_randomness.py` - New |
| Classes and methods | **TestCredentialStorage**, **TestTokenRandomness**: `test_stored_password_and_key_are_hashes`; `test_token_length_and_source` |
| What to do | 1. Create `backend/tests/security/test_credential_storage.py`, `backend/tests/security/test_token_randomness.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-013-S01` (AC-SEC-PLT-07): `test_stored_password_and_key_are_hashes`<br>`TC-SEC01-013-S02` (AC-SEC-PLT-11): `test_token_length_and_source`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-013-S01, TC-SEC01-013-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-013-FE-01 - SecretShownOnce

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/components/console/SecretShownOnce/SecretShownOnce.tsx` - New<br>`frontend/src/components/console/SecretShownOnce/index.ts` - New<br>`frontend/src/components/console/SecretShownOnce/SecretShownOnce.test.tsx` - New (unit test beside the class)<br>`frontend/stories/console/SecretShownOnce.stories.tsx` - New |
| Classes and methods | **SecretShownOnce**: `onClose()`: shows the value once, copy button, clears it from memory on close |
| What to do | 1. Write the unit test file `frontend/src/components/console/SecretShownOnce/SecretShownOnce.test.tsx` first, one test per method named above; run it and see it fail.<br>2. Create `frontend/src/components/console/SecretShownOnce/SecretShownOnce.tsx`; Create `frontend/src/components/console/SecretShownOnce/index.ts`; Create `frontend/stories/console/SecretShownOnce.stories.tsx`.<br>3. Build what the LLD names: SecretShownOnce: `onClose()`: shows the value once, copy button, clears it from memory on close.<br>4. Steps of `SecretShownOnce.onClose` (LLD 6.8): 1. Show the secret once with a copy button; **drop it from state when closed, never write it to storage**<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `frontend/src/components/console/SecretShownOnce/SecretShownOnce.test.tsx` (supporting, no TC id; carries US-SEC01-013 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 steps table (`SecretShownOnce.onClose`) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`, state: secret-shown-once modal. Test ids: UX-TEN12-secret-shown-once. This epic has no screen and no UX case (LLD section 10); the screen epic that shows the piece owns the UX test. |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-013-BE-08 | - | - | `backend/migrations/versions/0002_api_keys_and_idempotency.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-013-BE-01 | AC-SEC01-013-02 | TC-SEC01-013-S02 | `backend/libs/common/services/secure_token_service.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-013-BE-02 | - | - | `backend/libs/api_keys/models/api_key_model.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-013-BE-03 | AC-SEC01-013-01 | TC-SEC01-013-S01 | `backend/libs/api_keys/services/key_service.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-013-BE-04 | - | - | `backend/libs/api_keys/services/key_verification_service.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-013-BE-05 | - | - | `backend/libs/api_keys/__init__.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-013-BE-06 | AC-SEC01-013-01 | TC-SEC01-013-S01 | `backend/libs/accounts/services/password_hash_service.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-013-BE-07 | AC-SEC01-013-01, AC-SEC01-013-02 | TC-SEC01-013-S01, TC-SEC01-013-S02 | `backend/tests/security/test_credential_storage.py` | EPIC-SEC-01 LLD 6.3 |
| ST-SEC01-013-FE-01 | - | - | `frontend/src/components/console/SecretShownOnce/SecretShownOnce.tsx` | EPIC-SEC-01 LLD 6.8 |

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
| 1 | ST-SEC01-013-BE-08: register DR-11 applied. LLD says: file `0002_api_keys_and_idempotency.py` with `api_keys` and `idempotency_keys`. | {blue}Written as the register says: File is `0002_idempotency_records.py` and holds only the idempotency table; `api_keys` is not here (migration 0009 of EPIC-TEN-05).{/blue} | Register DR-11 (decided) |
| 2 | ST-SEC01-013-BE-02: register DR-05 applied. LLD says: ApiKeyModel and ApiKeyRepository (table `api_keys` is migration 0009 of EPIC-TEN-05, DR-11) is built by EPIC-SEC-01. | {blue}Written as the register says: Per DR-05 the class is owned by EPIC-TEN-05 (key classes). This card does not build a second copy (DR-01): it builds only the security behaviour and test named here, in the file EPIC-TEN-05 creates, and reuses the class when EPIC-TEN-05 has built it.{/blue} | Register DR-05 (decided) |
| 3 | ST-SEC01-013-BE-03: register DR-05 applied. LLD says: KeyService is built by EPIC-SEC-01. | {blue}Written as the register says: Per DR-05 the class is owned by EPIC-TEN-05 (key classes). This card does not build a second copy (DR-01): it builds only the security behaviour and test named here, in the file EPIC-TEN-05 creates, and reuses the class when EPIC-TEN-05 has built it.{/blue} | Register DR-05 (decided) |
| 4 | ST-SEC01-013-BE-04: register DR-05 applied. LLD says: KeyVerificationService is built by EPIC-SEC-01. | {blue}Written as the register says: Per DR-05 the class is owned by EPIC-TEN-05 (key classes). This card does not build a second copy (DR-01): it builds only the security behaviour and test named here, in the file EPIC-TEN-05 creates, and reuses the class when EPIC-TEN-05 has built it.{/blue} | Register DR-05 (decided) |
| 5 | ST-SEC01-013-BE-05: register DR-05 applied. LLD says: door of api_keys built here. | {blue}Written as the register says: The door of `libs/api_keys` lists the classes EPIC-TEN-05 builds (DR-05); this card only adds `SecureTokenService` use and keeps the door in step.{/blue} | Register DR-05 (decided) |
| 6 | LLD point 13: Owner of `admin_users`, `admin_sessions`, `mfa_factors`, `tenants` (minimal) | {blue}This epic creates the security tables and a minimal `tenants`; EPIC-PLT-01, PLT-04, TEN-09 and LGN-01 add columns by their own migrations{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
