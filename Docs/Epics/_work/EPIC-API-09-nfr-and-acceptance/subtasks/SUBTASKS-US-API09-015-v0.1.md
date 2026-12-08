# Sub-tasks US-API09-015 Recognition and spoof evaluation on ABC's pictures - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API09-015 Recognition and spoof evaluation on ABC's pictures (INT) |
| Epic | EPIC-API-09 Non-functional requirements and acceptance |
| Built from | `LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 4 (015-IN-01, 015-IN-02, 015-IN-03, 015-IN-04) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As an ABC acceptance tester I want an evaluation on ABC's labelled pictures so that I see FAR, FRR, APCER and BPCER against the targets and every miss, and the pictures are deleted afterwards.

## 2. Acceptance criteria and tests

Test case ids: `TC-API09-015-<letter><nn>`. P = API test (pytest and httpx); E = journey (pytest and httpx, DR-19); S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-API09-015-01 | AC-API-09-20 | Recognition and spoof evaluation on ABC's data. Given ABC's labelled pictures, when the evaluation runs, then a report states data set, picture counts, model versions, threshold, FAR, FRR, APCER, BPCER, curves and every miss, against the FR-043 targets (display in EPIC-TEN-10). | TC-API09-015-P01<br>TC-API09-015-E01 | `TC-API09-015-P01`: no P test file of this epic fits this criterion; the cases sit beside the reused class (see Depends on of the cards that make it pass); names fixed from the criterion at pass 2<br>`TC-API09-015-E01`: `backend/tests/accuracy/test_evaluation_run.py` (ST-API09-015-IN-02): `test_report_has_all_required_fields`<br>`TC-API09-015-E01`: `backend/tests/e2e/test_evaluation_on_sample_set.py` (ST-API09-015-IN-04): `test_run_on_synthetic_set_end_to_end` | ST-API09-015-IN-01, ST-API09-015-IN-02, ST-API09-015-IN-04 |
| AC-API09-015-02 | AC-SEC-API-09-15 (security) | Test pictures are protected. Given pictures supplied by ABC for evaluation, when the report is finished, then the pictures are deleted, were used only under a signed test agreement, and appear in no log or report. | TC-API09-015-S01 | `TC-API09-015-S01`: `backend/tests/security/test_evaluation_pictures_deleted.py` (ST-API09-015-IN-03): `test_pictures_deleted_after_report_and_absent_from_logs` | ST-API09-015-IN-01, ST-API09-015-IN-03 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-API09-019-IN-01 | US-API09-019 - AcceptanceReportWriter | ST-API09-015-IN-01 |
| Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) | Platform or another epic; reused, not rebuilt | ST-API09-015-IN-02, ST-API09-015-IN-03, ST-API09-015-IN-04 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-API09-015-IN-03: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API09-015-IN-03 | TC-API09-015-S01 (all cases of the story, as placeholders) | `backend/tests/security/test_evaluation_pictures_deleted.py` |
| 2 | ST-API09-015-IN-02 | TC-API09-015-E01 | `backend/tests/accuracy/test_evaluation_run.py` (tests only) |
| 3 | ST-API09-015-IN-04 | TC-API09-015-E01 | `backend/tests/e2e/test_evaluation_on_sample_set.py` (tests only) |
| 4 | ST-API09-015-IN-01 | TC-API09-015-P01, TC-API09-015-E01, TC-API09-015-S01 | EvaluationRunner |

## 5. The sub-tasks

### ST-API09-015-IN-01 - EvaluationRunner

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/accuracy/run_evaluation.py` - New |
| Classes and methods | `EvaluationRunner`: `run`, `purge_pictures`, `_write_report`. Report holds data set, picture counts, model versions, threshold, the four figures, curves, misses, against the FR-043 targets; pictures appear in no log or report |
| What to do | 1. Create `backend/tests/accuracy/run_evaluation.py`.<br>2. Build what the LLD names: `EvaluationRunner`: `run`, `purge_pictures`, `_write_report`. Report holds data set, picture counts, model versions, threshold, the four figures, curves, misses, against the FR-043 targets; pictures appear in no log or report.<br>3. Steps of EvaluationRunner.run (LLD 6.15): 1. Check the minimum counts: 200 people with 5 or more photos, 300 or more attacks per type, 500 or more live trials (HLD 15.3). 2. Run genuine and impostor trials and attack trials through the public calls. 3. Compute FAR, FRR, APCER, BPCER, curves and the list of misses; compare with the FR-043 targets. 4. `_write_report`, then `purge_pictures` (control A02); the pictures never reach a log.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-API09-019-IN-01 (AcceptanceReportWriter) - story 019 |
| Test first | `TC-API09-015-P01` (AC-API-09-20): no P test file of this epic fits; the cases sit beside the reused class, names fixed at pass 2<br>`TC-API09-015-E01` (AC-API-09-20) in `backend/tests/accuracy/test_evaluation_run.py` (card ST-API09-015-IN-02)<br>`TC-API09-015-S01` (AC-SEC-API-09-15) in `backend/tests/security/test_evaluation_pictures_deleted.py` (card ST-API09-015-IN-03) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.15 steps table (EvaluationRunner.run) |
| OWASP | A02 · AC-SEC-API-09-15 · ABC's evaluation pictures are deleted after the report and appear in no log or report (EvaluationRunner.purge_pictures) |
| Done when | the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-API-09-15` passes, and `@owasp A02 AC-SEC-API-09-15` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-015-IN-02 - TestEvaluationRun

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/accuracy/test_evaluation_run.py` - New |
| Classes and methods | `TestEvaluationRun`: `test_report_has_all_required_fields` |
| What to do | 1. Create `backend/tests/accuracy/test_evaluation_run.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-015-E01` (AC-API-09-20): `test_report_has_all_required_fields` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.15 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-015-IN-03 - TestEvaluationPicturesDeleted

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_evaluation_pictures_deleted.py` - New |
| Classes and methods | `TestEvaluationPicturesDeleted`: `test_pictures_deleted_after_report_and_absent_from_logs` |
| What to do | 1. Create `backend/tests/security/test_evaluation_pictures_deleted.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-015-S01` (AC-SEC-API-09-15): `test_pictures_deleted_after_report_and_absent_from_logs`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.15 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-API09-015-P01, TC-API09-015-E01, TC-API09-015-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-015-IN-04 - TestEvaluationOnSampleSet

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/e2e/test_evaluation_on_sample_set.py` - New |
| Classes and methods | `TestEvaluationOnSampleSet`: `test_run_on_synthetic_set_end_to_end` |
| What to do | 1. Create `backend/tests/e2e/test_evaluation_on_sample_set.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-015-E01` (AC-API-09-20): `test_run_on_synthetic_set_end_to_end` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.15 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-API09-015-IN-01 | AC-API09-015-01, AC-API09-015-02 | TC-API09-015-P01, TC-API09-015-E01, TC-API09-015-S01 | `backend/tests/accuracy/run_evaluation.py` | EPIC-API-09 LLD 6.15 |
| ST-API09-015-IN-02 | AC-API09-015-01 | TC-API09-015-P01, TC-API09-015-E01 | `backend/tests/accuracy/test_evaluation_run.py` | EPIC-API-09 LLD 6.15 |
| ST-API09-015-IN-03 | AC-API09-015-02 | TC-API09-015-S01 | `backend/tests/security/test_evaluation_pictures_deleted.py` | EPIC-API-09 LLD 6.15 |
| ST-API09-015-IN-04 | AC-API09-015-01 | TC-API09-015-P01, TC-API09-015-E01 | `backend/tests/e2e/test_evaluation_on_sample_set.py` | EPIC-API-09 LLD 6.15 |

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
| 1 | TBD-API09-B10: who supplies pictures and counts (Appendix B B-10) | {blue}Use the Suggested stand-in of the LLD (section 8); change by setting only{/blue} | Open |
| 2 | LLD section 5 says the evaluation tables are migration 0007; the register (DR-11) says 0018 `evaluation_runs` (EPIC-TEN-10). | {blue}Use 0018; no file of this story changes{/blue} | Register DR-11 (decided) |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
