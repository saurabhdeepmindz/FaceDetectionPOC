# Sub-tasks US-API09-012 Release security gates - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API09-012 Release security gates (BE) |
| Epic | EPIC-API-09 Non-functional requirements and acceptance |
| Built from | `LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 7 (012-BE-01, 012-BE-02, 012-BE-03, 012-BE-04, 012-BE-05, 012-BE-06, 012-BE-07) |
| Cards changed by the register | 2 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a QA lead I want the release gate to run container scan, dependency audit, the API checklist and the key and tenant boundary test, store the reports and stop the release on a critical or high finding with a fix, so that no release goes out unchecked.

## 2. Acceptance criteria and tests

Test case ids: `TC-API09-012-<letter><nn>`. J = unit test (pytest, beside the code); P = API test (pytest and httpx); S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-API09-012-01 | AC-API-09-17 | Release security checks. Given a release candidate, when the release gate runs, then container scan, dependency audit, the API checklist and the key and tenant boundary test have all run and their reports are stored; a critical or high finding with a fix stops the release. | TC-API09-012-J01<br>TC-API09-012-P01 | `TC-API09-012-J01`: `backend/libs/deployment/policies/test_release_gate_policy.py` (ST-API09-012-BE-05): `test_critical_with_fix_stops`, `test_missing_report_stops`, `test_clean_passes`<br>`TC-API09-012-P01`: `backend/tests/api/test_release_gate_reports.py` (ST-API09-012-BE-06): `test_all_four_reports_stored` | ST-API09-012-BE-01, ST-API09-012-BE-02, ST-API09-012-BE-05, ST-API09-012-BE-06 |
| AC-API09-012-02 | AC-SEC-API-09-13 (security) | Scans stop the release. Given a build with a critical or high finding that has a fix, when the pipeline runs, then the release is stopped; a bill of materials exists for each release. | TC-API09-012-S01 | `TC-API09-012-S01`: `backend/tests/security/test_release_gate_stops.py` (ST-API09-012-BE-07): `test_build_with_critical_finding_with_fix_is_stopped`, `test_bill_of_materials_exists_per_release` | ST-API09-012-BE-01, ST-API09-012-BE-07 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-API09-019-IN-01 | US-API09-019 - AcceptanceReportWriter | ST-API09-012-BE-01 |
| Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) | Platform or another epic; reused, not rebuilt | ST-API09-012-BE-06, ST-API09-012-BE-07 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-API09-012-BE-07: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API09-012-BE-07 | TC-API09-012-S01 (all cases of the story, as placeholders) | `backend/tests/security/test_release_gate_stops.py` |
| 2 | ST-API09-012-BE-05 | TC-API09-012-J01 | `backend/libs/deployment/policies/test_release_gate_policy.py` (tests only) |
| 3 | ST-API09-012-BE-06 | TC-API09-012-P01 | `backend/tests/api/test_release_gate_reports.py` (tests only) |
| 4 | ST-API09-012-BE-02 | TC-API09-012-J01, TC-API09-012-P01 | ReleaseGateCommand |
| 5 | ST-API09-012-BE-01 | TC-API09-012-J01, TC-API09-012-P01, TC-API09-012-S01 | ReleaseGatePolicy |
| 6 | ST-API09-012-BE-03 | supporting test only | Maps each item of the API checklist to a control of the secu |
| 7 | ST-API09-012-BE-04 | supporting test only | Stand-in until the file exists |

## 5. The sub-tasks

### ST-API09-012-BE-01 - ReleaseGatePolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/deployment/policies/release_gate_policy.py` - New |
| Classes and methods | `ReleaseGatePolicy`: `decide`. `decide(findings)` returns stop or pass; critical or high with a fix stops; a missing report stops |
| What to do | 1. Create `backend/libs/deployment/policies/release_gate_policy.py`.<br>2. Build what the LLD names: `ReleaseGatePolicy`: `decide`. `decide(findings)` returns stop or pass; critical or high with a fix stops; a missing report stops.<br>3. Steps of ReleaseGatePolicy.decide (LLD 6.12): 1. Check that the four reports exist: container scan, dependency audit, API checklist, key and tenant boundary test (control A06). 2. Stop when any finding is critical or high and has a fix. 3. Stop when the bill of materials of the release is missing. 4. Return `pass` with the list of accepted gaps; the command writes the summary.<br>4. **Register DR-21:** `libs/deployment` is a new library (layer 1) with one line in `structure.config.json` (DR-21). EPIC-API-08 owns the door `__init__.py`; this card adds files under `policies/` only.<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-API09-012-BE-02 (ReleaseGateCommand)<br>ST-API09-019-IN-01 (AcceptanceReportWriter) - story 019 |
| Test first | `TC-API09-012-J01` (AC-API-09-17) in `backend/libs/deployment/policies/test_release_gate_policy.py` (card ST-API09-012-BE-05)<br>`TC-API09-012-P01` (AC-API-09-17) in `backend/tests/api/test_release_gate_reports.py` (card ST-API09-012-BE-06)<br>`TC-API09-012-S01` (AC-SEC-API-09-13) in `backend/tests/security/test_release_gate_stops.py` (card ST-API09-012-BE-07) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 steps table (ReleaseGatePolicy.decide) |
| OWASP | A06 · AC-SEC-API-09-13 · A critical or high finding with a fix stops the release; a bill of materials exists per release (ReleaseGatePolicy.decide) |
| Done when | the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-API-09-13` passes, and `@owasp A06 AC-SEC-API-09-13` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-012-BE-02 - ReleaseGateCommand

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/control_panel/commands/release_gate_command.py` - New |
| Classes and methods | `ReleaseGateCommand`: `run`. Reads the container scan, dependency audit, API checklist and boundary-test reports; stores the summary (slice 6.19) |
| What to do | 1. Create `backend/apps/control_panel/commands/release_gate_command.py`.<br>2. Build what the LLD names: `ReleaseGateCommand`: `run`. Reads the container scan, dependency audit, API checklist and boundary-test reports; stores the summary (slice 6.19).<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | `TC-API09-012-J01` (AC-API-09-17) in `backend/libs/deployment/policies/test_release_gate_policy.py` (card ST-API09-012-BE-05)<br>`TC-API09-012-P01` (AC-API-09-17) in `backend/tests/api/test_release_gate_reports.py` (card ST-API09-012-BE-06) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: {blue}a case that makes the second write fail and shows the first is undone{/blue} (supporting; runs in `TestRollback` where the story has one) |


### ST-API09-012-BE-03 - Maps each item of the API checklist to a control of the secu

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/api_checklist_map.json` - New |
| Classes and methods | Maps each item of the API checklist to a control of the secure coding baseline; no compliance claim |
| What to do | 1. Create `backend/tests/security/api_checklist_map.json`.<br>2. Build what the LLD names: Maps each item of the API checklist to a control of the secure coding baseline; no compliance claim. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a check that the file loads{/blue} that carries US-API09-012; the story's cases are closed in ST-API09-012-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-012-BE-04 - Stand-in until the file exists

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `Jenkinsfile` - Extend (file created by EPIC-SEC-01 ST-SEC01-023-BE-05) |
| Classes and methods | Stand-in until the file exists: the stage is a script step that calls `ReleaseGateCommand` |
| What to do | 1. Extend `Jenkinsfile`.<br>2. Build what the LLD names: Stand-in until the file exists: the stage is a script step that calls `ReleaseGateCommand`. |
| Depends on | ST-API09-012-BE-02 (ReleaseGateCommand) |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-API09-012; the story's cases are closed in ST-API09-012-BE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-012-BE-05 - TestReleaseGatePolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/deployment/policies/test_release_gate_policy.py` - New |
| Classes and methods | `TestReleaseGatePolicy`: `test_critical_with_fix_stops`, `test_missing_report_stops`, `test_clean_passes` |
| What to do | 1. Create `backend/libs/deployment/policies/test_release_gate_policy.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. **Register DR-21:** `libs/deployment` is a new library (layer 1) with one line in `structure.config.json` (DR-21). EPIC-API-08 owns the door `__init__.py`; this card adds files under `policies/` only. |
| Depends on | ST-API09-012-BE-01 (ReleaseGatePolicy) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-012-J01` (AC-API-09-17): `test_critical_with_fix_stops`, `test_missing_report_stops`, `test_clean_passes` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-012-BE-06 - TestReleaseGateReports

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_release_gate_reports.py` - New |
| Classes and methods | `TestReleaseGateReports`: `test_all_four_reports_stored` |
| What to do | 1. Create `backend/tests/api/test_release_gate_reports.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-012-P01` (AC-API-09-17): `test_all_four_reports_stored` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-012-BE-07 - TestReleaseGateStops

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_release_gate_stops.py` - New |
| Classes and methods | `TestReleaseGateStops`: `test_build_with_critical_finding_with_fix_is_stopped`, `test_bill_of_materials_exists_per_release` |
| What to do | 1. Create `backend/tests/security/test_release_gate_stops.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-012-S01` (AC-SEC-API-09-13): `test_build_with_critical_finding_with_fix_is_stopped`, `test_bill_of_materials_exists_per_release`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.12 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-API09-012-J01, TC-API09-012-P01, TC-API09-012-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-API09-012-BE-01 | AC-API09-012-01, AC-API09-012-02 | TC-API09-012-J01, TC-API09-012-P01, TC-API09-012-S01 | `backend/libs/deployment/policies/release_gate_policy.py` | EPIC-API-09 LLD 6.12 |
| ST-API09-012-BE-02 | AC-API09-012-01 | TC-API09-012-J01, TC-API09-012-P01 | `backend/apps/control_panel/commands/release_gate_command.py` | EPIC-API-09 LLD 6.12 |
| ST-API09-012-BE-03 | - | - | `backend/tests/security/api_checklist_map.json` | EPIC-API-09 LLD 6.12 |
| ST-API09-012-BE-04 | - | - | `Jenkinsfile` | EPIC-API-09 LLD 6.12 |
| ST-API09-012-BE-05 | AC-API09-012-01 | TC-API09-012-J01, TC-API09-012-P01 | `backend/libs/deployment/policies/test_release_gate_policy.py` | EPIC-API-09 LLD 6.12 |
| ST-API09-012-BE-06 | AC-API09-012-01 | TC-API09-012-J01, TC-API09-012-P01 | `backend/tests/api/test_release_gate_reports.py` | EPIC-API-09 LLD 6.12 |
| ST-API09-012-BE-07 | AC-API09-012-02 | TC-API09-012-S01 | `backend/tests/security/test_release_gate_stops.py` | EPIC-API-09 LLD 6.12 |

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
| 1 | ST-API09-012-BE-01: register DR-21 applied. | {blue}`libs/deployment` is a new library (layer 1) with one line in `structure.config.json` (DR-21). EPIC-API-08 owns the door `__init__.py`; this card adds files under `policies/` only.{/blue} | Register DR-21 (decided) |
| 2 | ST-API09-012-BE-05: register DR-21 applied. | {blue}`libs/deployment` is a new library (layer 1) with one line in `structure.config.json` (DR-21). EPIC-API-08 owns the door `__init__.py`; this card adds files under `policies/` only.{/blue} | Register DR-21 (decided) |
| 3 | TBD-API09-B07: API checklist mapping (Appendix B B-07) | {blue}Use the Suggested stand-in of the LLD (section 8); change by setting only{/blue} | Open |
| 4 | LLD point B-07: OWASP API checklist mapping. | {blue}Map to baseline controls; keep the wording 'secure coding baseline'.{/blue} | Open |
| 5 | LLD point Q3 (design): `libs/deployment` is created by EPIC-API-08; this epic adds two policy files. | {blue}EPIC-API-08 owns the door; this epic adds files under `policies/` only.{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
