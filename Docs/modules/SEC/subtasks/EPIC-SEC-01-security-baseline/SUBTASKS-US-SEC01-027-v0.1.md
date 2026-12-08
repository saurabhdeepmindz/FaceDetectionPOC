# Sub-tasks US-SEC01-027 Error handling: outside calls time out, retry with back-off and stop on a breaker - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-027 Error handling: outside calls time out, retry with back-off and stop on a breaker (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 4 (027-BE-01, 027-BE-02, 027-BE-03, 027-BE-04) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a Deepmindz DevOps engineer I want a slow or failing outside system (e-mail service, key service, infrared hook) to be handled with a timeout, growing retries, a breaker and a cap on calls at once, and no internal detail in the answer.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-027-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-027-01 | AC-SEC-PLT-52 (security) | {blue}Given a slow or failing outside system (e-mail service, key service, infrared hook), when the server calls it, then the call times out, the failure is handled and no internal detail is returned.{/blue} | TC-SEC01-027-S01 | `TC-SEC01-027-S01`: `backend/tests/security/test_outside_calls.py` (ST-SEC01-027-BE-04): `test_timeout_and_no_internal_detail` | ST-SEC01-027-BE-01, ST-SEC01-027-BE-04 |
| AC-SEC01-027-02 | AC-SEC-PLT-53 (security) | {blue}Given an outside system that fails or is slow and is called repeatedly, when retries happen, then each waits longer and they stop after a stated number, a breaker stops further calls for a stated time, and the number of calls at once is capped.{/blue} | TC-SEC01-027-S02 | `TC-SEC01-027-S02`: `backend/tests/security/test_outside_calls.py` (ST-SEC01-027-BE-04): `test_retries_wait_longer_then_stop` | ST-SEC01-027-BE-02, ST-SEC01-027-BE-04 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-020-BE-01 | US-SEC01-020 - SecuritySettings | ST-SEC01-027-BE-01 |
| ST-SEC01-026-BE-02 | US-SEC01-026 - BaseApiException, ServiceUnavailableException | ST-SEC01-027-BE-01 |
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-027-BE-04 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-027-BE-04: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-027-BE-04 | TC-SEC01-027-S01, TC-SEC01-027-S02 (all cases of the story, as placeholders) | `backend/tests/security/test_outside_calls.py` |
| 2 | ST-SEC01-027-BE-02 | TC-SEC01-027-S02; unit file `test_circuit_breaker_service.py` | CircuitBreakerService, RetryPolicy |
| 3 | ST-SEC01-027-BE-01 | TC-SEC01-027-S01; unit file `test_outside_call_service.py` | OutsideCallService |
| 4 | ST-SEC01-027-BE-03 | supporting test only | OutsideSystemPort, OutsideSystemFake |

## 5. The sub-tasks

### ST-SEC01-027-BE-01 - OutsideCallService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/common/services/outside_call_service.py` - New<br>`backend/libs/common/services/test_outside_call_service.py` - New (unit test beside the class) |
| Classes and methods | **OutsideCallService**: `call(name, operation)` timeout, bounded retries, breaker, call cap; failure becomes `ServiceUnavailableException` |
| What to do | 1. Write the unit test file `backend/libs/common/services/test_outside_call_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/common/services/outside_call_service.py`.<br>3. Build what the LLD names: OutsideCallService: `call(name, operation)` timeout, bounded retries, breaker, call cap; failure becomes `ServiceUnavailableException`.<br>4. Steps of `OutsideCallService.call` (LLD 6.6): 1. **control:** Wait at most the timeout of the named system 2. **control:** Take a slot from the call cap (bulkhead); no slot is a `ServiceUnavailableException` 3. **control:** Ask the breaker first; when open, fail at once 4. **Retry with growing waits (0.2, 0.4, 0.8 seconds) up to 3 tries**, only for timeouts and 5xx 5. Record success or failure; at the end raise `ServiceUnavailableException` with no inner message<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-020-BE-01 (SecuritySettings) - story 020<br>ST-SEC01-026-BE-02 (ServiceUnavailableException) - story 026<br>ST-SEC01-027-BE-02 (CircuitBreakerService) |
| Test first | Unit test beside the class: `backend/libs/common/services/test_outside_call_service.py` (supporting, no TC id; carries US-SEC01-027 and the criterion).<br>`TC-SEC01-027-S01` (AC-SEC-PLT-52) in `backend/tests/security/test_outside_calls.py` (card ST-SEC01-027-BE-04) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 steps table (`OutsideCallService.call`) |
| OWASP | {blue}A10 · AC-SEC-PLT-52 · Outside calls time out; no internal detail in the answer (OutsideCallService.call){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-52` passes, and `@owasp A10 AC-SEC-PLT-52` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Branch table: 401, 403, 500, network failure, late call; one supporting case each (see ST-SEC01-027-BE-04); {blue}test_<branch> names are Suggested{/blue} |


### ST-SEC01-027-BE-02 - CircuitBreakerService, RetryPolicy

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/common/services/circuit_breaker_service.py` - New<br>`backend/libs/common/policies/retry_policy.py` - New<br>`backend/libs/common/services/test_circuit_breaker_service.py` - New (unit test beside the class) |
| Classes and methods | **CircuitBreakerService**, **RetryPolicy**: `allow(name)`, `record_success(name)`, `record_failure(name)`; `next_delay(attempt)`, `should_retry(attempt, error)` |
| What to do | 1. Write the unit test file `backend/libs/common/services/test_circuit_breaker_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/common/services/circuit_breaker_service.py`; Create `backend/libs/common/policies/retry_policy.py`.<br>3. Build what the LLD names: CircuitBreakerService, RetryPolicy: `allow(name)`, `record_success(name)`, `record_failure(name)`; `next_delay(attempt)`, `should_retry(attempt, error)`.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/common/services/test_circuit_breaker_service.py` (supporting, no TC id; carries US-SEC01-027 and the criterion).<br>`TC-SEC01-027-S02` (AC-SEC-PLT-53) in `backend/tests/security/test_outside_calls.py` (card ST-SEC01-027-BE-04) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table row (no steps table for this card) |
| OWASP | {blue}A10 · AC-SEC-PLT-53 · Growing retry waits with a stop, a breaker, and a cap on calls at once (CircuitBreakerService.allow){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-53` passes, and `@owasp A10 AC-SEC-PLT-53` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-027-BE-03 - OutsideSystemPort, OutsideSystemFake

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/ports/outside_system_port.py` - New<br>`backend/libs/common/services/outside_system_fakes.py` - New |
| Classes and methods | **OutsideSystemPort**, **OutsideSystemFake**: `OutsideSystemPort.invoke(request)`; `OutsideSystemFake.set_mode(ok, slow or fail)` stand-in for e-mail, key service, infrared hook |
| What to do | 1. Create `backend/libs/common/ports/outside_system_port.py`; Create `backend/libs/common/services/outside_system_fakes.py`.<br>2. Build what the LLD names: OutsideSystemPort, OutsideSystemFake: `OutsideSystemPort.invoke(request)`; `OutsideSystemFake.set_mode(ok, slow or fail)` stand-in for e-mail, key service, infrared hook.<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-SEC01-027; the story's cases are closed in ST-SEC01-027-BE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-027-BE-04 - TestOutsideCalls

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_outside_calls.py` - New |
| Classes and methods | **TestOutsideCalls**: `test_timeout_and_no_internal_detail`, `test_retries_wait_longer_then_stop`, `test_breaker_opens_and_call_cap` |
| What to do | 1. Create `backend/tests/security/test_outside_calls.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-027-S01` (AC-SEC-PLT-52): `test_timeout_and_no_internal_detail`<br>`TC-SEC01-027-S02` (AC-SEC-PLT-53): `test_retries_wait_longer_then_stop`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-027-S01, TC-SEC01-027-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-027-BE-01 | AC-SEC01-027-01 | TC-SEC01-027-S01 | `backend/libs/common/services/outside_call_service.py` | EPIC-SEC-01 LLD 6.6 |
| ST-SEC01-027-BE-02 | AC-SEC01-027-02 | TC-SEC01-027-S02 | `backend/libs/common/services/circuit_breaker_service.py` | EPIC-SEC-01 LLD 6.6 |
| ST-SEC01-027-BE-03 | - | - | `backend/libs/common/ports/outside_system_port.py` | EPIC-SEC-01 LLD 6.6 |
| ST-SEC01-027-BE-04 | AC-SEC01-027-01, AC-SEC01-027-02 | TC-SEC01-027-S01, TC-SEC01-027-S02 | `backend/tests/security/test_outside_calls.py` | EPIC-SEC-01 LLD 6.6 |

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
| 1 | TBD-Future: infrared hook of EPIC-API-03 | {blue}Use the Suggested stand-in of the LLD (section 8); change by setting only{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
