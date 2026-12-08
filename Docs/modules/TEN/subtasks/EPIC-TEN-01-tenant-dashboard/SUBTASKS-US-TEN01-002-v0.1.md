# Sub-tasks US-TEN01-002 Integrator developer reads one series for a graph

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Blue text is Suggested - to confirm.

## 1. Purpose and status

This document breaks the story **US-TEN01-002** into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code is not written yet (pass 2); each card points to the LLD table its method steps come from.

| Item | Value |
|---|---|
| Story | US-TEN01-002 - Integrator developer reads one series for a graph (BE) |
| Epic | EPIC-TEN-01 Tenant dashboard (screen TEN-03) |
| Built from | LLD EPIC-TEN-01 v0.1 (5 December 2026); stories v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`), which wins where the LLD differs |
| Contracts | C-TEN01-02, C-TEN01-04 |
| High-fidelity page | not a screen story |
| Sub-tasks | 8 (closing the tests: ST-TEN01-002-BE-08) |
| Test cases | 7 named in section 2 (5 security) |
| Pseudo-code | Not yet written (pass 2). Each card says which LLD table holds the method steps |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case id form: `TC-TEN01-002-<letter><nn>`. Letters for this BE story: J (unit, pytest) and P (API, pytest); S for each security criterion. Security criteria are counted apart (S01, S02, ...); the J, P and E numbers count the other criteria in order.

| Criterion | Epic criterion | What it says | Test cases | Cards that make it pass |
|---|---|---|---|---|
| {blue}AC-US-TEN01-002-01{/blue} | AC-TEN-03-07 | {blue}Given FR-024.3 also names checks over time, spoofs stopped by reason, busiest minute (throughput) and server errors, when the series call is made, then each of these metrics is available.{/blue} | TC-TEN01-002-J01, TC-TEN01-002-P01 | ST-TEN01-002-BE-02, ST-TEN01-002-BE-06, ST-TEN01-002-BE-07, ST-TEN01-002-BE-08 |
| AC-US-TEN01-002-02 | AC-SEC-TEN-03-01 | Given a signed-in user of tenant A, when they change a tenant identifier, gate or any ID in a series call to one of tenant B, then no figure of tenant B is returned and the answer is the standard refusal; the tenant always comes from the sign-in, never from the request. | TC-TEN01-002-S01 | ST-TEN01-002-BE-06 |
| AC-US-TEN01-002-03 | AC-SEC-TEN-03-02 | Given a caller with no valid sign-in or an expired one, when they call the series, then the server refuses with the standard error, returns no figure and writes a security-log entry. | TC-TEN01-002-S02 | ST-TEN01-002-BE-06 |
| AC-US-TEN01-002-04 | AC-SEC-TEN-03-04 | Given a period, gate, metric or step value that is wrong in type or range, or a metric name that is not on the allowed list (checks, outcome, reason, latency_avg, latency_p95, step_time, throughput, errors), when it is sent, then the server refuses it with the standard error naming the field and returns no data. | TC-TEN01-002-S03 | ST-TEN01-002-BE-02 |
| AC-US-TEN01-002-05 | AC-SEC-TEN-03-06 | Given any series reply, when it is read, then it holds only counts, shares and times; it never holds a face image, a face template or an employee name. | TC-TEN01-002-S04 | ST-TEN01-002-BE-06 |
| AC-US-TEN01-002-06 | AC-SEC-TEN-03-07 | Given repeated series requests beyond the stated rate or a period beyond the stated limit, when they arrive, then they are limited or refused with the standard error and the service stays responsive for other tenants. | TC-TEN01-002-S05 | ST-TEN01-002-BE-06 |

Which card makes a J, P or E case pass is a Suggested split by card kind (services and policies for J, routes for P, components and hooks for E); the card that closes the tests (ST-TEN01-002-BE-08) carries all of them.

## 3. What must exist first

Cards of other stories of this epic that this story's cards call (build them first, or use the stand-in).

| Sub-task | What | Why this story needs it |
|---|---|---|
| ST-TEN01-001-BE-06 | `GateScopeService` (service) | used by ST-TEN01-002-BE-06 |
| ST-TEN01-006-BE-06 | `DatabaseCheckRollupRepository` (repository (database)) | used by ST-TEN01-002-BE-06, ST-TEN01-002-BE-07 |
| ST-TEN01-003-BE-02 | `TelemetryPeriodPolicy` (policy) | used by ST-TEN01-002-BE-06 |

Platform classes used, not rebuilt: Reuse api_key_dependency (EPIC-SEC-01); Reuse tenant_dependency (EPIC-SEC-01); Reuse RateLimitService (EPIC-SEC-01).

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then write |
|---|---|---|---|
| 1 | ST-TEN01-002-BE-08 (tests part) | all test cases of section 2 as failing placeholders, S cases from the Given/When/Then | the test files named in the card |
| 2 | ST-TEN01-002-BE-01 | TC-TEN01-002-{J01} | MetricName (enum) |
| 3 | ST-TEN01-002-BE-02 | TC-TEN01-002-{J01, S03} | MetricCatalogPolicy (policy) |
| 4 | ST-TEN01-002-BE-03 | TC-TEN01-002-{J01} | UnknownMetricException (exception) |
| 5 | ST-TEN01-002-BE-04 | TC-TEN01-002-{P01} | SeriesQuerySchema (schema) |
| 6 | ST-TEN01-002-BE-05 | TC-TEN01-002-{P01} | SeriesReplySchema (schema) |
| 7 | ST-TEN01-002-BE-06 | TC-TEN01-002-{J01, S01-S05} | SeriesService (service) |
| 8 | ST-TEN01-002-BE-07 | TC-TEN01-002-{J01} | SeriesPointBuilder (service) |
| 9 | ST-TEN01-002-BE-08 (code part) | the cases are red; make them green | series_router; then run the whole story suite |

## 5. The sub-tasks

### ST-TEN01-002-BE-01 MetricName (enum)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/enums/metric_name_enum.py` - New |
| Classes and methods | MetricName (CHECKS, OUTCOME, REASON, LATENCY_AVG, LATENCY_P95, STEP_TIME, THROUGHPUT, ERRORS) |
| What to do | Create the enum `MetricName`. It holds only the fixed names listed in the LLD (MetricName (CHECKS, OUTCOME, REASON, LATENCY_AVG, LATENCY_P95, STEP_TIME, THROUGHPUT, ERRORS)). No value is ever put into a query as text.<br>LLD note: The eight allowed metric names; never put into a query as text. |
| Depends on | ST-TEN01-002-BE-08 (the tests of the story, written first) |
| Test first | TC-TEN01-002-{J01} in `backend/libs/telemetry/enums/test_metric_name_enum.py` {blue}(Suggested name, beside the code){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0, file table row ST-TEN01-002-BE-01 (Foundation (shared, thin)) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-002-BE-02 MetricCatalogPolicy.require_allowed (policy)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/policies/metric_catalog_policy.py` - New |
| Classes and methods | MetricCatalogPolicy.require_allowed |
| What to do | Create the policy `MetricCatalogPolicy` with the method(s) listed (MetricCatalogPolicy.require_allowed). It decides and raises the matching exception; it does no database call.<br>Steps (from the LLD steps table):<br>1. Validate period or metric, dates, gate, step against the allowed values and the longest range [AC-SEC-TEN-03-04]<br>LLD note: Unknown metric: 400 naming metric. |
| Depends on | ST-TEN01-002-BE-08 (the tests of the story, written first) |
| Test first | TC-TEN01-002-{J01} in `backend/libs/telemetry/policies/test_metric_catalog_policy.py` {blue}(Suggested name, beside the code){/blue}; TC-TEN01-002-{S03} in `backend/tests/security/test_telemetry_series_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table "What happens (SummaryService.summary and SeriesService.series)" (slice 6.0 Foundation (shared, thin)) |
| OWASP | A03 · AC-SEC-TEN-03-04 · A metric name not on the allowed list of eight is refused; names map to fixed queries |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the security test `S03` of `AC-SEC-TEN-03-04` passes, and `@owasp A03 AC-SEC-TEN-03-04` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-002-BE-03 UnknownMetricException (exception)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/errors/unknown_metric_exception.py` - New |
| Classes and methods | UnknownMetricException |
| What to do | Create the exception `UnknownMetricException`. It extends the platform base exception, so the standard error body is built by the platform (EPIC-SEC-01, DR-10). Message names the field or the rule, never internal detail.<br>LLD note: 400 VALIDATION_FAILED naming metric. |
| Depends on | ST-TEN01-002-BE-08 (the tests of the story, written first) |
| Test first | TC-TEN01-002-{J01} in `backend/libs/telemetry/errors/test_unknown_metric_exception.py` {blue}(Suggested name, beside the code){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0, file table row ST-TEN01-002-BE-03 (Foundation (shared, thin)) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-002-BE-04 SeriesQuerySchema.validate_filters (schema)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/schemas/telemetry/series_query_schema.py` - New |
| Classes and methods | SeriesQuerySchema.validate_filters |
| What to do | Create the request or reply class(es) `SeriesQuerySchema` (SeriesQuerySchema.validate_filters). Unknown fields are refused. A wrong value is refused with VALIDATION_FAILED naming the field. Reply classes carry only the fields listed in the LLD; no face image, template or vector.<br>Steps (from the LLD steps table):<br>1. Validate period or metric, dates, gate, step against the allowed values and the longest range [AC-SEC-TEN-03-04]<br>LLD note: metric, from, to, gate, step. |
| Depends on | ST-TEN01-002-BE-02, ST-TEN01-002-BE-08 (the tests of the story, written first) |
| Test first | TC-TEN01-002-{P01} in `backend/tests/api/test_telemetry_series.py` {blue}(Suggested name){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table "What happens (SummaryService.summary and SeriesService.series)" (slice 6.2 Slice B - Integrator summary and series) |
| Prevention checks | Date rule: day and week limits use the shared IST day helper; a test with the clock at 23:00 local time (supporting test) |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-002-BE-05 SeriesReplySchema (schema)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/schemas/telemetry/series_reply_schema.py` - New |
| Classes and methods | SeriesReplySchema |
| What to do | Create the request or reply class(es) `SeriesReplySchema` (SeriesReplySchema). Unknown fields are refused. A wrong value is refused with VALIDATION_FAILED naming the field. Reply classes carry only the fields listed in the LLD; no face image, template or vector.<br>LLD note: points. |
| Depends on | ST-TEN01-002-BE-08 (the tests of the story, written first) |
| Test first | TC-TEN01-002-{P01} in `backend/tests/api/test_telemetry_series.py` {blue}(Suggested name){/blue} |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2, file table row ST-TEN01-002-BE-05 (Slice B - Integrator summary and series) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-002-BE-06 SeriesService.series (service)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/services/series_service.py` - New |
| Classes and methods | SeriesService.series |
| What to do | Create `SeriesService` (SeriesService.series). Follow the steps below in order. Keep the file under 250 lines and every method under 30 lines.<br>Steps (from the LLD steps table):<br>1. Guard: key and admin scope; tenant from the key (a revoked key is 401, a small scope is 403, audited) [AC-SEC-TEN-03-01, 02]<br>2. Validate period or metric, dates, gate, step against the allowed values and the longest range [AC-SEC-TEN-03-04]<br>3. Check the gate belongs to the tenant (else 404) [AC-SEC-TEN-03-01]<br>4. Sum or build points from the roll-ups; outcome shares add up to 100% [Fixed query per metric]<br>5. Shape: counts, shares, times only [AC-SEC-TEN-03-06]<br>6. Rate limit and range limit answer 429 with Retry-After [AC-SEC-TEN-03-07]<br>7. Read the series of the panel<br>LLD note: test_series_service.py beside; dispatches by MetricName. |
| Depends on | ST-TEN01-002-BE-02, ST-TEN01-002-BE-01, ST-TEN01-001-BE-06, ST-TEN01-006-BE-06, ST-TEN01-002-BE-07, ST-TEN01-003-BE-02, Reuse api_key_dependency (EPIC-SEC-01), Reuse tenant_dependency (EPIC-SEC-01), Reuse RateLimitService (EPIC-SEC-01), ST-TEN01-002-BE-08 (the tests of the story, written first) |
| Test first | TC-TEN01-002-{J01} in `backend/libs/telemetry/services/test_series_service.py` (beside the code); TC-TEN01-002-{S01-S05} in `backend/tests/security/test_telemetry_series_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table "What happens (SummaryService.summary and SeriesService.series)"; 6.4 steps table "What happens (CsvExportService.export_csv)" (slice 6.2 Slice B - Integrator summary and series) |
| OWASP | A01 · AC-SEC-TEN-03-01 · Guard: key and admin scope; tenant from the key (a revoked key is 401, a small scope is 403, audited); A01 · AC-SEC-TEN-03-02 · Guard: key and admin scope; tenant from the key (a revoked key is 401, a small scope is 403, audited); A07 · AC-SEC-TEN-03-02 · Guard: key and admin scope; tenant from the key (a revoked key is 401, a small scope is 403, audited); A02 · AC-SEC-TEN-03-06 · Shape: counts, shares, times only; A04 · AC-SEC-TEN-03-07 · Rate limit and range limit answer 429 with Retry-After |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; the security test `S01` of `AC-SEC-TEN-03-01`, `S02` of `AC-SEC-TEN-03-02`, `S04` of `AC-SEC-TEN-03-06`, `S05` of `AC-SEC-TEN-03-07` passes, and `@owasp A01 AC-SEC-TEN-03-01`, `@owasp A01 AC-SEC-TEN-03-02`, `@owasp A02 AC-SEC-TEN-03-06`, `@owasp A04 AC-SEC-TEN-03-07`, `@owasp A07 AC-SEC-TEN-03-02` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-002-BE-07 SeriesPointBuilder.build_counts (service)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/services/series_point_builder_service.py` - New |
| Classes and methods | SeriesPointBuilder.build_counts, .build_outcome, .build_reason, .build_latency, .build_step_time |
| What to do | Create `SeriesPointBuilder` (SeriesPointBuilder.build_counts, .build_outcome, .build_reason, .build_latency, .build_step_time). Follow the steps below in order. Keep the file under 250 lines and every method under 30 lines.<br>Steps (from the LLD steps table):<br>1. Sum or build points from the roll-ups; outcome shares add up to 100% [Fixed query per metric]<br>LLD note: Split from SeriesService to stay under 250 lines and 30 lines a method. |
| Depends on | ST-TEN01-002-BE-06, ST-TEN01-006-BE-06, ST-TEN01-002-BE-08 (the tests of the story, written first) |
| Test first | TC-TEN01-002-{J01} in `backend/libs/telemetry/services/test_series_point_builder_service.py` (beside the code) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table "What happens (SummaryService.summary and SeriesService.series)" (slice 6.2 Slice B - Integrator summary and series) |
| Prevention checks | None apply: no route, no multi-row write, no date rule, no form and no sign-out end on this card |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

### ST-TEN01-002-BE-08 series_router.get_series (router)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/routers/telemetry/series_router.py` - New (per DR-03) |
| Classes and methods | series_router.get_series |
| What to do | Register (DR-03): DR-03: the series routes are owned here. EPIC-TEN-10 holds reference-only contracts (C-TEN10-03, C-TEN10-04, C-TEN10-07) and builds no copy.<br>Add the handler(s) `series_router` (series_router.get_series). Thin: guard, schema, one service call, presenter. No repository or database import in the router (rule B4). Add the route to the hostile-input sweep and to the company-scope manifest.<br>Steps (from the LLD steps table):<br>1. Guard: key and admin scope; tenant from the key (a revoked key is 401, a small scope is 403, audited) [AC-SEC-TEN-03-01, 02]<br>2. Validate period or metric, dates, gate, step against the allowed values and the longest range [AC-SEC-TEN-03-04]<br>3. Check the gate belongs to the tenant (else 404) [AC-SEC-TEN-03-01]<br>4. Sum or build points from the roll-ups; outcome shares add up to 100% [Fixed query per metric]<br>5. Shape: counts, shares, times only [AC-SEC-TEN-03-06]<br>6. Rate limit and range limit answer 429 with Retry-After [AC-SEC-TEN-03-07]<br>LLD note: Annex D.3 lists format=csv here; the console CSV is C-TEN01-05 (open point 4). |
| Depends on | ST-TEN01-002-BE-02, ST-TEN01-002-BE-07, ST-TEN01-002-BE-04, ST-TEN01-002-BE-05, ST-TEN01-002-BE-06, Reuse api_key_dependency (EPIC-SEC-01), Reuse tenant_dependency (EPIC-SEC-01), Reuse RateLimitService (EPIC-SEC-01) |
| Test first | Write all of these first (this card closes the story's tests): TC-TEN01-002-{J01} in the unit tests beside the code: `backend/libs/telemetry/policies/test_metric_catalog_policy.py`, `backend/libs/telemetry/services/test_series_service.py`, `backend/libs/telemetry/services/test_series_point_builder_service.py`; TC-TEN01-002-{P01} in `backend/tests/api/test_telemetry_series.py` {blue}(Suggested name){/blue}; TC-TEN01-002-{S01-S05} in `backend/tests/security/test_telemetry_series_security.py` {blue}(Suggested name){/blue}; saves under `test-results/security/` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table "What happens (SummaryService.summary and SeriesService.series)" (slice 6.2 Slice B - Integrator summary and series) |
| Prevention checks | Branch table: 400 TC-TEN01-002-S03; 401 TC-TEN01-002-S02; 403 supporting test (carries US-TEN01-002); 404 TC-TEN01-002-S01; 429 TC-TEN01-002-S05; 500 and network: supporting test (standard body, no internal detail).<br>Identifiers in the path: none (period, gate, metric are query values checked by the schema); route added to the hostile-input sweep and the company-scope manifest. |
| Done when | every test case of section 2 passes (7 cases); the security cases run in the security suite and save under `test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines, methods under 30 lines |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN01-002-BE-01 | supports the story | none of its own | `backend/libs/telemetry/enums/metric_name_enum.py` | 6.0 Foundation (shared, thin) |
| ST-TEN01-002-BE-02 | AC-US-TEN01-002-01, AC-US-TEN01-002-04 | TC-TEN01-002-{J01, P01, S03} | `backend/libs/telemetry/policies/metric_catalog_policy.py` | 6.0 Foundation (shared, thin) |
| ST-TEN01-002-BE-03 | supports the story | none of its own | `backend/libs/telemetry/errors/unknown_metric_exception.py` | 6.0 Foundation (shared, thin) |
| ST-TEN01-002-BE-04 | supports the story | none of its own | `backend/apps/recognition_api/schemas/telemetry/series_query_schema.py` | 6.2 Slice B - Integrator summary and series |
| ST-TEN01-002-BE-05 | supports the story | none of its own | `backend/apps/recognition_api/schemas/telemetry/series_reply_schema.py` | 6.2 Slice B - Integrator summary and series |
| ST-TEN01-002-BE-06 | AC-US-TEN01-002-01, AC-US-TEN01-002-02, AC-US-TEN01-002-03, AC-US-TEN01-002-05, AC-US-TEN01-002-06 | TC-TEN01-002-{J01, P01, S01-S05} | `backend/libs/telemetry/services/series_service.py` | 6.2 Slice B - Integrator summary and series |
| ST-TEN01-002-BE-07 | AC-US-TEN01-002-01 | TC-TEN01-002-{J01, P01} | `backend/libs/telemetry/services/series_point_builder_service.py` | 6.2 Slice B - Integrator summary and series |
| ST-TEN01-002-BE-08 | AC-US-TEN01-002-01 | TC-TEN01-002-{J01, P01} | `backend/apps/recognition_api/routers/telemetry/series_router.py` | 6.2 Slice B - Integrator summary and series |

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
| 1 | `format=csv` on the integrator series route (Annex D.3) versus the console CSV (C-TEN01-05) | {blue}The integrator route stays JSON only; CSV is the console route (open point 4 of the LLD).{/blue} | Open |
| 2 | The LLD security table (7a) names no card of this story for: AC-SEC-TEN-03-01 (on ST-TEN01-002-BE-06); AC-SEC-TEN-03-02 (on ST-TEN01-002-BE-06); AC-SEC-TEN-03-06 (on ST-TEN01-002-BE-06); AC-SEC-TEN-03-07 (on ST-TEN01-002-BE-06). The OWASP row is put on the card where the LLD steps table names the control (or on the card that closes the tests) | {blue}Confirm the card, or move the row in LLD v0.2{/blue} | Open |
| 3 | Test file names marked Suggested are not named in the LLD | {blue}Accept the names, or give the project names at sprint planning{/blue} | Open |
| 4 | Pseudo-code does not exist yet (pass 2) | {blue}Cards carry the LLD steps; when pass 2 is done each card gains its pseudo-code file path{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, the stories v0.1 and the decision register |
