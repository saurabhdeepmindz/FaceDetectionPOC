# Sub-tasks US-TEN10-004 CSV of the table behind each panel

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN10-004. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN10-004 CSV of the table behind each panel (BE) |
| Epic | EPIC-TEN-10 (M007 Audit, Monitoring and Reporting and M012 Non-Functional Requirements (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md` slice(s) S4 (6.4); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 9 cards (ST-TEN10-004-BE-01 to ST-TEN10-004-BE-09) |
| Contracts | C-TEN10-04; uses none |
| Test cases | 11 (8 security) |
| Test-pack card | ST-TEN10-004-BE-09 |
| Register overrides on cards | 6 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN10-004.1 | AC-TEN-17-16 | {blue}Given a table view, when the CSV of a panel is requested, then a CSV of the table behind the graph is returned and its values equal those the panel's call returns.{/blue} | TC-TEN10-004-J01, TC-TEN10-004-P01 | ST-TEN10-004-BE-03, ST-TEN10-004-BE-05, ST-TEN10-004-BE-06, ST-TEN10-004-BE-07, ST-TEN10-004-BE-01, ST-TEN10-004-BE-08 |
| TEN10-004.2 | AC-SEC-TEN-17-06 | Given a panel name not on the list or a format other than JSON or CSV, or a period, gate or run id that breaks its rule, when it is sent to the export, then the server refuses it with the standard error naming the field. | TC-TEN10-004-S01 | ST-TEN10-004-BE-01, ST-TEN10-004-BE-09 |
| TEN10-004.3 | AC-SEC-TEN-17-07 | Given hostile strings in the period, gate or run parameters of the export, when they are sent, then they are plain text and no query is altered. | TC-TEN10-004-S02 | ST-TEN10-004-BE-01, ST-TEN10-004-BE-09 |
| TEN10-004.4 | AC-SEC-TEN-17-08 | {blue}Given a group name that begins with =, +, - or @, when the table is exported to CSV, then the cell is neutralised so a spreadsheet does not run it.{/blue} | TC-TEN10-004-S03 | ST-TEN10-004-BE-05, ST-TEN10-004-BE-09 |
| TEN10-004.5 | AC-SEC-TEN-17-09 | Given repeated export requests above the rate limit or a table with more rows than the stated maximum, when it is sent, then it is refused or limited with the standard error and the wait time. | TC-TEN10-004-S04 | ST-TEN10-004-BE-04, ST-TEN10-004-BE-09 |
| TEN10-004.6 | AC-SEC-TEN-17-10 | Given any export, when it is read, then it holds no photo, no face template, no employee ID and no identifier of a test picture. | TC-TEN10-004-S05 | ST-TEN10-004-BE-01, ST-TEN10-004-BE-09 |
| TEN10-004.7 | AC-SEC-TEN-17-13 | {blue}Given a CSV export or a refused request, when it happens, then an administrator audit entry records who, what (panel, period), when and result.{/blue} | TC-TEN10-004-S06 | ST-TEN10-004-BE-06, ST-TEN10-004-BE-09 |
| TEN10-004.8 | AC-SEC-TEN-17-14 | Given a CSV download, when the reply headers are read, then they tell browsers and proxies not to store it. | TC-TEN10-004-S07 | ST-TEN10-004-BE-05, ST-TEN10-004-BE-09 |
| TEN10-004.9 | AC-SEC-TEN-17-15 | Given any failure of the export, when the server answers, then the body is the standard failure body without stack, query or path. | TC-TEN10-004-S08 | ST-TEN10-004-BE-01, ST-TEN10-004-BE-09 |

Contract tests:

| Contract | Test case | Made to pass by |
|---|---|---|
| C-TEN10-04 | TC-TEN10-004-C04 | ST-TEN10-004-BE-01, ST-TEN10-004-BE-03, ST-TEN10-004-BE-05, ST-TEN10-004-BE-08 |

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (no `ST-TEN10-000-..` ids). The prerequisites below are reached through platform classes and ports with stand-ins (LLD section 8).

| Prerequisite | Source | Stand-in until it exists |
|---|---|---|
| Reuse RateLimitService (EPIC-SEC-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Reuse AuditService (EPIC-SEC-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN10-004-BE-07 | TC-TEN10-004-J01 | the test file `backend/apps/admin_api/presenters/test_kpi_csv_presenter.py` itself (red) |
| 2 | ST-TEN10-004-BE-08 | TC-TEN10-004-P01, TC-TEN10-004-C04 | the test file `backend/tests/api/telemetry/test_kpi_export_api.py` itself (red) |
| 3 | ST-TEN10-004-BE-09 | TC-TEN10-004-S01, TC-TEN10-004-S02, TC-TEN10-004-S03, TC-TEN10-004-S04, TC-TEN10-004-S05, TC-TEN10-004-S06, TC-TEN10-004-S07, TC-TEN10-004-S08 | the test file `backend/tests/security/telemetry/test_kpi_export_security.py` itself (red) |
| 4 | ST-TEN10-004-BE-03 | TC-TEN10-004-J01, TC-TEN10-004-C04 | `backend/apps/admin_api/schemas/telemetry/kpi_export_query_schema.py`: KpiExportQuerySchema: check_panel, check_period, check_run_id |
| 5 | ST-TEN10-004-BE-04 | TC-TEN10-004-S04 | `backend/apps/admin_api/dependencies/kpi_export_limit_dependency.py`: kpi_export_limit_dependency: limit_kpi_export |
| 6 | ST-TEN10-004-BE-05 | TC-TEN10-004-J01, TC-TEN10-004-S03, TC-TEN10-004-S07, TC-TEN10-004-C04 | `backend/apps/admin_api/presenters/kpi_csv_presenter.py`: KpiCsvPresenter: render, headers, neutralise_cell |
| 7 | ST-TEN10-004-BE-02 | smoke case | `backend/apps/admin_api/utils/csv_only_route_util.py`: CsvOnlyRoute(APIRoute): matches (true only when format=csv) |
| 8 | ST-TEN10-004-BE-06 | TC-TEN10-004-J01, TC-TEN10-004-P01, TC-TEN10-004-S06 | `backend/libs/telemetry/services/csv_export_service.py`: CsvExportService: rows_for_panel(panel, tenant_id, query), ... |
| 9 | ST-TEN10-004-BE-01 | TC-TEN10-004-P01, TC-TEN10-004-S01, TC-TEN10-004-S02, TC-TEN10-004-S05, TC-TEN10-004-S08, TC-TEN10-004-C04 | `backend/apps/admin_api/routers/monitoring/kpi_export_router.py`: kpi_export_router: export_panel (GET ... |

## 5. The sub-tasks

### ST-TEN10-004-BE-01 kpi_export_router: export_panel

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/monitoring/kpi_export_router.py` (Extend (owner EPIC-TEN-01; New if built first)). **Register DR-03:** C-TEN10-04 is reference-only (DR-03): the CSV route and its shared classes belong to EPIC-TEN-01. This card adds only the panels parameters, evaluations and step_time to them. |
| Classes and methods | `kpi_export_router`: `export_panel` (GET `/admin/v1/kpis/{panel}?format=csv`). Contract: C-TEN10-04 |
| What to do | 1. Register DR-03: C-TEN10-04 is reference-only (DR-03): the CSV route and its shared classes belong to EPIC-TEN-01. This card adds only the panels parameters, evaluations and step_time to them.<br>2. Extend `backend/apps/admin_api/routers/monitoring/kpi_export_router.py`.<br>3. Add the route function(s) `kpi_export_router`, `export_panel` to `backend/apps/admin_api/routers/monitoring/kpi_export_router.py`. Keep them thin: run the guard, take the schema, make one service call, return the presenter result. No business rule inside.<br>4. LLD S4, kpi_export_router.export_panel, step 1: Guards and the export rate limit; tenant from the session.<br>5. LLD S4, kpi_export_router.export_panel, step 2: Check the panel name (on the list), period, gate, run id and `format=csv`.<br>6. LLD S4, kpi_export_router.export_panel, step 3: Build the rows of the table behind the panel by calling the same service as the panel call; refuse above the row cap.<br>7. LLD S4, kpi_export_router.export_panel, step 4: Write the CSV: header row, one row per table row; a text cell that starts with `=`, `+`, `-` or `@` is made safe; headers `Cache-Control: no-store` and attachment name.<br>8. LLD S4, kpi_export_router.export_panel, step 5: Write the audit entry (who, panel, period, when, result) for an export and for a refusal.<br>9. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-001-BE-03 (`require_kpi_reader`); ST-TEN10-004-BE-04 (`limit_kpi_export`); Reuse RateLimitService (EPIC-SEC-01); ST-TEN10-004-BE-03 (`KpiExportQuerySchema.check_panel`); ST-TEN10-004-BE-06 (`CsvExportService.rows_for_panel`); ST-TEN10-004-BE-05 (`KpiCsvPresenter.render`); ST-TEN10-004-BE-05 (`KpiCsvPresenter.neutralise_cell`); ST-TEN10-004-BE-05 (`KpiCsvPresenter.headers`); ST-TEN10-004-BE-06 (`CsvExportService.record_export`); Reuse AuditService (EPIC-SEC-01); ST-TEN10-004-BE-09 (tests written first) |
| Test first | From the test pack ST-TEN10-004-BE-09: TC-TEN10-004-P01, TC-TEN10-004-S01, TC-TEN10-004-S02, TC-TEN10-004-S05, TC-TEN10-004-S08, TC-TEN10-004-C04. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4 (6.4), table `Steps: `kpi_export_router.export_panel` (C-TEN10-04)` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Identifiers in the path: the `{id}` or `{panel}` value is checked by the shared identifier pipe (bad format answers 400 naming the field); the route is added to the hostile-input sweep and the company-scope manifest; tests TC-TEN10-004-J01, TC-TEN10-004-P01, TC-TEN10-004-S01, TC-TEN10-004-S02. |

### ST-TEN10-004-BE-02 CsvOnlyRoute: matches

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/utils/csv_only_route_util.py` (Extend (owner EPIC-TEN-01; New if built first)). **Register DR-03:** C-TEN10-04 is reference-only (DR-03): the CSV route and its shared classes belong to EPIC-TEN-01. This card adds only the panels parameters, evaluations and step_time to them. |
| Classes and methods | `CsvOnlyRoute(APIRoute)`: `matches` (true only when `format=csv`). Contract: C-TEN10-04 |
| What to do | 1. Register DR-03: C-TEN10-04 is reference-only (DR-03): the CSV route and its shared classes belong to EPIC-TEN-01. This card adds only the panels parameters, evaluations and step_time to them.<br>2. Extend `backend/apps/admin_api/utils/csv_only_route_util.py`.<br>3. Add the helper `CsvOnlyRoute`, `matches`: small, one purpose, no business rule.<br>4. The LLD gives no separate steps for this file: build what the file row says (`CsvOnlyRoute(APIRoute)`: `matches` (true only when `format=csv`)).<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-004-BE-09 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-004-BE-09; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4 (6.4), file table row ST-TEN10-004-BE-02 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-004-BE-03 KpiExportQuerySchema: check_panel, check_period, check_run_id

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/telemetry/kpi_export_query_schema.py` (Extend (owner EPIC-TEN-01; New if built first)). **Register DR-03:** C-TEN10-04 is reference-only (DR-03): the CSV route and its shared classes belong to EPIC-TEN-01. This card adds only the panels parameters, evaluations and step_time to them. |
| Classes and methods | `KpiExportQuerySchema`: `check_panel`, `check_period`, `check_run_id` [security]. Contract: C-TEN10-04 |
| What to do | 1. Register DR-03: C-TEN10-04 is reference-only (DR-03): the CSV route and its shared classes belong to EPIC-TEN-01. This card adds only the panels parameters, evaluations and step_time to them.<br>2. Extend `backend/apps/admin_api/schemas/telemetry/kpi_export_query_schema.py`.<br>3. Add the schema `KpiExportQuerySchema`, `check_panel`, `check_period`, `check_run_id`. Check every field on the server and name the field in the refusal; hostile text is refused, never passed on.<br>4. LLD S4, kpi_export_router.export_panel, step 2: Check the panel name (on the list), period, gate, run id and `format=csv`.<br>5. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>6. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-004-BE-09 (tests written first) |
| Test first | From the test pack ST-TEN10-004-BE-09: TC-TEN10-004-J01, TC-TEN10-004-C04. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4 (6.4), table `Steps: `kpi_export_router.export_panel` (C-TEN10-04)` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-004-BE-04 kpi_export_limit_dependency: limit_kpi_export

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/dependencies/kpi_export_limit_dependency.py` (Extend (owner EPIC-TEN-01; New if built first)). **Register DR-03:** C-TEN10-04 is reference-only (DR-03): the CSV route and its shared classes belong to EPIC-TEN-01. This card adds only the panels parameters, evaluations and step_time to them. |
| Classes and methods | `kpi_export_limit_dependency`: `limit_kpi_export` [security]. Contract: C-TEN10-04 |
| What to do | 1. Register DR-03: C-TEN10-04 is reference-only (DR-03): the CSV route and its shared classes belong to EPIC-TEN-01. This card adds only the panels parameters, evaluations and step_time to them.<br>2. Extend `backend/apps/admin_api/dependencies/kpi_export_limit_dependency.py`.<br>3. Add the guard function(s) `kpi_export_limit_dependency`, `limit_kpi_export`. Read the principal from the session through the platform classes (never from the request), refuse the wrong role or tenant with the standard error, and record the refusal.<br>4. LLD S4, kpi_export_router.export_panel, step 1: Guards and the export rate limit; tenant from the session.<br>5. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>6. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-001-BE-03 (`require_kpi_reader`); Reuse RateLimitService (EPIC-SEC-01); ST-TEN10-004-BE-09 (tests written first) |
| Test first | From the test pack ST-TEN10-004-BE-09: TC-TEN10-004-S04. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4 (6.4), table `Steps: `kpi_export_router.export_panel` (C-TEN10-04)` |
| OWASP | A04 · AC-SEC-TEN-17-09 · Repeated exports above the rate are limited with the wait time; exports above the row cap are refused |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN10-004-S04` of AC-SEC-TEN-17-09 pass, and `@owasp A04 AC-SEC-TEN-17-09` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401 no session, 403 wrong role or platform user or other tenant, 429 limit, 5xx standard body; one test per branch, ids TC-TEN10-004-S01, TC-TEN10-004-S02, TC-TEN10-004-S03, TC-TEN10-004-S04, TC-TEN10-004-S05, TC-TEN10-004-S06. |

### ST-TEN10-004-BE-05 KpiCsvPresenter: render, headers, neutralise_cell

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/presenters/kpi_csv_presenter.py` (Extend (owner EPIC-TEN-01; New if built first)). **Register DR-03:** C-TEN10-04 is reference-only (DR-03): the CSV route and its shared classes belong to EPIC-TEN-01. This card adds only the panels parameters, evaluations and step_time to them. |
| Classes and methods | `KpiCsvPresenter`: `render`, `headers`, `neutralise_cell` [security]. Contract: C-TEN10-04 |
| What to do | 1. Register DR-03: C-TEN10-04 is reference-only (DR-03): the CSV route and its shared classes belong to EPIC-TEN-01. This card adds only the panels parameters, evaluations and step_time to them.<br>2. Extend `backend/apps/admin_api/presenters/kpi_csv_presenter.py`.<br>3. Add the presenter `KpiCsvPresenter`, `render`, `headers`, `neutralise_cell`. It shapes the reply from the service result and holds no secret, hash, link or token.<br>4. LLD S4, kpi_export_router.export_panel, step 4: Write the CSV: header row, one row per table row; a text cell that starts with `=`, `+`, `-` or `@` is made safe; headers `Cache-Control: no-store` and attachment name.<br>5. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>6. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-004-BE-09 (tests written first) |
| Test first | From the test pack ST-TEN10-004-BE-09: TC-TEN10-004-J01, TC-TEN10-004-S03, TC-TEN10-004-S07, TC-TEN10-004-C04. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4 (6.4), table `Steps: `kpi_export_router.export_panel` (C-TEN10-04)` |
| OWASP | A02 · AC-SEC-TEN-17-14 · A CSV download tells browsers and proxies not to store it; A03 · AC-SEC-TEN-17-08 · A group name that begins with =, +, - or @ is neutralised in the CSV |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN10-004-S07` of AC-SEC-TEN-17-14, `TC-TEN10-004-S03` of AC-SEC-TEN-17-08 pass, and `@owasp A02, A03 AC-SEC-TEN-17-08, AC-SEC-TEN-17-14` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-004-BE-06 CsvExportService: rows_for_panel, record_export

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/services/csv_export_service.py` (Extend (owner EPIC-TEN-01; New if built first)). **Register DR-03:** C-TEN10-04 is reference-only (DR-03): the CSV route and its shared classes belong to EPIC-TEN-01. This card adds only the panels parameters, evaluations and step_time to them. |
| Classes and methods | `CsvExportService`: `rows_for_panel(panel, tenant_id, query)`, `record_export`. Contract: C-TEN10-04 |
| What to do | 1. Register DR-03: C-TEN10-04 is reference-only (DR-03): the CSV route and its shared classes belong to EPIC-TEN-01. This card adds only the panels parameters, evaluations and step_time to them.<br>2. Extend `backend/libs/telemetry/services/csv_export_service.py`.<br>3. Add the service `CsvExportService`, `rows_for_panel`, `record_export`. Follow the numbered steps below; no class passes 250 lines and no method 30.<br>4. LLD S4, kpi_export_router.export_panel, step 3: Build the rows of the table behind the panel by calling the same service as the panel call; refuse above the row cap.<br>5. LLD S4, kpi_export_router.export_panel, step 5: Write the audit entry (who, panel, period, when, result) for an export and for a refusal.<br>6. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | Reuse AuditService (EPIC-SEC-01); ST-TEN10-004-BE-09 (tests written first) |
| Test first | From the test pack ST-TEN10-004-BE-09: TC-TEN10-004-J01, TC-TEN10-004-P01, TC-TEN10-004-S06. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4 (6.4), table `Steps: `kpi_export_router.export_panel` (C-TEN10-04)` |
| OWASP | A09 · AC-SEC-TEN-17-13 · A CSV export and a refused request are audited: who, panel, period, when, result |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN10-004-S06` of AC-SEC-TEN-17-13 pass, and `@owasp A09 AC-SEC-TEN-17-13` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-004-BE-07 test_kpi_csv_presenter.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/presenters/test_kpi_csv_presenter.py` (New) |
| Classes and methods | `TestKpiCsvPresenter` (J: header row, `=`, `+`, `-`, `@` cells, no ids). Contract: C-TEN10-04 |
| What to do | 1. Create `backend/apps/admin_api/presenters/test_kpi_csv_presenter.py` (New) before any code card is started.<br>2. Write these cases, red first: J: header row, `=`, `+`, `-`, `@` cells, no ids.<br>3. Name each case with its id: TC-TEN10-004-J01.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/unit-backend-jest/. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-004-J01. Pack card: ST-TEN10-004-BE-09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4 (6.4), file table row ST-TEN10-004-BE-07 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-004-BE-08 test_kpi_export_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/telemetry/test_kpi_export_api.py` (New) |
| Classes and methods | `TestKpiExportApi` (P: file equals the panel call). Contract: C-TEN10-04 |
| What to do | 1. Create `backend/tests/api/telemetry/test_kpi_export_api.py` (New) before any code card is started.<br>2. Write these cases, red first: P: file equals the panel call.<br>3. Name each case with its id: TC-TEN10-004-P01, TC-TEN10-004-C04.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/api-pytest/. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-004-P01, TC-TEN10-004-C04. Pack card: ST-TEN10-004-BE-09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4 (6.4), file table row ST-TEN10-004-BE-08 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-004-BE-09 test_kpi_export_security.py

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/security/telemetry/test_kpi_export_security.py` (New) |
| Classes and methods | `TestKpiExportSecurity` (S: panel list, hostile text, neutral cells, rate and row cap, no ids, audit, no-store, failure body). Contract: C-TEN10-04 |
| What to do | 1. Create `backend/tests/security/telemetry/test_kpi_export_security.py` (New) before any code card is started.<br>2. Write these cases, red first: S: panel list, hostile text, neutral cells, rate and row cap, no ids, audit, no-store, failure body.<br>3. Name each case with its id: TC-TEN10-004-S01, TC-TEN10-004-S02, TC-TEN10-004-S03, TC-TEN10-004-S04, TC-TEN10-004-S05, TC-TEN10-004-S06, TC-TEN10-004-S07, TC-TEN10-004-S08.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/security/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-004-S01, TC-TEN10-004-S02, TC-TEN10-004-S03, TC-TEN10-004-S04, TC-TEN10-004-S05, TC-TEN10-004-S06, TC-TEN10-004-S07, TC-TEN10-004-S08. Pack card: ST-TEN10-004-BE-09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S4 (6.4), file table row ST-TEN10-004-BE-09 |
| OWASP | A03 · AC-SEC-TEN-17-06 · proves the control built in ST-TEN10-001-BE-08: Period, gate, panel, metric, step, run id and format are checked on the server; the error names the field; A03 · AC-SEC-TEN-17-07 · proves the control built in ST-TEN10-003-BE-08: Hostile text in the parameters is plain text; queries are parameterised; A03 · AC-SEC-TEN-17-08 · proves the control built in ST-TEN10-004-BE-05: A group name that begins with =, +, - or @ is neutralised in the CSV; A04 · AC-SEC-TEN-17-09 · proves the control built in ST-TEN10-004-BE-04: Repeated exports above the rate are limited with the wait time; exports above the row cap are refused; A02 · AC-SEC-TEN-17-10 · proves the control built in ST-TEN10-001-BE-07: Replies and files hold counts, rates and times only: no photo, template, employee id or test picture id; A09 · AC-SEC-TEN-17-13 · proves the control built in ST-TEN10-004-BE-06: A CSV export and a refused request are audited: who, panel, period, when, result; A02 · AC-SEC-TEN-17-14 · proves the control built in ST-TEN10-004-BE-05: A CSV download tells browsers and proxies not to store it; A05 · AC-SEC-TEN-17-15 · proves the control built in ST-TEN10-001-BE-01: Any failure answers with the standard failure body, no stack, query or path |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN10-004-J01, TC-TEN10-004-P01, TC-TEN10-004-S01, TC-TEN10-004-S02, TC-TEN10-004-S03, TC-TEN10-004-S04, TC-TEN10-004-S05, TC-TEN10-004-S06, TC-TEN10-004-S07, TC-TEN10-004-S08, TC-TEN10-004-C04); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN10-004-BE-01 | TEN10-004.1, TEN10-004.2, TEN10-004.3, TEN10-004.6, TEN10-004.9, C-TEN10-04 | TC-TEN10-004-P01, TC-TEN10-004-S01, TC-TEN10-004-S02, TC-TEN10-004-S05, TC-TEN10-004-S08, TC-TEN10-004-C04 | `backend/apps/admin_api/routers/monitoring/kpi_export_router.py` | S4 (6.4) |
| ST-TEN10-004-BE-02 | - | - | `backend/apps/admin_api/utils/csv_only_route_util.py` | S4 (6.4) |
| ST-TEN10-004-BE-03 | TEN10-004.1, C-TEN10-04 | TC-TEN10-004-J01, TC-TEN10-004-C04 | `backend/apps/admin_api/schemas/telemetry/kpi_export_query_schema.py` | S4 (6.4) |
| ST-TEN10-004-BE-04 | TEN10-004.5 | TC-TEN10-004-S04 | `backend/apps/admin_api/dependencies/kpi_export_limit_dependency.py` | S4 (6.4) |
| ST-TEN10-004-BE-05 | TEN10-004.1, TEN10-004.4, TEN10-004.8, C-TEN10-04 | TC-TEN10-004-J01, TC-TEN10-004-S03, TC-TEN10-004-S07, TC-TEN10-004-C04 | `backend/apps/admin_api/presenters/kpi_csv_presenter.py` | S4 (6.4) |
| ST-TEN10-004-BE-06 | TEN10-004.1, TEN10-004.7 | TC-TEN10-004-J01, TC-TEN10-004-P01, TC-TEN10-004-S06 | `backend/libs/telemetry/services/csv_export_service.py` | S4 (6.4) |
| ST-TEN10-004-BE-07 | TEN10-004.1 | TC-TEN10-004-J01 | `backend/apps/admin_api/presenters/test_kpi_csv_presenter.py` | S4 (6.4) |
| ST-TEN10-004-BE-08 | TEN10-004.1, C-TEN10-04 | TC-TEN10-004-P01, TC-TEN10-004-C04 | `backend/tests/api/telemetry/test_kpi_export_api.py` | S4 (6.4) |
| ST-TEN10-004-BE-09 | TEN10-004.2, TEN10-004.3, TEN10-004.4, TEN10-004.5, TEN10-004.6, TEN10-004.7, TEN10-004.8, TEN10-004.9 | TC-TEN10-004-S01, TC-TEN10-004-S02, TC-TEN10-004-S03, TC-TEN10-004-S04, TC-TEN10-004-S05, TC-TEN10-004-S06, TC-TEN10-004-S07, TC-TEN10-004-S08 | `backend/tests/security/telemetry/test_kpi_export_security.py` | S4 (6.4) |

## 7. Rules for the developer

- Start from the pseudo-code once pass 2 exists; until then build from the LLD steps named on the card, and copy the pseudo-code into the file when it arrives.
- Test first: write the cases of the test-pack card as red tests, then build.
- Update the LLD with the code in the same change; `@status` goes pseudo -> elaborated -> built.
- Where the decision register differs from the LLD, the register wins; the card says which DR.
- No password, hash, token, link or secret in any log or reply; the secure coding baseline applies to every card.
- Reuse the platform class named on the card; never rebuild it.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | Appendix B point 10: same CSV rules as the Tenant Dashboard (EPIC-TEN-01) | Point 10: Switch and CSV are built once and tested on both screens (S7). | Open |
| 2 | Register DR-03 over the LLD: ST-TEN10-004-BE-01: LLD says 'New', the register gives 'Extend (owner EPIC-TEN-01; New if built first)'; ST-TEN10-004-BE-02: LLD says 'New. `utils/` is a folder the structure allows for an app; n', the register gives 'Extend (owner EPIC-TEN-01; New if built first)'; ST-TEN10-004-BE-03: LLD says 'New', the register gives 'Extend (owner EPIC-TEN-01; New if built first)'; ST-TEN10-004-BE-04: LLD says 'New', the register gives 'Extend (owner EPIC-TEN-01; New if built first)'; ST-TEN10-004-BE-05: LLD says 'New. Shared with EPIC-TEN-01 US-TEN01-005; the first LLD to ', the register gives 'Extend (owner EPIC-TEN-01; New if built first)'; ST-TEN10-004-BE-06: LLD says 'New. Created by EPIC-TEN-01 (US-TEN01-005); this epic adds t', the register gives 'Extend (owner EPIC-TEN-01; New if built first)' | {blue}C-TEN10-04 is reference-only (DR-03): the CSV route and its shared classes belong to EPIC-TEN-01. This card adds only the panels parameters, evaluations and step_time to them.{/blue} | Decided by register DR-03 |
| 3 | The series CSV (C-TEN01-05) and the panels CSV (C-TEN10-04) overlap (D-1) | {blue}Decided by DR-03: EPIC-TEN-01 owns the route; this epic adds three panels.{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN10-004 (9 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
