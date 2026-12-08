# Sub-tasks US-API09-011 Check administrator second factor and sign-in limits - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API09-011 Check administrator second factor and sign-in limits (INT) |
| Epic | EPIC-API-09 Non-functional requirements and acceptance |
| Built from | `LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 3 (011-IN-01, 011-IN-02, 011-IN-03) |
| Cards changed by the register | 1 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a Platform Super Admin I want the administrator sign-in to need a second code and to lock after 5 wrong tries without revealing whether an account exists, checked as part of acceptance.

## 2. Acceptance criteria and tests

Test case ids: `TC-API09-011-<letter><nn>`. P = API test (pytest and httpx); E = journey (pytest and httpx, DR-19); S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-API09-011-01 | AC-API-09-16 | Administrator second factor. Given an administrator with the right password, when no valid second code is given, then no session is created (built and tested in EPIC-LGN-01). | TC-API09-011-P01<br>TC-API09-011-E01 | `TC-API09-011-P01`: `backend/tests/api/test_signin_rate_limit.py` (ST-API09-011-IN-03): `test_repeated_signin_calls_limited`<br>`TC-API09-011-E01`: `backend/tests/e2e/test_admin_second_factor.py` (ST-API09-011-IN-02): `test_right_password_without_valid_code_creates_no_session` | ST-API09-011-IN-02, ST-API09-011-IN-03 |
| AC-API09-011-02 | AC-SEC-API-09-08 (security) | Sign-in limits. Given 5 wrong sign-ins or repeated sign-in calls, when another is tried, then the account is locked and the answer does not say whether the account exists. | TC-API09-011-S01 | `TC-API09-011-S01`: `backend/tests/security/test_admin_signin_limits.py` (ST-API09-011-IN-01): `test_five_wrong_signins_lock_and_message_does_not_reveal_account` | ST-API09-011-IN-01 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) | Platform or another epic; reused, not rebuilt | ST-API09-011-IN-01, ST-API09-011-IN-02, ST-API09-011-IN-03 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-API09-011-IN-01: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API09-011-IN-01 | TC-API09-011-S01 (all cases of the story, as placeholders) | `backend/tests/security/test_admin_signin_limits.py` |
| 2 | ST-API09-011-IN-02 | TC-API09-011-E01 | `backend/tests/e2e/test_admin_second_factor.py` (tests only) |
| 3 | ST-API09-011-IN-03 | TC-API09-011-P01 | `backend/tests/api/test_signin_rate_limit.py` (tests only) |

## 5. The sub-tasks

### ST-API09-011-IN-01 - TestAdminSignInLimits

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_admin_signin_limits.py` - New |
| Classes and methods | `TestAdminSignInLimits`: `test_five_wrong_signins_lock_and_message_does_not_reveal_account` |
| What to do | 1. Create `backend/tests/security/test_admin_signin_limits.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`.<br>3. **Register DR-05:** `SignInService` is owned by EPIC-LGN-01; `AccountLockPolicy` by EPIC-SEC-01. This card checks them from outside. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-011-S01` (AC-SEC-API-09-08): `test_five_wrong_signins_lock_and_message_does_not_reveal_account`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.11 file table row (no steps table for this card) |
| OWASP | A07 · AC-SEC-API-09-08 · Five wrong sign-ins lock the account and the answer does not say whether the account exists (SignInService.sign_in) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-API09-011-P01, TC-API09-011-E01, TC-API09-011-S01; the security test `S01` of `AC-SEC-API-09-08` passes, and `@owasp A07 AC-SEC-API-09-08` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-011-IN-02 - TestAdminSecondFactor

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/e2e/test_admin_second_factor.py` - New |
| Classes and methods | `TestAdminSecondFactor`: `test_right_password_without_valid_code_creates_no_session` |
| What to do | 1. Create `backend/tests/e2e/test_admin_second_factor.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-011-E01` (AC-API-09-16): `test_right_password_without_valid_code_creates_no_session` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.11 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-011-IN-03 - TestSigninRateLimit

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_signin_rate_limit.py` - New |
| Classes and methods | `TestSigninRateLimit`: `test_repeated_signin_calls_limited` |
| What to do | 1. Create `backend/tests/api/test_signin_rate_limit.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-011-P01` (AC-API-09-16): `test_repeated_signin_calls_limited` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.11 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-API09-011-IN-01 | AC-API09-011-02 | TC-API09-011-S01 | `backend/tests/security/test_admin_signin_limits.py` | EPIC-API-09 LLD 6.11 |
| ST-API09-011-IN-02 | AC-API09-011-01 | TC-API09-011-P01, TC-API09-011-E01 | `backend/tests/e2e/test_admin_second_factor.py` | EPIC-API-09 LLD 6.11 |
| ST-API09-011-IN-03 | AC-API09-011-01 | TC-API09-011-P01, TC-API09-011-E01 | `backend/tests/api/test_signin_rate_limit.py` | EPIC-API-09 LLD 6.11 |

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
| 1 | ST-API09-011-IN-01: register DR-05 applied. LLD says: Reuse SignInService and AccountLockPolicy (EPIC-SEC-01, EPIC-LGN-01). | {blue}Written as the register says: `SignInService` is owned by EPIC-LGN-01; `AccountLockPolicy` by EPIC-SEC-01. This card checks them from outside.{/blue} | Register DR-05 (decided) |
| 2 | TBD-API09-B14: recovery codes wording (Appendix B B-14) | {blue}Use the Suggested stand-in of the LLD (section 8); change by setting only{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
