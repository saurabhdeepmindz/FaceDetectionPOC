# Sub-tasks US-TEN01-018 Test pack: dashboard calls refuse other tenants, ended sessions and platform roles

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN01-018** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN01-018 - Test pack: dashboard calls refuse other tenants, ended sessions and platform roles (INT) |
| Epic | EPIC-TEN-01 Tenant dashboard (screen TEN-03) |
| Built from | LLD EPIC-TEN-01 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN01-01 |
| High-fidelity page | not a screen story |
| Sub-tasks | 1 (closing the tests: ST-TEN01-018-IN-01) |
| Test cases | 5 named in section 2 (5 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN01-018-<letter><nn>`. Letters for this INT story: P (API, pytest) and E (journey); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| AC-US-TEN01-018-01 | AC-SEC-TEN-03-01 | Given a signed-in user of tenant A, when they change a tenant identifier, gate or any ID in a summary, series or export call to one of tenant B, then no figure of tenant B is returned and the answer is the standard refusal; the tenant always comes from the sign-in, never from the request. | TC-TEN01-018-S01 | ST-TEN01-018-IN-01 |
| AC-US-TEN01-018-02 | AC-SEC-TEN-03-02 | Given a caller with no valid sign-in or an expired one, when they call any dashboard data or export call, then the server refuses with the standard error, returns no figure and writes a security-log entry. | TC-TEN01-018-S02 | ST-TEN01-018-IN-01 |
| AC-US-TEN01-018-03 | AC-SEC-TEN-03-03 | Given a session idle for more than 15 minutes, when the user acts on the dashboard, then the request is refused and the user is taken to sign-in; after sign-out the dashboard data calls are refused. | TC-TEN01-018-S03 | ST-TEN01-018-IN-01 |
| AC-US-TEN01-018-04 | AC-SEC-TEN-03-04 | Given a period, gate, metric or step value that is wrong in type or range, or a metric name that is not on the allowed list, when it is sent, then the server refuses it with the standard error naming the field and returns no data. | TC-TEN01-018-S04 | ST-TEN01-018-IN-01 |
| {blue}AC-US-TEN01-018-05{/blue} | AC-SEC-TEN-03-09 | {blue}Given a signed-in platform user (Platform Super Admin 10001 or Platform Support 10002), when they call the tenant dashboard data of a tenant through the tenant routes, then the call is refused unless the owner decides otherwise.{/blue} | TC-TEN01-018-S05 | ST-TEN01-018-IN-01 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN01-018-IN-01) carries all of them.

## 3. What must exist first

Cards of other stories of this epic that this story's cards call (build them first, or use the stand-in).

| Sub-task | What | Why this story needs it |
|---|---|---|
| ST-TEN01-001-BE-10 | `summary_router` (router) | used by ST-TEN01-018-IN-01 |
| ST-TEN01-002-BE-08 | `series_router` (router) | used by ST-TEN01-018-IN-01 |
| ST-TEN01-003-BE-13 | `kpis_router` (router) | used by ST-TEN01-018-IN-01 |
| ST-TEN01-004-BE-03 | `kpis_router` (router) | used by ST-TEN01-018-IN-01 |
| ST-TEN01-005-BE-02 | `kpis_router` (router) | used by ST-TEN01-018-IN-01 |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN01-018-IN-01 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN01-018-IN-01 (code part) | the cases are red; make them green | TestDashboardAccess; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN01-018-IN-01 test_dashboard_access.py (tests)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/security/test_dashboard_access.py` - New |
| Classes and methods | TestDashboardAccess.test_tenant_b_ids_refused, .test_no_or_expired_session_refused, .test_idle_session_refused, .test_wrong_values_refused, .test_platform_roles_refused |
| What to do | Write the test file with the test methods listed (TestDashboardAccess.test_tenant_b_ids_refused, .test_no_or_expired_session_refused, .test_idle_session_refused, .test_wrong_values_refused, .test_platform_roles_refused). Use a fixed clock and test tenants A and B. All cases start red and become green as the code cards are built.<br>LLD note: Role matrix of callers and routes. |
| Depends on | ST-TEN01-001-BE-10, ST-TEN01-002-BE-08, ST-TEN01-003-BE-13, ST-TEN01-004-BE-03, ST-TEN01-005-BE-02 |
| Test first | Write all of these first (this card closes the story's tests): the test file of this card, `backend/tests/security/test_dashboard_access.py`: TestDashboardAccess.test_tenant_b_ids_refused, .test_no_or_expired_session_refused, .test_idle_session_refused, .test_wrong_values_refused, .test_platform_roles_refused; TC-TEN01-018-{S01-S05} in `backend/tests/security/test_dashboard_access.py` (LLD) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8, file table row ST-TEN01-018-IN-01 (Slice H - Security test pack) |
| OWASP | A01 · AC-SEC-TEN-03-01 · proved by the security test TC-TEN01-018-S01 of this story (the security pack); A01 · AC-SEC-TEN-03-02 · proved by the security test TC-TEN01-018-S02 of this story (the security pack); A07 · AC-SEC-TEN-03-02 · proved by the security test TC-TEN01-018-S02 of this story (the security pack); A07 · AC-SEC-TEN-03-03 · proved by the security test TC-TEN01-018-S03 of this story (the security pack); A03 · AC-SEC-TEN-03-04 · proved by the security test TC-TEN01-018-S04 of this story (the security pack); A01 · AC-SEC-TEN-03-09 · proved by the security test TC-TEN01-018-S05 of this story (the security pack) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | every test case of section 2 passes (5 cases); the security cases run in the security suite and save under `test-results/security/`; the security test `S01` of `AC-SEC-TEN-03-01`, `S02` of `AC-SEC-TEN-03-02`, `S03` of `AC-SEC-TEN-03-03`, `S04` of `AC-SEC-TEN-03-04`, `S05` of `AC-SEC-TEN-03-09` passes, and `@owasp A01 AC-SEC-TEN-03-01`, `@owasp A01 AC-SEC-TEN-03-02`, `@owasp A01 AC-SEC-TEN-03-09`, `@owasp A03 AC-SEC-TEN-03-04`, `@owasp A07 AC-SEC-TEN-03-02`, `@owasp A07 AC-SEC-TEN-03-03` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN01-018-IN-01 | AC-US-TEN01-018-01, AC-US-TEN01-018-02, AC-US-TEN01-018-03, AC-US-TEN01-018-04, AC-US-TEN01-018-05 | TC-TEN01-018-{S01-S05} | `backend/tests/security/test_dashboard_access.py` | 6.8 Slice H - Security test pack |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (when pass 2 exists, the card gains its file path). Until then build from the steps in the card.
- Test first: write the failing test of the card from the test-pack card, then the code.
- Update the LLD with the code in the same pull request; if code and LLD differ, the LLD is corrected first.
- Status values in the class block: `pseudo`, `elaborated`, `built`. A class with a security row is `built` only when its S test passes.
- Platform classes are reused, never copied (EPIC-SEC-01, EPIC-PLT-03, EPIC-LGN-01 as named in Depends on).
- No secret, name, image, template or token in any log line or test output.
- Where the LLD and the decision register differ, the register wins (it is named in the card).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | The LLD security table (7a) names no card of this story for: AC-SEC-TEN-03-01 (on ST-TEN01-018-IN-01); AC-SEC-TEN-03-02 (on ST-TEN01-018-IN-01); AC-SEC-TEN-03-03 (on ST-TEN01-018-IN-01); AC-SEC-TEN-03-04 (on ST-TEN01-018-IN-01); AC-SEC-TEN-03-09 (on ST-TEN01-018-IN-01). The OWASP row is put on the card where the LLD steps table names the control (or on the card that closes the tests) | {blue}Confirm the card, or move the row in LLD v0.2{/blue} | Open |
| 2 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 3 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
