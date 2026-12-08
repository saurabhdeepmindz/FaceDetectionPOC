# Sub-tasks US-API08-001: Health and metrics calls

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API08-001. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API08-001 Health and metrics calls (BE) |
| Epic | EPIC-API-08 |
| Built from | `LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md` (slice 6.1), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 10 |
| Criteria | 2 (0 functional, 2 security) |
| Register decisions applied | DR-10 |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API08-001-<letter><nn>`. Letters: J = unit test (pytest), P = API test (pytest and httpx), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API08-001-01 | AC-SEC-API-08-07 | {blue}Probe and metrics routes | Given a caller outside the platform network, when it requests `/metrics`, then it is refused; `/health/live` and `/health/ready` answer with a status only, with no version, setting or dependency detail. | TC-API08-001-S01 | `test_probe_routes.py` `TestProbeRoutes` (001-BE-09) | ST-API08-001-BE-05, ST-API08-001-BE-03 |
| AC-API08-001-02 | AC-SEC-API-08-17 | Standard failure body | Given any failure at start-up or in a call, when the server answers, then the body is the standard failure body without stack, path, setting or secret. | TC-API08-001-S02 | `test_probe_routes.py` `TestProbeRoutes` (001-BE-09) | ST-API08-001-BE-09 |

The test-pack card of the story is **ST-API08-001-BE-10** (`backend/tests/api/test_health_metrics_contract.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

All criteria of this story are security criteria, so there are no J or P cases; each has one S case.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| `HealthService` | EPIC-API-06 | 001-BE-01 | Fakes in `*_fakes.py` (LLD 8.1) |
| `MetricsService` | EPIC-SEC-01 | 001-BE-01, 001-BE-02 | Fakes in `*_fakes.py` (LLD 8.1) |
| `ModelIntegrityService` | EPIC-SEC-01 | 001-BE-03 | Fakes in `*_fakes.py` (LLD 8.1) |
| `SessionService` | EPIC-SEC-01 | 001-BE-03 | Fakes in `*_fakes.py` (LLD 8.1) |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API08-001-BE-10 | S01, S02 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API08-001-BE-08 | - | The test file itself (see Test first). |
| 3 | ST-API08-001-BE-09 | S01, S02 | The test file itself (see Test first). |
| 4 | ST-API08-001-BE-05 | S01 | `internal_network_policy.py` (InternalNetworkPolicy, METRICS_ALLOWED_CIDRS) |
| 5 | ST-API08-001-BE-03 | S01 | `health_service.py` (HealthService) |
| 6 | ST-API08-001-BE-04 | - | `metrics_service.py` (MetricsService) |
| 7 | ST-API08-001-BE-01 | - | `health_router.py` (HealthRouter, HealthService) |
| 8 | ST-API08-001-BE-02 | - | `health_router.py` (HealthRouter) |
| 9 | ST-API08-001-BE-06 | - | `metrics_access_dependency.py` (MetricsAccessDependency, InternalNetworkPolicy.is_internal) |
| 10 | ST-API08-001-BE-07 | - | `metrics_access_dependency.py` (MetricsAccessDependency) |

## 5. The sub-tasks

### ST-API08-001-BE-01 HealthRouter (health_router.py)

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/routers/health/health_router.py` - Extend (keep: skeleton with `router = APIRouter(prefix="/health")`) |
| Classes and methods | `HealthRouter`: `live`, `ready`, `metrics`. Reference-only contracts, owned by EPIC-API-06. Stand-in: the three functions return the fixed status until `HealthService` and `MetricsService` exist |
| What to do | 1. Open `backend/apps/recognition_api/routers/health/health_router.py` (keep: skeleton with `router = APIRouter(prefix="/health")`).<br>2. Write: `HealthRouter`: `live`, `ready`, `metrics`.<br>3. Rule from the LLD: Reference-only contracts, owned by EPIC-API-06. Stand-in: the three functions return the fixed status until `HealthService` and `MetricsService` exist.<br>4. Follow these method steps (LLD steps table of `HealthRouter.metrics (guard added here)`):<br>&nbsp;&nbsp;1. `MetricsAccessDependency.require_internal` reads the caller address and calls the policy (control A01, A05). Uses: InternalNetworkPolicy.is_internal.<br>&nbsp;&nbsp;2. Outside the allowed list: `FORBIDDEN` in the standard failure body, no detail (control A05). Uses: base exception handler (EPIC-SEC-01).<br>&nbsp;&nbsp;3. Inside: `MetricsService.render` returns the counters in Prometheus format. Uses: MetricsService.render (EPIC-API-06).<br>5. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-001-BE-10 (the story's tests are written first); ST-API08-001-BE-03; ST-API08-001-BE-04; ST-API08-001-BE-05; ST-API08-001-BE-06; Reuse MetricsService (EPIC-SEC-01); Reuse HealthService (EPIC-API-06) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-001-BE-10 (`backend/tests/api/test_health_metrics_contract.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 / steps table of `HealthRouter.metrics (guard added here)` |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: answer classes SERVICE_UNAVAILABLE, UNAUTHORIZED / FORBIDDEN each have a test (S01, S02 in `test_health_metrics_contract.py`). Other prevention rows (credential form, late call at sign-out, front-end date rule): not applicable, no screen and no sign-out in this card. |

### ST-API08-001-BE-02 HealthRouter (health_router.py)

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/health/health_router.py` - New (skeleton of `admin_api` has no `health` folder) |
| Classes and methods | `HealthRouter`: `live`, `ready`, `metrics`. Same thin module for the console API; calls the same two services (an app never imports another app) |
| What to do | 1. Create `backend/apps/admin_api/routers/health/health_router.py` (skeleton of `admin_api` has no `health` folder).<br>2. Write: `HealthRouter`: `live`, `ready`, `metrics`.<br>3. Rule from the LLD: Same thin module for the console API; calls the same two services (an app never imports another app).<br>4. Follow these method steps (LLD steps table of `HealthRouter.metrics (guard added here)`):<br>&nbsp;&nbsp;1. `MetricsAccessDependency.require_internal` reads the caller address and calls the policy (control A01, A05). Uses: InternalNetworkPolicy.is_internal.<br>&nbsp;&nbsp;2. Outside the allowed list: `FORBIDDEN` in the standard failure body, no detail (control A05). Uses: base exception handler (EPIC-SEC-01).<br>&nbsp;&nbsp;3. Inside: `MetricsService.render` returns the counters in Prometheus format. Uses: MetricsService.render (EPIC-API-06).<br>5. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-001-BE-10 (the story's tests are written first); ST-API08-001-BE-01; ST-API08-001-BE-04; ST-API08-001-BE-05; ST-API08-001-BE-06; Reuse MetricsService (EPIC-SEC-01) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-001-BE-10 (`backend/tests/api/test_health_metrics_contract.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 / steps table of `HealthRouter.metrics (guard added here)` |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: answer classes SERVICE_UNAVAILABLE, UNAUTHORIZED / FORBIDDEN each have a test (S01, S02 in `test_health_metrics_contract.py`). Other prevention rows (credential form, late call at sign-out, front-end date rule): not applicable, no screen and no sign-out in this card. |

### ST-API08-001-BE-03 HealthService (health_service.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/observability/services/health_service.py` - Extend (file is created by EPIC-API-06 US-API06-002; this epic adds the 'status only' rule) |
| Classes and methods | `HealthService`: `live`, `ready`. Reply holds the status only; no version, setting or dependency detail; `ready` stays 'not ready' until models are loaded |
| What to do | 1. Open `backend/libs/observability/services/health_service.py` (file is created by EPIC-API-06 US-API06-002; this epic adds the 'status only' rule).<br>2. Write: `HealthService`: `live`, `ready`.<br>3. Rule from the LLD: Reply holds the status only; no version, setting or dependency detail; `ready` stays 'not ready' until models are loaded.<br>4. Follow these method steps (LLD steps table of `HealthService.ready`):<br>&nbsp;&nbsp;1. Check database, cache and model state (models loaded; hash check passed). Uses: SessionService, cache client, ModelIntegrityService.verify_all.<br>&nbsp;&nbsp;2. Return `{status: ready}` or `SERVICE_UNAVAILABLE` (503) with no dependency name in the body (control A05). Uses: standard failure body.<br>5. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-001-BE-10 (the story's tests are written first); Reuse ModelIntegrityService (EPIC-SEC-01); Reuse SessionService (EPIC-SEC-01) |
| Test first | Write first, from ST-API08-001-BE-10 (`backend/tests/api/test_health_metrics_contract.py`): TC-API08-001-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 / steps table of `HealthService.ready` |
| OWASP | A05 · AC-SEC-API-08-07 · {blue}`/health/live` and `/health/ready` answer with a status only; no version, setting or dependency detail{/blue} |
| Done when | the code does what the steps above say and the cases named in Test first pass; the security test `S01` (TC-API08-001-S01) of `AC-SEC-API-08-07` passes, and `@owasp A05 AC-SEC-API-08-07` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-001-BE-04 MetricsService (metrics_service.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/observability/services/metrics_service.py` - Extend (file is owned by EPIC-SEC-01 (DR-10); the route stays with EPIC-API-06; no change here beyond the guard call) |
| Classes and methods | `MetricsService`: `render`. Prometheus text format |
| What to do | 1. Open `backend/libs/observability/services/metrics_service.py` (file is owned by EPIC-SEC-01 (DR-10); the route stays with EPIC-API-06; no change here beyond the guard call).<br>2. Write: `MetricsService`: `render`.<br>3. Rule from the LLD: Prometheus text format.<br>4. Per DR-10: `MetricsService` is owned by EPIC-SEC-01; this card only adds the guard call, no new counter class.<br>5. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-001-BE-10 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-001-BE-10 (`backend/tests/api/test_health_metrics_contract.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |
| Register | DR-10: LLD says `MetricsService` file is created by EPIC-API-06 US-API06-003; DR-10 gives `MetricsService` to EPIC-SEC-01 (the route stays with EPIC-API-06); LLD says `MetricsService` comes from EPIC-API-06; DR-10 gives it to EPIC-SEC-01; `MetricsService` is owned by EPIC-SEC-01; this card only adds the guard call, no new counter class. |

### ST-API08-001-BE-05 InternalNetworkPolicy (internal_network_policy.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/access/policies/internal_network_policy.py` - New |
| Classes and methods | `InternalNetworkPolicy`: `is_internal`. {blue}Suggested{/blue}: caller address inside the list `METRICS_ALLOWED_CIDRS` of the settings (TBD-API08-B09) |
| What to do | 1. Create `backend/libs/access/policies/internal_network_policy.py`.<br>2. Write: `InternalNetworkPolicy`: `is_internal`.<br>3. Rule from the LLD: {blue}Suggested{/blue}: caller address inside the list `METRICS_ALLOWED_CIDRS` of the settings (TBD-API08-B09).<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-001-BE-10 (the story's tests are written first) |
| Test first | Write first, from ST-API08-001-BE-10 (`backend/tests/api/test_health_metrics_contract.py`): TC-API08-001-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 / file table row of this card |
| OWASP | A01 · AC-SEC-API-08-07 · {blue}`/metrics` is refused outside the platform network{/blue} |
| Done when | the code does what the steps above say and the cases named in Test first pass; the security test `S01` (TC-API08-001-S01) of `AC-SEC-API-08-07` passes, and `@owasp A01 AC-SEC-API-08-07` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-001-BE-06 MetricsAccessDependency (metrics_access_dependency.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/dependencies/metrics_access_dependency.py` - New |
| Classes and methods | `MetricsAccessDependency`: `require_internal`. Thin: one call to `InternalNetworkPolicy.is_internal`; refusal is `FORBIDDEN` in the standard body |
| What to do | 1. Create `backend/apps/recognition_api/dependencies/metrics_access_dependency.py`.<br>2. Write: `MetricsAccessDependency`: `require_internal`.<br>3. Rule from the LLD: Thin: one call to `InternalNetworkPolicy.is_internal`; refusal is `FORBIDDEN` in the standard body.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-001-BE-10 (the story's tests are written first); ST-API08-001-BE-05 |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-001-BE-10 (`backend/tests/api/test_health_metrics_contract.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: answer classes SERVICE_UNAVAILABLE, UNAUTHORIZED / FORBIDDEN each have a test (S01, S02 in `test_health_metrics_contract.py`). Other prevention rows (credential form, late call at sign-out, front-end date rule): not applicable, no screen and no sign-out in this card. |

### ST-API08-001-BE-07 MetricsAccessDependency (metrics_access_dependency.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/dependencies/metrics_access_dependency.py` - New |
| Classes and methods | `MetricsAccessDependency`: `require_internal`. Same thin class for the console API |
| What to do | 1. Create `backend/apps/admin_api/dependencies/metrics_access_dependency.py`.<br>2. Write: `MetricsAccessDependency`: `require_internal`.<br>3. Rule from the LLD: Same thin class for the console API.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-001-BE-10 (the story's tests are written first); ST-API08-001-BE-06 |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-001-BE-10 (`backend/tests/api/test_health_metrics_contract.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: answer classes SERVICE_UNAVAILABLE, UNAUTHORIZED / FORBIDDEN each have a test (S01, S02 in `test_health_metrics_contract.py`). Other prevention rows (credential form, late call at sign-out, front-end date rule): not applicable, no screen and no sign-out in this card. |

### ST-API08-001-BE-08 Tests TestInternalNetworkPolicy

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/access/policies/test_internal_network_policy.py` - New |
| Classes and methods | `TestInternalNetworkPolicy`: `test_inside_and_outside_addresses` |
| What to do | 1. Create `backend/libs/access/policies/test_internal_network_policy.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_inside_and_outside_addresses`: inside and outside addresses.<br>3. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-001-BE-10 (the story's tests are written first) |
| Test first | Supporting test: carries the story and its criteria. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-001-BE-09 Tests TestProbeRoutes

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_probe_routes.py` - New |
| Classes and methods | `TestProbeRoutes`: `test_metrics_refused_outside_platform_network`, `test_live_and_ready_return_status_only`, `test_failure_body_is_standard_without_stack_or_setting` |
| What to do | 1. Create `backend/tests/security/test_probe_routes.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_metrics_refused_outside_platform_network`: metrics refused outside platform network.<br>3. Write `test_live_and_ready_return_status_only`: live and ready return status only.<br>4. Write `test_failure_body_is_standard_without_stack_or_setting`: failure body is standard without stack or setting.<br>5. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-001-BE-10 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API08-001-S01, TC-API08-001-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 / file table row of this card |
| OWASP | A05 · AC-SEC-API-08-17 · Any start-up or call failure gives the standard failure body without stack, path, setting or secret |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); the security test `S02` (TC-API08-001-S02) of `AC-SEC-API-08-17` passes, and `@owasp A05 AC-SEC-API-08-17` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-001-BE-10 Tests TestHealthMetricsContract

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_health_metrics_contract.py` - New |
| Classes and methods | `TestHealthMetricsContract`: `test_live_always_answers`, `test_ready_503_when_dependency_down`, `test_metrics_prometheus_format` |
| What to do | 1. Create `backend/tests/api/test_health_metrics_contract.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_live_always_answers`: live always answers.<br>3. Write `test_ready_503_when_dependency_down`: ready 503 when dependency down.<br>4. Write `test_metrics_prometheus_format`: metrics prometheus format.<br>5. This is the test-pack card of the story: record every test case id of section 2 here (S01, S02) as a placeholder, so each other card starts from it.<br>6. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API08-001-S01, TC-API08-001-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API08-001-BE-01 | supports the story | - | `backend/apps/recognition_api/routers/health/health_router.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.1 |
| ST-API08-001-BE-02 | supports the story | - | `backend/apps/admin_api/routers/health/health_router.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.1 |
| ST-API08-001-BE-03 | AC-API08-001-01 | S01 | `backend/libs/observability/services/health_service.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.1 |
| ST-API08-001-BE-04 | supports the story | - | `backend/libs/observability/services/metrics_service.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.1 |
| ST-API08-001-BE-05 | AC-API08-001-01 | S01 | `backend/libs/access/policies/internal_network_policy.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.1 |
| ST-API08-001-BE-06 | supports the story | - | `backend/apps/recognition_api/dependencies/metrics_access_dependency.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.1 |
| ST-API08-001-BE-07 | supports the story | - | `backend/apps/admin_api/dependencies/metrics_access_dependency.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.1 |
| ST-API08-001-BE-08 | supports the story | - | `backend/libs/access/policies/test_internal_network_policy.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.1 |
| ST-API08-001-BE-09 | AC-API08-001-02 | S01, S02 | `backend/tests/security/test_probe_routes.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.1 |
| ST-API08-001-BE-10 | AC-API08-001-01, AC-API08-001-02 | S01, S02 | `backend/tests/api/test_health_metrics_contract.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.1 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API08-001-BE-10, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-001-01 | TBD-API08-B09: guard of `/metrics` (Appendix B B-09) | Stand-in: Platform network only. Resolved when: Confirmed in this LLD review. | Open |
| OP-001-02 | ST-API08-001-BE-04: LLD says `MetricsService` file is created by EPIC-API-06 US-API06-003; DR-10 gives `MetricsService` to EPIC-SEC-01 (the route stays with EPIC-API-06). | {blue}Write the register value (DR-10); LLD v0.2 folds it in.{/blue} | Open |
| OP-001-03 | ST-API08-001-BE-04: LLD says `MetricsService` comes from EPIC-API-06; DR-10 gives it to EPIC-SEC-01. | {blue}Write the register value (DR-10); LLD v0.2 folds it in.{/blue} | Open |
| OP-001-04 | ST-API08-001-BE-04: DR-10 adds a duty to this card: `MetricsService` is owned by EPIC-SEC-01; this card only adds the guard call, no new counter class. | {blue}Built as written in the card; LLD v0.2 folds it in.{/blue} | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
