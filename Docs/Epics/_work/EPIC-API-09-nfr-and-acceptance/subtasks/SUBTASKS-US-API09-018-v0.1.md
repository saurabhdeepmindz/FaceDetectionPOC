# Sub-tasks US-API09-018 Security test run and route inventory - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API09-018 Security test run and route inventory (INT) |
| Epic | EPIC-API-09 Non-functional requirements and acceptance |
| Built from | `LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 5 (018-IN-01, 018-IN-02, 018-IN-03, 018-IN-04, 018-IN-05) |
| Cards changed by the register | 1 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a QA lead I want a security test of tenant boundaries, key scope, size and rate limits, error bodies and the route inventory so that every route other than the public list has a guard and a refusal test.

## 2. Acceptance criteria and tests

Test case ids: `TC-API09-018-<letter><nn>`. P = API test (pytest and httpx); E = journey (pytest and httpx, DR-19); S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-API09-018-01 | AC-API-09-23 | Security test. Given the release candidate, when the security test runs, then it covers tenant boundaries, key scope, size and rate limits, error bodies and the route inventory; the report states it is Deepmindz's own test and not an independent penetration test or a certification. | TC-API09-018-P01<br>TC-API09-018-E01 | `TC-API09-018-P01`: `backend/tests/api/test_security_run_contract.py` (ST-API09-018-IN-04): `test_size_rate_error_body_rules_hold`<br>`TC-API09-018-E01`: `backend/tests/e2e/test_security_run_report.py` (ST-API09-018-IN-05): `test_report_states_own_test_not_independent_pentest` | ST-API09-018-IN-01, ST-API09-018-IN-04, ST-API09-018-IN-05 |
| AC-API09-018-02 | AC-SEC-API-09-18 (security) | Route inventory proves guards. Given the security test, when the list of routes is compared with the written public list, then every route other than the public list has a guard and a refusal test. | TC-API09-018-S01 | `TC-API09-018-S01`: `backend/tests/security/test_route_inventory.py` (ST-API09-018-IN-03): `test_every_non_public_route_has_a_guard_and_a_refusal_test` | ST-API09-018-IN-01, ST-API09-018-IN-03 |

Contract used (reference only): C-API09-01.

## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) | Platform or another epic; reused, not rebuilt | ST-API09-018-IN-03, ST-API09-018-IN-04, ST-API09-018-IN-05 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-API09-018-IN-03: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API09-018-IN-03 | TC-API09-018-S01 (all cases of the story, as placeholders) | `backend/tests/security/test_route_inventory.py` |
| 2 | ST-API09-018-IN-04 | TC-API09-018-P01 | `backend/tests/api/test_security_run_contract.py` (tests only) |
| 3 | ST-API09-018-IN-05 | TC-API09-018-E01 | `backend/tests/e2e/test_security_run_report.py` (tests only) |
| 4 | ST-API09-018-IN-01 | TC-API09-018-P01, TC-API09-018-E01, TC-API09-018-S01 | RouteInventory |
| 5 | ST-API09-018-IN-02 | supporting test only | The written public list (health probes and what the baseline |

## 5. The sub-tasks

### ST-API09-018-IN-01 - RouteInventory

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/route_inventory_util.py` - New |
| Classes and methods | `RouteInventory`: `collect`, `unguarded`, `without_refusal_test`. Reads the OpenAPI file of both apps |
| What to do | 1. Create `backend/tests/security/route_inventory_util.py`.<br>2. Build what the LLD names: `RouteInventory`: `collect`, `unguarded`, `without_refusal_test`. Reads the OpenAPI file of both apps.<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | `TC-API09-018-P01` (AC-API-09-23) in `backend/tests/api/test_security_run_contract.py` (card ST-API09-018-IN-04)<br>`TC-API09-018-E01` (AC-API-09-23) in `backend/tests/e2e/test_security_run_report.py` (card ST-API09-018-IN-05)<br>`TC-API09-018-S01` (AC-SEC-API-09-18) in `backend/tests/security/test_route_inventory.py` (card ST-API09-018-IN-03) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.18 file table row (no steps table for this card) |
| OWASP | A01 · AC-SEC-API-09-18 · Every route other than the written public list has a guard and a refusal test (RouteInventory.unguarded) |
| Done when | the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-API-09-18` passes, and `@owasp A01 AC-SEC-API-09-18` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Identifiers in the path: format `^[A-Za-z0-9_-]{1,64}$` refused by `IdentifierPolicy` before the service; the route joins the hostile-input sweep and the company-scope manifest |


### ST-API09-018-IN-02 - The written public list (health probes and what the baseline

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/public_routes.json` - New |
| Classes and methods | The written public list (health probes and what the baseline names) |
| What to do | 1. Create `backend/tests/security/public_routes.json`.<br>2. Build what the LLD names: The written public list (health probes and what the baseline names).<br>3. **Register DR-04:** The written public list has six routes (the public redeem route of `auth_links` is added, DR-04), plus the health probes. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a check that the file loads{/blue} that carries US-API09-018; the story's cases are closed in ST-API09-018-IN-03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.18 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-018-IN-03 - TestRouteInventory

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_route_inventory.py` - New |
| Classes and methods | `TestRouteInventory`: `test_every_non_public_route_has_a_guard_and_a_refusal_test` |
| What to do | 1. Create `backend/tests/security/test_route_inventory.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-API09-018-IN-01 (RouteInventory)<br>Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-018-S01` (AC-SEC-API-09-18): `test_every_non_public_route_has_a_guard_and_a_refusal_test`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.18 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-API09-018-P01, TC-API09-018-E01, TC-API09-018-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-018-IN-04 - TestSecurityRunContract

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_security_run_contract.py` - New |
| Classes and methods | `TestSecurityRunContract`: `test_size_rate_error_body_rules_hold` |
| What to do | 1. Create `backend/tests/api/test_security_run_contract.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-018-P01` (AC-API-09-23): `test_size_rate_error_body_rules_hold` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.18 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-018-IN-05 - TestSecurityRunReport

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/e2e/test_security_run_report.py` - New |
| Classes and methods | `TestSecurityRunReport`: `test_report_states_own_test_not_independent_pentest` |
| What to do | 1. Create `backend/tests/e2e/test_security_run_report.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-018-E01` (AC-API-09-23): `test_report_states_own_test_not_independent_pentest` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.18 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-API09-018-IN-01 | AC-API09-018-01, AC-API09-018-02 | TC-API09-018-P01, TC-API09-018-E01, TC-API09-018-S01 | `backend/tests/security/route_inventory_util.py` | EPIC-API-09 LLD 6.18 |
| ST-API09-018-IN-02 | - | - | `backend/tests/security/public_routes.json` | EPIC-API-09 LLD 6.18 |
| ST-API09-018-IN-03 | AC-API09-018-02 | TC-API09-018-S01 | `backend/tests/security/test_route_inventory.py` | EPIC-API-09 LLD 6.18 |
| ST-API09-018-IN-04 | AC-API09-018-01 | TC-API09-018-P01, TC-API09-018-E01 | `backend/tests/api/test_security_run_contract.py` | EPIC-API-09 LLD 6.18 |
| ST-API09-018-IN-05 | AC-API09-018-01 | TC-API09-018-P01, TC-API09-018-E01 | `backend/tests/e2e/test_security_run_report.py` | EPIC-API-09 LLD 6.18 |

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
| 1 | ST-API09-018-IN-02: register DR-04 applied. LLD says: public list of the baseline (five routes). | {blue}Written as the register says: The written public list has six routes (the public redeem route of `auth_links` is added, DR-04), plus the health probes.{/blue} | Register DR-04 (decided) |
| 2 | LLD point B-08: Security test against the penetration test of the offer document. | {blue}Record Q-018's answer; criteria are marked CR-baseline.{/blue} | Open |
| 3 | `RouteInventory` (this epic) and `RouteInventoryHelper` (ST-SEC01-001-BE-10) both list routes; one owner per class (DR-01). | {blue}`RouteInventory` calls the EPIC-SEC-01 helper and adds the refusal-test check{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
