# Sub-tasks US-SEC01-028 Security test set run per release - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-028 Security test set run per release (INT) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 5 (028-IN-01, 028-IN-02, 028-IN-03, 028-IN-04, 028-IN-05) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a QA lead I want one security test set run on every release, with the route inventory and the tenant-boundary, role, header, injection and session tests, whose results EPIC-API-09 takes as the security test of acceptance.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-028-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-028-01 | AC-SEC-PLT-01 (security) | Given a caller without the permission, when they call any protected route, then the server refuses with the standard error and writes a security-log entry. No route is open unless it is on the written public list (health check, sign-in, set-password, forgot-password, second-factor). | TC-SEC01-028-S01 | `TC-SEC01-028-S01`: `backend/tests/security/test_route_inventory.py`, `backend/tests/security/test_fail_closed.py` (ST-SEC01-001-BE-10): `test_every_route_has_guard_or_public_entry` | ST-SEC01-028-IN-03, ST-SEC01-001-BE-10 (also ST-SEC01-001-BE-05, ST-SEC01-001-BE-10) |
| AC-SEC01-028-02 | AC-SEC-PLT-03 (security) | Given a button hidden for a role (Platform Support 10002 and Viewer 20002 have no admin actions), when the same action is called directly on the API as that role, then it is refused. | TC-SEC01-028-S02 | `TC-SEC01-028-S02`: `backend/tests/security/test_role_direct_calls.py` (ST-SEC01-003-BE-04): `test_direct_call_refused` | ST-SEC01-028-IN-03, ST-SEC01-003-BE-04 (also ST-SEC01-003-BE-02) |

Security criteria: none. Test pack; the security criteria are built in the platform stories.
Contract used (reference only): C-SEC01-01.

## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-001-BE-10 | US-SEC01-001 - RouteInventoryHelper, TestRouteInventory | ST-SEC01-028-IN-03 |
| ST-SEC01-006-BE-05 | US-SEC01-006 - StaticRulesGate | ST-SEC01-028-IN-03 |
| ST-SEC01-017-BE-04 | US-SEC01-017 - LogScanGate | ST-SEC01-028-IN-03 |
| ST-SEC01-023-BE-01 | US-SEC01-023 - GateResult, SecretsScanGate | ST-SEC01-028-IN-03 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-028-IN-03: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-028-IN-03 | see pack card (all cases of the story, as placeholders) | `backend/scripts/run_security_suite.py` |
| 2 | ST-SEC01-028-IN-02 | - | `backend/tests/security/test_standard_error_body.py` (tests only) |
| 3 | ST-SEC01-028-IN-05 | - | `frontend/tests/e2e/standard-error.spec.ts` (tests only) |
| 4 | ST-SEC01-028-IN-01 | supporting test only | SecurityTestKit |
| 5 | ST-SEC01-028-IN-04 | unit file `test_security_report.py` | SecurityReportBuilder |
| 6 | ST-SEC01-028-IN-03 | supporting test only | SecuritySuiteRunner |

## 5. The sub-tasks

### ST-SEC01-028-IN-01 - SecurityTestKit

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/conftest.py` - New<br>`backend/pyproject.toml` - Extend (exists in skeleton) |
| Classes and methods | **SecurityTestKit**: `make_tenant()`, `client_as(role)`, `key_for(tenant)`, fake clock fixture; pytest marker `security` |
| What to do | 1. Create `backend/tests/security/conftest.py`; Extend `backend/pyproject.toml`.<br>2. Build what the LLD names: SecurityTestKit: `make_tenant()`, `client_as(role)`, `key_for(tenant)`, fake clock fixture; pytest marker `security`.<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-SEC01-028; the story's cases are closed in ST-SEC01-028-IN-03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-028-IN-02 - TestStandardErrorBody

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_standard_error_body.py` - New |
| Classes and methods | **TestStandardErrorBody**: `test_every_route_error_body_is_standard(route)` contract test of C-SEC01-01 |
| What to do | 1. Create `backend/tests/security/test_standard_error_body.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) |
| Test first | This card holds the tests; write them first. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-028-IN-03 - SecuritySuiteRunner

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/scripts/run_security_suite.py` - New<br>`scripts/check.sh` - Extend (exists in skeleton)<br>`Makefile` - Extend (exists in skeleton) |
| Classes and methods | **SecuritySuiteRunner**: `run()` route inventory, `pytest -m security`, gates, then `SecurityReportBuilder.build`; `make security` |
| What to do | 1. Create `backend/scripts/run_security_suite.py`; Extend `scripts/check.sh`; Extend `Makefile`.<br>2. Build what the LLD names: SecuritySuiteRunner: `run()` route inventory, `pytest -m security`, gates, then `SecurityReportBuilder.build`; `make security`.<br>3. Steps of SecuritySuiteRunner.run (LLD 6.7): 1. List the routes of both apps and compare with the guard table and the public list 2. Run `pytest -m security` (tenant boundary, role, header, injection, session tests and every S test of this LLD) 3. Run the static gates: static rules, secrets, log scan 4. Check that every error body of a forced error is the standard body (C-SEC01-01) 5. Write one report into `docs/releases/R<n>/sprints/S<nn>/test-results/security/` and hand it to EPIC-API-09<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-001-BE-10 (RouteInventoryHelper) - story 001<br>ST-SEC01-006-BE-05 (StaticRulesGate) - story 006<br>ST-SEC01-017-BE-04 (LogScanGate) - story 017<br>ST-SEC01-023-BE-01 (SecretsScanGate) - story 023<br>ST-SEC01-028-IN-01 (SecurityTestKit)<br>ST-SEC01-028-IN-02 (TestStandardErrorBody)<br>ST-SEC01-028-IN-04 (SecurityReportBuilder) |
| Test first | This is the test-pack card of the story: it closes the story's tests. Cases: TC-SEC01-028-S01, TC-SEC01-028-S02. They run through the suite this card builds; it is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 steps table (SecuritySuiteRunner.run) |
| OWASP | A01 · AC-SEC-PLT-01 · the runner runs the route inventory and the guard tests ({blue}LLD 7a has no row for this card; Suggested{/blue})<br>A01 · AC-SEC-PLT-03 · the runner runs the role direct-call tests ({blue}LLD 7a has no row for this card; Suggested{/blue}) |
| Done when | the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-01` passes, and `@owasp A01 AC-SEC-PLT-01` is in the class block of the pseudo-code; the security test `S02` of `AC-SEC-PLT-03` passes, and `@owasp A01 AC-SEC-PLT-03` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-028-IN-04 - SecurityReportBuilder

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/scripts/security_report.py` - New<br>`backend/scripts/test_security_report.py` - New (unit test beside the class) |
| Classes and methods | **SecurityReportBuilder**: `build(results_folder)` writes one report for EPIC-API-09 (the security test of FR-045.2) |
| What to do | 1. Write the unit test file `backend/scripts/test_security_report.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/scripts/security_report.py`.<br>3. Build what the LLD names: SecurityReportBuilder: `build(results_folder)` writes one report for EPIC-API-09 (the security test of FR-045.2).<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/scripts/test_security_report.py` (supporting, no TC id; carries US-SEC01-028 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-028-IN-05 - StandardErrorSpec

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/tests/e2e/standard-error.spec.ts` - New |
| Classes and methods | **StandardErrorSpec**: Playwright contract check: an API failure shows only the standard message through the screen client |
| What to do | 1. Create `frontend/tests/e2e/standard-error.spec.ts`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) |
| Test first | This card holds the tests; write them first. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-028-IN-01 | - | - | `backend/tests/security/conftest.py` | EPIC-SEC-01 LLD 6.7 |
| ST-SEC01-028-IN-02 | - | - | `backend/tests/security/test_standard_error_body.py` | EPIC-SEC-01 LLD 6.7 |
| ST-SEC01-028-IN-03 | AC-SEC01-028-01, AC-SEC01-028-02 | - | `backend/scripts/run_security_suite.py` | EPIC-SEC-01 LLD 6.7 |
| ST-SEC01-028-IN-04 | - | - | `backend/scripts/security_report.py` | EPIC-SEC-01 LLD 6.7 |
| ST-SEC01-028-IN-05 | - | - | `frontend/tests/e2e/standard-error.spec.ts` | EPIC-SEC-01 LLD 6.7 |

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
| 1 | LLD point 22: Penetration test, certification (G-2, G-4, Q-018) | Not in scope; wording of the offer document is corrected outside this LLD | Open |
| 2 | AC-SEC-PLT-01 has no row for this story's cards in LLD section 7a; the OWASP row on ST-SEC01-028-IN-03 is added so that every criterion is named on a control card. | {blue}Add the row to 7a in LLD v0.2{/blue} | Open |
| 3 | AC-SEC-PLT-03 has no row for this story's cards in LLD section 7a; the OWASP row on ST-SEC01-028-IN-03 is added so that every criterion is named on a control card. | {blue}Add the row to 7a in LLD v0.2{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
