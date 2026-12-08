# LLD EPIC-SEC-01 Security baseline (platform epic) - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review.

This is the platform security LLD. Every other epic reuses its classes by the names in section 6 and writes only its own screen and API controls. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose, scope, status

**Purpose.** Design once the shared security controls of FDAPI: who may call what, how requests are checked, how sign-in and sessions behave, what is audited and logged, how the service is configured and delivered, and how failures are answered. The 53 criteria `AC-SEC-PLT-01` to `53` are the 53 applicable controls of the secure coding baseline.

**Scope.** Back end (`libs/*`, `apps/*` guards, middleware, presenters), Alembic migrations, pipeline gates, the shared pieces of the console, and the security test set. No screen, no screen picture, no endpoint of its own. The sign-in and second-factor pages are drawn by EPIC-LGN-01 on the classes of slice C and slice H (see section 11, point 12).

| Item | Count |
|---|---|
| Stories | 28 (27 platform back-end stories and 1 integration story) |
| Contracts owned / reference-only | 1 (C-SEC01-01, owner US-SEC01-026) / 0 |
| Screens | 0 |
| Slices | 8 (A to H) |
| Sub-tasks (one per file-table row) | 170 |
| Files (including the unit-test file beside each class) | 367 |
| Production classes and components | 150 (plus 48 test classes and helpers) |
| Control rows in section 7a | 65 (53 criteria, all of A01 to A10) |

**Sources and versions.** Epic v0.1 and stories v0.1 (`docs/Epics/_work/EPIC-SEC-01-security-baseline`), HLD v0.9 with Annexes C, D, G, secure coding baseline v0.1, project structure v0.2, the skeleton under `source-code/` (seen with `ls`), skill `create-epic-lld` v1.4.

**Reading rules.** Paths are relative to `source-code/`. "J" is a back-end unit test (pytest, beside the code); "S" is a security test in `backend/tests/security/`. Sub-task ids are `ST-SEC01-<story no>-<BE|FE|IN>-<nn>`. A row with several files lists them with `<br>`; the file count counts each one.

## 2. Approach in plain words

- **Reuse first.** The skeleton has the empty library doors, the empty app folders and a structure checker. Nothing else exists. Every class here is new; the files that exist are marked Extend.
- **Thin routes.** A router calls one guard (a dependency), one schema and one service. All rules live in `libs`. The guards in `apps/*/dependencies` are 10 to 20 lines.
- **One owner per control.** A control is built once in a library. The two apps carry only thin adapters (middleware, dependencies, presenters). Two apps never import each other, so a thin file that both need exists twice with the same class name (for example `SecurityHeadersMiddleware`).
- **Fail closed.** A check that cannot decide refuses (AC-SEC-PLT-23).
- **Tenant from the credential.** The tenant never comes from a body. A `TenantScope` object is made once per request and handed to every repository; the database adds row-level security as a second lock.
- **Assume, never block.** Work owned by another epic is reached through a named port with a stand-in (section 8).
- **Class limits.** No class passes 250 lines and no method 30 lines. Splits made for that reason: sessions (`SessionService`, `SessionTimePolicy`, `SessionCookieService`); accounts (`SignInService`, `PasswordService`, `UserService`, `InvitationLinkService`); audit (`AuditService`, `AuditChainService`, `AuditVerifyService`, `AuditRetentionService`); outside calls (`OutsideCallService`, `CircuitBreakerService`, `RetryPolicy`); access (`AccessGuardService` over two authentication services).
- **Plain data classes in `libs/common/models`.** The structure document uses `models/` for database tables. `TenantScope`, `Principal`, `StrictRequestModel`, `ListQueryModel` and `ErrorBodyModel` are plain data classes shared by both apps and every lib; they carry the `_model.py` suffix the checker expects. Open point 14.
- **No new library and no layer change.** All 21 libraries already exist in `structure.config.json`; this epic fills `common`, `database`, `cache`, `queues`, `audit`, `observability`, `ml_runtime`, `accounts`, `api_keys`, `tenants` and `access`.

## 3. Reuse and change register

### 3.1 What exists in the skeleton (seen)

| Item | Seen | Platform or domain | Action |
|---|---|---|---|
| `backend/libs/<lib>/__init__.py` (21 libraries) | Empty door, `__all__: list[str] = []` | Platform | Extend: 11 doors get their `__all__` (rows marked door) |
| `backend/apps/{admin_api,recognition_api}/main.py` | `create_app()` raises `NotImplementedError` | Platform | Extend (row `create_app`) |
| `apps/*/dependencies`, `middleware`, `presenters`, `schemas` | `.gitkeep` only | Platform | New files; delete the `.gitkeep` in each folder (rule G5) |
| `backend/apps/*/routers/**` | Router files with `APIRouter(...)` and a comment | Domain | Keep; each epic adds routes and names its guard |
| `backend/config/` | `.gitkeep` only | Platform | New `security_settings.py`, `production_profile.py`, `log_settings.py` |
| `backend/migrations/versions/` | `.gitkeep`; no `env.py`, no `alembic.ini` | Platform | New (rows mig_env and migrations) |
| `backend/tests/security/` | `.gitkeep` | Platform | New test files |
| `backend/tests/data/` | `datasets.json`, seed and reset scripts | Domain | Keep; add `hostile_strings.json` and `images/` |
| `backend/scripts/check_structure.py` | Structure checker | Platform | Keep; gate scripts sit beside it |
| `backend/Dockerfile` | 7 lines, no `USER`, no dependency install | Platform | Extend (non-root user, install from lock file) |
| `backend/pyproject.toml` | Lists runtime and dev packages, no `argon2-cffi`, `pyotp`, `cryptography`, `prometheus-client` | Platform | Extend (see 3.3) |
| `.env.example` | Names including `JWT_SECRET` | Platform | Extend: remove `JWT_SECRET` (tokens are opaque), add the new names |
| `docker-compose.yml`, `Makefile`, `scripts/check.sh` | PostgreSQL and Redis; `make check`; structure gate only | Platform | Extend |
| `.dockerignore` | Lists `.env`, caches, models | Platform | Keep |
| `frontend/src/components/console/`, `features/auth/` (empty sub-folders), `src/lib/` | Folders only | Platform | New components and files |
| `frontend/package.json`, `next.config.ts`, ESLint file | Not present (no console project files seen) | Platform | New when the console is initialised (rows eslint_rules, console_headers) |

### 3.2 Names: section 9c of the epic against this LLD

Class names of section 9c are kept. Where 9c named a group or a folder, the group is split into classes (limits) and the stable names are below. No class name of 9c was renamed.

| 9c entry | Stable class names in this LLD |
|---|---|
| ApiKeyAuthenticationService, SessionAuthenticationService, TenantScopeService, RolePermissionPolicy | Same names (kept) |
| api_key_dependency, tenant_dependency, rate_limit_dependency | `ApiKeyDependency`, `TenantDependency`, `RateLimitDependency` (files keep the 9c names) |
| Session and role guards of the console API | `SessionDependency`, `RoleDependency`, `AdminTenantDependency` |
| SignInService, MfaService, UserService, AccountLockPolicy, KeyService, KeyVerificationService | Same names (kept) |
| Password policy and common-password check | `PasswordPolicy`, `CommonPasswordPolicy` |
| Secure token helper | `SecureTokenService` |
| Request schemas | `StrictRequestModel`, `ListQueryModel`, `PageQuerySchema`, `ImagePayloadSchema`, `ValidationErrorService`, `IdentifierPolicy` |
| Repositories (parameterised only) | `TenantScopedQueryService`, `SafeQueryService`, `TenantContextService`, `RlsHelper` plus one `<Entity>Repository` per table |
| Presenters | `BasePresenter` (each app), `ErrorPresenter`, `SessionCookiePresenter` |
| Status tables and transition checks | `StatusTransitionPolicy`, `TenantStatusPolicy`, `KeyStatusPolicy` |
| Repeat-protection and unit-of-work helpers | `IdempotencyService`, `UnitOfWorkService` |
| AuditService and audit log model | `AuditService`, `AuditChainService`, `AuditVerifyService`, `AuditRetentionService`, `AuditLogModel` |
| Logging filter, metrics and alerts | `LogMaskingService`, `SecurityLogService`, `MetricsService`, `TracingService` |
| RateLimitService, KeyCacheService | Same names (kept) |
| body_size_middleware, request_id_middleware | `BodySizeMiddleware`, `AdminBodySizeMiddleware`, `RequestIdMiddleware` |
| Header, CORS and no-store middleware | `SecurityHeadersMiddleware`, `OriginAllowListMiddleware`, `SecurityHeaderService`, `NoStorePolicy` |
| Image check | `ImageCheckService` |
| Base exception and exception handler | `BaseApiException`, `ErrorBodyService`, `ErrorPresenter` |
| Outside-call client | `OutsideCallService`, `CircuitBreakerService`, `RetryPolicy`, `OutsideSystemPort` |
| Queue job contracts | `JobQueuePort`, `JobNamesService` |
| Settings | `SecuritySettings`, `ProductionProfileValidator`, `LogSettings` |
| Model fetch and integrity check | `ModelFetchScript`, `ModelIntegrityService` |
| Console output rules and header config | `SafeText`, `SafeLink`, `escapeCsvCell`, `buildSecurityHeaders` |
| ConfirmWithReason, SecretShownOnce | Same names (kept) |
| Sign-in and second-factor pages | `AuthService`, `ApiClient`, `signInSchema`, `sessionStore`; pages drawn by EPIC-LGN-01 |
| Pipeline gates | `SecretsScanGate`, `DependencyAuditGate`, `LockFileGate`, `SbomGate`, `LockedInstallGate`, `PipelineSettingsGate`, `ImageProvenanceGate`, `StaticRulesGate`, `LogScanGate` |
| Container and infrastructure settings | `ContainerSettingsCheck`, `InfrastructureEvidenceCheck`, `TransportGuardService` |
| Security tests | `SecurityTestKit`, `SecuritySuiteRunner`, `SecurityReportBuilder` and the `Test...` classes of slice files |
| Threat notes and incident plan | `ThreatNoteDocument`, `IncidentPlanDocument` (Appendices A and B) |

Added by this LLD (not in 9c, needed by the class limits or by a rule): `Principal`, `TenantScope`, `RoleCode`, `PermissionCode`, `PublicRoutePolicy`, `AccessGuardService`, `PasswordService`, `InvitationLinkService`, `PasswordHashService`, `SessionService`, `SessionTimePolicy`, `SessionCookieService`, `MfaRequirementPolicy`, `ChallengeCacheService`, `SecretCipherService`, `ClockService`, `SensitiveFieldPolicy`, `LineBreakSanitizerService`, `MailHeaderService`, `RequestLimitService`, `ConflictException`, `UnlockAccountCommand`. Action for each: add to platform.

### 3.3 Packages added to `backend/pyproject.toml` (all Suggested)

{blue}Runtime: `argon2-cffi` (Argon2id), `pyotp` (TOTP), `cryptography` (AES-256-GCM), `prometheus-client` (counters). Dev and pipeline: `bandit`, `pip-audit`, `pytest-asyncio`, `cyclonedx-bom`. External tools run by the pipeline: Gitleaks, Trivy, Syft or CycloneDX for the console, `npm audit`.{/blue} Each is pinned in `uv.lock` and counted by the bill of materials (AC-SEC-PLT-33).

## 4. Architecture

### 4.1 Request path and layers

```mermaid
flowchart LR
  T[Terminal or browser] --> E[Edge TLS and size caps]
  E --> M1[RequestIdMiddleware]
  M1 --> M2[TransportGuardMiddleware]
  M2 --> M3[BodySizeMiddleware]
  M3 --> M4[SecurityHeadersMiddleware]
  M4 --> G[Guard dependencies]
  G --> S[Request schema]
  S --> R[Thin router]
  R --> SV[Service in a lib]
  SV --> UW[UnitOfWorkService and repositories]
  SV --> AU[AuditService]
  R --> PR[Presenter]
  G -. any failure .-> EP[ErrorPresenter standard body]
  SV -. any failure .-> EP
```

Libraries by layer (rule B3; a library imports only its own layer or a lower one):

| Layer | Libraries used here | Security classes |
|---|---|---|
| 0 | `common` | errors, `Principal`, `TenantScope`, `StrictRequestModel`, `ListQueryModel`, policies (`IdentifierPolicy`, `SensitiveFieldPolicy`, `StatusTransitionPolicy`, `NoStorePolicy`, `RetryPolicy`), `SecureTokenService`, `SecretCipherService`, `ClockService`, `OutsideCallService`, `CircuitBreakerService`, `ErrorBodyService`, `SecurityHeaderService`, `TransportGuardService`, `RequestLimitService`, `LineBreakSanitizerService`, `MailHeaderService`, `ValidationErrorService` |
| 1 | `database`, `cache`, `queues`, `audit`, `observability`, `ml_runtime` | `UnitOfWorkService`, `IdempotencyService`, `TenantContextService`, `TenantScopedQueryService`, `SafeQueryService`; `RateLimitService`, `KeyCacheService`, `ChallengeCacheService`; `JobNamesService`; `AuditService` and friends; `LogMaskingService`, `SecurityLogService`, `MetricsService`, `TracingService`; `ImageCheckService`, `ModelIntegrityService` |
| 2 | `accounts`, `api_keys`, `tenants` | `SignInService`, `MfaService`, `SessionService`, `PasswordService`, `UserService`, `InvitationLinkService`, policies; `KeyService`, `KeyVerificationService`, `KeyStatusPolicy`; `TenantStatusPolicy` |
| 3 | `access` | `ApiKeyAuthenticationService`, `SessionAuthenticationService`, `TenantScopeService`, `AccessGuardService`, `RolePermissionPolicy`, `PublicRoutePolicy` |

A repository (layer 1 or 2) cannot import `access` (layer 3). So `TenantScopeService` (layer 3) builds a `TenantScope` (layer 0) and the app passes it down to the service and the repository. This is the one place where the tenant filter is made.

### 4.2 Lifecycles

```mermaid
stateDiagram-v2
  [*] --> Invited: UserService.create_user and InvitationLinkService.issue
  Invited --> Active: link used once, password set, second factor enrolled
  Invited --> Invited: resend cancels the earlier link
  Invited --> Expired: link older than 7 days
  Active --> Locked: 5th wrong sign-in in a row
  Locked --> Active: UserService.unlock_account or UnlockAccountCommand
  Active --> Active: correct sign-in resets the count
```

```mermaid
stateDiagram-v2
  [*] --> Live: SessionService.create after password and second proof
  Live --> Live: request inside 15 minutes idle and token life
  Live --> Rotated: refresh inside 8 hours, new refresh value issued
  Rotated --> Live
  Live --> Ended: idle over 15 minutes
  Live --> Ended: refresh older than 8 hours
  Live --> Ended: sign-out on the server
  Rotated --> Ended: an old refresh value is used again, whole session ended
```

### 4.3 Front-end folders

`frontend/src/components/ui/{SafeText,SafeLink}`, `components/console/{ConfirmWithReason,SecretShownOnce}`, `lib/{api-client.ts, api-error.ts, csv-safe.ts, security-headers.ts}`, `features/auth/{services,schemas,constants}`, `store/sessionStore.ts`; tests in `frontend/tests/e2e`. The console has no screen here; each folder follows rules F2, F5, F6, F13.

## 5. Data

The data model is in HLD Annex C. This epic creates the security tables and adds the security columns below. Other epics add their own columns by a new migration, never a second user or key class.

| Table | Created by | Security columns or rule | Read by stories | Written by stories |
|---|---|---|---|---|
| `tenants` | mig 0000 (minimal; EPIC-PLT-01 extends) | `status` check: active, suspended, offboarded | 002, 009 | 009 |
| `admin_users` | mig 0001 | `password_hash` (Argon2id), `failed_count`, `locked_at`, `role_code`, `tenant_id` null for platform users | 001, 014, 016 | 004, 014 |
| `admin_sessions` | mig 0001 | `access_hash`, `refresh_hash`, `previous_refresh_hash`, `idle_expires_at`, `access_expires_at`, `refresh_expires_at`, `revoked_at` (hashes only) | 001, 015 | 015, 016 |
| `mfa_factors` | mig 0001 | `secret_encrypted`, `last_used_step`, `confirmed_at` | 016 | 016 |
| `password_history` | mig 0001 | last hashes per user (keep 5) | 014 | 014 |
| `invitation_links` | mig 0001 | `token_hash`, `purpose`, `expires_at`, `used_at`, `cancelled_at` | 014 | 014 |
| `api_keys` | mig 0002 | unique `key_id` and `key_hash`; `status` active or revoked | 001, 013 | 013, 009 |
| `idempotency_keys` | mig 0002 | unique `(tenant_id, key)`, `request_hash`, `response_json`, `status`, `expires_at` (24 hours) | 010 | 010 |
| `admin_audit_log` | mig 0003 | append-only; `prev_hash`, `entry_hash`; no update or delete for the application role | 018 | 004, 018 |
| `audit_chain_head` | mig 0003 | one row per tenant, locked on append | 018 | 018 |

Row-level security (mig 0004) is on for every table that has `tenant_id`, with the `tenant_isolation` policy of Annex C.3. Redis keys: `rate:<bucket>`, `key:<key_id>` (60 seconds), `challenge:<id>` (5 minutes). No table stores an image or a template for this epic.


## 6. Slices

This epic has no screen, so slices follow the control groups of the epic and the layer. Slice H is the front-end slice. Each file table lists the file, the class and methods, the story, the contract, the reserved sub-task id and the state against the skeleton (New, Extend, Keep). A `Test...` class sits in `backend/tests/security/`; a unit-test file ("J") sits beside its class.

### 6.0 Foundation shared by all slices

| Item | Decision |
|---|---|
| Shared frame component and ported stylesheet | None: no screen in this epic |
| Library doors | Each lib gets its `__all__` in the slice that fills it (rows marked door) |
| Test kit | `SecurityTestKit` (slice G) is built in wave 1 so every slice can write its S test first (TDD) |
| Header on every file | Standard header of rule G6 with `@story` and `@owasp <code> <AC-SEC-PLT-nn>` on a control class (pass 2) |

### 6.00 Story to slice map

| Story | Name | Slice | Sub-tasks |
|---|---|---|---|
| US-SEC01-001 | Access control: guards on every route, public list and refuse when a check fails | 6.1, 6.2, 6.3, 6.4 | ST-SEC01-001-BE-01, ST-SEC01-001-BE-02, ST-SEC01-001-BE-03, ST-SEC01-001-BE-04, ST-SEC01-001-BE-05, ST-SEC01-001-BE-06, ST-SEC01-001-BE-07, ST-SEC01-001-BE-08, ST-SEC01-001-BE-09, ST-SEC01-001-BE-10 |
| US-SEC01-002 | Access control: tenant scope and record isolation | 6.1 | ST-SEC01-002-BE-01, ST-SEC01-002-BE-02, ST-SEC01-002-BE-03, ST-SEC01-002-BE-04, ST-SEC01-002-BE-05, ST-SEC01-002-BE-06, ST-SEC01-002-BE-07, ST-SEC01-002-BE-08, ST-SEC01-002-BE-09, ST-SEC01-002-BE-10 |
| US-SEC01-003 | Access control: hidden buttons are refused on direct calls | 6.1 | ST-SEC01-003-BE-01, ST-SEC01-003-BE-02, ST-SEC01-003-BE-03, ST-SEC01-003-BE-04 |
| US-SEC01-004 | Access control: a role change applies at once and is audited | 6.1, 6.4 | ST-SEC01-004-BE-01, ST-SEC01-004-BE-02 |
| US-SEC01-005 | Input handling: every field is checked by a request schema | 6.2 | ST-SEC01-005-BE-01, ST-SEC01-005-BE-02, ST-SEC01-005-BE-03, ST-SEC01-005-BE-04, ST-SEC01-005-BE-05, ST-SEC01-005-BE-06, ST-SEC01-005-BE-07, ST-SEC01-005-BE-08 |
| US-SEC01-006 | Input handling: hostile text, line breaks and operating-system commands | 6.2, 6.4 | ST-SEC01-006-BE-01, ST-SEC01-006-BE-02, ST-SEC01-006-BE-03, ST-SEC01-006-BE-04, ST-SEC01-006-BE-05 |
| US-SEC01-007 | Input handling: text from users is shown as text on every screen | 6.8 | ST-SEC01-007-FE-01, ST-SEC01-007-FE-02, ST-SEC01-007-FE-03, ST-SEC01-007-FE-04 |
| US-SEC01-008 | Input handling: images are checked by content and not stored | 6.2 | ST-SEC01-008-BE-01, ST-SEC01-008-BE-02, ST-SEC01-008-BE-03, ST-SEC01-008-BE-04, ST-SEC01-008-BE-05 |
| US-SEC01-009 | Input handling: only allowed status changes | 6.1, 6.2, 6.3 | ST-SEC01-009-BE-01, ST-SEC01-009-BE-02, ST-SEC01-009-BE-03, ST-SEC01-009-BE-04, ST-SEC01-009-BE-05, ST-SEC01-009-BE-06 |
| US-SEC01-010 | Input handling: repeat has no second effect; failed multi-step actions are undone | 6.1, 6.2, 6.8 | ST-SEC01-010-BE-01, ST-SEC01-010-BE-02, ST-SEC01-010-BE-03, ST-SEC01-010-BE-04, ST-SEC01-010-BE-05, ST-SEC01-010-BE-06, ST-SEC01-010-BE-07, ST-SEC01-010-FE-01 |
| US-SEC01-011 | Input handling: size, page and rate limits | 6.2 | ST-SEC01-011-BE-01, ST-SEC01-011-BE-02, ST-SEC01-011-BE-03, ST-SEC01-011-BE-04, ST-SEC01-011-BE-05, ST-SEC01-011-BE-06, ST-SEC01-011-BE-07, ST-SEC01-011-BE-08 |
| US-SEC01-012 | Input handling: background jobs accept plain data only | 6.2 | ST-SEC01-012-BE-01, ST-SEC01-012-BE-02, ST-SEC01-012-BE-03 |
| US-SEC01-013 | Session and credentials: secrets stored as salted hashes and tokens from a secure random source | 6.1, 6.2, 6.3, 6.8 | ST-SEC01-013-BE-01, ST-SEC01-013-BE-02, ST-SEC01-013-BE-03, ST-SEC01-013-BE-04, ST-SEC01-013-BE-05, ST-SEC01-013-BE-06, ST-SEC01-013-BE-07, ST-SEC01-013-FE-01, ST-SEC01-013-BE-08 |
| US-SEC01-014 | Session and credentials: lock-out, password rules and password list | 6.1, 6.3 | ST-SEC01-014-BE-01, ST-SEC01-014-BE-02, ST-SEC01-014-BE-03, ST-SEC01-014-BE-04, ST-SEC01-014-BE-05, ST-SEC01-014-BE-06, ST-SEC01-014-BE-07, ST-SEC01-014-BE-08, ST-SEC01-014-BE-09, ST-SEC01-014-BE-10, ST-SEC01-014-BE-11, ST-SEC01-014-BE-12 |
| US-SEC01-015 | Session and credentials: session life, refresh rotation and cookies | 6.1, 6.3, 6.5, 6.8 | ST-SEC01-015-BE-01, ST-SEC01-015-BE-02, ST-SEC01-015-BE-03, ST-SEC01-015-BE-04, ST-SEC01-015-BE-05, ST-SEC01-015-BE-06, ST-SEC01-015-FE-01 |
| US-SEC01-016 | Session and credentials: sign-in rate limit with one message, and second factor | 6.1, 6.2, 6.3, 6.8 | ST-SEC01-016-BE-01, ST-SEC01-016-BE-02, ST-SEC01-016-BE-03, ST-SEC01-016-BE-04, ST-SEC01-016-BE-05, ST-SEC01-016-BE-06, ST-SEC01-016-BE-07, ST-SEC01-016-FE-01, ST-SEC01-016-FE-02 |
| US-SEC01-017 | Audit and logging: sensitive fields masked in replies and logs | 6.4 | ST-SEC01-017-BE-01, ST-SEC01-017-BE-02, ST-SEC01-017-BE-03, ST-SEC01-017-BE-04, ST-SEC01-017-BE-05 |
| US-SEC01-018 | Audit and logging: audit writer, events and tamper detection | 6.1, 6.3, 6.4 | ST-SEC01-018-BE-01, ST-SEC01-018-BE-02, ST-SEC01-018-BE-03, ST-SEC01-018-BE-04, ST-SEC01-018-BE-05, ST-SEC01-018-BE-06, ST-SEC01-018-BE-07, ST-SEC01-018-BE-08, ST-SEC01-018-BE-09, ST-SEC01-018-BE-10 |
| US-SEC01-019 | Audit and logging: alerts, one log store and an incident plan | 6.3, 6.4 | ST-SEC01-019-BE-01, ST-SEC01-019-BE-02, ST-SEC01-019-BE-03, ST-SEC01-019-BE-04, ST-SEC01-019-BE-05, ST-SEC01-019-BE-06 |
| US-SEC01-020 | Configuration and delivery: encrypted transport and storage | 6.5 | ST-SEC01-020-BE-01, ST-SEC01-020-BE-02, ST-SEC01-020-BE-03, ST-SEC01-020-BE-04 |
| US-SEC01-021 | Configuration and delivery: header set, cross-origin allow-list and no-store | 6.5, 6.8 | ST-SEC01-021-BE-01, ST-SEC01-021-BE-02, ST-SEC01-021-BE-03, ST-SEC01-021-BE-04, ST-SEC01-021-FE-01 |
| US-SEC01-022 | Configuration and delivery: closed production profile, settings and container | 6.5 | ST-SEC01-022-BE-01, ST-SEC01-022-BE-02, ST-SEC01-022-BE-03 |
| US-SEC01-023 | Configuration and delivery: secrets scan, dependency audit, lock files and component list | 6.5 | ST-SEC01-023-BE-01, ST-SEC01-023-BE-02, ST-SEC01-023-BE-03, ST-SEC01-023-BE-04, ST-SEC01-023-BE-05 |
| US-SEC01-024 | Configuration and delivery: trusted build chain and checked model files | 6.5 | ST-SEC01-024-BE-01, ST-SEC01-024-BE-02, ST-SEC01-024-BE-03, ST-SEC01-024-BE-04, ST-SEC01-024-BE-05, ST-SEC01-024-BE-06 |
| US-SEC01-025 | Configuration and delivery: threat notes for the risky flows | 6.4 | ST-SEC01-025-BE-01 |
| US-SEC01-026 | Error handling: one standard failure body | 6.4, 6.5, 6.6 | ST-SEC01-026-BE-01, ST-SEC01-026-BE-02, ST-SEC01-026-BE-03, ST-SEC01-026-BE-04, ST-SEC01-026-BE-05, ST-SEC01-026-BE-06 |
| US-SEC01-027 | Error handling: outside calls time out, retry with back-off and stop on a breaker | 6.6 | ST-SEC01-027-BE-01, ST-SEC01-027-BE-02, ST-SEC01-027-BE-03, ST-SEC01-027-BE-04 |
| US-SEC01-028 | Security test set run per release | 6.5, 6.7 | ST-SEC01-028-IN-01, ST-SEC01-028-IN-02, ST-SEC01-028-IN-03, ST-SEC01-028-IN-04, ST-SEC01-028-IN-05 |


### 6.1 Slice A - Access control (US-SEC01-001 to 004)


Layer: back end (`libs/access`, `libs/database`, `libs/accounts`, app guards, Alembic). No screen. The guards are what every other epic attaches to its routes.

**How a screen or API epic uses this slice** (the port other epics write against):

```python
router = APIRouter(prefix="/v1/faces", dependencies=[Depends(ApiKeyDependency())])   # device API
@router.post("", dependencies=[Depends(RateLimitDependency()), Depends(IdempotencyDependency())])
async def enrol(body: EnrolSchema, scope: TenantScope = Depends(TenantDependency())): ...

router = APIRouter(prefix="/admin/v1/sites", dependencies=[Depends(SessionDependency())])  # console API
@router.delete("/{site_id}", dependencies=[Depends(RoleDependency().require(PermissionCode.SITES_MANAGE))])
async def remove(site_id: SafeId, scope: TenantScope = Depends(AdminTenantDependency())): ...
```

A route with no guard must be on the public list of `PublicRoutePolicy` (health check, sign-in, set-password, forgot-password, second-factor) or the route inventory test fails (AC-SEC-PLT-01).


**File table** (30 rows, 52 files).


| File | Class and methods | Story | Contract | Sub-task | State |
|---|---|---|---|---|---|
| backend/libs/common/models/tenant_scope_model.py<br>+ J: backend/libs/common/models/test_tenant_scope_model.py | **TenantScope**: `for_tenant(tenant_id, actor_id)`, `platform_wide(actor_id)`, `require_same_tenant(other_id)` | US-SEC01-002 | - | ST-SEC01-002-BE-01 | New |
| backend/libs/common/models/principal_model.py<br>+ J: backend/libs/common/models/test_principal_model.py | **Principal**: `is_key()`, `is_user()`, `has_scope(name)` | US-SEC01-001 | - | ST-SEC01-001-BE-01 | New |
| backend/libs/common/enums/role_code_enum.py<br>backend/libs/common/enums/permission_code_enum.py | **RoleCode**, **PermissionCode**: `RoleCode.is_platform()`; `PermissionCode` = one member per protected action (each epic adds its own) | US-SEC01-003 | - | ST-SEC01-003-BE-01 | New |
| backend/libs/access/policies/role_permission_policy.py<br>+ J: backend/libs/access/policies/test_role_permission_policy.py | **RolePermissionPolicy**: `allows(role, permission)`, `require(role, permission)`, `permissions_for(role)` | US-SEC01-003, US-SEC01-004 | - | ST-SEC01-003-BE-02 | New |
| backend/libs/access/policies/public_route_policy.py<br>+ J: backend/libs/access/policies/test_public_route_policy.py | **PublicRoutePolicy**: `is_public(method, path)`; the five public routes are one constant | US-SEC01-001 | - | ST-SEC01-001-BE-02 | New |
| backend/libs/access/services/api_key_authentication_service.py<br>+ J: backend/libs/access/services/test_api_key_authentication_service.py | **ApiKeyAuthenticationService**: `authenticate(raw_key)` | US-SEC01-001 | - | ST-SEC01-001-BE-03 | New |
| backend/libs/access/services/session_authentication_service.py<br>+ J: backend/libs/access/services/test_session_authentication_service.py | **SessionAuthenticationService**: `authenticate(access_token)` | US-SEC01-001, US-SEC01-015 | - | ST-SEC01-001-BE-04 | New |
| backend/libs/access/services/tenant_scope_service.py<br>+ J: backend/libs/access/services/test_tenant_scope_service.py | **TenantScopeService**: `scope_for(principal, route_tenant_id=None)` | US-SEC01-002 | - | ST-SEC01-002-BE-02 | New |
| backend/libs/access/services/access_guard_service.py<br>+ J: backend/libs/access/services/test_access_guard_service.py | **AccessGuardService**: `authorize_key(raw_key, permission)`, `authorize_session(token, permission, route_tenant_id)`, `refuse(reason, request_ctx)` | US-SEC01-001 | C-SEC01-01 (uses) | ST-SEC01-001-BE-05 | New |
| backend/libs/access/errors/unauthorized_exception.py<br>backend/libs/access/errors/forbidden_exception.py | **UnauthorizedException**, **ForbiddenException**: reason codes `UNAUTHORIZED` (401), `FORBIDDEN` (403) | US-SEC01-001 | C-SEC01-01 | ST-SEC01-001-BE-06 | New |
| backend/libs/access/__init__.py | (door): `__all__` lists the classes above | US-SEC01-001 | - | ST-SEC01-001-BE-07 | Extend (exists, empty door) |
| backend/apps/recognition_api/dependencies/api_key_dependency.py<br>+ J: backend/apps/recognition_api/dependencies/test_api_key_dependency.py | **ApiKeyDependency**: `__call__(request)` reads `X-API-Key`, one call to `AccessGuardService.authorize_key` | US-SEC01-001 | - | ST-SEC01-001-BE-08 | New |
| backend/apps/recognition_api/dependencies/tenant_dependency.py<br>+ J: backend/apps/recognition_api/dependencies/test_tenant_dependency.py | **TenantDependency**: `__call__(principal)` returns the `TenantScope` from the key | US-SEC01-002 | - | ST-SEC01-002-BE-03 | New |
| backend/apps/admin_api/dependencies/session_dependency.py<br>+ J: backend/apps/admin_api/dependencies/test_session_dependency.py | **SessionDependency**: `__call__(request)` reads the session cookie, calls `AccessGuardService.authorize_session` | US-SEC01-001, US-SEC01-015 | - | ST-SEC01-001-BE-09 | New |
| backend/apps/admin_api/dependencies/role_dependency.py<br>+ J: backend/apps/admin_api/dependencies/test_role_dependency.py | **RoleDependency**: `require(permission)` returns the route guard; the permission is named on the route itself | US-SEC01-003 | - | ST-SEC01-003-BE-03 | New |
| backend/apps/admin_api/dependencies/admin_tenant_dependency.py<br>+ J: backend/apps/admin_api/dependencies/test_admin_tenant_dependency.py | **AdminTenantDependency**: `__call__(principal, tenant_id_from_route)` | US-SEC01-002 | - | ST-SEC01-002-BE-04 | New |
| backend/libs/database/services/tenant_scoped_query_service.py<br>+ J: backend/libs/database/services/test_tenant_scoped_query_service.py | **TenantScopedQueryService**: `apply(statement, model, scope)` adds the tenant filter and refuses a missing scope | US-SEC01-002 | - | ST-SEC01-002-BE-05 | New |
| backend/libs/database/services/tenant_context_service.py<br>+ J: backend/libs/database/services/test_tenant_context_service.py | **TenantContextService**: `bind(session, scope)` sets `app.tenant_id` per transaction; `bind_platform(session)` uses the audited platform role | US-SEC01-002 | - | ST-SEC01-002-BE-06 | New |
| backend/migrations/rls_helper.py | **RlsHelper**: `enable_for_table(op, table)` switches row-level security on and adds the `tenant_isolation` policy (every epic's migration calls it) | US-SEC01-002 | - | ST-SEC01-002-BE-07 | New |
| backend/tests/security/helpers/route_inventory_helper.py<br>backend/tests/security/test_route_inventory.py<br>backend/tests/security/test_fail_closed.py | **RouteInventoryHelper**, **TestRouteInventory**, **TestFailClosed**: `list_routes(app)`; `test_every_route_has_guard_or_public_entry`; `test_each_check_failing_ends_in_refusal` | US-SEC01-001, US-SEC01-001 | - | ST-SEC01-001-BE-10 | New |
| backend/tests/security/test_tenant_boundary.py | **TestTenantBoundary**: `test_changed_id_returns_nothing(resource)`, `test_rls_second_lock(table)` (two tenants, every table, every role) | US-SEC01-002 | - | ST-SEC01-002-BE-08 | New |
| backend/tests/security/restricted_actions_register.py<br>backend/tests/security/test_role_direct_calls.py | **RestrictedActionRegister**, **TestRoleDirectCalls**: `RestrictedActionRegister.add(route, method, forbidden_roles)` (each screen epic registers its actions, B-16); `test_direct_call_refused(action, role)` | US-SEC01-003 | - | ST-SEC01-003-BE-04 | New |
| backend/libs/accounts/services/user_service.py<br>+ J: backend/libs/accounts/services/test_user_service.py | **UserService**: `change_role(actor, user_id, new_role)`, `unlock_account(actor, user_id)`, `create_user(actor, data)` | US-SEC01-004, US-SEC01-014 | - | ST-SEC01-004-BE-01 | New |
| backend/tests/security/test_role_change.py | **TestRoleChange**: `test_new_rights_apply_on_next_request`, `test_role_change_is_in_audit_log` | US-SEC01-004 | - | ST-SEC01-004-BE-02 | New |
| backend/migrations/env.py<br>backend/alembic.ini | (Alembic set-up): `env.py` imports the models only through `libs.database`; runs as the owner role, never as `fdapi_app` | US-SEC01-002 | - | ST-SEC01-002-BE-09 | New (migrations/ holds only versions/.gitkeep) |
| backend/migrations/versions/0000_tenants_base.py | (migration): `upgrade()` minimal `tenants` (id, name, status with check on the three statuses); EPIC-PLT-01 extends it | US-SEC01-009 | - | ST-SEC01-009-BE-06 | New (blue: Suggested, see section 11) |
| backend/migrations/versions/0001_accounts_tables.py | (migration): `upgrade()` `admin_users`, `admin_sessions`, `mfa_factors`, `password_history`, `invitation_links`; `downgrade()` | US-SEC01-014, US-SEC01-015, US-SEC01-016 | - | ST-SEC01-014-BE-12 | New |
| backend/migrations/versions/0002_api_keys_and_idempotency.py | (migration): `upgrade()` `api_keys` (unique `key_id`, `key_hash`), `idempotency_keys` (unique tenant, key); `downgrade()` | US-SEC01-013, US-SEC01-010 | - | ST-SEC01-013-BE-08 | New |
| backend/migrations/versions/0003_audit_log.py | (migration): `upgrade()` `admin_audit_log`, `audit_chain_head`; `REVOKE UPDATE, DELETE` from `fdapi_app`; trigger refuses update; delete only for `fdapi_retention` | US-SEC01-018 | - | ST-SEC01-018-BE-10 | New |
| backend/migrations/versions/0004_row_level_security.py | (migration): `upgrade()` calls `RlsHelper.enable_for_table` for every tenant table above; `downgrade()` | US-SEC01-002 | - | ST-SEC01-002-BE-10 | New |



**Steps of the non-trivial methods** (control steps in bold).

| Method | Step | What happens | Depends on |
|---|---|---|---|
| `ApiKeyAuthenticationService.authenticate` | 1 | Split `key_id.secret`; a malformed value gives the same refusal as a wrong key | `IdentifierPolicy.is_valid` |
| | 2 | Read the cached identity (60 seconds); on a miss call the verifier | `KeyCacheService.get`, `KeyVerificationService.verify` |
| | 3 | **Compare the SHA-256 of the full key in constant time; an unknown `key_id` still does a dummy compare** | `KeyVerificationService.verify` |
| | 4 | **Refuse a revoked key** (cache evicted at once on revoke) | `KeyStatusPolicy` |
| | 5 | Return `Principal(kind=key, tenant_id, scope)`; the tenant is the key's tenant | `Principal` |
| `SessionAuthenticationService.authenticate` | 1 | Hash the cookie value, load the session | `SessionService.validate` |
| | 2 | **Refuse when idle over 15 minutes, token older than 15 minutes, or revoked** | `SessionTimePolicy` |
| | 3 | **Read the user and the role from the database on every request** (a role change applies at once; a locked user is refused) | `UserRepository.get` |
| | 4 | Return `Principal(kind=user, role, tenant_id)` | `Principal` |
| `TenantScopeService.scope_for` | 1 | Key principal: scope is the key's tenant | `TenantScope.for_tenant` |
| | 2 | Tenant user: scope is the user's tenant; **a route tenant that differs is refused and logged** | `TenantScope.require_same_tenant` |
| | 3 | Platform role with a tenant in the route: scope is that tenant, the audit entry names it | `TenantScope.for_tenant` |
| | 4 | Platform role with no tenant: `platform_wide` scope, only for routes marked platform | `TenantContextService.bind_platform` |
| `RolePermissionPolicy.require` | 1 | Look up the role in the matrix | `RoleCode`, `PermissionCode` |
| | 2 | **Unknown role, unknown permission or a missing entry means refuse** (no allow by default) | `ForbiddenException` |
| | 3 | Platform Support (10002) and Viewer (20002) hold read permissions only | matrix |
| `AccessGuardService.authorize_key` and `authorize_session` | 1 | Authenticate, then ask the role policy | the two authentication services, `RolePermissionPolicy.require` |
| | 2 | **Any exception inside steps 1 to 2 is caught: call `refuse` and raise `ServiceUnavailableException`; never return a principal** | `AccessGuardService.refuse` |
| `AccessGuardService.refuse` | 1 | Write the security-log line, the audit entry (best effort) and the counter | `SecurityLogService.refusal`, `AuditService.record`, `MetricsService.count_refusal` |
| | 2 | **A failure of the log or audit write never turns a refusal into an allow** | - |
| `UserService.change_role` | 1 | Check the target role is a `RoleCode` and the actor may set it (a tenant admin cannot set a platform role) | `RolePermissionPolicy` |
| | 2 | Save the role in one unit of work | `UnitOfWorkService.run`, `UserRepository.set_role` |
| | 3 | **Write the audit entry with old role, new role, who, when**; the next request reads the new role | `AuditService.record` |
| `TenantScopedQueryService.apply` | 1 | Add `tenant_id = :tenant` to the statement; **refuse a call without a scope** | `TenantScope` |
| | 2 | The service has set `app.tenant_id` for row-level security, the second lock | `TenantContextService.bind` |

```mermaid
sequenceDiagram
  participant T as Terminal
  participant MW as Middleware
  participant D as ApiKeyDependency
  participant G as AccessGuardService
  participant A as ApiKeyAuthenticationService
  participant C as KeyCacheService
  participant V as KeyVerificationService
  participant R as Router
  T->>MW: POST /v1/faces with X-API-Key
  MW->>D: request id set, size checked
  D->>G: authorize_key(raw_key, permission)
  G->>A: authenticate(raw_key)
  A->>C: get(key_id)
  alt cache miss
    A->>V: verify(raw_key)
    V-->>A: Principal or refusal
  end
  A-->>G: Principal
  G-->>D: Principal
  D->>R: TenantScope from the key
  R-->>T: reply shaped by a presenter
  Note over G: any exception here calls refuse and answers 503 with the standard body
```


### 6.2 Slice B - Input handling (US-SEC01-005 to 012)


Layer: back end (`libs/common`, `libs/database`, `libs/cache`, `libs/queues`, `libs/ml_runtime`, `libs/tenants`, `libs/api_keys`, app schemas, dependencies, middleware). Test data: `hostile_strings.json` and the image set are shared with slice H.


**File table** (41 rows, 79 files).


| File | Class and methods | Story | Contract | Sub-task | State |
|---|---|---|---|---|---|
| backend/libs/common/models/strict_request_model.py<br>+ J: backend/libs/common/models/test_strict_request_model.py | **StrictRequestModel**: base of every request schema: `extra=forbid`, trims text, `reject_control_characters(value)` | US-SEC01-005 | - | ST-SEC01-005-BE-01 | New |
| backend/libs/common/models/list_query_model.py<br>+ J: backend/libs/common/models/test_list_query_model.py | **ListQueryModel**: `check_sort_and_filters()` refuses names off `ALLOWED_SORT` / `ALLOWED_FILTERS`; `limit` 1..200 (default 50); opaque `cursor` | US-SEC01-005 | - | ST-SEC01-005-BE-02 | New |
| backend/libs/common/policies/identifier_policy.py<br>+ J: backend/libs/common/policies/test_identifier_policy.py | **IdentifierPolicy**: `is_valid(value)`, `require(value)` for path and body identifiers (`^[A-Za-z0-9_-]{1,64}$`) | US-SEC01-005 | - | ST-SEC01-005-BE-03 | New |
| backend/libs/common/services/validation_error_service.py<br>+ J: backend/libs/common/services/test_validation_error_service.py | **ValidationErrorService**: `to_field_issues(errors)` names the field and rule, never echoes the value | US-SEC01-005 | C-SEC01-01 | ST-SEC01-005-BE-04 | New |
| backend/libs/common/errors/invalid_request_exception.py | **InvalidRequestException**: reason code `INVALID_REQUEST` (400), carries the field issues | US-SEC01-005 | C-SEC01-01 | ST-SEC01-005-BE-05 | New |
| backend/apps/admin_api/schemas/common/page_query_schema.py | **PageQuerySchema**: extends `ListQueryModel`; each list epic subclasses it with its own allowed names | US-SEC01-005 | - | ST-SEC01-005-BE-06 | New |
| backend/apps/recognition_api/schemas/common/image_payload_schema.py | **ImagePayloadSchema**: `image_base64` (length cap), `declared_name`; extends `StrictRequestModel` | US-SEC01-008 | - | ST-SEC01-008-BE-01 | New |
| backend/tests/security/helpers/schema_negative_case_helper.py<br>backend/tests/security/test_input_validation.py<br>backend/tests/security/test_list_contracts.py | **SchemaNegativeCaseHelper**, **TestInputValidation**, **TestListContracts**: `cases_for(openapi_schema)` builds wrong type, length, format, range cases; `test_bad_field_refused_and_nothing_saved`; `test_unlisted_sort_or_filter_refused` | US-SEC01-005 | - | ST-SEC01-005-BE-07 | New |
| backend/libs/database/services/safe_query_service.py<br>+ J: backend/libs/database/services/test_safe_query_service.py | **SafeQueryService**: `like_pattern(text)` escapes `%` and `_`; `order_by(statement, model, sort, allowed)` | US-SEC01-006 | - | ST-SEC01-006-BE-01 | New |
| backend/libs/common/services/line_break_sanitizer_service.py<br>+ J: backend/libs/common/services/test_line_break_sanitizer_service.py | **LineBreakSanitizerService**: `clean(value)` removes CR, LF and other control characters; `clean_all(mapping)` | US-SEC01-006 | - | ST-SEC01-006-BE-02 | New |
| backend/libs/common/services/mail_header_service.py<br>+ J: backend/libs/common/services/test_mail_header_service.py | **MailHeaderService**: `build(to, subject)` returns safe header values; refuses an address with a line break or a second recipient | US-SEC01-006 | - | ST-SEC01-006-BE-03 | New |
| backend/tests/data/hostile_strings.json<br>backend/tests/security/test_injection.py<br>backend/tests/security/test_line_breaks.py | **TestInjection**, **TestLineBreaks**: `test_hostile_string_is_plain_text(field)`; `test_no_extra_header_log_entry_or_recipient` (log and mail trap) | US-SEC01-006 | - | ST-SEC01-006-BE-04 | New |
| backend/scripts/gate_static_rules.py<br>backend/scripts/test_gate_static_rules.py | **StaticRulesGate**: `run(root)` fails on: shell or command from input, string-built SQL, `pickle`, `random` in security code, `eval`/`exec`; `scan_file(path)` | US-SEC01-006, US-SEC01-012, US-SEC01-013 | - | ST-SEC01-006-BE-05 | New |
| backend/libs/ml_runtime/services/image_check_service.py<br>backend/libs/ml_runtime/models/checked_image_model.py<br>+ J: backend/libs/ml_runtime/services/test_image_check_service.py | **ImageCheckService**, **CheckedImage**: `check(data, declared_name)` returns `CheckedImage`; private `_sniff_type`, `_safe_name`, `_decode_in_memory` | US-SEC01-008 | - | ST-SEC01-008-BE-02 | New (the proof-of-concept check is not in this repository; port its logic, then extend) |
| backend/libs/common/errors/payload_too_large_exception.py<br>backend/libs/ml_runtime/errors/invalid_image_exception.py | **PayloadTooLargeException**, **InvalidImageException**: `PAYLOAD_TOO_LARGE` (413); `INVALID_IMAGE` (400, existing code of Annex D.5) | US-SEC01-008, US-SEC01-011 | C-SEC01-01 | ST-SEC01-008-BE-03 | New |
| backend/tests/data/images/make_upload_test_set.py<br>backend/tests/security/test_image_upload.py | **UploadTestSetBuilder**, **TestImageUpload**: `build(folder)` writes wrong type, oversize, unsafe name, damaged, valid images; `test_each_case_refused_or_accepted_in_memory` | US-SEC01-008 | - | ST-SEC01-008-BE-04 | New |
| backend/libs/common/policies/status_transition_policy.py<br>+ J: backend/libs/common/policies/test_status_transition_policy.py | **StatusTransitionPolicy**: `assert_allowed(current, target)` table-driven; refuses with `ConflictException` | US-SEC01-009 | C-SEC01-01 | ST-SEC01-009-BE-01 | New |
| backend/libs/tenants/policies/tenant_status_policy.py<br>+ J: backend/libs/tenants/policies/test_tenant_status_policy.py | **TenantStatusPolicy**: `TRANSITIONS` (active, suspended, offboarded); `assert_allowed(current, target)` | US-SEC01-009 | - | ST-SEC01-009-BE-02 | New |
| backend/libs/api_keys/policies/key_status_policy.py<br>+ J: backend/libs/api_keys/policies/test_key_status_policy.py | **KeyStatusPolicy**: `TRANSITIONS` (active, revoked); `assert_allowed(current, target)` | US-SEC01-009 | - | ST-SEC01-009-BE-03 | New |
| backend/libs/common/errors/conflict_exception.py | **ConflictException**: reason code `CONFLICT` (409) | US-SEC01-009, US-SEC01-010 | C-SEC01-01 | ST-SEC01-009-BE-04 | New |
| backend/tests/security/test_status_transitions.py | **TestStatusTransitions**: `test_every_pair(table, current, target)` (allowed pair works, any other refused and status unchanged) | US-SEC01-009 | - | ST-SEC01-009-BE-05 | New |
| backend/libs/database/services/idempotency_service.py<br>+ J: backend/libs/database/services/test_idempotency_service.py | **IdempotencyService**: `begin(scope, key, request_hash)`, `complete(record, response)`, `fail(record)` | US-SEC01-010 | - | ST-SEC01-010-BE-01 | New |
| backend/libs/database/models/idempotency_key_model.py<br>backend/libs/database/repositories/idempotency_key/{contract.py,database.py,__init__.py} | **IdempotencyKeyModel**, **IdempotencyKeyRepository**: table `idempotency_keys`; `get(scope, key)`, `insert_if_absent(...)`, `finish(...)`, `purge_expired(before)` | US-SEC01-010 | - | ST-SEC01-010-BE-02 | New |
| backend/libs/database/services/unit_of_work_service.py<br>backend/libs/database/services/unit_of_work_fakes.py<br>+ J: backend/libs/database/services/test_unit_of_work_service.py | **UnitOfWorkService**, **FailAtStepFake**: `run(scope, steps)` one transaction, rollback on any error; `FailAtStepFake.fail_at(n)` for forced-failure tests | US-SEC01-010 | - | ST-SEC01-010-BE-03 | New |
| backend/apps/recognition_api/dependencies/idempotency_dependency.py<br>+ J: backend/apps/recognition_api/dependencies/test_idempotency_dependency.py | **IdempotencyDependency**: `__call__(request, scope)` reads `Idempotency-Key`, calls `IdempotencyService.begin` | US-SEC01-010 | - | ST-SEC01-010-BE-04 | New |
| backend/apps/admin_api/dependencies/idempotency_dependency.py<br>+ J: backend/apps/admin_api/dependencies/test_idempotency_dependency.py | **IdempotencyDependency**: same class name, own file (apps never import each other) | US-SEC01-010 | - | ST-SEC01-010-BE-05 | New |
| backend/tests/security/multi_step_actions_register.py<br>backend/tests/security/test_idempotency.py<br>backend/tests/security/test_rollback.py | **MultiStepActionRegister**, **TestIdempotency**, **TestRollback**: `MultiStepActionRegister.add(name, steps)` (each epic registers its multi-write actions); `test_second_request_has_no_second_effect`; `test_forced_failure_at_each_step_undoes_all` | US-SEC01-010 | - | ST-SEC01-010-BE-06 | New |
| backend/libs/common/services/request_limit_service.py<br>+ J: backend/libs/common/services/test_request_limit_service.py | **RequestLimitService**: `check_content_length(header, cap)`, `counting_stream(stream, cap)`, `cap_decompressed(stream, cap)`, `cap_page_size(limit)` | US-SEC01-011 | C-SEC01-01 | ST-SEC01-011-BE-01 | New |
| backend/apps/recognition_api/middleware/body_size_middleware.py<br>+ J: backend/apps/recognition_api/middleware/test_body_size_middleware.py | **BodySizeMiddleware**: `__call__(scope, receive, send)` answers 413 over the cap | US-SEC01-011 | - | ST-SEC01-011-BE-02 | New |
| backend/apps/admin_api/middleware/admin_body_size_middleware.py<br>+ J: backend/apps/admin_api/middleware/test_admin_body_size_middleware.py | **AdminBodySizeMiddleware**: same rule, own cap for bulk upload | US-SEC01-011 | - | ST-SEC01-011-BE-03 | New |
| backend/libs/cache/services/rate_limit_service.py<br>backend/libs/cache/errors/rate_limited_exception.py<br>+ J: backend/libs/cache/services/test_rate_limit_service.py | **RateLimitService**, **RateLimitedException**: `hit(bucket, limit, window_seconds)` returns allowed, remaining, retry_after; `RATE_LIMITED` (429) | US-SEC01-011, US-SEC01-016 | C-SEC01-01 | ST-SEC01-011-BE-04 | New |
| backend/libs/cache/services/key_cache_service.py<br>+ J: backend/libs/cache/services/test_key_cache_service.py | **KeyCacheService**: `get(key_id)`, `put(key_id, identity, ttl=60)`, `evict(key_id)` at once on revoke | US-SEC01-011, US-SEC01-001 | - | ST-SEC01-011-BE-05 | New |
| backend/apps/recognition_api/dependencies/rate_limit_dependency.py<br>+ J: backend/apps/recognition_api/dependencies/test_rate_limit_dependency.py | **RateLimitDependency**: `__call__(principal, response)` sets `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `Retry-After` | US-SEC01-011 | - | ST-SEC01-011-BE-06 | New |
| backend/tests/security/test_limits.py | **TestLimits**: `test_oversize_body_413`, `test_page_size_capped`, `test_rate_limit_429_with_retry_after` | US-SEC01-011 | - | ST-SEC01-011-BE-07 | New |
| backend/libs/queues/ports/job_queue_port.py<br>backend/libs/queues/services/job_names_service.py<br>+ J: backend/libs/queues/ports/test_job_queue_port.py | **JobQueuePort**, **JobNamesService**: `enqueue(name, payload)`, `dequeue()`; `register(name, schema)`, `parse(name, raw_json)` (JSON only, schema from a fixed registry, `extra=forbid`) | US-SEC01-012 | - | ST-SEC01-012-BE-01 | New |
| backend/tests/security/test_job_payloads.py | **TestJobPayloads**: `test_crafted_payload_refused` (pickle bytes, unknown job name, extra fields, object type hints) | US-SEC01-012 | - | ST-SEC01-012-BE-02 | New |
| backend/libs/common/__init__.py | (door): `__all__` lists the common classes above | US-SEC01-005 | - | ST-SEC01-005-BE-08 | Extend (exists, empty door) |
| backend/libs/database/__init__.py | (door): `__all__` lists the database classes above | US-SEC01-010 | - | ST-SEC01-010-BE-07 | Extend (exists, empty door) |
| backend/libs/cache/__init__.py | (door): `__all__` | US-SEC01-011 | - | ST-SEC01-011-BE-08 | Extend (exists, empty door) |
| backend/libs/queues/__init__.py | (door): `__all__` | US-SEC01-012 | - | ST-SEC01-012-BE-03 | Extend (exists, empty door) |
| backend/libs/ml_runtime/__init__.py | (door): `__all__` | US-SEC01-008 | - | ST-SEC01-008-BE-05 | Extend (exists, empty door) |



**Steps of the non-trivial methods.**

| Method | Step | What happens | Depends on |
|---|---|---|---|
| `StrictRequestModel` (validation) | 1 | `extra=forbid`, text trimmed, control characters refused, maximum length on every string | pydantic |
| | 2 | Path and body identifiers use `IdentifierPolicy.require` | `IdentifierPolicy` |
| `ValidationErrorService.to_field_issues` | 1 | **Turn each pydantic error into field name plus rule name; the submitted value is never echoed** | - |
| | 2 | Raise `InvalidRequestException` (400, `INVALID_REQUEST`); nothing is saved because no service ran | `InvalidRequestException` |
| `ListQueryModel.check_sort_and_filters` | 1 | **Refuse a sort or filter name that is not in the contract's allowed list** | `ALLOWED_SORT`, `ALLOWED_FILTERS` |
| | 2 | `limit` 1 to 200 (default 50); an out-of-range value is refused, not clipped | `RequestLimitService.cap_page_size` |
| `SafeQueryService.like_pattern` and `order_by` | 1 | **Escape `%`, `_` and the escape character; sort column comes from the allowed map, never from text** | `ListQueryModel` |
| `ImageCheckService.check` | 1 | **Read the type from the first bytes (JPEG, PNG, WebP), not from the name or the content type** | - |
| | 2 | **Refuse above 12 MB with `PAYLOAD_TOO_LARGE` (413); refuse an unsafe `declared_name`** (not `^[A-Za-z0-9._-]{1,100}$`) | `PayloadTooLargeException` |
| | 3 | **Read the header size first and refuse above the pixel cap (decompression-bomb guard)** | `cv2` inside `ml_runtime` only (rule B16) |
| | 4 | Decode in memory; a damaged image gives `INVALID_IMAGE`; nothing is written to disk | `InvalidImageException` |
| `StatusTransitionPolicy.assert_allowed` | 1 | **Look up `(current, target)` in the table; a pair not in it raises `ConflictException` and the status stays** | `TenantStatusPolicy`, `KeyStatusPolicy` |
| `IdempotencyService.begin` | 1 | Insert `(tenant, key, request_hash)` if absent (`in_progress`) | `IdempotencyKeyRepository.insert_if_absent` |
| | 2 | **Same key and same body: return the stored first result; same key with another body: `ConflictException`; still in progress: `ConflictException`** | `IdempotencyKeyRepository.get` |
| | 3 | `complete` stores the response; `fail` frees the key so a retry can run; rows expire after 24 hours | `purge_expired` |
| `UnitOfWorkService.run` | 1 | Bind the tenant, open one transaction, run the steps in order | `TenantContextService.bind` |
| | 2 | **Any error rolls back every earlier write and raises the standard error** | `FailAtStepFake` in tests |
| `RequestLimitService` | 1 | **Refuse a `Content-Length` above the cap before reading; count streamed bytes; cap decompressed gzip output** | `PayloadTooLargeException` |
| `RateLimitService.hit` | 1 | One atomic counter per bucket and window in Redis (`INCR` then `EXPIRE` in one script) | Redis |
| | 2 | **Over the limit: `RateLimitedException` (429) with `Retry-After`**; headers carry limit and remaining (default 600 per key per minute) | `RateLimitDependency` |
| | 3 | {blue}Redis down: the device-API key limit falls back to an in-process counter; sign-in limits refuse (fail closed){/blue} | `SecuritySettings` |
| `JobNamesService.parse` | 1 | `json.loads` only (never `pickle`); the job name must be in the fixed registry | `register` |
| | 2 | **Validate with the registered schema, `extra=forbid`; no type hint or class path in the payload is followed** | pydantic |

```mermaid
stateDiagram-v2
  [*] --> InProgress: IdempotencyService.begin inserts the key
  InProgress --> Completed: complete stores the first result
  InProgress --> Freed: fail removes the key
  Freed --> InProgress: caller retries
  Completed --> Completed: same key and same body returns the stored result
  Completed --> [*]: removed after 24 hours
```


### 6.3 Slice C - Session and credentials (US-SEC01-013 to 016)


Layer: back end (`libs/accounts`, `libs/api_keys`, `libs/cache`, `libs/common`, `apps/admin_api`, `apps/control_panel`). The sign-in and reset routes are written by EPIC-LGN-01; they call the services below and nothing else. Numbers (lock after 5, 12 characters, last 5, 7 days, 15 minutes idle, 15-minute token, 8-hour refresh) come from baseline section 7 and are settings in `SecuritySettings`. {blue}Tokens are opaque random values kept as hashes in `admin_sessions`, not signed tokens, so that sign-out and a role change work on the server at once.{/blue}


**File table** (31 rows, 76 files).


| File | Class and methods | Story | Contract | Sub-task | State |
|---|---|---|---|---|---|
| backend/libs/common/services/secure_token_service.py<br>+ J: backend/libs/common/services/test_secure_token_service.py | **SecureTokenService**: `new_token(nbytes=32)` over `secrets`; `new_digits(n)` for the second-factor challenge id; minimum length enforced | US-SEC01-013 | - | ST-SEC01-013-BE-01 | New |
| backend/libs/common/services/secret_cipher_service.py<br>+ J: backend/libs/common/services/test_secret_cipher_service.py | **SecretCipherService**: `encrypt(plain)`, `decrypt(blob)` AES-256-GCM, key from settings (key service) | US-SEC01-016 | - | ST-SEC01-016-BE-01 | New |
| backend/libs/common/services/clock_service.py<br>+ J: backend/libs/common/services/test_clock_service.py | **ClockService**: `now_utc()`, `add_days(moment, n)`, `FakeClock` for clock tests | US-SEC01-014, US-SEC01-015, US-SEC01-018, US-SEC01-019 | - | ST-SEC01-014-BE-01 | New |
| backend/libs/api_keys/models/api_key_model.py<br>backend/libs/api_keys/repositories/api_key/{contract.py,database.py,__init__.py} | **ApiKeyModel**, **ApiKeyRepository**: table `api_keys` (Annex C); `get_by_key_id`, `insert`, `set_status` | US-SEC01-013 | - | ST-SEC01-013-BE-02 | New |
| backend/libs/api_keys/services/key_service.py<br>+ J: backend/libs/api_keys/services/test_key_service.py | **KeyService**: `create(scope, label, key_scope)` returns the secret once; `revoke(actor, key_id)` (status table, cache evict, audit) | US-SEC01-013, US-SEC01-009 | - | ST-SEC01-013-BE-03 | New |
| backend/libs/api_keys/services/key_verification_service.py<br>+ J: backend/libs/api_keys/services/test_key_verification_service.py | **KeyVerificationService**: `verify(raw_key)` looks up by `key_id`, compares the SHA-256 in constant time, returns a `Principal` | US-SEC01-013, US-SEC01-001 | - | ST-SEC01-013-BE-04 | New |
| backend/libs/api_keys/__init__.py<br>backend/libs/tenants/__init__.py | (doors): `__all__` | US-SEC01-013 | - | ST-SEC01-013-BE-05 | Extend (exist, empty doors) |
| backend/libs/accounts/services/password_hash_service.py<br>+ J: backend/libs/accounts/services/test_password_hash_service.py | **PasswordHashService**: `hash(password)` Argon2id with salt, `verify(password, stored)`, `needs_rehash(stored)` | US-SEC01-013 | - | ST-SEC01-013-BE-06 | New |
| backend/libs/accounts/models/admin_user_model.py<br>backend/libs/accounts/repositories/user/{contract.py,database.py,__init__.py} | **AdminUserModel**, **UserRepository**: table `admin_users` (+ `failed_count`, `locked_at`, `role_code`); `get_by_username`, `get`, `save_failure`, `reset_failures`, `set_role` | US-SEC01-014 | - | ST-SEC01-014-BE-02 | New |
| backend/libs/accounts/policies/account_lock_policy.py<br>+ J: backend/libs/accounts/policies/test_account_lock_policy.py | **AccountLockPolicy**: `is_locked(user)`, `register_failure(user)` (5th wrong attempt locks), `unlock(user)` | US-SEC01-014 | - | ST-SEC01-014-BE-03 | New |
| backend/libs/accounts/policies/password_policy.py<br>backend/libs/accounts/policies/common_password_policy.py<br>+ J: backend/libs/accounts/policies/test_password_policy.py | **PasswordPolicy**, **CommonPasswordPolicy**: `check(new_password, history_hashes, username)` (12 characters, last 5); `is_common(password)` over the bundled list | US-SEC01-014 | - | ST-SEC01-014-BE-04 | New |
| backend/config/common_passwords.txt | (data file): one password per line, loaded once at start-up; source to be confirmed (B-15) | US-SEC01-014 | - | ST-SEC01-014-BE-05 | New (blue: Suggested list) |
| backend/libs/accounts/models/password_history_model.py<br>backend/libs/accounts/repositories/password_history/{contract.py,database.py,__init__.py} | **PasswordHistoryModel**, **PasswordHistoryRepository**: table `password_history`; `last_hashes(user_id, 5)`, `add(user_id, hash)` | US-SEC01-014 | - | ST-SEC01-014-BE-06 | New |
| backend/libs/accounts/services/invitation_link_service.py<br>backend/libs/accounts/models/invitation_link_model.py<br>backend/libs/accounts/repositories/invitation_link/{contract.py,database.py,__init__.py}<br>+ J: backend/libs/accounts/services/test_invitation_link_service.py | **InvitationLinkService**, **InvitationLinkModel**, **InvitationLinkRepository**: `issue(user_id, purpose)` (7 days, hashed, cancels the earlier link), `consume(raw_token)` (one use); table `invitation_links` | US-SEC01-014 | - | ST-SEC01-014-BE-07 | New |
| backend/libs/accounts/services/password_service.py<br>+ J: backend/libs/accounts/services/test_password_service.py | **PasswordService**: `set_password(user, new_password, link)`, `request_reset(username)` (same answer always), `change_password(user, old, new)` | US-SEC01-014, US-SEC01-016 | - | ST-SEC01-014-BE-08 | New |
| backend/apps/control_panel/commands/unlock_account_command.py<br>+ J: backend/apps/control_panel/commands/test_unlock_account_command.py | **UnlockAccountCommand**: `run(username)` host-side unlock of the only Super Admin (B-11), writes the audit entry | US-SEC01-014 | - | ST-SEC01-014-BE-09 | New (blue: Suggested) |
| backend/tests/security/test_lockout.py<br>backend/tests/security/test_password_policy.py<br>backend/tests/security/test_reset_links.py | **TestLockout**, **TestPasswordPolicy**, **TestResetLinks**: `test_fifth_wrong_attempt_locks_until_admin_unlocks`; `test_short_repeat_and_common_refused`; `test_link_once_7_days_resend_cancels` (fake clock) | US-SEC01-014 | - | ST-SEC01-014-BE-10 | New |
| backend/tests/security/test_credential_storage.py<br>backend/tests/security/test_token_randomness.py | **TestCredentialStorage**, **TestTokenRandomness**: `test_stored_password_and_key_are_hashes`; `test_token_length_and_source` | US-SEC01-013 | - | ST-SEC01-013-BE-07 | New |
| backend/libs/accounts/policies/session_time_policy.py<br>+ J: backend/libs/accounts/policies/test_session_time_policy.py | **SessionTimePolicy**: `is_idle_expired(now, last_seen)` 15 min, `is_access_expired(now, issued)` 15 min, `is_refresh_expired(now, started)` 8 h | US-SEC01-015 | - | ST-SEC01-015-BE-01 | New |
| backend/libs/accounts/models/admin_session_model.py<br>backend/libs/accounts/repositories/session/{contract.py,database.py,__init__.py} | **AdminSessionModel**, **SessionRepository**: table `admin_sessions` (token hashes only); `get_by_access_hash`, `get_by_refresh_hash`, `insert`, `rotate`, `revoke`, `touch` | US-SEC01-015 | - | ST-SEC01-015-BE-02 | New |
| backend/libs/accounts/services/session_service.py<br>+ J: backend/libs/accounts/services/test_session_service.py | **SessionService**: `create(user, client)`, `validate(access_token)`, `rotate(refresh_token)`, `revoke(session_id)` | US-SEC01-015, US-SEC01-001 | - | ST-SEC01-015-BE-03 | New |
| backend/libs/accounts/services/session_cookie_service.py<br>+ J: backend/libs/accounts/services/test_session_cookie_service.py | **SessionCookieService**: `attributes(kind)` returns HttpOnly, Secure, SameSite=Strict, path, max age for the access and refresh cookies | US-SEC01-015 | - | ST-SEC01-015-BE-04 | New |
| backend/apps/admin_api/presenters/session_cookie_presenter.py<br>+ J: backend/apps/admin_api/presenters/test_session_cookie_presenter.py | **SessionCookiePresenter**: `attach(response, session)`, `clear(response)` | US-SEC01-015 | - | ST-SEC01-015-BE-05 | New |
| backend/tests/security/test_sessions.py<br>backend/tests/security/test_cookies.py | **TestSessions**, **TestCookies**: `test_idle_and_old_token_refused`, `test_refresh_rotates_and_signout_ends_session`; `test_cookie_attributes`, `test_new_session_value_at_sign_in` | US-SEC01-015 | - | ST-SEC01-015-BE-06 | New |
| backend/libs/accounts/models/mfa_factor_model.py<br>backend/libs/accounts/repositories/mfa_factor/{contract.py,database.py,__init__.py} | **MfaFactorModel**, **MfaFactorRepository**: table `mfa_factors` (secret stored encrypted, `last_used_step`); `get`, `save`, `mark_used` | US-SEC01-016 | - | ST-SEC01-016-BE-02 | New |
| backend/libs/accounts/policies/mfa_requirement_policy.py<br>+ J: backend/libs/accounts/policies/test_mfa_requirement_policy.py | **MfaRequirementPolicy**: `is_required(role)` true for 10001 and 20001; the list is a setting (B-10) | US-SEC01-016 | - | ST-SEC01-016-BE-03 | New |
| backend/libs/accounts/services/mfa_service.py<br>+ J: backend/libs/accounts/services/test_mfa_service.py | **MfaService**: `begin_enrolment(user)`, `confirm_enrolment(user, code)`, `verify(user, code)` TOTP, one use per time step | US-SEC01-016 | - | ST-SEC01-016-BE-04 | New |
| backend/libs/cache/services/challenge_cache_service.py<br>+ J: backend/libs/cache/services/test_challenge_cache_service.py | **ChallengeCacheService**: `put(challenge_id, user_id, ttl=300)`, `take(challenge_id)` read and delete in one step | US-SEC01-016 | - | ST-SEC01-016-BE-05 | New |
| backend/libs/accounts/services/sign_in_service.py<br>+ J: backend/libs/accounts/services/test_sign_in_service.py | **SignInService**: `sign_in(username, password, client)`, `complete_mfa(challenge_id, code, client)`, `sign_out(session_id)` | US-SEC01-016, US-SEC01-014, US-SEC01-015 | - | ST-SEC01-016-BE-06 | New |
| backend/libs/accounts/__init__.py | (door): `__all__` | US-SEC01-014 | - | ST-SEC01-014-BE-11 | Extend (exists, empty door) |
| backend/tests/security/test_sign_in_messages.py<br>backend/tests/security/test_mfa.py | **TestSignInMessages**, **TestMfa**: `test_same_answer_unknown_wrong_locked`, `test_rate_limit_on_sign_in_and_reset`; `test_second_proof_for_named_roles_every_time` | US-SEC01-016 | - | ST-SEC01-016-BE-07 | New |



**Steps of the non-trivial methods.**

| Method | Step | What happens | Depends on |
|---|---|---|---|
| `KeyService.create` | 1 | Build `key_id` and a 32-byte secret | `SecureTokenService.new_token` |
| | 2 | **Store only the SHA-256 of the full key**; the full key is returned once to the caller | `ApiKeyRepository.insert` |
| | 3 | Audit entry `KEY_CREATED` (no secret in it) | `AuditService.record` |
| `KeyService.revoke` | 1 | **Check `active` to `revoked` in the status table** | `KeyStatusPolicy.assert_allowed` |
| | 2 | Save, then **evict the cache entry at once** (a revoked key is refused within 60 seconds at most, at once on this node) | `KeyCacheService.evict` |
| | 3 | Audit entry `KEY_REVOKED` | `AuditService.record` |
| `PasswordHashService.hash` | 1 | Argon2id with a random salt; parameters in settings; `needs_rehash` on sign-in | `argon2-cffi` |
| `PasswordPolicy.check` | 1 | **At least 12 characters; not equal to the user name; not one of the last 5 hashes** | `PasswordHistoryRepository.last_hashes` |
| | 2 | **Not on the common list; the refusal states the rule** | `CommonPasswordPolicy.is_common` |
| `AccountLockPolicy.register_failure` | 1 | Add one to `failed_count`; **at 5 set `locked_at`**; a correct sign-in resets the count | `UserRepository.save_failure` |
| | 2 | **Locked until `unlock`** by an administrator (`UserService.unlock_account`) or the host command | `UserService`, `UnlockAccountCommand` |
| `InvitationLinkService.issue` | 1 | **Cancel the earlier open link of the user, then store the hash of a new token with an expiry 7 days ahead** | `SecureTokenService`, `ClockService.add_days` |
| `InvitationLinkService.consume` | 1 | **Find by hash; refuse when used, cancelled or expired; mark used in the same step** | `InvitationLinkRepository` |
| `PasswordService.request_reset` | 1 | **Answer is always the same, whether the account exists or not**; a link is issued only when it exists | `InvitationLinkService.issue` |
| `SignInService.sign_in` | 1 | **Count the attempt per client and per user name; over the limit refuse (fail closed)** | `RateLimitService.hit` |
| | 2 | Find the user; **when unknown, run a dummy hash check so the time is the same** | `PasswordHashService.verify` |
| | 3 | **Locked or wrong password: register the failure, count `failed_count`, answer with the one message** | `AccountLockPolicy`, `MetricsService.count_failed_sign_in` |
| | 4 | Role needs a second proof: store a challenge (5 minutes, one use) and return its id; otherwise create the session | `MfaRequirementPolicy.is_required`, `ChallengeCacheService.put` |
| | 5 | **Audit entry for success or failure** | `AuditService.record` |
| `SignInService.complete_mfa` | 1 | Take the challenge (read and delete in one step) | `ChallengeCacheService.take` |
| | 2 | **Verify the code; refuse a time step already used** | `MfaService.verify` |
| | 3 | **Issue a new session value; any earlier one for the browser no longer works** | `SessionService.create` |
| `MfaService.verify` | 1 | Decrypt the secret, check TOTP with one step either side | `SecretCipherService.decrypt`, `pyotp` |
| | 2 | **Store `last_used_step`; a repeat inside the window is refused** | `MfaFactorRepository.mark_used` |
| `SessionService.create` | 1 | Two new random values (access, refresh); store hashes and the three expiry times | `SecureTokenService`, `SessionRepository.insert` |
| `SessionService.validate` | 1 | **Apply idle (15 minutes) and token age (15 minutes); update `last_seen`** | `SessionTimePolicy` |
| `SessionService.rotate` | 1 | **Refuse when the refresh value is older than 8 hours since sign-in** | `SessionTimePolicy.is_refresh_expired` |
| | 2 | **Replace the refresh value with a new one; keep the old hash as `previous_refresh_hash`** | `SessionRepository.rotate` |
| | 3 | **If the previous value is used again, end the whole session** | `SessionRepository.revoke` |
| `SessionService.revoke` | 1 | Sign-out ends the session on the server; later calls are refused | `SessionRepository.revoke` |
| `SessionCookieService.attributes` | 1 | **HttpOnly, Secure, SameSite=Strict; `__Secure-` prefix; access cookie path `/admin/v1`, refresh cookie path `/admin/v1/auth/refresh`** | `SecuritySettings` |

```mermaid
sequenceDiagram
  participant B as Browser
  participant L as Sign-in route of EPIC-LGN-01
  participant S as SignInService
  participant RL as RateLimitService
  participant P as PasswordHashService
  participant K as AccountLockPolicy
  participant CH as ChallengeCacheService
  participant M as MfaService
  participant SS as SessionService
  participant AU as AuditService
  B->>L: POST sign-in with user name and password
  L->>S: sign_in(username, password, client)
  S->>RL: hit(sign_in bucket)
  S->>P: verify(password, stored hash)
  alt wrong password or locked or unknown
    S->>K: register_failure
    S->>AU: record(SIGN_IN_FAILURE)
    S-->>L: UnauthorizedException with the one message
  else correct and second proof needed
    S->>CH: put(challenge_id, user_id)
    S-->>L: challenge id
    B->>L: POST second-factor code
    L->>S: complete_mfa(challenge_id, code)
    S->>CH: take(challenge_id)
    S->>M: verify(user, code)
    S->>SS: create(user, client)
    S->>AU: record(SIGN_IN_SUCCESS)
    L-->>B: cookies set by SessionCookiePresenter
  end
```


### 6.4 Slice D - Audit, logging and security documents (US-SEC01-017 to 019, 025)


Layer: back end (`libs/audit`, `libs/observability`, `libs/common`, `apps/scheduler`, `apps/control_panel`), alerts file, two documents. The audit tables are in section 5. {blue}Audit retention is a separate setting (12 months, HLD) from log retention (3 months, T-D4): see section 11, point 9.{/blue}


**File table** (21 rows, 46 files).


| File | Class and methods | Story | Contract | Sub-task | State |
|---|---|---|---|---|---|
| backend/libs/common/policies/sensitive_field_policy.py<br>+ J: backend/libs/common/policies/test_sensitive_field_policy.py | **SensitiveFieldPolicy**: `SENSITIVE_FIELDS`, `is_sensitive(name)`, `mask(value)`, `strip(mapping)` (drop or mask, nested) | US-SEC01-017 | - | ST-SEC01-017-BE-01 | New |
| backend/libs/observability/services/log_masking_service.py<br>+ J: backend/libs/observability/services/test_log_masking_service.py | **LogMaskingService**: `filter(record)` masks sensitive fields, removes line breaks, never logs images, templates, passwords, keys, codes or tokens | US-SEC01-017, US-SEC01-006 | - | ST-SEC01-017-BE-02 | New |
| backend/apps/recognition_api/presenters/base_presenter.py<br>backend/apps/admin_api/presenters/base_presenter.py<br>+ J: backend/apps/recognition_api/presenters/test_base_presenter.py | **BasePresenter**: `present(model, allowed_fields)` returns only listed fields, then `SensitiveFieldPolicy.strip` | US-SEC01-017 | - | ST-SEC01-017-BE-03 | New |
| backend/scripts/gate_log_scan.py<br>+ J: backend/scripts/test_gate_log_scan.py | **LogScanGate**: `run(log_folder)` scans test-run logs for keys, tokens, hashes, base64 images, 512-value vectors | US-SEC01-017 | - | ST-SEC01-017-BE-04 | New |
| backend/tests/security/test_masking.py | **TestMasking**: `test_response_leaves_out_field(field)`, `test_log_masks_field(field)` one case per sensitive field | US-SEC01-017 | - | ST-SEC01-017-BE-05 | New |
| backend/libs/audit/enums/audit_action_enum.py<br>backend/libs/audit/ports/audit_writer_port.py | **AuditAction**, **AuditWriterPort**: `AuditAction` members (sign-in, refusal, lock, unlock, role change, key create or revoke, admin action); `AuditWriterPort.record(...)` | US-SEC01-018 | - | ST-SEC01-018-BE-01 | New |
| backend/libs/audit/models/audit_log_model.py<br>backend/libs/audit/repositories/audit_log/{contract.py,database.py,__init__.py} | **AuditLogModel**, **AuditLogRepository**: table `admin_audit_log` and `audit_chain_head`; `append(entry)` locks the head row, `range(tenant, a, b)`, `delete_before(cutoff)` only for the retention role | US-SEC01-018 | - | ST-SEC01-018-BE-02 | New |
| backend/libs/audit/services/audit_service.py<br>+ J: backend/libs/audit/services/test_audit_service.py | **AuditService**: `record(actor, action, target, result, tenant_id, details)` masks details, chains, appends | US-SEC01-018, US-SEC01-004 | - | ST-SEC01-018-BE-03 | New |
| backend/libs/audit/services/audit_chain_service.py<br>+ J: backend/libs/audit/services/test_audit_chain_service.py | **AuditChainService**: `link(previous_hash, entry)` HMAC-SHA256 over a canonical form | US-SEC01-018 | - | ST-SEC01-018-BE-04 | New |
| backend/libs/audit/services/audit_verify_service.py<br>+ J: backend/libs/audit/services/test_audit_verify_service.py | **AuditVerifyService**: `verify_chain(tenant_id, start, end)` returns the first broken entry, or none | US-SEC01-018 | - | ST-SEC01-018-BE-05 | New |
| backend/libs/audit/services/audit_retention_service.py<br>backend/libs/audit/services/audit_fakes.py<br>+ J: backend/libs/audit/services/test_audit_retention_service.py | **AuditRetentionService**, **InMemoryAuditWriter**: `purge_before(cutoff)` writes a checkpoint entry first; `InMemoryAuditWriter` is the test stand-in | US-SEC01-018 | - | ST-SEC01-018-BE-06 | New |
| backend/apps/scheduler/tasks/audit_retention_task.py<br>backend/apps/scheduler/tasks/audit_integrity_task.py<br>backend/apps/control_panel/commands/verify_audit_chain_command.py<br>+ J: backend/apps/scheduler/tasks/test_audit_retention_task.py | **AuditRetentionTask**, **AuditIntegrityTask**, **VerifyAuditChainCommand**: `run()` nightly purge; `run()` nightly chain check (raises the alert counter); `run(tenant)` on demand | US-SEC01-018 | - | ST-SEC01-018-BE-07 | New |
| backend/libs/audit/__init__.py<br>backend/libs/observability/__init__.py | (doors): `__all__` | US-SEC01-018 | - | ST-SEC01-018-BE-08 | Extend (exist, empty doors) |
| backend/tests/security/test_audit_events.py<br>backend/tests/security/test_audit_chain.py | **TestAuditEvents**, **TestAuditChain**: `test_entry_per_event_type`; `test_changed_or_removed_entry_detected`, `test_only_retention_role_can_delete` | US-SEC01-018 | - | ST-SEC01-018-BE-09 | New |
| backend/libs/observability/services/metrics_service.py<br>backend/libs/observability/services/tracing_service.py<br>+ J: backend/libs/observability/services/test_metrics_service.py | **MetricsService**, **TracingService**: `count_failed_sign_in(role_scope)`, `count_key_rejected(reason)`, `count_refusal(route)`; `new_request_id()`, `accept_request_id(header)` (validated, else new) | US-SEC01-019, US-SEC01-026 | - | ST-SEC01-019-BE-01 | New |
| backend/libs/observability/services/security_log_service.py<br>backend/libs/observability/ports/log_sink_port.py<br>+ J: backend/libs/observability/services/test_security_log_service.py | **SecurityLogService**, **LogSinkPort**: `refusal(request_ctx, reason)`, `sign_in(result)`; `LogSinkPort.write(line)`; stand-in `StdoutLogSink` writes JSON lines to standard output | US-SEC01-019, US-SEC01-001 | - | ST-SEC01-019-BE-02 | New |
| backend/config/log_settings.py | **LogSettings**: `log_retention_days=90`, `audit_retention_months=12`, sink name; checked by `LogStoreSettingsCheck` | US-SEC01-019, US-SEC01-018 | - | ST-SEC01-019-BE-03 | New |
| infra/monitoring/security_alerts.rules.yml | (alert rules): failed sign-ins over N in M minutes; unusual key use (rejected-key rate); audit chain broken; mail to the operations list | US-SEC01-019 | - | ST-SEC01-019-BE-04 | New (blue: suggested location) |
| backend/tests/security/test_alert_rules.py<br>backend/tests/security/test_log_store_settings.py | **AlertRulesCheck**, **LogStoreSettingsCheck**: `verify(rules_path)` rules exist with owner and threshold; `verify(settings)` one sink, write-only role named, 90 days | US-SEC01-019 | - | ST-SEC01-019-BE-05 | New |
| docs/modules/SEC/THREAT-NOTES-v0.1.md | **ThreatNoteDocument**: `review(flow)` the note per risky flow; first text is Appendix A of this LLD | US-SEC01-025 | - | ST-SEC01-025-BE-01 | New (document, no pseudo-code) |
| docs/modules/SEC/INCIDENT-PLAN-v0.1.md<br>docs/modules/SEC/incident-walkthrough-record.md | **IncidentPlanDocument**: `walk_through(date, attendees)` records the walk-through; first text is Appendix B of this LLD | US-SEC01-019 | - | ST-SEC01-019-BE-06 | New (document, no pseudo-code) |



**Steps of the non-trivial methods.**

| Method | Step | What happens | Depends on |
|---|---|---|---|
| `SensitiveFieldPolicy.strip` | 1 | **Drop or mask, at any depth, every field named in `SENSITIVE_FIELDS`** (face template, API key secret, password hash, second-factor secret, session and refresh values, employee id with name in logs) | - |
| `LogMaskingService.filter` | 1 | **Mask sensitive fields and token-shaped strings; remove line breaks; never log an image or a template** | `SensitiveFieldPolicy`, `LineBreakSanitizerService.clean` |
| `LogScanGate.run` | 1 | **Scan the logs written by a test run for key shapes, tokens, hashes, base64 images, 512-value vectors; any hit fails the build** | `GateResult` |
| `AuditService.record` | 1 | **Mask `details` with `SensitiveFieldPolicy.strip`; time is UTC from the clock** | `ClockService.now_utc` |
| | 2 | **Lock the tenant's chain head, link the entry to the previous hash, append, move the head** | `AuditChainService.link`, `AuditLogRepository.append` |
| | 3 | One unit of work with the head update; a failure raises and is handled by the caller (refusals are never turned into allows) | `UnitOfWorkService.run` |
| `AuditChainService.link` | 1 | HMAC-SHA256 over a canonical form (id, tenant, actor, action, target, result, time, details, previous hash); key from settings | `SecuritySettings` |
| `AuditVerifyService.verify_chain` | 1 | **Read a range in order, recompute each hash, report the first entry that does not match or is missing** | `AuditLogRepository.range` |
| `AuditRetentionService.purge_before` | 1 | **Write a checkpoint entry that holds the hash of the last entry kept; then delete older rows with the retention role only** | `AuditLogRepository.delete_before` |
| `AuditIntegrityTask.run` | 1 | Nightly: verify the last day for every tenant; a break raises the alert counter | `AuditVerifyService`, `MetricsService` |
| `MetricsService.count_failed_sign_in` | 1 | Increment `fdapi_failed_sign_in_total{role_scope}`; alert rules read it | `prometheus-client` |

```mermaid
sequenceDiagram
  participant S as Service
  participant AU as AuditService
  participant SF as SensitiveFieldPolicy
  participant CH as AuditChainService
  participant RP as AuditLogRepository
  S->>AU: record(actor, action, target, result, tenant_id, details)
  AU->>SF: strip(details)
  AU->>RP: lock chain head of the tenant
  AU->>CH: link(previous_hash, entry)
  CH-->>AU: entry_hash
  AU->>RP: append(entry) and move head
  Note over RP: the application role cannot update or delete rows
```

**Alert rules** (`infra/monitoring/security_alerts.rules.yml`, {blue}Suggested numbers{/blue}): failed sign-ins above 10 in 5 minutes for one user name or 30 in 5 minutes overall; rejected API keys above 20 in 5 minutes for one tenant; any `fdapi_audit_chain_broken_total` above 0; owner and mail address are named in the rule labels (the operations list).


### 6.5 Slice E - Configuration and delivery (US-SEC01-020 to 024)


Layer: back end (`config/`, `libs/common`, `libs/ml_runtime`, app middleware), Dockerfile, pipeline scripts. The pipeline scripts are small Python programs under `backend/scripts/` so that `make check` and Jenkins run the same code. The log store and deployment settings of EPIC-API-08 are not built here (section 8).


**File table** (23 rows, 58 files).


| File | Class and methods | Story | Contract | Sub-task | State |
|---|---|---|---|---|---|
| backend/config/security_settings.py<br>backend/config/__init__.py<br>+ J: backend/config/test_security_settings.py | **SecuritySettings**: `from_environment()` typed settings (profile, TLS modes, CORS list, timings, limits, retention); no default secret; `.env.example` lists names only | US-SEC01-020, US-SEC01-022 | - | ST-SEC01-020-BE-01 | New |
| backend/config/production_profile.py<br>+ J: backend/config/test_production_profile.py | **ProductionProfileValidator**: `validate(settings)` stops start-up on debug, documentation endpoints, default credentials, wildcard origin, plain database or cache link | US-SEC01-022, US-SEC01-020 | - | ST-SEC01-022-BE-01 | New |
| backend/libs/common/services/transport_guard_service.py<br>+ J: backend/libs/common/services/test_transport_guard_service.py | **TransportGuardService**: `is_secure(scope, trusted_proxies)`; `redirect_target(url)` | US-SEC01-020 | - | ST-SEC01-020-BE-02 | New |
| backend/apps/recognition_api/middleware/transport_guard_middleware.py<br>backend/apps/admin_api/middleware/transport_guard_middleware.py<br>+ J: backend/apps/recognition_api/middleware/test_transport_guard_middleware.py | **TransportGuardMiddleware**: `__call__(scope, receive, send)` refuses or redirects plain HTTP in production; one file in each app | US-SEC01-020 | - | ST-SEC01-020-BE-03 | New |
| backend/tests/security/test_transport.py<br>backend/tests/security/test_infrastructure_evidence.py<br>docs/modules/SEC/evidence/infrastructure-evidence.json | **TestTransport**, **InfrastructureEvidenceCheck**: `test_plain_http_redirected_or_refused`; `verify(evidence)` encryption at rest on, key in key service, TLS minimum, AES-256 named (B-9) | US-SEC01-020 | - | ST-SEC01-020-BE-04 | New |
| backend/Dockerfile<br>.dockerignore<br>.env.example<br>docker-compose.yml<br>scripts/db/init_roles.sql | (settings files): non-root `USER`; `.env` never copied; names only in `.env.example` (`JWT_SECRET` removed); local roles `fdapi_app` (no BYPASSRLS) and `fdapi_platform` | US-SEC01-022 | - | ST-SEC01-022-BE-02 | Extend (Dockerfile, .env.example, docker-compose.yml exist); Keep (.dockerignore); New (init_roles.sql) |
| backend/tests/security/test_production_profile.py<br>backend/tests/security/test_container_settings.py | **TestProductionProfile**, **ContainerSettingsCheck**: `test_production_profile_is_closed`; `verify(dockerfile, policy_files)` non-root user, no `*` permission | US-SEC01-022 | - | ST-SEC01-022-BE-03 | New |
| backend/libs/common/services/security_header_service.py<br>backend/libs/common/policies/no_store_policy.py<br>+ J: backend/libs/common/services/test_security_header_service.py | **SecurityHeaderService**, **NoStorePolicy**: `headers_for(kind)` the header set of section 6.5; `NoStorePolicy.applies(path)` (every route except health) | US-SEC01-021 | - | ST-SEC01-021-BE-01 | New |
| backend/apps/recognition_api/middleware/security_headers_middleware.py<br>backend/apps/admin_api/middleware/security_headers_middleware.py<br>+ J: backend/apps/recognition_api/middleware/test_security_headers_middleware.py | **SecurityHeadersMiddleware**: `__call__(scope, receive, send)` adds the set and `Cache-Control: no-store`; one file in each app | US-SEC01-021 | - | ST-SEC01-021-BE-02 | New |
| backend/apps/admin_api/middleware/origin_allow_list_middleware.py<br>+ J: backend/apps/admin_api/middleware/test_origin_allow_list_middleware.py | **OriginAllowListMiddleware**: `__call__(scope, receive, send)` refuses an `Origin` not on the list; refuses an unsafe method without the console header (second defence against cross-site requests) | US-SEC01-021, US-SEC01-015 | - | ST-SEC01-021-BE-03 | New |
| backend/apps/recognition_api/middleware/request_id_middleware.py<br>backend/apps/admin_api/middleware/request_id_middleware.py<br>+ J: backend/apps/recognition_api/middleware/test_request_id_middleware.py | **RequestIdMiddleware**: `__call__(scope, receive, send)` sets the request id (context and `X-Request-Id`); one file in each app | US-SEC01-026 | - | ST-SEC01-026-BE-01 | New |
| backend/tests/security/test_headers.py<br>backend/tests/security/test_cors.py | **TestHeaders**, **TestCors**: `test_header_set_on_sample_of_routes`, `test_no_store_on_sensitive_routes`; `test_unlisted_origin_refused` | US-SEC01-021 | - | ST-SEC01-021-BE-04 | New |
| backend/scripts/gate_common.py<br>backend/scripts/gate_secrets_scan.py<br>.gitleaks.toml<br>+ J: backend/scripts/test_gate_common.py | **GateResult**, **SecretsScanGate**: `GateResult.ok/fail`; `run(paths)` runs the secrets scan on the repository, built images, fixtures and logs | US-SEC01-023 | - | ST-SEC01-023-BE-01 | New |
| backend/scripts/gate_dependency_audit.py<br>+ J: backend/scripts/test_gate_dependency_audit.py | **DependencyAuditGate**: `run()` pip-audit and npm audit; critical or high with a fix stops the build; without a fix it is logged with a reason | US-SEC01-023 | - | ST-SEC01-023-BE-02 | New |
| backend/scripts/gate_lock_files.py<br>renovate.json<br>+ J: backend/scripts/test_gate_lock_files.py | **LockFileGate**: `run()` lock files exist and are in step with the dependency files; update schedule file present | US-SEC01-023 | - | ST-SEC01-023-BE-03 | New |
| backend/scripts/gate_sbom.py<br>+ J: backend/scripts/test_gate_sbom.py | **SbomGate**: `run(release)` writes the component list (direct and indirect, with versions) to `build/sbom/<release>/` | US-SEC01-023 | - | ST-SEC01-023-BE-04 | New |
| Jenkinsfile | (pipeline file): stages: structure, static rules, secrets, audit, lock files, install with hashes, tests, security suite, SBOM, log scan, image scan, image build | US-SEC01-023, US-SEC01-024, US-SEC01-028 | - | ST-SEC01-023-BE-05 | New (blue: suggested location) |
| backend/scripts/gate_locked_install.py<br>+ J: backend/scripts/test_gate_locked_install.py | **LockedInstallGate**: `run()` install only from the lock file with hashes from the approved registry; a mismatch stops the build | US-SEC01-024 | - | ST-SEC01-024-BE-01 | New |
| backend/scripts/gate_pipeline_settings.py<br>docs/modules/SEC/evidence/pipeline-settings.json<br>+ J: backend/scripts/test_gate_pipeline_settings.py | **PipelineSettingsGate**: `verify(settings_export)` main line protected, change author is not the only releaser, runners isolated, secrets in the secret service | US-SEC01-024 | - | ST-SEC01-024-BE-02 | New |
| backend/scripts/gate_image_provenance.py<br>+ J: backend/scripts/test_gate_image_provenance.py | **ImageProvenanceGate**: `verify(image_labels)` release image carries the pipeline build id and the reviewed commit | US-SEC01-024 | - | ST-SEC01-024-BE-03 | New |
| backend/libs/ml_runtime/services/model_integrity_service.py<br>backend/models/models.manifest.json<br>+ J: backend/libs/ml_runtime/services/test_model_integrity_service.py | **ModelIntegrityService**: `verify_file(path)`, `verify_all()` at start-up; a changed file is refused | US-SEC01-024 | - | ST-SEC01-024-BE-04 | New |
| backend/scripts/fetch_models.py<br>+ J: backend/scripts/test_fetch_models.py | **ModelFetchScript**: `run()` fixed arguments, no shell, approved address from settings, hash check after fetch | US-SEC01-024 | - | ST-SEC01-024-BE-05 | New |
| backend/tests/security/test_model_tamper.py | **TestModelTamper**: `test_changed_model_refused_at_fetch_and_start` | US-SEC01-024 | - | ST-SEC01-024-BE-06 | New |



**Header set** ({blue}Suggested - to confirm, answers B-15; the console adds the nonce form of the content policy{/blue}), made by `SecurityHeaderService.headers_for`:

| Header | API (both apps) | Console (`next.config.ts`) |
|---|---|---|
| `Content-Security-Policy` | `default-src 'none'; frame-ancestors 'none'; base-uri 'none'` | `default-src 'self'; script-src 'self' 'nonce-<n>'; style-src 'self' 'nonce-<n>'; img-src 'self' data:; connect-src 'self' <api origin>; object-src 'none'; frame-ancestors 'none'; base-uri 'self'; form-action 'self'` |
| `X-Content-Type-Options` | `nosniff` | `nosniff` |
| `X-Frame-Options` | `DENY` | `DENY` |
| `Referrer-Policy` | `no-referrer` | `strict-origin-when-cross-origin` |
| `Strict-Transport-Security` | `max-age=31536000; includeSubDomains` | same |
| `Cache-Control` | `no-store` on every route except health (`NoStorePolicy`) | `no-store` on authenticated pages |
| `Permissions-Policy` | `camera=(), microphone=(), geolocation=()` | same |

**Steps of the non-trivial methods.**

| Method | Step | What happens | Depends on |
|---|---|---|---|
| `SecuritySettings.from_environment` | 1 | **Read typed values from the environment only (rule B12); no default secret, no default password; CORS origins are a list, never `*`** | pydantic-settings |
| `ProductionProfileValidator.validate` | 1 | **Stop start-up in production when: debug on; `/docs`, `/redoc` or `/openapi.json` on; a secret equals an example value; a wildcard origin; database `sslmode` below `verify-full`; Redis without TLS; HSTS off** | `SecuritySettings` |
| `TransportGuardService.is_secure` | 1 | **Trust `X-Forwarded-Proto` only from the listed proxies; in production a plain request is redirected (GET) or refused (other methods)** | `SecuritySettings` |
| `OriginAllowListMiddleware.__call__` | 1 | **Refuse an `Origin` not on the list; refuse an unsafe method with a cookie and no `X-FDAPI-Console` header** | `SecuritySettings` |
| `InfrastructureEvidenceCheck.verify` | 1 | **Read `infrastructure-evidence.json` (storage encryption on, key in the key service, TLS minimum, algorithm AES-256) and fail when a field is missing or off** | - |
| `ContainerSettingsCheck.verify` | 1 | **Fail when the Dockerfile has no non-root `USER`, or a policy file under `infra/` has `"Action": "*"` or `"Resource": "*"`** | - |
| `DependencyAuditGate.run` | 1 | Run `pip-audit` and `npm audit`; **a critical or high finding with a fix stops the build; one without a fix is written to the report with its reason** | `GateResult` |
| `LockedInstallGate.run` | 1 | **`uv sync --frozen` and `npm ci`; the lock sources must be the approved registry; a hash mismatch stops the build** | `uv.lock`, lock file of the console |
| `SbomGate.run` | 1 | Write `bom.json` for back end and console under `build/sbom/<release>/` | `cyclonedx-bom` |
| `ModelIntegrityService.verify_file` | 1 | **Compare the SHA-256 with `models.manifest.json`; a changed file is refused** (after fetch and at start-up) | `models.manifest.json` |
| `ModelFetchScript.run` | 1 | Fixed arguments, no shell, address from settings, then `verify_file` for each file | `ModelIntegrityService` |
| `PipelineSettingsGate.verify` | 1 | **Fail unless the export shows: main line protected, review required, the change author cannot be the only releaser, runners isolated, secrets in the secret service** | `pipeline-settings.json` |
| `ImageProvenanceGate.verify` | 1 | **The release image carries the pipeline build id and the reviewed commit; an image without them is not released** | image labels |

**Pipeline order** (`Jenkinsfile`, {blue}Suggested{/blue}): structure check, static rules, secrets scan, dependency audit, lock files, locked install, tests (J, P), security suite (S), log scan, SBOM, image scan (Trivy), image build with provenance labels, pipeline-settings check. A failed stage stops the release.


### 6.6 Slice F - Error handling (US-SEC01-026, 027)


Layer: back end (`libs/common`, app presenters and `main.py`). This slice owns contract C-SEC01-01, the one failure body of every route (Annex D.2). {blue}Codes added to Annex D.5 as new, existing codes unchanged: `INVALID_REQUEST` (400), `PAYLOAD_TOO_LARGE` (413), `CONFLICT` (409), `INTERNAL_ERROR` (500).{/blue}


**File table** (9 rows, 20 files).


| File | Class and methods | Story | Contract | Sub-task | State |
|---|---|---|---|---|---|
| backend/libs/common/errors/base_exception.py<br>backend/libs/common/errors/service_unavailable_exception.py<br>+ J: backend/libs/common/errors/test_base_exception.py | **BaseApiException**, **ServiceUnavailableException**: `code`, `http_status`, `hint`; `SERVICE_UNAVAILABLE` (503) | US-SEC01-026 | C-SEC01-01 | ST-SEC01-026-BE-02 | New |
| backend/libs/common/models/error_body_model.py<br>backend/libs/common/services/error_body_service.py<br>+ J: backend/libs/common/models/test_error_body_model.py | **ErrorBodyModel**, **ErrorBodyService**: `ErrorBodyModel{request_id, outcome, data, error{code, message, hint}}`; `build(exc, request_id)` maps unknown errors to a generic body | US-SEC01-026 | C-SEC01-01 | ST-SEC01-026-BE-03 | New |
| backend/apps/recognition_api/presenters/error_presenter.py<br>backend/apps/admin_api/presenters/error_presenter.py<br>+ J: backend/apps/recognition_api/presenters/test_error_presenter.py | **ErrorPresenter**: `present(request, exc)` returns the JSON response; registered in `create_app` | US-SEC01-026 | C-SEC01-01 | ST-SEC01-026-BE-04 | New |
| backend/apps/recognition_api/main.py<br>backend/apps/admin_api/main.py | **create_app**: `create_app()` loads `SecuritySettings`, runs `ProductionProfileValidator`, adds the middleware in order and the three handlers (`BaseApiException`, validation, any other error) | US-SEC01-026 | - | ST-SEC01-026-BE-05 | Extend (exist, raise NotImplementedError) |
| backend/tests/security/test_forced_errors.py | **TestForcedErrors**: `test_no_stack_query_path_or_library_name(layer)` forced error in guard, schema, rule, repository, dependency | US-SEC01-026 | - | ST-SEC01-026-BE-06 | New |
| backend/libs/common/services/outside_call_service.py<br>+ J: backend/libs/common/services/test_outside_call_service.py | **OutsideCallService**: `call(name, operation)` timeout, bounded retries, breaker, call cap; failure becomes `ServiceUnavailableException` | US-SEC01-027 | - | ST-SEC01-027-BE-01 | New |
| backend/libs/common/services/circuit_breaker_service.py<br>backend/libs/common/policies/retry_policy.py<br>+ J: backend/libs/common/services/test_circuit_breaker_service.py | **CircuitBreakerService**, **RetryPolicy**: `allow(name)`, `record_success(name)`, `record_failure(name)`; `next_delay(attempt)`, `should_retry(attempt, error)` | US-SEC01-027 | - | ST-SEC01-027-BE-02 | New |
| backend/libs/common/ports/outside_system_port.py<br>backend/libs/common/services/outside_system_fakes.py | **OutsideSystemPort**, **OutsideSystemFake**: `OutsideSystemPort.invoke(request)`; `OutsideSystemFake.set_mode(ok, slow or fail)` stand-in for e-mail, key service, infrared hook | US-SEC01-027 | - | ST-SEC01-027-BE-03 | New |
| backend/tests/security/test_outside_calls.py | **TestOutsideCalls**: `test_timeout_and_no_internal_detail`, `test_retries_wait_longer_then_stop`, `test_breaker_opens_and_call_cap` | US-SEC01-027 | - | ST-SEC01-027-BE-04 | New |



**Contract C-SEC01-01.** Owner: US-SEC01-026. Used (stand-in not needed) by US-SEC01-028 and by every other epic. Shape: `{request_id, outcome: error or rejected, data, error: {code, message, hint}}`; no stack, query, path or library name.

| Exception | Code | HTTP | Raised by |
|---|---|---|---|
| `UnauthorizedException` | `UNAUTHORIZED` | 401 | authentication services, `SignInService` |
| `ForbiddenException` | `FORBIDDEN` | 403 | `RolePermissionPolicy`, `TenantScopeService` |
| `InvalidRequestException` | `INVALID_REQUEST` | 400 | `ValidationErrorService` |
| `InvalidImageException` | `INVALID_IMAGE` | 400 | `ImageCheckService` |
| `ConflictException` | `CONFLICT` | 409 | status policies, `IdempotencyService` |
| `PayloadTooLargeException` | `PAYLOAD_TOO_LARGE` | 413 | `RequestLimitService`, `ImageCheckService` |
| `RateLimitedException` | `RATE_LIMITED` | 429 | `RateLimitService` |
| `ServiceUnavailableException` | `SERVICE_UNAVAILABLE` | 503 | `OutsideCallService`, `AccessGuardService` (a check that cannot decide) |
| any other exception | `INTERNAL_ERROR` | 500 | `ErrorBodyService.build` (generic text, detail only in the log) |

**Steps of the non-trivial methods.**

| Method | Step | What happens | Depends on |
|---|---|---|---|
| `ErrorBodyService.build` | 1 | Map a `BaseApiException` to its code, status and hint; **map any other exception to the generic `INTERNAL_ERROR` body** | `BaseApiException` |
| | 2 | **The body holds the request id and the fixed message of the code; no `str(exc)`, no traceback, no SQL, no path** | `ErrorBodyModel` |
| | 3 | The full detail goes to the log with the same request id (masked) | `SecurityLogService`, `LogMaskingService` |
| `ErrorPresenter.present` | 1 | Registered for `BaseApiException`, request validation and `Exception` in `create_app` | `ErrorBodyService.build` |
| `OutsideCallService.call` | 1 | **Wait at most the timeout of the named system** | `SecuritySettings` |
| | 2 | **Take a slot from the call cap (bulkhead); no slot is a `ServiceUnavailableException`** | semaphore per name |
| | 3 | **Ask the breaker first; when open, fail at once** | `CircuitBreakerService.allow` |
| | 4 | **Retry with growing waits (0.2, 0.4, 0.8 seconds) up to 3 tries**, only for timeouts and 5xx | `RetryPolicy.next_delay` |
| | 5 | Record success or failure; at the end raise `ServiceUnavailableException` with no inner message | `CircuitBreakerService.record_failure` |

{blue}Numbers (Suggested, settings): timeout 5 seconds, 3 tries, base wait 0.2 seconds doubling, breaker opens after 5 failures in a row for 30 seconds then half-open with one trial call, 10 calls at once per system.{/blue}

```mermaid
stateDiagram-v2
  [*] --> Closed
  Closed --> Open: 5 failures in a row
  Open --> HalfOpen: 30 seconds pass
  HalfOpen --> Closed: trial call succeeds
  HalfOpen --> Open: trial call fails
```


### 6.7 Slice G - Security test set (US-SEC01-028)


Layer: tests and scripts. One suite, run on every release and by `make security`; EPIC-API-09 takes its report as the security test of FR-045.2. It is Deepmindz's own test, not an independent penetration test or a certification (Q-018).


**File table** (5 rows, 9 files).


| File | Class and methods | Story | Contract | Sub-task | State |
|---|---|---|---|---|---|
| backend/tests/security/conftest.py<br>backend/pyproject.toml | **SecurityTestKit**: `make_tenant()`, `client_as(role)`, `key_for(tenant)`, fake clock fixture; pytest marker `security` | US-SEC01-028 | - | ST-SEC01-028-IN-01 | New (conftest); Extend (pyproject.toml exists) |
| backend/tests/security/test_standard_error_body.py | **TestStandardErrorBody**: `test_every_route_error_body_is_standard(route)` contract test of C-SEC01-01 | US-SEC01-028 | C-SEC01-01 (uses) | ST-SEC01-028-IN-02 | New |
| backend/scripts/run_security_suite.py<br>scripts/check.sh<br>Makefile | **SecuritySuiteRunner**: `run()` route inventory, `pytest -m security`, gates, then `SecurityReportBuilder.build`; `make security` | US-SEC01-028 | - | ST-SEC01-028-IN-03 | New (runner); Extend (check.sh, Makefile exist) |
| backend/scripts/security_report.py<br>+ J: backend/scripts/test_security_report.py | **SecurityReportBuilder**: `build(results_folder)` writes one report for EPIC-API-09 (the security test of FR-045.2) | US-SEC01-028 | - | ST-SEC01-028-IN-04 | New |
| frontend/tests/e2e/standard-error.spec.ts | **StandardErrorSpec**: Playwright contract check: an API failure shows only the standard message through the screen client | US-SEC01-028 | - | ST-SEC01-028-IN-05 | New |



**Steps of `SecuritySuiteRunner.run`.**

| Step | What happens | Depends on |
|---|---|---|
| 1 | List the routes of both apps and compare with the guard table and the public list | `RouteInventoryHelper.list_routes` |
| 2 | Run `pytest -m security` (tenant boundary, role, header, injection, session tests and every S test of this LLD) | `SecurityTestKit` |
| 3 | Run the static gates: static rules, secrets, log scan | `StaticRulesGate`, `SecretsScanGate`, `LogScanGate` |
| 4 | Check that every error body of a forced error is the standard body (C-SEC01-01) | `TestStandardErrorBody` |
| 5 | Write one report into `docs/releases/R<n>/sprints/S<nn>/test-results/security/` and hand it to EPIC-API-09 | `SecurityReportBuilder.build` |

A module that lacks a control records it as INTERNAL-TBD-Future in its section 15 and its S test is skipped with a reason in the report, never silently.


### 6.8 Slice H - Front-end shared pieces (US-SEC01-007, 010, 013, 015, 016, 021)


Layer: front end (`src/components`, `src/lib`, `src/features/auth`, `src/store`, tests). No HF screen belongs to this epic. The shared pieces appear inside the HF screens of other epics: the "Copy the secret now" and "Revoke key" dialogs of HF-TEN-12 (api keys), the "Suspend with a reason" dialog of HF-PLT-04, and the sign-in page HF-LGN-01. The ported stylesheet and the shared frame component are not used by this epic (section 6.0).

| HF block (screen, state) | Component that draws it | Rule |
|---|---|---|
| HF-TEN-12 secret-shown-once modal | `SecretShownOnce` | value shown once, cleared on close |
| HF-TEN-12 revoke-confirmation, HF-PLT-04 suspend-dialog, reactivate-dialog, offboard | `ConfirmWithReason` | reason required, no double submit, one `Idempotency-Key` per open dialog |
| Every text field of every screen | `SafeText`, `SafeLink` | text only; links limited to `https`, `http`, `mailto` |
| HF-LGN-01 sign-in, second-factor state | `AuthService`, `signInSchema`, `ApiClient` (page by EPIC-LGN-01) | no token in script; one message for every failed sign-in |


**File table** (10 rows, 27 files).


| File | Class and methods | Story | Contract | Sub-task | State |
|---|---|---|---|---|---|
| frontend/src/components/ui/SafeText/{SafeText.tsx,index.ts,SafeText.test.tsx}<br>frontend/src/components/ui/SafeLink/{SafeLink.tsx,index.ts,SafeLink.test.tsx} | **SafeText**, **SafeLink**: `render({value, max})` of SafeText prints text as text, removes bidi and control characters; `render({href})` of SafeLink allows `https`, `http`, `mailto` only | US-SEC01-007 | - | ST-SEC01-007-FE-01 | New |
| frontend/src/lib/csv-safe.ts<br>frontend/src/lib/csv-safe.test.ts | **escapeCsvCell**: `escapeCsvCell(value)` prefixes a quote when a cell starts with `=`, `+`, `-`, `@` | US-SEC01-007 | - | ST-SEC01-007-FE-02 | New |
| frontend/eslint.config.mjs | (lint rules): no `dangerouslySetInnerHTML`, no `innerHTML`, no `eval`; fails `npm run lint` | US-SEC01-007 | - | ST-SEC01-007-FE-03 | New (the console has no package.json or lint file yet) |
| frontend/tests/e2e/script-strings.spec.ts | **ScriptStringsSpec**: `shows_script_strings_as_text(screen)` runs `hostile_strings.json` on each screen epic's text fields | US-SEC01-007 | - | ST-SEC01-007-FE-04 | New |
| frontend/src/components/console/ConfirmWithReason/{ConfirmWithReason.tsx,index.ts,ConfirmWithReason.test.tsx}<br>frontend/stories/console/ConfirmWithReason.stories.tsx | **ConfirmWithReason**: `onConfirm(reason)`: the reason is required, button disabled while sending (no double submit), sends one `Idempotency-Key` per open dialog | US-SEC01-010 | - | ST-SEC01-010-FE-01 | New |
| frontend/src/components/console/SecretShownOnce/{SecretShownOnce.tsx,index.ts,SecretShownOnce.test.tsx}<br>frontend/stories/console/SecretShownOnce.stories.tsx | **SecretShownOnce**: `onClose()`: shows the value once, copy button, clears it from memory on close | US-SEC01-013 | - | ST-SEC01-013-FE-01 | New |
| frontend/src/lib/api-client.ts<br>frontend/src/lib/api-error.ts | **ApiClient**: `request(path, init)` credentials included, console header on unsafe methods, no token in script; `ApiError.from(body)` reads the standard failure body | US-SEC01-015 | - | ST-SEC01-015-FE-01 | New |
| frontend/src/features/auth/services/auth.service.ts<br>frontend/src/features/auth/schemas/signInSchema.ts<br>frontend/src/features/auth/constants/signInMessages.ts<br>frontend/src/store/sessionStore.ts | **AuthService**: `signIn(form)`, `verifyMfa(code)`, `signOut()`, `refresh()`; one message `SIGN_IN_FAILED`; the store keeps user, role, tenant, expiry, never a token | US-SEC01-016, US-SEC01-015 | - | ST-SEC01-016-FE-01 | New |
| frontend/tests/e2e/session-storage.spec.ts | **SessionStorageSpec**: `no_token_in_script_or_storage`, `same_message_for_unknown_and_wrong_account` | US-SEC01-016, US-SEC01-015 | - | ST-SEC01-016-FE-02 | New |
| frontend/next.config.ts<br>frontend/src/lib/security-headers.ts | **buildSecurityHeaders**: `buildSecurityHeaders()` for `next.config.ts`; `buildCsp(nonce)` used by `src/proxy.ts` of the shell (EPIC-LGN-01) | US-SEC01-021 | - | ST-SEC01-021-FE-01 | New (the console has no next.config.ts yet) |



**Steps of the non-trivial methods.**

| Method | Step | What happens | Depends on |
|---|---|---|---|
| `SafeText.render` | 1 | Print the value as a React text node; **remove bidirectional and control characters; no `dangerouslySetInnerHTML`** | ESLint rule |
| `SafeLink.render` | 1 | **Allow only `https`, `http`, `mailto`; any other scheme (`javascript:`, `data:`) renders as plain text** | - |
| `escapeCsvCell` | 1 | **A cell that starts with `=`, `+`, `-` or `@` gets a leading quote; quotes doubled; line breaks kept inside quotes** | exports of TEN-08 and API-06 |
| `ConfirmWithReason.onConfirm` | 1 | **Refuse an empty reason; disable the button while the call runs; one `Idempotency-Key` per open dialog** | `ApiClient.request` |
| `SecretShownOnce.onClose` | 1 | Show the secret once with a copy button; **drop it from state when closed, never write it to storage** | - |
| `ApiClient.request` | 1 | **`credentials: include`, no token read or stored; `X-FDAPI-Console` header on unsafe methods** | `OriginAllowListMiddleware` |
| | 2 | Turn a non-2xx body into `ApiError` from the standard body; show only `error.message` and `hint` | `ApiError.from` |
| `AuthService.signIn` | 1 | **Any failure shows the one message `SIGN_IN_FAILED`, whatever the cause** | `signInMessages.ts` |
| `buildSecurityHeaders` | 1 | Return the console header set of section 6.5 for `next.config.ts` | `SecurityHeaderService` values |

**UX cases.** None: this epic has no screen state. The screen epics carry `UX-*` cases for the states that use these pieces.


## 7. Contract ownership

| Contract | Owner story | Used by stories | Built in | Note |
|---|---|---|---|---|
| C-SEC01-01 Standard failure body (every route of `/v1` and `/admin/v1`) | US-SEC01-026 | US-SEC01-028 (contract test); every other story that refuses or fails; every other epic | `ErrorBodyModel`, `ErrorBodyService`, `BaseApiException`, `ErrorPresenter` (slice F) | Owned here. No reference-only contract (this epic calls no contract of another epic). Shape and codes follow Annex D.2 and D.5; four codes are added (section 6.6). |

Other epics own the routes that use the guards of slice A; this epic owns no route.



## 7a. Security controls: OWASP control table

Every row is a class and method of a slice of this LLD. Sub-task is the reserved id of the slice row. This is the platform epic, so every row is New; other epics write `Reuse <class> (EPIC-SEC-01)`. Criteria with two codes have a second row under the second code. {blue}Blue{/blue} marks a control that the epic marks as Suggested (to confirm). A01 to A10 all carry controls here; no row is N/A.

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | Every route has a guard or is on the five-route public list; a refusal is logged | US-SEC01-001 | AccessGuardService.authorize_key | ST-SEC01-001-BE-05 | AC-SEC-PLT-01 | New (platform control) |
| A01 | Route inventory test fails when a route has no guard and is not public | US-SEC01-001 | RouteInventoryHelper.list_routes | ST-SEC01-001-BE-10 | AC-SEC-PLT-01 | New (platform control) |
| A01 | Tenant filter on every query; tenant comes from the credential, never the body | US-SEC01-002 | TenantScopedQueryService.apply | ST-SEC01-002-BE-05 | AC-SEC-PLT-02 | New (platform control) |
| A01 | Row-level security is the second lock under the repository filter | US-SEC01-002 | RlsHelper.enable_for_table | ST-SEC01-002-BE-07 | AC-SEC-PLT-02 | New (platform control) |
| A01 | Role check on the route itself, so a hidden button is not the only protection | US-SEC01-003 | RolePermissionPolicy.require | ST-SEC01-003-BE-02 | AC-SEC-PLT-03 | New (platform control) |
| A01 | Role change applies on the next request (role read every request) | US-SEC01-004 | UserService.change_role | ST-SEC01-004-BE-01 | AC-SEC-PLT-04 | New (platform control) |
| A01 | An error inside a security check ends in refusal (second code of the criterion) | US-SEC01-001 | SessionAuthenticationService.authenticate | ST-SEC01-001-BE-04 | AC-SEC-PLT-23 | New (platform control) |
| A02 | Plain HTTP is redirected or refused; secure link settings for database, cache and outside calls | US-SEC01-020 | TransportGuardService.is_secure | ST-SEC01-020-BE-02 | AC-SEC-PLT-05 | New (platform control) |
| A02 | Encryption at rest is on and keys sit in a key service (evidence check) | US-SEC01-020 | InfrastructureEvidenceCheck.verify | ST-SEC01-020-BE-04 | AC-SEC-PLT-06 | New (platform control) |
| A02 | Passwords stored as Argon2id hashes | US-SEC01-013 | PasswordHashService.hash | ST-SEC01-013-BE-06 | AC-SEC-PLT-07 | New (platform control) |
| A02 | API keys stored as SHA-256 hashes, secret shown once | US-SEC01-013 | KeyService.create | ST-SEC01-013-BE-03 | AC-SEC-PLT-07 | New (platform control) |
| A02 | No secret in repository, images, fixtures or logs | US-SEC01-023 | SecretsScanGate.run | ST-SEC01-023-BE-01 | AC-SEC-PLT-08 | New (platform control) |
| A02 | Sensitive fields masked or left out of replies and log lines | US-SEC01-017 | SensitiveFieldPolicy.strip | ST-SEC01-017-BE-01 | AC-SEC-PLT-09 | New (platform control) |
| A02 | {blue}No-store on every response except health{/blue} | US-SEC01-021 | NoStorePolicy.applies | ST-SEC01-021-BE-01 | AC-SEC-PLT-10 | New (platform control) |
| A02 | {blue}Tokens and one-time values from the secure random source only{/blue} | US-SEC01-013 | SecureTokenService.new_token | ST-SEC01-013-BE-01 | AC-SEC-PLT-11 | New (platform control) |
| A02 | No secret or template in logs (second code of the criterion) | US-SEC01-017 | LogMaskingService.filter | ST-SEC01-017-BE-02 | AC-SEC-PLT-48 | New (platform control) |
| A03 | Every field checked by a strict request schema; the error names the field | US-SEC01-005 | ValidationErrorService.to_field_issues | ST-SEC01-005-BE-04 | AC-SEC-PLT-12 | New (platform control) |
| A03 | Parameterised queries only; search text escaped | US-SEC01-006 | SafeQueryService.like_pattern | ST-SEC01-006-BE-01 | AC-SEC-PLT-13 | New (platform control) |
| A03 | Text is shown as text; no raw HTML | US-SEC01-007 | SafeText.render | ST-SEC01-007-FE-01 | AC-SEC-PLT-14 | New (platform control) |
| A03 | Image type read from content, size and name checked, decoded in memory only | US-SEC01-008 | ImageCheckService.check | ST-SEC01-008-BE-02 | AC-SEC-PLT-15 | New (platform control) |
| A03 | {blue}Sort and filter names must be on the allowed list{/blue} | US-SEC01-005 | ListQueryModel.check_sort_and_filters | ST-SEC01-005-BE-02 | AC-SEC-PLT-16 | New (platform control) |
| A03 | {blue}Line breaks removed from values that go into headers, logs and e-mail{/blue} | US-SEC01-006 | LineBreakSanitizerService.clean | ST-SEC01-006-BE-02 | AC-SEC-PLT-17 | New (platform control) |
| A03 | {blue}No shell and no command from input (static rule){/blue} | US-SEC01-006 | StaticRulesGate.run | ST-SEC01-006-BE-05 | AC-SEC-PLT-18 | New (platform control) |
| A04 | Oversize image is refused with 413 before decoding (second code) | US-SEC01-008 | RequestLimitService.check_content_length | ST-SEC01-011-BE-01 | AC-SEC-PLT-15 | New (platform control) |
| A04 | Only allowed status changes | US-SEC01-009 | StatusTransitionPolicy.assert_allowed | ST-SEC01-009-BE-01 | AC-SEC-PLT-19 | New (platform control) |
| A04 | {blue}A repeated action has no second effect (idempotency key){/blue} | US-SEC01-010 | IdempotencyService.begin | ST-SEC01-010-BE-01 | AC-SEC-PLT-20 | New (platform control) |
| A04 | Size, page and rate limits with the standard error | US-SEC01-011 | RateLimitService.hit | ST-SEC01-011-BE-04 | AC-SEC-PLT-21 | New (platform control) |
| A04 | {blue}Threat note for the risky flows kept with the LLD (Appendix A){/blue} | US-SEC01-025 | ThreatNoteDocument.review | ST-SEC01-025-BE-01 | AC-SEC-PLT-22 | New (platform control) (document, no pseudo-code) |
| A04 | A check that cannot decide refuses and never allows | US-SEC01-001 | AccessGuardService.refuse | ST-SEC01-001-BE-05 | AC-SEC-PLT-23 | New (platform control) |
| A04 | {blue}Multi-write actions run in one unit of work and roll back as a whole{/blue} | US-SEC01-010 | UnitOfWorkService.run | ST-SEC01-010-BE-03 | AC-SEC-PLT-24 | New (platform control) |
| A05 | {blue}The project header set is added to every response{/blue} | US-SEC01-021 | SecurityHeaderService.headers_for | ST-SEC01-021-BE-01 | AC-SEC-PLT-25 | New (platform control) |
| A05 | {blue}Origin allow-list from settings, no wildcard; unsafe methods need the console header{/blue} | US-SEC01-021 | OriginAllowListMiddleware.__call__ | ST-SEC01-021-BE-03 | AC-SEC-PLT-26 | New (platform control) |
| A05 | {blue}Production profile: no default credentials, no debug, no documentation endpoints{/blue} | US-SEC01-022 | ProductionProfileValidator.validate | ST-SEC01-022-BE-01 | AC-SEC-PLT-27 | New (platform control) |
| A05 | One standard failure body, no stack, query, path or library name | US-SEC01-026 | ErrorBodyService.build | ST-SEC01-026-BE-03 | AC-SEC-PLT-28 | New (platform control) |
| A05 | {blue}Settings only from the environment through config/; no production value in the repository{/blue} | US-SEC01-022 | SecuritySettings.from_environment | ST-SEC01-020-BE-01 | AC-SEC-PLT-29 | New (platform control) |
| A05 | {blue}Container runs as a non-root user; no wildcard cloud permission{/blue} | US-SEC01-022 | ContainerSettingsCheck.verify | ST-SEC01-022-BE-03 | AC-SEC-PLT-30 | New (platform control) |
| A06 | Dependency audit: critical and high with a fix stop the build | US-SEC01-023 | DependencyAuditGate.run | ST-SEC01-023-BE-02 | AC-SEC-PLT-31 | New (platform control) |
| A06 | {blue}Locked versions and a scheduled update{/blue} | US-SEC01-023 | LockFileGate.run | ST-SEC01-023-BE-03 | AC-SEC-PLT-32 | New (platform control) |
| A06 | {blue}Component list per release{/blue} | US-SEC01-023 | SbomGate.run | ST-SEC01-023-BE-04 | AC-SEC-PLT-33 | New (platform control) |
| A06 | {blue}Install only from the lock file with hashes from the approved registry{/blue} | US-SEC01-024 | LockedInstallGate.run | ST-SEC01-024-BE-01 | AC-SEC-PLT-34 | New (platform control) |
| A06 | {blue}Protected main line, two people, isolated runners, secrets in the secret service{/blue} | US-SEC01-024 | PipelineSettingsGate.verify | ST-SEC01-024-BE-02 | AC-SEC-PLT-35 | New (platform control) |
| A07 | Lock after 5 wrong sign-ins until an administrator unlocks | US-SEC01-014 | AccountLockPolicy.register_failure | ST-SEC01-014-BE-03 | AC-SEC-PLT-36 | New (platform control) |
| A07 | Password of 12 characters, not one of the last 5 | US-SEC01-014 | PasswordPolicy.check | ST-SEC01-014-BE-04 | AC-SEC-PLT-37 | New (platform control) |
| A07 | Reset and invitation link works once, 7 days, resend cancels the earlier | US-SEC01-014 | InvitationLinkService.consume | ST-SEC01-014-BE-07 | AC-SEC-PLT-37 | New (platform control) |
| A07 | Idle 15 minutes, token 15 minutes, refresh 8 hours rotating, server-side sign-out | US-SEC01-015 | SessionService.validate | ST-SEC01-015-BE-03 | AC-SEC-PLT-38 | New (platform control) |
| A07 | Rate limit on sign-in and reset; one answer for unknown, wrong or locked account | US-SEC01-016 | SignInService.sign_in | ST-SEC01-016-BE-06 | AC-SEC-PLT-39 | New (platform control) |
| A07 | {blue}Cookie HttpOnly, Secure, SameSite; new session value at sign-in{/blue} | US-SEC01-015 | SessionCookieService.attributes | ST-SEC01-015-BE-04 | AC-SEC-PLT-40 | New (platform control) |
| A07 | {blue}Common and breached passwords refused{/blue} | US-SEC01-014 | CommonPasswordPolicy.is_common | ST-SEC01-014-BE-04 | AC-SEC-PLT-41 | New (platform control) |
| A07 | Authenticator-app code at every sign-in for the named roles | US-SEC01-016 | MfaService.verify | ST-SEC01-016-BE-04 | AC-SEC-PLT-42 | New (platform control) |
| A08 | Image checked by content, never trusted by name (second code) | US-SEC01-008 | ImageCheckService.check | ST-SEC01-008-BE-02 | AC-SEC-PLT-15 | New (platform control) |
| A08 | {blue}Model file hash checked after fetch (second code){/blue} | US-SEC01-024 | ModelFetchScript.run | ST-SEC01-024-BE-05 | AC-SEC-PLT-34 | New (platform control) |
| A08 | {blue}Release cannot be made by the author alone (second code){/blue} | US-SEC01-024 | PipelineSettingsGate.verify | ST-SEC01-024-BE-02 | AC-SEC-PLT-35 | New (platform control) |
| A08 | {blue}Reviewed change; release image built only by the pipeline{/blue} | US-SEC01-024 | ImageProvenanceGate.verify | ST-SEC01-024-BE-03 | AC-SEC-PLT-43 | New (platform control) |
| A08 | {blue}Model checksum checked at fetch and start-up; a changed file is refused{/blue} | US-SEC01-024 | ModelIntegrityService.verify_all | ST-SEC01-024-BE-04 | AC-SEC-PLT-44 | New (platform control) |
| A08 | {blue}Hash-chained, append-only audit log; changes are detected{/blue} | US-SEC01-018 | AuditVerifyService.verify_chain | ST-SEC01-018-BE-05 | AC-SEC-PLT-45 | New (platform control) |
| A08 | {blue}Queue jobs are JSON with a schema; no pickle, no object types{/blue} | US-SEC01-012 | JobNamesService.parse | ST-SEC01-012-BE-01 | AC-SEC-PLT-46 | New (platform control) |
| A09 | Role change is written to the audit log (second code) | US-SEC01-004 | AuditService.record | ST-SEC01-018-BE-03 | AC-SEC-PLT-04 | New (platform control) |
| A09 | Sign-ins, refusals, administrator actions, privilege changes are recorded | US-SEC01-018 | AuditService.record | ST-SEC01-018-BE-03 | AC-SEC-PLT-47 | New (platform control) |
| A09 | Log scan finds no secret, image or template | US-SEC01-017 | LogScanGate.run | ST-SEC01-017-BE-04 | AC-SEC-PLT-48 | New (platform control) |
| A09 | {blue}Alert on repeated failed sign-ins or unusual key use{/blue} | US-SEC01-019 | MetricsService.count_failed_sign_in | ST-SEC01-019-BE-01 | AC-SEC-PLT-49 | New (platform control) |
| A09 | {blue}Alert rules exist with an owner and a threshold{/blue} | US-SEC01-019 | AlertRulesCheck.verify | ST-SEC01-019-BE-05 | AC-SEC-PLT-49 | New (platform control) |
| A09 | {blue}One write-only log store, 3 months kept{/blue} | US-SEC01-019 | LogStoreSettingsCheck.verify | ST-SEC01-019-BE-05 | AC-SEC-PLT-50 | New (platform control) |
| A09 | {blue}Written incident plan walked through once before go-live{/blue} | US-SEC01-019 | IncidentPlanDocument.walk_through | ST-SEC01-019-BE-06 | AC-SEC-PLT-51 | New (platform control) (document, no pseudo-code) |
| A10 | {blue}Outside calls time out; no internal detail in the answer{/blue} | US-SEC01-027 | OutsideCallService.call | ST-SEC01-027-BE-01 | AC-SEC-PLT-52 | New (platform control) |
| A10 | {blue}Growing retry waits with a stop, a breaker, and a cap on calls at once{/blue} | US-SEC01-027 | CircuitBreakerService.allow | ST-SEC01-027-BE-02 | AC-SEC-PLT-53 | New (platform control) |


## 8. Integration and Dependencies

### 8.1 What this epic needs from others

| Need | Owner and status | Used by (story) | How reached | Stand-in until it exists |
|---|---|---|---|---|
| Log store and alert mail (AC-SEC-PLT-49, 50) | EPIC-API-08 Deployment and tenancy; TBD-Future (INTERNAL-TBD-Future) | US-SEC01-019 | `LogSinkPort.write` | `StdoutLogSink` writes JSON lines to standard output; `LogStoreSettingsCheck` and `AlertRulesCheck` test the settings and the rules file, not a live store |
| Infrared camera hook (AC-SEC-PLT-52, 53) | EPIC-API-03 Live-person check; TBD-Future (INTERNAL-TBD-Future: infrared hook) | US-SEC01-027 | `OutsideSystemPort.invoke` wrapped by `OutsideCallService.call` | `OutsideSystemFake` with modes ok, slow, fail |
| E-mail service INT-04 | EXTERNAL-CONFIRMED (provider chosen by the host) | US-SEC01-027, 006 | `OutsideSystemPort` plus `MailHeaderService.build` | `OutsideSystemFake`; a mail trap in the S test |
| Key service (KMS, Option A; disk encryption, Option B) | EXTERNAL-CONFIRMED (HLD section 11) | US-SEC01-020, 016 | `SecretCipherService` reads its key from `SecuritySettings`; evidence file for storage encryption | Key from the local environment in development |
| Jenkins pipeline and secret service | INTERNAL-CONFIRMED | US-SEC01-023, 024 | `Jenkinsfile` and the gate scripts | `make check` runs the same scripts on a laptop |
| Single sign-on INT-03 | INTERNAL-TBD-Future (optional, not Phase 1; Q-IAM-01; baseline control SC-A07-05 is N/A) | none | A port named `IdentityProviderPort` is reserved and not coded | none |
| Size and rate numbers (12 MB, 1280 px, 50 MB, 600 per minute) | EPIC-API-08 and EPIC-API-09 (Q-001, Q-017) | US-SEC01-008, 011 | `SecuritySettings` | TBD-SEC01-B13: Suggested defaults in settings, changed by configuration only |

### 8.2 Items of the stories marked TBD

| TBD reference | Story | Port or stand-in in this LLD |
|---|---|---|
| TBD-SEC01-B13 numbers depend on Q-001 and Q-017 | US-SEC01-011 | Settings with Suggested defaults (section 8.1, last row) |
| TBD-SEC01-B11 unlock of the sole Super Admin | US-SEC01-014 | {blue}`UnlockAccountCommand.run` run by the host (control_panel){/blue} |
| TBD-SEC01-B10 second factor for Platform Support and Viewer | US-SEC01-016 | {blue}`MfaRequirementPolicy.is_required` reads a role list from settings; default lists all four roles{/blue} |
| TBD-SEC01-B12 audit retention | US-SEC01-018 | {blue}Two settings in `LogSettings`: `audit_retention_months` and `log_retention_days`{/blue} |
| TBD-Future log store (EPIC-API-08) | US-SEC01-019 | `LogSinkPort` and `StdoutLogSink` |
| TBD-SEC01-B7 TLS minimum | US-SEC01-020 | {blue}`InfrastructureEvidenceCheck` requires "1.2 or higher"; the edge may set 1.3{/blue} |
| TBD-SEC01-B15 header set | US-SEC01-021 | {blue}Header table of section 6.5{/blue}; common-password list in `config/common_passwords.txt` |
| TBD-Future infrared hook (EPIC-API-03) | US-SEC01-027 | `OutsideSystemPort` and `OutsideSystemFake` |

### 8.3 What other epics need from this one

| Port or class | Epics that use it | What they write |
|---|---|---|
| `ApiKeyDependency`, `TenantDependency`, `RateLimitDependency`, `IdempotencyDependency` | EPIC-API-01 to 05, TEN-03, TEN-05 | Routes with these guards |
| `SessionDependency`, `RoleDependency`, `AdminTenantDependency`, `PermissionCode` members, `RolePermissionPolicy` matrix rows, `RestrictedActionRegister.add` | All console epics (LGN-01, PLT-01 to 04, TEN-01 to 10) | Their permission codes and restricted-action entries (B-16) |
| `StrictRequestModel`, `ListQueryModel`, `PageQuerySchema`, `BasePresenter`, `IdentifierPolicy` | All 24 epics | Their schemas, allowed sort and filter names and presenters |
| `TenantScope`, `TenantScopedQueryService`, `SafeQueryService`, `RlsHelper.enable_for_table` | Every epic with a table | Repositories; a migration that calls `RlsHelper` for each tenant table |
| `UnitOfWorkService`, `MultiStepActionRegister.add`, `IdempotencyService` | PLT-01, TEN-03, API-01, API-07 | Their multi-write actions |
| `TenantStatusPolicy`, `KeyStatusPolicy`, `StatusTransitionPolicy` | PLT-01, PLT-02, TEN-04, TEN-05, API-08 | Services that call `assert_allowed` |
| `SignInService`, `MfaService`, `PasswordService`, `UserService`, `InvitationLinkService`, `SessionCookiePresenter` | LGN-01, PLT-04, TEN-09 | Routes and pages |
| `KeyService`, `KeyVerificationService`, `KeyCacheService` | TEN-05, API-05 | Key routes (POST `/v1/api-keys` is owned by TEN-05) |
| `AuditService`, `AuditWriterPort`, `InMemoryAuditWriter`, `AuditAction` | All 24 epics | Their audit events; EPIC-TEN-07 reads the log |
| `SensitiveFieldPolicy`, `LogMaskingService`, `SecurityLogService`, `MetricsService` | All 24 epics | Their sensitive-field additions |
| `ImageCheckService`, `ModelIntegrityService` | TEN-03, API-01 to 04, API-08 | Calls before decoding; model list in the manifest |
| `OutsideCallService`, `OutsideSystemPort` | LGN-01, PLT-01, PLT-04, TEN-09, API-03, API-06 | An adapter for their outside system |
| `JobQueuePort`, `JobNamesService` | TEN-03, API-01, API-06 | Their job schemas |
| `ErrorPresenter`, `BaseApiException`, C-SEC01-01 | All 24 epics | One exception per rejection code |
| `SafeText`, `SafeLink`, `escapeCsvCell`, `ConfirmWithReason`, `SecretShownOnce`, `ApiClient` | All console epics | Screens |
| Security test set and report | EPIC-API-09 | Acceptance run |

### 8.4 Risks

| Risk | Effect | Suggested answer |
|---|---|---|
| Effort: 170 sub-tasks against the 124 h allowance (gap G-1) | Overrun in sprint 1 | See section 9; raise a change request marked CR-baseline for the excess |
| Redis down during sign-in | Sign-ins refused | Intended: fail closed; the device-API key limit has an in-process fallback |
| A screen epic builds a second guard | Gaps | Route inventory test and structure checker |
| The pipeline needs tools not yet installed (Gitleaks, Trivy) | Gates cannot run | Gate scripts report "tool missing" as a failure, never a pass |
| Console not yet initialised (no `package.json`) | Slice H waits | Back-end slices do not depend on it |



## 9. Build order

By dependency, not by story number. Sprint allocation comes at sprint planning. Each wave ends with its S tests green.

| Wave | What is built | Stories | Needs | Done when |
|---|---|---|---|---|
| 0 | Settings, migration set-up, `pyproject` additions, `SecurityTestKit`, base exception and models, enums, `ClockService`, `SecureTokenService`, policies of `common` | 026, 028 (kit), 020 (settings), 013 | Skeleton | `make check` runs; `ErrorBodyService` forced-error test passes |
| 1 | `database` (unit of work, tenant context, safe query, `RlsHelper`), `cache`, `observability`, `audit` and its tables, `SensitiveFieldPolicy` | 002, 006, 010, 011, 017, 018 | Wave 0 | Audit chain test, rollback test, masking test |
| 2 | `api_keys`, `accounts` (hash, lock, password, links, sessions, MFA), status policies | 009, 013, 014, 015, 016 | Wave 1 | Credential, lock-out, session tests |
| 3 | `access` (authentication services, scope, role policy, guard), app dependencies, middleware, presenters, `create_app` | 001, 003, 004, 005, 021, 026 | Waves 1, 2 | Route inventory, tenant-boundary, role, header tests |
| 4 | Input pieces: image check, request limits, queue contracts, outside-call client | 008, 011, 012, 027 | Wave 3 | Upload, limits, job, outside-call tests |
| 5 | Pipeline gates, `Jenkinsfile`, model integrity and fetch, log scan, alert rules, evidence checks, production profile | 019, 020, 022, 023, 024 | Waves 0 to 4 | Gates run in the pipeline |
| 6 | Front-end shared pieces and their Playwright specs | 007, 010, 013, 015, 016, 021 | Console initialised; wave 3 | Vitest and Playwright pass |
| 7 | Threat notes, incident plan and walk-through, security suite runner and report | 019, 025, 028 | All | Report handed to EPIC-API-09 |

**Effort check (gap G-1).** {blue}The epic allowance is 124 hours for 53 controls. This LLD has 170 sub-tasks. At 1.6 to 2.5 hours for each (code, J test, S test, review), the work is about 272 to 425 hours, so about 148 to 301 hours exceed the allowance. Suggested: raise one change request marked CR-baseline after the sub-tasks are estimated one by one.{/blue}



## 10. Test plan summary

"J" is a back-end unit test (pytest, beside the code); the letter is kept from the skill. Counts of S and C come from the stories' test plans (57 cases: 55 S and 2 C). Counts of J come from this LLD (rows marked with a unit-test file). The 53 criteria of section 7a are the source of the S tests; the two extra S cases are the repeats of AC-SEC-PLT-01 and 03 in US-SEC01-028.

| Type | Tool | Count | Counted from | Result folder |
|---|---|---|---|---|
| J unit (back end) | pytest, beside the code | 91 | this LLD (rows with a unit-test file) | `test-results/unit/` |
| Unit (front end) | Vitest, beside the component | 5 | this LLD (`*.test.ts(x)` files) | `test-results/unit/` |
| P API (extra) | pytest and httpx | 0 beyond S | The security API tests are S | - |
| E end-to-end | Playwright | 3 specs (`script-strings`, `session-storage`, `standard-error`) | this LLD; they carry S cases AC-SEC-PLT-14, 40 and the C case | `test-results/e2e-playwright/` |
| C contract | pytest and Playwright | 2 | stories (TC-SEC01-026 pytest, TC-SEC01-028 Playwright) | `test-results/contract/` |
| S security | pytest marker `security`, static gates, config and process checks | 55 (of them 53 distinct criteria) | stories (55 cases) and section 7a (53 rows of criteria) | `test-results/security/` |
| UX | - | 0 | no screen in this epic | - |
| WF and IT journeys | - | none named in the stories | EPIC-API-09 takes the S report | - |
| O, N, F suites | listed by name when the skills exist | OWASP suite, negative-case suite, performance suite | - | - |

Kinds of the 53 S cases: API 32, Browser 1, Config 7, Process 3, Static 10. A case that is a static gate, a configuration check or a process record is still counted in S; its "test" is the named gate or check class, and the pipeline report lists it.

**Criterion to test** (the case id is `TC-SEC01-<story>-Snn` in the stories; the class below is the one to write).

| Criterion | Kind | Test class or gate |
|---|---|---|
| AC-SEC-PLT-01 | API | TestRouteInventory, TestFailClosed |
| AC-SEC-PLT-02 | API | TestTenantBoundary |
| AC-SEC-PLT-03 | API | TestRoleDirectCalls |
| AC-SEC-PLT-04 | API | TestRoleChange, TestAuditEvents |
| AC-SEC-PLT-05 | Config | TestTransport |
| AC-SEC-PLT-06 | Config | InfrastructureEvidenceCheck |
| AC-SEC-PLT-07 | API | TestCredentialStorage |
| AC-SEC-PLT-08 | Static | SecretsScanGate |
| AC-SEC-PLT-09 | API | TestMasking |
| AC-SEC-PLT-10 | API | TestHeaders |
| AC-SEC-PLT-11 | Static | TestTokenRandomness, StaticRulesGate |
| AC-SEC-PLT-12 | API | TestInputValidation |
| AC-SEC-PLT-13 | API | TestInjection, StaticRulesGate |
| AC-SEC-PLT-14 | Browser | ScriptStringsSpec |
| AC-SEC-PLT-15 | API | TestImageUpload |
| AC-SEC-PLT-16 | API | TestListContracts |
| AC-SEC-PLT-17 | API | TestLineBreaks |
| AC-SEC-PLT-18 | Static | StaticRulesGate |
| AC-SEC-PLT-19 | API | TestStatusTransitions |
| AC-SEC-PLT-20 | API | TestIdempotency |
| AC-SEC-PLT-21 | API | TestLimits |
| AC-SEC-PLT-22 | Process | ThreatNoteDocument (review record) |
| AC-SEC-PLT-23 | API | TestFailClosed |
| AC-SEC-PLT-24 | API | TestRollback |
| AC-SEC-PLT-25 | API | TestHeaders |
| AC-SEC-PLT-26 | API | TestCors |
| AC-SEC-PLT-27 | Config | TestProductionProfile |
| AC-SEC-PLT-28 | API | TestForcedErrors, TestStandardErrorBody |
| AC-SEC-PLT-29 | Static | SecretsScanGate, TestProductionProfile |
| AC-SEC-PLT-30 | Config | ContainerSettingsCheck |
| AC-SEC-PLT-31 | Static | DependencyAuditGate |
| AC-SEC-PLT-32 | Static | LockFileGate |
| AC-SEC-PLT-33 | Static | SbomGate |
| AC-SEC-PLT-34 | Static | LockedInstallGate |
| AC-SEC-PLT-35 | Config | PipelineSettingsGate |
| AC-SEC-PLT-36 | API | TestLockout |
| AC-SEC-PLT-37 | API | TestPasswordPolicy, TestResetLinks |
| AC-SEC-PLT-38 | API | TestSessions |
| AC-SEC-PLT-39 | API | TestSignInMessages |
| AC-SEC-PLT-40 | API | TestCookies, SessionStorageSpec |
| AC-SEC-PLT-41 | API | TestPasswordPolicy |
| AC-SEC-PLT-42 | API | TestMfa |
| AC-SEC-PLT-43 | Process | ImageProvenanceGate |
| AC-SEC-PLT-44 | API | TestModelTamper |
| AC-SEC-PLT-45 | API | TestAuditChain |
| AC-SEC-PLT-46 | Static | TestJobPayloads |
| AC-SEC-PLT-47 | API | TestAuditEvents |
| AC-SEC-PLT-48 | Static | LogScanGate |
| AC-SEC-PLT-49 | Config | AlertRulesCheck |
| AC-SEC-PLT-50 | Config | LogStoreSettingsCheck |
| AC-SEC-PLT-51 | Process | IncidentPlanDocument (walk-through record) |
| AC-SEC-PLT-52 | API | TestOutsideCalls |
| AC-SEC-PLT-53 | API | TestOutsideCalls |


## 11. Open points

Blue is a suggested answer, to confirm.

| # | Point | Suggested answer |
|---|---|---|
| 1 | Opaque session values or signed tokens (Annex D says "access token and refresh token in cookies") | {blue}Opaque random values, hashes in `admin_sessions`; lets sign-out and role change act at once. `JWT_SECRET` leaves `.env.example`{/blue} |
| 2 | Rate limit when Redis is down | {blue}Device API: in-process fallback, sign-in: refuse (fail closed){/blue} |
| 3 | A locked account: same message or a "locked" message | {blue}Same message as for a wrong password (AC-SEC-PLT-39); the administrator unlocks; no hint of lock to an anonymous caller{/blue} |
| 4 | Source of the common-password list (B-15, AC-SEC-PLT-41) | {blue}A bundled list of the 10,000 most common passwords in `config/common_passwords.txt`; no outside breach-check call in Phase 1 (it would be an A10 call){/blue} |
| 5 | Exact header set (B-15) | {blue}Table of section 6.5{/blue} |
| 6 | Role read or cached per request | {blue}Read from the database on every request, no cache{/blue} |
| 7 | Second factor for Platform Support (10002) and Viewer (20002) (B-10) | {blue}Required for all four roles; the list is a setting so ABC can narrow it{/blue} |
| 8 | Who unlocks a locked sole Super Admin (B-11) | {blue}The host runs `UnlockAccountCommand`; the audit entry is written{/blue} |
| 9 | Audit retention against log retention (B-12) | {blue}Audit log 12 months (HLD), log store 3 months (T-D4), two settings{/blue} |
| 10 | TLS 1.2 or higher against 1.3 (B-7, FR-044.2) | {blue}Edge minimum 1.2 with 1.3 preferred; align the FRD wording; app code cannot enforce the version, the evidence check does{/blue} |
| 11 | Allowed transitions of tenant status (AC-SEC-PLT-19) | {blue}active to suspended and back; active or suspended to offboarded; offboarded is final. EPIC-PLT-01 confirms{/blue} |
| 12 | Sign-in and second-factor pages are in 9c of this epic, but the epic has no screen | {blue}EPIC-LGN-01 draws the pages from HF-LGN-01; this epic delivers `AuthService`, `signInSchema`, `ApiClient`, `sessionStore` and the server classes{/blue} |
| 13 | Owner of `admin_users`, `admin_sessions`, `mfa_factors`, `tenants` (minimal) | {blue}This epic creates the security tables and a minimal `tenants`; EPIC-PLT-01, PLT-04, TEN-09 and LGN-01 add columns by their own migrations{/blue} |
| 14 | Plain data classes under `libs/common/models` (the structure document uses `models/` for tables) | {blue}Allow plain data classes there, or move them to `libs/common/ports`; the checker only needs the suffix{/blue} |
| 15 | Same class name in both apps for the thin middleware and dependencies | {blue}Keep (apps never import each other); the two files stay under 25 lines{/blue} |
| 16 | New reason codes `INVALID_REQUEST`, `PAYLOAD_TOO_LARGE`, `CONFLICT`, `INTERNAL_ERROR` | {blue}Add to Annex D.5 in the next HLD version{/blue} |
| 17 | Image over 1280 px: refuse or shrink | {blue}`ImageCheckService` refuses over 12 MB and over the pixel cap; shrinking to 1280 px belongs to the enrolment and recognition epics{/blue} |
| 18 | Cross-site request defence for cookie sign-in | {blue}SameSite=Strict plus the `Origin` check plus the `X-FDAPI-Console` header on unsafe methods{/blue} |
| 19 | Pipeline settings are read from an export file | {blue}`pipeline-settings.json` is exported by the DevOps engineer at each release and checked by `PipelineSettingsGate`{/blue} |
| 20 | Effort for the 53 controls (G-1) | {blue}Change request CR-baseline after sub-task estimates (section 9){/blue} |
| 21 | Proof-of-concept image check not in this repository | {blue}Port it from the proof of concept into `ImageCheckService`; the owner of the proof of concept gives the code{/blue} |
| 22 | Penetration test, certification (G-2, G-4, Q-018) | Not in scope; wording of the Proposal is corrected outside this LLD |
| 23 | Face template stored as a plain vector (G-5) | Keep; ABC security reviews it. Protection here: row-level security, no template in replies or logs (AC-SEC-PLT-09) |
| 24 | Single sign-on (G-6) | Revisit when Q-IAM-01 is answered; `IdentityProviderPort` name reserved |
| 25 | Query pack ids Q-IAM-01, Q-IAM-02, Q-SEC-01 to 03 (B-14) | Keep as HLD-only points or map to Q-nnn; no effect on this design |
| 26 | OWASP API Top 10 checklist named in FR-044.5 (B-8) | {blue}Add the crosswalk to the baseline or reword FR-044.5; this LLD uses the code letters of the baseline{/blue} |
| 27 | `docs/modules/SEC/` is a new folder under `docs` | {blue}Accept (rule G1), it holds the three security documents and the evidence files{/blue} |



## 12. Version history

| Version | Date | Change |
|---|---|---|
| 0.1 | 5 December 2026 | First draft from epic v0.1, stories v0.1, HLD v0.9, secure coding baseline v0.1 and the skeleton under `source-code/` |
| 0.1 (wording) | 6 December 2026 | Pass 2: the two document rows of table 7a (threat notes, incident plan) say "document, no pseudo-code", as their file rows do. No design change |


## Appendix A. Threat notes for the risky flows (AC-SEC-PLT-22)

First text of `docs/modules/SEC/THREAT-NOTES-v0.1.md`. {blue}Suggested - reviewed again when a flow changes.{/blue}

| Flow | Abuse case | Control (class.method) | Criterion |
|---|---|---|---|
| Sign-in | Guessing passwords, credential stuffing | `SignInService.sign_in` rate limit, `AccountLockPolicy.register_failure`, `MfaService.verify` | 36, 39, 42 |
| Sign-in | Finding which accounts exist | One message and a dummy hash check (`SignInService.sign_in`) | 39 |
| Sign-in | Replaying a second-factor code | `MfaService.verify` refuses a used time step | 42 |
| Sign-in | Stealing or fixing a session | `SessionCookieService.attributes`, new value at sign-in, rotating refresh | 38, 40 |
| API key | Key found in a log or a repository | `LogMaskingService.filter`, `SecretsScanGate.run`, `LogScanGate.run` | 08, 09, 48 |
| API key | Guessing a key, timing differences | `KeyVerificationService.verify` constant-time compare | 07 |
| API key | Using a revoked key | `KeyService.revoke` evicts the cache at once | 19 |
| API key | A key used against another tenant | `TenantScopeService.scope_for` takes the tenant from the key | 02 |
| Tenant switch | A platform user acts on the wrong tenant, or a body names a tenant | Tenant from the route only, audit names the tenant (`TenantScopeService.scope_for`) | 02, 47 |
| Deletion | Double submit, a half-done delete, another tenant's id | `IdempotencyService.begin`, `UnitOfWorkService.run`, `TenantScopedQueryService.apply` | 20, 24, 02 |
| Terminal link | A stolen terminal key sends floods or oversized or forged images | `RateLimitService.hit`, `RequestLimitService`, `ImageCheckService.check` | 21, 15 |
| Terminal link | A slow infrared hook holds requests | `OutsideCallService.call`, `CircuitBreakerService.allow` | 52, 53 |


## Appendix B. Incident plan (AC-SEC-PLT-51)

First text of `docs/modules/SEC/INCIDENT-PLAN-v0.1.md`. {blue}Suggested - names and contacts are filled by the project owner before go-live.{/blue}

| Part | Content |
|---|---|
| Owner | {blue}Deepmindz team lead (decides); DevOps engineer (acts); ABC security contact (informed){/blue} |
| Detect | Alerts of `security_alerts.rules.yml`; the nightly `AuditIntegrityTask`; a report from a user |
| Contain | Revoke the key (`KeyService.revoke`); lock the account (`AccountLockPolicy`); end sessions (`SessionService.revoke`); block an origin or address at the edge |
| Recover | Rotate secrets in the secret service; deploy a fixed image built by the pipeline; verify the audit chain (`VerifyAuditChainCommand`) |
| Evidence to keep | Audit log range, security-log lines with request ids, the pipeline report of the release, the image id |
| Contacts | {blue}Operations list address, ABC contact, Deepmindz on-call; to be filled{/blue} |
| Walk-through | Once before go-live; record the date and attendees in `incident-walkthrough-record.md` (`IncidentPlanDocument.walk_through`) |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.
