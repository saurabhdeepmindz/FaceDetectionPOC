# Sub-tasks US-API09-016 Load test and spike - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API09-016 Load test and spike (INT) |
| Epic | EPIC-API-09 Non-functional requirements and acceptance |
| Built from | `LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 5 (016-IN-01, 016-IN-02, 016-IN-03, 016-IN-04, 016-IN-05) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a QA engineer I want a ramp, a 30-minute hold at 15 checks a second and a spike so that there are no server errors, p95 stays under 250 ms and the spike behaviour is recorded.

## 2. Acceptance criteria and tests

Test case ids: `TC-API09-016-<letter><nn>`. P = API test (pytest and httpx); E = journey (pytest and httpx, DR-19). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-API09-016-01 | AC-API-09-02 | Peak rate. Given a load of 10 to 15 checks a second held for 30 minutes with 100,000 templates, when the load test runs, then there are no server errors and p95 stays under 250 ms (the p95 target belongs to FR-043). | TC-API09-016-P01<br>TC-API09-016-E01 | `TC-API09-016-P01`: `backend/tests/api/test_load_report.py` (ST-API09-016-IN-04): `test_report_fields`, `test_refusals_counted_not_lost`<br>`TC-API09-016-E01`: `backend/tests/e2e/test_load_run.py` (ST-API09-016-IN-05): `test_15_a_second_for_30_minutes_no_server_errors_p95_under_250ms` | ST-API09-016-IN-03, ST-API09-016-IN-04, ST-API09-016-IN-05 |
| AC-API09-016-02 | AC-API-09-21 | Load test. Given the test environment, when 15 checks a second are held for 30 minutes, then there are no server errors and p95 is under 250 ms. | TC-API09-016-P02<br>TC-API09-016-E02 | `TC-API09-016-P02`: `backend/tests/api/test_load_report.py` (ST-API09-016-IN-04): `test_report_fields`, `test_refusals_counted_not_lost`<br>`TC-API09-016-E02`: `backend/tests/e2e/test_load_run.py` (ST-API09-016-IN-05): `test_15_a_second_for_30_minutes_no_server_errors_p95_under_250ms` | ST-API09-016-IN-03, ST-API09-016-IN-04, ST-API09-016-IN-05 |
| AC-API09-016-03 | AC-API-09-22 | Spike. Given the same environment, when the load jumps to 50 checks a second, then the behaviour is recorded: instances are added, no check is lost silently, and refusals carry 429 or 503; the pass rule is set in Appendix B. | TC-API09-016-P03<br>TC-API09-016-E03 | `TC-API09-016-P03`: `backend/tests/api/test_load_report.py` (ST-API09-016-IN-04): `test_refusals_counted_not_lost`<br>`TC-API09-016-E03`: `backend/tests/e2e/test_load_run.py` (ST-API09-016-IN-05): `test_spike_records_instances_added_no_silent_loss` | ST-API09-016-IN-02, ST-API09-016-IN-04, ST-API09-016-IN-05 |

Security criteria: none. Acceptance run; the security criteria of what it tests are covered in the stories that build them.

## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-API09-003-BE-01 | US-API09-003 - MetricsService | ST-API09-016-IN-03 |
| Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) | Platform or another epic; reused, not rebuilt | ST-API09-016-IN-04, ST-API09-016-IN-05 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-API09-016-IN-05: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API09-016-IN-05 | TC-API09-016-E01, TC-API09-016-E02, TC-API09-016-E03 (all cases of the story, as placeholders) | `backend/tests/e2e/test_load_run.py` |
| 2 | ST-API09-016-IN-04 | TC-API09-016-P01, TC-API09-016-P02, TC-API09-016-P03 | `backend/tests/api/test_load_report.py` (tests only) |
| 3 | ST-API09-016-IN-01 | supporting test only | FdapiUser |
| 4 | ST-API09-016-IN-02 | TC-API09-016-P03, TC-API09-016-E03 | LoadProfile |
| 5 | ST-API09-016-IN-03 | TC-API09-016-P01, TC-API09-016-E01, TC-API09-016-P02, TC-API09-016-E02 | LoadReport |

## 5. The sub-tasks

### ST-API09-016-IN-01 - FdapiUser

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/load/locustfile.py` - New |
| Classes and methods | `FdapiUser`: `verify_task`, `identify_task`, `enrol_task`. Three weighted tasks over the public calls with synthetic photos |
| What to do | 1. Create `backend/tests/load/locustfile.py`.<br>2. Build what the LLD names: `FdapiUser`: `verify_task`, `identify_task`, `enrol_task`. Three weighted tasks over the public calls with synthetic photos.<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-API09-016; the story's cases are closed in ST-API09-016-IN-05. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.16 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-016-IN-02 - LoadProfile

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/load/load_profile.py` - New |
| Classes and methods | `LoadProfile`: `ramp`, `hold`, `spike`. Stages and values from settings of the run; spike value and pass rule are open |
| What to do | 1. Create `backend/tests/load/load_profile.py`.<br>2. Build what the LLD names: `LoadProfile`: `ramp`, `hold`, `spike`. Stages and values from settings of the run; spike value and pass rule are open.<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | `TC-API09-016-P03` (AC-API-09-22) in `backend/tests/api/test_load_report.py` (card ST-API09-016-IN-04)<br>`TC-API09-016-E03` (AC-API-09-22) in `backend/tests/e2e/test_load_run.py` (card ST-API09-016-IN-05) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.16 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue} |


### ST-API09-016-IN-03 - LoadReport

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/load/load_report_util.py` - New |
| Classes and methods | `LoadReport`: `add_stage_timings`, `summarise`. p95, errors, 429 and 503 counts, instances, per-stage timings from `MetricsService` |
| What to do | 1. Create `backend/tests/load/load_report_util.py`.<br>2. Build what the LLD names: `LoadReport`: `add_stage_timings`, `summarise`. p95, errors, 429 and 503 counts, instances, per-stage timings from `MetricsService`.<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-API09-003-BE-01 (MetricsService) - story 003 |
| Test first | `TC-API09-016-P01` (AC-API-09-02) in `backend/tests/api/test_load_report.py` (card ST-API09-016-IN-04)<br>`TC-API09-016-E01` (AC-API-09-02) in `backend/tests/e2e/test_load_run.py` (card ST-API09-016-IN-05)<br>`TC-API09-016-P02` (AC-API-09-21) in `backend/tests/api/test_load_report.py` (card ST-API09-016-IN-04)<br>`TC-API09-016-E02` (AC-API-09-21) in `backend/tests/e2e/test_load_run.py` (card ST-API09-016-IN-05) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.16 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-016-IN-04 - TestLoadReport

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_load_report.py` - New |
| Classes and methods | `TestLoadReport`: `test_report_fields`, `test_refusals_counted_not_lost` |
| What to do | 1. Create `backend/tests/api/test_load_report.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | ST-API09-016-IN-03 (LoadReport)<br>Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-016-P01` (AC-API-09-02): `test_report_fields`, `test_refusals_counted_not_lost`<br>`TC-API09-016-P02` (AC-API-09-21): `test_report_fields`, `test_refusals_counted_not_lost`<br>`TC-API09-016-P03` (AC-API-09-22): `test_refusals_counted_not_lost` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.16 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-016-IN-05 - TestLoadRun, TestSpikeRun

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/e2e/test_load_run.py` - New |
| Classes and methods | `TestLoadRun`: `test_15_a_second_for_30_minutes_no_server_errors_p95_under_250ms`; `TestSpikeRun`: `test_spike_records_instances_added_no_silent_loss` |
| What to do | 1. Create `backend/tests/e2e/test_load_run.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-016-E01` (AC-API-09-02): `test_15_a_second_for_30_minutes_no_server_errors_p95_under_250ms`<br>`TC-API09-016-E02` (AC-API-09-21): `test_15_a_second_for_30_minutes_no_server_errors_p95_under_250ms`<br>`TC-API09-016-E03` (AC-API-09-22): `test_spike_records_instances_added_no_silent_loss`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.16 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; all cases of the story pass: TC-API09-016-P01, TC-API09-016-E01, TC-API09-016-P02, TC-API09-016-E02, TC-API09-016-P03, TC-API09-016-E03; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-API09-016-IN-01 | - | - | `backend/tests/load/locustfile.py` | EPIC-API-09 LLD 6.16 |
| ST-API09-016-IN-02 | AC-API09-016-03 | TC-API09-016-P03, TC-API09-016-E03 | `backend/tests/load/load_profile.py` | EPIC-API-09 LLD 6.16 |
| ST-API09-016-IN-03 | AC-API09-016-01, AC-API09-016-02 | TC-API09-016-P01, TC-API09-016-E01, TC-API09-016-P02, TC-API09-016-E02 | `backend/tests/load/load_report_util.py` | EPIC-API-09 LLD 6.16 |
| ST-API09-016-IN-04 | AC-API09-016-01, AC-API09-016-02, AC-API09-016-03 | TC-API09-016-P01, TC-API09-016-E01, TC-API09-016-P02, TC-API09-016-E02, TC-API09-016-P03, TC-API09-016-E03 | `backend/tests/api/test_load_report.py` | EPIC-API-09 LLD 6.16 |
| ST-API09-016-IN-05 | AC-API09-016-01, AC-API09-016-02, AC-API09-016-03 | TC-API09-016-P01, TC-API09-016-E01, TC-API09-016-P02, TC-API09-016-E02, TC-API09-016-P03, TC-API09-016-E03 | `backend/tests/e2e/test_load_run.py` | EPIC-API-09 LLD 6.16 |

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
| 1 | TBD-API09-B02: spike value and pass rule (Appendix B B-02) | {blue}Use the Suggested stand-in of the LLD (section 8); change by setting only{/blue} | Open |
| 2 | LLD point B-02: Spike value (50 a second FRD, about 90 HLD) and pass rule. | {blue}One value on a stated number of instances; pass when no check is lost silently and refusals are 429 or 503 only above capacity.{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
