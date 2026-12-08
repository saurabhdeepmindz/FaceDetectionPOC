# Sub-tasks US-API09-003 No session state on a server; instances can be added - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API09-003 No session state on a server; instances can be added (BE) |
| Epic | EPIC-API-09 Non-functional requirements and acceptance |
| Built from | `LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 4 (003-BE-01, 003-BE-02, 003-BE-03, 003-IN-01) |
| Cards changed by the register | 1 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As Deepmindz operations I want servers to hold no per-user state so that one can stop and another carries on, and adding instances raises throughput.

## 2. Acceptance criteria and tests

Test case ids: `TC-API09-003-<letter><nn>`. J = unit test (pytest, beside the code); P = API test (pytest and httpx). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-API09-003-01 | AC-API-09-05 | No session state on a server. Given two instances, when one is stopped between two requests of the same caller, then the next request succeeds on the other without a new sign-in or a lost state. | TC-API09-003-J01<br>TC-API09-003-P01 | `TC-API09-003-J01`: `backend/libs/observability/services/test_metrics_instance_label.py` (ST-API09-003-BE-02): `test_stage_timing_carries_instance`<br>`TC-API09-003-P01`: `backend/tests/api/test_instance_stop_between_requests.py` (ST-API09-003-BE-03): `test_next_request_succeeds_on_other_instance` | ST-API09-003-BE-01, ST-API09-003-BE-02, ST-API09-003-BE-03 |
| AC-API09-003-02 | AC-API-09-06 | Scale out. Given the service runs on 2 instances under rising load, when instances are added, then throughput rises and latency falls, with no change to any caller. | TC-API09-003-J02<br>TC-API09-003-P02 | `TC-API09-003-J02`: `backend/libs/observability/services/test_metrics_instance_label.py` (ST-API09-003-BE-02): `test_stage_timing_carries_instance`<br>`TC-API09-003-P02`: `backend/tests/api/test_instance_stop_between_requests.py` (ST-API09-003-BE-03): `test_next_request_succeeds_on_other_instance` | ST-API09-003-BE-01, ST-API09-003-BE-02, ST-API09-003-BE-03 |

Security criteria: none. Capacity behaviour only; no input and no restricted action.

## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| Reuse MetricsService (EPIC-SEC-01, ST-SEC01-019-BE-01; built there) | Platform or another epic; reused, not rebuilt | ST-API09-003-BE-01 |
| Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) | Platform or another epic; reused, not rebuilt | ST-API09-003-BE-03, ST-API09-003-IN-01 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-API09-003-IN-01: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API09-003-IN-01 | - (all cases of the story, as placeholders) | `backend/tests/e2e/test_scale_out_report.py` |
| 2 | ST-API09-003-BE-02 | TC-API09-003-J01, TC-API09-003-J02 | `backend/libs/observability/services/test_metrics_instance_label.py` (tests only) |
| 3 | ST-API09-003-BE-03 | TC-API09-003-P01, TC-API09-003-P02 | `backend/tests/api/test_instance_stop_between_requests.py` (tests only) |
| 4 | ST-API09-003-BE-01 | TC-API09-003-J01, TC-API09-003-P01, TC-API09-003-J02, TC-API09-003-P02 | MetricsService |

## 5. The sub-tasks

### ST-API09-003-BE-01 - MetricsService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/observability/services/metrics_service.py` - Extend (file created by EPIC-SEC-01 ST-SEC01-019-BE-01) |
| Classes and methods | `MetricsService`: `observe_stage`. Latency per stage, errors, queue length, spoof counters, labelled by instance |
| What to do | 1. Extend `backend/libs/observability/services/metrics_service.py`.<br>2. Build what the LLD names: `MetricsService`: `observe_stage`. Latency per stage, errors, queue length, spoof counters, labelled by instance.<br>3. **Register DR-10:** `MetricsService` belongs to EPIC-SEC-01 (ST-SEC01-019-BE-01), not EPIC-API-06. This card extends that file with the label `instance`.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | Reuse MetricsService (EPIC-SEC-01, ST-SEC01-019-BE-01; built there) |
| Test first | `TC-API09-003-J01` (AC-API-09-05) in `backend/libs/observability/services/test_metrics_instance_label.py` (card ST-API09-003-BE-02)<br>`TC-API09-003-P01` (AC-API-09-05) in `backend/tests/api/test_instance_stop_between_requests.py` (card ST-API09-003-BE-03)<br>`TC-API09-003-J02` (AC-API-09-06) in `backend/libs/observability/services/test_metrics_instance_label.py` (card ST-API09-003-BE-02)<br>`TC-API09-003-P02` (AC-API-09-06) in `backend/tests/api/test_instance_stop_between_requests.py` (card ST-API09-003-BE-03) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-003-BE-02 - TestMetricsInstanceLabel

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/observability/services/test_metrics_instance_label.py` - New |
| Classes and methods | `TestMetricsInstanceLabel`: `test_stage_timing_carries_instance`, `test_no_user_label` |
| What to do | 1. Create `backend/libs/observability/services/test_metrics_instance_label.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | none inside this epic; skeleton files only |
| Test first | This card holds the tests; write them first.<br>`TC-API09-003-J01` (AC-API-09-05): `test_stage_timing_carries_instance`<br>`TC-API09-003-J02` (AC-API-09-06): `test_stage_timing_carries_instance` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-003-BE-03 - TestInstanceStopBetweenRequests

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_instance_stop_between_requests.py` - New |
| Classes and methods | `TestInstanceStopBetweenRequests`: `test_next_request_succeeds_on_other_instance` |
| What to do | 1. Create `backend/tests/api/test_instance_stop_between_requests.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-003-P01` (AC-API-09-05): `test_next_request_succeeds_on_other_instance`<br>`TC-API09-003-P02` (AC-API-09-06): `test_next_request_succeeds_on_other_instance` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-003-IN-01 - TestScaleOutReport

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/e2e/test_scale_out_report.py` - New |
| Classes and methods | `TestScaleOutReport`: `test_throughput_rises_latency_falls_when_instances_added`. Uses the scaling set-up of EPIC-API-08 (slice 6.6) and the load profile of slice 6.16 |
| What to do | 1. Create `backend/tests/e2e/test_scale_out_report.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; all cases of the story pass: TC-API09-003-J01, TC-API09-003-P01, TC-API09-003-J02, TC-API09-003-P02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-API09-003-BE-01 | AC-API09-003-01, AC-API09-003-02 | TC-API09-003-J01, TC-API09-003-P01, TC-API09-003-J02, TC-API09-003-P02 | `backend/libs/observability/services/metrics_service.py` | EPIC-API-09 LLD 6.3 |
| ST-API09-003-BE-02 | AC-API09-003-01, AC-API09-003-02 | TC-API09-003-J01, TC-API09-003-P01, TC-API09-003-J02, TC-API09-003-P02 | `backend/libs/observability/services/test_metrics_instance_label.py` | EPIC-API-09 LLD 6.3 |
| ST-API09-003-BE-03 | AC-API09-003-01, AC-API09-003-02 | TC-API09-003-J01, TC-API09-003-P01, TC-API09-003-J02, TC-API09-003-P02 | `backend/tests/api/test_instance_stop_between_requests.py` | EPIC-API-09 LLD 6.3 |
| ST-API09-003-IN-01 | - | - | `backend/tests/e2e/test_scale_out_report.py` | EPIC-API-09 LLD 6.3 |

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
| 1 | ST-API09-003-BE-01: register DR-10 applied. LLD says: file created by EPIC-API-06 US-API06-003. | {blue}Written as the register says: `MetricsService` belongs to EPIC-SEC-01 (ST-SEC01-019-BE-01), not EPIC-API-06. This card extends that file with the label `instance`.{/blue} | Register DR-10 (decided) |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
