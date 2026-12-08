# Sub-tasks US-API05-002 Key sign-in: tenant and scope from the key, revoke within 60 seconds (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As a Tenant Admin I want every device call tied to my tenant by its key alone, so that a call can never reach another tenant's data.

| Item | Value |
|---|---|
| Story | US-API05-002 Key sign-in: tenant and scope from the key, revoke within 60 seconds |
| Epic | EPIC-API-05 REST contract and terminal link |
| Story type | BE (back end; no screen) |
| Built from | LLD EPIC-API-05 v0.1 (slices B), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | C-API05-02 |
| Sub-tasks | 3 (ST-API05-002-BE-01 to ST-API05-002-BE-03) |
| Criteria | 6 (1 functional, 5 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API05-002-BE-01**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API05-002-01 | AC-API-05-02 | Given a valid `X-API-Key: <key_id>.<secret>`, when a listed call is made, then the tenant and the scope (`device` or `admin`) come from the key and the call is processed for that tenant only. | `TC-API05-002-J01`, `TC-API05-002-P01` | ST-API05-002-BE-01 |
| SC-API05-002-02 | AC-SEC-API-05-01 (security) | Given any listed route called with no key, a wrong key or a revoked key, when the call is made, then 401 with the standard error, no work done, a security-log entry written; only the written public routes (health) need no key. | `TC-API05-002-S01` | ST-API05-002-BE-01 |
| SC-API05-002-03 | AC-SEC-API-05-02 (security) | Given a body, path or query that names another tenant, or an employee id or key id of another tenant, when the call is made, then the tenant comes from the key only; the record is not found (`NOT_FOUND`) and nothing of the other tenant is shown or changed. | `TC-API05-002-S02` | ST-API05-002-BE-02 |
| SC-API05-002-04 | AC-SEC-API-05-04 (security) | Given a key just revoked, when it is used within 60 seconds and after, then it is refused at once on revoke (cache cleared) and in any case within 60 seconds; the stored value is a hash and the secret was shown once. | `TC-API05-002-S03` | ST-API05-002-BE-01 |
| SC-API05-002-05 | AC-SEC-API-05-12 (security) | Given any call (accepted or refused), when the logs are read, then an entry exists with request id, tenant, key id (not the secret), route, outcome and time; failed key checks are logged. | `TC-API05-002-S04` | ST-API05-002-BE-03 |
| SC-API05-002-06 | AC-SEC-API-05-13 (security) | Given the key cache or database check fails, when a call is made, then the call is refused (never allowed by default); limits and challenge values fail closed for the burst tier. | `TC-API05-002-S05` | ST-API05-002-BE-01 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API05-02 | `TC-API05-002-C02` | `backend/tests/api/test_contract_headers.py` | ST-API05-002-BE-01 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-05 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| Reuse `ApiKeyAuthenticationService.authenticate` (EPIC-SEC-01) | ST-API05-002-BE-01 | build it in its own epic first, or use the stand-in below |
| Reuse `ApiKeyDependency` as built in EPIC-SEC-01 | ST-API05-002-BE-01 | build it in its own epic first, or use the stand-in below |
| Reuse `AuditService.record` (EPIC-SEC-01) | ST-API05-002-BE-03 | build it in its own epic first, or use the stand-in below |
| Reuse `KeyCacheService` (EPIC-TEN-05, per DR-05) | ST-API05-002-BE-01 | build it in its own epic first, or use the stand-in below |
| Reuse `KeyVerificationService` (EPIC-TEN-05, per DR-05) | ST-API05-002-BE-01 | build it in its own epic first, or use the stand-in below |
| Reuse `LogMaskingService.filter` (EPIC-SEC-01) | ST-API05-002-BE-03 | build it in its own epic first, or use the stand-in below |
| Reuse `TenantDependency` as built in EPIC-SEC-01 | ST-API05-002-BE-02 | build it in its own epic first, or use the stand-in below |
| Reuse `TenantScopeService.scope_for` (EPIC-SEC-01) | ST-API05-002-BE-02 | build it in its own epic first, or use the stand-in below |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Key guard, tenant filter, rate limit, body cap, request id, exception handler, validator, image check, repeat protection, log filter, audit, outside-call client, pipeline gates | EPIC-SEC-01 | fakes in `tests/api/support` |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API05-002-BE-01 | `TC-API05-002-C02`, `TC-API05-002-J01`, `TC-API05-002-P01`, `TC-API05-002-S01`, `TC-API05-002-S02`, `TC-API05-002-S03`, `TC-API05-002-S04`, `TC-API05-002-S05` (the full list of the story) | dependency `api_key_dependency.py` (ApiKeyDependency) |
| 2 | ST-API05-002-BE-02 | `TC-API05-002-S02` | dependency `tenant_dependency.py` (TenantDependency) |
| 3 | ST-API05-002-BE-03 | `TC-API05-002-S04` | middleware `call_log_middleware.py` (CallLogMiddleware) |

## 5. The sub-tasks

### ST-API05-002-BE-01 ApiKeyDependency (dependency, reuse)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/dependencies/api_key_dependency.py` (Reuse (EPIC-SEC-01)) |
| Classes and methods | `ApiKeyDependency`: `__call__` |
| What to do | This is a platform class built in EPIC-SEC-01: call it, do not rebuild it. The card binds it here and tests only the behaviour of this story.<br>**`ApiKeyDependency.__call__`**<br>1. Read `X-API-Key` (`<key_id>.<secret>`); never from the path or query.<br>2. Control (A07, A01, AC-SEC-API-05-01): `ApiKeyAuthenticationService.authenticate` looks the key up in the cache, then the database; no key, wrong key or revoked key gives 401 `UNAUTHORIZED` and no further work.<br>3. Control (A07, AC-SEC-API-05-04): `KeyService.hash_secret` and `KeyVerificationService.verify` compare the secret hash in constant time; revoke clears the cache entry with `KeyCacheService.invalidate`, so a revoked key is refused at once and in any case within 60 seconds.<br>4. Control (A04, AC-SEC-API-05-13): if both the cache and the database fail, raise 503 `SERVICE_UNAVAILABLE`; never allow by default.<br>5. Put tenant, scope and `is_test` in the request context.<br>Per DR-05 the key classes (`KeyService`, `KeyVerificationService`, `KeyCacheService`) are owned by EPIC-TEN-05; call them, do not copy them. |
| Depends on | Reuse `ApiKeyAuthenticationService.authenticate` (EPIC-SEC-01); Reuse `KeyVerificationService` (EPIC-TEN-05, per DR-05); Reuse `KeyCacheService` (EPIC-TEN-05, per DR-05); Reuse `ApiKeyDependency` as built in EPIC-SEC-01; this card writes the story's tests first |
| Test first | `TC-API05-002-C02` in `backend/tests/api/test_contract_headers.py`; `TC-API05-002-J01` in `backend/apps/recognition_api/dependencies/test_api_key_dependency.py`; `TC-API05-002-P01` in `backend/tests/api/test_contract_headers.py`; `TC-API05-002-S01` in `backend/tests/security/test_contract_security.py`; `TC-API05-002-S02` in `backend/tests/security/test_contract_security.py`; `TC-API05-002-S03` in `backend/tests/security/test_contract_security.py`; `TC-API05-002-S04` in `backend/tests/security/test_contract_security.py`; `TC-API05-002-S05` in `backend/tests/security/test_contract_security.py`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 slice B, steps table |
| OWASP | A01 · AC-SEC-API-05-01 · Any call with no key, a wrong key or a revoked key gets 401, does no work and is logged; A02 · AC-SEC-API-05-04 · Key secret stored as a hash and shown once; a revoked key is refused at once; A04 · AC-SEC-API-05-13 · If the key cache and the database both fail, the call is refused (503), never allowed; A07 · AC-SEC-API-05-04 · Key header sign-in; revoke clears the cache so a revoked key is refused within 60 seconds |
| Prevention checks | Branch table: 401 (no key, wrong key, revoked key), 503 (cache and database both fail), late call after revoke, each with its own case (ids under Test first); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S01/S03/S05 of AC-SEC-API-05-01, AC-SEC-API-05-04, AC-SEC-API-05-13 passes, and `@owasp A01 AC-SEC-API-05-01` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the register rule DR-05 is applied; class under 250 lines, method under 30 |

### ST-API05-002-BE-02 TenantDependency (dependency, reuse)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/dependencies/tenant_dependency.py` (Reuse (EPIC-SEC-01)) |
| Classes and methods | `TenantDependency`: `__call__` |
| What to do | This is a platform class built in EPIC-SEC-01: call it, do not rebuild it. The card binds it here and tests only the behaviour of this story.<br>**`TenantDependency.__call__`**<br>1. Control (A01, AC-SEC-API-05-02): take the tenant from the key context only; `TenantScopeService.scope_for` is the only source for repositories.<br>2. A tenant, employee id or key id named in a body, path or query is never used as the tenant; a record of another tenant gives `NOT_FOUND`. |
| Depends on | Reuse `TenantScopeService.scope_for` (EPIC-SEC-01); Reuse `TenantDependency` as built in EPIC-SEC-01; ST-API05-002-BE-01 (the story's tests are written first) |
| Test first | `TC-API05-002-S02` in `backend/tests/security/test_contract_security.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 slice B, steps table |
| OWASP | A01 · AC-SEC-API-05-02 · The tenant comes from the key only; another tenant's record gives NOT_FOUND |
| Prevention checks | Branch table: 404 NOT_FOUND for a record of another tenant, each with its own case (ids under Test first); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S02 of AC-SEC-API-05-02 passes, and `@owasp A01 AC-SEC-API-05-02` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-002-BE-03 CallLogMiddleware (middleware, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/middleware/call_log_middleware.py` (New) |
| Classes and methods | `CallLogMiddleware`: `dispatch`, `_entry` |
| What to do | **`CallLogMiddleware.dispatch`**<br>1. Call the next layer and measure the outcome.<br>2. `_entry`: build the entry: request id, tenant (if known), key id (not the secret), route template, status, outcome, time. Control (A09, AC-SEC-API-05-12).<br>3. Failed key checks are written as security events through `AuditService.record`.<br>4. `LogMaskingService.filter` is applied; nothing from the body is logged. |
| Depends on | Reuse `LogMaskingService.filter` (EPIC-SEC-01); Reuse `AuditService.record` (EPIC-SEC-01); ST-API05-002-BE-01 (the story's tests are written first) |
| Test first | `TC-API05-002-S04` in `backend/tests/security/test_contract_security.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 slice B, steps table |
| OWASP | A09 · AC-SEC-API-05-12 · Every call (accepted or refused) leaves an entry: request id, tenant, key id (not the secret), route, outcome, time |
| Prevention checks | Branch table: accepted, 401, 403, 413, 429, 503 each leave one entry, each with its own case (ids under Test first); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S04 of AC-SEC-API-05-12 passes, and `@owasp A09 AC-SEC-API-05-12` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API05-002-BE-01 | AC-API-05-02, AC-SEC-API-05-01, AC-SEC-API-05-04, AC-SEC-API-05-13 | TC-API05-002-C02, TC-API05-002-J01, TC-API05-002-P01, TC-API05-002-S01, TC-API05-002-S02, TC-API05-002-S03, TC-API05-002-S04, TC-API05-002-S05 | `backend/apps/recognition_api/dependencies/api_key_dependency.py` | 6.2 slice B |
| ST-API05-002-BE-02 | AC-SEC-API-05-02 | TC-API05-002-S02 | `backend/apps/recognition_api/dependencies/tenant_dependency.py` | 6.2 slice B |
| ST-API05-002-BE-03 | AC-SEC-API-05-12 | TC-API05-002-S04 | `backend/apps/recognition_api/middleware/call_log_middleware.py` | 6.2 slice B |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD steps; when pass 2 of the LLD exists the card gains the file path, and `@status` moves pseudo -> elaborated -> built.
- Test first: write the failing test of the card from the criterion's Given / When / Then, then the code, then run it green.
- Reuse the platform classes of EPIC-SEC-01 (and the owners named by the decision register); never build a copy.
- Limits: 250 lines a class, 30 lines a method; one job per class; the router stays thin.
- Update the LLD with the code when a file, class or method changes; the sub-task id never changes.
- No secret, key, image, template or token in a log line, a reply or a test fixture; use test values only.
- A control card is not marked built until its security test passes and `@owasp <code> <criterion>` is in the class block.

## 8. Open points

| # | Question | Suggested answer | Decision made |
|---|---|---|---|
| 1 | ST-API05-002-BE-01: the register DR-05 differs from the LLD. LLD says: names the key classes as EPIC-SEC-01 classes. | Follow the register: `KeyService`, `KeyVerificationService`, `KeyCacheService` are owned by EPIC-TEN-05 (EPIC-SEC-01 supplies only `SecureTokenService`). | Decided (DR-05) |
| 2 | Method names of the platform classes (`authenticate`, `hit`, `invalidate`, `record`, `mask`) (LLD point 22) | {blue}Align this LLD with the LLD of EPIC-SEC-01 when it is published.{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
