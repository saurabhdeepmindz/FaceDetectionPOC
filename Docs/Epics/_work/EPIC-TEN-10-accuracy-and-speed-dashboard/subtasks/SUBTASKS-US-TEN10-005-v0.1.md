# Sub-tasks US-TEN10-005 Key-based telemetry calls for integrators

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN10-005. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN10-005 Key-based telemetry calls for integrators (BE) |
| Epic | EPIC-TEN-10 (M007 Audit, Monitoring and Reporting and M012 Non-Functional Requirements (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md` slice(s) S5 (6.5); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 8 cards (ST-TEN10-005-BE-01 to ST-TEN10-005-BE-08) |
| Contracts | C-TEN10-05, C-TEN10-06, C-TEN10-07; uses none |
| Test cases | 6 (3 security) |
| Test-pack card | ST-TEN10-005-BE-08 |
| Register overrides on cards | 2 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN10-005.1 | AC-SEC-TEN-17-02 | Given the key-based calls under /v1/telemetry, when they are called with a missing, wrong, revoked or out-of-scope key, then they are refused (401 or 403) and the tenant is the tenant of the key. | TC-TEN10-005-S01 | ST-TEN10-005-BE-01, ST-TEN10-005-BE-08 |
| TEN10-005.2 | AC-SEC-TEN-17-01 | Given a signed-in user of tenant A, when they send another tenant's identifier, gate or run id to the /v1/telemetry parameters, series or evaluations calls, then nothing of tenant B is returned, the standard error is returned and the attempt is recorded; every figure is limited to the tenant of the credential. Uses `tenant_scope_service.py`. | TC-TEN10-005-S02 | ST-TEN10-005-BE-01, ST-TEN10-005-BE-02, ST-TEN10-005-BE-03, ST-TEN10-005-BE-08 |
| TEN10-005.3 | AC-SEC-TEN-17-06 | Given a metric name not on the list, a bad period, a step other than hour or day, a gate that is not the tenant's, a run id that is not a number or a format other than JSON or CSV, when it is sent to a /v1/telemetry call, then it is refused with the standard error naming the field. | TC-TEN10-005-S03 | ST-TEN10-005-BE-01, ST-TEN10-005-BE-02, ST-TEN10-005-BE-03, ST-TEN10-005-BE-08 |

Contract tests:

| Contract | Test case | Made to pass by |
|---|---|---|
| C-TEN10-05 | TC-TEN10-005-C05 | ST-TEN10-005-BE-01, ST-TEN10-005-BE-02, ST-TEN10-005-BE-03, ST-TEN10-005-BE-04, ST-TEN10-005-BE-05, ST-TEN10-005-BE-07 |
| C-TEN10-06 | TC-TEN10-005-C06 | ST-TEN10-005-BE-01, ST-TEN10-005-BE-02, ST-TEN10-005-BE-03, ST-TEN10-005-BE-04, ST-TEN10-005-BE-05, ST-TEN10-005-BE-07 |
| C-TEN10-07 | TC-TEN10-005-C07 | ST-TEN10-005-BE-01, ST-TEN10-005-BE-02, ST-TEN10-005-BE-03, ST-TEN10-005-BE-04, ST-TEN10-005-BE-05, ST-TEN10-005-BE-07 |

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (no `ST-TEN10-000-..` ids). The prerequisites below are reached through platform classes and ports with stand-ins (LLD section 8).

| Prerequisite | Source | Stand-in until it exists |
|---|---|---|
| none beyond the story's own cards | - | - |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN10-005-BE-07 | TC-TEN10-005-C05, TC-TEN10-005-C06, TC-TEN10-005-C07 | the test file `backend/tests/api/telemetry/test_v1_telemetry_api.py` itself (red) |
| 2 | ST-TEN10-005-BE-08 | TC-TEN10-005-S01, TC-TEN10-005-S02, TC-TEN10-005-S03 | the test file `backend/tests/security/telemetry/test_v1_telemetry_security.py` itself (red) |
| 3 | ST-TEN10-005-BE-04 | TC-TEN10-005-C05, TC-TEN10-005-C06, TC-TEN10-005-C07 | `backend/apps/recognition_api/schemas/telemetry/telemetry_query_schema.py`: TelemetryQuerySchema: check (calls TelemetryQueryPolicy) |
| 4 | ST-TEN10-005-BE-05 | TC-TEN10-005-C05, TC-TEN10-005-C06, TC-TEN10-005-C07 | `backend/apps/recognition_api/presenters/telemetry_presenter.py`: TelemetryPresenter: present (calls KpiViewService.strip) |
| 5 | ST-TEN10-005-BE-01 | TC-TEN10-005-S01, TC-TEN10-005-S02, TC-TEN10-005-S03, TC-TEN10-005-C05, TC-TEN10-005-C06, TC-TEN10-005-C07 | `backend/apps/recognition_api/routers/telemetry/parameters_router.py`: parameters_router: get_parameters (GET /v1/telemetry/parameters) |
| 6 | ST-TEN10-005-BE-02 | TC-TEN10-005-S02, TC-TEN10-005-S03, TC-TEN10-005-C05, TC-TEN10-005-C06, TC-TEN10-005-C07 | `backend/apps/recognition_api/routers/telemetry/evaluations_router.py`: evaluations_router: get_evaluations (GET /v1/telemetry/evaluations) |
| 7 | ST-TEN10-005-BE-03 | TC-TEN10-005-S02, TC-TEN10-005-S03, TC-TEN10-005-C05, TC-TEN10-005-C06, TC-TEN10-005-C07 | `backend/apps/recognition_api/routers/telemetry/series_router.py`: series_router: get_series (GET /v1/telemetry/series) |
| 8 | ST-TEN10-005-BE-06 | smoke case | `backend/apps/recognition_api/main.py`: create_app: include the three routers |

## 5. The sub-tasks

### ST-TEN10-005-BE-01 parameters_router: get_parameters

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/routers/telemetry/parameters_router.py` (New; Beside the existing `logs_router.py` and `summary_router.py` (kept)) |
| Classes and methods | `parameters_router`: `get_parameters` (GET `/v1/telemetry/parameters`). Contract: C-TEN10-05 |
| What to do | 1. Create `backend/apps/recognition_api/routers/telemetry/parameters_router.py`.<br>2. Add the route function(s) `parameters_router`, `get_parameters` to `backend/apps/recognition_api/routers/telemetry/parameters_router.py`. Keep them thin: run the guard, take the schema, make one service call, return the presenter result. No business rule inside.<br>3. LLD S5, /v1/telemetry, step 3: Call the shared service of the panel; present counts, rates and times only.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-001-BE-11 (`ParametersService.get_parameters`); ST-TEN10-003-BE-04 (`EvaluationService.get_run_detail`); ST-TEN10-002-BE-01 (`SpeedMetricsService.series_points`); ST-TEN10-005-BE-05 (`TelemetryPresenter.present`); ST-TEN10-005-BE-08 (tests written first) |
| Test first | From the test pack ST-TEN10-005-BE-08: TC-TEN10-005-S01, TC-TEN10-005-S02, TC-TEN10-005-S03, TC-TEN10-005-C05, TC-TEN10-005-C06, TC-TEN10-005-C07. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 (6.5), table `Steps: `/v1/telemetry` calls` |
| OWASP | A01 · AC-SEC-TEN-17-02 · Key-based calls are refused for a missing, wrong, revoked or out-of-scope key; the tenant is the tenant of the key |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN10-005-S01` of AC-SEC-TEN-17-02 pass, and `@owasp A01 AC-SEC-TEN-17-02` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-005-BE-02 evaluations_router: get_evaluations

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/routers/telemetry/evaluations_router.py` (New) |
| Classes and methods | `evaluations_router`: `get_evaluations` (GET `/v1/telemetry/evaluations`). Contract: C-TEN10-06 |
| What to do | 1. Create `backend/apps/recognition_api/routers/telemetry/evaluations_router.py`.<br>2. Add the route function(s) `evaluations_router`, `get_evaluations` to `backend/apps/recognition_api/routers/telemetry/evaluations_router.py`. Keep them thin: run the guard, take the schema, make one service call, return the presenter result. No business rule inside.<br>3. The LLD gives no separate steps for this file: build what the file row says (`evaluations_router`: `get_evaluations` (GET `/v1/telemetry/evaluations`)).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-005-BE-08 (tests written first) |
| Test first | From the test pack ST-TEN10-005-BE-08: TC-TEN10-005-S02, TC-TEN10-005-S03, TC-TEN10-005-C05, TC-TEN10-005-C06, TC-TEN10-005-C07. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 (6.5), file table row ST-TEN10-005-BE-02 |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-005-BE-03 series_router: get_series

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/routers/telemetry/series_router.py` (Reuse (owner EPIC-TEN-01, C-TEN01-02)). **Register DR-03:** C-TEN10-07 is reference-only: `/v1/telemetry/series` is EPIC-TEN-01's. This card checks that the shared query schema and presenter accept the speed metrics and tests the route; it builds no second route. |
| Classes and methods | `series_router`: `get_series` (GET `/v1/telemetry/series`). Contract: C-TEN10-07 |
| What to do | 1. Register DR-03: C-TEN10-07 is reference-only: `/v1/telemetry/series` is EPIC-TEN-01's. This card checks that the shared query schema and presenter accept the speed metrics and tests the route; it builds no second route.<br>2. Do not rebuild `backend/apps/recognition_api/routers/telemetry/series_router.py`: it belongs to another epic or is shared. Call it and test the behaviour this story needs; if it is not in the repo yet, use the stand-in named in LLD 8.2 and say so in the pull request.<br>3. What this story needs from it: `series_router`: `get_series` (GET `/v1/telemetry/series`).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-005-BE-08 (tests written first) |
| Test first | From the test pack ST-TEN10-005-BE-08: TC-TEN10-005-S02, TC-TEN10-005-S03, TC-TEN10-005-C05, TC-TEN10-005-C06, TC-TEN10-005-C07. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 (6.5), file table row ST-TEN10-005-BE-03 |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-005-BE-04 TelemetryQuerySchema: check

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/schemas/telemetry/telemetry_query_schema.py` (New; `schemas/` has only .gitkeep) |
| Classes and methods | `TelemetryQuerySchema`: `check` (calls `TelemetryQueryPolicy`) [security]. Contract: C-TEN10-05, C-TEN10-06, C-TEN10-07 |
| What to do | 1. Create `backend/apps/recognition_api/schemas/telemetry/telemetry_query_schema.py`.<br>2. Add the schema `TelemetryQuerySchema`, `check`, `TelemetryQueryPolicy`. Check every field on the server and name the field in the refusal; hostile text is refused, never passed on.<br>3. LLD S5, /v1/telemetry, step 2: Check the query with the same rules as the console.<br>4. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-001-BE-08 (`TelemetryQueryPolicy`); ST-TEN10-005-BE-08 (tests written first) |
| Test first | From the test pack ST-TEN10-005-BE-08: TC-TEN10-005-C05, TC-TEN10-005-C06, TC-TEN10-005-C07. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 (6.5), table `Steps: `/v1/telemetry` calls` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-005-BE-05 TelemetryPresenter: present

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/presenters/telemetry_presenter.py` (New; `presenters/` has only .gitkeep) |
| Classes and methods | `TelemetryPresenter`: `present` (calls `KpiViewService.strip`) [security]. Contract: C-TEN10-05, C-TEN10-06, C-TEN10-07 |
| What to do | 1. Create `backend/apps/recognition_api/presenters/telemetry_presenter.py`.<br>2. Add the presenter `TelemetryPresenter`, `present`, `KpiViewService.strip`. It shapes the reply from the service result and holds no secret, hash, link or token.<br>3. LLD S5, /v1/telemetry, step 3: Call the shared service of the panel; present counts, rates and times only.<br>4. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-005-BE-08 (tests written first) |
| Test first | From the test pack ST-TEN10-005-BE-08: TC-TEN10-005-C05, TC-TEN10-005-C06, TC-TEN10-005-C07. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 (6.5), table `Steps: `/v1/telemetry` calls` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-005-BE-06 create_app: include the three routers

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/main.py` (Extend (exists, skeleton). `create_app` raises NotImplementedError today). **Register DR-03:** Include `parameters_router` and `evaluations_router`; the series router is included by EPIC-TEN-01 (include it here only if EPIC-TEN-01 is built later). |
| Classes and methods | `create_app`: include the three routers. Contract: C-TEN10-05 |
| What to do | 1. Register DR-03: Include `parameters_router` and `evaluations_router`; the series router is included by EPIC-TEN-01 (include it here only if EPIC-TEN-01 is built later).<br>2. Extend `backend/apps/recognition_api/main.py`.<br>3. Extend `create_app`: add the include or register lines the LLD names. Order matters where paths overlap.<br>4. The LLD gives no separate steps for this file: build what the file row says (`create_app`: include the three routers).<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-005-BE-08 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-005-BE-08; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 (6.5), file table row ST-TEN10-005-BE-06 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-005-BE-07 test_v1_telemetry_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/telemetry/test_v1_telemetry_api.py` (New) |
| Classes and methods | `TestV1TelemetryApi` (C: the three calls equal the console calls). Contract: C-TEN10-05, C-TEN10-06, C-TEN10-07 |
| What to do | 1. Create `backend/tests/api/telemetry/test_v1_telemetry_api.py` (New) before any code card is started.<br>2. Write these cases, red first: C: the three calls equal the console calls.<br>3. Name each case with its id: TC-TEN10-005-C05, TC-TEN10-005-C06, TC-TEN10-005-C07.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/api-pytest/. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-005-C05, TC-TEN10-005-C06, TC-TEN10-005-C07. Pack card: ST-TEN10-005-BE-08. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 (6.5), file table row ST-TEN10-005-BE-07 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-005-BE-08 test_v1_telemetry_security.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/telemetry/test_v1_telemetry_security.py` (New) |
| Classes and methods | `TestV1TelemetrySecurity` (S: missing, wrong, revoked, out-of-scope key; bad query). Contract: C-TEN10-05, C-TEN10-06, C-TEN10-07 |
| What to do | 1. Create `backend/tests/security/telemetry/test_v1_telemetry_security.py` (New) before any code card is started.<br>2. Write these cases, red first: S: missing, wrong, revoked, out-of-scope key; bad query.<br>3. Name each case with its id: TC-TEN10-005-S01, TC-TEN10-005-S02, TC-TEN10-005-S03.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/security/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-005-S01, TC-TEN10-005-S02, TC-TEN10-005-S03. Pack card: ST-TEN10-005-BE-08. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 (6.5), file table row ST-TEN10-005-BE-08 |
| OWASP | A01 · AC-SEC-TEN-17-02 · proves the control built in ST-TEN10-005-BE-01: Key-based calls are refused for a missing, wrong, revoked or out-of-scope key; the tenant is the tenant of the key; A01 · AC-SEC-TEN-17-01 · proves the control built in ST-TEN10-001-BE-03: A user of tenant A cannot read tenant B: the tenant comes from the session; another tenant's gate is refused; A03 · AC-SEC-TEN-17-06 · proves the control built in ST-TEN10-001-BE-08: Period, gate, panel, metric, step, run id and format are checked on the server; the error names the field |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN10-005-S01, TC-TEN10-005-S02, TC-TEN10-005-S03, TC-TEN10-005-C05, TC-TEN10-005-C06, TC-TEN10-005-C07); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN10-005-BE-01 | TEN10-005.1, TEN10-005.2, TEN10-005.3, C-TEN10-05, C-TEN10-06, C-TEN10-07 | TC-TEN10-005-S01, TC-TEN10-005-S02, TC-TEN10-005-S03, TC-TEN10-005-C05, TC-TEN10-005-C06, TC-TEN10-005-C07 | `backend/apps/recognition_api/routers/telemetry/parameters_router.py` | S5 (6.5) |
| ST-TEN10-005-BE-02 | TEN10-005.2, TEN10-005.3, C-TEN10-05, C-TEN10-06, C-TEN10-07 | TC-TEN10-005-S02, TC-TEN10-005-S03, TC-TEN10-005-C05, TC-TEN10-005-C06, TC-TEN10-005-C07 | `backend/apps/recognition_api/routers/telemetry/evaluations_router.py` | S5 (6.5) |
| ST-TEN10-005-BE-03 | TEN10-005.2, TEN10-005.3, C-TEN10-05, C-TEN10-06, C-TEN10-07 | TC-TEN10-005-S02, TC-TEN10-005-S03, TC-TEN10-005-C05, TC-TEN10-005-C06, TC-TEN10-005-C07 | `backend/apps/recognition_api/routers/telemetry/series_router.py` | S5 (6.5) |
| ST-TEN10-005-BE-04 | C-TEN10-05, C-TEN10-06, C-TEN10-07 | TC-TEN10-005-C05, TC-TEN10-005-C06, TC-TEN10-005-C07 | `backend/apps/recognition_api/schemas/telemetry/telemetry_query_schema.py` | S5 (6.5) |
| ST-TEN10-005-BE-05 | C-TEN10-05, C-TEN10-06, C-TEN10-07 | TC-TEN10-005-C05, TC-TEN10-005-C06, TC-TEN10-005-C07 | `backend/apps/recognition_api/presenters/telemetry_presenter.py` | S5 (6.5) |
| ST-TEN10-005-BE-06 | - | - | `backend/apps/recognition_api/main.py` | S5 (6.5) |
| ST-TEN10-005-BE-07 | C-TEN10-05, C-TEN10-06, C-TEN10-07 | TC-TEN10-005-C05, TC-TEN10-005-C06, TC-TEN10-005-C07 | `backend/tests/api/telemetry/test_v1_telemetry_api.py` | S5 (6.5) |
| ST-TEN10-005-BE-08 | TEN10-005.1, TEN10-005.2, TEN10-005.3 | TC-TEN10-005-S01, TC-TEN10-005-S02, TC-TEN10-005-S03 | `backend/tests/security/telemetry/test_v1_telemetry_security.py` | S5 (6.5) |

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
| 1 | D-1: Overlaps not in `contract-overlaps.md`: C-TEN10-07 equals C-TEN01-02 (`/v1/telemetry/series`); C-TEN10-04 (`/kpis/{panel}?format=csv`) covers C-TEN01-05 (series CSV) | {blue}EPIC-TEN-01 owns the series routes and the series CSV; EPIC-TEN-10 keeps the other panels. Both are built in one file, so only the owner line changes.{/blue} | Open |
| 2 | Register DR-03 over the LLD: ST-TEN10-005-BE-03: LLD says 'New. Also named by EPIC-TEN-01 (C-TEN01-02): one file; Open ', the register gives 'Reuse (owner EPIC-TEN-01, C-TEN01-02)' | {blue}C-TEN10-07 is reference-only: `/v1/telemetry/series` is EPIC-TEN-01's. This card checks that the shared query schema and presenter accept the speed metrics and tests the route; it builds no second route.{/blue} | Decided by register DR-03 |
| 3 | Register DR-03 over the LLD: the register adds a rule to ST-TEN10-005-BE-06 | {blue}Include `parameters_router` and `evaluations_router`; the series router is included by EPIC-TEN-01 (include it here only if EPIC-TEN-01 is built later).{/blue} | Decided by register DR-03 |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN10-005 (8 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
