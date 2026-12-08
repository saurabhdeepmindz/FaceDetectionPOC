# Sub-tasks US-API09-007 Key scope and test keys are enforced - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API09-007 Key scope and test keys are enforced (BE) |
| Epic | EPIC-API-09 Non-functional requirements and acceptance |
| Built from | `LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 3 (007-BE-01, 007-BE-02, 007-BE-03) |
| Cards changed by the register | 1 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As an integrator developer I want a device-scope key to be refused on administrator routes and a test key never to reach live data so that each key can do only what it was made for.

## 2. Acceptance criteria and tests

Test case ids: `TC-API09-007-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-API09-007-01 | AC-SEC-API-09-05 (security) | Key scope is enforced. Given a device-scope key, when it calls an administrator-scope route (key management), then the server refuses with `FORBIDDEN` and logs it. | TC-API09-007-S01 | `TC-API09-007-S01`: `backend/tests/security/test_key_scope_and_sandbox_security.py` (ST-API09-007-BE-03): `test_device_key_on_key_management_forbidden_and_logged` | ST-API09-007-BE-03 |
| AC-API09-007-02 | AC-SEC-API-09-06 (security) | Test keys never reach live data. Given a sandbox key (`sk_test_...`), when it is used against live data, then it is refused; a live key (`sk_live_...`) does not work in the sandbox. | TC-API09-007-S02 | `TC-API09-007-S02`: `backend/tests/security/test_key_scope_and_sandbox_security.py` (ST-API09-007-BE-03): `test_test_key_never_reaches_live_data` | ST-API09-007-BE-03 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) | Platform or another epic; reused, not rebuilt | ST-API09-007-BE-02, ST-API09-007-BE-03 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-API09-007-BE-03: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API09-007-BE-03 | TC-API09-007-S01, TC-API09-007-S02 (all cases of the story, as placeholders) | `backend/tests/security/test_key_scope_and_sandbox_security.py` |
| 2 | ST-API09-007-BE-01 | - | `backend/libs/api_keys/services/test_key_scope_check.py` (tests only) |
| 3 | ST-API09-007-BE-02 | - | `backend/tests/api/test_key_scope_and_sandbox.py` (tests only) |

## 5. The sub-tasks

### ST-API09-007-BE-01 - TestKeyScopeCheck

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/services/test_key_scope_check.py` - New |
| Classes and methods | `TestKeyScopeCheck`: `test_device_scope_refused_on_admin_route` |
| What to do | 1. Create `backend/libs/api_keys/services/test_key_scope_check.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | none inside this epic; skeleton files only |
| Test first | This card holds the tests; write them first. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-007-BE-02 - TestKeyScopeAndSandbox

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_key_scope_and_sandbox.py` - New |
| Classes and methods | `TestKeyScopeAndSandbox`: `test_scope_and_sandbox_over_routes` |
| What to do | 1. Create `backend/tests/api/test_key_scope_and_sandbox.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-007-BE-03 - TestKeyScopeAndSandboxSecurity

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_key_scope_and_sandbox_security.py` - New |
| Classes and methods | `TestKeyScopeAndSandboxSecurity`: `test_device_key_on_key_management_forbidden_and_logged`, `test_test_key_never_reaches_live_data` |
| What to do | 1. Create `backend/tests/security/test_key_scope_and_sandbox_security.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`.<br>3. **Register DR-05:** `KeyVerificationService` is owned by EPIC-TEN-05; `ApiKeyAuthenticationService` by EPIC-SEC-01. This card tests both from outside. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-007-S01` (AC-SEC-API-09-05): `test_device_key_on_key_management_forbidden_and_logged`<br>`TC-API09-007-S02` (AC-SEC-API-09-06): `test_test_key_never_reaches_live_data`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table row (no steps table for this card) |
| OWASP | A01 · AC-SEC-API-09-05 · A device-scope key is refused on an administrator-scope route and the refusal is logged (KeyVerificationService.verify)<br>A01 · AC-SEC-API-09-06 · A sandbox key never reaches live data; a live key does not work in the sandbox (ApiKeyAuthenticationService.authenticate) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-API09-007-S01, TC-API09-007-S02; the security test `S01` of `AC-SEC-API-09-05` passes, and `@owasp A01 AC-SEC-API-09-05` is in the class block of the pseudo-code; the security test `S02` of `AC-SEC-API-09-06` passes, and `@owasp A01 AC-SEC-API-09-06` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-API09-007-BE-01 | - | - | `backend/libs/api_keys/services/test_key_scope_check.py` | EPIC-API-09 LLD 6.7 |
| ST-API09-007-BE-02 | - | - | `backend/tests/api/test_key_scope_and_sandbox.py` | EPIC-API-09 LLD 6.7 |
| ST-API09-007-BE-03 | AC-API09-007-01, AC-API09-007-02 | TC-API09-007-S01, TC-API09-007-S02 | `backend/tests/security/test_key_scope_and_sandbox_security.py` | EPIC-API-09 LLD 6.7 |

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
| 1 | ST-API09-007-BE-03: register DR-05 applied. LLD says: Reuse KeyVerificationService (EPIC-SEC-01, EPIC-TEN-05). | {blue}Written as the register says: `KeyVerificationService` is owned by EPIC-TEN-05; `ApiKeyAuthenticationService` by EPIC-SEC-01. This card tests both from outside.{/blue} | Register DR-05 (decided) |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
