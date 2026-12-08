# LLD EPIC-API-09 Non-functional requirements and acceptance (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose, scope, status

This LLD designs the part of FDAPI that makes the promise 'how well it works and how ABC will accept it' (module M012; FR-042, FR-044, FR-045): size and rate limits on every call, the bounded image pool, the safety checks around keys and tenants, and the acceptance runs (functional, recognition and spoof evaluation, load and spike, security, environments). The controls themselves are built once in EPIC-SEC-01; this epic adds the few classes only it needs and, above all, the test and report code that proves them. API-only: no screen, no front-end file. FR-043 (accuracy and speed dashboard) is EPIC-TEN-10. The security run is Deepmindz's own test, not an independent penetration test and not a certification (Q-018).

| Item | Count or value |
|---|---|
| Stories | 19 (BE, INT; ids in section 6.Z) |
| Contracts | 1 (1 owned here, 0 reference-only, owned by another epic) |
| Screens | 0 (API-only epic; no front-end slice, no HF page) |
| Slices | 19 (plus the foundation list 6.0) |
| Files in the slice tables | 85 |
| Classes (distinct names) | 79 |
| Reserved sub-tasks | 85 |
| Security criteria (AC-SEC) | 18 |
| Epic | v0.1 (5 Dec 2026) |
| Stories | v0.1 (5 Dec 2026) |
| HLD | v0.9 and annexes C, D, F, G |
| Secure coding baseline | v0.1 (`docs/foundation/SECURITY-BASELINE-v0.1.md`) |
| Project Structure | v0.2 |
| Platform security LLD | EPIC-SEC-01 (written in parallel; platform classes are cited by the names of its section 9c) |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

**Scope.** In: slices 6.1 to 6.19. Out: building the shared security controls (EPIC-SEC-01), administrator sign-in (EPIC-LGN-01), the accuracy dashboard (EPIC-TEN-10), hosting set-up (EPIC-API-08), an independent penetration test and any certification.

**Conventions used in this document.** A router or guard is a module of functions, not a class; this LLD writes it as a class name (for example `FacesRouter`) and its route function as the method, because the security table needs `Class.method`. Test classes follow the pytest style (`TestX.test_y`). `J` is the letter of a back-end unit test (pytest); a `Jest unit` of the story test plans is read as pytest unit. Platform method names (for example `RolePermissionPolicy.is_allowed`) are suggestions until the EPIC-SEC-01 LLD fixes them.

## 2. Approach in plain words

- **Reuse first.** The skeleton has empty `tests/{api,e2e,security,load,accuracy}` folders (each with `.gitkeep`), `tests/data/seed_test_data.py` with its test-or-staging guard, and `libs/*/__init__.py` doors only. Rate limiting, body-size middleware, key verification, the tenant filter, the log filter and the scan gates are EPIC-SEC-01 classes, reused by name.
- **Few product classes, many proofs.** Only four product classes are new here (`InferencePoolService`, `UploadSizeGuard`, `ImageDownscaleService`, `AllowanceUnitPolicy`) plus three small policies and a payload exception. The rest of the epic is test, report and pipeline code.
- **One owner per contract.** C-API09-01 (the limits on every call) is owned here; it is a behaviour, not a route.
- **Targets are targets until measured.** Reports state the figure, the conditions and 'target' or 'measured'. A GPU figure not measured says 'not measured'.
- **Same tests, any environment.** The same suites run on local, staging, production cloud and on-premise; only data and figures differ (TBD-API09-B15 is open for on-premise acceptance).
- **Assume, never block.** The load tool, who supplies pictures, the spike value and the pass rule each get a stand-in and a named place to change (section 8.3).
- **Small classes.** No class passes 250 lines or 30 lines per method.

## 3. Reuse and change register

Action: keep, extend, replace, new. A file is called existing only when it was seen in the skeleton on 5 Dec 2026.

| Item | Platform or domain | Action | Where (real path) | Note |
|---|---|---|---|---|
| tests/{api,e2e,security,load,accuracy} | Tests | keep (folders), new files | backend/tests/ | Each folder holds `.gitkeep` only |
| tests/data/seed_test_data.py, datasets.json | Tests | keep | backend/tests/data/ | Guard allows `test` and `staging` only; used by the environment tests |
| BodySizeMiddleware | Platform (EPIC-SEC-01) | extend | backend/apps/recognition_api/middleware/body_size_middleware.py | Decompressed cap and 413 only |
| RateLimitService, KeyCacheService, KeyVerificationService, ApiKeyAuthenticationService, TenantScopeService, LogMaskingService, AccountLockPolicy, SignInService, MfaService, Pipeline gates | Platform (EPIC-SEC-01, EPIC-TEN-05, EPIC-LGN-01) | reuse, unchanged | see 6.0 | Proved here, not rebuilt |
| InferencePoolService, ServiceBusyException | Technical | new | backend/libs/ml_runtime/{services,errors}/ | The epic says 'existing (POC)'; not in this skeleton |
| UploadSizeGuard, ImageDownscaleService, PayloadTooLargeException | Technical / base | new | backend/libs/ml_runtime/services/, backend/libs/common/errors/ | Epic-specific |
| MetricsService (label `instance`) | Technical | extend (file created by EPIC-API-06) | backend/libs/observability/services/ | One label |
| RefusalAlertPolicy | Technical | new | backend/libs/observability/policies/ | Epic-specific |
| AllowanceUnitPolicy | Domain | new | backend/libs/usage/policies/ | {blue}Suggested{/blue} switch for TBD-API09-B01 |
| ReleaseGatePolicy, EnvironmentPolicy | Technical (`libs/deployment`, created by EPIC-API-08) | new | backend/libs/deployment/policies/ | Epic-specific |
| ReleaseGateCommand | Apps | new | backend/apps/control_panel/commands/ | Folder holds `.gitkeep` only |
| vector search repository, usage counter, limits service | Domain (EPIC-API-02, PLT-02) | reuse | see 6.0 | Measured and proved only |
| Load scripts (Locust), index growth run, throughput run | Tests | new | backend/tests/load/ | Tool named: Locust (suggested) |
| Evaluation runner | Tests | new | backend/tests/accuracy/ | Existing accuracy files of EPIC-API-02 are separate |
| Security helpers (resource catalogue, route inventory, log scanner) and report writer | Tests | new | backend/tests/security/, backend/tests/support/ | New `support` folder |
| environments.yml, alert rules, compliance answer | Delivery / documents | new | deploy/environments/, deploy/monitoring/, docs/acceptance/ | Top-level folders (see EPIC-API-08 design question Q1) |

## 4. Architecture

Product classes sit in the request path (limits, pool, search). Everything else sits around it: test runners, reports, and the release gate.

**Request path and what this epic adds**

```mermaid
flowchart LR
    C[Caller] --> M[BodySizeMiddleware 413 and gzip cap]
    M --> R[RateLimitService 429, EPIC-SEC-01]
    R --> A[Key and tenant guards, EPIC-SEC-01]
    A --> L[LimitsService allowance, EPIC-PLT-02]
    L --> G[UploadSizeGuard and ImageDownscaleService]
    G --> P[InferencePoolService bounded pool]
    P --> V[Vector search, EPIC-API-02]
    V --> DB[(PostgreSQL + pgvector)]
    P --> OUT[Reply or 429 / 503 in standard body]
```

**Acceptance runs and stored reports**

```mermaid
flowchart TB
    RC[Release candidate] --> GATE[ReleaseGateCommand: scans, checklist, boundary test]
    GATE --> FUN[TestFunctionalApiGroups]
    GATE --> EVA[EvaluationRunner on ABC pictures]
    GATE --> LOAD[Locust: ramp, 30 min hold, spike]
    GATE --> SEC[Security run and RouteInventory]
    FUN --> W[AcceptanceReportWriter]
    EVA --> W
    LOAD --> W
    SEC --> W
    W --> ST[(docs/releases/R/acceptance)]
    EVA -. shown by .-> TEN10[EPIC-TEN-10 dashboard]
```

**Front-end folders.** None. No file is added under `frontend/src`; the evaluation results are displayed by EPIC-TEN-10.

## 5. Data

No new table. Usage counters, `api_keys`, tenant tables and the vector index are read through other epics' repositories; evaluation tables (`evaluation_runs`, `evaluation_results`, `evaluation_points`, migration 0007) belong to EPIC-TEN-10. The acceptance report store is a folder of files, not a table.

| Story | Reads | Writes | Entities (from the story) |
|---|---|---|---|
| US-API09-001 | Redis counters per key and minute | Redis counters (EPIC-SEC-01 service) | Redis counters per key and minute |
| US-API09-002 | - | - | None |
| US-API09-003 | metrics | metrics | None |
| US-API09-004 | vector index (test copies) | synthetic templates in the test database | Vector index |
| US-API09-005 | usage counters, tenant status | - | Usage counters |
| US-API09-006 | `api_keys` (hash), key cache | - | `api_keys` (hash); Key cache |
| US-API09-007 | `api_keys` (scope, test or live) | - | `api_keys` (scope, test or live) |
| US-API09-008 | refusal counters | - | None |
| US-API09-009 | every tenant table (tests) | - | Every tenant table |
| US-API09-010 | logs of a run | - | None |
| US-API09-011 | sign-in routes | - | None |
| US-API09-012 | scan and test reports | release report | Release reports |
| US-API09-013 | environment data | - | None |
| US-API09-014 | all API groups | pass report | None |
| US-API09-015 | ABC pictures (deleted after the run) | evaluation report | None (pictures deleted) |
| US-API09-016 | - | load report | None |
| US-API09-017 | - | throughput report | None |
| US-API09-018 | OpenAPI route list | security report | None of its own; it reads or writes through the shared repositories. |
| US-API09-019 | reports | acceptance report store | Acceptance report store |

## 6. Slices

### 6.0 Foundation (shared, thin)

Platform items used by many slices. They are built by EPIC-SEC-01 or the epic named; this epic reuses them by the names of the EPIC-SEC-01 section 9c until its LLD is published. No sub-task is reserved here for them.

| Shared item | Comes from | Used by slices | Action here |
|---|---|---|---|
| `RateLimitService`, `KeyCacheService` | EPIC-SEC-01, EPIC-TEN-05 | 6.1, 6.6 | Reuse |
| `KeyVerificationService`, `ApiKeyAuthenticationService`, `KeyService` | EPIC-SEC-01, EPIC-TEN-05 | 6.6, 6.7 | Reuse |
| `TenantScopeService`, row-level security | EPIC-SEC-01 | 6.4, 6.9 | Reuse |
| `LogMaskingService`, `ErrorPresenter` | EPIC-SEC-01 | 6.1, 6.10 | Reuse |
| `SignInService`, `MfaService`, `AccountLockPolicy` | EPIC-SEC-01, EPIC-LGN-01 | 6.11 | Reuse (checked from outside) |
| Pipeline gates and `Jenkinsfile` | EPIC-SEC-01 | 6.12 | Reuse; stage added in 6.12 |
| `LimitsService`, `UsageCounterService` | EPIC-PLT-02 | 6.5 | Reuse |
| `DatabaseVectorSearchRepository` (vector search repository) | EPIC-API-02 | 6.4 | Reuse |
| `HealthService`, `MetricsService` | EPIC-API-06 | 6.2, 6.3 | Reuse; one label added |
| `LimitSettings`, settings loader, environments, on-premise package | EPIC-API-08 | 6.1, 6.2, 6.13, 6.17 | Reuse |
| `ImageDecoderService`, `PhotoBufferService` | EPIC-API-07 | 6.1, 6.2 | Reuse |

### 6.1 Request size and rate limits on every call

Contract C-API09-01 is a behaviour of every `/v1/**` and `/admin/v1/**` call, not a route: size caps, 413, downscale, rate limit with its headers and 429. The rate limiter and the body-size middleware are platform classes of EPIC-SEC-01 and are reused; this epic adds the decompressed-size cap, the 413 reason, the downscale and the per-key proof. The 413 reason code and whether 12 MB is per image or per request are open (TBD-API09-B05).

**Layer:** Back end: `recognition_api` middleware, `libs/ml_runtime`, `libs/common`. **Stories:** US-API09-001.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/recognition_api/middleware/body_size_middleware.py` | extend (file is created by EPIC-SEC-01 US-SEC01-011; this epic adds the decompressed cap and the 413 mapping) | `BodySizeMiddleware`: `dispatch`, `_read_with_cap`. Stops reading a gzip body at the decompressed limit ({blue}suggested{/blue}, AC-SEC-API-09-09); body over 50 MB compressed gives 413 with nothing processed | US-API09-001 | C-API09-01 | ST-API09-001-BE-01 |
| `backend/libs/common/errors/payload_too_large_exception.py` | new | `PayloadTooLargeException`. HTTP 413; reason code name is {blue}suggested{/blue} `PAYLOAD_TOO_LARGE` (Annex D.5 lists none: TBD-API09-B05) | US-API09-001 | C-API09-01 | ST-API09-001-BE-02 |
| `backend/libs/ml_runtime/services/upload_size_guard_service.py` | new (skeleton: `libs/ml_runtime/__init__.py` only) | `UploadSizeGuard`: `check_image`. Image over 12 MB gives `PayloadTooLargeException`; then calls the downscale | US-API09-001 | C-API09-01 | ST-API09-001-BE-03 |
| `backend/libs/ml_runtime/services/image_downscale_service.py` | new | `ImageDownscaleService`: `downscale`. Longest side over 1280 px is reduced to 1280 before use; runs in the bounded pool | US-API09-001 | C-API09-01 | ST-API09-001-BE-04 |
| `backend/libs/cache/services/rate_limit_service.py` | reuse (file is created by EPIC-SEC-01; counter key per key id and minute; not changed here, only proved) | `RateLimitService`: `check`. Reuse; headers `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `Retry-After` | US-API09-001 | C-API09-01 | ST-API09-001-BE-05 |
| `backend/libs/ml_runtime/services/test_upload_size_guard_service.py` | new | `TestUploadSizeGuard`: `test_over_12mb_refused`, `test_1280_downscale`, `test_small_image_untouched` | US-API09-001 | C-API09-01 | ST-API09-001-BE-06 |
| `backend/tests/api/test_limits_headers.py` | new | `TestLimitsHeaders`: `test_413_nothing_processed`, `test_downscaled_result_normal`, `test_429_with_retry_after_and_headers`; `TestContractEveryCall`: `test_c_api09_01_limits_on_every_route` | US-API09-001 | C-API09-01 | ST-API09-001-BE-07 |
| `backend/tests/security/test_size_and_rate_limits.py` | new | `TestSizeAndRateLimits`: `test_gzip_bomb_stops_at_decompressed_limit`, `test_one_key_flood_does_not_slow_other_key`, `test_refusals_use_standard_body` | US-API09-001 | C-API09-01 | ST-API09-001-BE-08 |


**Steps of `BodySizeMiddleware.dispatch`**

| # | Step | Depends on |
|---|---|---|
| 1 | Read `Content-Length`; over the 50 MB limit gives 413 at once (control A04). | LimitSettings (EPIC-API-08) |
| 2 | `_read_with_cap`: stream the body; for a gzip body count decompressed bytes and stop at the decompressed limit (control A04, blue). | gzip stream |
| 3 | Hand the body to the route; images pass `UploadSizeGuard.check_image` later in the pipeline. | UploadSizeGuard.check_image |
| 4 | Every refusal is the standard failure body without stack, path or library name (control A05). | ErrorPresenter.present (EPIC-SEC-01) |


**Steps of `UploadSizeGuard.check_image`**

| # | Step | Depends on |
|---|---|---|
| 1 | Refuse an image over 12 MB (per image; TBD-API09-B05) with `PayloadTooLargeException`. | LimitSettings |
| 2 | Downscale when the longest side is over 1280 px. | ImageDownscaleService.downscale |
| 3 | Return the image to the decoder; no copy is written (EPIC-API-07). | ImageDecoderService.decode_in_memory |


**Sequence: one call through the limits**

```mermaid
sequenceDiagram
    participant C as Caller with key
    participant M as BodySizeMiddleware
    participant R as RateLimitService (EPIC-SEC-01)
    participant G as UploadSizeGuard
    participant P as InferencePoolService
    C->>M: POST with image
    M->>M: body within 50 MB, decompressed within cap
    M->>R: count for this key and minute
    R-->>M: allowed (headers) or 429 with Retry-After
    M->>G: check_image
    G->>G: 12 MB check, downscale to 1280 px
    G->>P: submit heavy work
    P-->>C: result, or 429 or 503 when the pool is full
```

### 6.2 Heavy image work does not block other requests

One bounded pool owns all heavy image work (rule B16). When the pool and its small waiting line are full the call is refused with 429 or 503 in the standard body; the health calls never go through the pool, so they still answer.

**Layer:** Back end, `libs/ml_runtime` (technical). **Stories:** US-API09-002.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/ml_runtime/services/inference_pool_service.py` | new (the epic says 'existing (POC)'; the skeleton has the library door only) | `InferencePoolService`: `submit`, `queue_depth`, `_reject_when_full`. Fixed worker count from `LimitSettings` (default: cores minus one) and a bounded waiting line | US-API09-002 | - | ST-API09-002-BE-01 |
| `backend/libs/ml_runtime/errors/service_busy_exception.py` | new | `ServiceBusyException`. Answer 429 `RATE_LIMITED` when one key fills the line, 503 `SERVICE_UNAVAILABLE` when the service as a whole is full | US-API09-002 | - | ST-API09-002-BE-02 |
| `backend/libs/ml_runtime/services/test_inference_pool_service.py` | new | `TestInferencePoolService`: `test_excess_refused_not_queued_forever` | US-API09-002 | - | ST-API09-002-BE-03 |
| `backend/tests/api/test_pool_non_blocking.py` | new | `TestPoolNonBlocking`: `test_light_request_answers_during_heavy_load` | US-API09-002 | - | ST-API09-002-BE-04 |
| `backend/tests/security/test_pool_exhaustion.py` | new | `TestPoolExhaustion`: `test_many_large_requests_refused_service_stays_up_health_answers` | US-API09-002 | - | ST-API09-002-BE-05 |


**Steps of `InferencePoolService.submit`**

| # | Step | Depends on |
|---|---|---|
| 1 | If running plus waiting is at the limit, `_reject_when_full` raises `ServiceBusyException` (control A04). | LimitSettings |
| 2 | Otherwise put the job in the waiting line and return a future. | thread pool owned by `ml_runtime` |
| 3 | The caller awaits with a time-out; on time-out the job is dropped and its buffers cleared (EPIC-API-07). | PhotoBufferService.hold |

### 6.3 No session state on a server; instances can be added

Scale-out is proved, not built here: the instance label on the stage timings lets the report show which instance served a call, and two tests prove that stopping one instance changes nothing for the caller.

**Layer:** Back end `libs/observability` and tests. **Stories:** US-API09-003.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/observability/services/metrics_service.py` | extend (file is created by EPIC-API-06 US-API06-003; this epic adds the label `instance`) | `MetricsService`: `observe_stage`. Latency per stage, errors, queue length, spoof counters, labelled by instance | US-API09-003 | - | ST-API09-003-BE-01 |
| `backend/libs/observability/services/test_metrics_instance_label.py` | new | `TestMetricsInstanceLabel`: `test_stage_timing_carries_instance`, `test_no_user_label` | US-API09-003 | - | ST-API09-003-BE-02 |
| `backend/tests/api/test_instance_stop_between_requests.py` | new | `TestInstanceStopBetweenRequests`: `test_next_request_succeeds_on_other_instance` | US-API09-003 | - | ST-API09-003-BE-03 |
| `backend/tests/e2e/test_scale_out_report.py` | new | `TestScaleOutReport`: `test_throughput_rises_latency_falls_when_instances_added`. Uses the scaling set-up of EPIC-API-08 (slice 6.6) and the load profile of slice 6.16 | US-API09-003 | - | ST-API09-003-IN-01 |

### 6.4 Search stays fast as employees grow and never crosses tenants

The vector search repository and the choice of index or exact scan belong to EPIC-API-02 (story 004). This epic measures it at 10,000, 100,000 and 1,000,000 templates and proves that no candidate of another tenant ever returns.

**Layer:** Tests and one helper over `libs/recognition`. **Stories:** US-API09-004.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/tests/load/index_growth_run.py` | new (folder holds `.gitkeep` only) | `IndexGrowthRun`: `execute`, `recall_against_exact_scan`. Loads synthetic templates, runs 1:N searches with tenant and group filters, writes figures | US-API09-004 | - | ST-API09-004-BE-01 |
| `backend/tests/load/test_index_growth_run.py` | new | `TestIndexGrowthRun`: `test_recall_calculation` | US-API09-004 | - | ST-API09-004-BE-02 |
| `backend/tests/api/test_search_small_group.py` | new | `TestSearchSmallGroup`: `test_small_group_keeps_recall` | US-API09-004 | - | ST-API09-004-BE-03 |
| `backend/tests/security/test_search_tenant_boundary.py` | new | `TestSearchTenantBoundary`: `test_no_candidate_of_other_tenant_with_small_or_no_group_filter` | US-API09-004 | - | ST-API09-004-BE-04 |

### 6.5 Monthly allowance and suspended tenants are refused cleanly

Allowance counting and the refusals (`ALLOWANCE_EXCEEDED`, `TENANT_SUSPENDED`) are built by EPIC-PLT-02 (US-PLT02-006) and EPIC-API-02. This epic adds one switch for the open unit of the 300,000 (checks or photos; TBD-API09-B01) and proves the clean refusal.

**Layer:** Back end `libs/usage` policy and tests. **Stories:** US-API09-005.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/usage/policies/allowance_unit_policy.py` | new | `AllowanceUnitPolicy`: `count_for_check`. Returns 1 when the unit is checks, the photo count when it is photos; setting `ALLOWANCE_UNIT` (stand-in default `checks`) | US-API09-005 | - | ST-API09-005-BE-01 |
| `backend/libs/usage/policies/test_allowance_unit_policy.py` | new | `TestAllowanceUnitPolicy`: `test_checks_unit`, `test_photos_unit` | US-API09-005 | - | ST-API09-005-BE-02 |
| `backend/tests/api/test_allowance_refusal.py` | new | `TestAllowanceRefusal`: `test_no_refusal_before_allowance_reached_for_10000_a_day` | US-API09-005 | - | ST-API09-005-BE-03 |
| `backend/tests/security/test_allowance_and_suspension.py` | new | `TestAllowanceAndSuspension`: `test_over_allowance_or_suspended_refused_with_standard_body_and_no_partial_result`. Calls `LimitsService.check_allowance` through the public routes | US-API09-005 | - | ST-API09-005-BE-04 |

### 6.6 Revoked keys stop at once; keys are stored as hashes

`KeyService` and `KeyVerificationService` are built by EPIC-SEC-01 and EPIC-TEN-05. This epic proves that revocation drops the cache entry at once and that no entry lives past 60 seconds.

**Layer:** Tests over platform classes. **Stories:** US-API09-006.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/cache/services/test_key_cache_life.py` | new | `TestKeyCacheLife`: `test_entry_never_lives_beyond_60_seconds` | US-API09-006 | - | ST-API09-006-BE-01 |
| `backend/tests/api/test_revoked_key.py` | new | `TestRevokedKey`: `test_revoked_key_unauthorized_at_once` | US-API09-006 | - | ST-API09-006-BE-02 |
| `backend/tests/security/test_key_revocation_and_hash.py` | new | `TestKeyRevocationAndHash`: `test_secret_absent_from_database_and_replies_after_create` | US-API09-006 | - | ST-API09-006-BE-03 |

### 6.7 Key scope and test keys are enforced

A device-scope key cannot call an administrator-scope route; a sandbox key (`sk_test_...`) never reaches live data and a live key (`sk_live_...`) does not work in the sandbox. The checks are in `KeyVerificationService` and `ApiKeyAuthenticationService`; no class is added here.

**Layer:** Tests over platform classes. **Stories:** US-API09-007.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/api_keys/services/test_key_scope_check.py` | new | `TestKeyScopeCheck`: `test_device_scope_refused_on_admin_route` | US-API09-007 | - | ST-API09-007-BE-01 |
| `backend/tests/api/test_key_scope_and_sandbox.py` | new | `TestKeyScopeAndSandbox`: `test_scope_and_sandbox_over_routes` | US-API09-007 | - | ST-API09-007-BE-02 |
| `backend/tests/security/test_key_scope_and_sandbox_security.py` | new | `TestKeyScopeAndSandboxSecurity`: `test_device_key_on_key_management_forbidden_and_logged`, `test_test_key_never_reaches_live_data` | US-API09-007 | - | ST-API09-007-BE-03 |

### 6.8 Alert on repeated refusals

A rule decides when repeated refusals are an alert and a monitoring rule file tells the named owner. The counters come from the guards of EPIC-SEC-01.

**Layer:** Back end `libs/observability` policy and monitoring rule. **Stories:** US-API09-008.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/observability/policies/refusal_alert_policy.py` | new | `RefusalAlertPolicy`: `should_alert`. `should_alert(count, window_seconds, threshold)`; threshold and owner from settings (stated threshold is open: section 11) | US-API09-008 | - | ST-API09-008-BE-01 |
| `deploy/monitoring/alert_rules.yml` | new | Prometheus rule: refusals above the threshold in the window notify the named owner | US-API09-008 | - | ST-API09-008-BE-02 |
| `backend/libs/observability/policies/test_refusal_alert_policy.py` | new | `TestRefusalAlertPolicy`: `test_above_threshold_alerts`, `test_below_does_not` | US-API09-008 | - | ST-API09-008-BE-03 |
| `backend/tests/security/test_refusal_alert.py` | new | `TestRefusalAlert`: `test_repeated_failed_key_use_sends_alert_to_owner` | US-API09-008 | - | ST-API09-008-BE-04 |

### 6.9 Every query is limited to the key's tenant: one negative test per resource

The tenant filter is `TenantScopeService` of EPIC-SEC-01. This epic builds the list of resources and the loop that tries to read, change and delete another tenant's item by changing an id, so a new resource without a negative test fails the build.

**Layer:** Tests and a resource catalogue. **Stories:** US-API09-009.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/tests/security/resource_catalog_util.py` | new | `ResourceCatalog`: `resources`, `uncovered`. Builds the list from the generated OpenAPI file and `resources.json`; `uncovered` lists a resource with no negative test | US-API09-009 | - | ST-API09-009-BE-01 |
| `backend/tests/security/resources.json` | new | Resource names (employees, keys, logs, figures, sites, groups, policy, users, reports) with their read, change and delete routes | US-API09-009 | - | ST-API09-009-BE-02 |
| `backend/tests/security/test_tenant_boundary_all_resources.py` | new | `TestTenantBoundary`: `test_each_resource_read_change_delete_refused_across_tenants`, `test_every_resource_has_a_negative_test` | US-API09-009 | - | ST-API09-009-BE-03 |
| `backend/tests/security/test_resource_catalog_util.py` | new | `TestResourceCatalog`: `test_uncovered_resource_reported` | US-API09-009 | - | ST-API09-009-BE-04 |
| `backend/tests/api/test_tenant_from_key_only.py` | new | `TestTenantFromKeyOnly`: `test_tenant_never_read_from_request` | US-API09-009 | - | ST-API09-009-BE-05 |

### 6.10 Encryption, memory-only photos and clean logs are proved

The privacy rules are built in EPIC-API-07 and the settings in EPIC-API-08. This slice runs their proof tests as one acceptance set and scans the logs of a full test run (TBD-API09-B04: minimum TLS version, same point as EPIC-API-07 B-02).

**Layer:** Tests. **Stories:** US-API09-010.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/tests/security/log_scan_util.py` | new | `LogScanner`: `scan`. Finds key, secret, image or template patterns in the logs of a run | US-API09-010 | - | ST-API09-010-BE-01 |
| `backend/tests/security/test_log_scan_util.py` | new | `TestLogScanner`: `test_detects_key_pattern`, `test_ignores_clean_line` | US-API09-010 | - | ST-API09-010-BE-02 |
| `backend/tests/security/test_acceptance_log_scan.py` | new | `TestAcceptanceLogScan`: `test_logs_of_full_run_hold_no_key_image_template_secret`. Calls `LogMaskingService.filter` (EPIC-SEC-01) in a negative test | US-API09-010 | - | ST-API09-010-BE-03 |
| `backend/tests/api/test_acceptance_privacy_proofs.py` | new | `TestAcceptancePrivacyProofs`: `test_tls_and_storage_settings_match_decision`, `test_memory_only_proofs_of_api07_pass` | US-API09-010 | - | ST-API09-010-BE-04 |

### 6.11 Administrator second factor and sign-in limits

FR-044.4 is built in EPIC-LGN-01 and EPIC-SEC-01 (`SignInService`, `MfaService`, `AccountLockPolicy`). This slice only checks it from outside. The wording about recovery codes is open (TBD-API09-B14: the HLD says backup codes, the decision says none in Phase 1).

**Layer:** Integration tests over EPIC-LGN-01. **Stories:** US-API09-011.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/tests/security/test_admin_signin_limits.py` | new | `TestAdminSignInLimits`: `test_five_wrong_signins_lock_and_message_does_not_reveal_account` | US-API09-011 | - | ST-API09-011-IN-01 |
| `backend/tests/e2e/test_admin_second_factor.py` | new | `TestAdminSecondFactor`: `test_right_password_without_valid_code_creates_no_session` | US-API09-011 | - | ST-API09-011-IN-02 |
| `backend/tests/api/test_signin_rate_limit.py` | new | `TestSigninRateLimit`: `test_repeated_signin_calls_limited` | US-API09-011 | - | ST-API09-011-IN-03 |

### 6.12 Release security gates

The scans and the bill of materials are gates of EPIC-SEC-01. This epic adds the rule that stops a release (critical or high finding with a fix), the stored report, and the mapping of the OWASP API checklist to the baseline controls (TBD-API09-B07). `libs/deployment` is created by EPIC-API-08 (US-API08-008); if this slice is built first, only `__init__.py` is created and EPIC-API-08 takes it over.

**Layer:** Delivery and `libs/deployment` policy. **Stories:** US-API09-012.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/deployment/policies/release_gate_policy.py` | new | `ReleaseGatePolicy`: `decide`. `decide(findings)` returns stop or pass; critical or high with a fix stops; a missing report stops | US-API09-012 | - | ST-API09-012-BE-01 |
| `backend/apps/control_panel/commands/release_gate_command.py` | new | `ReleaseGateCommand`: `run`. Reads the container scan, dependency audit, API checklist and boundary-test reports; stores the summary (slice 6.19) | US-API09-012 | - | ST-API09-012-BE-02 |
| `backend/tests/security/api_checklist_map.json` | new | Maps each item of the API checklist to a control of the secure coding baseline; no compliance claim | US-API09-012 | - | ST-API09-012-BE-03 |
| `Jenkinsfile` | extend (file is created by EPIC-SEC-01 'Pipeline gates'; this epic adds the stage `release-gate`) | Stand-in until the file exists: the stage is a script step that calls `ReleaseGateCommand` | US-API09-012 | - | ST-API09-012-BE-04 |
| `backend/libs/deployment/policies/test_release_gate_policy.py` | new | `TestReleaseGatePolicy`: `test_critical_with_fix_stops`, `test_missing_report_stops`, `test_clean_passes` | US-API09-012 | - | ST-API09-012-BE-05 |
| `backend/tests/api/test_release_gate_reports.py` | new | `TestReleaseGateReports`: `test_all_four_reports_stored` | US-API09-012 | - | ST-API09-012-BE-06 |
| `backend/tests/security/test_release_gate_stops.py` | new | `TestReleaseGateStops`: `test_build_with_critical_finding_with_fix_is_stopped`, `test_bill_of_materials_exists_per_release` | US-API09-012 | - | ST-API09-012-BE-07 |


**Steps of `ReleaseGatePolicy.decide`**

| # | Step | Depends on |
|---|---|---|
| 1 | Check that the four reports exist: container scan, dependency audit, API checklist, key and tenant boundary test (control A06). | ReleaseGateCommand.run |
| 2 | Stop when any finding is critical or high and has a fix. | scan report format |
| 3 | Stop when the bill of materials of the release is missing. | Pipeline gates (EPIC-SEC-01) |
| 4 | Return `pass` with the list of accepted gaps; the command writes the summary. | AcceptanceReportWriter.write |


**Status: one release candidate**

```mermaid
stateDiagram-v2
    [*] --> Candidate
    Candidate --> Gated: build, scans, bill of materials
    Gated --> Stopped: critical or high finding with a fix, or a report missing
    Gated --> Testing: gate passed
    Testing --> Accepted: functional, evaluation, load, security reports meet targets
    Testing --> GapAccepted: a target missed and the gap accepted in writing
    Testing --> Stopped: a target missed and not accepted
    Accepted --> Promoted
    GapAccepted --> Promoted
    Stopped --> [*]
    Promoted --> [*]
```

### 6.13 Environments start from one release and hold no live data

The four environments of FR-045.1 are listed in one file mapped to the HLD 7.7 names (TBD-API09-B03). A policy keeps live keys and live tenants out of the test environments.

**Layer:** Delivery file, policy and tests. **Stories:** US-API09-013.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `deploy/environments/environments.yml` | new | `local`, `staging` (HLD Test/UAT; preview on Railway for demos), `production-cloud` (CPU or GPU), `onprem`; each with its data rule | US-API09-013 | - | ST-API09-013-BE-01 |
| `backend/libs/deployment/policies/environment_policy.py` | new | `EnvironmentPolicy`: `assert_no_live_data`. Reads `environments.yml`; refuses a live key or a live tenant in `local` and `staging`; the guard of `tests/data/seed_test_data.py` (test or staging only) is kept | US-API09-013 | - | ST-API09-013-BE-02 |
| `backend/tests/data/seed_test_data.py` | keep (exists; its guard `guard()` already allows `test` and `staging` only) | Not changed; the new test calls it | US-API09-013 | - | ST-API09-013-IN-01 |
| `backend/libs/deployment/policies/test_environment_policy.py` | new | `TestEnvironmentPolicy`: `test_live_key_refused_in_staging`, `test_synthetic_data_allowed` | US-API09-013 | - | ST-API09-013-IN-02 |
| `backend/tests/api/test_environment_ready.py` | new | `TestEnvironmentReady`: `test_each_environment_answers_ready_from_same_release` | US-API09-013 | - | ST-API09-013-IN-03 |
| `backend/tests/e2e/test_environment_start.py` | new | `TestEnvironmentStart`: `test_four_environments_start_from_one_release` | US-API09-013 | - | ST-API09-013-IN-04 |
| `backend/tests/security/test_no_live_data_in_test_env.py` | new | `TestNoLiveDataInTestEnv`: `test_no_live_keys_or_tenants` | US-API09-013 | - | ST-API09-013-IN-05 |

### 6.14 Automated functional test run

One run exercises every API group (faces, liveness, keys, telemetry, health, console calls) and stores the pass report through `AcceptanceReportWriter` (slice 6.19).

**Layer:** Test pack. **Stories:** US-API09-014.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/tests/e2e/test_functional_api_groups.py` | new | `TestFunctionalApiGroups`: `test_every_api_group_exercised`, `test_pass_report_stored` | US-API09-014 | - | ST-API09-014-IN-01 |
| `backend/tests/api/test_functional_run_report.py` | new | `TestFunctionalRunReport`: `test_report_lists_groups_and_counts` | US-API09-014 | - | ST-API09-014-IN-02 |

### 6.15 Recognition and spoof evaluation on ABC's pictures

The runner takes ABC's labelled pictures under a signed test agreement, computes FAR, FRR, APCER, BPCER, the curves and every miss, writes the report and deletes the pictures. EPIC-TEN-10 displays the result. Who supplies the pictures and how often is open (TBD-API09-B10).

**Layer:** Accuracy scripts (tests). **Stories:** US-API09-015.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/tests/accuracy/run_evaluation.py` | new (folder holds `.gitkeep` only; `test_far_frr_apcer_bpcer.py` of EPIC-API-02 is a different file) | `EvaluationRunner`: `run`, `purge_pictures`, `_write_report`. Report holds data set, picture counts, model versions, threshold, the four figures, curves, misses, against the FR-043 targets; pictures appear in no log or report | US-API09-015 | - | ST-API09-015-IN-01 |
| `backend/tests/accuracy/test_evaluation_run.py` | new | `TestEvaluationRun`: `test_report_has_all_required_fields` | US-API09-015 | - | ST-API09-015-IN-02 |
| `backend/tests/security/test_evaluation_pictures_deleted.py` | new | `TestEvaluationPicturesDeleted`: `test_pictures_deleted_after_report_and_absent_from_logs` | US-API09-015 | - | ST-API09-015-IN-03 |
| `backend/tests/e2e/test_evaluation_on_sample_set.py` | new | `TestEvaluationOnSampleSet`: `test_run_on_synthetic_set_end_to_end` | US-API09-015 | - | ST-API09-015-IN-04 |


**Steps of `EvaluationRunner.run`**

| # | Step | Depends on |
|---|---|---|
| 1 | Check the minimum counts: 200 people with 5 or more photos, 300 or more attacks per type, 500 or more live trials (HLD 15.3). | dataset manifest |
| 2 | Run genuine and impostor trials and attack trials through the public calls. | EPIC-API-02, EPIC-API-03 |
| 3 | Compute FAR, FRR, APCER, BPCER, curves and the list of misses; compare with the FR-043 targets. | EPIC-TEN-10 target list |
| 4 | `_write_report`, then `purge_pictures` (control A02); the pictures never reach a log. | AcceptanceReportWriter.write |

### 6.16 Load test and spike

Locust is named as the load tool ({blue}suggested{/blue}; it is the file `locustfile.py` the Project Structure already lists). The profile ramps to 15 checks a second, holds 30 minutes, then jumps to the spike value (50 a second in the FRD, about 90 in the HLD: TBD-API09-B02).

**Layer:** Load scripts (tests). **Stories:** US-API09-016.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/tests/load/locustfile.py` | new (listed in Project Structure 4.2; folder holds `.gitkeep` only) | `FdapiUser`: `verify_task`, `identify_task`, `enrol_task`. Three weighted tasks over the public calls with synthetic photos | US-API09-016 | - | ST-API09-016-IN-01 |
| `backend/tests/load/load_profile.py` | new | `LoadProfile`: `ramp`, `hold`, `spike`. Stages and values from settings of the run; spike value and pass rule are open | US-API09-016 | - | ST-API09-016-IN-02 |
| `backend/tests/load/load_report_util.py` | new | `LoadReport`: `add_stage_timings`, `summarise`. p95, errors, 429 and 503 counts, instances, per-stage timings from `MetricsService` | US-API09-016 | - | ST-API09-016-IN-03 |
| `backend/tests/api/test_load_report.py` | new | `TestLoadReport`: `test_report_fields`, `test_refusals_counted_not_lost` | US-API09-016 | - | ST-API09-016-IN-04 |
| `backend/tests/e2e/test_load_run.py` | new | `TestLoadRun`: `test_15_a_second_for_30_minutes_no_server_errors_p95_under_250ms`; `TestSpikeRun`: `test_spike_records_instances_added_no_silent_loss` | US-API09-016 | - | ST-API09-016-IN-05 |

### 6.17 Throughput on one 8-core server and one T4 GPU server

Reports the measured checks a second against the targets 15 to 25 (8-core) and 40 to 60 (T4). With no GPU claim the report says 'not measured'. The pass rule is open (TBD-API09-B12; suggested: the lower end on the 8-core server).

**Layer:** Load scripts (tests). **Stories:** US-API09-017.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/tests/load/throughput_run.py` | new | `ThroughputRun`: `execute`, `verdict`. `verdict` states the figure with its conditions and 'target until measured' | US-API09-017 | - | ST-API09-017-IN-01 |
| `backend/tests/api/test_throughput_report.py` | new | `TestThroughputReport`: `test_not_measured_when_no_gpu_claim` | US-API09-017 | - | ST-API09-017-IN-02 |
| `backend/tests/e2e/test_throughput_runs.py` | new | `TestThroughputRuns`: `test_8_core_run`, `test_t4_run_when_claimed` | US-API09-017 | - | ST-API09-017-IN-03 |

### 6.18 Security test run and route inventory

The inventory compares the generated route list with a written list of public routes and requires a guard and a refusal test for every other route. The report says it is Deepmindz's own test and not an independent penetration test or a certification (Q-018). Contract C-API09-01 is used here as the list of rules to prove.

**Layer:** Tests. **Stories:** US-API09-018.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/tests/security/route_inventory_util.py` | new | `RouteInventory`: `collect`, `unguarded`, `without_refusal_test`. Reads the OpenAPI file of both apps | US-API09-018 | C-API09-01 | ST-API09-018-IN-01 |
| `backend/tests/security/public_routes.json` | new | The written public list (health probes and what the baseline names) | US-API09-018 | - | ST-API09-018-IN-02 |
| `backend/tests/security/test_route_inventory.py` | new | `TestRouteInventory`: `test_every_non_public_route_has_a_guard_and_a_refusal_test` | US-API09-018 | C-API09-01 | ST-API09-018-IN-03 |
| `backend/tests/api/test_security_run_contract.py` | new | `TestSecurityRunContract`: `test_size_rate_error_body_rules_hold` | US-API09-018 | C-API09-01 | ST-API09-018-IN-04 |
| `backend/tests/e2e/test_security_run_report.py` | new | `TestSecurityRunReport`: `test_report_states_own_test_not_independent_pentest` | US-API09-018 | - | ST-API09-018-IN-05 |

### 6.19 Keep acceptance reports and answer the compliance question

Every acceptance run ends in one stored report (date, release, environment, who ran it). The compliance answer lists what Phase 1 covers (FR-030.1) and the later-phase list (FR-030.2); it repeats the privacy pack of EPIC-API-07 and makes no claim of compliance. Whether GDPR applies is open (TBD-API09-B09).

**Layer:** Test support and documents. **Stories:** US-API09-019.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/tests/support/acceptance_report_util.py` | new (no `support` folder yet under `tests/`) | `AcceptanceReportWriter`: `write`, `_validate_fields`. Writes `docs/releases/R<n>/acceptance/<date>-<kind>/index.json` plus the attached files | US-API09-019 | - | ST-API09-019-IN-01 |
| `docs/acceptance/compliance-answer.md` | new | Document: Phase 1 list (deletion, memory-only, template-only) and later list (consent, retention, certificate, export, data events); points to Q-015 | US-API09-019 | - | ST-API09-019-IN-02 |
| `backend/tests/security/test_report_fields.py` | new | `TestReportFields`: `test_report_has_date_release_environment_and_runner` | US-API09-019 | - | ST-API09-019-IN-03 |
| `backend/tests/api/test_compliance_answer_matches_fr030.py` | new | `TestComplianceAnswerMatchesFr030`: `test_answer_lists_fr030_1_and_fr030_2` | US-API09-019 | - | ST-API09-019-IN-04 |
| `backend/tests/e2e/test_acceptance_reports_kept.py` | new | `TestAcceptanceReportsKept`: `test_report_stored_after_each_kind_of_run`, `test_hld_section_15_carries_targets` | US-API09-019 | - | ST-API09-019-IN-05 |

### 6.Z Story to slice map

| Story | Name | Slice | Sub-tasks | Story criteria served |
|---|---|---|---|---|
| US-API09-001 | Request size and rate limits on every call | 6.1 | ST-API09-001-BE-01, ST-API09-001-BE-02, ST-API09-001-BE-03, ST-API09-001-BE-04, ST-API09-001-BE-05, ST-API09-001-BE-06, ST-API09-001-BE-07, ST-API09-001-BE-08 | AC-API09-001-01, AC-API09-001-02, AC-API09-001-03, AC-API09-001-04, AC-API09-001-05, AC-API09-001-06 |
| US-API09-002 | Heavy image work does not block other requests | 6.2 | ST-API09-002-BE-01, ST-API09-002-BE-02, ST-API09-002-BE-03, ST-API09-002-BE-04, ST-API09-002-BE-05 | AC-API09-002-01, AC-API09-002-02 |
| US-API09-003 | No session state on a server; instances can be added | 6.3 | ST-API09-003-BE-01, ST-API09-003-BE-02, ST-API09-003-BE-03, ST-API09-003-IN-01 | AC-API09-003-01, AC-API09-003-02 |
| US-API09-004 | Search stays fast as employees grow and never crosses tenants | 6.4 | ST-API09-004-BE-01, ST-API09-004-BE-02, ST-API09-004-BE-03, ST-API09-004-BE-04 | AC-API09-004-01, AC-API09-004-02 |
| US-API09-005 | Monthly allowance and suspended tenants are refused cleanly | 6.5 | ST-API09-005-BE-01, ST-API09-005-BE-02, ST-API09-005-BE-03, ST-API09-005-BE-04 | AC-API09-005-01, AC-API09-005-02 |
| US-API09-006 | Revoked keys stop at once and keys are stored as hashes | 6.6 | ST-API09-006-BE-01, ST-API09-006-BE-02, ST-API09-006-BE-03 | AC-API09-006-01, AC-API09-006-02 |
| US-API09-007 | Key scope and test keys are enforced | 6.7 | ST-API09-007-BE-01, ST-API09-007-BE-02, ST-API09-007-BE-03 | AC-API09-007-01, AC-API09-007-02 |
| US-API09-008 | Alert on repeated refusals | 6.8 | ST-API09-008-BE-01, ST-API09-008-BE-02, ST-API09-008-BE-03, ST-API09-008-BE-04 | AC-API09-008-01 |
| US-API09-009 | Every query is limited to the key's tenant, with one negative test per resource | 6.9 | ST-API09-009-BE-01, ST-API09-009-BE-02, ST-API09-009-BE-03, ST-API09-009-BE-04, ST-API09-009-BE-05 | AC-API09-009-01, AC-API09-009-02 |
| US-API09-010 | Encryption, memory-only photos and clean logs are proved | 6.10 | ST-API09-010-BE-01, ST-API09-010-BE-02, ST-API09-010-BE-03, ST-API09-010-BE-04 | AC-API09-010-01, AC-API09-010-02, AC-API09-010-03 |
| US-API09-011 | Check administrator second factor and sign-in limits | 6.11 | ST-API09-011-IN-01, ST-API09-011-IN-02, ST-API09-011-IN-03 | AC-API09-011-01, AC-API09-011-02 |
| US-API09-012 | Release security gates | 6.12 | ST-API09-012-BE-01, ST-API09-012-BE-02, ST-API09-012-BE-03, ST-API09-012-BE-04, ST-API09-012-BE-05, ST-API09-012-BE-06, ST-API09-012-BE-07 | AC-API09-012-01, AC-API09-012-02 |
| US-API09-013 | Environments start from one release and hold no live data | 6.13 | ST-API09-013-BE-01, ST-API09-013-BE-02, ST-API09-013-IN-01, ST-API09-013-IN-02, ST-API09-013-IN-03, ST-API09-013-IN-04, ST-API09-013-IN-05 | AC-API09-013-01, AC-API09-013-02 |
| US-API09-014 | Automated functional test run | 6.14 | ST-API09-014-IN-01, ST-API09-014-IN-02 | AC-API09-014-01 |
| US-API09-015 | Recognition and spoof evaluation on ABC's pictures | 6.15 | ST-API09-015-IN-01, ST-API09-015-IN-02, ST-API09-015-IN-03, ST-API09-015-IN-04 | AC-API09-015-01, AC-API09-015-02 |
| US-API09-016 | Load test and spike | 6.16 | ST-API09-016-IN-01, ST-API09-016-IN-02, ST-API09-016-IN-03, ST-API09-016-IN-04, ST-API09-016-IN-05 | AC-API09-016-01, AC-API09-016-02, AC-API09-016-03 |
| US-API09-017 | Throughput on one 8-core server and one T4 GPU server | 6.17 | ST-API09-017-IN-01, ST-API09-017-IN-02, ST-API09-017-IN-03 | AC-API09-017-01, AC-API09-017-02 |
| US-API09-018 | Security test run and route inventory | 6.18 | ST-API09-018-IN-01, ST-API09-018-IN-02, ST-API09-018-IN-03, ST-API09-018-IN-04, ST-API09-018-IN-05 | AC-API09-018-01, AC-API09-018-02 |
| US-API09-019 | Keep acceptance reports and answer the compliance question | 6.19 | ST-API09-019-IN-01, ST-API09-019-IN-02, ST-API09-019-IN-03, ST-API09-019-IN-04, ST-API09-019-IN-05 | AC-API09-019-01, AC-API09-019-02, AC-API09-019-03 |

## 7. Contract ownership

Contract tables are not repeated; they are in `stories.json` and the stories document. One owner per contract.

| Contract | Route or call | Owner | Slice | Sub-task |
|---|---|---|---|---|
| C-API09-01 | ANY /v1/** and /admin/v1/** (every call) | This epic (US-API09-001) | 6.1 | ST-API09-001-BE-01 |

C-API09-01 has no route: it is the set of rules every call follows (size, rate, 413, headers). Its tests are the C cases of stories 001 and 018.

## 7a. Security controls (OWASP control table)

One row per control, grouped by code. Codes are an internal tag of the secure coding baseline; this is not a statement of compliance or certification. `Reuse` rows name the platform class and its epic (EPIC-SEC-01 unless stated); the sub-task is the row of this LLD that wires or proves the control.

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | Vector search by tenant A never returns a candidate of tenant B, with a small or absent group filter | US-API09-004 | DatabaseVectorSearchRepository.search | ST-API09-004-BE-04 | AC-SEC-API-09-03 | Reuse DatabaseVectorSearchRepository (EPIC-API-02); proved here |
| A01 | One negative cross-tenant test exists for every resource (read, change, delete) | US-API09-009 | ResourceCatalog.uncovered | ST-API09-009-BE-01 | AC-SEC-API-09-04 | New |
| A01 | A device-scope key is refused on an administrator-scope route and the refusal is logged | US-API09-007 | KeyVerificationService.verify | ST-API09-007-BE-03 | AC-SEC-API-09-05 | Reuse KeyVerificationService (EPIC-SEC-01, EPIC-TEN-05) |
| A01 | A sandbox key never reaches live data; a live key does not work in the sandbox | US-API09-007 | ApiKeyAuthenticationService.authenticate | ST-API09-007-BE-03 | AC-SEC-API-09-06 | Reuse ApiKeyAuthenticationService (EPIC-SEC-01) |
| A01 | Every route other than the written public list has a guard and a refusal test | US-API09-018 / C-API09-01 | RouteInventory.unguarded | ST-API09-018-IN-01 | AC-SEC-API-09-18 | New |
| A02 | The key secret is not in the database or any later reply; only the SHA-256 hash is stored | US-API09-006 | KeyService.create | ST-API09-006-BE-03 | AC-SEC-API-09-07 | Reuse KeyService (EPIC-SEC-01, EPIC-TEN-05) |
| A02 | ABC's evaluation pictures are deleted after the report and appear in no log or report | US-API09-015 | EvaluationRunner.purge_pictures | ST-API09-015-IN-01 | AC-SEC-API-09-15 | New |
| A02 | No key, secret, image or template in the logs of a full test run | US-API09-010 | LogScanner.scan | ST-API09-010-BE-01 | AC-SEC-API-09-14 | New (test helper); filter reused from EPIC-SEC-01 |
| A04 | Bounded work under attack: excess refused with 429 or 503, service stays up, health answers | US-API09-002 | InferencePoolService.submit | ST-API09-002-BE-01 | AC-SEC-API-09-01 | New |
| A04 | Over-allowance or suspended tenant is refused with a controlled code and no partial result | US-API09-005 | LimitsService.check_allowance | ST-API09-005-BE-04 | AC-SEC-API-09-02 | Reuse LimitsService (EPIC-PLT-02); proved here |
| A04 | {blue}A gzip body within 50 MB compressed cannot expand past the decompressed limit{/blue} | US-API09-001 / C-API09-01 | BodySizeMiddleware._read_with_cap | ST-API09-001-BE-01 | AC-SEC-API-09-09 | {blue}New (extends BodySizeMiddleware of EPIC-SEC-01){/blue} |
| A04 | {blue}One key's flood does not slow another tenant's key{/blue} | US-API09-001 / C-API09-01 | RateLimitService.check | ST-API09-001-BE-08 | AC-SEC-API-09-10 | {blue}Reuse RateLimitService (EPIC-SEC-01); proved here{/blue} |
| A05 | Every 401, 403, 413 and 429 uses the standard failure body without stack, path, query or library name | US-API09-001 / C-API09-01 | ErrorPresenter.present | ST-API09-001-BE-08 | AC-SEC-API-09-11 | Reuse ErrorPresenter (EPIC-SEC-01) |
| A05 | Test and preview environments hold only synthetic or agreed test data; no live key or tenant | US-API09-013 | EnvironmentPolicy.assert_no_live_data | ST-API09-013-BE-02 | AC-SEC-API-09-16 | New |
| A06 | A critical or high finding with a fix stops the release; a bill of materials exists per release | US-API09-012 | ReleaseGatePolicy.decide | ST-API09-012-BE-01 | AC-SEC-API-09-13 | New (scan and bill of materials gates reused from EPIC-SEC-01) |
| A07 | Five wrong sign-ins lock the account and the answer does not say whether the account exists | US-API09-011 | SignInService.sign_in | ST-API09-011-IN-01 | AC-SEC-API-09-08 | Reuse SignInService and AccountLockPolicy (EPIC-SEC-01, EPIC-LGN-01) |
| A09 | Repeated refusals above the stated threshold alert the named owner | US-API09-008 | RefusalAlertPolicy.should_alert | ST-API09-008-BE-01 | AC-SEC-API-09-12 | New |
| A09 | Logs of a full test run hold no key, secret, image or template (scan) | US-API09-010 | TestAcceptanceLogScan.test_logs_of_full_run_hold_no_key_image_template_secret | ST-API09-010-BE-03 | AC-SEC-API-09-14 | New (test) |
| A09 | {blue}Each acceptance run stores a report with date, release, environment and who ran it{/blue} | US-API09-019 | AcceptanceReportWriter.write | ST-API09-019-IN-01 | AC-SEC-API-09-17 | {blue}New{/blue} |
| A03 | N/A | - | N/A | - | - | No screen, form or new request field here; input rules are EPIC-SEC-01 (AC-SEC-PLT-12, 13) and size and type limits are under A04 |
| A08 | N/A | - | N/A | - | - | No file, update or data in transit between parts is added; signed bundles and model hashes are EPIC-API-08 |
| A10 | N/A | - | N/A | - | - | Only the test tools call the service; the service calls no outside system for these rules |

## 8. Integration and Dependencies

### 8.1 What this epic needs from others

| Needs | From (epic) | Status | Where used | How reached | Stand-in until it exists |
|---|---|---|---|---|---|
| Rate limit, body-size middleware, key services, tenant filter, log filter, sign-in classes, scan gates | EPIC-SEC-01 (and EPIC-TEN-05, EPIC-LGN-01) | INTERNAL-CONFIRMED (LLD in parallel) | 6.1, 6.6, 6.7, 6.9, 6.11, 6.12 | Public doors of `libs.cache`, `libs.api_keys`, `libs.access`, `libs.accounts` | Tests skip with a clear message until built; fakes for unit cases |
| Allowance and suspension refusals | EPIC-PLT-02 | INTERNAL-CONFIRMED | 6.5 | `LimitsService` | Test uses the refusal reason codes of Annex D.5 |
| Vector search and index choice | EPIC-API-02 | INTERNAL-CONFIRMED | 6.4 | Public verify and identify calls | Index growth run builds its own synthetic data |
| Health and metrics, stage timings | EPIC-API-06 | INTERNAL-CONFIRMED | 6.3, 6.16 | `/metrics`, reply stage timings | Run reads the reply timings only |
| Environments, scaling, on-premise package, settings loader | EPIC-API-08 | INTERNAL-CONFIRMED | 6.1, 6.13, 6.17 | `LimitSettings`, `compose.onprem.yml` | Defaults in test settings |
| Privacy proofs | EPIC-API-07 | INTERNAL-CONFIRMED | 6.10 | Marked proof tests | - |
| Accuracy targets and dashboard | EPIC-TEN-10 | INTERNAL-CONFIRMED | 6.15 | Report file read by that epic | JSON report |
| ABC's labelled test pictures (CQ-07) | ABC (EXTERNAL-CONFIRMED) | Open: who and how often (B-10) | 6.15 | Signed test agreement; dataset folder | Synthetic set of the sample test |
| Load and benchmark tools; GPU burst runs (Modal) | HLD 7.6.3 (EXTERNAL-CONFIRMED) | Tool not named in the HLD | 6.16, 6.17 | Locust; Modal for burst runs only | Locust on the test environment |
| ABC's terminal sandbox | EPIC-API-05, ABC (Q-002) | INTERNAL-TBD-Future | - | REST contract with sandbox keys | Sandbox keys and synthetic terminal client |

### 8.2 What other epics need from this one

| Epic | Needs | What this epic gives | Slice |
|---|---|---|---|
| EPIC-API-07 | Acceptance proof of memory-only, encryption and key storage | `TestAcceptancePrivacyProofs`, `LogScanner` | 6.10 |
| EPIC-API-08 | Scaling, load, install and security tests that prove it | `LoadProfile`, `ThroughputRun`, `TestScaleOutReport` | 6.3, 6.16, 6.17 |
| EPIC-TEN-10 | Evaluation run and report to display | `EvaluationRunner` report | 6.15 |
| EPIC-SEC-01 | Route inventory and tenant-boundary loop as the security test run | `RouteInventory`, `ResourceCatalog` | 6.9, 6.18 |
| All API epics | Limits on every call and the bounded pool | `BodySizeMiddleware` extension, `UploadSizeGuard`, `InferencePoolService` | 6.1, 6.2 |
| EPIC-PLT-02 | Allowance unit switch | `AllowanceUnitPolicy` | 6.5 |
| Release management | Release gate and stored reports | `ReleaseGatePolicy`, `AcceptanceReportWriter` | 6.12, 6.19 |

### 8.3 TBD references, ports and stand-ins

Every TBD of the stories and every TBD-Future of the epic is listed. A port is a named interface; the stand-in lets work go on. Nothing here blocks the build.

| TBD | What is open | Port or setting (named interface) | Stand-in | Resolved when |
|---|---|---|---|---|
| TBD-API09-B05 | 413 reason code and size per image or per request (B-05) | `PayloadTooLargeException`; `LimitSettings` values | {blue}Per image: 12 MB; 50 MB compressed per request; reason `PAYLOAD_TOO_LARGE`{/blue} | Annex D updated |
| TBD-API09-B01 | Unit of the 300,000 (B-01, Q-001) | `AllowanceUnitPolicy`, setting `ALLOWANCE_UNIT` | `checks`; sizing holds for both readings | ABC answers Q-001 |
| TBD-API09-B14 | Recovery codes wording (B-14) | None (document wording) | Phase 1 has no recovery codes; the HLD sentence is corrected | HLD corrected |
| TBD-API09-B04 | Minimum TLS version (B-04) | `TransportSettings.min_tls_version` (EPIC-API-07) | {blue}1.2 or higher until decided{/blue} | ABC checks the terminal (OI-002) |
| TBD-API09-B07 | Mapping of the OWASP API checklist (B-07) | `api_checklist_map.json` | Map to the 59 baseline controls; wording 'secure coding baseline' | Mapping reviewed |
| TBD-API09-B03 | Environment names (B-03) | `environments.yml` | local, staging (HLD Test/UAT), production-cloud, onprem | One list in FRD and HLD |
| TBD-API09-B10 | Who supplies pictures and counts (B-10, CQ-07) | Dataset folder and manifest read by `EvaluationRunner` | Synthetic set; minimum counts of HLD 15.3 | ABC answers CQ-07 |
| TBD-API09-B09 | GDPR applicability (B-09) | None (document) | Compliance answer cites DPDP only and says 'GDPR: asked in Q-015' | ABC answers Q-015 |
| TBD-API09-B02 | Spike value and pass rule (B-02) | `LoadProfile.spike` value and rule in settings of the run | {blue}One spike value on a stated number of instances; pass when no check is lost silently and refusals are 429 or 503 only above capacity{/blue} | ABC and Deepmindz choose |
| TBD-API09-B12 | Pass rule for throughput (B-12) | `ThroughputRun.verdict` | {blue}Acceptance at the lower end (15 a second on 8-core), with conditions{/blue} | ABC accepts |
| TBD-Future (ABC terminal sandbox) | Sandbox with ABC's terminal (Q-002, OI-002) | REST contract with sandbox keys (EPIC-API-05) | Synthetic client with sandbox keys | ABC names the device |

### 8.4 Risks

| Risk | Effect | Handling in the design |
|---|---|---|
| The 300,000 may be photos or checks (Q-001) | Meter and sizing off by three times | `AllowanceUnitPolicy` switch; load profile holds for both readings |
| Figures come from the proof of concept (OI-005) | Targets may not hold on ABC's pictures | Report says 'target until measured'; validate early on ABC's pictures |
| {blue}ABC's pictures arrive late or too few{/blue} | {blue}Evaluation cannot run{/blue} | {blue}Minimum counts checked first by `EvaluationRunner.run`; synthetic sample run keeps the code tested{/blue} |
| {blue}A 50 a second spike exceeds one server{/blue} | {blue}Spike test fails on one instance{/blue} | {blue}Spike stated per instance count; pass rule allows 429 or 503 above capacity{/blue} |
| Security run read as an independent penetration test | Scope dispute | Report text states it is Deepmindz's own test (`TestSecurityRunReport`) |
| `libs/deployment` is created by EPIC-API-08; two epics add policies to it | Merge clash on `__init__.py` | EPIC-API-08 owns `__init__.py`; this epic adds only files under `policies/` |

## 9. Build order

By dependency, not by story number. Sprint allocation comes at sprint planning.

| Step | Build | Stories | Needs first |
|---|---|---|---|
| 1 | `PayloadTooLargeException`, `ImageDownscaleService`, `UploadSizeGuard`, `BodySizeMiddleware` extension | US-API09-001 | Settings loader (EPIC-API-08); middleware (EPIC-SEC-01) |
| 2 | `InferencePoolService`, `ServiceBusyException` | US-API09-002 | - |
| 3 | `AllowanceUnitPolicy`, `RefusalAlertPolicy`, metrics label | US-API09-005, 008, 003 | `MetricsService` (EPIC-API-06) |
| 4 | `ReleaseGatePolicy`, `EnvironmentPolicy`, `ReleaseGateCommand` | US-API09-012, 013 | `libs/deployment` door (EPIC-API-08) |
| 5 | Test support: `AcceptanceReportWriter`, `LogScanner`, `ResourceCatalog`, `RouteInventory` | US-API09-019, 010, 009, 018 | - |
| 6 | Security and API proof tests (keys, tenant, limits, sign-in) | US-API09-006, 007, 009, 010, 011, 018 | Steps 1 to 5; EPIC-SEC-01 classes |
| 7 | Load scripts: `LoadProfile`, `LoadReport`, Locust file, index growth, throughput | US-API09-016, 017, 004, 003 | Steps 1 to 3; environments (EPIC-API-08) |
| 8 | Evaluation runner and functional run | US-API09-015, 014 | Step 5; EPIC-API-01 to 04 built |
| 9 | Compliance answer and report storage run | US-API09-019 | All runs above |

## 10. Test plan summary

Counts are taken from the test plans of the 19 stories (`TC-API09-nnn-<letter>nn`). Each AC-SEC criterion of section 7a has an S case. Most cases of this epic are themselves acceptance tests; their result folders are listed in the stories.

| Type | Letter | Tool | Count | Source of the count | Result folder |
|---|---|---|---|---|---|
| Unit (back end) | J | pytest | 13 | Stories' test plans (the stories say Jest unit; read as pytest unit) | docs/releases/R<n>/sprints/S<nn>/test-results/unit-backend/ |
| API | P | pytest + httpx | 25 | Stories' test plans | .../test-results/api-pytest/ |
| End to end | E | pytest e2e; Playwright for console journeys | 12 | Stories' test plans | .../test-results/e2e/ |
| Contract | C | pytest contract tests | 2 | Stories' test plans | .../test-results/api-pytest/ |
| Security | S | pytest (tests/security) | 18 | Stories' test plans; each AC-SEC criterion of section 7a has one S case | .../test-results/security/ |
| UX per screen state | UX | Playwright | 0 | No screen in this epic | - |

Total cases in the stories' test plans: **70**. The dedicated OWASP, negative-case and performance suites (letters O, N, F) are listed by name once their skills exist; until then the S cases of section 7a stand in.

| Story | J | P | E | C | S | Total |
|---|---|---|---|---|---|---|
| US-API09-001 | 3 | 3 | 0 | 1 | 3 | 10 |
| US-API09-002 | 1 | 1 | 0 | 0 | 1 | 3 |
| US-API09-003 | 2 | 2 | 0 | 0 | 0 | 4 |
| US-API09-004 | 1 | 1 | 0 | 0 | 1 | 3 |
| US-API09-005 | 1 | 1 | 0 | 0 | 1 | 3 |
| US-API09-006 | 1 | 1 | 0 | 0 | 1 | 3 |
| US-API09-007 | 0 | 0 | 0 | 0 | 2 | 2 |
| US-API09-008 | 0 | 0 | 0 | 0 | 1 | 1 |
| US-API09-009 | 1 | 1 | 0 | 0 | 1 | 3 |
| US-API09-010 | 2 | 2 | 0 | 0 | 1 | 5 |
| US-API09-011 | 0 | 1 | 1 | 0 | 1 | 3 |
| US-API09-012 | 1 | 1 | 0 | 0 | 1 | 3 |
| US-API09-013 | 0 | 1 | 1 | 0 | 1 | 3 |
| US-API09-014 | 0 | 1 | 1 | 0 | 0 | 2 |
| US-API09-015 | 0 | 1 | 1 | 0 | 1 | 3 |
| US-API09-016 | 0 | 3 | 3 | 0 | 0 | 6 |
| US-API09-017 | 0 | 2 | 2 | 0 | 0 | 4 |
| US-API09-018 | 0 | 1 | 1 | 1 | 1 | 4 |
| US-API09-019 | 0 | 2 | 2 | 0 | 1 | 5 |

**Journeys.** No `WF-` journey (no screen). `IT` journeys: the acceptance sequence of section 4 (gate, functional, evaluation, load, security, report) is crossed by slices 6.12 to 6.19; the cross-epic load journey is `TestLoadRun`; the environment journey is `TestEnvironmentStart`.

**Where each type lives.** J beside the code (`libs/*/services/test_*.py`, `libs/*/policies/test_*.py`), P in `backend/tests/api`, E in `backend/tests/e2e` and `backend/tests/load`, C as `TestContractEveryCall` and `TestSecurityRunContract`, S in `backend/tests/security`. No UX case. The S cases of this epic are the nearest thing to the OWASP suite until that suite exists.

## 11. Open points with a suggested answer

From Appendix B of the epic and the design questions met while writing this LLD. The answer is Suggested; the owner decides.

| No. | Point | Suggested answer |
|---|---|---|
| B-01 | Whether the 300,000 counts checks or photos (Q-001). | {blue}Wait for Q-001; keep `ALLOWANCE_UNIT = checks` and the sizing for both readings.{/blue} |
| B-02 | Spike value (50 a second FRD, about 90 HLD) and pass rule. | {blue}One value on a stated number of instances; pass when no check is lost silently and refusals are 429 or 503 only above capacity.{/blue} |
| B-03 | Environments list (FRD against HLD 7.7). | {blue}One list; staging means Test/UAT.{/blue} |
| B-04 | TLS 1.3 against 1.2 or higher. | {blue}Decide with EPIC-API-07 B-02 after checking the terminal.{/blue} |
| B-05 | 413 code and size per image or per request. | {blue}Add 413 and the three values to Annex D; 12 MB per image.{/blue} |
| B-06 | 'At once' revocation against 60 seconds. | {blue}Accept 'at once by cache delete, never later than 60 seconds' as the test rule.{/blue} |
| B-07 | OWASP API checklist mapping. | {blue}Map to baseline controls; keep the wording 'secure coding baseline'.{/blue} |
| B-08 | Security test against the penetration test of the proposal. | {blue}Record Q-018's answer; criteria are marked CR-baseline.{/blue} |
| B-09 to B-15 | GDPR, pictures, availability, throughput pass rule, rate default and load tool, recovery codes, on-premise acceptance. | {blue}Ask in Q-015 and CQ-07; wait for Q-017; lower-end rule; confirm 600 a minute and Locust; correct the HLD sentence; add an on-premise acceptance run on the reference server.{/blue} |
| Q1 (design) | The alert threshold and owner for repeated refusals are not stated. | {blue}Suggest 20 refusals from one key in 5 minutes to the named platform owner; settings, not code.{/blue} |
| Q2 (design) | `InferencePoolService` is 'existing (POC)' in the epic but absent in this skeleton. | {blue}Treat as new.{/blue} |
| Q3 (design) | `libs/deployment` is created by EPIC-API-08; this epic adds two policy files. | {blue}EPIC-API-08 owns the door; this epic adds files under `policies/` only.{/blue} |
| Q4 (design) | A new `tests/support/` folder holds the report writer. | {blue}Accept; the folder is not checked by the structure checker.{/blue} |
| Q5 (design) | Acceptance on the on-premise server is not described (B-15). | {blue}Same suites, run by the customer with Deepmindz; figures reported for that hardware.{/blue} |

## 12. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the epic LLD (pass 1, no pseudo-code). |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.
