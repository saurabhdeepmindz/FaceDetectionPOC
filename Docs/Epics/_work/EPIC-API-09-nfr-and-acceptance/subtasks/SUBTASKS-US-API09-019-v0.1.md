# Sub-tasks US-API09-019 Keep acceptance reports and answer the compliance question - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API09-019 Keep acceptance reports and answer the compliance question (INT) |
| Epic | EPIC-API-09 Non-functional requirements and acceptance |
| Built from | `LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 5 (019-IN-01, 019-IN-02, 019-IN-03, 019-IN-04, 019-IN-05) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As an ABC acceptance tester I want every acceptance run stored with date, release, environment and who ran it, and a clear answer on what Phase 1 covers for data protection, reused in the HLD, so that acceptance is a record and not a promise.

## 2. Acceptance criteria and tests

Test case ids: `TC-API09-019-<letter><nn>`. P = API test (pytest and httpx); E = journey (pytest and httpx, DR-19); S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-API09-019-01 | AC-API-09-24 | Compliance as in FR-030. Given the compliance questions of the Digital Personal Data Protection Act, 2023 and GDPR, when ABC asks what Phase 1 covers, then the answer is the list of FR-030.1 (deletion, memory-only, template-only) and the later-phase list of FR-030.2. | TC-API09-019-P01<br>TC-API09-019-E01 | `TC-API09-019-P01`: `backend/tests/api/test_compliance_answer_matches_fr030.py` (ST-API09-019-IN-04): `test_answer_lists_fr030_1_and_fr030_2`<br>`TC-API09-019-E01`: no E test file of this epic fits this criterion; the cases sit beside the reused class (see Depends on of the cards that make it pass); names fixed from the criterion at pass 2 | ST-API09-019-IN-02, ST-API09-019-IN-04 |
| AC-API09-019-02 | AC-API-09-25 | Reused in the HLD. Given the High-Level Design, when section 15 and its test table are read, then they carry the targets and the proof methods of this epic. | TC-API09-019-P02<br>TC-API09-019-E02 | `TC-API09-019-P02`: `backend/tests/api/test_compliance_answer_matches_fr030.py` (ST-API09-019-IN-04): `test_answer_lists_fr030_1_and_fr030_2`<br>`TC-API09-019-E02`: `backend/tests/e2e/test_acceptance_reports_kept.py` (ST-API09-019-IN-05): `test_hld_section_15_carries_targets` | ST-API09-019-IN-01, ST-API09-019-IN-02, ST-API09-019-IN-04, ST-API09-019-IN-05 |
| AC-API09-019-03 | AC-SEC-API-09-17 (security) | {blue}Test results are kept. Given an acceptance run, when it ends, then the report is stored with date, release, environment and who ran it.{/blue} | TC-API09-019-S01 | `TC-API09-019-S01`: `backend/tests/security/test_report_fields.py` (ST-API09-019-IN-03): `test_report_has_date_release_environment_and_runner` | ST-API09-019-IN-01, ST-API09-019-IN-03 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) | Platform or another epic; reused, not rebuilt | ST-API09-019-IN-03, ST-API09-019-IN-04, ST-API09-019-IN-05 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-API09-019-IN-03: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API09-019-IN-03 | TC-API09-019-S01 (all cases of the story, as placeholders) | `backend/tests/security/test_report_fields.py` |
| 2 | ST-API09-019-IN-04 | TC-API09-019-P01, TC-API09-019-P02 | `backend/tests/api/test_compliance_answer_matches_fr030.py` (tests only) |
| 3 | ST-API09-019-IN-05 | TC-API09-019-E02 | `backend/tests/e2e/test_acceptance_reports_kept.py` (tests only) |
| 4 | ST-API09-019-IN-01 | TC-API09-019-P02, TC-API09-019-E02, TC-API09-019-S01 | AcceptanceReportWriter |
| 5 | ST-API09-019-IN-02 | TC-API09-019-P01, TC-API09-019-E01, TC-API09-019-P02, TC-API09-019-E02 | Document |

## 5. The sub-tasks

### ST-API09-019-IN-01 - AcceptanceReportWriter

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/support/acceptance_report_util.py` - New |
| Classes and methods | `AcceptanceReportWriter`: `write`, `_validate_fields`. Writes `docs/releases/R<n>/acceptance/<date>-<kind>/index.json` plus the attached files |
| What to do | 1. Create `backend/tests/support/acceptance_report_util.py`.<br>2. Build what the LLD names: `AcceptanceReportWriter`: `write`, `_validate_fields`. Writes `docs/releases/R<n>/acceptance/<date>-<kind>/index.json` plus the attached files.<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | `TC-API09-019-P02` (AC-API-09-25) in `backend/tests/api/test_compliance_answer_matches_fr030.py` (card ST-API09-019-IN-04)<br>`TC-API09-019-E02` (AC-API-09-25) in `backend/tests/e2e/test_acceptance_reports_kept.py` (card ST-API09-019-IN-05)<br>`TC-API09-019-S01` (AC-SEC-API-09-17) in `backend/tests/security/test_report_fields.py` (card ST-API09-019-IN-03) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.19 file table row (no steps table for this card) |
| OWASP | {blue}A09 · AC-SEC-API-09-17 · Each acceptance run stores a report with date, release, environment and who ran it (AcceptanceReportWriter.write){/blue} |
| Done when | the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-API-09-17` passes, and `@owasp A09 AC-SEC-API-09-17` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue} |


### ST-API09-019-IN-02 - Document

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `docs/acceptance/compliance-answer.md` - New |
| Classes and methods | Document: Phase 1 list (deletion, memory-only, template-only) and later list (consent, retention, certificate, export, data events); points to Q-015 |
| What to do | 1. Write `docs/acceptance/compliance-answer.md`. The first text is the LLD appendix named in the row above; record the review or walk-through (date and attendees) in the file. |
| Depends on | none inside this epic; skeleton files only |
| Test first | `TC-API09-019-P01` (AC-API-09-24) in `backend/tests/api/test_compliance_answer_matches_fr030.py` (card ST-API09-019-IN-04)<br>`TC-API09-019-E01` (AC-API-09-24): no E test file of this epic fits; the cases sit beside the reused class, names fixed at pass 2<br>`TC-API09-019-P02` (AC-API-09-25) in `backend/tests/api/test_compliance_answer_matches_fr030.py` (card ST-API09-019-IN-04)<br>`TC-API09-019-E02` (AC-API-09-25) in `backend/tests/e2e/test_acceptance_reports_kept.py` (card ST-API09-019-IN-05) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.19 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-019-IN-03 - TestReportFields

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_report_fields.py` - New |
| Classes and methods | `TestReportFields`: `test_report_has_date_release_environment_and_runner` |
| What to do | 1. Create `backend/tests/security/test_report_fields.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-019-S01` (AC-SEC-API-09-17): `test_report_has_date_release_environment_and_runner`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.19 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-API09-019-P01, TC-API09-019-E01, TC-API09-019-P02, TC-API09-019-E02, TC-API09-019-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-019-IN-04 - TestComplianceAnswerMatchesFr030

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_compliance_answer_matches_fr030.py` - New |
| Classes and methods | `TestComplianceAnswerMatchesFr030`: `test_answer_lists_fr030_1_and_fr030_2` |
| What to do | 1. Create `backend/tests/api/test_compliance_answer_matches_fr030.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-019-P01` (AC-API-09-24): `test_answer_lists_fr030_1_and_fr030_2`<br>`TC-API09-019-P02` (AC-API-09-25): `test_answer_lists_fr030_1_and_fr030_2` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.19 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-019-IN-05 - TestAcceptanceReportsKept

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/e2e/test_acceptance_reports_kept.py` - New |
| Classes and methods | `TestAcceptanceReportsKept`: `test_report_stored_after_each_kind_of_run`, `test_hld_section_15_carries_targets` |
| What to do | 1. Create `backend/tests/e2e/test_acceptance_reports_kept.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-019-E02` (AC-API-09-25): `test_hld_section_15_carries_targets` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.19 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-API09-019-IN-01 | AC-API09-019-02, AC-API09-019-03 | TC-API09-019-P02, TC-API09-019-E02, TC-API09-019-S01 | `backend/tests/support/acceptance_report_util.py` | EPIC-API-09 LLD 6.19 |
| ST-API09-019-IN-02 | AC-API09-019-01, AC-API09-019-02 | TC-API09-019-P01, TC-API09-019-E01, TC-API09-019-P02, TC-API09-019-E02 | `docs/acceptance/compliance-answer.md` | EPIC-API-09 LLD 6.19 |
| ST-API09-019-IN-03 | AC-API09-019-03 | TC-API09-019-S01 | `backend/tests/security/test_report_fields.py` | EPIC-API-09 LLD 6.19 |
| ST-API09-019-IN-04 | AC-API09-019-01, AC-API09-019-02 | TC-API09-019-P01, TC-API09-019-E01, TC-API09-019-P02, TC-API09-019-E02 | `backend/tests/api/test_compliance_answer_matches_fr030.py` | EPIC-API-09 LLD 6.19 |
| ST-API09-019-IN-05 | AC-API09-019-02 | TC-API09-019-P02, TC-API09-019-E02 | `backend/tests/e2e/test_acceptance_reports_kept.py` | EPIC-API-09 LLD 6.19 |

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
| 1 | TBD-API09-B09: GDPR applicability (Appendix B B-09) | {blue}Use the Suggested stand-in of the LLD (section 8); change by setting only{/blue} | Open |
| 2 | LLD point Q4 (design): A new `tests/support/` folder holds the report writer. | {blue}Accept; the folder is not checked by the structure checker.{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
