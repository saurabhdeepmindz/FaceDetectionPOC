# Sub-tasks US-API09-008 Alert on repeated refusals - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API09-008 Alert on repeated refusals (BE) |
| Epic | EPIC-API-09 Non-functional requirements and acceptance |
| Built from | `LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 4 (008-BE-01, 008-BE-02, 008-BE-03, 008-BE-04) |
| Cards changed by the register | 2 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a security reviewer I want an alert when failed key use or refusals pass the stated threshold so that the named owner can act.

## 2. Acceptance criteria and tests

Test case ids: `TC-API09-008-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-API09-008-01 | AC-SEC-API-09-12 (security) | Alerts on repeated refusals. Given repeated failed key use or refusals above the stated threshold, when it happens, then an alert goes to the named owner. | TC-API09-008-S01 | `TC-API09-008-S01`: `backend/tests/security/test_refusal_alert.py` (ST-API09-008-BE-04): `test_repeated_failed_key_use_sends_alert_to_owner` | ST-API09-008-BE-01, ST-API09-008-BE-04 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) | Platform or another epic; reused, not rebuilt | ST-API09-008-BE-04 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-API09-008-BE-04: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API09-008-BE-04 | TC-API09-008-S01 (all cases of the story, as placeholders) | `backend/tests/security/test_refusal_alert.py` |
| 2 | ST-API09-008-BE-03 | - | `backend/libs/observability/policies/test_refusal_alert_policy.py` (tests only) |
| 3 | ST-API09-008-BE-01 | TC-API09-008-S01 | RefusalAlertPolicy |
| 4 | ST-API09-008-BE-02 | supporting test only | Prometheus rule |

## 5. The sub-tasks

### ST-API09-008-BE-01 - RefusalAlertPolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/observability/policies/refusal_alert_policy.py` - New |
| Classes and methods | `RefusalAlertPolicy`: `should_alert`. `should_alert(count, window_seconds, threshold)`; threshold and owner from settings (stated threshold is open: section 11) |
| What to do | 1. Create `backend/libs/observability/policies/refusal_alert_policy.py`.<br>2. Build what the LLD names: `RefusalAlertPolicy`: `should_alert`. `should_alert(count, window_seconds, threshold)`; threshold and owner from settings (stated threshold is open: section 11).<br>3. **Register DR-18:** Suggested values are fixed as settings by DR-18: 20 refusals from one key in 5 minutes. The owner is read from settings.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | `TC-API09-008-S01` (AC-SEC-API-09-12) in `backend/tests/security/test_refusal_alert.py` (card ST-API09-008-BE-04) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table row (no steps table for this card) |
| OWASP | A09 · AC-SEC-API-09-12 · Repeated refusals above the stated threshold alert the named owner (RefusalAlertPolicy.should_alert) |
| Done when | the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-API-09-12` passes, and `@owasp A09 AC-SEC-API-09-12` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue} |


### ST-API09-008-BE-02 - Prometheus rule

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `deploy/monitoring/alert_rules.yml` - New |
| Classes and methods | Prometheus rule: refusals above the threshold in the window notify the named owner |
| What to do | 1. Create `deploy/monitoring/alert_rules.yml`.<br>2. Build what the LLD names: Prometheus rule: refusals above the threshold in the window notify the named owner.<br>3. **Register DR-21:** Path `deploy/monitoring/alert_rules.yml` is in the new top-level folder `deploy/monitoring/` (DR-21). Threshold 20 refusals from one key in 5 minutes (DR-18). |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-API09-008; the story's cases are closed in ST-API09-008-BE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue} |


### ST-API09-008-BE-03 - TestRefusalAlertPolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/observability/policies/test_refusal_alert_policy.py` - New |
| Classes and methods | `TestRefusalAlertPolicy`: `test_above_threshold_alerts`, `test_below_does_not` |
| What to do | 1. Create `backend/libs/observability/policies/test_refusal_alert_policy.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | ST-API09-008-BE-01 (RefusalAlertPolicy) |
| Test first | This card holds the tests; write them first. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-008-BE-04 - TestRefusalAlert

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_refusal_alert.py` - New |
| Classes and methods | `TestRefusalAlert`: `test_repeated_failed_key_use_sends_alert_to_owner` |
| What to do | 1. Create `backend/tests/security/test_refusal_alert.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-008-S01` (AC-SEC-API-09-12): `test_repeated_failed_key_use_sends_alert_to_owner`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-API09-008-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-API09-008-BE-01 | AC-API09-008-01 | TC-API09-008-S01 | `backend/libs/observability/policies/refusal_alert_policy.py` | EPIC-API-09 LLD 6.8 |
| ST-API09-008-BE-02 | - | - | `deploy/monitoring/alert_rules.yml` | EPIC-API-09 LLD 6.8 |
| ST-API09-008-BE-03 | - | - | `backend/libs/observability/policies/test_refusal_alert_policy.py` | EPIC-API-09 LLD 6.8 |
| ST-API09-008-BE-04 | AC-API09-008-01 | TC-API09-008-S01 | `backend/tests/security/test_refusal_alert.py` | EPIC-API-09 LLD 6.8 |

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
| 1 | ST-API09-008-BE-01: register DR-18 applied. LLD says: threshold and owner not stated (open point Q1). | {blue}Written as the register says: Suggested values are fixed as settings by DR-18: 20 refusals from one key in 5 minutes. The owner is read from settings.{/blue} | Register DR-18 (decided) |
| 2 | ST-API09-008-BE-02: register DR-21 applied. | {blue}Path `deploy/monitoring/alert_rules.yml` is in the new top-level folder `deploy/monitoring/` (DR-21). Threshold 20 refusals from one key in 5 minutes (DR-18).{/blue} | Register DR-21 (decided) |
| 3 | LLD point Q1 (design): The alert threshold and owner for repeated refusals are not stated. | {blue}Suggest 20 refusals from one key in 5 minutes to the named platform owner; settings, not code.{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
