# Sub-tasks US-TEN01-001 Integrator developer reads the summary figures of the tenant

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN01-001** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN01-001 - Integrator developer reads the summary figures of the tenant (BE) |
| Epic | EPIC-TEN-01 Tenant dashboard (screen TEN-03) |
| Built from | LLD EPIC-TEN-01 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN01-01, C-TEN01-02, C-TEN01-03 |
| High-fidelity page | not a screen story |
| Sub-tasks | 10 (closing the tests: ST-TEN01-001-BE-10) |
| Test cases | 6 named in section 2 (4 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN01-001-<letter><nn>`. Letters for this BE story: J (unit, pytest) and P (API, pytest); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| AC-US-TEN01-001-01 | AC-TEN-03-02 | Given checks were made today, when the summary is read (GET /v1/telemetry/summary), then the reply carries the number of checks, matches, spoofs blocked, passers-by (roaming) filtered and the response-time percentiles, and the tile figures equal those values for the same period. | TC-TEN01-001-J01, TC-TEN01-001-P01 | ST-TEN01-001-BE-06, ST-TEN01-001-BE-07, ST-TEN01-001-BE-10 |
| AC-US-TEN01-001-02 | AC-SEC-TEN-03-01 | Given a signed-in user of tenant A, when they change a tenant identifier, gate or any ID in a summary call to one of tenant B, then no figure of tenant B is returned and the answer is the standard refusal; the tenant always comes from the sign-in, never from the request. | TC-TEN01-001-S01 | ST-TEN01-001-BE-06 |
| AC-US-TEN01-001-03 | AC-SEC-TEN-03-02 | Given a caller with no valid sign-in or an expired one, when they call the summary, then the server refuses with the standard error, returns no figure and writes a security-log entry. | TC-TEN01-001-S02 | ST-TEN01-001-BE-10 |
| AC-US-TEN01-001-04 | AC-SEC-TEN-03-04 | Given a period or gate value that is wrong in type or range, when it is sent, then the server refuses it with the standard error naming the field and returns no data. | TC-TEN01-001-S03 | ST-TEN01-001-BE-04 |
| AC-US-TEN01-001-05 | AC-SEC-TEN-03-06 | Given any dashboard reply, when it is read, then it holds only counts, shares and times; it never holds a face image, a face template or an employee name. | TC-TEN01-001-S04 | ST-TEN01-001-BE-07 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN01-001-BE-10) carries all of them.

## 3. What must exist first

Cards of other stories of this epic that this story's cards call (build them first, or use the stand-in).

| Sub-task | What | Why this story needs it |
|---|---|---|
| ST-TEN01-002-BE-02 | `MetricCatalogPolicy` (policy) | used by ST-TEN01-001-BE-04, ST-TEN01-001-BE-07 |
| ST-TEN01-006-BE-06 | `DatabaseCheckRollupRepository` (repository (database)) | used by ST-TEN01-001-BE-07 |
| ST-TEN01-002-BE-07 | `SeriesPointBuilder` (service) | used by ST-TEN01-001-BE-07 |
| ST-TEN01-003-BE-02 | `TelemetryPeriodPolicy` (policy) | used by ST-TEN01-001-BE-07 |

Platform classes used, not rebuilt: Reuse api_key_dependency (EPIC-SEC-01); Reuse tenant_dependency (EPIC-SEC-01); Reuse RateLimitService (EPIC-SEC-01); Reuse rate_limit_dependency (EPIC-SEC-01).

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN01-001-BE-10 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN01-001-BE-01 | TC-TEN01-001-{J01} | GateNotFoundException (exception) |
| 3 | ST-TEN01-001-BE-02 | TC-TEN01-001-{J01} | GateDirectoryPort (port) |
| 4 | ST-TEN01-001-BE-03 | TC-TEN01-001-{P01} | __all__ (public door) |
| 5 | ST-TEN01-001-BE-04 | TC-TEN01-001-{P01, S03} | SummaryQuerySchema (schema) |
| 6 | ST-TEN01-001-BE-05 | TC-TEN01-001-{P01} | SummaryReplySchema (schema) |
| 7 | ST-TEN01-001-BE-06 | TC-TEN01-001-{J01, S01} | GateScopeService (service) |
| 8 | ST-TEN01-001-BE-07 | TC-TEN01-001-{J01, S04} | SummaryService (service) |
| 9 | ST-TEN01-001-BE-08 | TC-TEN01-001-{P01} | TelemetryPresenter (presenter) |
| 10 | ST-TEN01-001-BE-09 | TC-TEN01-001-{P01} | get_summary_service (wiring) |
| 11 | ST-TEN01-001-BE-10 (code part) | the cases are red; make them green | summary_router; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN01-001-BE-01 GateNotFoundException (exception)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/errors/gate_not_found_exception.py` - New |
| Classes and methods | GateNotFoundException |
| What to do | Create the exception `GateNotFoundException`. It extends the platform base exception, so the standard error body is built by the platform (EPIC-SEC-01, DR-10). Message names the field or the rule, never internal detail.<br>LLD note: 404 NOT_FOUND for a gate of another tenant. |
| Depends on | ST-TEN01-001-BE-10 (the tests of the story, written first) |
| Test first | TC-TEN01-001-{J01} in `backend/libs/telemetry/errors/test_gate_not_found_exception.py` {blue}(Suggested name, beside the code){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0, file table row ST-TEN01-001-BE-01 (Foundation (shared, thin)) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-001-BE-02 GateDirectoryPort.list_gates (port)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/ports/gate_directory_port.py` - New |
| Classes and methods | GateDirectoryPort.list_gates, GateDirectoryPort.has_gate |
| What to do | Create the port `GateDirectoryPort` as a small abstract interface with the methods listed (GateDirectoryPort.list_gates, GateDirectoryPort.has_gate). Business code calls the port only. A stand-in or an adapter fills it (LLD section 8); the stand-in is bound only when stand-ins are allowed.<br>LLD note: A gate is a group (suggested, B-04); libs/sites fills it. |
| Depends on | ST-TEN01-001-BE-10 (the tests of the story, written first) |
| Test first | TC-TEN01-001-{J01} in `backend/libs/telemetry/ports/test_gate_directory_port.py` {blue}(Suggested name, beside the code){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0, file table row ST-TEN01-001-BE-02 (Foundation (shared, thin)) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-001-BE-03 __init__.py (public door)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/__init__.py` - Extend (exists, empty) |
| Classes and methods | __all__ (public door) |
| What to do | Extend the public door (`__all__`) of the library with the classes of this epic so other libraries import from the door only (rule B17).<br>LLD note: B17. |
| Depends on | ST-TEN01-001-BE-10 (the tests of the story, written first) |
| Test first | TC-TEN01-001-{P01} in `backend/tests/api/test_telemetry_summary.py` {blue}(Suggested name){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0, file table row ST-TEN01-001-BE-03 (Foundation (shared, thin)) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-001-BE-04 SummaryQuerySchema.validate_filters (schema)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/schemas/telemetry/summary_query_schema.py` - New (reuses EPIC-SEC-01 shared validation) |
| Classes and methods | SummaryQuerySchema.validate_filters |
| What to do | Create the request or reply class(es) `SummaryQuerySchema` (SummaryQuerySchema.validate_filters). Unknown fields are refused. A wrong value is refused with VALIDATION_FAILED naming the field. Reply classes carry only the fields listed in the LLD; no face image, template or vector.<br>Steps (from the LLD steps table):<br>1. Validate period or metric, dates, gate, step against the allowed values and the longest range [AC-SEC-TEN-03-04]<br>LLD note: period, optional gate. |
| Depends on | ST-TEN01-002-BE-02, ST-TEN01-001-BE-10 (the tests of the story, written first) |
| Test first | TC-TEN01-001-{P01} in `backend/tests/api/test_telemetry_summary.py` {blue}(Suggested name){/blue}; TC-TEN01-001-{S03} in `backend/tests/security/test_telemetry_summary_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table "What happens (SummaryService.summary and SeriesService.series)" (slice 6.2 Slice B - Integrator summary and series) |
| OWASP | A03 · AC-SEC-TEN-03-04 · Validate period or metric, dates, gate, step against the allowed values and the longest range |
| Prevention checks | Date rule: day and week limits use the shared IST day helper; a test with the clock at 23:00 local time (supporting test) |
| Done when | the tests named in Test first pass; the security test `S03` of `AC-SEC-TEN-03-04` passes, and `@owasp A03 AC-SEC-TEN-03-04` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-001-BE-05 SummaryReplySchema (schema)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/schemas/telemetry/summary_reply_schema.py` - New |
| Classes and methods | SummaryReplySchema |
| What to do | Create the request or reply class(es) `SummaryReplySchema` (SummaryReplySchema). Unknown fields are refused. A wrong value is refused with VALIDATION_FAILED naming the field. Reply classes carry only the fields listed in the LLD; no face image, template or vector.<br>LLD note: checks, matched, refused, spoofs_blocked, roaming_filtered, latency figures, data_to. |
| Depends on | ST-TEN01-001-BE-10 (the tests of the story, written first) |
| Test first | TC-TEN01-001-{P01} in `backend/tests/api/test_telemetry_summary.py` {blue}(Suggested name){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2, file table row ST-TEN01-001-BE-05 (Slice B - Integrator summary and series) |
| Prevention checks | Date rule: day and week limits use the shared IST day helper; a test with the clock at 23:00 local time (supporting test) |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-001-BE-06 GateScopeService.require_gate (service)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/services/gate_scope_service.py` - New |
| Classes and methods | GateScopeService.require_gate |
| What to do | Create `GateScopeService` (GateScopeService.require_gate). Follow the steps below in order. Keep the file under 250 lines and every method under 30 lines.<br>Steps (from the LLD steps table):<br>1. Check the gate belongs to the tenant (else 404) [AC-SEC-TEN-03-01]<br>2. Gate must be a group of the tenant [AC-SEC-TEN-03-01]<br>LLD note: Gate id checked against the tenant own groups; others are 404. |
| Depends on | ST-TEN01-001-BE-01, ST-TEN01-001-BE-02, ST-TEN01-001-BE-10 (the tests of the story, written first) |
| Test first | TC-TEN01-001-{J01} in `backend/libs/telemetry/services/test_gate_scope_service.py` (beside the code); TC-TEN01-001-{S01} in `backend/tests/security/test_telemetry_summary_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table "What happens (SummaryService.summary and SeriesService.series)"; 6.3 steps table "What happens (kpis_router.get_kpis, DashboardStateService.state_of)" (slice 6.2 Slice B - Integrator summary and series) |
| OWASP | A01 · AC-SEC-TEN-03-01 · A gate id of another tenant is refused as not found; no figure returned |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the security test `S01` of `AC-SEC-TEN-03-01` passes, and `@owasp A01 AC-SEC-TEN-03-01` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-001-BE-07 SummaryService.summary (service)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/services/summary_service.py` - New |
| Classes and methods | SummaryService.summary |
| What to do | Create `SummaryService` (SummaryService.summary). Follow the steps below in order. Keep the file under 250 lines and every method under 30 lines.<br>Steps (from the LLD steps table):<br>1. Guard: key and admin scope; tenant from the key (a revoked key is 401, a small scope is 403, audited) [AC-SEC-TEN-03-01, 02]<br>2. Validate period or metric, dates, gate, step against the allowed values and the longest range [AC-SEC-TEN-03-04]<br>3. Check the gate belongs to the tenant (else 404) [AC-SEC-TEN-03-01]<br>4. Sum or build points from the roll-ups; outcome shares add up to 100% [Fixed query per metric]<br>5. Shape: counts, shares, times only [AC-SEC-TEN-03-06]<br>6. Rate limit and range limit answer 429 with Retry-After [AC-SEC-TEN-03-07]<br>7. Sum the roll-ups: checks, spoofs blocked, refused with share, p95 against the target [AC-TEN-03-01]<br>LLD note: test_summary_service.py beside. |
| Depends on | ST-TEN01-002-BE-02, ST-TEN01-001-BE-06, ST-TEN01-006-BE-06, ST-TEN01-002-BE-07, ST-TEN01-003-BE-02, Reuse api_key_dependency (EPIC-SEC-01), Reuse tenant_dependency (EPIC-SEC-01), Reuse RateLimitService (EPIC-SEC-01), ST-TEN01-001-BE-10 (the tests of the story, written first) |
| Test first | TC-TEN01-001-{J01} in `backend/libs/telemetry/services/test_summary_service.py` (beside the code); TC-TEN01-001-{S04} in `backend/tests/security/test_telemetry_summary_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table "What happens (SummaryService.summary and SeriesService.series)"; 6.3 steps table "What happens (kpis_router.get_kpis, DashboardStateService.state_of)" (slice 6.2 Slice B - Integrator summary and series) |
| OWASP | A02 · AC-SEC-TEN-03-06 · Shape: counts, shares, times only |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the security test `S04` of `AC-SEC-TEN-03-06` passes, and `@owasp A02 AC-SEC-TEN-03-06` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-001-BE-08 TelemetryPresenter.present_summary (presenter)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/presenters/telemetry_presenter.py` - New |
| Classes and methods | TelemetryPresenter.present_summary, .present_series |
| What to do | Create `TelemetryPresenter` (TelemetryPresenter.present_summary, .present_series). It copies only the whitelisted fields to the reply class: counts, shares and times. A field that is not on the list cannot leave.<br>Steps (from the LLD steps table):<br>1. Shape: counts, shares, times only [AC-SEC-TEN-03-06]<br>LLD note: Counts, shares, times only. |
| Depends on | ST-TEN01-001-BE-04, ST-TEN01-001-BE-05, ST-TEN01-001-BE-10 (the tests of the story, written first) |
| Test first | TC-TEN01-001-{P01} in `backend/tests/api/test_telemetry_summary.py` {blue}(Suggested name){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table "What happens (SummaryService.summary and SeriesService.series)" (slice 6.2 Slice B - Integrator summary and series) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-001-BE-09 get_summary_service (wiring)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/dependencies/telemetry_dependency.py` - New |
| Classes and methods | get_summary_service, get_series_service |
| What to do | Create the wiring function(s) `get_summary_service` (get_summary_service, get_series_service). Thin: build the services, apply the platform guards (tenant, role, rate limit). No business rule here.<br>LLD note: Wiring; uses api_key_dependency, tenant_dependency, rate_limit_dependency of EPIC-SEC-01 and the admin-scope check. |
| Depends on | ST-TEN01-001-BE-06, ST-TEN01-001-BE-07, Reuse api_key_dependency (EPIC-SEC-01), Reuse tenant_dependency (EPIC-SEC-01), Reuse rate_limit_dependency (EPIC-SEC-01), ST-TEN01-001-BE-10 (the tests of the story, written first) |
| Test first | TC-TEN01-001-{P01} in `backend/tests/api/test_telemetry_summary.py` {blue}(Suggested name){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2, file table row ST-TEN01-001-BE-09 (Slice B - Integrator summary and series) |
| Prevention checks | Branch table: 401, 403, 404, 409 or 429, 5xx, network and late call each have one test (supporting tests that carry the story); guards answer with the standard body |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-001-BE-10 summary_router.get_summary (router)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/routers/telemetry/summary_router.py` - Extend (skeleton stub) |
| Classes and methods | summary_router.get_summary |
| What to do | Add the handler(s) `summary_router` (summary_router.get_summary). Thin: guard, schema, one service call, presenter. No repository or database import in the router (rule B4). Add the route to the hostile-input sweep and to the company-scope manifest.<br>Steps (from the LLD steps table):<br>1. Guard: key and admin scope; tenant from the key (a revoked key is 401, a small scope is 403, audited) [AC-SEC-TEN-03-01, 02]<br>2. Validate period or metric, dates, gate, step against the allowed values and the longest range [AC-SEC-TEN-03-04]<br>3. Check the gate belongs to the tenant (else 404) [AC-SEC-TEN-03-01]<br>4. Sum or build points from the roll-ups; outcome shares add up to 100% [Fixed query per metric]<br>5. Shape: counts, shares, times only [AC-SEC-TEN-03-06]<br>6. Rate limit and range limit answer 429 with Retry-After [AC-SEC-TEN-03-07]<br>LLD note: Thin. Key with admin scope; tenant from the key. |
| Depends on | ST-TEN01-001-BE-04, ST-TEN01-001-BE-06, ST-TEN01-001-BE-08, ST-TEN01-001-BE-05, ST-TEN01-001-BE-09, ST-TEN01-001-BE-07, Reuse api_key_dependency (EPIC-SEC-01), Reuse tenant_dependency (EPIC-SEC-01), Reuse RateLimitService (EPIC-SEC-01) |
| Test first | Write all of these first (this card closes the story's tests): TC-TEN01-001-{J01} in the unit tests beside the code: `backend/libs/telemetry/services/test_gate_scope_service.py`, `backend/libs/telemetry/services/test_summary_service.py`; TC-TEN01-001-{P01} in `backend/tests/api/test_telemetry_summary.py` {blue}(Suggested name){/blue}; TC-TEN01-001-{S01-S04} in `backend/tests/security/test_telemetry_summary_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table "What happens (SummaryService.summary and SeriesService.series)" (slice 6.2 Slice B - Integrator summary and series) |
| OWASP | A07 · AC-SEC-TEN-03-02 · A revoked or missing key is 401 on the integrator calls |
| Prevention checks | Branch table: 400 TC-TEN01-001-S03; 401 TC-TEN01-001-S02; 403 supporting test (carries US-TEN01-001); 404 TC-TEN01-001-S01; 429 supporting test (carries US-TEN01-001); 500 and network: supporting test (standard body, no internal detail).<br>Identifiers in the path: none (period, gate, metric are query values checked by the schema); route added to the hostile-input sweep and the company-scope manifest. |
| Done when | every test case of section 2 passes (6 cases); the security cases run in the security suite and save under `test-results/security/`; the security test `S02` of `AC-SEC-TEN-03-02` passes, and `@owasp A07 AC-SEC-TEN-03-02` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN01-001-BE-01 | supports the story | none of its own | `backend/libs/telemetry/errors/gate_not_found_exception.py` | 6.0 Foundation (shared, thin) |
| ST-TEN01-001-BE-02 | supports the story | none of its own | `backend/libs/telemetry/ports/gate_directory_port.py` | 6.0 Foundation (shared, thin) |
| ST-TEN01-001-BE-03 | supports the story | none of its own | `backend/libs/telemetry/__init__.py` | 6.0 Foundation (shared, thin) |
| ST-TEN01-001-BE-04 | AC-US-TEN01-001-04 | TC-TEN01-001-{S03} | `backend/apps/recognition_api/schemas/telemetry/summary_query_schema.py` | 6.2 Slice B - Integrator summary and series |
| ST-TEN01-001-BE-05 | supports the story | none of its own | `backend/apps/recognition_api/schemas/telemetry/summary_reply_schema.py` | 6.2 Slice B - Integrator summary and series |
| ST-TEN01-001-BE-06 | AC-US-TEN01-001-01, AC-US-TEN01-001-02 | TC-TEN01-001-{J01, P01, S01} | `backend/libs/telemetry/services/gate_scope_service.py` | 6.2 Slice B - Integrator summary and series |
| ST-TEN01-001-BE-07 | AC-US-TEN01-001-01, AC-US-TEN01-001-05 | TC-TEN01-001-{J01, P01, S04} | `backend/libs/telemetry/services/summary_service.py` | 6.2 Slice B - Integrator summary and series |
| ST-TEN01-001-BE-08 | supports the story | none of its own | `backend/apps/recognition_api/presenters/telemetry_presenter.py` | 6.2 Slice B - Integrator summary and series |
| ST-TEN01-001-BE-09 | supports the story | none of its own | `backend/apps/recognition_api/dependencies/telemetry_dependency.py` | 6.2 Slice B - Integrator summary and series |
| ST-TEN01-001-BE-10 | AC-US-TEN01-001-01, AC-US-TEN01-001-03 | TC-TEN01-001-{J01, P01, S02} | `backend/apps/recognition_api/routers/telemetry/summary_router.py` | 6.2 Slice B - Integrator summary and series |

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
| 1 | The LLD security table (7a) names no card of this story for: AC-SEC-TEN-03-04 (on ST-TEN01-001-BE-04); AC-SEC-TEN-03-06 (on ST-TEN01-001-BE-07). The OWASP row is put on the card where the LLD steps table names the control (or on the card that closes the tests) | {blue}Confirm the card, or move the row in LLD v0.2{/blue} | Open |
| 2 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 3 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
