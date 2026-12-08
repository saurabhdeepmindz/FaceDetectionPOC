# Sub-tasks US-API09-005 Monthly allowance and suspended tenants are refused cleanly - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API09-005 Monthly allowance and suspended tenants are refused cleanly (BE) |
| Epic | EPIC-API-09 Non-functional requirements and acceptance |
| Built from | `LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 4 (005-BE-01, 005-BE-02, 005-BE-03, 005-BE-04) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a Tenant Admin I want checks to be accepted until my monthly allowance is reached, and refused with a clear code when it is exceeded or the tenant is suspended, so that nothing is lost half-way.

## 2. Acceptance criteria and tests

Test case ids: `TC-API09-005-<letter><nn>`. J = unit test (pytest, beside the code); P = API test (pytest and httpx); S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-API09-005-01 | AC-API-09-01 | Monthly volume. Given a tenant with a monthly allowance of 300,000 and a day of 10,000 checks, when the month runs, then no check is refused for allowance before the allowance is reached; the unit (checks or photos) follows the answer to Q-001. | TC-API09-005-J01<br>TC-API09-005-P01 | `TC-API09-005-J01`: `backend/libs/usage/policies/test_allowance_unit_policy.py` (ST-API09-005-BE-02): `test_checks_unit`, `test_photos_unit`<br>`TC-API09-005-P01`: `backend/tests/api/test_allowance_refusal.py` (ST-API09-005-BE-03): `test_no_refusal_before_allowance_reached_for_10000_a_day` | ST-API09-005-BE-01, ST-API09-005-BE-02, ST-API09-005-BE-03 |
| AC-API09-005-02 | AC-SEC-API-09-02 (security) | Allowance refusal is controlled. Given a tenant over its allowance or suspended, when a check is sent, then it is refused with `ALLOWANCE_EXCEEDED` or `TENANT_SUSPENDED` in the standard body and writes no partial result. | TC-API09-005-S01 | `TC-API09-005-S01`: `backend/tests/security/test_allowance_and_suspension.py` (ST-API09-005-BE-04): `test_over_allowance_or_suspended_refused_with_standard_body_and_no_partial_result` | ST-API09-005-BE-04 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) | Platform or another epic; reused, not rebuilt | ST-API09-005-BE-03, ST-API09-005-BE-04 |
| Reuse LimitsService (EPIC-PLT-02) | Platform or another epic; reused, not rebuilt | ST-API09-005-BE-04 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-API09-005-BE-04: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API09-005-BE-04 | TC-API09-005-S01 (all cases of the story, as placeholders) | `backend/tests/security/test_allowance_and_suspension.py` |
| 2 | ST-API09-005-BE-02 | TC-API09-005-J01 | `backend/libs/usage/policies/test_allowance_unit_policy.py` (tests only) |
| 3 | ST-API09-005-BE-03 | TC-API09-005-P01 | `backend/tests/api/test_allowance_refusal.py` (tests only) |
| 4 | ST-API09-005-BE-01 | TC-API09-005-J01, TC-API09-005-P01 | AllowanceUnitPolicy |

## 5. The sub-tasks

### ST-API09-005-BE-01 - AllowanceUnitPolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/usage/policies/allowance_unit_policy.py` - New |
| Classes and methods | `AllowanceUnitPolicy`: `count_for_check`. Returns 1 when the unit is checks, the photo count when it is photos; setting `ALLOWANCE_UNIT` (stand-in default `checks`) |
| What to do | 1. Create `backend/libs/usage/policies/allowance_unit_policy.py`.<br>2. Build what the LLD names: `AllowanceUnitPolicy`: `count_for_check`. Returns 1 when the unit is checks, the photo count when it is photos; setting `ALLOWANCE_UNIT` (stand-in default `checks`).<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | `TC-API09-005-J01` (AC-API-09-01) in `backend/libs/usage/policies/test_allowance_unit_policy.py` (card ST-API09-005-BE-02)<br>`TC-API09-005-P01` (AC-API-09-01) in `backend/tests/api/test_allowance_refusal.py` (card ST-API09-005-BE-03) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue} |


### ST-API09-005-BE-02 - TestAllowanceUnitPolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/usage/policies/test_allowance_unit_policy.py` - New |
| Classes and methods | `TestAllowanceUnitPolicy`: `test_checks_unit`, `test_photos_unit` |
| What to do | 1. Create `backend/libs/usage/policies/test_allowance_unit_policy.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | ST-API09-005-BE-01 (AllowanceUnitPolicy) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-005-J01` (AC-API-09-01): `test_checks_unit`, `test_photos_unit` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-005-BE-03 - TestAllowanceRefusal

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_allowance_refusal.py` - New |
| Classes and methods | `TestAllowanceRefusal`: `test_no_refusal_before_allowance_reached_for_10000_a_day` |
| What to do | 1. Create `backend/tests/api/test_allowance_refusal.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-005-P01` (AC-API-09-01): `test_no_refusal_before_allowance_reached_for_10000_a_day` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-005-BE-04 - TestAllowanceAndSuspension

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_allowance_and_suspension.py` - New |
| Classes and methods | `TestAllowanceAndSuspension`: `test_over_allowance_or_suspended_refused_with_standard_body_and_no_partial_result`. Calls `LimitsService.check_allowance` through the public routes |
| What to do | 1. Create `backend/tests/security/test_allowance_and_suspension.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | Reuse LimitsService (EPIC-PLT-02)<br>Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-005-S01` (AC-SEC-API-09-02): `test_over_allowance_or_suspended_refused_with_standard_body_and_no_partial_result`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table row (no steps table for this card) |
| OWASP | A04 · AC-SEC-API-09-02 · Over-allowance or suspended tenant is refused with a controlled code and no partial result (LimitsService.check_allowance) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-API09-005-J01, TC-API09-005-P01, TC-API09-005-S01; the security test `S01` of `AC-SEC-API-09-02` passes, and `@owasp A04 AC-SEC-API-09-02` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-API09-005-BE-01 | AC-API09-005-01 | TC-API09-005-J01, TC-API09-005-P01 | `backend/libs/usage/policies/allowance_unit_policy.py` | EPIC-API-09 LLD 6.5 |
| ST-API09-005-BE-02 | AC-API09-005-01 | TC-API09-005-J01, TC-API09-005-P01 | `backend/libs/usage/policies/test_allowance_unit_policy.py` | EPIC-API-09 LLD 6.5 |
| ST-API09-005-BE-03 | AC-API09-005-01 | TC-API09-005-J01, TC-API09-005-P01 | `backend/tests/api/test_allowance_refusal.py` | EPIC-API-09 LLD 6.5 |
| ST-API09-005-BE-04 | AC-API09-005-02 | TC-API09-005-S01 | `backend/tests/security/test_allowance_and_suspension.py` | EPIC-API-09 LLD 6.5 |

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
| 1 | TBD-API09-B01: unit of the 300,000 (Appendix B B-01, Q-001) | {blue}Use the Suggested stand-in of the LLD (section 8); change by setting only{/blue} | Open |
| 2 | LLD point B-01: Whether the 300,000 counts checks or photos (Q-001). | {blue}Wait for Q-001; keep `ALLOWANCE_UNIT = checks` and the sizing for both readings.{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
