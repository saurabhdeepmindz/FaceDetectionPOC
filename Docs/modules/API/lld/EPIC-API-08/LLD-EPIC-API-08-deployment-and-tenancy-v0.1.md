# LLD EPIC-API-08 Deployment and tenancy (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose, scope, status

This LLD designs how FDAPI runs: as a cloud-hosted multi-tenant service in an Indian data centre (FR-039), as a self-contained on-premise package (FR-040), and how its limits and secrets are supplied (FR-041). It is module M011 and is API-only: no screen, no front-end file. Tenant separation in the data is built once by EPIC-SEC-01 and is only proved here. Hosting provider and region are an assumption until ABC answers Q-011. The document makes no claim of certification.

| Item | Count or value |
|---|---|
| Stories | 15 (BE, INT; ids in section 6.Z) |
| Contracts | 6 (3 owned here, 3 reference-only, owned by another epic) |
| Screens | 0 (API-only epic; no front-end slice, no HF page) |
| Slices | 15 (plus the foundation list 6.0) |
| Files in the slice tables | 100 |
| Classes (distinct names) | 75 |
| Reserved sub-tasks | 100 |
| Security criteria (AC-SEC) | 17 |
| Epic | v0.1 (5 Dec 2026) |
| Stories | v0.1 (5 Dec 2026) |
| HLD | v0.9 and annexes C, D, F, G |
| Secure coding baseline | v0.1 (`docs/foundation/SECURITY-BASELINE-v0.1.md`) |
| Project Structure | v0.2 |
| Platform security LLD | EPIC-SEC-01 (written in parallel; platform classes are cited by the names of its section 9c) |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

**Scope.** In: slices 6.1 to 6.15. Out: tenant onboarding and limits (EPIC-PLT-01, PLT-02), the security baseline classes (EPIC-SEC-01), load, accuracy and security test execution (EPIC-API-09), network layout beyond what the criteria need, multi-region and disaster recovery, price of hosting.

**Conventions used in this document.** A router or guard is a module of functions, not a class; this LLD writes it as a class name (for example `FacesRouter`) and its route function as the method, because the security table needs `Class.method`. Test classes follow the pytest style (`TestX.test_y`). `J` is the letter of a back-end unit test (pytest); a `Jest unit` of the story test plans is read as pytest unit. Platform method names (for example `RolePermissionPolicy.is_allowed`) are suggestions until the EPIC-SEC-01 LLD fixes them.

## 2. Approach in plain words

- **Reuse first.** The skeleton has a `Dockerfile` (6 lines), a laptop `docker-compose.yml` (PostgreSQL and Redis), a `.env.example` (7 names), empty `config/`, `migrations/versions/`, `models/` and `tests/*` folders, and `libs/*/__init__.py` doors. The three health and metrics routes are owned by EPIC-API-06.
- **Same product, two modes.** One image set; the modes differ by settings and by the package around the images, never by code paths or routes.
- **Settings are typed and checked at start.** Six small settings classes, one loader, one production profile check. A bad value or a missing secret stops the start and names the setting; there is no default for a secret.
- **Stateless instances.** Nothing about a user lives on a server, so scaling is adding instances.
- **Infrastructure as code.** A new `infra/terraform/` folder holds the cloud definition; policy tests read its plan without a cloud account.
- **Signed delivery.** The on-premise bundle is signed at release and verified before anything is installed; models are hash-checked at start (EPIC-SEC-01).
- **Assume, never block.** Provider, on-premise substitutes, the platform console on-premise and the secret store on-premise each get a named switch and a stand-in (section 8.3).
- **Small classes.** No service passes 250 lines or 30 lines per method.

## 3. Reuse and change register

Action: keep, extend, replace, new. A file is called existing only when it was seen in the skeleton on 5 Dec 2026.

| Item | Platform or domain | Action | Where (real path) | Note |
|---|---|---|---|---|
| Dockerfile | Delivery | extend | backend/Dockerfile | 6 lines today; hardened |
| docker-compose.yml | Delivery | keep | source-code/docker-compose.yml | Laptop file; the on-premise package has its own file |
| .env.example | Back end | extend | source-code/.env.example | Names only |
| pyproject.toml | Back end | extend | backend/pyproject.toml | Add `cryptography` only |
| structure.config.json | Back end | extend | backend/structure.config.json | Add `deployment` to layer 1 |
| faces_router health router (recognition_api) | Domain | extend | backend/apps/recognition_api/routers/health/health_router.py | Skeleton; routes owned by EPIC-API-06 |
| Health router (admin_api) | Domain | new | backend/apps/admin_api/routers/health/ | No `health` folder in the skeleton |
| Settings classes, loader, production profile, secret source | Platform / epic-specific | new | backend/config/ | Folder holds `.gitkeep` only |
| CacheKeyService | Technical | new | backend/libs/cache/services/ | Epic-specific; cache services of EPIC-SEC-01 call it |
| InternalNetworkPolicy, MetricsAccessDependency | Platform / epic-specific | new | backend/libs/access/policies/, apps/*/dependencies/ | {blue}Suggested{/blue} guard of `/metrics` |
| libs/deployment (preflight, bundle sign and verify, inventory, config change, mode and release policies) | Technical | new library | backend/libs/deployment/ | Named 'if needed' in the Project Structure; needed now |
| Commands: preflight, sign bundle, verify bundle, record config change | Apps | new | backend/apps/control_panel/commands/ | Folder holds `.gitkeep` only |
| Terraform files | Delivery | new | infra/terraform/ | New top-level folder (design question Q1) |
| On-premise package | Delivery | new | deploy/onprem/ | New top-level folder (design question Q1) |
| Model manifest | Delivery | new | backend/models/model_manifest.json | Models themselves are never committed |
| Tenant filter, row-level security, session service, cache services, key cache, model integrity check, base exception handler, secrets-scan and image-scan gates, Jenkinsfile | Platform (EPIC-SEC-01, EPIC-TEN-05, EPIC-API-06) | reuse (named; some extended by one call) | see 6.0 | Never redesigned here |
| Test files | Tests | new | backend/tests/{api,e2e,security,load}/ | Folders exist with `.gitkeep` |
| Decision record and install guide | Documents | new | docs/modules/API/decisions/, deploy/onprem/ | No pseudo-code |

## 4. Architecture

One set of images, two ways to run it. The settings loader is the only door to configuration. The same guards and tenant filter run in both modes.

**Cloud and on-premise from one release**

```mermaid
flowchart LR
    REL[Release: images, bundle manifest, inventory] --> CI[Pipeline gates EPIC-SEC-01]
    CI --> CLOUD[Cloud: infra/terraform]
    CI --> BUNDLE[Signed on-premise bundle]
    CLOUD --> LB[Load balancer, only public item]
    LB --> TASKS[recognition_api, admin_api, worker tasks]
    TASKS --> DB[(Managed PostgreSQL + pgvector)]
    TASKS --> RD[(Managed Redis)]
    SS[Secret store] -->|injected at start| TASKS
    BUNDLE --> INST[install.sh: preflight, verify, load, start]
    INST --> NG[Nginx with customer certificate]
    NG --> OPT[Same containers on one server]
    OPT --> LDB[(Local PostgreSQL on encrypted volume)]
    OPT --> LRD[(Local Redis)]
```

**Settings flow at start**

```mermaid
flowchart TB
    ENV[Environment / secret source] --> FS[FdapiSettings]
    FS --> SL[SettingsLoader.load_settings]
    SL --> PP[ProductionProfile.check]
    SL --> LV[LimitSettings.validate_production]
    PP --> OK{Problems?}
    LV --> OK
    OK -->|none| APPS[apps: create_app]
    OK -->|some| STOP[Stop, name each setting, no default used]
```

**Front-end folders.** None. No file is added under `frontend/src`.

## 5. Data

No table of its own. Tenant tables and row-level security are in Annex C (C.3) and migration 0006 of EPIC-SEC-01. This epic reads `employees`, logs and keys only in its tests.

| Story | Reads | Writes | Entities (from the story) |
|---|---|---|---|
| US-API08-001 | readiness: database, cache, model state | - | None of its own; it reads or writes through the shared repositories. |
| US-API08-002 | every tenant table (tests) | - | Every tenant table (tenant column and row-level security policy) |
| US-API08-003 | Redis keys, object paths | Redis keys (through key builder) | Redis keys, object paths |
| US-API08-004 | - | infrastructure only | None |
| US-API08-005 | settings | - | None |
| US-API08-006 | - | - | None |
| US-API08-007 | decision record | - | None |
| US-API08-008 | - | local database volume (package) | None |
| US-API08-009 | bundle manifest, model manifest | release inventory file | Release inventory file |
| US-API08-010 | route lists | - | None |
| US-API08-011 | - | load report | None |
| US-API08-012 | environment, secret source | - | None (settings) |
| US-API08-013 | secret source | - | None |
| US-API08-014 | old and new values | change record line | Change record |
| US-API08-015 | test reports | pack report | None |

## 6. Slices

### 6.0 Foundation (shared, thin)

Platform items used by many slices. They are built by EPIC-SEC-01 or the epic named; this epic reuses them by the names of the EPIC-SEC-01 section 9c until its LLD is published. No sub-task is reserved here for them.

| Shared item | Comes from | Used by slices | Action here |
|---|---|---|---|
| `TenantScopeService`, `SessionService`, parameterised repositories, row-level security (migration 0006) | EPIC-SEC-01 | 6.2 | Reuse |
| `KeyCacheService`, `RateLimitService` | EPIC-SEC-01, EPIC-TEN-05 | 6.3 | Extend (key only) |
| `ModelIntegrityService` (suggested name; model fetch and integrity check) | EPIC-SEC-01 | 6.1, 6.8, 6.9 | Reuse |
| `ErrorPresenter` (base exception and standard failure body) | EPIC-SEC-01 | 6.1, 6.5, 6.12, 6.13 | Reuse |
| Pipeline gates (secrets scan, dependency audit, image scan, bill of materials) and `Jenkinsfile` | EPIC-SEC-01 | 6.9, 6.13, 6.14 | Reuse; stage added in 6.14 |
| Container and infrastructure settings (non-root, least privilege, encryption) | EPIC-SEC-01 | 6.5 | Reuse; written here as code |
| `HealthService`, `MetricsService` | EPIC-API-06 | 6.1 | Extend (status-only rule) |
| `TransportSettings`, `TransportPolicy` | EPIC-API-07 | 6.5 | Reuse |
| Locust profile and load report | EPIC-API-09 | 6.6, 6.11 | Reuse; stand-in in 6.11 |

### 6.1 Health and metrics calls

The three calls (`/health/live`, `/health/ready`, `/metrics`) are owned by EPIC-API-06 (C-API06-01 to -03); here they are reference-only. This epic adds what its criteria need: replies carry a status only, and `/metrics` is reachable from the platform network only (suggested; TBD-API08-B09). The stand-in until EPIC-API-06 builds the services is a router that returns a fixed status.

**Layer:** Back end, both apps, `libs/access`, `libs/observability`. **Stories:** US-API08-001.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/apps/recognition_api/routers/health/health_router.py` | extend (keep: skeleton with `router = APIRouter(prefix="/health")`) | `HealthRouter`: `live`, `ready`, `metrics`. Reference-only contracts, owned by EPIC-API-06. Stand-in: the three functions return the fixed status until `HealthService` and `MetricsService` exist | US-API08-001 | C-API08-01, C-API08-02, C-API08-03 | ST-API08-001-BE-01 |
| `backend/apps/admin_api/routers/health/health_router.py` | new (skeleton of `admin_api` has no `health` folder) | `HealthRouter`: `live`, `ready`, `metrics`. Same thin module for the console API; calls the same two services (an app never imports another app) | US-API08-001 | C-API08-01, C-API08-02, C-API08-03 | ST-API08-001-BE-02 |
| `backend/libs/observability/services/health_service.py` | extend (file is created by EPIC-API-06 US-API06-002; this epic adds the 'status only' rule) | `HealthService`: `live`, `ready`. Reply holds the status only; no version, setting or dependency detail; `ready` stays 'not ready' until models are loaded | US-API08-001 | C-API08-02 | ST-API08-001-BE-03 |
| `backend/libs/observability/services/metrics_service.py` | extend (file is created by EPIC-API-06 US-API06-003; no change here beyond the guard call) | `MetricsService`: `render`. Prometheus text format | US-API08-001 | C-API08-03 | ST-API08-001-BE-04 |
| `backend/libs/access/policies/internal_network_policy.py` | new | `InternalNetworkPolicy`: `is_internal`. {blue}Suggested{/blue}: caller address inside the list `METRICS_ALLOWED_CIDRS` of the settings (TBD-API08-B09) | US-API08-001 | C-API08-03 | ST-API08-001-BE-05 |
| `backend/apps/recognition_api/dependencies/metrics_access_dependency.py` | new | `MetricsAccessDependency`: `require_internal`. Thin: one call to `InternalNetworkPolicy.is_internal`; refusal is `FORBIDDEN` in the standard body | US-API08-001 | C-API08-03 | ST-API08-001-BE-06 |
| `backend/apps/admin_api/dependencies/metrics_access_dependency.py` | new | `MetricsAccessDependency`: `require_internal`. Same thin class for the console API | US-API08-001 | C-API08-03 | ST-API08-001-BE-07 |
| `backend/libs/access/policies/test_internal_network_policy.py` | new | `TestInternalNetworkPolicy`: `test_inside_and_outside_addresses` | US-API08-001 | C-API08-03 | ST-API08-001-BE-08 |
| `backend/tests/security/test_probe_routes.py` | new | `TestProbeRoutes`: `test_metrics_refused_outside_platform_network`, `test_live_and_ready_return_status_only`, `test_failure_body_is_standard_without_stack_or_setting` | US-API08-001 | C-API08-01, C-API08-02, C-API08-03 | ST-API08-001-BE-09 |
| `backend/tests/api/test_health_metrics_contract.py` | new | `TestHealthMetricsContract`: `test_live_always_answers`, `test_ready_503_when_dependency_down`, `test_metrics_prometheus_format` | US-API08-001 | C-API08-01, C-API08-02, C-API08-03 | ST-API08-001-BE-10 |


**Steps of `HealthRouter.metrics (guard added here)`**

| # | Step | Depends on |
|---|---|---|
| 1 | `MetricsAccessDependency.require_internal` reads the caller address and calls the policy (control A01, A05). | InternalNetworkPolicy.is_internal |
| 2 | Outside the allowed list: `FORBIDDEN` in the standard failure body, no detail (control A05). | base exception handler (EPIC-SEC-01) |
| 3 | Inside: `MetricsService.render` returns the counters in Prometheus format. | MetricsService.render (EPIC-API-06) |


**Steps of `HealthService.ready`**

| # | Step | Depends on |
|---|---|---|
| 1 | Check database, cache and model state (models loaded; hash check passed). | SessionService, cache client, ModelIntegrityService.verify_all |
| 2 | Return `{status: ready}` or `SERVICE_UNAVAILABLE` (503) with no dependency name in the body (control A05). | standard failure body |

### 6.2 Tenants are kept apart on every call

The tenant filter and row-level security are platform classes of EPIC-SEC-01 (`TenantScopeService`, `SessionService`, migration 0006). This epic reuses them and adds the two-tenant proof for the cloud service. It builds no filter of its own.

**Layer:** Proof of platform controls (tests) and one unit test. **Stories:** US-API08-002.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/database/services/test_session_tenant_setting.py` | new | `TestSessionTenantSetting`: `test_tenant_is_set_per_transaction`. Unit test of the contract with `SessionService.begin_for_tenant` (EPIC-SEC-01) | US-API08-002 | - | ST-API08-002-BE-01 |
| `backend/tests/security/unfiltered_query_util.py` | new | `UnfilteredQuery`: `run`. Runs a query written without the tenant filter, to prove the second lock | US-API08-002 | - | ST-API08-002-BE-02 |
| `backend/tests/security/test_tenant_isolation.py` | new | `TestTenantIsolation`: `test_other_tenant_id_in_path_query_body_ignored_or_refused`, `test_each_api_returns_only_own_data` | US-API08-002 | - | ST-API08-002-BE-03 |
| `backend/tests/security/test_row_level_safety_net.py` | new | `TestRowLevelSafetyNet`: `test_unfiltered_query_returns_no_foreign_row` | US-API08-002 | - | ST-API08-002-BE-04 |
| `backend/tests/api/test_two_tenants_cloud.py` | new | `TestTwoTenantsCloud`: `test_tenants_a_and_b_see_only_own_employees_logs_keys_figures` | US-API08-002 | - | ST-API08-002-BE-05 |


**Steps of `TestRowLevelSafetyNet.test_unfiltered_query_returns_no_foreign_row`**

| # | Step | Depends on |
|---|---|---|
| 1 | Create tenants A and B with rows in every tenant table. | tests/data seed (guard: test or staging only) |
| 2 | Open a session for tenant A through `SessionService.begin_for_tenant`. | SessionService (EPIC-SEC-01) |
| 3 | Run `UnfilteredQuery.run` on each table (no tenant condition). | UnfilteredQuery.run |
| 4 | Assert that no row of tenant B returns (control A01: row-level security is the second lock). | migration 0006 |

### 6.3 Cache entries and stored objects are tenant-prefixed

One class builds every Redis key and every object path, so a key always starts with the tenant. The two cache services of EPIC-SEC-01 are changed to call it.

**Layer:** Back end, `libs/cache` (technical). **Stories:** US-API08-003.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/cache/services/cache_key_service.py` | new (skeleton: `libs/cache/__init__.py` only) | `CacheKeyService`: `build_key`, `build_object_path`, `assert_prefixed`. `build_key(tenant, name)` returns `<tenant>:<name>`; refuses an empty tenant or a name that holds the separator | US-API08-003 | C-API08-04 | ST-API08-003-BE-01 |
| `backend/libs/cache/services/key_cache_service.py` | extend (file is created by EPIC-SEC-01 / EPIC-TEN-05; this epic changes only the key it uses) | `KeyCacheService`: `get`, `put`, `drop`. Calls `CacheKeyService.build_key`; the key cache of API keys keeps its 60-second life | US-API08-003 | C-API08-04 | ST-API08-003-BE-02 |
| `backend/libs/cache/services/rate_limit_service.py` | extend (file is created by EPIC-SEC-01; this epic changes only the key it uses) | `RateLimitService`: `check`. Counter key is built by `CacheKeyService` | US-API08-003 | C-API08-04 | ST-API08-003-BE-03 |
| `backend/libs/cache/services/test_cache_key_service.py` | new | `TestCacheKeyService`: `test_key_starts_with_tenant`, `test_empty_tenant_refused` | US-API08-003 | C-API08-04 | ST-API08-003-BE-04 |
| `backend/tests/security/test_cache_prefix.py` | new | `TestCachePrefix`: `test_every_cache_key_and_object_path_starts_with_tenant`, `test_tenant_a_cannot_read_tenant_b_entry` | US-API08-003 | C-API08-04 | ST-API08-003-BE-05 |

### 6.4 Cloud service in India: managed, closed data stores

The infrastructure code creates the network, the edge, the managed database and cache and the task definitions in the region of the decision record (assumed AWS ap-south-1 until Q-011; TBD-API08-B01). The folder `infra/terraform/` is new and sits beside `backend/` and `frontend/` (design question in section 11). Only the load balancer is public.

**Layer:** Delivery: infrastructure code (Terraform) and tests. **Stories:** US-API08-004.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `infra/terraform/variables.tf` | new | `region` (default `ap-south-1`, {blue}suggested{/blue}), environment, instance sizes, scaling limits | US-API08-004 | - | ST-API08-004-BE-01 |
| `infra/terraform/network.tf` | new | Private subnets for tasks, database and cache; security groups allow the application zone only | US-API08-004 | - | ST-API08-004-BE-02 |
| `infra/terraform/edge.tf` | new | DNS, web firewall, load balancer (the only public item) | US-API08-004 | - | ST-API08-004-BE-03 |
| `infra/terraform/compute.tf` | new | Task definitions: `recognition_api` 2 x 4 vCPU 8 GB, `admin_api` 2 x 1 vCPU, console 2 x 0.5 vCPU, `worker` 1 x 2 vCPU (HLD 7.11) | US-API08-004 | - | ST-API08-004-BE-04 |
| `infra/terraform/database.tf` | new | PostgreSQL 16 with pgvector, Multi-AZ, backups 7 days, point-in-time recovery, in the same region | US-API08-004 | - | ST-API08-004-BE-05 |
| `infra/terraform/cache.tf` | new | Managed Redis with a replica, not public | US-API08-004 | - | ST-API08-004-BE-06 |
| `infra/terraform/outputs.tf` | new | Values the test reads: region, public endpoints | US-API08-004 | - | ST-API08-004-BE-07 |
| `backend/tests/e2e/test_cloud_plan_policy.py` | new | `TestCloudPlanPolicy`: `test_every_resource_in_india`, `test_database_and_cache_not_public`, `test_backups_in_region`. Reads the plan in JSON form (`terraform show -json`); runs without a cloud account | US-API08-004 | - | ST-API08-004-BE-08 |
| `backend/tests/security/test_public_exposure.py` | new | `TestPublicExposure`: `test_only_load_balancer_answers`. Probe from outside against the test environment | US-API08-004 | - | ST-API08-004-BE-09 |


**Steps of `TestPublicExposure.test_only_load_balancer_answers`**

| # | Step | Depends on |
|---|---|---|
| 1 | Resolve the endpoints from `outputs.tf` of the test environment. | outputs.tf |
| 2 | Probe the database, cache and task addresses from outside the application network; each must refuse (control A05). | network.tf security groups |
| 3 | Probe the load balancer; it answers on the secure port only. | edge.tf |

### 6.5 Closed production configuration and encryption settings

Typed settings classes read the environment (rule B12). A production profile check refuses a start with default credentials, documentation endpoints on or a missing secure transport. The container runs as a non-root user and the cloud roles are least-privilege.

**Layer:** Back end `config/`, container, infrastructure. **Stories:** US-API08-005.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/config/app.py` | new (folder holds `.gitkeep` only) | `AppSettings`: `environment`, `deployment_mode`, `docs_enabled`. `deployment_mode` is `cloud` or `onprem` | US-API08-005 | C-API08-05 | ST-API08-005-BE-01 |
| `backend/config/auth.py` | new | `AuthSettings`: `admin_session_minutes`, `key_cache_seconds`. No default credential value exists; the field has no default | US-API08-005 | C-API08-05 | ST-API08-005-BE-02 |
| `backend/config/database.py` | new | `DatabaseSettings`: `url`. Address comes from the secret source (story 013) | US-API08-005 | C-API08-05 | ST-API08-005-BE-03 |
| `backend/config/cache.py` | new | `CacheSettings`: `url` | US-API08-005 | C-API08-05 | ST-API08-005-BE-04 |
| `backend/config/models.py` | new | `ModelSettings`: `model_dir`, `embed_model_version` | US-API08-005 | C-API08-05 | ST-API08-005-BE-05 |
| `backend/config/production_profile.py` | new | `ProductionProfile`: `check`, `_no_default_credentials`, `_docs_off`, `_secure_transport_on`. Collects every problem and returns the list; the loader (story 012) refuses to start when the list is not empty | US-API08-005 | C-API08-05 | ST-API08-005-BE-06 |
| `backend/Dockerfile` | extend (keep: 6 lines, `python:3.12-slim`, copies `apps`, `libs`, `config`) | Add non-root user, `HEALTHCHECK` on `/health/live`, models baked in by the fetch step (EPIC-SEC-01), no `.env` (see `.dockerignore`) | US-API08-005 | - | ST-API08-005-BE-07 |
| `infra/terraform/kms.tf` | new | Managed keys for database, backups and object storage; transport settings of edge, database and cache | US-API08-005 | - | ST-API08-005-BE-08 |
| `infra/terraform/iam.tf` | new | Least-privilege task roles and the migration role (the application role has no `BYPASSRLS`) | US-API08-005 | - | ST-API08-005-BE-09 |
| `backend/config/test_production_profile.py` | new | `TestProductionProfile`: `test_default_credential_refused`, `test_docs_on_refused`, `test_clean_profile_passes` | US-API08-005 | C-API08-05 | ST-API08-005-BE-10 |
| `backend/tests/security/test_production_profile_deployed.py` | new | `TestProductionProfileDeployed`: `test_no_default_credentials_outside_sandbox`, `test_docs_endpoints_off`, `test_container_non_root`, `test_roles_least_privilege` | US-API08-005 | - | ST-API08-005-BE-11 |
| `backend/tests/security/test_encryption_settings.py` | new | `TestEncryptionSettings`: `test_database_backups_object_storage_encrypted_with_managed_keys`, `test_transport_secure_edge_database_cache` | US-API08-005 | - | ST-API08-005-BE-12 |


**Steps of `ProductionProfile.check`**

| # | Step | Depends on |
|---|---|---|
| 1 | Return an empty list outside production. | AppSettings.environment |
| 2 | `_no_default_credentials`: every credential field must come from the secret source; any value equal to a known default (or the sandbox tenant's key outside the sandbox) is a problem (control A05). | SecretSource.read |
| 3 | `_docs_off`: documentation endpoints must be off (control A05). | AppSettings.docs_enabled |
| 4 | `_secure_transport_on`: `TransportSettings.require_https` must be true (EPIC-API-07). | TransportSettings |
| 5 | Return the list; the caller names each setting and stops. | SettingsLoader.load_settings |

### 6.6 Scale out with load, without session state

Instances keep no per-user state, so any instance can serve any request. The scaling rule per service is set in variables and tuned after the load test (TBD-API08-B02).

**Layer:** Delivery and tests. **Stories:** US-API08-006.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `infra/terraform/autoscaling.tf` | new | Target-tracking rule per service: `recognition_api` 2 to 8 ({blue}suggested upper limit 8{/blue}), `worker` 1 to 3; the measure that triggers it is a variable | US-API08-006 | - | ST-API08-006-BE-01 |
| `backend/tests/api/test_no_server_state.py` | new | `TestNoServerState`: `test_no_module_level_user_state`, `test_second_instance_serves_without_new_sign_in`. Static scan for module-level mutable state plus a two-instance request test | US-API08-006 | - | ST-API08-006-BE-02 |
| `backend/tests/e2e/test_scale_out.py` | new | `TestScaleOut`: `test_instances_added_and_removed_under_load_without_failures`. Runs against the test environment with the load profile of EPIC-API-09; records instance count, errors, latency | US-API08-006 | - | ST-API08-006-BE-03 |

### 6.7 Confirm the hosting provider and region

A short record of ABC's answer to Q-011. Until it exists the HLD assumption (AWS Mumbai) stays in `variables.tf` marked as an assumption.

**Layer:** Decision record and tests. **Stories:** US-API08-007.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `docs/modules/API/decisions/DR-API08-01-hosting-provider-and-region.md` | new (folder `docs/modules/API/` exists: `MODULE-HOME.md`, `epics`, `stories`) | Document: provider, region, account owner, date of ABC's answer; or 'open, assumed AWS ap-south-1' | US-API08-007 | - | ST-API08-007-IN-01 |
| `backend/tests/api/test_decision_record_present.py` | new | `TestDecisionRecordPresent`: `test_record_exists_and_names_region_or_open` | US-API08-007 | - | ST-API08-007-IN-02 |
| `backend/tests/e2e/test_region_matches_decision.py` | new | `TestRegionMatchesDecision`: `test_production_region_equals_recorded_answer`. Fails when the region in the plan differs from the record; passes with a note while the record says 'open' | US-API08-007 | - | ST-API08-007-IN-03 |

### 6.8 One-command on-premise package, no outside connection

The on-premise package is a set of the same container images plus a compose file, a reverse proxy and one install script, with all models inside. The library `libs/deployment` (named later-if-needed in the Project Structure) is created here for the preflight and bundle checks; it needs a line in `structure.config.json`.

**Layer:** Delivery: package definition, install script, preflight check, library `libs/deployment`. **Stories:** US-API08-008.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `docker-compose.yml` | keep (12 lines: PostgreSQL pgvector and Redis for a laptop; not changed) | The package uses its own file below so the laptop file stays simple | US-API08-008 | - | ST-API08-008-BE-01 |
| `deploy/onprem/compose.onprem.yml` | new | `recognition_api` (4 cores, 6 GB), `admin_api`, `worker`, `scheduler`, PostgreSQL 16 with pgvector on a local encrypted volume, local Redis, Nginx; images loaded from the bundle, no pull from outside | US-API08-008 | - | ST-API08-008-BE-02 |
| `deploy/onprem/install.sh` | new | The single command: preflight, verify bundle, load images, start, wait for `/health/ready` | US-API08-008 | - | ST-API08-008-BE-03 |
| `deploy/onprem/nginx.conf` | new | TLS reverse proxy; certificate supplied by the customer (TBD-API08-B04) | US-API08-008 | - | ST-API08-008-BE-04 |
| `deploy/onprem/INSTALL-GUIDE.md` | new | Document: who sets up disk encryption, backups, mail relay, time source (HLD 7.6.2) | US-API08-008 | - | ST-API08-008-IN-01 |
| `backend/libs/deployment/__init__.py` | new | Public door; exports `PreflightService`, `BundleVerificationService`, `BundleSigningService`, `ConfigChangeService` | US-API08-008 | - | ST-API08-008-BE-05 |
| `backend/libs/deployment/services/preflight_service.py` | new | `PreflightService`: `check`, `_cores_and_memory`, `_disk_encryption_on`, `_ports_free`. Pure function of host facts passed in; the command collects the facts | US-API08-008 | - | ST-API08-008-BE-06 |
| `backend/apps/control_panel/commands/preflight_command.py` | new (folder holds `.gitkeep` only) | `PreflightCommand`: `run`. Reads cores, memory, disk flags, ports; calls the service; prints the result | US-API08-008 | - | ST-API08-008-BE-07 |
| `backend/structure.config.json` | extend (keep layers; add `deployment` to layer 1 'technical') | Needed so `make lint-structure` accepts the new library | US-API08-008 | - | ST-API08-008-BE-08 |
| `backend/libs/deployment/services/test_preflight_service.py` | new | `TestPreflightService`: `test_small_server_refused`, `test_unencrypted_disk_reported`, `test_reference_server_passes` | US-API08-008 | - | ST-API08-008-BE-09 |
| `backend/tests/api/test_onprem_ready.py` | new | `TestOnPremReady`: `test_ready_probe_after_install` | US-API08-008 | - | ST-API08-008-BE-10 |
| `backend/tests/e2e/test_onprem_install.py` | new | `TestOnPremInstall`: `test_one_command_reaches_ready`, `test_enrol_verify_identify_with_network_off`. Clean virtual server of 8 cores and 16 GB; network switched off after the images are loaded | US-API08-008 | - | ST-API08-008-BE-11 |


**Steps of `install.sh (the single command)`**

| # | Step | Depends on |
|---|---|---|
| 1 | Run `PreflightCommand`: 8 cores, 16 GB, ports free, disk encryption flag reported (control A02, blue). | PreflightService.check |
| 2 | Run `VerifyBundleCommand` on the bundle; refuse and stop on a bad signature (control A08). | BundleVerificationService.verify_update_bundle (story 009) |
| 3 | Load the images from the bundle; no outside pull. | compose.onprem.yml |
| 4 | Start the services; models are inside the image; the ready probe stays 'not ready' until they are loaded and hash-checked. | ModelIntegrityService.verify_all |
| 5 | Wait for `/health/ready`; print the address and where the guide is. | HealthService.ready |


**Status: start of one instance**

```mermaid
stateDiagram-v2
    [*] --> Starting
    Starting --> CheckingSettings: process up
    CheckingSettings --> Refused: bad value or missing secret (names the setting)
    CheckingSettings --> LoadingModels: settings and secrets valid
    LoadingModels --> Refused: model hash does not match
    LoadingModels --> NotReady: models loading
    NotReady --> Ready: models loaded, database and cache reachable
    Ready --> NotReady: a dependency goes down
    Refused --> [*]: clear message, no default used
```

### 6.9 Signed update bundle, checked model files, components list

The bundle is signed at release and verified before install (Ed25519, {blue}suggested{/blue}; needs the library `cryptography`, a new dependency covered by the dependency audit). Model hash checks at start belong to EPIC-SEC-01 and are reused; this epic adds the manifest and the proof.

**Layer:** Back end library `libs/deployment`, commands, scripts. **Stories:** US-API08-009.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/deployment/services/bundle_signing_service.py` | new | `BundleSigningService`: `sign`. Run in the pipeline at release; the private key comes from `SigningKeyPort` | US-API08-009 | C-API08-06 | ST-API08-009-BE-01 |
| `backend/libs/deployment/services/bundle_verification_service.py` | new | `BundleVerificationService`: `verify_update_bundle`, `_check_signature`, `_check_file_hashes`. Refuses an unsigned or changed bundle and changes nothing | US-API08-009 | C-API08-06 | ST-API08-009-BE-02 |
| `backend/libs/deployment/errors/bundle_signature_exception.py` | new | `BundleSignatureException`. One reason per file (rule B7) | US-API08-009 | C-API08-06 | ST-API08-009-BE-03 |
| `backend/libs/deployment/ports/signing_key_port.py` | new | `SigningKeyPort`: `private_key`, `public_key`. Private key from the pipeline secret store; public key is inside the package | US-API08-009 | C-API08-06 | ST-API08-009-BE-04 |
| `backend/libs/deployment/ports/signing_key_fakes.py` | new | `InMemorySigningKey`: `private_key`, `public_key`. Test stand-in | US-API08-009 | C-API08-06 | ST-API08-009-BE-05 |
| `backend/libs/deployment/services/release_inventory_service.py` | new | `ReleaseInventoryService`: `build`. Components and versions of the package, attached to the release | US-API08-009 | - | ST-API08-009-BE-06 |
| `backend/apps/control_panel/commands/sign_bundle_command.py` | new | `SignBundleCommand`: `run` | US-API08-009 | C-API08-06 | ST-API08-009-BE-07 |
| `backend/apps/control_panel/commands/verify_bundle_command.py` | new | `VerifyBundleCommand`: `run`. Called by `install.sh` before anything is installed | US-API08-009 | C-API08-06 | ST-API08-009-BE-08 |
| `backend/models/model_manifest.json` | new (folder holds `.gitkeep`; the `.onnx` files are fetched at build and never committed) | Name and SHA-256 of each model file; read by `ModelIntegrityService.verify_all` of EPIC-SEC-01 | US-API08-009 | - | ST-API08-009-BE-09 |
| `backend/pyproject.toml` | extend (keep dependencies; add `cryptography`) | One new library; the lock file is regenerated with `uv lock` | US-API08-009 | - | ST-API08-009-BE-10 |
| `backend/tests/security/test_update_bundle.py` | new | `TestUpdateBundle`: `test_unsigned_bundle_refused_nothing_changes`, `test_changed_bundle_refused` | US-API08-009 | C-API08-06 | ST-API08-009-BE-11 |
| `backend/tests/security/test_model_hash_check.py` | new | `TestModelHashCheck`: `test_changed_model_file_refuses_start_with_clear_message` | US-API08-009 | - | ST-API08-009-BE-12 |
| `backend/tests/security/test_release_inventory.py` | new | `TestReleaseInventory`: `test_components_list_exists_and_scan_has_no_critical_or_high_with_fix` | US-API08-009 | - | ST-API08-009-BE-13 |


**Steps of `BundleVerificationService.verify_update_bundle`**

| # | Step | Depends on |
|---|---|---|
| 1 | Read the manifest and the signature file from the bundle. | bundle layout |
| 2 | `_check_signature`: verify the signature over the manifest with the public key inside the package; failure raises `BundleSignatureException` (control A08). | SigningKeyPort.public_key |
| 3 | `_check_file_hashes`: compare the SHA-256 of every file with the manifest; any difference raises the same exception (control A08). | hashlib |
| 4 | Only after both checks return control to the install script; nothing was written before this point. | install.sh |

### 6.10 Same features in both delivery modes, same security controls

Both modes come from one release. The proof compares the generated route lists and the console menus and runs the cloud security suite against the on-premise instance. Whether the platform console ships on-premise is open (TBD-API08-B05); a small policy holds the answer so it is one switch, not scattered code.

**Layer:** Tests and one policy. **Stories:** US-API08-010.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/deployment/policies/deployment_mode_policy.py` | new | `DeploymentModePolicy`: `is_platform_console_enabled`. Stand-in answer: `True` in both modes; {blue}suggested{/blue}: on-premise ships one tenant and a local platform administrator (TBD-API08-B05) | US-API08-010 | - | ST-API08-010-BE-01 |
| `backend/tests/e2e/test_route_parity.py` | new | `TestRouteParity`: `test_openapi_routes_identical_cloud_and_onprem`, `test_console_menus_identical` | US-API08-010 | - | ST-API08-010-IN-01 |
| `backend/tests/security/test_onprem_security_suite.py` | new | `TestOnPremSecuritySuite`: `test_same_refusals_tenant_checks_and_error_bodies` | US-API08-010 | - | ST-API08-010-IN-02 |
| `backend/tests/api/test_mode_policy.py` | new | `TestModePolicy`: `test_only_settings_differ` | US-API08-010 | - | ST-API08-010-IN-03 |

### 6.11 Reference server load run

A run on the reference server (8 cores, 16 GB) reports the measured checks a second against the target 15 to 25. The load tool and profile belong to EPIC-API-09 (US-API09-016, 017); until they exist a small request loop is the stand-in.

**Layer:** Test script and report. **Stories:** US-API08-011.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/tests/load/reference_server_run.py` | new (folder holds `.gitkeep` only) | `ReferenceServerRun`: `execute`, `_simple_loop`. Uses the Locust profile of EPIC-API-09 when it exists; `_simple_loop` is the stand-in | US-API08-011 | - | ST-API08-011-IN-01 |
| `backend/tests/e2e/test_reference_run_report.py` | new | `TestReferenceRunReport`: `test_report_states_measured_figure_against_target` | US-API08-011 | - | ST-API08-011-IN-02 |
| `backend/tests/api/test_reference_run_install.py` | new | `TestReferenceRunInstall`: `test_run_starts_after_install` | US-API08-011 | - | ST-API08-011-IN-03 |

### 6.12 Thresholds and limits come from settings; bad values stop the start

The loader builds every settings class, validates type and range and refuses to start when anything is wrong, naming each setting (contract C-API08-05). Global defaults are settings (a restart applies a change); per-site and per-tenant values stay stored data in the database (TBD-API08-B06).

**Layer:** Back end `config/`. **Stories:** US-API08-012.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/config/base.py` | new | `FdapiSettings`. Base of the six settings classes; reads environment variables with `pydantic-settings`; only place that reads the environment (rule B12) | US-API08-012 | C-API08-05 | ST-API08-012-BE-01 |
| `backend/config/limits.py` | new | `LimitSettings`: `match_threshold`, `live_pass_mark`, `presence_limits`, `request_limit_per_minute`, `bulk_upload_max`, `key_cache_seconds`, `validate_production`. Defaults: 0.42, HLD 12.2 thresholds, detector 0.72, face height 18 % (20 % at enrolment), centre zone 32 %, pose 22/22/20, dominance 1.8, 600 a minute, 500 photos, 60 s | US-API08-012 | C-API08-05 | ST-API08-012-BE-02 |
| `backend/config/loader.py` | new | `SettingsLoader`: `load_settings`, `_collect_problems`. Owner of C-API08-05; the only way the apps get settings | US-API08-012 | C-API08-05 | ST-API08-012-BE-03 |
| `.env.example` | extend (keep: 7 names with empty values) | Names only; add the limit names and `SECRET_SOURCE`; never a value | US-API08-012 | C-API08-05 | ST-API08-012-BE-04 |
| `backend/config/test_loader.py` | new | `TestSettingsLoader`: `test_bad_value_names_the_setting`, `test_valid_values_load` | US-API08-012 | C-API08-05 | ST-API08-012-BE-05 |
| `backend/tests/api/test_settings_change_without_build.py` | new | `TestSettingsChangeWithoutBuild`: `test_new_threshold_applies_after_restart_without_build` | US-API08-012 | C-API08-05 | ST-API08-012-BE-06 |
| `backend/tests/security/test_settings_only_in_config.py` | new | `TestSettingsOnlyInConfig`: `test_no_environment_read_outside_config`, `test_no_production_value_in_repository`. Backed by the structure checker rule B12 (`make lint-structure`) | US-API08-012 | C-API08-05 | ST-API08-012-BE-07 |
| `backend/tests/security/test_limits_not_off_in_production.py` | new | `TestLimitsNotOffInProduction`: `test_zero_unlimited_or_disabled_refuses_start` | US-API08-012 | C-API08-05 | ST-API08-012-BE-08 |


**Steps of `SettingsLoader.load_settings(environment)`**

| # | Step | Depends on |
|---|---|---|
| 1 | Read the environment through `FdapiSettings` (the only reader). | FdapiSettings |
| 2 | Build `AppSettings`, `AuthSettings`, `DatabaseSettings`, `CacheSettings`, `ModelSettings`, `LimitSettings`; a missing or non-numeric value is a problem naming the setting (control A05). | settings classes of slices 6.5 and 6.12 |
| 3 | `LimitSettings.validate_production`: a request, size or bulk limit of zero, unlimited or disabled is a problem in production (control A04, blue). | LimitSettings.validate_production |
| 4 | `ProductionProfile.check` adds its problems. | ProductionProfile.check |
| 5 | `_collect_problems` returns all of them; when not empty raise one start-up error that lists them; the service stops and no default is used. | standard failure body (no stack, no secret) |

### 6.13 Secrets come from the secret store and never from code

In the cloud the task definition injects each secret from the managed secret store as an environment value at start, so the application needs no cloud library. On-premise the secrets are files with owner-only rights read through `FileSecretSource` (suggested; TBD-API08-B08). The 'admin master key' is not defined in any document (TBD-API08-B07), so no setting is created for it.

**Layer:** Back end `config/`, infrastructure, tests. **Stories:** US-API08-013.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/config/secret_source.py` | new | `EnvSecretSource`: `read`; `FileSecretSource`: `read`. `read(name)` returns the value or raises `MissingSecretException`; `FileSecretSource` reads `<NAME>_FILE` | US-API08-013 | C-API08-05 | ST-API08-013-BE-01 |
| `backend/libs/common/errors/missing_secret_exception.py` | new (extends the base exception of EPIC-SEC-01) | `MissingSecretException`. Message names the secret, never a value | US-API08-013 | C-API08-05 | ST-API08-013-BE-02 |
| `infra/terraform/secrets.tf` | new | Secret store entries and the injection into the task definitions | US-API08-013 | - | ST-API08-013-BE-03 |
| `backend/config/test_secret_source.py` | new | `TestSecretSource`: `test_env_value_read`, `test_file_value_read`, `test_missing_secret_raises` | US-API08-013 | C-API08-05 | ST-API08-013-BE-04 |
| `backend/tests/api/test_secret_rotation.py` | new | `TestSecretRotation`: `test_rotated_secret_used_after_restart_without_rebuild`, `test_missing_secret_stops_start`, `test_missing_secret_message_clear` | US-API08-013 | C-API08-05 | ST-API08-013-BE-05 |
| `backend/tests/security/test_no_secret_in_repo.py` | new | `TestNoSecretInRepo`: `test_repo_images_fixtures_logs_hold_no_secret`, `test_env_example_holds_names_only`. Runs the secrets-scan gate of EPIC-SEC-01 and the name-only check | US-API08-013 | - | ST-API08-013-BE-06 |

### 6.14 Record a change of a threshold or limit

{blue}Suggested{/blue}: a change of a threshold or limit in production leaves a line (who, what, old value, new value, when) in the change record that is attached to the release. The stage is added to the pipeline definition that EPIC-SEC-01 creates.

**Layer:** Library service, command, pipeline stage. **Stories:** US-API08-014.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/libs/deployment/services/config_change_service.py` | new | `ConfigChangeService`: `record`. Appends one JSON line; no secret value is written (only the setting name and, for limits, the numbers) | US-API08-014 | - | ST-API08-014-BE-01 |
| `backend/apps/control_panel/commands/record_config_change_command.py` | new | `RecordConfigChangeCommand`: `run`. Called by the pipeline stage | US-API08-014 | - | ST-API08-014-BE-02 |
| `Jenkinsfile` | extend (file is created by EPIC-SEC-01 'Pipeline gates'; this epic adds the stage `record-config-change`) | Stand-in until the file exists: the stage is written as a script step in this epic's own `deploy/pipeline/record_config_change.groovy` | US-API08-014 | - | ST-API08-014-BE-03 |
| `backend/tests/security/test_config_change_record.py` | new | `TestConfigChangeRecord`: `test_change_leaves_who_what_when_old_new`, `test_no_secret_value_in_record` | US-API08-014 | - | ST-API08-014-BE-04 |

### 6.15 Hosting-mode test pack

One pack collects the contract, e2e and API checks of this epic for both modes and compares them with the criteria. It adds no product class.

**Layer:** Test pack. **Stories:** US-API08-015.

| File | Action | Class and methods | Story | Contract | Sub-task |
|---|---|---|---|---|---|
| `backend/tests/api/test_contracts_api08.py` | new | `TestContractsApi08`: `test_c_api08_01_live`, `test_c_api08_02_ready`, `test_c_api08_03_metrics`, `test_c_api08_04_build_key`, `test_c_api08_05_load_settings`, `test_c_api08_06_verify_bundle` | US-API08-015 | C-API08-01, C-API08-02, C-API08-03, C-API08-04, C-API08-05, C-API08-06 | ST-API08-015-IN-01 |
| `backend/tests/e2e/test_hosting_mode_pack.py` | new | `TestHostingModePack`: `test_cloud_mode_reports_meet_criteria`, `test_onprem_mode_reports_meet_criteria` | US-API08-015 | - | ST-API08-015-IN-02 |
| `backend/tests/api/test_pack_collects_reports.py` | new | `TestPackCollectsReports`: `test_all_stories_reports_present` | US-API08-015 | - | ST-API08-015-IN-03 |

### 6.Z Story to slice map

| Story | Name | Slice | Sub-tasks | Story criteria served |
|---|---|---|---|---|
| US-API08-001 | Health and metrics calls | 6.1 | ST-API08-001-BE-01, ST-API08-001-BE-02, ST-API08-001-BE-03, ST-API08-001-BE-04, ST-API08-001-BE-05, ST-API08-001-BE-06, ST-API08-001-BE-07, ST-API08-001-BE-08, ST-API08-001-BE-09, ST-API08-001-BE-10 | AC-API08-001-01, AC-API08-001-02 |
| US-API08-002 | Tenants are kept apart on every call | 6.2 | ST-API08-002-BE-01, ST-API08-002-BE-02, ST-API08-002-BE-03, ST-API08-002-BE-04, ST-API08-002-BE-05 | AC-API08-002-01, AC-API08-002-02, AC-API08-002-03 |
| US-API08-003 | Cache entries and stored objects are tenant-prefixed | 6.3 | ST-API08-003-BE-01, ST-API08-003-BE-02, ST-API08-003-BE-03, ST-API08-003-BE-04, ST-API08-003-BE-05 | AC-API08-003-01 |
| US-API08-004 | Cloud service in India with managed, closed data stores | 6.4 | ST-API08-004-BE-01, ST-API08-004-BE-02, ST-API08-004-BE-03, ST-API08-004-BE-04, ST-API08-004-BE-05, ST-API08-004-BE-06, ST-API08-004-BE-07, ST-API08-004-BE-08, ST-API08-004-BE-09 | AC-API08-004-01, AC-API08-004-02, AC-API08-004-03 |
| US-API08-005 | Closed production configuration and encryption settings | 6.5 | ST-API08-005-BE-01, ST-API08-005-BE-02, ST-API08-005-BE-03, ST-API08-005-BE-04, ST-API08-005-BE-05, ST-API08-005-BE-06, ST-API08-005-BE-07, ST-API08-005-BE-08, ST-API08-005-BE-09, ST-API08-005-BE-10, ST-API08-005-BE-11, ST-API08-005-BE-12 | AC-API08-005-01, AC-API08-005-02 |
| US-API08-006 | Scale out with load without session state | 6.6 | ST-API08-006-BE-01, ST-API08-006-BE-02, ST-API08-006-BE-03 | AC-API08-006-01 |
| US-API08-007 | Confirm the hosting provider and region | 6.7 | ST-API08-007-IN-01, ST-API08-007-IN-02, ST-API08-007-IN-03 | AC-API08-007-01 |
| US-API08-008 | One-command on-premise package that needs no outside connection | 6.8 | ST-API08-008-BE-01, ST-API08-008-BE-02, ST-API08-008-BE-03, ST-API08-008-BE-04, ST-API08-008-IN-01, ST-API08-008-BE-05, ST-API08-008-BE-06, ST-API08-008-BE-07, ST-API08-008-BE-08, ST-API08-008-BE-09, ST-API08-008-BE-10, ST-API08-008-BE-11 | AC-API08-008-01, AC-API08-008-02, AC-API08-008-03 |
| US-API08-009 | Signed update bundle and checked model files | 6.9 | ST-API08-009-BE-01, ST-API08-009-BE-02, ST-API08-009-BE-03, ST-API08-009-BE-04, ST-API08-009-BE-05, ST-API08-009-BE-06, ST-API08-009-BE-07, ST-API08-009-BE-08, ST-API08-009-BE-09, ST-API08-009-BE-10, ST-API08-009-BE-11, ST-API08-009-BE-12, ST-API08-009-BE-13 | AC-API08-009-01, AC-API08-009-02, AC-API08-009-03 |
| US-API08-010 | Same features in both delivery modes and same security controls | 6.10 | ST-API08-010-BE-01, ST-API08-010-IN-01, ST-API08-010-IN-02, ST-API08-010-IN-03 | AC-API08-010-01, AC-API08-010-02 |
| US-API08-011 | Reference server load run | 6.11 | ST-API08-011-IN-01, ST-API08-011-IN-02, ST-API08-011-IN-03 | AC-API08-011-01 |
| US-API08-012 | Thresholds and limits come from settings and bad values stop the start | 6.12 | ST-API08-012-BE-01, ST-API08-012-BE-02, ST-API08-012-BE-03, ST-API08-012-BE-04, ST-API08-012-BE-05, ST-API08-012-BE-06, ST-API08-012-BE-07, ST-API08-012-BE-08 | AC-API08-012-01, AC-API08-012-02, AC-API08-012-03, AC-API08-012-04 |
| US-API08-013 | Secrets come from the secret store and never from code | 6.13 | ST-API08-013-BE-01, ST-API08-013-BE-02, ST-API08-013-BE-03, ST-API08-013-BE-04, ST-API08-013-BE-05, ST-API08-013-BE-06 | AC-API08-013-01, AC-API08-013-02, AC-API08-013-03, AC-API08-013-04 |
| US-API08-014 | Record a change of a threshold or limit | 6.14 | ST-API08-014-BE-01, ST-API08-014-BE-02, ST-API08-014-BE-03, ST-API08-014-BE-04 | AC-API08-014-01 |
| US-API08-015 | Hosting-mode test pack | 6.15 | ST-API08-015-IN-01, ST-API08-015-IN-02, ST-API08-015-IN-03 | AC-API08-015-01, AC-API08-015-02 |

## 7. Contract ownership

Contract tables are not repeated; they are in `stories.json` and the stories document. One owner per contract.

| Contract | Route or call | Owner | Slice | Sub-task |
|---|---|---|---|---|
| C-API08-01 | GET /health/live | Owned by EPIC-API-06 C-API06-01; reference-only here (stand-in: fixed-status `live` function in `health_router.py` of slice 6.1) | 6.1 | ST-API08-001-BE-01 |
| C-API08-02 | GET /health/ready | Owned by EPIC-API-06 C-API06-02; reference-only here (stand-in: fixed-status `ready` function in slice 6.1) | 6.1 | ST-API08-001-BE-01 |
| C-API08-03 | GET /metrics | Owned by EPIC-API-06 C-API06-03; reference-only here (stand-in: fixed-text `metrics` function behind `MetricsAccessDependency` in slice 6.1) | 6.1 | ST-API08-001-BE-01 |
| C-API08-04 | CALL libs/cache: build_key(tenant, name) | This epic (US-API08-003) | 6.3 | ST-API08-003-BE-01 |
| C-API08-05 | CALL config: load_settings(environment) | This epic (US-API08-012) | 6.12 | ST-API08-012-BE-01 |
| C-API08-06 | CALL deployment: verify_update_bundle(bundle) | This epic (US-API08-009) | 6.9 | ST-API08-009-BE-01 |

C-API08-04, -05 and -06 are calls inside the product (key builder, settings loader, bundle check), written as contracts so each has one owner and a contract test. C-API08-05 is also used by slices 6.5 and 6.13 (settings classes and secret source); its owner story is US-API08-012.

## 7a. Security controls (OWASP control table)

One row per control, grouped by code. Codes are an internal tag of the secure coding baseline; this is not a statement of compliance or certification. `Reuse` rows name the platform class and its epic (EPIC-SEC-01 unless stated); the sub-task is the row of this LLD that wires or proves the control.

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | Tenant comes from the credential; a tenant id in path, query or body is ignored or refused | US-API08-002 | TenantScopeService.resolve_tenant | ST-API08-002-BE-03 | AC-SEC-API-08-01 | Reuse TenantScopeService (EPIC-SEC-01) |
| A01 | Row-level security is the second lock when a query has no tenant filter | US-API08-002 | SessionService.begin_for_tenant | ST-API08-002-BE-04 | AC-SEC-API-08-02 | Reuse SessionService and migration 0006 (EPIC-SEC-01) |
| A01 | Cache keys and object paths start with the tenant; tenant A cannot read tenant B's entry | US-API08-003 / C-API08-04 | CacheKeyService.build_key | ST-API08-003-BE-01 | AC-SEC-API-08-03 | New |
| A01 | {blue}`/metrics` is refused outside the platform network{/blue} | US-API08-001 / C-API08-03 | InternalNetworkPolicy.is_internal | ST-API08-001-BE-05 | AC-SEC-API-08-07 | {blue}New{/blue} |
| A01 | The on-premise instance gives the same refusals and tenant checks as the cloud | US-API08-010 | TestOnPremSecuritySuite.test_same_refusals_tenant_checks_and_error_bodies | ST-API08-010-IN-02 | AC-SEC-API-08-11 | New (test over the controls of EPIC-SEC-01) |
| A02 | Database, backups and object storage encrypted with managed keys; secure transport at edge, database and cache | US-API08-005 | TestEncryptionSettings.test_database_backups_object_storage_encrypted_with_managed_keys | ST-API08-005-BE-12 | AC-SEC-API-08-06 | Reuse Container and infrastructure settings (EPIC-SEC-01); written in kms.tf |
| A02 | {blue}On-premise database disk and backups are encrypted; the guide says who sets it up{/blue} | US-API08-008 | PreflightService._disk_encryption_on | ST-API08-008-BE-06 | AC-SEC-API-08-12 | {blue}New{/blue} |
| A02 | No secret in repository, images, fixtures or logs; secrets arrive from the store | US-API08-013 | EnvSecretSource.read | ST-API08-013-BE-01 | AC-SEC-API-08-13 | New (scan gate reused from EPIC-SEC-01) |
| A04 | {blue}A request, size or bulk limit set to zero, unlimited or disabled stops the start in production{/blue} | US-API08-012 / C-API08-05 | LimitSettings.validate_production | ST-API08-012-BE-02 | AC-SEC-API-08-15 | {blue}New{/blue} |
| A05 | Only the load balancer is public; database, cache and tasks accept the application zone only | US-API08-004 | TestPublicExposure.test_only_load_balancer_answers | ST-API08-004-BE-09 | AC-SEC-API-08-04 | New (network.tf); proof test |
| A05 | Production profile is closed: no default credentials, docs off, non-root, least privilege | US-API08-005 / C-API08-05 | ProductionProfile.check | ST-API08-005-BE-06 | AC-SEC-API-08-05 | New (with container settings of EPIC-SEC-01) |
| A05 | {blue}`/health/live` and `/health/ready` answer with a status only; no version, setting or dependency detail{/blue} | US-API08-001 / C-API08-01, C-API08-02 | HealthService.ready | ST-API08-001-BE-03 | AC-SEC-API-08-07 | {blue}New{/blue} (extends EPIC-API-06 service) |
| A05 | Same security controls and error bodies in the on-premise instance | US-API08-010 | ErrorPresenter.present | ST-API08-010-IN-02 | AC-SEC-API-08-11 | Reuse ErrorPresenter (EPIC-SEC-01) |
| A05 | No secret value or setting in any failure body; `.env.example` holds names only | US-API08-013 | TestNoSecretInRepo.test_env_example_holds_names_only | ST-API08-013-BE-06 | AC-SEC-API-08-13 | New (test) |
| A05 | Settings are read only in the configuration folder; no production value in the repository | US-API08-012 / C-API08-05 | SettingsLoader.load_settings | ST-API08-012-BE-03 | AC-SEC-API-08-14 | New |
| A05 | Any start-up or call failure gives the standard failure body without stack, path, setting or secret | US-API08-001 | ErrorPresenter.present | ST-API08-001-BE-09 | AC-SEC-API-08-17 | Reuse ErrorPresenter (EPIC-SEC-01) |
| A06 | Components list per release; image scan has no critical or high finding with a fix | US-API08-009 | ReleaseInventoryService.build | ST-API08-009-BE-06 | AC-SEC-API-08-10 | New (scan and bill of materials gates reused from EPIC-SEC-01) |
| A08 | An unsigned or changed update bundle is refused and nothing changes | US-API08-009 / C-API08-06 | BundleVerificationService.verify_update_bundle | ST-API08-009-BE-02 | AC-SEC-API-08-08 | New |
| A08 | A changed model file refuses the start with a clear message (hash checked at start) | US-API08-009 | ModelIntegrityService.verify_all | ST-API08-009-BE-12 | AC-SEC-API-08-09 | Reuse ModelIntegrityService (EPIC-SEC-01) |
| A09 | {blue}A change of a threshold or limit is recorded (who, what, when)  in the change record{/blue} | US-API08-014 | ConfigChangeService.record | ST-API08-014-BE-01 | AC-SEC-API-08-16 | {blue}New{/blue} |
| A03 | N/A | - | N/A | - | - | This epic adds no request field or form; validation of settings at start is under A05 (AC-SEC-API-08-14, 15) and request schemas are EPIC-SEC-01 |
| A07 | N/A | - | N/A | - | - | No sign-in route is added; console sign-in is EPIC-LGN-01 |
| A10 | N/A | - | N/A | - | - | The service calls only addresses in its configuration; outside-call timeouts and limits are EPIC-SEC-01 (AC-SEC-PLT-52, 53) |

## 8. Integration and Dependencies

### 8.1 What this epic needs from others

| Needs | From (epic) | Status | Where used | How reached | Stand-in until it exists |
|---|---|---|---|---|---|
| Tenant filter, row-level security, session service, header set, standard error body, scan gates | EPIC-SEC-01 | INTERNAL-CONFIRMED (LLD in parallel) | 6.2, 6.3, 6.5, 6.9, 6.13 | Public doors of `libs.access`, `libs.database`, `libs.common` | Fakes in tests; `FileSecretSource` and in-memory settings |
| Health and metrics routes and services | EPIC-API-06 | INTERNAL-CONFIRMED | 6.1 | C-API06-01 to -03 | Fixed-status functions in `health_router.py` |
| Limits and per-site policy stored as data | EPIC-PLT-02, EPIC-TEN-06 | INTERNAL-CONFIRMED | 6.12 | Database, read by `libs.tenants`, `libs.policy` | Defaults in `LimitSettings` only |
| Load, security and install tests | EPIC-API-09 | INTERNAL-CONFIRMED | 6.6, 6.11, 6.15 | Test folders | `ReferenceServerRun._simple_loop` |
| Hosting provider, region and account | ABC (Q-011, G.1-01); AWS Mumbai assumed | EXTERNAL-CONFIRMED (assumption) | 6.4, 6.7 | `variables.tf` default | Assumed region marked 'to confirm' |
| Customer server, backup storage, mail relay (on-premise) | Customer (HLD 7.6.2) | EXTERNAL-CONFIRMED | 6.8 | Install guide | Substitutes listed in 8.3 |
| Preview and benchmark platforms (Railway, Modal) | HLD 7.6.3 | EXTERNAL-CONFIRMED | 6.15 | Previews only; never customer production data | - |
| Monitoring (Prometheus, CloudWatch, Grafana) | HLD 7.10 | EXTERNAL-CONFIRMED | 6.1 | Scrapes `/metrics` | - |
| Identity provider (optional) | EPIC-LGN-01 if ABC chooses single sign-on (Q-IAM-01) | INTERNAL-TBD-Future | - | OIDC or SAML port | None built; see 8.3 |

### 8.2 What other epics need from this one

| Epic | Needs | What this epic gives | Slice |
|---|---|---|---|
| EPIC-API-07 | TLS, encryption at rest and key handling set up (proved there) | `kms.tf`, `TransportSettings` hooks, `ProductionProfile` | 6.5 |
| EPIC-API-09 | Environments, scaling and the on-premise package under test | `autoscaling.tf`, `compose.onprem.yml`, `install.sh` | 6.6, 6.8 |
| EPIC-API-05 | Same health routes and contract in both modes | Route parity test | 6.10 |
| EPIC-TEN-05, EPIC-SEC-01 | Tenant-prefixed cache keys | `CacheKeyService` | 6.3 |
| EPIC-PLT-01, PLT-02, TEN-06 | Global defaults from settings | `LimitSettings` | 6.12 |
| All epics | Typed settings and secrets | `SettingsLoader`, `SecretSource` | 6.12, 6.13 |
| EPIC-TEN-07 | Audit retention differs on-premise (OI-004) | Log retention setting, default 3 months, changed by the customer (Appendix B B-11) | 6.12 |

### 8.3 TBD references, ports and stand-ins

Every TBD of the stories and every TBD-Future of the epic is listed. A port is a named interface; the stand-in lets work go on. Nothing here blocks the build.

| TBD | What is open | Port or setting (named interface) | Stand-in | Resolved when |
|---|---|---|---|---|
| TBD-API08-B09 | Guard of `/metrics` (B-09) | `MetricsAccessDependency`, `InternalNetworkPolicy`, setting `METRICS_ALLOWED_CIDRS` | Platform network only | Confirmed in this LLD review |
| TBD-API08-B01 | Provider and region (B-01, Q-011) | Variable `region` in `variables.tf`; decision record | AWS `ap-south-1` assumed, marked 'to confirm' | ABC answers Q-011 |
| TBD-API08-B02 | Scaling rules (B-02) | Variables of `autoscaling.tf` | `recognition_api` 2 to 8, `worker` 1 to 3 | Tuned after the load test (HLD 7.3) |
| TBD-API08-B03 | Package form and install tool (B-03) | `install.sh` and `compose.onprem.yml` | Docker Compose on one server, one install script, no licence check | ABC and the on-premise customer decide |
| TBD-API08-B04 | On-premise substitutes for outside services (B-04) | Settings `MAIL_RELAY`, `TIME_SOURCE`; customer certificate in `nginx.conf` | Customer mail relay, local time source, customer certificate | Customer answers |
| TBD-API08-B05 | Platform console on-premise (B-05) | `DeploymentModePolicy.is_platform_console_enabled` | Returns true; {blue}suggested{/blue}: one tenant and a local platform administrator | ABC answers |
| TBD-API08-B06 | Split between settings and stored policy (B-06) | `LimitSettings` for global defaults; database for per-site and per-tenant values | Defaults in settings (restart applies), per-site and per-tenant in the database (no restart) | List confirmed in this LLD review |
| TBD-API08-B07 | Meaning of the 'admin master key' (B-07) | No setting created | Not read at start; the name is kept out of `.env.example` | ABC or HLD defines it, or the name is removed |
| TBD-API08-B08 | On-premise secret store (B-08) | `SecretSource` with `FileSecretSource` | Files with owner-only rights read through `<NAME>_FILE` | Customer vault named |
| TBD-Future (identity provider) | Single sign-on through OIDC or SAML (Q-IAM-01) | `IdentityProviderPort` named in EPIC-LGN-01; none created here | Local sign-in only (EPIC-LGN-01) | ABC chooses single sign-on |

### 8.4 Risks

| Risk | Effect | Handling in the design |
|---|---|---|
| Provider, region and account not confirmed (Q-011) | Cost, responsibility and data residency may change | One variable and a decision record; plan test passes with a note while open |
| Model licences may block commercial or on-premise delivery (HLD 15.2 risk 2) | On-premise package cannot ship | Model port stays open (rule B18); manifest lists each file |
| Cold start with models delays failover | Slow recovery in a rush | Models baked in; ready probe stays 'not ready' until loaded |
| {blue}On-premise server is a single point of failure{/blue} | {blue}Availability depends on the customer{/blue} | {blue}Stated in the install guide; second server offered{/blue} |
| New library `cryptography` and a new top-level folder | Dependency and structure surprises | Dependency audit gate (EPIC-SEC-01); folders raised as design question Q1 |

## 9. Build order

By dependency, not by story number. Sprint allocation comes at sprint planning.

| Step | Build | Stories | Needs first |
|---|---|---|---|
| 1 | Settings classes, loader, production profile, secret source | US-API08-005, 012, 013 | Base exception (EPIC-SEC-01) |
| 2 | Cache key builder and cache service change | US-API08-003 | - |
| 3 | Health router stand-ins and metrics guard | US-API08-001 | Step 1 |
| 4 | Dockerfile, infrastructure code (network, edge, compute, database, cache, kms, iam, secrets, autoscaling) | US-API08-004, 005, 006, 013 | Step 1 |
| 5 | `libs/deployment`: preflight, signing, verification, inventory, policies, config change | US-API08-008, 009, 010, 014 | Step 1; structure line |
| 6 | On-premise package and install script | US-API08-008 | Step 5; models baked in (EPIC-SEC-01) |
| 7 | Isolation, parity and security proof tests | US-API08-002, 010 | Steps 1 to 6; EPIC-SEC-01 |
| 8 | Decision record, reference run, test pack | US-API08-007, 011, 015 | Steps 4 and 6; EPIC-API-09 load profile |

## 10. Test plan summary

Counts are taken from the test plans of the 15 stories (`TC-API08-nnn-<letter>nn`). Each AC-SEC criterion of section 7a has an S case.

| Type | Letter | Tool | Count | Source of the count | Result folder |
|---|---|---|---|---|---|
| Unit (back end) | J | pytest | 11 | Stories' test plans (the stories say Jest unit; read as pytest unit) | docs/releases/R<n>/sprints/S<nn>/test-results/unit-backend/ |
| API | P | pytest + httpx | 16 | Stories' test plans | .../test-results/api-pytest/ |
| End to end | E | pytest e2e; Playwright for console journeys | 5 | Stories' test plans | .../test-results/e2e/ |
| Contract | C | pytest contract tests | 12 | Stories' test plans | .../test-results/api-pytest/ |
| Security | S | pytest (tests/security) | 17 | Stories' test plans; each AC-SEC criterion of section 7a has one S case | .../test-results/security/ |
| UX per screen state | UX | Playwright | 0 | No screen in this epic | - |

Total cases in the stories' test plans: **61**. The dedicated OWASP, negative-case and performance suites (letters O, N, F) are listed by name once their skills exist; until then the S cases of section 7a stand in.

| Story | J | P | E | C | S | Total |
|---|---|---|---|---|---|---|
| US-API08-001 | 0 | 0 | 0 | 3 | 2 | 5 |
| US-API08-002 | 1 | 1 | 0 | 0 | 2 | 4 |
| US-API08-003 | 0 | 0 | 0 | 1 | 1 | 2 |
| US-API08-004 | 2 | 2 | 0 | 0 | 1 | 5 |
| US-API08-005 | 0 | 0 | 0 | 0 | 2 | 2 |
| US-API08-006 | 1 | 1 | 0 | 0 | 0 | 2 |
| US-API08-007 | 0 | 1 | 1 | 0 | 0 | 2 |
| US-API08-008 | 2 | 2 | 0 | 0 | 1 | 5 |
| US-API08-009 | 0 | 0 | 0 | 1 | 3 | 4 |
| US-API08-010 | 0 | 1 | 1 | 0 | 1 | 3 |
| US-API08-011 | 0 | 1 | 1 | 0 | 0 | 2 |
| US-API08-012 | 2 | 2 | 0 | 1 | 2 | 7 |
| US-API08-013 | 3 | 3 | 0 | 0 | 1 | 7 |
| US-API08-014 | 0 | 0 | 0 | 0 | 1 | 1 |
| US-API08-015 | 0 | 2 | 2 | 6 | 0 | 10 |

**Journeys.** No `WF-` journey is crossed (no screen). `IT` journeys: the install-to-ready journey (`TestOnPremInstall`) and the cloud two-tenant journey (`TestTwoTenantsCloud`) are the integration journeys of this epic.

**Where each type lives.** J beside the code (`config/test_*.py`, `libs/*/services/test_*.py`), P in `backend/tests/api`, E in `backend/tests/e2e`, C as `TestContractsApi08` (6 contracts) and the health contract cases, S in `backend/tests/security`. No UX case.

## 11. Open points with a suggested answer

From Appendix B of the epic and the design questions met while writing this LLD. The answer is Suggested; the owner decides.

| No. | Point | Suggested answer |
|---|---|---|
| B-01 | Hosting provider, region and account (Q-011). | {blue}Keep AWS `ap-south-1` assumed; mark FR-039.3 open until ABC answers.{/blue} |
| B-02 | Which services scale, on what measure, to what limit. | {blue}`recognition_api` 2 to 8 and `worker` 1 to 3; measure set after the load test.{/blue} |
| B-03 | Package form and install tool on-premise. | {blue}Docker Compose on one server and one install script; no licence check.{/blue} |
| B-04 | 'No outside connection' against mail, certificates, time. | {blue}Customer mail relay, local time source, customer-supplied certificate.{/blue} |
| B-05 | Platform console on-premise. | {blue}One tenant and a local platform administrator.{/blue} |
| B-06 | Settings against stored policy. | {blue}Global defaults and service limits in settings (restart allowed); per-site and per-tenant values in the database.{/blue} |
| B-07 | 'Admin master key' is not defined. | {blue}Ask what it protects, or remove the name from FR-041.2.{/blue} |
| B-08 | On-premise secret store. | {blue}Files with owner-only rights; note on customer vaults.{/blue} |
| B-09 | `/metrics` scope. | {blue}Platform network only; confirm.{/blue} |
| B-10, B-11, B-12, B-13 | Availability numbers, on-premise log retention, environments list, on-premise backup rule. | {blue}Wait for Q-017; retention a setting with default 3 months; one environments list (see EPIC-API-09 B-03); install check that backup and disk encryption are on.{/blue} |
| Q1 (design) | Two new top-level folders `infra/terraform/` and `deploy/onprem/` are outside `backend/` and `frontend/`; the Project Structure does not list them. | {blue}Add them to the structure document and keep `make check` unchanged (it checks only `backend` and `frontend`).{/blue} |
| Q2 (design) | `libs/deployment` is created now (layer 1) instead of 'if needed'. | {blue}Accept; one line in `structure.config.json`.{/blue} |
| Q3 (design) | Ed25519 signing needs `cryptography`. | {blue}Accept; dependency audit covers it. Alternative: sign with the platform's code-signing tool and verify with `openssl` in `install.sh`.{/blue} |
| Q4 (design) | `Jenkinsfile` is created by EPIC-SEC-01; stage `record-config-change` is added here. | {blue}Keep the stage as a separate script file until the Jenkinsfile exists.{/blue} |
| Q5 (design) | `HealthRouter` is repeated in `admin_api` (an app never imports another app). | {blue}Accept the thin repetition; services are shared in `libs/observability`.{/blue} |
| Q6 (design) | Epic section 9c says the Dockerfile is 'existing, to harden'; the skeleton Dockerfile has six lines and no user or health check. | {blue}Treat as extend.{/blue} |

## 12. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the epic LLD (pass 1, no pseudo-code). |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.
