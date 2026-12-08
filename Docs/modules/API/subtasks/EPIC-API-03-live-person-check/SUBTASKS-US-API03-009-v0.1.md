# Sub-tasks US-API03-009 Integrator developer is refused unless the key, scope and tenant are right

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this story has no screen.

## 1. Purpose and status

As an integrator developer, I want the liveness and challenge routes to accept only a valid device key of an active tenant and to keep every challenge and result inside that tenant, so that tenants stay apart.

This document breaks the story into sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are never changed here. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API03-009 Integrator developer is refused unless the key, scope and tenant are right |
| Epic | EPIC-API-03 Live-person check |
| Story type | BE (back end) |
| Built from | LLD-EPIC-API-03-live-person-check-v0.1.md (sections 6, 7a, 8, 10); stories.json v0.1; epic.json v0.1; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01..DR-22; the register wins where it differs) |
| Contracts | owns: none; uses: C-API03-01, C-API03-02 |
| Sub-tasks | 5 (`ST-API03-009-BE-01` to `ST-API03-009-BE-05`) |
| Test cases | 6 (C, S) |
| Test-pack card | `ST-API03-009-BE-01` closes the story's tests |
| Version | v0.1, 5 Dec 2026, draft (pass 1: pseudo-code does not exist yet; it comes in pass 2 of the LLD) |

## 2. Acceptance criteria and tests

Test case id form: `TC-API03-009-<letter><nn>`. Letters: J unit test (pytest, beside the code), P API test (pytest with httpx), E journey (pytest with httpx, DR-19: no Playwright in an API-only epic), C contract test, S security test. Security criteria are counted apart: S01, S02, ... The J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API03-009-01 | AC-SEC-API-03-01 | the server answers 401 UNAUTHORIZED with the standard failure body, no image is processed, and writes a security-log entry; a key that is revoked is refused within 60 seconds and at once when the revoke call returns. | `TC-API03-009-S01` security (pytest) | `ST-API03-009-BE-01` |
| AC-US-API03-009-02 | AC-SEC-API-03-02 | the server answers 403 FORBIDDEN, no image is processed and the refusal is logged; the check is done on the route itself, not only by the caller's software. | `TC-API03-009-S02` security (pytest) | `ST-API03-009-BE-02` |
| AC-US-API03-009-03 | AC-SEC-API-03-03 | the tenant is taken from the key only, the challenge and the result belong to that tenant's key only, and nothing of tenant B is read, changed or described in the reply. | `TC-API03-009-S03` security (pytest) | `ST-API03-009-BE-03` |
| AC-US-API03-009-04 | AC-SEC-API-03-12 | the calls are limited, the reply does not say whether the key ID exists, and an alert goes to the operations list. | `TC-API03-009-S04` security (pytest) | `ST-API03-009-BE-04`, `ST-API03-009-BE-05` |
| Contract of the story | C-API03-01, C-API03-02 | Reply and errors match the OpenAPI file | `TC-API03-009-C01` contract (pytest) | `ST-API03-001-BE-09` |
| Contract of the story | C-API03-01, C-API03-02 | Reply and errors match the OpenAPI file | `TC-API03-009-C02` contract (pytest) | `ST-API03-001-BE-09` |

Each security criterion is tested by one S case and is made true by the cards that carry an OWASP row.

## 3. What must exist first

The LLD reserves no foundation id with story number 000 for this epic. The thin foundation of slice 6.0 is reserved under story numbers (see the LLD file tables); the cards of this story need the items below. Platform classes are reused, never rebuilt.

| Needed | From | Why this story needs it |
|---|---|---|
| Reuse ApiKeyAuthenticationService (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse KeyVerificationService, KeyCacheService (EPIC-TEN-05, per DR-05) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse RolePermissionPolicy (EPIC-SEC-01; method suggested) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse TenantScopeService (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse RateLimitService (EPIC-SEC-01; method suggested) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse AuditService (EPIC-SEC-01; method suggested) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |

## 4. Work order (test first)

Step 1 writes every test case of the story as a failing placeholder from the criteria (the test-pack card). Every later card starts by making its own tests real, then writes the code. The test-pack card is closed last, when all cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-API03-009-BE-01` | all test cases of the story: TC-API03-009-C01, TC-API03-009-C02, TC-API03-009-S01, TC-API03-009-S02, TC-API03-009-S03, TC-API03-009-S04 | no production code yet: placeholders only |
| 2 | `ST-API03-009-BE-01` | `TC-API03-009-S01` | ApiKeyAuthenticationService.authenticate |
| 3 | `ST-API03-009-BE-02` | `TC-API03-009-S02` | RolePermissionPolicy.allow_key_scope |
| 4 | `ST-API03-009-BE-03` | `TC-API03-009-S03` | TenantScopeService.scope_for_key |
| 5 | `ST-API03-009-BE-04` | `TC-API03-009-S04` | RateLimitService.check_failed_auth |
| 6 | `ST-API03-009-BE-05` | `TC-API03-009-S04` | AuditService.record_security_event |

## 5. The sub-tasks

### ST-API03-009-BE-01 Wire the key guard on both routes

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (reuse). Built by: backend/libs/access/services/api_key_authentication_service.py (EPIC-SEC-01). Wired in: api_key_dependency.require_api_key on both routers. Action: reuse and wire |
| Classes and methods | ApiKeyAuthenticationService.authenticate |
| What to do | Reuse `ApiKeyAuthenticationService.authenticate` (backend/libs/access/services/api_key_authentication_service.py (EPIC-SEC-01)). Do not rebuild it. Call it where the LLD says: api_key_dependency.require_api_key on both routers. Write the test that proves the behaviour: No key, unknown key, revoked key or a console cookie is refused 401 with the same body; Key lookup compares a hash in constant time; unknown, revoked and malformed keys get one identical reply.<br>**Register DR-05:** key lookup and verification (`KeyVerificationService`, `KeyCacheService`) belong to EPIC-TEN-05; EPIC-SEC-01 supplies only `SecureTokenService`; the guard calls the TEN-05 classes. |
| Depends on | Reuse ApiKeyAuthenticationService (EPIC-SEC-01); Reuse KeyVerificationService, KeyCacheService (EPIC-TEN-05, per DR-05) |
| Test first | Write first, from the criteria, as failing placeholders: `TC-API03-009-C01`, `TC-API03-009-C02`, `TC-API03-009-S01`, `TC-API03-009-S02`, `TC-API03-009-S03`, `TC-API03-009-S04`. Files: S cases in {blue}`backend/tests/security/test_liveness_controls.py` (Suggested file: the LLD reserves no security test file for this story){/blue}, saved under `test-results/security/`; C case in `backend/tests/api/test_liveness_contract.py` (ST-API03-001-BE-09). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| OWASP | A01 · AC-SEC-API-03-01 · No key, unknown key, revoked key or a console cookie is refused 401 with the same body<br>A07 · AC-SEC-API-03-01 · Key lookup compares a hash in constant time; unknown, revoked and malformed keys get one identical reply |
| Done when | every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); the security test S01 of AC-SEC-API-03-01 passes, and `@owasp A01 AC-SEC-API-03-01`; `@owasp A07 AC-SEC-API-03-01` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Branch table: no key, unknown key, revoked key, console cookie only (401, one identical body); scope wrong (403, see 009-BE-02); a key revoked just now (within 60 seconds); an error inside the key lookup (refuse, never allow). Each has a test: TC-API03-009-S01 and TC-API03-016-S01. Late call: a call that arrives after revoke is refused. Others: not applicable. |

### ST-API03-009-BE-02 Wire the scope check on the route

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (reuse). Built by: backend/libs/access/policies/ (EPIC-SEC-01; method suggested). Wired in: api_key_dependency.require_api_key(scope=liveness or challenge). Action: reuse and wire |
| Classes and methods | RolePermissionPolicy.allow_key_scope |
| What to do | Reuse `RolePermissionPolicy.allow_key_scope` (backend/libs/access/policies/ (EPIC-SEC-01; method suggested)). Do not rebuild it. Call it where the LLD says: api_key_dependency.require_api_key(scope=liveness or challenge). Write the test that proves the behaviour: A key whose scope does not allow the route is refused 403 on the route itself. |
| Depends on | Reuse RolePermissionPolicy (EPIC-SEC-01; method suggested) |
| Test first | `TC-API03-009-S02` (AC-US-API03-009-02). Written in the files named by the test-pack card `ST-API03-009-BE-01` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| OWASP | A01 · AC-SEC-API-03-02 · A key whose scope does not allow the route is refused 403 on the route itself |
| Done when | the cases TC-API03-009-S02 pass; the security test S02 of AC-SEC-API-03-02 passes, and `@owasp A01 AC-SEC-API-03-02` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Branch table: scope of the key does not allow the route: 403 on the route itself. Test: TC-API03-009-S02, TC-API03-016-S02. Others: not applicable. |

### ST-API03-009-BE-03 Wire the tenant scope from the key

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (reuse). Built by: backend/libs/access/services/tenant_scope_service.py (EPIC-SEC-01). Wired in: tenant_dependency.require_tenant. Action: reuse and wire |
| Classes and methods | TenantScopeService.scope_for_key |
| What to do | Reuse `TenantScopeService.scope_for_key` (backend/libs/access/services/tenant_scope_service.py (EPIC-SEC-01)). Do not rebuild it. Call it where the LLD says: tenant_dependency.require_tenant. Write the test that proves the behaviour: The tenant comes from the key only. |
| Depends on | Reuse TenantScopeService (EPIC-SEC-01) |
| Test first | `TC-API03-009-S03` (AC-US-API03-009-03). Written in the files named by the test-pack card `ST-API03-009-BE-01` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| OWASP | A01 · AC-SEC-API-03-03 · The tenant comes from the key only |
| Done when | the cases TC-API03-009-S03 pass; the security test S03 of AC-SEC-API-03-03 passes, and `@owasp A01 AC-SEC-API-03-03` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Company-scope check: a tenant name, group or ID of tenant B in the body is ignored; test TC-API03-009-S03 and TC-API03-016-S03. Others: not applicable. |

### ST-API03-009-BE-04 Wire the failed-key limit

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (reuse). Built by: backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01; method suggested). Wired in: api_key_dependency.require_api_key. Action: reuse and wire |
| Classes and methods | RateLimitService.check_failed_auth |
| What to do | Reuse `RateLimitService.check_failed_auth` (backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01; method suggested)). Do not rebuild it. Call it where the LLD says: api_key_dependency.require_api_key. Write the test that proves the behaviour: Repeated wrong keys are limited and alerted; the reply never says whether the key id exists; revoked key refused within 60 seconds.<br>**Per DR-15:** the device API falls back to an in-process counter when Redis is down; the reply never says whether a key id exists. |
| Depends on | Reuse RateLimitService (EPIC-SEC-01; method suggested) |
| Test first | `TC-API03-009-S04` (AC-US-API03-009-04). Written in the files named by the test-pack card `ST-API03-009-BE-01` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| OWASP | A07 · AC-SEC-API-03-12 · Repeated wrong keys are limited and alerted; the reply never says whether the key id exists; revoked key refused within 60 seconds |
| Done when | the cases TC-API03-009-S04 pass; the security test S04 of AC-SEC-API-03-12 passes, and `@owasp A07 AC-SEC-API-03-12` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Branch table: repeated wrong keys are limited (429) and alerted; the reply is the same for unknown and revoked keys. Test: TC-API03-009-S04, TC-API03-016-S04. |

### ST-API03-009-BE-05 Wire the security-log entry for refused keys

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (reuse). Built by: backend/libs/audit/services/audit_service.py (EPIC-SEC-01; method suggested). Wired in: api_key_dependency.require_api_key. Action: reuse and wire |
| Classes and methods | AuditService.record_security_event |
| What to do | Reuse `AuditService.record_security_event` (backend/libs/audit/services/audit_service.py (EPIC-SEC-01; method suggested)). Do not rebuild it. Call it where the LLD says: api_key_dependency.require_api_key. Write the test that proves the behaviour: Refused keys and scopes go to the security log and to the alert counter.<br>**Per DR-10:** audit writing belongs to EPIC-SEC-01 (`audit_log`, migration 0003). |
| Depends on | Reuse AuditService (EPIC-SEC-01; method suggested) |
| Test first | `TC-API03-009-S04` (AC-US-API03-009-04). Written in the files named by the test-pack card `ST-API03-009-BE-01` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| OWASP | A09 · AC-SEC-API-03-12 · Refused keys and scopes go to the security log and to the alert counter |
| Done when | the cases TC-API03-009-S04 pass; the security test S04 of AC-SEC-API-03-12 passes, and `@owasp A09 AC-SEC-API-03-12` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-API03-009-BE-01` | AC-US-API03-009-01 | TC-API03-009-S01 | ApiKeyAuthenticationService.authenticate | LLD 6.6 |
| `ST-API03-009-BE-02` | AC-US-API03-009-02 | TC-API03-009-S02 | RolePermissionPolicy.allow_key_scope | LLD 6.6 |
| `ST-API03-009-BE-03` | AC-US-API03-009-03 | TC-API03-009-S03 | TenantScopeService.scope_for_key | LLD 6.6 |
| `ST-API03-009-BE-04` | AC-US-API03-009-04 | TC-API03-009-S04 | RateLimitService.check_failed_auth | LLD 6.6 |
| `ST-API03-009-BE-05` | AC-US-API03-009-04 | TC-API03-009-S04 | AuditService.record_security_event | LLD 6.6 |

## 7. Rules for the developer

- Start from the pseudo-code once pass 2 exists: copy it into the class, then write the code. Until then use the numbered steps of the card (taken from the LLD).
- Test first: write the card's test cases from the test-pack card before the code. A test that cannot fail is not a test.
- Update the LLD with the code: if the real method differs from the LLD, change the LLD in the same pull request.
- Status values in the class block: `pseudo` -> `elaborated` -> `built`. Do not mark `built` before the card's Done when is true.
- No secrets in logs, replies or tests: no photo, key secret, token, threshold or model name. Images stay in memory.
- Reuse the platform classes of EPIC-SEC-01 and the classes of the other epics named in the cards. Do not write a second copy (DR-01).
- Stand-ins (fake gate, default policy reader) are bound only when `PIPELINE_STAND_INS=true`; the production profile refuses them (DR-17).
- Write "secure coding baseline" in comments and documents, and say only what the tests show.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | {blue}Register DR-05{/blue} on `ST-API03-009-BE-01`: the register says: key lookup and verification (`KeyVerificationService`, `KeyCacheService`) belong to EPIC-TEN-05; EPIC-SEC-01 supplies only `SecureTokenService`; the guard calls the TEN-05 classes. LLD says: `ApiKeyAuthenticationService` is an EPIC-SEC-01 class that does the key check. | {blue}Follow the register; the LLD is corrected in v0.2.{/blue} | - |
| 2 | Method names of the EPIC-SEC-01 classes are suggestions until its LLD is written. | {blue}Align the cards with the EPIC-SEC-01 LLD when it is published.{/blue} | - |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First sub-task document from LLD v0.1 (pass 1, no pseudo-code yet) and the decision register v0.1. |
