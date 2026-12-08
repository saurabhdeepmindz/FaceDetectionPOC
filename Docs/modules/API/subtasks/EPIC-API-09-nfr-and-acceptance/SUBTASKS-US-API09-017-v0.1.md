# Sub-tasks US-API09-017 Throughput on one 8-core server and one T4 GPU server - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API09-017 Throughput on one 8-core server and one T4 GPU server (INT) |
| Epic | EPIC-API-09 Non-functional requirements and acceptance |
| Built from | `LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 3 (017-IN-01, 017-IN-02, 017-IN-03) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As an ABC acceptance tester I want the sustained checks a second reported for one 8-core server and, if a GPU claim is made, one T4 server so that the figures are known against the targets of 15 to 25 and 40 to 60.

## 2. Acceptance criteria and tests

Test case ids: `TC-API09-017-<letter><nn>`. P = API test (pytest and httpx); E = journey (pytest and httpx, DR-19). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-API09-017-01 | AC-API-09-03 | One 8-core server. Given one 8-core server, when load is ramped, then the sustained checks a second are measured and reported against the target of 15 to 25; it is a target until measured on ABC's pictures. | TC-API09-017-P01<br>TC-API09-017-E01 | `TC-API09-017-P01`: `backend/tests/api/test_throughput_report.py` (ST-API09-017-IN-02): `test_not_measured_when_no_gpu_claim`<br>`TC-API09-017-E01`: `backend/tests/e2e/test_throughput_runs.py` (ST-API09-017-IN-03): `test_8_core_run` | ST-API09-017-IN-01, ST-API09-017-IN-02, ST-API09-017-IN-03 |
| AC-API09-017-02 | AC-API-09-04 | One T4 GPU server. Given a GPU claim is offered, when the same load is run on one T4 server, then the sustained checks a second are reported against the target of 40 to 60; if no GPU claim is made, the report says 'not measured'. | TC-API09-017-P02<br>TC-API09-017-E02 | `TC-API09-017-P02`: `backend/tests/api/test_throughput_report.py` (ST-API09-017-IN-02): `test_not_measured_when_no_gpu_claim`<br>`TC-API09-017-E02`: `backend/tests/e2e/test_throughput_runs.py` (ST-API09-017-IN-03): `test_t4_run_when_claimed` | ST-API09-017-IN-01, ST-API09-017-IN-02, ST-API09-017-IN-03 |

Security criteria: none. Acceptance run; the security criteria of what it tests are covered in the stories that build them.

## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) | Platform or another epic; reused, not rebuilt | ST-API09-017-IN-02, ST-API09-017-IN-03 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-API09-017-IN-03: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API09-017-IN-03 | TC-API09-017-E01, TC-API09-017-E02 (all cases of the story, as placeholders) | `backend/tests/e2e/test_throughput_runs.py` |
| 2 | ST-API09-017-IN-02 | TC-API09-017-P01, TC-API09-017-P02 | `backend/tests/api/test_throughput_report.py` (tests only) |
| 3 | ST-API09-017-IN-01 | TC-API09-017-P01, TC-API09-017-E01, TC-API09-017-P02, TC-API09-017-E02 | ThroughputRun |

## 5. The sub-tasks

### ST-API09-017-IN-01 - ThroughputRun

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/load/throughput_run.py` - New |
| Classes and methods | `ThroughputRun`: `execute`, `verdict`. `verdict` states the figure with its conditions and 'target until measured' |
| What to do | 1. Create `backend/tests/load/throughput_run.py`.<br>2. Build what the LLD names: `ThroughputRun`: `execute`, `verdict`. `verdict` states the figure with its conditions and 'target until measured'.<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | `TC-API09-017-P01` (AC-API-09-03) in `backend/tests/api/test_throughput_report.py` (card ST-API09-017-IN-02)<br>`TC-API09-017-E01` (AC-API-09-03) in `backend/tests/e2e/test_throughput_runs.py` (card ST-API09-017-IN-03)<br>`TC-API09-017-P02` (AC-API-09-04) in `backend/tests/api/test_throughput_report.py` (card ST-API09-017-IN-02)<br>`TC-API09-017-E02` (AC-API-09-04) in `backend/tests/e2e/test_throughput_runs.py` (card ST-API09-017-IN-03) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.17 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-017-IN-02 - TestThroughputReport

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_throughput_report.py` - New |
| Classes and methods | `TestThroughputReport`: `test_not_measured_when_no_gpu_claim` |
| What to do | 1. Create `backend/tests/api/test_throughput_report.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-017-P01` (AC-API-09-03): `test_not_measured_when_no_gpu_claim`<br>`TC-API09-017-P02` (AC-API-09-04): `test_not_measured_when_no_gpu_claim` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.17 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-017-IN-03 - TestThroughputRuns

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/e2e/test_throughput_runs.py` - New |
| Classes and methods | `TestThroughputRuns`: `test_8_core_run`, `test_t4_run_when_claimed` |
| What to do | 1. Create `backend/tests/e2e/test_throughput_runs.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-017-E01` (AC-API-09-03): `test_8_core_run`<br>`TC-API09-017-E02` (AC-API-09-04): `test_t4_run_when_claimed`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.17 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; all cases of the story pass: TC-API09-017-P01, TC-API09-017-E01, TC-API09-017-P02, TC-API09-017-E02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-API09-017-IN-01 | AC-API09-017-01, AC-API09-017-02 | TC-API09-017-P01, TC-API09-017-E01, TC-API09-017-P02, TC-API09-017-E02 | `backend/tests/load/throughput_run.py` | EPIC-API-09 LLD 6.17 |
| ST-API09-017-IN-02 | AC-API09-017-01, AC-API09-017-02 | TC-API09-017-P01, TC-API09-017-E01, TC-API09-017-P02, TC-API09-017-E02 | `backend/tests/api/test_throughput_report.py` | EPIC-API-09 LLD 6.17 |
| ST-API09-017-IN-03 | AC-API09-017-01, AC-API09-017-02 | TC-API09-017-P01, TC-API09-017-E01, TC-API09-017-P02, TC-API09-017-E02 | `backend/tests/e2e/test_throughput_runs.py` | EPIC-API-09 LLD 6.17 |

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
| 1 | TBD-API09-B12: pass rule (Appendix B B-12) | {blue}Use the Suggested stand-in of the LLD (section 8); change by setting only{/blue} | Open |
| 2 | LLD point Q5 (design): Acceptance on the on-premise server is not described (B-15). | {blue}Same suites, run by the customer with Deepmindz; figures reported for that hardware.{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
