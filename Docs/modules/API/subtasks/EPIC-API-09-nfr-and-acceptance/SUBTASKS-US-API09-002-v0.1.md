# Sub-tasks US-API09-002 Heavy image work does not block other requests - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API09-002 Heavy image work does not block other requests (BE) |
| Epic | EPIC-API-09 Non-functional requirements and acceptance |
| Built from | `LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 5 (002-BE-01, 002-BE-02, 002-BE-03, 002-BE-04, 002-BE-05) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As an integrator developer I want light calls such as health and key list to answer while heavy image work runs, and a flood of large requests to be refused cleanly, so that the service stays up.

## 2. Acceptance criteria and tests

Test case ids: `TC-API09-002-<letter><nn>`. J = unit test (pytest, beside the code); P = API test (pytest and httpx); S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-API09-002-01 | AC-API-09-07 | Heavy work does not block. Given several heavy image requests are running, when a light request (health, key list) arrives, then it is answered without waiting for the image work; the figures are reported. | TC-API09-002-J01<br>TC-API09-002-P01 | `TC-API09-002-J01`: `backend/libs/ml_runtime/services/test_inference_pool_service.py` (ST-API09-002-BE-03): `test_excess_refused_not_queued_forever`<br>`TC-API09-002-P01`: `backend/tests/api/test_pool_non_blocking.py` (ST-API09-002-BE-04): `test_light_request_answers_during_heavy_load` | ST-API09-002-BE-01, ST-API09-002-BE-03, ST-API09-002-BE-04 |
| AC-API09-002-02 | AC-SEC-API-09-01 (security) | Bounded work under attack. Given many concurrent large requests, when they exceed the work pool, then the excess is refused with 429 or 503 in the standard body, the service stays up and health calls still answer. | TC-API09-002-S01 | `TC-API09-002-S01`: `backend/tests/security/test_pool_exhaustion.py` (ST-API09-002-BE-05): `test_many_large_requests_refused_service_stays_up_health_answers` | ST-API09-002-BE-01, ST-API09-002-BE-05 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| Reuse LimitSettings (EPIC-API-08) | Platform or another epic; reused, not rebuilt | ST-API09-002-BE-01 |
| Reuse PhotoBufferService (EPIC-API-07) | Platform or another epic; reused, not rebuilt | ST-API09-002-BE-01 |
| Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) | Platform or another epic; reused, not rebuilt | ST-API09-002-BE-04, ST-API09-002-BE-05 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-API09-002-BE-05: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API09-002-BE-05 | TC-API09-002-S01 (all cases of the story, as placeholders) | `backend/tests/security/test_pool_exhaustion.py` |
| 2 | ST-API09-002-BE-03 | TC-API09-002-J01 | `backend/libs/ml_runtime/services/test_inference_pool_service.py` (tests only) |
| 3 | ST-API09-002-BE-04 | TC-API09-002-P01 | `backend/tests/api/test_pool_non_blocking.py` (tests only) |
| 4 | ST-API09-002-BE-02 | supporting test only | ServiceBusyException |
| 5 | ST-API09-002-BE-01 | TC-API09-002-J01, TC-API09-002-P01, TC-API09-002-S01 | InferencePoolService |

## 5. The sub-tasks

### ST-API09-002-BE-01 - InferencePoolService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/ml_runtime/services/inference_pool_service.py` - New |
| Classes and methods | `InferencePoolService`: `submit`, `queue_depth`, `_reject_when_full`. Fixed worker count from `LimitSettings` (default: cores minus one) and a bounded waiting line |
| What to do | 1. Create `backend/libs/ml_runtime/services/inference_pool_service.py`.<br>2. Build what the LLD names: `InferencePoolService`: `submit`, `queue_depth`, `_reject_when_full`. Fixed worker count from `LimitSettings` (default: cores minus one) and a bounded waiting line.<br>3. Steps of InferencePoolService.submit (LLD 6.2): 1. If running plus waiting is at the limit, `_reject_when_full` raises `ServiceBusyException` (control A04). 2. Otherwise put the job in the waiting line and return a future. 3. The caller awaits with a time-out; on time-out the job is dropped and its buffers cleared (EPIC-API-07).<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-API09-002-BE-02 (ServiceBusyException)<br>Reuse LimitSettings (EPIC-API-08)<br>Reuse PhotoBufferService (EPIC-API-07) |
| Test first | `TC-API09-002-J01` (AC-API-09-07) in `backend/libs/ml_runtime/services/test_inference_pool_service.py` (card ST-API09-002-BE-03)<br>`TC-API09-002-P01` (AC-API-09-07) in `backend/tests/api/test_pool_non_blocking.py` (card ST-API09-002-BE-04)<br>`TC-API09-002-S01` (AC-SEC-API-09-01) in `backend/tests/security/test_pool_exhaustion.py` (card ST-API09-002-BE-05) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table (InferencePoolService.submit) |
| OWASP | A04 · AC-SEC-API-09-01 · Bounded work under attack: excess refused with 429 or 503, service stays up, health answers (InferencePoolService.submit) |
| Done when | the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-API-09-01` passes, and `@owasp A04 AC-SEC-API-09-01` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-002-BE-02 - ServiceBusyException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/ml_runtime/errors/service_busy_exception.py` - New |
| Classes and methods | `ServiceBusyException`. Answer 429 `RATE_LIMITED` when one key fills the line, 503 `SERVICE_UNAVAILABLE` when the service as a whole is full |
| What to do | 1. Create `backend/libs/ml_runtime/errors/service_busy_exception.py`.<br>2. Build what the LLD names: `ServiceBusyException`. Answer 429 `RATE_LIMITED` when one key fills the line, 503 `SERVICE_UNAVAILABLE` when the service as a whole is full.<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-API09-002; the story's cases are closed in ST-API09-002-BE-05. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-002-BE-03 - TestInferencePoolService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/ml_runtime/services/test_inference_pool_service.py` - New |
| Classes and methods | `TestInferencePoolService`: `test_excess_refused_not_queued_forever` |
| What to do | 1. Create `backend/libs/ml_runtime/services/test_inference_pool_service.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | ST-API09-002-BE-01 (InferencePoolService) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-002-J01` (AC-API-09-07): `test_excess_refused_not_queued_forever` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-002-BE-04 - TestPoolNonBlocking

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_pool_non_blocking.py` - New |
| Classes and methods | `TestPoolNonBlocking`: `test_light_request_answers_during_heavy_load` |
| What to do | 1. Create `backend/tests/api/test_pool_non_blocking.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-002-P01` (AC-API-09-07): `test_light_request_answers_during_heavy_load` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-002-BE-05 - TestPoolExhaustion

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_pool_exhaustion.py` - New |
| Classes and methods | `TestPoolExhaustion`: `test_many_large_requests_refused_service_stays_up_health_answers` |
| What to do | 1. Create `backend/tests/security/test_pool_exhaustion.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-002-S01` (AC-SEC-API-09-01): `test_many_large_requests_refused_service_stays_up_health_answers`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-API09-002-J01, TC-API09-002-P01, TC-API09-002-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-API09-002-BE-01 | AC-API09-002-01, AC-API09-002-02 | TC-API09-002-J01, TC-API09-002-P01, TC-API09-002-S01 | `backend/libs/ml_runtime/services/inference_pool_service.py` | EPIC-API-09 LLD 6.2 |
| ST-API09-002-BE-02 | - | - | `backend/libs/ml_runtime/errors/service_busy_exception.py` | EPIC-API-09 LLD 6.2 |
| ST-API09-002-BE-03 | AC-API09-002-01 | TC-API09-002-J01, TC-API09-002-P01 | `backend/libs/ml_runtime/services/test_inference_pool_service.py` | EPIC-API-09 LLD 6.2 |
| ST-API09-002-BE-04 | AC-API09-002-01 | TC-API09-002-J01, TC-API09-002-P01 | `backend/tests/api/test_pool_non_blocking.py` | EPIC-API-09 LLD 6.2 |
| ST-API09-002-BE-05 | AC-API09-002-02 | TC-API09-002-S01 | `backend/tests/security/test_pool_exhaustion.py` | EPIC-API-09 LLD 6.2 |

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
| 1 | LLD point Q2 (design): `InferencePoolService` is 'existing (POC)' in the epic but absent in this skeleton. | {blue}Treat as new.{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
