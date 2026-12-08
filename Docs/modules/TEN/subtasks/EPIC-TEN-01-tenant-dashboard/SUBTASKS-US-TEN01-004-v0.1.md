# Sub-tasks US-TEN01-004 Tenant user: series of each panel for a period and gate

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN01-004** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN01-004 - Tenant user: series of each panel for a period and gate (BE) |
| Epic | EPIC-TEN-01 Tenant dashboard (screen TEN-03) |
| Built from | LLD EPIC-TEN-01 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN01-04, C-TEN01-05 |
| High-fidelity page | not a screen story |
| Sub-tasks | 3 (closing the tests: ST-TEN01-004-BE-03) |
| Test cases | 11 named in section 2 (5 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN01-004-<letter><nn>`. Letters for this BE story: J (unit, pytest) and P (API, pytest); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| AC-US-TEN01-004-01 | AC-TEN-03-05 | Given checks exist in the period, when the panels are read, then the outcome mix holds the shares verified, spoof blocked, passers-by filtered and no match adding up to 100%, and refusals by reason hold the share per reason code. | TC-TEN01-004-J01, TC-TEN01-004-P01 | ST-TEN01-004-BE-03 |
| AC-US-TEN01-004-02 | AC-TEN-03-06 | Given checks exist in the period, when the response-time series is read, then it holds the average and the p95 over time with the 250 ms target value. | TC-TEN01-004-J02, TC-TEN01-004-P02 | ST-TEN01-004-BE-03 |
| {blue}AC-US-TEN01-004-03{/blue} | AC-TEN-03-07 | {blue}Given FR-024.3 also names checks over time, spoofs stopped by reason, busiest minute (throughput) and server errors, when the series is read, then each of them is available as a series.{/blue} | TC-TEN01-004-J03, TC-TEN01-004-P03 | ST-TEN01-004-BE-03 |
| AC-US-TEN01-004-04 | AC-SEC-TEN-03-01 | Given a signed-in user of tenant A, when they change a tenant identifier, gate or any ID in a series call to one of tenant B, then no figure of tenant B is returned and the answer is the standard refusal; the tenant always comes from the sign-in, never from the request. | TC-TEN01-004-S01 | ST-TEN01-004-BE-03 |
| AC-US-TEN01-004-05 | AC-SEC-TEN-03-02 | Given a caller with no valid sign-in or an expired one, when they call any dashboard data call, then the server refuses with the standard error, returns no figure and writes a security-log entry. | TC-TEN01-004-S02 | ST-TEN01-004-BE-03 |
| AC-US-TEN01-004-06 | AC-SEC-TEN-03-04 | Given a period, gate, metric or step value that is wrong in type or range, or a metric name that is not on the allowed list (checks, outcome, reason, latency_avg, latency_p95, step_time, throughput, errors), when it is sent, then the server refuses it with the standard error naming the field and returns no data. | TC-TEN01-004-S03 | ST-TEN01-004-BE-03 |
| AC-US-TEN01-004-07 | AC-SEC-TEN-03-06 | Given any dashboard reply, when it is read, then it holds only counts, shares and times; it never holds a face image, a face template or an employee name. | TC-TEN01-004-S04 | ST-TEN01-004-BE-03 |
| AC-US-TEN01-004-08 | AC-SEC-TEN-03-07 | Given repeated series requests beyond the stated rate or a period beyond the stated limit, when they arrive, then they are limited or refused with the standard error and the service stays responsive for other tenants. | TC-TEN01-004-S05 | ST-TEN01-004-BE-03 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN01-004-BE-03) carries all of them.

## 3. What must exist first

No card of another story is needed: the cards of this story depend only on each other and on platform classes.

Platform classes used, not rebuilt: Reuse session and role guard (EPIC-SEC-01).

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN01-004-BE-03 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN01-004-BE-01 | TC-TEN01-004-{P01-P03} | KpiSeriesQuerySchema (schema) |
| 3 | ST-TEN01-004-BE-02 | TC-TEN01-004-{P01-P03} | KpiSeriesReplySchema (schema) |
| 4 | ST-TEN01-004-BE-03 (code part) | the cases are red; make them green | kpis_router; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN01-004-BE-01 KpiSeriesQuerySchema.validate_filters (schema)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/monitoring/kpi_series_query_schema.py` - New |
| Classes and methods | KpiSeriesQuerySchema.validate_filters |
| What to do | Create the request or reply class(es) `KpiSeriesQuerySchema` (KpiSeriesQuerySchema.validate_filters). Unknown fields are refused. A wrong value is refused with VALIDATION_FAILED naming the field. Reply classes carry only the fields listed in the LLD; no face image, template or vector.<br>From the LLD: kpis_router.get_kpi_series does the same steps with KpiSeriesQuerySchema, MetricCatalogPolicy.require_allowed and SeriesService.series; one reply feeds the graph and its table.<br>LLD note: metric, from, to, gate, step, format. |
| Depends on | ST-TEN01-004-BE-03 (the tests of the story, written first) |
| Test first | TC-TEN01-004-{P01-P03} in `backend/tests/api/test_kpi_series.py` {blue}(Suggested name){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 (slice text under the file table, Slice C - Console tiles and series) |
| Prevention checks | Date rule: day and week limits use the shared IST day helper; a test with the clock at 23:00 local time (supporting test) |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-004-BE-02 KpiSeriesReplySchema (schema)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/monitoring/kpi_series_reply_schema.py` - New |
| Classes and methods | KpiSeriesReplySchema |
| What to do | Create the request or reply class(es) `KpiSeriesReplySchema` (KpiSeriesReplySchema). Unknown fields are refused. A wrong value is refused with VALIDATION_FAILED naming the field. Reply classes carry only the fields listed in the LLD; no face image, template or vector.<br>LLD note: metric, step, points, data_to. |
| Depends on | ST-TEN01-004-BE-03 (the tests of the story, written first) |
| Test first | TC-TEN01-004-{P01-P03} in `backend/tests/api/test_kpi_series.py` {blue}(Suggested name){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3, file table row ST-TEN01-004-BE-02 (Slice C - Console tiles and series) |
| Prevention checks | Date rule: day and week limits use the shared IST day helper; a test with the clock at 23:00 local time (supporting test) |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-004-BE-03 kpis_router.get_kpi_series (router)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/monitoring/kpis_router.py` - Same file as the kpis_router row |
| Classes and methods | kpis_router.get_kpi_series (method row) |
| What to do | Add the handler(s) `kpis_router` (kpis_router.get_kpi_series (method row)). Thin: guard, schema, one service call, presenter. No repository or database import in the router (rule B4). Add the route to the hostile-input sweep and to the company-scope manifest.<br>Steps (from the LLD steps table):<br>1. Guard: session and role (Tenant Admin or Viewer); platform roles, ended or idle sessions refused (401 or 403, logged) [AC-SEC-TEN-03-02, 03, 09]<br>2. Validate from, to, gate; dates are IST days [AC-SEC-TEN-03-04]<br>3. Gate must be a group of the tenant [AC-SEC-TEN-03-01]<br>4. Sum the roll-ups: checks, spoofs blocked, refused with share, p95 against the target [AC-TEN-03-01]<br>5. Add tenant status, gate list, has_data and data_to [AC-TEN-03-10, 11, 14]<br>6. Shape: counts, shares, times only [AC-SEC-TEN-03-06]<br>LLD note: Series route. |
| Depends on | ST-TEN01-004-BE-01, ST-TEN01-004-BE-02, Reuse session and role guard (EPIC-SEC-01) |
| Test first | Write all of these first (this card closes the story's tests): TC-TEN01-004-{J01-J03} in `backend/apps/admin_api/routers/monitoring/test_kpis_router.py` {blue}(Suggested name, beside the code){/blue}; TC-TEN01-004-{P01-P03} in `backend/tests/api/test_kpi_series.py` {blue}(Suggested name){/blue}; TC-TEN01-004-{S01-S05} in `backend/tests/security/test_kpi_series_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 steps table "What happens (kpis_router.get_kpis, DashboardStateService.state_of)" (slice 6.3 Slice C - Console tiles and series) |
| OWASP | A01 · AC-SEC-TEN-03-01 · Gate must be a group of the tenant; A01 · AC-SEC-TEN-03-02 · Guard: session and role (Tenant Admin or Viewer); platform roles, ended or idle sessions refused (401 or 403, logged); A07 · AC-SEC-TEN-03-02 · Guard: session and role (Tenant Admin or Viewer); platform roles, ended or idle sessions refused (401 or 403, logged); A03 · AC-SEC-TEN-03-04 · Validate from, to, gate; dates are IST days; A02 · AC-SEC-TEN-03-06 · Shape: counts, shares, times only; A04 · AC-SEC-TEN-03-07 · proved by the security test TC-TEN01-004-S05 of this story (the security pack) |
| Prevention checks | Branch table: 400 TC-TEN01-004-S03; 401 TC-TEN01-004-S02; 403 supporting test (carries US-TEN01-004); 404 TC-TEN01-004-S01; 429 TC-TEN01-004-S05; 500 and network: supporting test (standard body, no internal detail).<br>Identifiers in the path: none (period, gate, metric are query values checked by the schema); route added to the hostile-input sweep and the company-scope manifest. |
| Done when | every test case of section 2 passes (11 cases); the security cases run in the security suite and save under `test-results/security/`; the security test `S01` of `AC-SEC-TEN-03-01`, `S02` of `AC-SEC-TEN-03-02`, `S03` of `AC-SEC-TEN-03-04`, `S04` of `AC-SEC-TEN-03-06`, `S05` of `AC-SEC-TEN-03-07` passes, and `@owasp A01 AC-SEC-TEN-03-01`, `@owasp A01 AC-SEC-TEN-03-02`, `@owasp A02 AC-SEC-TEN-03-06`, `@owasp A03 AC-SEC-TEN-03-04`, `@owasp A04 AC-SEC-TEN-03-07`, `@owasp A07 AC-SEC-TEN-03-02` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN01-004-BE-01 | supports the story | none of its own | `backend/apps/admin_api/schemas/monitoring/kpi_series_query_schema.py` | 6.3 Slice C - Console tiles and series |
| ST-TEN01-004-BE-02 | supports the story | none of its own | `backend/apps/admin_api/schemas/monitoring/kpi_series_reply_schema.py` | 6.3 Slice C - Console tiles and series |
| ST-TEN01-004-BE-03 | AC-US-TEN01-004-01, AC-US-TEN01-004-02, AC-US-TEN01-004-03, AC-US-TEN01-004-04, AC-US-TEN01-004-05, AC-US-TEN01-004-06, AC-US-TEN01-004-07, AC-US-TEN01-004-08 | TC-TEN01-004-{J01-J03, P01-P03, S01-S05} | `backend/apps/admin_api/routers/monitoring/kpis_router.py` | 6.3 Slice C - Console tiles and series |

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
| 1 | The LLD security table (7a) names no card of this story for: AC-SEC-TEN-03-01 (on ST-TEN01-004-BE-03); AC-SEC-TEN-03-02 (on ST-TEN01-004-BE-03); AC-SEC-TEN-03-04 (on ST-TEN01-004-BE-03); AC-SEC-TEN-03-06 (on ST-TEN01-004-BE-03); AC-SEC-TEN-03-07 (on ST-TEN01-004-BE-03). The OWASP row is put on the card where the LLD steps table names the control (or on the card that closes the tests) | {blue}Confirm the card, or move the row in LLD v0.2{/blue} | Open |
| 2 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 3 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
