# Sub-tasks US-SEC01-020 Configuration and delivery: encrypted transport and storage - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-020 Configuration and delivery: encrypted transport and storage (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 4 (020-BE-01, 020-BE-02, 020-BE-03, 020-BE-04) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As Deepmindz operations I want plain HTTP to be redirected or refused, secure transport on database, cache and outside calls, and encryption at rest with keys in a key service.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-020-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-020-01 | AC-SEC-PLT-05 (security) | Given any request over plain HTTP, when it reaches the entry point, then it is redirected or refused; secure transport settings are on for the database, cache and outside calls. | TC-SEC01-020-S01 | `TC-SEC01-020-S01`: `backend/tests/security/test_transport.py`, `backend/tests/security/test_infrastructure_evidence.py` (ST-SEC01-020-BE-04): `test_plain_http_redirected_or_refused` | ST-SEC01-020-BE-02, ST-SEC01-020-BE-04 |
| AC-SEC01-020-02 | AC-SEC-PLT-06 (security) | Given stored business data and backups, when the storage settings are read, then encryption at rest is on and keys are held in a key service. | TC-SEC01-020-S02 | `TC-SEC01-020-S02`: `backend/tests/security/test_transport.py`, `backend/tests/security/test_infrastructure_evidence.py` (ST-SEC01-020-BE-04) (case names to be fixed from the criterion at pass 2) | ST-SEC01-020-BE-04 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-020-BE-04 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-020-BE-04: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-020-BE-04 | TC-SEC01-020-S01, TC-SEC01-020-S02 (all cases of the story, as placeholders) | `backend/tests/security/test_transport.py` |
| 2 | ST-SEC01-020-BE-01 | unit file `test_security_settings.py` | SecuritySettings |
| 3 | ST-SEC01-020-BE-02 | TC-SEC01-020-S01; unit file `test_transport_guard_service.py` | TransportGuardService |
| 4 | ST-SEC01-020-BE-03 | unit file `test_transport_guard_middleware.py` | TransportGuardMiddleware |

## 5. The sub-tasks

### ST-SEC01-020-BE-01 - SecuritySettings

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/config/security_settings.py` - New<br>`backend/config/__init__.py` - New<br>`backend/config/test_security_settings.py` - New (unit test beside the class) |
| Classes and methods | **SecuritySettings**: `from_environment()` typed settings (profile, TLS modes, CORS list, timings, limits, retention); no default secret; `.env.example` lists names only |
| What to do | 1. Write the unit test file `backend/config/test_security_settings.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/config/security_settings.py`; Create `backend/config/__init__.py`.<br>3. Build what the LLD names: SecuritySettings: `from_environment()` typed settings (profile, TLS modes, CORS list, timings, limits, retention); no default secret; `.env.example` lists names only.<br>4. Steps of `SecuritySettings.from_environment` (LLD 6.5): 1. **control:** Read typed values from the environment only (rule B12); no default secret, no default password; CORS origins are a list, never `*`<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/config/test_security_settings.py` (supporting, no TC id; carries US-SEC01-020 and the criterion).<br>`TC-SEC01-022-S02` (AC-SEC-PLT-29, story of the criterion owner) runs in the security suite |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 steps table (`SecuritySettings.from_environment`) |
| OWASP | {blue}A05 · AC-SEC-PLT-29 · Settings only from the environment through config/; no production value in the repository (SecuritySettings.from_environment){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-29` passes, and `@owasp A05 AC-SEC-PLT-29` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue} |


### ST-SEC01-020-BE-02 - TransportGuardService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/common/services/transport_guard_service.py` - New<br>`backend/libs/common/services/test_transport_guard_service.py` - New (unit test beside the class) |
| Classes and methods | **TransportGuardService**: `is_secure(scope, trusted_proxies)`; `redirect_target(url)` |
| What to do | 1. Write the unit test file `backend/libs/common/services/test_transport_guard_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/common/services/transport_guard_service.py`.<br>3. Build what the LLD names: TransportGuardService: `is_secure(scope, trusted_proxies)`; `redirect_target(url)`.<br>4. Steps of `TransportGuardService.is_secure` (LLD 6.5): 1. **control:** Trust `X-Forwarded-Proto` only from the listed proxies; in production a plain request is redirected (GET) or refused (other methods)<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-020-BE-01 (SecuritySettings) |
| Test first | Unit test beside the class: `backend/libs/common/services/test_transport_guard_service.py` (supporting, no TC id; carries US-SEC01-020 and the criterion).<br>`TC-SEC01-020-S01` (AC-SEC-PLT-05) in `backend/tests/security/test_transport.py`, `backend/tests/security/test_infrastructure_evidence.py` (card ST-SEC01-020-BE-04) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 steps table (`TransportGuardService.is_secure`) |
| OWASP | A02 · AC-SEC-PLT-05 · Plain HTTP is redirected or refused; secure link settings for database, cache and outside calls (TransportGuardService.is_secure) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-05` passes, and `@owasp A02 AC-SEC-PLT-05` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-020-BE-03 - TransportGuardMiddleware

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/middleware/transport_guard_middleware.py` - New<br>`backend/apps/admin_api/middleware/transport_guard_middleware.py` - New<br>`backend/apps/recognition_api/middleware/test_transport_guard_middleware.py` - New (unit test beside the class) |
| Classes and methods | **TransportGuardMiddleware**: `__call__(scope, receive, send)` refuses or redirects plain HTTP in production; one file in each app |
| What to do | 1. Write the unit test file `backend/apps/recognition_api/middleware/test_transport_guard_middleware.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/apps/recognition_api/middleware/transport_guard_middleware.py`; Create `backend/apps/admin_api/middleware/transport_guard_middleware.py`.<br>3. Build what the LLD names: TransportGuardMiddleware: `__call__(scope, receive, send)` refuses or redirects plain HTTP in production; one file in each app.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/apps/recognition_api/middleware/test_transport_guard_middleware.py` (supporting, no TC id; carries US-SEC01-020 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 500, network failure, late call; one supporting case each (see ST-SEC01-020-BE-04); {blue}test_<branch> names are Suggested{/blue} |


### ST-SEC01-020-BE-04 - TestTransport, InfrastructureEvidenceCheck

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_transport.py` - New<br>`backend/tests/security/test_infrastructure_evidence.py` - New<br>`docs/modules/SEC/evidence/infrastructure-evidence.json` - New |
| Classes and methods | **TestTransport**, **InfrastructureEvidenceCheck**: `test_plain_http_redirected_or_refused`; `verify(evidence)` encryption at rest on, key in key service, TLS minimum, AES-256 named (B-9) |
| What to do | 1. Create `backend/tests/security/test_transport.py`, `backend/tests/security/test_infrastructure_evidence.py`, `docs/modules/SEC/evidence/infrastructure-evidence.json`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`.<br>3. Steps of `InfrastructureEvidenceCheck.verify` (LLD 6.5): 1. **control:** Read `infrastructure-evidence.json` (storage encryption on, key in the key service, TLS minimum, algorithm AES-256) and fail when a field is missing or off |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-020-S01` (AC-SEC-PLT-05): `test_plain_http_redirected_or_refused`<br>`TC-SEC01-020-S02` (AC-SEC-PLT-06): see Classes and methods<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 steps table (`InfrastructureEvidenceCheck.verify`) |
| OWASP | A02 · AC-SEC-PLT-06 · Encryption at rest is on and keys sit in a key service (evidence check) (InfrastructureEvidenceCheck.verify) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-020-S01, TC-SEC01-020-S02; the security test `S02` of `AC-SEC-PLT-06` passes, and `@owasp A02 AC-SEC-PLT-06` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-020-BE-01 | - | - | `backend/config/security_settings.py` | EPIC-SEC-01 LLD 6.5 |
| ST-SEC01-020-BE-02 | AC-SEC01-020-01 | TC-SEC01-020-S01 | `backend/libs/common/services/transport_guard_service.py` | EPIC-SEC-01 LLD 6.5 |
| ST-SEC01-020-BE-03 | - | - | `backend/apps/recognition_api/middleware/transport_guard_middleware.py` | EPIC-SEC-01 LLD 6.5 |
| ST-SEC01-020-BE-04 | AC-SEC01-020-01, AC-SEC01-020-02 | TC-SEC01-020-S01, TC-SEC01-020-S02 | `backend/tests/security/test_transport.py` | EPIC-SEC-01 LLD 6.5 |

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
| 1 | TBD-SEC01-B7: TLS minimum (Appendix B B-7) | {blue}Use the Suggested stand-in of the LLD (section 8); change by setting only{/blue} | Open |
| 2 | LLD point 10: TLS 1.2 or higher against 1.3 (B-7, FR-044.2) | {blue}Edge minimum 1.2 with 1.3 preferred; align the FRD wording; app code cannot enforce the version, the evidence check does{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
