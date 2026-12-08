# Sub-tasks US-TEN10-001 Parameter table with the status set on the server

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN10-001. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN10-001 Parameter table with the status set on the server (BE) |
| Epic | EPIC-TEN-10 (M007 Audit, Monitoring and Reporting and M012 Non-Functional Requirements (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md` slice(s) S1 (6.1); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 22 cards (ST-TEN10-001-BE-01 to ST-TEN10-001-BE-22) |
| Contracts | C-TEN10-01; uses none |
| Test cases | 21 (6 security) |
| Test-pack card | ST-TEN10-001-BE-22 |
| Register overrides on cards | 0 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN10-001.1 | AC-TEN-17-02 | {blue}Given live gate traffic, when the dashboard computes figures, then FAR, FRR, APCER and BPCER are never worked out from that traffic; they are read only from the latest evaluation run.{/blue} | TC-TEN10-001-J01, TC-TEN10-001-P01 | ST-TEN10-001-BE-10, ST-TEN10-001-BE-11, ST-TEN10-001-BE-17, ST-TEN10-001-BE-18, ST-TEN10-001-BE-19, ST-TEN10-001-BE-01, ST-TEN10-001-BE-02, ST-TEN10-001-BE-21 |
| TEN10-001.2 | AC-TEN-17-03 | {blue}Given a run, when the parameter table is returned, then each of FAR, FRR, APCER, BPCER, response time, p95, throughput and server errors carries its value, its target and a status of Met, Close to the limit or Not met.{/blue} | TC-TEN10-001-J02, TC-TEN10-001-P02 | ST-TEN10-001-BE-03, ST-TEN10-001-BE-09, ST-TEN10-001-BE-10, ST-TEN10-001-BE-11, ST-TEN10-001-BE-17, ST-TEN10-001-BE-18, ST-TEN10-001-BE-19, ST-TEN10-001-BE-01, ST-TEN10-001-BE-02, ST-TEN10-001-BE-21 |
| TEN10-001.3 | AC-TEN-17-04 | {blue}Given a value and a target, when the status is set, then it is Met when the value is inside the target, Close to the limit when it uses 80 percent or more of the allowed value, and Not met otherwise; the server sets it (clock-free pure function, tested on the edges).{/blue} | TC-TEN10-001-J03, TC-TEN10-001-P03 | ST-TEN10-001-BE-03, ST-TEN10-001-BE-07, ST-TEN10-001-BE-10, ST-TEN10-001-BE-11, ST-TEN10-001-BE-17, ST-TEN10-001-BE-18, ST-TEN10-001-BE-19, ST-TEN10-001-BE-01, ST-TEN10-001-BE-02, ST-TEN10-001-BE-21 |
| TEN10-001.4 | AC-TEN-17-05 | Given the table, when it is read, then every measure is named as FAR, FRR, APCER, BPCER, latency (response time in ms), p95 and throughput, with the target and how it is measured as in the FR-043 table. | TC-TEN10-001-J04, TC-TEN10-001-P04 | ST-TEN10-001-BE-09, ST-TEN10-001-BE-10, ST-TEN10-001-BE-11, ST-TEN10-001-BE-17, ST-TEN10-001-BE-18, ST-TEN10-001-BE-19, ST-TEN10-001-BE-01, ST-TEN10-001-BE-02, ST-TEN10-001-BE-21 |
| TEN10-001.5 | AC-TEN-17-06 | Given a run on ABC's pictures, when the recognition figures are returned, then FAR is compared with the target below 0.01 percent and FRR with the target below 1.5 percent, both at the chosen match threshold, and the status follows the rule. | TC-TEN10-001-J05, TC-TEN10-001-P05 | ST-TEN10-001-BE-09, ST-TEN10-001-BE-10, ST-TEN10-001-BE-11, ST-TEN10-001-BE-17, ST-TEN10-001-BE-18, ST-TEN10-001-BE-19, ST-TEN10-001-BE-01, ST-TEN10-001-BE-02, ST-TEN10-001-BE-21 |
| TEN10-001.6 | AC-TEN-17-07 | Given a run that includes spoof attempts, when the spoof-check figures are returned, then APCER on the burst check is compared with the target below 2 to 5 percent and BPCER with the target below 2 percent. | TC-TEN10-001-J06, TC-TEN10-001-P06 | ST-TEN10-001-BE-04, ST-TEN10-001-BE-08, ST-TEN10-001-BE-10, ST-TEN10-001-BE-11, ST-TEN10-001-BE-17, ST-TEN10-001-BE-18, ST-TEN10-001-BE-19, ST-TEN10-001-BE-01, ST-TEN10-001-BE-02, ST-TEN10-001-BE-21 |
| TEN10-001.7 | AC-TEN-17-11 | Given the targets have not been validated on ABC's pictures, when they are returned, then they are marked as targets, not as commitments; a run on ABC's pictures is the only thing that gives a status to the four accuracy parameters. | TC-TEN10-001-J07, TC-TEN10-001-P07 | ST-TEN10-001-BE-06, ST-TEN10-001-BE-09, ST-TEN10-001-BE-10, ST-TEN10-001-BE-11, ST-TEN10-001-BE-17, ST-TEN10-001-BE-18, ST-TEN10-001-BE-19, ST-TEN10-001-BE-01, ST-TEN10-001-BE-02, ST-TEN10-001-BE-21 |
| TEN10-001.8 | AC-SEC-TEN-17-01 | Given a signed-in user of tenant A, when they send another tenant's identifier, gate or run id to the parameters call, then nothing of tenant B is returned, the standard error is returned and the attempt is recorded; every figure is limited to the tenant of the credential. Uses `tenant_scope_service.py`. | TC-TEN10-001-S01 | ST-TEN10-001-BE-03, ST-TEN10-001-BE-22 |
| TEN10-001.9 | AC-SEC-TEN-17-04 | {blue}Given a Platform Super Admin or Platform Support user, when they call the parameters call through the tenant routes, then the server refuses them until a decision gives them a right.{/blue} | TC-TEN10-001-S02 | ST-TEN10-001-BE-03, ST-TEN10-001-BE-22 |
| TEN10-001.10 | AC-SEC-TEN-17-05 | {blue}Given a request to the parameters call, when the status of a parameter is returned, then it is the status computed by the server from the stored value and target; no request value can change a status or a target, and no status is returned for an accuracy parameter without a stored run.{/blue} | TC-TEN10-001-S03 | ST-TEN10-001-BE-10, ST-TEN10-001-BE-22 |
| TEN10-001.11 | AC-SEC-TEN-17-06 | Given a period with start after end or beyond the data kept, a gate that is not the tenant's, or a format other than JSON or CSV, when it is sent to the parameters call, then the server refuses it with the standard error naming the field. | TC-TEN10-001-S04 | ST-TEN10-001-BE-08, ST-TEN10-001-BE-22 |
| TEN10-001.12 | AC-SEC-TEN-17-07 | Given hostile strings in the period or gate parameters of the parameters call, when they are sent, then they are plain text and no query is altered. | TC-TEN10-001-S05 | ST-TEN10-001-BE-01, ST-TEN10-001-BE-02, ST-TEN10-001-BE-22 |
| TEN10-001.13 | AC-SEC-TEN-17-15 | Given any failure of the parameters call, when the server answers, then the body is the standard failure body without stack, query or path. | TC-TEN10-001-S06 | ST-TEN10-001-BE-01, ST-TEN10-001-BE-22 |

Contract tests:

| Contract | Test case | Made to pass by |
|---|---|---|
| C-TEN10-01 | TC-TEN10-001-C01 | ST-TEN10-001-BE-01, ST-TEN10-001-BE-02, ST-TEN10-001-BE-04, ST-TEN10-001-BE-05, ST-TEN10-001-BE-06, ST-TEN10-001-BE-21 |

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (no `ST-TEN10-000-..` ids). The prerequisites below are reached through platform classes and ports with stand-ins (LLD section 8).

| Prerequisite | Source | Stand-in until it exists |
|---|---|---|
| Reuse SessionAuthenticationService (EPIC-SEC-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Reuse RolePermissionPolicy (EPIC-SEC-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Reuse TenantScopeService (EPIC-SEC-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Reuse RateLimitService (EPIC-SEC-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Port `LoadRunPort` (`latest_load_results(tenant_id)`) | EPIC-API-09 (load-test run stored as an evaluation run with throughput and error figures) | `FakeLoadRun` (trigger: ABC accepts the load and accuracy test plan (Annex E, Q-006)) |
| Port `CheckRollupRepository.speed_rows` (`speed_rows(tenant_id, period, gate)`) | EPIC-TEN-01 roll-up | `FakeCheckRollupRepository` (trigger: TEN-01 roll-up built) |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN10-001-BE-17 | TC-TEN10-001-J01, TC-TEN10-001-J02, TC-TEN10-001-J03, TC-TEN10-001-J04, TC-TEN10-001-J05, TC-TEN10-001-J06, TC-TEN10-001-J07 | the test file `backend/libs/telemetry/services/test_parameter_status_service.py` itself (red) |
| 2 | ST-TEN10-001-BE-18 | TC-TEN10-001-J01, TC-TEN10-001-J02, TC-TEN10-001-J03, TC-TEN10-001-J04, TC-TEN10-001-J05, TC-TEN10-001-J06, TC-TEN10-001-J07 | the test file `backend/libs/telemetry/services/test_parameters_service.py` itself (red) |
| 3 | ST-TEN10-001-BE-19 | TC-TEN10-001-J01, TC-TEN10-001-J02, TC-TEN10-001-J03, TC-TEN10-001-J04, TC-TEN10-001-J05, TC-TEN10-001-J06, TC-TEN10-001-J07 | the test file `backend/libs/telemetry/policies/test_telemetry_query_policy.py` itself (red) |
| 4 | ST-TEN10-001-BE-21 | TC-TEN10-001-P01, TC-TEN10-001-P02, TC-TEN10-001-P03, TC-TEN10-001-P04, TC-TEN10-001-P05, TC-TEN10-001-P06, TC-TEN10-001-P07, TC-TEN10-001-C01 | the test file `backend/tests/api/telemetry/test_kpi_parameters_api.py` itself (red) |
| 5 | ST-TEN10-001-BE-22 | TC-TEN10-001-S01, TC-TEN10-001-S02, TC-TEN10-001-S03, TC-TEN10-001-S04, TC-TEN10-001-S05, TC-TEN10-001-S06 | the test file `backend/tests/security/telemetry/test_kpi_parameters_security.py` itself (red) |
| 6 | ST-TEN10-001-BE-13 | smoke case | `backend/config/telemetry.py`: TelemetrySettings: close_ratio (0.8), evaluation_max_age_days (90), ... |
| 7 | ST-TEN10-001-BE-12 | smoke case | `backend/libs/telemetry/errors/invalid_query_exception.py`: InvalidQueryException (field name; INVALID_REQUEST) |
| 8 | ST-TEN10-001-BE-14 | smoke case | `backend/libs/telemetry/ports/load_run_port.py`: LoadRunPort: latest_load_results(tenant_id) (TBD-Future EPIC-API-09) |
| 9 | ST-TEN10-001-BE-20 | smoke case | `backend/libs/telemetry/ports/telemetry_fakes.py`: FakeLoadRun, FixedThreshold, SyntheticLabelledDataset, ... |
| 10 | ST-TEN10-001-BE-08 | TC-TEN10-001-J06, TC-TEN10-001-S04 | `backend/libs/telemetry/policies/telemetry_query_policy.py`: TelemetryQueryPolicy: check_period, check_metric, check_gate, ... |
| 11 | ST-TEN10-001-BE-09 | TC-TEN10-001-J02, TC-TEN10-001-J04, TC-TEN10-001-J05, TC-TEN10-001-J07 | `backend/libs/telemetry/policies/parameter_target_policy.py`: ParameterTargetPolicy: target_for(metric, server_class) (FR-043 table) |
| 12 | ST-TEN10-001-BE-04 | TC-TEN10-001-J06, TC-TEN10-001-C01 | `backend/apps/admin_api/schemas/telemetry/parameters_query_schema.py`: ParametersQuerySchema: check_period, check_gate, check_format |
| 13 | ST-TEN10-001-BE-05 | TC-TEN10-001-C01 | `backend/apps/admin_api/schemas/telemetry/parameters_reply_schema.py`: ParametersReplySchema, ParameterItemSchema, SourceLineSchema |
| 14 | ST-TEN10-001-BE-03 | TC-TEN10-001-J02, TC-TEN10-001-J03, TC-TEN10-001-S01, TC-TEN10-001-S02 | `backend/apps/admin_api/dependencies/tenant_kpi_scope_dependency.py`: tenant_kpi_scope_dependency: require_kpi_reader |
| 15 | ST-TEN10-001-BE-06 | TC-TEN10-001-J07, TC-TEN10-001-C01 | `backend/apps/admin_api/presenters/kpi_presenter.py`: KpiPresenter: present_parameters, present_evaluations, present_series ... |
| 16 | ST-TEN10-001-BE-07 | TC-TEN10-001-J03 | `backend/libs/telemetry/services/kpi_view_service.py`: KpiViewService: allowed_fields(panel), strip(panel, data) (counts, ... |
| 17 | ST-TEN10-001-BE-10 | TC-TEN10-001-J01, TC-TEN10-001-P01, TC-TEN10-001-J02, TC-TEN10-001-P02, TC-TEN10-001-J03, TC-TEN10-001-P03, TC-TEN10-001-J04, TC-TEN10-001-P04, TC-TEN10-001-J05, TC-TEN10-001-P05, TC-TEN10-001-J06, TC-TEN10-001-P06, TC-TEN10-001-J07, TC-TEN10-001-P07, TC-TEN10-001-S03 | `backend/libs/telemetry/services/parameter_status_service.py`: ParameterStatusService: status_of(value, target) pure function |
| 18 | ST-TEN10-001-BE-11 | TC-TEN10-001-J01, TC-TEN10-001-P01, TC-TEN10-001-J02, TC-TEN10-001-P02, TC-TEN10-001-J03, TC-TEN10-001-P03, TC-TEN10-001-J04, TC-TEN10-001-P04, TC-TEN10-001-J05, TC-TEN10-001-P05, TC-TEN10-001-J06, TC-TEN10-001-P06, TC-TEN10-001-J07, TC-TEN10-001-P07 | `backend/libs/telemetry/services/parameters_service.py`: ParametersService: get_parameters, _accuracy_rows, _speed_rows, ... |
| 19 | ST-TEN10-001-BE-01 | TC-TEN10-001-P01, TC-TEN10-001-P02, TC-TEN10-001-P03, TC-TEN10-001-P04, TC-TEN10-001-P05, TC-TEN10-001-P06, TC-TEN10-001-P07, TC-TEN10-001-S05, TC-TEN10-001-S06, TC-TEN10-001-C01 | `backend/apps/admin_api/routers/monitoring/kpi_parameters_router.py`: kpi_parameters_router: get_parameters (GET /admin/v1/kpis/parameters) |
| 20 | ST-TEN10-001-BE-02 | TC-TEN10-001-P01, TC-TEN10-001-P02, TC-TEN10-001-P03, TC-TEN10-001-P04, TC-TEN10-001-P05, TC-TEN10-001-P06, TC-TEN10-001-P07, TC-TEN10-001-S05, TC-TEN10-001-C01 | `backend/apps/admin_api/routers/monitoring/kpi_write_refusal_router.py`: kpi_write_refusal_router: refuse_write (POST, PUT, PATCH, DELETE on ... |
| 21 | ST-TEN10-001-BE-16 | smoke case | `backend/apps/admin_api/main.py`: create_app: include the four kpi_* routers (before TEN-01's literal ... |
| 22 | ST-TEN10-001-BE-15 | smoke case | `backend/libs/telemetry/__init__.py`: export services, policies and ports (public door, B17) |

## 5. The sub-tasks

### ST-TEN10-001-BE-01 kpi_parameters_router: get_parameters

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/monitoring/kpi_parameters_router.py` (New; Beside the existing `dashboard_router.py` and `logs_router.py` (kept)) |
| Classes and methods | `kpi_parameters_router`: `get_parameters` (GET `/admin/v1/kpis/parameters`). Contract: C-TEN10-01 |
| What to do | 1. Create `backend/apps/admin_api/routers/monitoring/kpi_parameters_router.py`.<br>2. Add the route function(s) `kpi_parameters_router`, `get_parameters` to `backend/apps/admin_api/routers/monitoring/kpi_parameters_router.py`. Keep them thin: run the guard, take the schema, make one service call, return the presenter result. No business rule inside.<br>3. LLD S1, kpi_parameters_router.get_parameters, step 1: Guards: session, role (Administrator or Viewer of a tenant), tenant from the session; platform users refused and audited; rate limit.<br>4. LLD S1, kpi_parameters_router.get_parameters, step 2: Check period, gate (must belong to the tenant) and format (JSON or CSV); anything else is refused naming the field.<br>5. LLD S1, kpi_parameters_router.get_parameters, step 3: One service call.<br>6. LLD S1, kpi_parameters_router.get_parameters, step 4: Present: counts, rates and times only; the standard shape.<br>7. LLD S1, kpi_parameters_router.get_parameters, step 5: POST, PUT, PATCH and DELETE on any `/kpis` path run the guard and answer FORBIDDEN or 405; no route stores or changes a run or a target.<br>8. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-001-BE-03 (`require_kpi_reader`); Reuse SessionAuthenticationService (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse TenantScopeService (EPIC-SEC-01); Reuse RateLimitService (EPIC-SEC-01); ST-TEN10-001-BE-04 (`ParametersQuerySchema.check_period`); ST-TEN10-001-BE-08 (`TelemetryQueryPolicy.check_gate`); ST-TEN10-001-BE-11 (`ParametersService.get_parameters`); ST-TEN10-001-BE-06 (`KpiPresenter.present_parameters`); ST-TEN10-001-BE-07 (`KpiViewService.strip`); ST-TEN10-001-BE-02 (`kpi_write_refusal_router.refuse_write`); ST-TEN10-001-BE-22 (tests written first) |
| Test first | From the test pack ST-TEN10-001-BE-22: TC-TEN10-001-P01, TC-TEN10-001-P02, TC-TEN10-001-P03, TC-TEN10-001-P04, TC-TEN10-001-P05, TC-TEN10-001-P06, TC-TEN10-001-P07, TC-TEN10-001-S05, TC-TEN10-001-S06, TC-TEN10-001-C01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), table `Steps: `kpi_parameters_router.get_parameters` (C-TEN10-01)` |
| OWASP | A05 · AC-SEC-TEN-17-15 · Any failure answers with the standard failure body, no stack, query or path |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN10-001-S06` of AC-SEC-TEN-17-15 pass, and `@owasp A05 AC-SEC-TEN-17-15` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-001-BE-02 kpi_write_refusal_router: refuse_write

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/monitoring/kpi_write_refusal_router.py` (New) |
| Classes and methods | `kpi_write_refusal_router`: `refuse_write` (POST, PUT, PATCH, DELETE on `/kpis/*` answer the guard, then 405) [security]. Contract: C-TEN10-01 |
| What to do | 1. Create `backend/apps/admin_api/routers/monitoring/kpi_write_refusal_router.py`.<br>2. Add the route function(s) `kpi_write_refusal_router`, `refuse_write` to `backend/apps/admin_api/routers/monitoring/kpi_write_refusal_router.py`. Keep them thin: run the guard, take the schema, make one service call, return the presenter result. No business rule inside.<br>3. LLD S1, kpi_parameters_router.get_parameters, step 5: POST, PUT, PATCH and DELETE on any `/kpis` path run the guard and answer FORBIDDEN or 405; no route stores or changes a run or a target.<br>4. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-001-BE-22 (tests written first) |
| Test first | From the test pack ST-TEN10-001-BE-22: TC-TEN10-001-P01, TC-TEN10-001-P02, TC-TEN10-001-P03, TC-TEN10-001-P04, TC-TEN10-001-P05, TC-TEN10-001-P06, TC-TEN10-001-P07, TC-TEN10-001-S05, TC-TEN10-001-C01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), table `Steps: `kpi_parameters_router.get_parameters` (C-TEN10-01)` |
| OWASP | A01 · AC-SEC-TEN-17-03 · A Viewer can read and export but no call stores, starts or changes a run or a target (none exists; write methods are refused) |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN10-008-S02` of AC-SEC-TEN-17-03 (in US-TEN10-008) pass, and `@owasp A01 AC-SEC-TEN-17-03` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-001-BE-03 tenant_kpi_scope_dependency: require_kpi_reader

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/dependencies/tenant_kpi_scope_dependency.py` (New; Shared with EPIC-TEN-01 (same guard for every `/kpis` route); the first LLD to be built creates it) |
| Classes and methods | `tenant_kpi_scope_dependency`: `require_kpi_reader` [security]. Contract: C-TEN10-01 |
| What to do | 1. Create `backend/apps/admin_api/dependencies/tenant_kpi_scope_dependency.py`.<br>2. Add the guard function(s) `tenant_kpi_scope_dependency`, `require_kpi_reader`. Read the principal from the session through the platform classes (never from the request), refuse the wrong role or tenant with the standard error, and record the refusal.<br>3. LLD S1, kpi_parameters_router.get_parameters, step 1: Guards: session, role (Administrator or Viewer of a tenant), tenant from the session; platform users refused and audited; rate limit.<br>4. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | Reuse SessionAuthenticationService (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse TenantScopeService (EPIC-SEC-01); Reuse RateLimitService (EPIC-SEC-01); ST-TEN10-001-BE-22 (tests written first) |
| Test first | From the test pack ST-TEN10-001-BE-22: TC-TEN10-001-J02, TC-TEN10-001-J03, TC-TEN10-001-S01, TC-TEN10-001-S02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), table `Steps: `kpi_parameters_router.get_parameters` (C-TEN10-01)` |
| OWASP | A01 · AC-SEC-TEN-17-01 · A user of tenant A cannot read tenant B: the tenant comes from the session; another tenant's gate is refused; A01 · AC-SEC-TEN-17-04 · Platform Super Admin and Platform Support are refused on the tenant routes until a decision gives them a right |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN10-001-S01` of AC-SEC-TEN-17-01, `TC-TEN10-001-S02` of AC-SEC-TEN-17-04 pass, and `@owasp A01 AC-SEC-TEN-17-01, AC-SEC-TEN-17-04` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401 no session, 403 wrong role or platform user or other tenant, 429 limit, 5xx standard body; one test per branch, ids TC-TEN10-001-S01, TC-TEN10-001-S02, TC-TEN10-001-S03, TC-TEN10-001-S04, TC-TEN10-001-S05, TC-TEN10-001-S06. |

### ST-TEN10-001-BE-04 ParametersQuerySchema: check_period, check_gate, check_format

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/telemetry/parameters_query_schema.py` (New) |
| Classes and methods | `ParametersQuerySchema`: `check_period`, `check_gate`, `check_format` [security]. Contract: C-TEN10-01 |
| What to do | 1. Create `backend/apps/admin_api/schemas/telemetry/parameters_query_schema.py`.<br>2. Add the schema `ParametersQuerySchema`, `check_period`, `check_gate`, `check_format`. Check every field on the server and name the field in the refusal; hostile text is refused, never passed on.<br>3. LLD S1, kpi_parameters_router.get_parameters, step 2: Check period, gate (must belong to the tenant) and format (JSON or CSV); anything else is refused naming the field.<br>4. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-001-BE-08 (`TelemetryQueryPolicy.check_gate`); ST-TEN10-001-BE-22 (tests written first) |
| Test first | From the test pack ST-TEN10-001-BE-22: TC-TEN10-001-J06, TC-TEN10-001-C01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), table `Steps: `kpi_parameters_router.get_parameters` (C-TEN10-01)` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-001-BE-05 ParametersReplySchema, ParameterItemSchema, SourceLineSchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/telemetry/parameters_reply_schema.py` (New) |
| Classes and methods | `ParametersReplySchema`, `ParameterItemSchema`, `SourceLineSchema`. Contract: C-TEN10-01 |
| What to do | 1. Create `backend/apps/admin_api/schemas/telemetry/parameters_reply_schema.py`.<br>2. Add the schema `ParametersReplySchema`, `ParameterItemSchema`, `SourceLineSchema`. Check every field on the server and name the field in the refusal; hostile text is refused, never passed on.<br>3. The LLD gives no separate steps for this file: build what the file row says (`ParametersReplySchema`, `ParameterItemSchema`, `SourceLineSchema`).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-001-BE-22 (tests written first) |
| Test first | From the test pack ST-TEN10-001-BE-22: TC-TEN10-001-C01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), file table row ST-TEN10-001-BE-05 |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-001-BE-06 KpiPresenter: present_parameters, present_evaluations, present_series

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/presenters/kpi_presenter.py` (New) |
| Classes and methods | `KpiPresenter`: `present_parameters`, `present_evaluations`, `present_series` (standard shape) [security]. Contract: C-TEN10-01 |
| What to do | 1. Create `backend/apps/admin_api/presenters/kpi_presenter.py`.<br>2. Add the presenter `KpiPresenter`, `present_parameters`, `present_evaluations`, `present_series`. It shapes the reply from the service result and holds no secret, hash, link or token.<br>3. LLD S1, kpi_parameters_router.get_parameters, step 4: Present: counts, rates and times only; the standard shape.<br>4. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-001-BE-22 (tests written first) |
| Test first | From the test pack ST-TEN10-001-BE-22: TC-TEN10-001-J07, TC-TEN10-001-C01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), table `Steps: `kpi_parameters_router.get_parameters` (C-TEN10-01)` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-001-BE-07 KpiViewService: allowed_fields, strip

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/services/kpi_view_service.py` (New) |
| Classes and methods | `KpiViewService`: `allowed_fields(panel)`, `strip(panel, data)` (counts, rates, times only) [security]. Contract: C-TEN10-01 |
| What to do | 1. Create `backend/libs/telemetry/services/kpi_view_service.py`.<br>2. Add the service `KpiViewService`, `allowed_fields`, `strip`. Follow the numbered steps below; no class passes 250 lines and no method 30.<br>3. LLD S1, kpi_parameters_router.get_parameters, step 4: Present: counts, rates and times only; the standard shape.<br>4. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-001-BE-06 (`KpiPresenter.present_parameters`); ST-TEN10-005-BE-05 (`KpiViewService.strip`); ST-TEN10-001-BE-22 (tests written first) |
| Test first | From the test pack ST-TEN10-001-BE-22: TC-TEN10-001-J03. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), table `Steps: `kpi_parameters_router.get_parameters` (C-TEN10-01)` |
| OWASP | A02 · AC-SEC-TEN-17-10 · Replies and files hold counts, rates and times only: no photo, template, employee id or test picture id |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN10-002-S05` of AC-SEC-TEN-17-10 (in US-TEN10-002) pass, and `@owasp A02 AC-SEC-TEN-17-10` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-001-BE-08 TelemetryQueryPolicy: check_period, check_metric, check_gate, ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/policies/telemetry_query_policy.py` (New; One set of rules for both apps (B3: apps do not import each other)) |
| Classes and methods | `TelemetryQueryPolicy`: `check_period`, `check_metric`, `check_gate`, `check_step`, `check_format`, `check_run_id` [security]. Contract: C-TEN10-01 |
| What to do | 1. Create `backend/libs/telemetry/policies/telemetry_query_policy.py`.<br>2. Add the pure rule class `TelemetryQueryPolicy`, `check_period`, `check_metric`, `check_gate`, `check_step`, `check_format`, `check_run_id`. No database, no clock call except the shared day helper, no side effect.<br>3. LLD S1, kpi_parameters_router.get_parameters, step 2: Check period, gate (must belong to the tenant) and format (JSON or CSV); anything else is refused naming the field.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-001-BE-22 (tests written first) |
| Test first | From the test pack ST-TEN10-001-BE-22: TC-TEN10-001-J06, TC-TEN10-001-S04. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), table `Steps: `kpi_parameters_router.get_parameters` (C-TEN10-01)` |
| OWASP | A03 · AC-SEC-TEN-17-06 · Period, gate, panel, metric, step, run id and format are checked on the server; the error names the field |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN10-001-S04` of AC-SEC-TEN-17-06 pass, and `@owasp A03 AC-SEC-TEN-17-06` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-001-BE-09 ParameterTargetPolicy: target_for

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/policies/parameter_target_policy.py` (New) |
| Classes and methods | `ParameterTargetPolicy`: `target_for(metric, server_class)` (FR-043 table). Contract: C-TEN10-01 |
| What to do | 1. Create `backend/libs/telemetry/policies/parameter_target_policy.py`.<br>2. Add the pure rule class `ParameterTargetPolicy`, `target_for`. No database, no clock call except the shared day helper, no side effect.<br>3. LLD S1, ParametersService.get_parameters, step 4: Targets from the FR-043 table, with the server class in use for throughput.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-001-BE-22 (tests written first) |
| Test first | From the test pack ST-TEN10-001-BE-22: TC-TEN10-001-J02, TC-TEN10-001-J04, TC-TEN10-001-J05, TC-TEN10-001-J07. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), table `Steps: `ParametersService.get_parameters` and `ParameterStatusService.status_of`` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-001-BE-10 ParameterStatusService: status_of pure function

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/telemetry/services/parameter_status_service.py` (New) |
| Classes and methods | `ParameterStatusService`: `status_of(value, target)` pure function [security]. Contract: C-TEN10-01 |
| What to do | 1. Create `backend/libs/telemetry/services/parameter_status_service.py`.<br>2. Add the service `ParameterStatusService`, `status_of`. Follow the numbered steps below; no class passes 250 lines and no method 30.<br>3. LLD S1, ParametersService.get_parameters, step 1: Load the latest evaluation run of the tenant and its results (none: accuracy rows are `not_available`, no status).<br>4. LLD S1, ParametersService.get_parameters, step 2: Read the live average, p95, busiest-minute throughput and server-error share from the roll-ups for the period and gate.<br>5. LLD S1, ParametersService.get_parameters, step 3: Read the load-test run for throughput and errors when one exists (TBD-Future EPIC-API-09); none: shown as live only.<br>6. LLD S1, ParametersService.get_parameters, step 4: Targets from the FR-043 table, with the server class in use for throughput.<br>7. LLD S1, ParametersService.get_parameters, step 5: Status by the pure rule: Met inside the target; Close to the limit at 80 percent or more of the allowed value; Not met outside; two-sided targets use the lower end for Met and the upper end as the limit ({blue}Suggested, Appendix B point 6{/blue}). Request values never enter it.<br>8. LLD S1, ParametersService.get_parameters, step 6: Build the source line (run date, number of people and trials, speed is live) and the flags `older_than_90_days`, `targets_validated`.<br>9. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>10. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-003-BE-04 (`EvaluationService.latest_run`); ST-TEN10-002-BE-01 (`SpeedMetricsService.live_figures`); ST-TEN10-001-BE-14 (`LoadRunPort.latest_load_results`); ST-TEN10-001-BE-09 (`ParameterTargetPolicy.target_for`); ST-TEN10-001-BE-11 (`ParametersService._source_line`); ST-TEN10-003-BE-04 (`EvaluationService.older_than_90_days`); ST-TEN10-001-BE-22 (tests written first) |
| Test first | From the test pack ST-TEN10-001-BE-22: TC-TEN10-001-J01, TC-TEN10-001-P01, TC-TEN10-001-J02, TC-TEN10-001-P02, TC-TEN10-001-J03, TC-TEN10-001-P03, TC-TEN10-001-J04, TC-TEN10-001-P04, TC-TEN10-001-J05, TC-TEN10-001-P05, TC-TEN10-001-J06, TC-TEN10-001-P06, TC-TEN10-001-J07, TC-TEN10-001-P07, TC-TEN10-001-S03. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), table `Steps: `ParametersService.get_parameters` and `ParameterStatusService.status_of`` |
| OWASP | A04 · AC-SEC-TEN-17-05 · The status of a parameter is computed on the server from the stored value and target; no request value changes it |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN10-001-S03` of AC-SEC-TEN-17-05 pass, and `@owasp A04 AC-SEC-TEN-17-05` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: uses the shared day helper `IstDayService`; a test with the clock at 23:00 local time (day 7 / day 90 edge); tests ST-TEN10-001-BE-22. |

### ST-TEN10-001-BE-11 ParametersService: get_parameters, _accuracy_rows, _speed_rows, ...

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/telemetry/services/parameters_service.py` (New) |
| Classes and methods | `ParametersService`: `get_parameters`, `_accuracy_rows`, `_speed_rows`, `_source_line`. Contract: C-TEN10-01 |
| What to do | 1. Create `backend/libs/telemetry/services/parameters_service.py`.<br>2. Add the service `ParametersService`, `get_parameters`, `_accuracy_rows`, `_speed_rows`, `_source_line`. Follow the numbered steps below; no class passes 250 lines and no method 30.<br>3. LLD S1, kpi_parameters_router.get_parameters, step 3: One service call.<br>4. LLD S1, ParametersService.get_parameters, step 1: Load the latest evaluation run of the tenant and its results (none: accuracy rows are `not_available`, no status).<br>5. LLD S1, ParametersService.get_parameters, step 2: Read the live average, p95, busiest-minute throughput and server-error share from the roll-ups for the period and gate.<br>6. LLD S1, ParametersService.get_parameters, step 3: Read the load-test run for throughput and errors when one exists (TBD-Future EPIC-API-09); none: shown as live only.<br>7. LLD S1, ParametersService.get_parameters, step 4: Targets from the FR-043 table, with the server class in use for throughput.<br>8. LLD S1, ParametersService.get_parameters, step 5: Status by the pure rule: Met inside the target; Close to the limit at 80 percent or more of the allowed value; Not met outside; two-sided targets use the lower end for Met and the upper end as the limit ({blue}Suggested, Appendix B point 6{/blue}). Request values never enter it.<br>9. LLD S1, ParametersService.get_parameters, step 6: Build the source line (run date, number of people and trials, speed is live) and the flags `older_than_90_days`, `targets_validated`.<br>10. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-003-BE-04 (`EvaluationService.latest_run`); ST-TEN10-002-BE-01 (`SpeedMetricsService.live_figures`); ST-TEN10-001-BE-14 (`LoadRunPort.latest_load_results`); ST-TEN10-001-BE-09 (`ParameterTargetPolicy.target_for`); ST-TEN10-001-BE-10 (`ParameterStatusService.status_of`); ST-TEN10-003-BE-04 (`EvaluationService.older_than_90_days`); ST-TEN10-001-BE-22 (tests written first) |
| Test first | From the test pack ST-TEN10-001-BE-22: TC-TEN10-001-J01, TC-TEN10-001-P01, TC-TEN10-001-J02, TC-TEN10-001-P02, TC-TEN10-001-J03, TC-TEN10-001-P03, TC-TEN10-001-J04, TC-TEN10-001-P04, TC-TEN10-001-J05, TC-TEN10-001-P05, TC-TEN10-001-J06, TC-TEN10-001-P06, TC-TEN10-001-J07, TC-TEN10-001-P07. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), table `Steps: `kpi_parameters_router.get_parameters` (C-TEN10-01)` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: uses the shared day helper `IstDayService`; a test with the clock at 23:00 local time (day 7 / day 90 edge); tests ST-TEN10-001-BE-22. |

### ST-TEN10-001-BE-12 InvalidQueryException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/errors/invalid_query_exception.py` (New) |
| Classes and methods | `InvalidQueryException` (field name; INVALID_REQUEST). Contract: C-TEN10-01 |
| What to do | 1. Create `backend/libs/telemetry/errors/invalid_query_exception.py`.<br>2. Add the exception `InvalidQueryException`: a fixed code and a plain message, no internal or provider detail.<br>3. The LLD gives no separate steps for this file: build what the file row says (`InvalidQueryException` (field name; INVALID_REQUEST)).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-001-BE-22 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-001-BE-22; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), file table row ST-TEN10-001-BE-12 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-001-BE-13 TelemetrySettings: close_ratio , evaluation_max_age_days , ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/config/telemetry.py` (New; `config/` has only .gitkeep) |
| Classes and methods | `TelemetrySettings`: `close_ratio` (0.8), `evaluation_max_age_days` (90), `series_max_points` (1,000), `export_per_minute`, `export_max_rows`, `server_class`. Contract: C-TEN10-01 |
| What to do | 1. Create `backend/config/telemetry.py`.<br>2. Add the settings `TelemetrySettings`, `close_ratio`, `evaluation_max_age_days`, `series_max_points`, `export_per_minute`, `export_max_rows`, `server_class` with the stated defaults, read from the environment; no secret in code.<br>3. The LLD gives no separate steps for this file: build what the file row says (`TelemetrySettings`: `close_ratio` (0.8), `evaluation_max_age_days` (90), `series_max_points` (1,000), `export_per_minute`, `export_max_rows`, `server_class`).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-001-BE-22 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-001-BE-22; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), file table row ST-TEN10-001-BE-13 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-001-BE-14 LoadRunPort: latest_load_results

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/ports/load_run_port.py` (New) |
| Classes and methods | `LoadRunPort`: `latest_load_results(tenant_id)` (TBD-Future EPIC-API-09). Contract: C-TEN10-01 |
| What to do | 1. Create `backend/libs/telemetry/ports/load_run_port.py`.<br>2. Add the port `LoadRunPort`, `latest_load_results` (Protocol) so the real service can be swapped in later without touching the callers.<br>3. LLD S1, ParametersService.get_parameters, step 3: Read the load-test run for throughput and errors when one exists (TBD-Future EPIC-API-09); none: shown as live only.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | port `LoadRunPort` (stand-in in LLD 8.2); ST-TEN10-001-BE-22 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-001-BE-22; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), table `Steps: `ParametersService.get_parameters` and `ParameterStatusService.status_of`` |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-001-BE-15 export services, policies and ports

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/__init__.py` (Extend (exists, skeleton)) |
| Classes and methods | export services, policies and ports (public door, B17). Contract: C-TEN10-01 |
| What to do | 1. Extend `backend/libs/telemetry/__init__.py`.<br>2. Extend the public door: add the exports the LLD names (B17) and nothing else.<br>3. The LLD gives no separate steps for this file: build what the file row says (export services, policies and ports (public door, B17)).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-001-BE-22 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-001-BE-22; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), file table row ST-TEN10-001-BE-15 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-001-BE-16 create_app: include the four kpi_* routers

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/main.py` (Extend (exists, skeleton). `create_app` raises NotImplementedError today) |
| Classes and methods | `create_app`: include the four `kpi_*` routers (before TEN-01's literal routes where paths overlap). Contract: C-TEN10-01 |
| What to do | 1. Extend `backend/apps/admin_api/main.py`.<br>2. Extend `create_app`: add the include or register lines the LLD names. Order matters where paths overlap.<br>3. The LLD gives no separate steps for this file: build what the file row says (`create_app`: include the four `kpi_*` routers (before TEN-01's literal routes where paths overlap)).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-001-BE-22 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-001-BE-22; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), file table row ST-TEN10-001-BE-16 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-001-BE-17 test_parameter_status_service.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/services/test_parameter_status_service.py` (New) |
| Classes and methods | `TestParameterStatusService` (J: inside, exactly on target, exactly 80 percent, outside, two-sided, no value). Contract: C-TEN10-01 |
| What to do | 1. Create `backend/libs/telemetry/services/test_parameter_status_service.py` (New) before any code card is started.<br>2. Write these cases, red first: J: inside, exactly on target, exactly 80 percent, outside, two-sided, no value.<br>3. Name each case with its id: TC-TEN10-001-J01, TC-TEN10-001-J02, TC-TEN10-001-J03, TC-TEN10-001-J04, TC-TEN10-001-J05, TC-TEN10-001-J06, TC-TEN10-001-J07.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/unit-backend-jest/. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-001-J01, TC-TEN10-001-J02, TC-TEN10-001-J03, TC-TEN10-001-J04, TC-TEN10-001-J05, TC-TEN10-001-J06, TC-TEN10-001-J07. Pack card: ST-TEN10-001-BE-22. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), file table row ST-TEN10-001-BE-17 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-001-BE-18 test_parameters_service.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/services/test_parameters_service.py` (New) |
| Classes and methods | `TestParametersService` (J: no run, live figures only, targets not validated). Contract: C-TEN10-01 |
| What to do | 1. Create `backend/libs/telemetry/services/test_parameters_service.py` (New) before any code card is started.<br>2. Write these cases, red first: J: no run, live figures only, targets not validated.<br>3. Name each case with its id: TC-TEN10-001-J01, TC-TEN10-001-J02, TC-TEN10-001-J03, TC-TEN10-001-J04, TC-TEN10-001-J05, TC-TEN10-001-J06, TC-TEN10-001-J07.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/unit-backend-jest/. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-001-J01, TC-TEN10-001-J02, TC-TEN10-001-J03, TC-TEN10-001-J04, TC-TEN10-001-J05, TC-TEN10-001-J06, TC-TEN10-001-J07. Pack card: ST-TEN10-001-BE-22. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), file table row ST-TEN10-001-BE-18 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-001-BE-19 test_telemetry_query_policy.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/policies/test_telemetry_query_policy.py` (New) |
| Classes and methods | `TestTelemetryQueryPolicy` (J: period, metric, step, format, hostile text). Contract: C-TEN10-01 |
| What to do | 1. Create `backend/libs/telemetry/policies/test_telemetry_query_policy.py` (New) before any code card is started.<br>2. Write these cases, red first: J: period, metric, step, format, hostile text.<br>3. Name each case with its id: TC-TEN10-001-J01, TC-TEN10-001-J02, TC-TEN10-001-J03, TC-TEN10-001-J04, TC-TEN10-001-J05, TC-TEN10-001-J06, TC-TEN10-001-J07.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/unit-backend-jest/. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-001-J01, TC-TEN10-001-J02, TC-TEN10-001-J03, TC-TEN10-001-J04, TC-TEN10-001-J05, TC-TEN10-001-J06, TC-TEN10-001-J07. Pack card: ST-TEN10-001-BE-22. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), file table row ST-TEN10-001-BE-19 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-001-BE-20 FakeLoadRun, FixedThreshold, SyntheticLabelledDataset, ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/ports/telemetry_fakes.py` (New; Location to confirm with `check_structure.py` (Open point D-8)) |
| Classes and methods | `FakeLoadRun`, `FixedThreshold`, `SyntheticLabelledDataset`, `FakeTrialRunner`, `FakeCheckRollupRepository` (test stand-ins). Contract: C-TEN10-01 |
| What to do | 1. Create `backend/libs/telemetry/ports/telemetry_fakes.py`.<br>2. Add the test stand-ins `FakeLoadRun`, `FixedThreshold`, `SyntheticLabelledDataset`, `FakeTrialRunner`, `FakeCheckRollupRepository`. They are bound only in tests; the production profile refuses them.<br>3. The LLD gives no separate steps for this file: build what the file row says (`FakeLoadRun`, `FixedThreshold`, `SyntheticLabelledDataset`, `FakeTrialRunner`, `FakeCheckRollupRepository` (test stand-ins)).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-001-BE-22 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-001-BE-22; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), file table row ST-TEN10-001-BE-20 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-001-BE-21 test_kpi_parameters_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/telemetry/test_kpi_parameters_api.py` (New) |
| Classes and methods | `TestKpiParametersApi` (P: eight rows, no-run case, bad query). Contract: C-TEN10-01 |
| What to do | 1. Create `backend/tests/api/telemetry/test_kpi_parameters_api.py` (New) before any code card is started.<br>2. Write these cases, red first: P: eight rows, no-run case, bad query.<br>3. Name each case with its id: TC-TEN10-001-P01, TC-TEN10-001-P02, TC-TEN10-001-P03, TC-TEN10-001-P04, TC-TEN10-001-P05, TC-TEN10-001-P06, TC-TEN10-001-P07, TC-TEN10-001-C01.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/api-pytest/. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-001-P01, TC-TEN10-001-P02, TC-TEN10-001-P03, TC-TEN10-001-P04, TC-TEN10-001-P05, TC-TEN10-001-P06, TC-TEN10-001-P07, TC-TEN10-001-C01. Pack card: ST-TEN10-001-BE-22. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), file table row ST-TEN10-001-BE-21 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-001-BE-22 test_kpi_parameters_security.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/telemetry/test_kpi_parameters_security.py` (New) |
| Classes and methods | `TestKpiParametersSecurity` (S: tenant swap, platform user, server status, hostile text, failure body). Contract: C-TEN10-01 |
| What to do | 1. Create `backend/tests/security/telemetry/test_kpi_parameters_security.py` (New) before any code card is started.<br>2. Write these cases, red first: S: tenant swap, platform user, server status, hostile text, failure body.<br>3. Name each case with its id: TC-TEN10-001-S01, TC-TEN10-001-S02, TC-TEN10-001-S03, TC-TEN10-001-S04, TC-TEN10-001-S05, TC-TEN10-001-S06.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/security/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-001-S01, TC-TEN10-001-S02, TC-TEN10-001-S03, TC-TEN10-001-S04, TC-TEN10-001-S05, TC-TEN10-001-S06. Pack card: ST-TEN10-001-BE-22. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S1 (6.1), file table row ST-TEN10-001-BE-22 |
| OWASP | A01 · AC-SEC-TEN-17-01 · proves the control built in ST-TEN10-001-BE-03: A user of tenant A cannot read tenant B: the tenant comes from the session; another tenant's gate is refused; A01 · AC-SEC-TEN-17-04 · proves the control built in ST-TEN10-001-BE-03: Platform Super Admin and Platform Support are refused on the tenant routes until a decision gives them a right; A04 · AC-SEC-TEN-17-05 · proves the control built in ST-TEN10-001-BE-10: The status of a parameter is computed on the server from the stored value and target; no request value changes it; A03 · AC-SEC-TEN-17-06 · proves the control built in ST-TEN10-001-BE-08: Period, gate, panel, metric, step, run id and format are checked on the server; the error names the field; A03 · AC-SEC-TEN-17-07 · proves the control built in ST-TEN10-003-BE-08: Hostile text in the parameters is plain text; queries are parameterised; A05 · AC-SEC-TEN-17-15 · proves the control built in ST-TEN10-001-BE-01: Any failure answers with the standard failure body, no stack, query or path |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN10-001-J01, TC-TEN10-001-P01, TC-TEN10-001-J02, TC-TEN10-001-P02, TC-TEN10-001-J03, TC-TEN10-001-P03, TC-TEN10-001-J04, TC-TEN10-001-P04, TC-TEN10-001-J05, TC-TEN10-001-P05, TC-TEN10-001-J06, TC-TEN10-001-P06, TC-TEN10-001-J07, TC-TEN10-001-P07, TC-TEN10-001-S01, TC-TEN10-001-S02, TC-TEN10-001-S03, TC-TEN10-001-S04, TC-TEN10-001-S05, TC-TEN10-001-S06, TC-TEN10-001-C01); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN10-001-BE-01 | TEN10-001.1, TEN10-001.2, TEN10-001.3, TEN10-001.4, TEN10-001.5, TEN10-001.6, TEN10-001.7, TEN10-001.12, TEN10-001.13, C-TEN10-01 | TC-TEN10-001-P01, TC-TEN10-001-P02, TC-TEN10-001-P03, TC-TEN10-001-P04, TC-TEN10-001-P05, TC-TEN10-001-P06, TC-TEN10-001-P07, TC-TEN10-001-S05, TC-TEN10-001-S06, TC-TEN10-001-C01 | `backend/apps/admin_api/routers/monitoring/kpi_parameters_router.py` | S1 (6.1) |
| ST-TEN10-001-BE-02 | TEN10-001.1, TEN10-001.2, TEN10-001.3, TEN10-001.4, TEN10-001.5, TEN10-001.6, TEN10-001.7, TEN10-001.12, C-TEN10-01 | TC-TEN10-001-P01, TC-TEN10-001-P02, TC-TEN10-001-P03, TC-TEN10-001-P04, TC-TEN10-001-P05, TC-TEN10-001-P06, TC-TEN10-001-P07, TC-TEN10-001-S05, TC-TEN10-001-C01 | `backend/apps/admin_api/routers/monitoring/kpi_write_refusal_router.py` | S1 (6.1) |
| ST-TEN10-001-BE-03 | TEN10-001.2, TEN10-001.3, TEN10-001.8, TEN10-001.9 | TC-TEN10-001-J02, TC-TEN10-001-J03, TC-TEN10-001-S01, TC-TEN10-001-S02 | `backend/apps/admin_api/dependencies/tenant_kpi_scope_dependency.py` | S1 (6.1) |
| ST-TEN10-001-BE-04 | TEN10-001.6, C-TEN10-01 | TC-TEN10-001-J06, TC-TEN10-001-C01 | `backend/apps/admin_api/schemas/telemetry/parameters_query_schema.py` | S1 (6.1) |
| ST-TEN10-001-BE-05 | C-TEN10-01 | TC-TEN10-001-C01 | `backend/apps/admin_api/schemas/telemetry/parameters_reply_schema.py` | S1 (6.1) |
| ST-TEN10-001-BE-06 | TEN10-001.7, C-TEN10-01 | TC-TEN10-001-J07, TC-TEN10-001-C01 | `backend/apps/admin_api/presenters/kpi_presenter.py` | S1 (6.1) |
| ST-TEN10-001-BE-07 | TEN10-001.3 | TC-TEN10-001-J03 | `backend/libs/telemetry/services/kpi_view_service.py` | S1 (6.1) |
| ST-TEN10-001-BE-08 | TEN10-001.6, TEN10-001.11 | TC-TEN10-001-J06, TC-TEN10-001-S04 | `backend/libs/telemetry/policies/telemetry_query_policy.py` | S1 (6.1) |
| ST-TEN10-001-BE-09 | TEN10-001.2, TEN10-001.4, TEN10-001.5, TEN10-001.7 | TC-TEN10-001-J02, TC-TEN10-001-J04, TC-TEN10-001-J05, TC-TEN10-001-J07 | `backend/libs/telemetry/policies/parameter_target_policy.py` | S1 (6.1) |
| ST-TEN10-001-BE-10 | TEN10-001.1, TEN10-001.2, TEN10-001.3, TEN10-001.4, TEN10-001.5, TEN10-001.6, TEN10-001.7, TEN10-001.10 | TC-TEN10-001-J01, TC-TEN10-001-P01, TC-TEN10-001-J02, TC-TEN10-001-P02, TC-TEN10-001-J03, TC-TEN10-001-P03, TC-TEN10-001-J04, TC-TEN10-001-P04, TC-TEN10-001-J05, TC-TEN10-001-P05, TC-TEN10-001-J06, TC-TEN10-001-P06, TC-TEN10-001-J07, TC-TEN10-001-P07, TC-TEN10-001-S03 | `backend/libs/telemetry/services/parameter_status_service.py` | S1 (6.1) |
| ST-TEN10-001-BE-11 | TEN10-001.1, TEN10-001.2, TEN10-001.3, TEN10-001.4, TEN10-001.5, TEN10-001.6, TEN10-001.7 | TC-TEN10-001-J01, TC-TEN10-001-P01, TC-TEN10-001-J02, TC-TEN10-001-P02, TC-TEN10-001-J03, TC-TEN10-001-P03, TC-TEN10-001-J04, TC-TEN10-001-P04, TC-TEN10-001-J05, TC-TEN10-001-P05, TC-TEN10-001-J06, TC-TEN10-001-P06, TC-TEN10-001-J07, TC-TEN10-001-P07 | `backend/libs/telemetry/services/parameters_service.py` | S1 (6.1) |
| ST-TEN10-001-BE-12 | - | - | `backend/libs/telemetry/errors/invalid_query_exception.py` | S1 (6.1) |
| ST-TEN10-001-BE-13 | - | - | `backend/config/telemetry.py` | S1 (6.1) |
| ST-TEN10-001-BE-14 | - | - | `backend/libs/telemetry/ports/load_run_port.py` | S1 (6.1) |
| ST-TEN10-001-BE-15 | - | - | `backend/libs/telemetry/__init__.py` | S1 (6.1) |
| ST-TEN10-001-BE-16 | - | - | `backend/apps/admin_api/main.py` | S1 (6.1) |
| ST-TEN10-001-BE-17 | TEN10-001.1, TEN10-001.2, TEN10-001.3, TEN10-001.4, TEN10-001.5, TEN10-001.6, TEN10-001.7 | TC-TEN10-001-J01, TC-TEN10-001-J02, TC-TEN10-001-J03, TC-TEN10-001-J04, TC-TEN10-001-J05, TC-TEN10-001-J06, TC-TEN10-001-J07 | `backend/libs/telemetry/services/test_parameter_status_service.py` | S1 (6.1) |
| ST-TEN10-001-BE-18 | TEN10-001.1, TEN10-001.2, TEN10-001.3, TEN10-001.4, TEN10-001.5, TEN10-001.6, TEN10-001.7 | TC-TEN10-001-J01, TC-TEN10-001-J02, TC-TEN10-001-J03, TC-TEN10-001-J04, TC-TEN10-001-J05, TC-TEN10-001-J06, TC-TEN10-001-J07 | `backend/libs/telemetry/services/test_parameters_service.py` | S1 (6.1) |
| ST-TEN10-001-BE-19 | TEN10-001.1, TEN10-001.2, TEN10-001.3, TEN10-001.4, TEN10-001.5, TEN10-001.6, TEN10-001.7 | TC-TEN10-001-J01, TC-TEN10-001-J02, TC-TEN10-001-J03, TC-TEN10-001-J04, TC-TEN10-001-J05, TC-TEN10-001-J06, TC-TEN10-001-J07 | `backend/libs/telemetry/policies/test_telemetry_query_policy.py` | S1 (6.1) |
| ST-TEN10-001-BE-20 | - | - | `backend/libs/telemetry/ports/telemetry_fakes.py` | S1 (6.1) |
| ST-TEN10-001-BE-21 | TEN10-001.1, TEN10-001.2, TEN10-001.3, TEN10-001.4, TEN10-001.5, TEN10-001.6, TEN10-001.7, C-TEN10-01 | TC-TEN10-001-P01, TC-TEN10-001-P02, TC-TEN10-001-P03, TC-TEN10-001-P04, TC-TEN10-001-P05, TC-TEN10-001-P06, TC-TEN10-001-P07, TC-TEN10-001-C01 | `backend/tests/api/telemetry/test_kpi_parameters_api.py` | S1 (6.1) |
| ST-TEN10-001-BE-22 | TEN10-001.8, TEN10-001.9, TEN10-001.10, TEN10-001.11, TEN10-001.12, TEN10-001.13 | TC-TEN10-001-S01, TC-TEN10-001-S02, TC-TEN10-001-S03, TC-TEN10-001-S04, TC-TEN10-001-S05, TC-TEN10-001-S06 | `backend/tests/security/telemetry/test_kpi_parameters_security.py` | S1 (6.1) |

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
| 1 | Appendix B point 1: targets on the HF page differ from FR-043 (the server uses FR-043) | Point 1: The server prints the FR-043 targets; the HF numbers are illustrative; shown values would be Not met against them. | Open |
| 2 | Appendix B point 6: status side of two-sided targets and the 80 percent rule | Point 6: 80 percent rule built as Suggested; two-sided targets: lower end for Met, upper end as the limit; throughput target from the server class setting. | Open |
| 3 | TBD-Future EPIC-API-09: load-test run for throughput and server errors | Port `LoadRunPort`, stand-in `FakeLoadRun`: throughput and error figures show as live only until a load run is stored. | Open |
| 4 | D-8: Test fakes location (`libs/telemetry/ports/telemetry_fakes.py`) | {blue}Confirm with `check_structure.py`; move under `tests/` if needed.{/blue} | Open |
| 5 | Targets on the HF page differ from FR-043 (AB-1) | {blue}The server prints the FR-043 targets; the HF numbers are illustrative.{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN10-001 (22 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
