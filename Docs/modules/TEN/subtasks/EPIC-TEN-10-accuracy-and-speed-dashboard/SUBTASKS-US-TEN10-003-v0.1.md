# Sub-tasks US-TEN10-003 Evaluation runs, curves and the age of the latest run

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN10-003. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN10-003 Evaluation runs, curves and the age of the latest run (BE) |
| Epic | EPIC-TEN-10 (M007 Audit, Monitoring and Reporting and M012 Non-Functional Requirements (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md` slice(s) S3 (6.3); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 21 cards (ST-TEN10-003-BE-01 to ST-TEN10-003-BE-21) |
| Contracts | C-TEN10-02; uses none |
| Test cases | 20 (7 security) |
| Test-pack card | ST-TEN10-003-BE-21 |
| Register overrides on cards | 2 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN10-003.1 | AC-TEN-17-01 | {blue}Given at least one evaluation run, when the evaluations call is made, then it returns the date of the latest run and the number of labelled pictures it used, and marks the speed figures as live.{/blue} | TC-TEN10-003-J01, TC-TEN10-003-P01 | ST-TEN10-003-BE-04, ST-TEN10-003-BE-19, ST-TEN10-003-BE-01, ST-TEN10-003-BE-20 |
| TEN10-003.2 | AC-TEN-17-10 | Given no evaluation run has been stored for the tenant, when the call is made, then it returns no run, no accuracy figure and no status for FAR, FRR, APCER or BPCER. | TC-TEN10-003-J02, TC-TEN10-003-P02 | ST-TEN10-003-BE-04, ST-TEN10-003-BE-19, ST-TEN10-003-BE-01, ST-TEN10-003-BE-20 |
| TEN10-003.3 | AC-TEN-17-12 | Given the latest run is older than 90 days (shared day helper, clock test at the 90th day), when the call is made, then the reply flags it with the run date; the figures of that run are still returned. | TC-TEN10-003-J03, TC-TEN10-003-P03 | ST-TEN10-003-BE-04, ST-TEN10-003-BE-19, ST-TEN10-003-BE-01, ST-TEN10-003-BE-20 |
| TEN10-003.4 | AC-TEN-17-13 | {blue}Given a run, when the threshold curve is returned, then FAR and FRR are given against the match threshold together with the chosen threshold in force for the tenant (0.42 by default).{/blue} | TC-TEN10-003-J04, TC-TEN10-003-P04 | ST-TEN10-003-BE-04, ST-TEN10-003-BE-06, ST-TEN10-003-BE-19, ST-TEN10-003-BE-01, ST-TEN10-003-BE-20 |
| TEN10-003.5 | AC-TEN-17-14 | {blue}Given a run, when the spoof curve is returned, then APCER and BPCER are given against the live-person score.{/blue} | TC-TEN10-003-J05, TC-TEN10-003-P05 | ST-TEN10-003-BE-04, ST-TEN10-003-BE-19, ST-TEN10-003-BE-01, ST-TEN10-003-BE-20 |
| TEN10-003.6 | AC-TEN-17-18 | {blue}Given any figure of the reply, when it is read, then it says whether it is live or measured, and for a measured figure the run date and size.{/blue} | TC-TEN10-003-J06, TC-TEN10-003-P06 | ST-TEN10-003-BE-04, ST-TEN10-003-BE-19, ST-TEN10-003-BE-01, ST-TEN10-003-BE-20 |
| TEN10-003.7 | AC-SEC-TEN-17-01 | Given a signed-in user of tenant A, when they send another tenant's identifier, gate or run id to the evaluations call, then nothing of tenant B is returned, the standard error is returned and the attempt is recorded; every figure is limited to the tenant of the credential. Uses `tenant_scope_service.py`. | TC-TEN10-003-S01 | ST-TEN10-003-BE-04, ST-TEN10-003-BE-21 |
| TEN10-003.8 | AC-SEC-TEN-17-04 | {blue}Given a Platform Super Admin or Platform Support user, when they call the evaluations call through the tenant routes, then the server refuses them until a decision gives them a right.{/blue} | TC-TEN10-003-S02 | ST-TEN10-003-BE-01, ST-TEN10-003-BE-21 |
| TEN10-003.9 | AC-SEC-TEN-17-06 | Given a run id that is not a number or not the tenant's, a gate that is not the tenant's, or a format other than JSON or CSV, when it is sent to the evaluations call, then the server refuses it with the standard error naming the field. | TC-TEN10-003-S03 | ST-TEN10-003-BE-01, ST-TEN10-003-BE-21 |
| TEN10-003.10 | AC-SEC-TEN-17-07 | Given hostile strings in the run or gate parameters, when they are sent, then they are plain text and no query is altered. | TC-TEN10-003-S04 | ST-TEN10-003-BE-08, ST-TEN10-003-BE-21 |
| TEN10-003.11 | AC-SEC-TEN-17-10 | Given any evaluations reply, when it is read, then it holds no photo, no face template, no employee ID and no identifier of a test picture; accuracy appears only as counts, rates and curve points. | TC-TEN10-003-S05 | ST-TEN10-003-BE-01, ST-TEN10-003-BE-21 |
| TEN10-003.12 | AC-SEC-TEN-17-12 | {blue}Given a stored evaluation result, when anyone tries to change it through the console or the API, then it is refused; results are written only by the evaluation command, and a change made behind the application is detected.{/blue} | TC-TEN10-003-S06 | ST-TEN10-003-BE-01, ST-TEN10-003-BE-21 |
| TEN10-003.13 | AC-SEC-TEN-17-15 | Given any failure of the evaluations call, when the server answers, then the body is the standard failure body without stack, query or path. | TC-TEN10-003-S07 | ST-TEN10-003-BE-01, ST-TEN10-003-BE-21 |

Contract tests:

| Contract | Test case | Made to pass by |
|---|---|---|
| C-TEN10-02 | TC-TEN10-003-C02 | ST-TEN10-003-BE-01, ST-TEN10-003-BE-02, ST-TEN10-003-BE-03, ST-TEN10-003-BE-20 |

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (no `ST-TEN10-000-..` ids). The prerequisites below are reached through platform classes and ports with stand-ins (LLD section 8).

| Prerequisite | Source | Stand-in until it exists |
|---|---|---|
| Reuse IstDayService (libs/common) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Port `ChosenThresholdPort` (`chosen_threshold(tenant_id)`) | EPIC-TEN-06 | `FixedThreshold` (0.42) (trigger: TEN-06 policy lib built) |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN10-003-BE-19 | TC-TEN10-003-J01, TC-TEN10-003-J02, TC-TEN10-003-J03, TC-TEN10-003-J04, TC-TEN10-003-J05, TC-TEN10-003-J06 | the test file `backend/libs/telemetry/services/test_evaluation_service.py` itself (red) |
| 2 | ST-TEN10-003-BE-20 | TC-TEN10-003-P01, TC-TEN10-003-P02, TC-TEN10-003-P03, TC-TEN10-003-P04, TC-TEN10-003-P05, TC-TEN10-003-P06, TC-TEN10-003-C02 | the test file `backend/tests/api/telemetry/test_kpi_evaluations_api.py` itself (red) |
| 3 | ST-TEN10-003-BE-21 | TC-TEN10-003-S01, TC-TEN10-003-S02, TC-TEN10-003-S03, TC-TEN10-003-S04, TC-TEN10-003-S05, TC-TEN10-003-S06, TC-TEN10-003-S07 | the test file `backend/tests/security/telemetry/test_kpi_evaluations_security.py` itself (red) |
| 4 | ST-TEN10-003-BE-16 | smoke case | `backend/migrations/versions/0018_evaluation_runs.py`: Alembic revision 0018 (DR-11): tables evaluation_runs (with kind, ... |
| 5 | ST-TEN10-003-BE-17 | smoke case | `backend/libs/telemetry/errors/run_not_found_exception.py`: RunNotFoundException (same answer for unknown and for another ... |
| 6 | ST-TEN10-003-BE-18 | smoke case | `backend/libs/telemetry/errors/evaluation_integrity_exception.py`: EvaluationIntegrityException (digest does not match; no detail ... |
| 7 | ST-TEN10-003-BE-13 | smoke case | `backend/libs/telemetry/models/evaluation_run_model.py`: EvaluationRunModel (adds result_digest, kind: accuracy, speed, load) |
| 8 | ST-TEN10-003-BE-14 | smoke case | `backend/libs/telemetry/models/evaluation_result_model.py`: EvaluationResultModel |
| 9 | ST-TEN10-003-BE-15 | smoke case | `backend/libs/telemetry/models/evaluation_point_model.py`: EvaluationPointModel |
| 10 | ST-TEN10-003-BE-05 | smoke case | `backend/libs/telemetry/ports/chosen_threshold_port.py`: ChosenThresholdPort: chosen_threshold(tenant_id) (default 0.42) |
| 11 | ST-TEN10-003-BE-07 | smoke case | `backend/libs/telemetry/repositories/evaluation_run/contract.py`: EvaluationRunRepository (Protocol): list_runs, get_in_tenant, add_run |
| 12 | ST-TEN10-003-BE-09 | smoke case | `backend/libs/telemetry/repositories/evaluation_result/contract.py`: EvaluationResultRepository (Protocol): for_run, add_results |
| 13 | ST-TEN10-003-BE-11 | smoke case | `backend/libs/telemetry/repositories/evaluation_point/contract.py`: EvaluationPointRepository (Protocol): for_run, add_points |
| 14 | ST-TEN10-003-BE-08 | TC-TEN10-003-S04 | `backend/libs/telemetry/repositories/evaluation_run/database.py`: DatabaseEvaluationRunRepository: list_runs (parameterised, tenant ... |
| 15 | ST-TEN10-003-BE-10 | smoke case | `backend/libs/telemetry/repositories/evaluation_result/database.py`: DatabaseEvaluationResultRepository |
| 16 | ST-TEN10-003-BE-12 | smoke case | `backend/libs/telemetry/repositories/evaluation_point/database.py`: DatabaseEvaluationPointRepository |
| 17 | ST-TEN10-003-BE-02 | TC-TEN10-003-C02 | `backend/apps/admin_api/schemas/telemetry/evaluations_query_schema.py`: EvaluationsQuerySchema: check_run_id, check_gate, check_format |
| 18 | ST-TEN10-003-BE-03 | TC-TEN10-003-C02 | `backend/apps/admin_api/schemas/telemetry/evaluations_reply_schema.py`: EvaluationsReplySchema, RunItemSchema, CurvePointSchema |
| 19 | ST-TEN10-003-BE-04 | TC-TEN10-003-J01, TC-TEN10-003-P01, TC-TEN10-003-J02, TC-TEN10-003-P02, TC-TEN10-003-J03, TC-TEN10-003-P03, TC-TEN10-003-J04, TC-TEN10-003-P04, TC-TEN10-003-J05, TC-TEN10-003-P05, TC-TEN10-003-J06, TC-TEN10-003-P06, TC-TEN10-003-S01 | `backend/libs/telemetry/services/evaluation_service.py`: EvaluationService: latest_run, list_runs, get_run_detail, ... |
| 20 | ST-TEN10-003-BE-06 | TC-TEN10-003-J04, TC-TEN10-003-P04 | `backend/libs/telemetry/services/policy_threshold_service.py`: PolicyThresholdService: chosen_threshold (reads libs.policy) |
| 21 | ST-TEN10-003-BE-01 | TC-TEN10-003-P01, TC-TEN10-003-P02, TC-TEN10-003-P03, TC-TEN10-003-P04, TC-TEN10-003-P05, TC-TEN10-003-P06, TC-TEN10-003-S02, TC-TEN10-003-S03, TC-TEN10-003-S05, TC-TEN10-003-S06, TC-TEN10-003-S07, TC-TEN10-003-C02 | `backend/apps/admin_api/routers/monitoring/kpi_evaluations_router.py`: kpi_evaluations_router: get_evaluations (GET ... |

## 5. The sub-tasks

### ST-TEN10-003-BE-01 kpi_evaluations_router: get_evaluations

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/monitoring/kpi_evaluations_router.py` (New) |
| Classes and methods | `kpi_evaluations_router`: `get_evaluations` (GET `/admin/v1/kpis/evaluations`). Contract: C-TEN10-02 |
| What to do | 1. Create `backend/apps/admin_api/routers/monitoring/kpi_evaluations_router.py`.<br>2. Add the route function(s) `kpi_evaluations_router`, `get_evaluations` to `backend/apps/admin_api/routers/monitoring/kpi_evaluations_router.py`. Keep them thin: run the guard, take the schema, make one service call, return the presenter result. No business rule inside.<br>3. The LLD gives no separate steps for this file: build what the file row says (`kpi_evaluations_router`: `get_evaluations` (GET `/admin/v1/kpis/evaluations`)).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-003-BE-21 (tests written first) |
| Test first | From the test pack ST-TEN10-003-BE-21: TC-TEN10-003-P01, TC-TEN10-003-P02, TC-TEN10-003-P03, TC-TEN10-003-P04, TC-TEN10-003-P05, TC-TEN10-003-P06, TC-TEN10-003-S02, TC-TEN10-003-S03, TC-TEN10-003-S05, TC-TEN10-003-S06, TC-TEN10-003-S07, TC-TEN10-003-C02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), file table row ST-TEN10-003-BE-01 |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-003-BE-02 EvaluationsQuerySchema: check_run_id, check_gate, check_format

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/telemetry/evaluations_query_schema.py` (New) |
| Classes and methods | `EvaluationsQuerySchema`: `check_run_id`, `check_gate`, `check_format` [security]. Contract: C-TEN10-02 |
| What to do | 1. Create `backend/apps/admin_api/schemas/telemetry/evaluations_query_schema.py`.<br>2. Add the schema `EvaluationsQuerySchema`, `check_run_id`, `check_gate`, `check_format`. Check every field on the server and name the field in the refusal; hostile text is refused, never passed on.<br>3. The LLD gives no separate steps for this file: build what the file row says (`EvaluationsQuerySchema`: `check_run_id`, `check_gate`, `check_format` [security]).<br>4. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-003-BE-21 (tests written first) |
| Test first | From the test pack ST-TEN10-003-BE-21: TC-TEN10-003-C02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), file table row ST-TEN10-003-BE-02 |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-003-BE-03 EvaluationsReplySchema, RunItemSchema, CurvePointSchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/telemetry/evaluations_reply_schema.py` (New) |
| Classes and methods | `EvaluationsReplySchema`, `RunItemSchema`, `CurvePointSchema`. Contract: C-TEN10-02 |
| What to do | 1. Create `backend/apps/admin_api/schemas/telemetry/evaluations_reply_schema.py`.<br>2. Add the schema `EvaluationsReplySchema`, `RunItemSchema`, `CurvePointSchema`. Check every field on the server and name the field in the refusal; hostile text is refused, never passed on.<br>3. The LLD gives no separate steps for this file: build what the file row says (`EvaluationsReplySchema`, `RunItemSchema`, `CurvePointSchema`).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-003-BE-21 (tests written first) |
| Test first | From the test pack ST-TEN10-003-BE-21: TC-TEN10-003-C02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), file table row ST-TEN10-003-BE-03 |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-003-BE-04 EvaluationService: latest_run, list_runs, get_run_detail, ...

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/telemetry/services/evaluation_service.py` (New) |
| Classes and methods | `EvaluationService`: `latest_run`, `list_runs`, `get_run_detail`, `older_than_90_days`, `verify_digest` [security]. Contract: C-TEN10-02 |
| What to do | 1. Create `backend/libs/telemetry/services/evaluation_service.py`.<br>2. Add the service `EvaluationService`, `latest_run`, `list_runs`, `get_run_detail`, `older_than_90_days`, `verify_digest`. Follow the numbered steps below; no class passes 250 lines and no method 30.<br>3. LLD S3, EvaluationService.get_run_detail, step 1: Read the runs of the tenant newest first; take the chosen run id if it is the tenant's, else the latest. A run id of another tenant answers like an unknown id.<br>4. LLD S3, EvaluationService.get_run_detail, step 2: Read results and curve points of the run.<br>5. LLD S3, EvaluationService.get_run_detail, step 3: Check the stored digest of the run against its results; a mismatch refuses the figures and is logged.<br>6. LLD S3, EvaluationService.get_run_detail, step 4: Age: older than 90 days by the shared IST day rule (the 90th day is not yet old); the figures of the old run are still returned.<br>7. LLD S3, EvaluationService.get_run_detail, step 5: Read the strictness in force as `chosen_threshold` (0.42 by default); mark runs made before a model change.<br>8. LLD S3, EvaluationService.get_run_detail, step 6: Label every figure live or measured, with the run date and size for a measured one.<br>9. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>10. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-003-BE-07 (`EvaluationRunRepository.get_in_tenant`); ST-TEN10-003-BE-17 (`RunNotFoundException`); ST-TEN10-003-BE-09 (`EvaluationResultRepository.for_run`); ST-TEN10-003-BE-11 (`EvaluationPointRepository.for_run`); ST-TEN10-003-BE-18 (`EvaluationIntegrityException`); Reuse IstDayService (libs/common); ST-TEN10-003-BE-05 (`ChosenThresholdPort.chosen_threshold`); ST-TEN10-001-BE-07 (`KpiViewService.strip`); ST-TEN10-003-BE-21 (tests written first) |
| Test first | From the test pack ST-TEN10-003-BE-21: TC-TEN10-003-J01, TC-TEN10-003-P01, TC-TEN10-003-J02, TC-TEN10-003-P02, TC-TEN10-003-J03, TC-TEN10-003-P03, TC-TEN10-003-J04, TC-TEN10-003-P04, TC-TEN10-003-J05, TC-TEN10-003-P05, TC-TEN10-003-J06, TC-TEN10-003-P06, TC-TEN10-003-S01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), table `Steps: `EvaluationService.get_run_detail` and `older_than_90_days`` |
| OWASP | A01 · AC-SEC-TEN-17-01 · A run id of another tenant answers like an unknown id and is recorded |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN10-003-S01` of AC-SEC-TEN-17-01 pass, and `@owasp A01 AC-SEC-TEN-17-01` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: the second write is made to fail and the first is shown undone; tests TC-TEN10-003-S01; Date rule: uses the shared day helper `IstDayService`; a test with the clock at 23:00 local time (day 7 / day 90 edge); tests TC-TEN10-003-J03, TC-TEN10-003-P03. |

### ST-TEN10-003-BE-05 ChosenThresholdPort: chosen_threshold

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/ports/chosen_threshold_port.py` (New; Value held by EPIC-TEN-06 (`libs/policy`)) |
| Classes and methods | `ChosenThresholdPort`: `chosen_threshold(tenant_id)` (default 0.42). Contract: C-TEN10-02 |
| What to do | 1. Create `backend/libs/telemetry/ports/chosen_threshold_port.py`.<br>2. Add the port `ChosenThresholdPort`, `chosen_threshold` (Protocol) so the real service can be swapped in later without touching the callers.<br>3. LLD S3, EvaluationService.get_run_detail, step 5: Read the strictness in force as `chosen_threshold` (0.42 by default); mark runs made before a model change.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | port `ChosenThresholdPort` (stand-in in LLD 8.2); ST-TEN10-003-BE-21 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-003-BE-21; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), table `Steps: `EvaluationService.get_run_detail` and `older_than_90_days`` |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-003-BE-06 PolicyThresholdService: chosen_threshold

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/services/policy_threshold_service.py` (New) |
| Classes and methods | `PolicyThresholdService`: `chosen_threshold` (reads `libs.policy`). Contract: C-TEN10-02 |
| What to do | 1. Create `backend/libs/telemetry/services/policy_threshold_service.py`.<br>2. Add the service `PolicyThresholdService`, `chosen_threshold`, `libs.policy`. Follow the numbered steps below; no class passes 250 lines and no method 30.<br>3. LLD S3, EvaluationService.get_run_detail, step 5: Read the strictness in force as `chosen_threshold` (0.42 by default); mark runs made before a model change.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-003-BE-05 (`ChosenThresholdPort.chosen_threshold`); ST-TEN10-003-BE-21 (tests written first) |
| Test first | From the test pack ST-TEN10-003-BE-21: TC-TEN10-003-J04, TC-TEN10-003-P04. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), table `Steps: `EvaluationService.get_run_detail` and `older_than_90_days`` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-003-BE-07 EvaluationRunRepository : list_runs, get_in_tenant, add_run

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/repositories/evaluation_run/contract.py` (New) |
| Classes and methods | `EvaluationRunRepository` (Protocol): `list_runs`, `get_in_tenant`, `add_run`. Contract: C-TEN10-02 |
| What to do | 1. Create `backend/libs/telemetry/repositories/evaluation_run/contract.py`.<br>2. Add the repository contract `EvaluationRunRepository`, `list_runs`, `get_in_tenant`, `add_run` (Protocol): names and signatures only; the tenant comes from the caller.<br>3. LLD S3, EvaluationService.get_run_detail, step 1: Read the runs of the tenant newest first; take the chosen run id if it is the tenant's, else the latest. A run id of another tenant answers like an unknown id.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-003-BE-17 (`RunNotFoundException`); ST-TEN10-003-BE-21 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-003-BE-21; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), table `Steps: `EvaluationService.get_run_detail` and `older_than_90_days`` |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-003-BE-08 DatabaseEvaluationRunRepository: list_runs

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/repositories/evaluation_run/database.py` (New) |
| Classes and methods | `DatabaseEvaluationRunRepository`: `list_runs` (parameterised, tenant filter) [security]. Contract: C-TEN10-02 |
| What to do | 1. Create `backend/libs/telemetry/repositories/evaluation_run/database.py`.<br>2. Add the database repository `DatabaseEvaluationRunRepository`, `list_runs`. Parameterised queries only, tenant filter on every read (row-level security is the second wall).<br>3. The LLD gives no separate steps for this file: build what the file row says (`DatabaseEvaluationRunRepository`: `list_runs` (parameterised, tenant filter) [security]).<br>4. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-003-BE-21 (tests written first) |
| Test first | From the test pack ST-TEN10-003-BE-21: TC-TEN10-003-S04. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), file table row ST-TEN10-003-BE-08 |
| OWASP | A03 · AC-SEC-TEN-17-07 · Hostile text in the parameters is plain text; queries are parameterised |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN10-003-S04` of AC-SEC-TEN-17-07 pass, and `@owasp A03 AC-SEC-TEN-17-07` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-003-BE-09 EvaluationResultRepository : for_run, add_results

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/repositories/evaluation_result/contract.py` (New) |
| Classes and methods | `EvaluationResultRepository` (Protocol): `for_run`, `add_results`. Contract: C-TEN10-02 |
| What to do | 1. Create `backend/libs/telemetry/repositories/evaluation_result/contract.py`.<br>2. Add the repository contract `EvaluationResultRepository`, `for_run`, `add_results` (Protocol): names and signatures only; the tenant comes from the caller.<br>3. LLD S3, EvaluationService.get_run_detail, step 2: Read results and curve points of the run.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-003-BE-11 (`EvaluationPointRepository.for_run`); ST-TEN10-003-BE-21 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-003-BE-21; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), table `Steps: `EvaluationService.get_run_detail` and `older_than_90_days`` |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-003-BE-10 DatabaseEvaluationResultRepository

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/repositories/evaluation_result/database.py` (New) |
| Classes and methods | `DatabaseEvaluationResultRepository`. Contract: C-TEN10-02 |
| What to do | 1. Create `backend/libs/telemetry/repositories/evaluation_result/database.py`.<br>2. Add the database repository `DatabaseEvaluationResultRepository`. Parameterised queries only, tenant filter on every read (row-level security is the second wall).<br>3. The LLD gives no separate steps for this file: build what the file row says (`DatabaseEvaluationResultRepository`).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-003-BE-21 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-003-BE-21; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), file table row ST-TEN10-003-BE-10 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-003-BE-11 EvaluationPointRepository : for_run, add_points

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/repositories/evaluation_point/contract.py` (New) |
| Classes and methods | `EvaluationPointRepository` (Protocol): `for_run`, `add_points`. Contract: C-TEN10-02 |
| What to do | 1. Create `backend/libs/telemetry/repositories/evaluation_point/contract.py`.<br>2. Add the repository contract `EvaluationPointRepository`, `for_run`, `add_points` (Protocol): names and signatures only; the tenant comes from the caller.<br>3. LLD S3, EvaluationService.get_run_detail, step 2: Read results and curve points of the run.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-003-BE-09 (`EvaluationResultRepository.for_run`); ST-TEN10-003-BE-21 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-003-BE-21; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), table `Steps: `EvaluationService.get_run_detail` and `older_than_90_days`` |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-003-BE-12 DatabaseEvaluationPointRepository

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/repositories/evaluation_point/database.py` (New) |
| Classes and methods | `DatabaseEvaluationPointRepository`. Contract: C-TEN10-02 |
| What to do | 1. Create `backend/libs/telemetry/repositories/evaluation_point/database.py`.<br>2. Add the database repository `DatabaseEvaluationPointRepository`. Parameterised queries only, tenant filter on every read (row-level security is the second wall).<br>3. The LLD gives no separate steps for this file: build what the file row says (`DatabaseEvaluationPointRepository`).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-003-BE-21 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-003-BE-21; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), file table row ST-TEN10-003-BE-12 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-003-BE-13 EvaluationRunModel

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/models/evaluation_run_model.py` (New; Columns `result_digest` and `kind` not in Annex C (Open point D-4)). **Register DR-12:** `kind` and `result_digest` on `evaluation_runs` are decided by the register; open point D-4 is closed. |
| Classes and methods | `EvaluationRunModel` (adds `result_digest`, `kind`: accuracy, speed, load). Contract: C-TEN10-02 |
| What to do | 1. Register DR-12: `kind` and `result_digest` on `evaluation_runs` are decided by the register; open point D-4 is closed.<br>2. Create `backend/libs/telemetry/models/evaluation_run_model.py`.<br>3. Add the model `EvaluationRunModel`, `result_digest`, `kind` with the columns and types the LLD gives.<br>4. The LLD gives no separate steps for this file: build what the file row says (`EvaluationRunModel` (adds `result_digest`, `kind`: accuracy, speed, load)).<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-003-BE-21 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-003-BE-21; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), file table row ST-TEN10-003-BE-13 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-003-BE-14 EvaluationResultModel

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/models/evaluation_result_model.py` (New) |
| Classes and methods | `EvaluationResultModel`. Contract: C-TEN10-02 |
| What to do | 1. Create `backend/libs/telemetry/models/evaluation_result_model.py`.<br>2. Add the model `EvaluationResultModel` with the columns and types the LLD gives.<br>3. The LLD gives no separate steps for this file: build what the file row says (`EvaluationResultModel`).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-003-BE-21 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-003-BE-21; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), file table row ST-TEN10-003-BE-14 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-003-BE-15 EvaluationPointModel

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/models/evaluation_point_model.py` (New) |
| Classes and methods | `EvaluationPointModel`. Contract: C-TEN10-02 |
| What to do | 1. Create `backend/libs/telemetry/models/evaluation_point_model.py`.<br>2. Add the model `EvaluationPointModel` with the columns and types the LLD gives.<br>3. The LLD gives no separate steps for this file: build what the file row says (`EvaluationPointModel`).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-003-BE-21 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-003-BE-21; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), file table row ST-TEN10-003-BE-15 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-003-BE-16 0018_evaluation_runs.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/migrations/versions/0018_evaluation_runs.py` (New; Annex C.7 lists 0007; `versions/` has only .gitkeep). **Register DR-11, DR-12:** LLD says 0007_evaluation; the register number is 0018. |
| Classes and methods | Alembic revision 0018 (DR-11): tables `evaluation_runs` (with `kind`, `result_digest`), `evaluation_results`, `evaluation_points`, row-level security, grants: the application role may only select, the command role may only insert. Contract: C-TEN10-02 (LLD says: Alembic revision 0007: three tables, row-level security, grants: the application role may only select; the command role ) |
| What to do | 1. Register DR-11, DR-12: LLD says 0007_evaluation; the register number is 0018.<br>2. Create `backend/migrations/versions/0018_evaluation_runs.py`.<br>3. Write the Alembic revision `evaluation_runs`, `kind`, `result_digest`, `evaluation_results`, `evaluation_points`. Include the downgrade and the row-level security policy where the table holds tenant data.<br>4. The LLD gives no separate steps for this file: build what the file row says (Alembic revision 0018 (DR-11): tables `evaluation_runs` (with `kind`, `result_digest`), `evaluation_results`, `evaluation_points`, row-level security, grants: the application role may only select, the command role may only insert).<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-003-BE-21 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-003-BE-21; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), file table row ST-TEN10-003-BE-16 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-003-BE-17 RunNotFoundException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/errors/run_not_found_exception.py` (New) |
| Classes and methods | `RunNotFoundException` (same answer for unknown and for another tenant's run). Contract: C-TEN10-02 |
| What to do | 1. Create `backend/libs/telemetry/errors/run_not_found_exception.py`.<br>2. Add the exception `RunNotFoundException`: a fixed code and a plain message, no internal or provider detail.<br>3. LLD S3, EvaluationService.get_run_detail, step 1: Read the runs of the tenant newest first; take the chosen run id if it is the tenant's, else the latest. A run id of another tenant answers like an unknown id.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-003-BE-21 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-003-BE-21; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), table `Steps: `EvaluationService.get_run_detail` and `older_than_90_days`` |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-003-BE-18 EvaluationIntegrityException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/errors/evaluation_integrity_exception.py` (New) |
| Classes and methods | `EvaluationIntegrityException` (digest does not match; no detail outside). Contract: C-TEN10-02 |
| What to do | 1. Create `backend/libs/telemetry/errors/evaluation_integrity_exception.py`.<br>2. Add the exception `EvaluationIntegrityException`: a fixed code and a plain message, no internal or provider detail.<br>3. LLD S3, EvaluationService.get_run_detail, step 3: Check the stored digest of the run against its results; a mismatch refuses the figures and is logged.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-003-BE-21 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-003-BE-21; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), table `Steps: `EvaluationService.get_run_detail` and `older_than_90_days`` |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-003-BE-19 test_evaluation_service.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/services/test_evaluation_service.py` (New) |
| Classes and methods | `TestEvaluationService` (J: latest run, no run, day 90 clock test, strictness in force, digest mismatch). Contract: C-TEN10-02 |
| What to do | 1. Create `backend/libs/telemetry/services/test_evaluation_service.py` (New) before any code card is started.<br>2. Write these cases, red first: J: latest run, no run, day 90 clock test, strictness in force, digest mismatch.<br>3. Name each case with its id: TC-TEN10-003-J01, TC-TEN10-003-J02, TC-TEN10-003-J03, TC-TEN10-003-J04, TC-TEN10-003-J05, TC-TEN10-003-J06.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/unit-backend-jest/. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-003-J01, TC-TEN10-003-J02, TC-TEN10-003-J03, TC-TEN10-003-J04, TC-TEN10-003-J05, TC-TEN10-003-J06. Pack card: ST-TEN10-003-BE-21. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), file table row ST-TEN10-003-BE-19 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-003-BE-20 test_kpi_evaluations_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/telemetry/test_kpi_evaluations_api.py` (New) |
| Classes and methods | `TestKpiEvaluationsApi` (P: runs, curves, no run, labels live or measured). Contract: C-TEN10-02 |
| What to do | 1. Create `backend/tests/api/telemetry/test_kpi_evaluations_api.py` (New) before any code card is started.<br>2. Write these cases, red first: P: runs, curves, no run, labels live or measured.<br>3. Name each case with its id: TC-TEN10-003-P01, TC-TEN10-003-P02, TC-TEN10-003-P03, TC-TEN10-003-P04, TC-TEN10-003-P05, TC-TEN10-003-P06, TC-TEN10-003-C02.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/api-pytest/. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-003-P01, TC-TEN10-003-P02, TC-TEN10-003-P03, TC-TEN10-003-P04, TC-TEN10-003-P05, TC-TEN10-003-P06, TC-TEN10-003-C02. Pack card: ST-TEN10-003-BE-21. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), file table row ST-TEN10-003-BE-20 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-003-BE-21 test_kpi_evaluations_security.py

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/security/telemetry/test_kpi_evaluations_security.py` (New) |
| Classes and methods | `TestKpiEvaluationsSecurity` (S: tenant swap, platform user, run id, hostile text, no picture ids, change refused, failure body). Contract: C-TEN10-02 |
| What to do | 1. Create `backend/tests/security/telemetry/test_kpi_evaluations_security.py` (New) before any code card is started.<br>2. Write these cases, red first: S: tenant swap, platform user, run id, hostile text, no picture ids, change refused, failure body.<br>3. Name each case with its id: TC-TEN10-003-S01, TC-TEN10-003-S02, TC-TEN10-003-S03, TC-TEN10-003-S04, TC-TEN10-003-S05, TC-TEN10-003-S06, TC-TEN10-003-S07.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/security/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-003-S01, TC-TEN10-003-S02, TC-TEN10-003-S03, TC-TEN10-003-S04, TC-TEN10-003-S05, TC-TEN10-003-S06, TC-TEN10-003-S07. Pack card: ST-TEN10-003-BE-21. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S3 (6.3), file table row ST-TEN10-003-BE-21 |
| OWASP | A01 · AC-SEC-TEN-17-01 · proves the control built in ST-TEN10-001-BE-03: A user of tenant A cannot read tenant B: the tenant comes from the session; another tenant's gate is refused; A01 · AC-SEC-TEN-17-04 · proves the control built in ST-TEN10-001-BE-03: Platform Super Admin and Platform Support are refused on the tenant routes until a decision gives them a right; A03 · AC-SEC-TEN-17-06 · proves the control built in ST-TEN10-001-BE-08: Period, gate, panel, metric, step, run id and format are checked on the server; the error names the field; A03 · AC-SEC-TEN-17-07 · proves the control built in ST-TEN10-003-BE-08: Hostile text in the parameters is plain text; queries are parameterised; A02 · AC-SEC-TEN-17-10 · proves the control built in ST-TEN10-001-BE-07: Replies and files hold counts, rates and times only: no photo, template, employee id or test picture id; A08 · AC-SEC-TEN-17-12 · proves the control built in ST-TEN10-006-IN-08: Stored evaluation results cannot be changed through the console or the API; a change made behind the application is detected by a digest; A05 · AC-SEC-TEN-17-15 · proves the control built in ST-TEN10-001-BE-01: Any failure answers with the standard failure body, no stack, query or path |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN10-003-J01, TC-TEN10-003-P01, TC-TEN10-003-J02, TC-TEN10-003-P02, TC-TEN10-003-J03, TC-TEN10-003-P03, TC-TEN10-003-J04, TC-TEN10-003-P04, TC-TEN10-003-J05, TC-TEN10-003-P05, TC-TEN10-003-J06, TC-TEN10-003-P06, TC-TEN10-003-S01, TC-TEN10-003-S02, TC-TEN10-003-S03, TC-TEN10-003-S04, TC-TEN10-003-S05, TC-TEN10-003-S06, TC-TEN10-003-S07, TC-TEN10-003-C02); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN10-003-BE-01 | TEN10-003.1, TEN10-003.2, TEN10-003.3, TEN10-003.4, TEN10-003.5, TEN10-003.6, TEN10-003.8, TEN10-003.9, TEN10-003.11, TEN10-003.12, TEN10-003.13, C-TEN10-02 | TC-TEN10-003-P01, TC-TEN10-003-P02, TC-TEN10-003-P03, TC-TEN10-003-P04, TC-TEN10-003-P05, TC-TEN10-003-P06, TC-TEN10-003-S02, TC-TEN10-003-S03, TC-TEN10-003-S05, TC-TEN10-003-S06, TC-TEN10-003-S07, TC-TEN10-003-C02 | `backend/apps/admin_api/routers/monitoring/kpi_evaluations_router.py` | S3 (6.3) |
| ST-TEN10-003-BE-02 | C-TEN10-02 | TC-TEN10-003-C02 | `backend/apps/admin_api/schemas/telemetry/evaluations_query_schema.py` | S3 (6.3) |
| ST-TEN10-003-BE-03 | C-TEN10-02 | TC-TEN10-003-C02 | `backend/apps/admin_api/schemas/telemetry/evaluations_reply_schema.py` | S3 (6.3) |
| ST-TEN10-003-BE-04 | TEN10-003.1, TEN10-003.2, TEN10-003.3, TEN10-003.4, TEN10-003.5, TEN10-003.6, TEN10-003.7 | TC-TEN10-003-J01, TC-TEN10-003-P01, TC-TEN10-003-J02, TC-TEN10-003-P02, TC-TEN10-003-J03, TC-TEN10-003-P03, TC-TEN10-003-J04, TC-TEN10-003-P04, TC-TEN10-003-J05, TC-TEN10-003-P05, TC-TEN10-003-J06, TC-TEN10-003-P06, TC-TEN10-003-S01 | `backend/libs/telemetry/services/evaluation_service.py` | S3 (6.3) |
| ST-TEN10-003-BE-05 | - | - | `backend/libs/telemetry/ports/chosen_threshold_port.py` | S3 (6.3) |
| ST-TEN10-003-BE-06 | TEN10-003.4 | TC-TEN10-003-J04, TC-TEN10-003-P04 | `backend/libs/telemetry/services/policy_threshold_service.py` | S3 (6.3) |
| ST-TEN10-003-BE-07 | - | - | `backend/libs/telemetry/repositories/evaluation_run/contract.py` | S3 (6.3) |
| ST-TEN10-003-BE-08 | TEN10-003.10 | TC-TEN10-003-S04 | `backend/libs/telemetry/repositories/evaluation_run/database.py` | S3 (6.3) |
| ST-TEN10-003-BE-09 | - | - | `backend/libs/telemetry/repositories/evaluation_result/contract.py` | S3 (6.3) |
| ST-TEN10-003-BE-10 | - | - | `backend/libs/telemetry/repositories/evaluation_result/database.py` | S3 (6.3) |
| ST-TEN10-003-BE-11 | - | - | `backend/libs/telemetry/repositories/evaluation_point/contract.py` | S3 (6.3) |
| ST-TEN10-003-BE-12 | - | - | `backend/libs/telemetry/repositories/evaluation_point/database.py` | S3 (6.3) |
| ST-TEN10-003-BE-13 | - | - | `backend/libs/telemetry/models/evaluation_run_model.py` | S3 (6.3) |
| ST-TEN10-003-BE-14 | - | - | `backend/libs/telemetry/models/evaluation_result_model.py` | S3 (6.3) |
| ST-TEN10-003-BE-15 | - | - | `backend/libs/telemetry/models/evaluation_point_model.py` | S3 (6.3) |
| ST-TEN10-003-BE-16 | - | - | `backend/migrations/versions/0018_evaluation_runs.py` | S3 (6.3) |
| ST-TEN10-003-BE-17 | - | - | `backend/libs/telemetry/errors/run_not_found_exception.py` | S3 (6.3) |
| ST-TEN10-003-BE-18 | - | - | `backend/libs/telemetry/errors/evaluation_integrity_exception.py` | S3 (6.3) |
| ST-TEN10-003-BE-19 | TEN10-003.1, TEN10-003.2, TEN10-003.3, TEN10-003.4, TEN10-003.5, TEN10-003.6 | TC-TEN10-003-J01, TC-TEN10-003-J02, TC-TEN10-003-J03, TC-TEN10-003-J04, TC-TEN10-003-J05, TC-TEN10-003-J06 | `backend/libs/telemetry/services/test_evaluation_service.py` | S3 (6.3) |
| ST-TEN10-003-BE-20 | TEN10-003.1, TEN10-003.2, TEN10-003.3, TEN10-003.4, TEN10-003.5, TEN10-003.6, C-TEN10-02 | TC-TEN10-003-P01, TC-TEN10-003-P02, TC-TEN10-003-P03, TC-TEN10-003-P04, TC-TEN10-003-P05, TC-TEN10-003-P06, TC-TEN10-003-C02 | `backend/tests/api/telemetry/test_kpi_evaluations_api.py` | S3 (6.3) |
| ST-TEN10-003-BE-21 | TEN10-003.7, TEN10-003.8, TEN10-003.9, TEN10-003.10, TEN10-003.11, TEN10-003.12, TEN10-003.13 | TC-TEN10-003-S01, TC-TEN10-003-S02, TC-TEN10-003-S03, TC-TEN10-003-S04, TC-TEN10-003-S05, TC-TEN10-003-S06, TC-TEN10-003-S07 | `backend/tests/security/telemetry/test_kpi_evaluations_security.py` | S3 (6.3) |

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
| 1 | Appendix B point 8: where a benchmark run belongs and whether platform roles may read a tenant's figures | Point 8: Platform roles refused; a benchmark run is shown to no tenant; Viewer reads and exports. | Open |
| 2 | Appendix B point 3: sample sizes of Annex E | Point 3: The source line is worded as number of people and trials from the run, not 200 pictures. | Open |
| 3 | D-4: Annex C has no `kind` or `result_digest` on `evaluation_runs`; the A08 control needs the digest | {blue}Add both columns to Annex C.2 and migration 0007.{/blue} | Open |
| 4 | Register DR-12 over the LLD: the register adds a rule to ST-TEN10-003-BE-13 | {blue}`kind` and `result_digest` on `evaluation_runs` are decided by the register; open point D-4 is closed.{/blue} | Decided by register DR-12 |
| 5 | Register DR-11, DR-12 over the LLD: ST-TEN10-003-BE-16: LLD says `backend/migrations/versions/0007_evaluation.py`, the register gives `backend/migrations/versions/0018_evaluation_runs.py` | {blue}LLD says 0007_evaluation; the register number is 0018.{/blue} | Decided by register DR-11, DR-12 |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN10-003 (21 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
