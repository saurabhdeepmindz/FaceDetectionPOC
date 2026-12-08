# Sub-tasks US-TEN05-002 Create an API key and return the secret once (server)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As the server, make a new key with a secure random secret, keep only its hash, and show the secret once. This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN05-002 Create an API key and return the secret once (server) |
| Epic | EPIC-TEN-05 API keys |
| Story type and size | BE (back end), size High |
| Actor and trigger | Tenant Admin (through the console). The admin presses Create key in the dialog. |
| Built from | `stories.json` (US-TEN05-002); LLD `LLD-EPIC-TEN-05-api-keys-v0.1.md` (6.2 Slice B); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns C-TEN05-02 |
| FRD | FR-008.1 |
| Sub-tasks | 13 (BE-01 to BE-13) |
| Acceptance criteria | 11 (4 functional, 7 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN05-002-<letter><nn>`. J = unit test (pytest), P = API test (pytest); S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN05-002-AC01 | AC-TEN-12-03 | Given a limit above the one set for the tenant, or a name that is empty, when a create is sent, then the server refuses it, names the field and creates no key. | TC-TEN05-002-J01, TC-TEN05-002-P01 | BE-03, BE-04, BE-05, BE-09 |
| TEN05-002-AC02 | AC-TEN-12-04 | Given a valid name and limit, when the create is sent, then a key is created and the reply carries the full secret once, with the key prefix. | TC-TEN05-002-J02, TC-TEN05-002-P02 | BE-01, BE-02, BE-08, BE-10, BE-11, BE-13 |
| TEN05-002-AC03 | AC-TEN-12-07 | Given the secret was lost, when anyone asks for it again, then no call returns it; the only way forward is to revoke the key and create a new one. | TC-TEN05-002-J03, TC-TEN05-002-P03 | BE-08, BE-10 |
| TEN05-002-AC04 | AC-TEN-12-16 | {blue}Given a name already used by another key of the tenant or with unusual characters, when it is sent, then it is refused with VALIDATION_ERROR (suggested rule: 3 to 60 characters, unique in the tenant, B-04) until the owner decides. | TC-TEN05-002-J04, TC-TEN05-002-P04 | BE-03, BE-05 |
| TEN05-002-AC05 | AC-SEC-TEN-12-01 | Given a Viewer (20002), when they call create directly on the API (the button is hidden), then the server refuses with the standard error, no key is made, and a security-log entry is written. | TC-TEN05-002-S01 (security) | BE-12 |
| TEN05-002-AC06 | AC-SEC-TEN-12-05 | Given a key was created, when the stored value is read from the database, then it is only the hash of the full key (not the secret), and the full secret is in no table, cache entry, log, audit entry or error body. | TC-TEN05-002-S02 (security) | BE-02, BE-07 |
| TEN05-002-AC07 | AC-SEC-TEN-12-06 | Given the reply that carries the new secret, when it is returned, then it tells browsers and proxies not to store it, it is sent only over secure transport, and the secret is not in any address, history or page state once the dialog is closed. | TC-TEN05-002-S03 (security) | BE-11 |
| TEN05-002-AC08 | AC-SEC-TEN-12-07 | Given two keys created one after the other, when their secrets are compared, then they differ, come from the platform's secure random source, are at least the stated length, and cannot be guessed from the name, the time or the prefix. | TC-TEN05-002-S04 (security) | BE-02 |
| TEN05-002-AC09 | AC-SEC-TEN-12-09 | Given Create key is sent twice (double click or retry with the same idempotency key), when the second arrives, then only one key and one secret exist. | TC-TEN05-002-S05 (security) | BE-08 |
| TEN05-002-AC10 | AC-SEC-TEN-12-10 | Given a name that is too long or holds markup or hostile text, or a limit that is not a whole number or is out of range (below 1 or above the tenant's limit), when it is sent, then the server refuses it naming the field and creates no key; names are shown later as plain text. | TC-TEN05-002-S06 (security) | BE-03, BE-04, BE-09 |
| TEN05-002-AC11 | AC-SEC-TEN-12-12 | Given a key is created, when it happens, then an audit entry with who, what (name and prefix, never the secret), when and result is written; a refused create is written too. | TC-TEN05-002-S07 (security) | BE-07 |

Contract checks (C): the LLD test plan counts 1 for this story, named `TC-TEN05-002-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN05-002-BE-13. LLD counts for this story: J 4, P 4, E 0, C 1, S 7.

## 3. What must exist first

This epic reserves no foundation sub-task (story number 000). What every slice stands on is the thin foundation of LLD section 6.0. Each item is built by another epic, so it is not a card here; until it exists the stand-in below is used in the tests.

| Item | Owner | Stand-in until it exists |
|---|---|---|
| `AuditService.record`, audit log model and repository | EPIC-SEC-01 (US-SEC01-018) | `FakeAuditService` in the tests |
| `RolePermissionPolicy` (roles 10001, 10002, 20001, 20002) | EPIC-SEC-01 (US-SEC01-001, 003) | Permission table in the test fake |
| `BaseApiException` and the exception handler, no-store middleware, logging filter | EPIC-SEC-01 (US-SEC01-017, 021, 026) | One handler in the tests |

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN05-002-BE-13: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN05-002-BE-13 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN05-002-BE-01 | TC-TEN05-002-J02, TC-TEN05-002-P02 | `backend/libs/api_keys/policies/key_format_policy.py`: KeyFormatPolicy |
| 3 | ST-TEN05-002-BE-02 | TC-TEN05-002-J02, TC-TEN05-002-P02, TC-TEN05-002-S02, TC-TEN05-002-S04 | `backend/libs/api_keys/services/key_secret_service.py`: KeySecretService |
| 4 | ST-TEN05-002-BE-03 | TC-TEN05-002-J01, TC-TEN05-002-J04, TC-TEN05-002-P01, TC-TEN05-002-P04, TC-TEN05-002-S06 | `backend/libs/api_keys/policies/key_name_policy.py`: KeyNamePolicy |
| 5 | ST-TEN05-002-BE-04 | TC-TEN05-002-J01, TC-TEN05-002-P01, TC-TEN05-002-S06 | `backend/libs/api_keys/policies/key_limit_policy.py`: KeyLimitPolicy |
| 6 | ST-TEN05-002-BE-05 | TC-TEN05-002-J01, TC-TEN05-002-J04, TC-TEN05-002-P01, TC-TEN05-002-P04 | `backend/libs/api_keys/errors/invalid_key_field_exception.py`: InvalidKeyFieldException |
| 7 | ST-TEN05-002-BE-06 | supporting test beside the file | `backend/libs/api_keys/errors/key_limit_reached_exception.py`: KeyLimitReachedException |
| 8 | ST-TEN05-002-BE-07 | TC-TEN05-002-S02, TC-TEN05-002-S07 | `backend/libs/api_keys/services/key_audit_service.py`: KeyAuditService |
| 9 | ST-TEN05-002-BE-08 | TC-TEN05-002-J02, TC-TEN05-002-J03, TC-TEN05-002-P02, TC-TEN05-002-P03, TC-TEN05-002-S05 | `backend/libs/api_keys/services/key_service.py`: KeyService |
| 10 | ST-TEN05-002-BE-09 | TC-TEN05-002-J01, TC-TEN05-002-P01, TC-TEN05-002-S06 | `backend/apps/admin_api/schemas/workspace/create_key_request_schema.py`: CreateKeyRequestSchema |
| 11 | ST-TEN05-002-BE-10 | TC-TEN05-002-J02, TC-TEN05-002-J03, TC-TEN05-002-P02, TC-TEN05-002-P03 | `backend/apps/admin_api/schemas/workspace/created_key_response_schema.py`: CreatedKeyResponseSchema |
| 12 | ST-TEN05-002-BE-11 | TC-TEN05-002-J02, TC-TEN05-002-P02, TC-TEN05-002-S03 | `backend/apps/admin_api/presenters/api_key_presenter.py`: ApiKeyPresenter |
| 13 | ST-TEN05-002-BE-12 | TC-TEN05-002-S01 | `backend/apps/admin_api/dependencies/key_access_dependency.py`: KeyAccessDependency |
| 14 | ST-TEN05-002-BE-13 | TC-TEN05-002-J02, TC-TEN05-002-P02 | `backend/apps/admin_api/routers/workspace/keys_router.py`: keys_router |

## 5. The sub-tasks

### ST-TEN05-002-BE-01 KeyFormatPolicy

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/api_keys/policies/key_format_policy.py` (New) |
| Classes and methods | KeyFormatPolicy: `new_key_id`, `compose`, `split` |
| What to do | Create the file named above. The only place that knows the key format (B-01 is open). Suggested: header value `<key_id>.<secret>`, `key_id` is a short public id with the `fdk_` prefix, `key_prefix` its first 8 characters. A different decision changes this file only.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-002-BE-13 |
| Test first | TC-TEN05-002-J02, TC-TEN05-002-P02 (file `backend/libs/api_keys/policies/test_key_format_policy.py`); supporting tests without their own id carry story US-TEN05-002 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-002-J02, TC-TEN05-002-P02 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-002-BE-02 KeySecretService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/api_keys/services/key_secret_service.py` (New) |
| Classes and methods | KeySecretService: `generate`, `hash_secret`, `matches` |
| What to do | Create the file named above. Draws at least 32 random characters through the secure token helper of `libs/common` (EPIC-SEC-01, US-SEC01-013); SHA-256 of the full key; `matches` uses a constant-time compare. Per DR-05 EPIC-SEC-01 supplies only the secure token helper, named `SecureTokenService`; `KeySecretService` is written here.<br>Method steps (from the LLD, plain words):<br>1. Ask the secure token helper for at least 32 random characters (B-04)<br>2. Compose the presented key `<key_id>.<secret>` (B-01)<br>3. Hash the presented key with SHA-256 and return the hash with the secret; the caller stores only the hash<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | ST-TEN05-002-BE-01 (KeyFormatPolicy.compose); Reuse secure token helper (EPIC-SEC-01) |
| Test first | TC-TEN05-002-J02, TC-TEN05-002-P02, TC-TEN05-002-S02, TC-TEN05-002-S04 (file `backend/libs/api_keys/services/test_key_secret_service.py`); supporting tests without their own id carry story US-TEN05-002 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, steps table `KeySecretService.generate` |
| OWASP | A02 · AC-SEC-TEN-12-05 · Only the SHA-256 hash of the full key is stored; the secret is in no table, cache entry, log, audit entry or error body; A02 · AC-SEC-TEN-12-07 · Secret drawn from the secure random source, at least 32 characters, not guessable from name, time or prefix; A07 · AC-SEC-TEN-12-04 · Failure to sign in by key gives one result; the hash compare takes the same time for every key |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-002-J02, TC-TEN05-002-P02, TC-TEN05-002-S02, TC-TEN05-002-S04 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test of `AC-SEC-TEN-12-04`, `S02` of `AC-SEC-TEN-12-05`, `S04` of `AC-SEC-TEN-12-07` passes, and `@owasp A02 AC-SEC-TEN-12-05`, `@owasp A02 AC-SEC-TEN-12-07`, `@owasp A07 AC-SEC-TEN-12-04` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that. |

### ST-TEN05-002-BE-03 KeyNamePolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/policies/key_name_policy.py` (New) |
| Classes and methods | KeyNamePolicy: `validate` |
| What to do | Create the file named above. {blue}3 to 60 characters, plain text, no markup characters, unique in the tenant (B-04).{/blue} Names the field on refusal.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-002-BE-13 |
| Test first | TC-TEN05-002-J01, TC-TEN05-002-J04, TC-TEN05-002-P01, TC-TEN05-002-P04, TC-TEN05-002-S06 (file `backend/libs/api_keys/policies/test_key_name_policy.py`); supporting tests without their own id carry story US-TEN05-002 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, file table row (no steps table for this method) |
| OWASP | A03 · AC-SEC-TEN-12-10 · Name too long, with markup or hostile text, or already used: refused naming the field, no key made |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-002-J01, TC-TEN05-002-J04, TC-TEN05-002-P01, TC-TEN05-002-P04, TC-TEN05-002-S06 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S06` of `AC-SEC-TEN-12-10` passes, and `@owasp A03 AC-SEC-TEN-12-10` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that. |

### ST-TEN05-002-BE-04 KeyLimitPolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/policies/key_limit_policy.py` (New) |
| Classes and methods | KeyLimitPolicy: `check` |
| What to do | Create the file named above. Whole number from 1 to the tenant's highest limit read at the moment of the call (never from the browser).<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-002-BE-13 |
| Test first | TC-TEN05-002-J01, TC-TEN05-002-P01, TC-TEN05-002-S06 (file `backend/libs/api_keys/policies/test_key_limit_policy.py`); supporting tests without their own id carry story US-TEN05-002 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, file table row (no steps table for this method) |
| OWASP | A03 · AC-SEC-TEN-12-10 · Limit not a whole number, below 1 or above the tenant's highest: refused naming the field; A04 · AC-SEC-TEN-12-11 · A limit above the tenant's highest is refused when the key is made; the highest value is read at that moment |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-002-J01, TC-TEN05-002-P01, TC-TEN05-002-S06 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S06` of `AC-SEC-TEN-12-10`, of `AC-SEC-TEN-12-11` passes, and `@owasp A03 AC-SEC-TEN-12-10`, `@owasp A04 AC-SEC-TEN-12-11` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that. |

### ST-TEN05-002-BE-05 InvalidKeyFieldException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/errors/invalid_key_field_exception.py` (New) |
| Classes and methods | InvalidKeyFieldException: `to_body` |
| What to do | Create the file named above. VALIDATION_ERROR naming the field (HTTP 400); extends `BaseApiException` of `libs/common` (EPIC-SEC-01).<br>Extend `BaseApiException` (Reuse BaseApiException, EPIC-SEC-01); the body names the field or code and never internal detail. |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-002-BE-13 |
| Test first | TC-TEN05-002-J01, TC-TEN05-002-J04, TC-TEN05-002-P01, TC-TEN05-002-P04 (file `backend/libs/api_keys/errors/test_invalid_key_field_exception.py`); supporting tests without their own id carry story US-TEN05-002 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-002-J01, TC-TEN05-002-J04, TC-TEN05-002-P01, TC-TEN05-002-P04 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-002-BE-06 KeyLimitReachedException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/errors/key_limit_reached_exception.py` (New) |
| Classes and methods | KeyLimitReachedException |
| What to do | Create the file named above. {blue}KEY_LIMIT_REACHED, suggested maximum 50 active keys per tenant (B-04).{/blue}<br>Extend `BaseApiException` (Reuse BaseApiException, EPIC-SEC-01); the body names the field or code and never internal detail. |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-002-BE-13 |
| Test first | no case of its own (file `backend/libs/api_keys/errors/test_key_limit_reached_exception.py`); supporting tests without their own id carry story US-TEN05-002 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-002-BE-07 KeyAuditService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/api_keys/services/key_audit_service.py` (New) |
| Classes and methods | KeyAuditService: `record_created`, `record_revoked`, `record_refused` |
| What to do | Create the file named above. Builds the audit entry (who, what: name and prefix, when, result; never the secret) and calls `AuditService.record` of EPIC-SEC-01 inside the caller's transaction.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | Reuse AuditService.record (EPIC-SEC-01); stand-in until it exists: `FakeAuditService` in the tests |
| Test first | TC-TEN05-002-S02, TC-TEN05-002-S07 (file `backend/libs/api_keys/services/test_key_audit_service.py`); supporting tests without their own id carry story US-TEN05-002 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, file table row (no steps table for this method) |
| OWASP | A02 · AC-SEC-TEN-12-05 · The audit entry holds name and prefix, never the secret; A09 · AC-SEC-TEN-12-12 · Key created or revoked, or a refused attempt (self-revoke, wrong scope, Viewer): an entry with who, what (name and prefix), when and result |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-002-S02, TC-TEN05-002-S07 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S02` of `AC-SEC-TEN-12-05`, `S07` of `AC-SEC-TEN-12-12` passes, and `@owasp A02 AC-SEC-TEN-12-05`, `@owasp A09 AC-SEC-TEN-12-12` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that. |

### ST-TEN05-002-BE-08 KeyService

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/api_keys/services/key_service.py` (New) |
| Classes and methods | KeyService: `create`, `_validate_new`, `_persist` |
| What to do | Create the file named above. Same file as ST-TEN05-001. Uses the repeat-protection and unit-of-work helpers of EPIC-SEC-01: key row and audit row in one transaction.<br>Method steps (from the LLD, plain words):<br>1. Role and tenant already checked by the guard: Tenant Admin only; Viewer, platform user and device key refused and the refusal audited<br>2. Look up the Idempotency-Key; if seen, return the first key without a secret (the secret is not stored)<br>3. Validate name (length, plain text, unique) and limit (whole number, 1 to the tenant's highest, read now); count active keys against the maximum<br>4. Draw the secret from the secure random source, compose the key, build the prefix, hash the full key (SHA-256)<br>5. In one transaction store the row and the audit entry; roll both back on any failure<br>6. Return `CreatedKey` (view and secret); the presenter adds `Cache-Control: no-store` and the router answers 201<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | ST-TEN05-001-BE-11 (same file, created first); ST-TEN05-001-BE-14 (KeyAccessDependency.require_write); ST-TEN05-002-BE-07 (KeyAuditService.record_refused, KeyAuditService.record_created); ST-TEN05-002-BE-03 (KeyNamePolicy.validate); ST-TEN05-002-BE-04 (KeyLimitPolicy.check); ST-TEN05-001-BE-07 (TenantLimitPort.get_max_rpm); ST-TEN05-001-BE-04 (ApiKeyRepository.count_active, ApiKeyRepository.add); ST-TEN05-002-BE-02 (KeySecretService.generate, KeySecretService.hash_secret); ST-TEN05-002-BE-01 (KeyFormatPolicy.compose); ST-TEN05-001-BE-13 (ApiKeyPresenter.present_created); Reuse repeat-protection and unit-of-work helpers (EPIC-SEC-01) |
| Test first | TC-TEN05-002-J02, TC-TEN05-002-J03, TC-TEN05-002-P02, TC-TEN05-002-P03, TC-TEN05-002-S05 (file `backend/libs/api_keys/services/test_key_service.py`); supporting tests without their own id carry story US-TEN05-002 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, steps table `KeyService.create` |
| OWASP | A04 · AC-SEC-TEN-12-09 · Create sent twice with the same Idempotency-Key makes one key and one secret |
| Prevention checks | Rollback test: `test_create_rolled_back_when_audit_fails` makes the second write fail and shows the first is undone (key row and audit row); supporting test carrying story US-TEN05-002, case S07. Other prevention rows: not applicable to this card. |
| Done when | tests TC-TEN05-002-J02, TC-TEN05-002-J03, TC-TEN05-002-P02, TC-TEN05-002-P03, TC-TEN05-002-S05 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S05` of `AC-SEC-TEN-12-09` passes, and `@owasp A04 AC-SEC-TEN-12-09` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that. |

### ST-TEN05-002-BE-09 CreateKeyRequestSchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/workspace/create_key_request_schema.py` (New) |
| Classes and methods | CreateKeyRequestSchema: `validate_fields` |
| What to do | Create the file named above. Type, length and range check at the door (rule B8; platform request-schema rules). Unknown fields refused.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | Reuse request-schema rules (EPIC-SEC-01) |
| Test first | TC-TEN05-002-J01, TC-TEN05-002-P01, TC-TEN05-002-S06 (file `backend/apps/admin_api/schemas/workspace/test_create_key_request_schema.py`); supporting tests without their own id carry story US-TEN05-002 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, file table row (no steps table for this method) |
| OWASP | A03 · AC-SEC-TEN-12-10 · Request fields checked by type, length and range at the door; unknown fields refused |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-002-J01, TC-TEN05-002-P01, TC-TEN05-002-S06 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S06` of `AC-SEC-TEN-12-10` passes, and `@owasp A03 AC-SEC-TEN-12-10` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that. |

### ST-TEN05-002-BE-10 CreatedKeyResponseSchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/workspace/created_key_response_schema.py` (New) |
| Classes and methods | CreatedKeyResponseSchema: `from_created` |
| What to do | Create the file named above. `data.key` plus `data.secret`; the secret is a field of this one schema only.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-002-BE-13 |
| Test first | TC-TEN05-002-J02, TC-TEN05-002-J03, TC-TEN05-002-P02, TC-TEN05-002-P03 (file `backend/apps/admin_api/schemas/workspace/test_created_key_response_schema.py`); supporting tests without their own id carry story US-TEN05-002 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-002-J02, TC-TEN05-002-J03, TC-TEN05-002-P02, TC-TEN05-002-P03 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN05-002-BE-11 ApiKeyPresenter

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/presenters/api_key_presenter.py` (Extend) (new in slice A) |
| Classes and methods | ApiKeyPresenter: `present_created` |
| What to do | Extend the file named above. Shapes the 201 reply and sets `Cache-Control: no-store` (AC-SEC-TEN-12-06).<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | ST-TEN05-001-BE-13 (same file, created first); Reuse no-store middleware (EPIC-SEC-01) |
| Test first | TC-TEN05-002-J02, TC-TEN05-002-P02, TC-TEN05-002-S03 (file `backend/apps/admin_api/presenters/test_api_key_presenter.py`); supporting tests without their own id carry story US-TEN05-002 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, file table row (no steps table for this method) |
| OWASP | A02 · AC-SEC-TEN-12-06 · The reply that carries the secret is `no-store`; the secret is sent over secure transport only |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-002-J02, TC-TEN05-002-P02, TC-TEN05-002-S03 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S03` of `AC-SEC-TEN-12-06` passes, and `@owasp A02 AC-SEC-TEN-12-06` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that. |

### ST-TEN05-002-BE-12 KeyAccessDependency

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/dependencies/key_access_dependency.py` (Extend) (new in slice A) |
| Classes and methods | KeyAccessDependency: `require_write` |
| What to do | Extend the file named above. Tenant Admin 20001 only. A Viewer, a platform user or a refused session gets the standard error and `KeyAuditService.record_refused` writes the attempt.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | ST-TEN05-001-BE-14 (same file, created first); Reuse RolePermissionPolicy (EPIC-SEC-01); stand-in until it exists: Permission table in the test fake |
| Test first | TC-TEN05-002-S01 (file `backend/apps/admin_api/dependencies/test_key_access_dependency.py`); supporting tests without their own id carry story US-TEN05-002 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, file table row (no steps table for this method) |
| OWASP | A01 · AC-SEC-TEN-12-01 · Viewer cannot create or revoke even by calling the API; the refusal is recorded |
| Prevention checks | Branch table (answer class -> test id): 403 FORBIDDEN -> TC-TEN05-002-S01; 403 FORBIDDEN -> TC-TEN05-002-S04; 503 SERVICE_UNAVAILABLE and late call: refused with the standard body -> supporting test. Other prevention rows: not applicable to this card. |
| Done when | tests TC-TEN05-002-S01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S01` of `AC-SEC-TEN-12-01` passes, and `@owasp A01 AC-SEC-TEN-12-01` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that. |

### ST-TEN05-002-BE-13 keys_router

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/routers/workspace/keys_router.py` (Extend) |
| Classes and methods | keys_router: `create_key` |
| What to do | Extend the file named above. Reads the `Idempotency-Key` header, one `KeyService.create` call, returns 201.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7).<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | ST-TEN05-001-BE-15 (same file, created first) |
| Test first | All cases: TC-TEN05-002-J01, TC-TEN05-002-P01, TC-TEN05-002-J02, TC-TEN05-002-P02, TC-TEN05-002-J03, TC-TEN05-002-P03, TC-TEN05-002-J04, TC-TEN05-002-P04, TC-TEN05-002-S01, TC-TEN05-002-S02, TC-TEN05-002-S03, TC-TEN05-002-S04, TC-TEN05-002-S05, TC-TEN05-002-S06, TC-TEN05-002-S07; contract checks TC-TEN05-002-C01. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `backend/tests/e2e/`, security cases (S) in `backend/tests/security/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, file table row (no steps table for this method) |
| Prevention checks | Identifiers in the path: none in the path (tenant from the session or the key); `limit` and `cursor` in the query are checked by the shared pipe; the shared pipe refuses a bad one with VALIDATION_ERROR (NOT_FOUND for an unknown or foreign id); the route is added to the hostile-input sweep and to the company-scope manifest. Other prevention rows: not applicable to this card. |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the results are saved under `test-results/`. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN05-002-BE-01 | TEN05-002-AC02 | TC-TEN05-002-J02, TC-TEN05-002-P02 | `backend/libs/api_keys/policies/key_format_policy.py` | 6.2 Slice B |
| ST-TEN05-002-BE-02 | TEN05-002-AC02, TEN05-002-AC06, TEN05-002-AC08 | TC-TEN05-002-J02, TC-TEN05-002-P02, TC-TEN05-002-S02, TC-TEN05-002-S04 | `backend/libs/api_keys/services/key_secret_service.py` | 6.2 Slice B |
| ST-TEN05-002-BE-03 | TEN05-002-AC01, TEN05-002-AC04, TEN05-002-AC10 | TC-TEN05-002-J01, TC-TEN05-002-J04, TC-TEN05-002-P01, TC-TEN05-002-P04, TC-TEN05-002-S06 | `backend/libs/api_keys/policies/key_name_policy.py` | 6.2 Slice B |
| ST-TEN05-002-BE-04 | TEN05-002-AC01, TEN05-002-AC10 | TC-TEN05-002-J01, TC-TEN05-002-P01, TC-TEN05-002-S06 | `backend/libs/api_keys/policies/key_limit_policy.py` | 6.2 Slice B |
| ST-TEN05-002-BE-05 | TEN05-002-AC01, TEN05-002-AC04 | TC-TEN05-002-J01, TC-TEN05-002-J04, TC-TEN05-002-P01, TC-TEN05-002-P04 | `backend/libs/api_keys/errors/invalid_key_field_exception.py` | 6.2 Slice B |
| ST-TEN05-002-BE-06 | - | - | `backend/libs/api_keys/errors/key_limit_reached_exception.py` | 6.2 Slice B |
| ST-TEN05-002-BE-07 | TEN05-002-AC06, TEN05-002-AC11 | TC-TEN05-002-S02, TC-TEN05-002-S07 | `backend/libs/api_keys/services/key_audit_service.py` | 6.2 Slice B |
| ST-TEN05-002-BE-08 | TEN05-002-AC02, TEN05-002-AC03, TEN05-002-AC09 | TC-TEN05-002-J02, TC-TEN05-002-J03, TC-TEN05-002-P02, TC-TEN05-002-P03, TC-TEN05-002-S05 | `backend/libs/api_keys/services/key_service.py` | 6.2 Slice B |
| ST-TEN05-002-BE-09 | TEN05-002-AC01, TEN05-002-AC10 | TC-TEN05-002-J01, TC-TEN05-002-P01, TC-TEN05-002-S06 | `backend/apps/admin_api/schemas/workspace/create_key_request_schema.py` | 6.2 Slice B |
| ST-TEN05-002-BE-10 | TEN05-002-AC02, TEN05-002-AC03 | TC-TEN05-002-J02, TC-TEN05-002-J03, TC-TEN05-002-P02, TC-TEN05-002-P03 | `backend/apps/admin_api/schemas/workspace/created_key_response_schema.py` | 6.2 Slice B |
| ST-TEN05-002-BE-11 | TEN05-002-AC02, TEN05-002-AC07 | TC-TEN05-002-J02, TC-TEN05-002-P02, TC-TEN05-002-S03 | `backend/apps/admin_api/presenters/api_key_presenter.py` | 6.2 Slice B |
| ST-TEN05-002-BE-12 | TEN05-002-AC05 | TC-TEN05-002-S01 | `backend/apps/admin_api/dependencies/key_access_dependency.py` | 6.2 Slice B |
| ST-TEN05-002-BE-13 | TEN05-002-AC02 | TC-TEN05-002-J02, TC-TEN05-002-P02 | `backend/apps/admin_api/routers/workspace/keys_router.py` | 6.2 Slice B |

## 7. Rules for the developer

- Start each card from the copied pseudo-code of the LLD steps table named in the card (pass 2 files, when they exist); until then build from the numbered steps in the card.
- Test first: write the cases of section 2 from the test-pack card, see them fail, then write the code.
- Update the LLD with the code in the same change (class, method and file names must match).
- Status values of a class: pseudo -> elaborated -> built. A control class is not built until its security test passes.
- No secret, key, password or token in a log, an audit entry, an error body or a test report.
- Reuse the platform classes named in the cards (EPIC-SEC-01); never write a second copy. Stand-ins are used only in tests and local wiring.
- One owner per class and route: where this document and the LLD differ, the decision register applies.

## 8. Open points

| No. | Open point | Suggested answer | Decision made |
|---|---|---|---|
| B-01 | Key format: page `fdk_`, HLD `key_id.secret`, Annex D.7 `sk_live_` and `sk_test_` | One format in `KeyFormatPolicy`: `<key_id>.<secret>`, key id with a live or test marker; update the page | Open |
| B-04 | Name rules, maximum keys, secret length | Name 3 to 60 characters unique per tenant, 50 keys, secret of 32 characters | Open |
| DR-05 | ST-TEN05-002-BE-02: the LLD says secure token helper (suggested name) | Written as the register says (DR-05): `SecureTokenService` of EPIC-SEC-01. | Decided: the register applies (5 Dec 2026) |
| T-2 | Some security criteria of this story are built in cards of another story (for example the Viewer guard in ST-TEN05-002-BE-12) | The cards of this story that call the control carry an OWASP row marked 'wired here'; the control card keeps the main row. | Open |
| P-1 | Pseudo-code (pass 2 of the LLD) does not exist yet | Cards point to the LLD steps tables; add the pseudo-code file path to each card when pass 2 is accepted. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of the story, written from the LLD v0.1 and the decision register. | Deepmindz |
