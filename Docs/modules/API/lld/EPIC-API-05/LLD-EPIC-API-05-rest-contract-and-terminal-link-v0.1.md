# LLD EPIC-API-05 REST contract and terminal link (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Letter J keeps its meaning of back-end unit test (here pytest, beside the code); P is an API test in `tests/api`, E end-to-end, C contract, S security.

## 1. Purpose, scope and status

This is the low-level design of the single, versioned REST contract of the device API: one reply envelope, one list of fixed reason codes, one key header, inline images with compression, the reference page and written guide, the sandbox (test keys), and the link to ABC's terminal and attendance system (result in the reply, optional signed webhook). It is back end only. The behaviour of each business call stays with EPIC-API-01 to -04 and -07; this epic fixes what they have in common.

| Item | Count or value |
|---|---|
| Stories | 15 (13 back end, 2 integration; one of them, US-API05-015, is the test pack) |
| Contracts | 14 (12 owned here; 2 reference only: C-API05-07 owned by EPIC-TEN-05 C-TEN05-05, C-API05-08 owned by EPIC-TEN-07 C-TEN07-04) |
| Screens | 0 (API-only epic) |
| Slices | 13 (A envelope, B key sign-in, C photo inputs, D body and headers, E rate limit and HTTPS, F idempotency and paging, G key routes, H test keys, I OpenAPI and docs, J guide, K terminal result block, L webhook, M terminal link and contract pack) |
| File rows | 71 |
| Classes (distinct) | 58 |
| Reserved sub-tasks | 71 |
| Criteria | 42 (24 functional AC-API-05, 18 security AC-SEC-API-05) |
| Sources and versions | Epic v0.1 and stories v0.1 (5 Dec 2026); HLD v0.9 (5.5, 11, 13); Annex C, D, G; security baseline v0.1; Project Structure v0.2; EPIC-SEC-01 epic and stories v0.1 (its LLD is written in parallel; its classes are cited by the names of its section 9c) |
| Status | Draft for review. Pass 1 (LLD document). Pseudo-code comes after acceptance. |

## 2. Approach in plain words

- **Reuse first.** Key guard, tenant filter, rate limit, body cap, request id, error handler, repeat protection, outside-call client and pipeline gates belong to EPIC-SEC-01. This LLD binds them to the `/v1` routes and adds only what the contract needs.
- **One envelope, one place.** Every reply is made by `ReplyEnvelopePresenter` from an allow-list. A router returns a typed result; it never builds JSON.
- **Codes never change.** `ReasonCode` is the single master list (Annex D.5). `ReasonStatusPolicy` gives each code its HTTP status and its text for the person. A code is added, never renamed.
- **Thin routers, small classes.** Each middleware, dependency and util has one job and stays under the limits (250 lines a class, 30 lines a method).
- **One contract owner.** The 14 contracts have one owner each (section 7). The two routes that overlap with other epics are reference only here.
- **Assume never block.** Anything owned by a later epic is reached through a named port with a stand-in (section 8): key creation and test keys (EPIC-TEN-05), log rows (EPIC-TEN-07), the check pipeline (EPIC-API-02), the terminal and Q-009.
- **Fail closed.** If the key cache and the database both fail, the call is refused (503), never allowed.
- **Attendance stays outside.** FDAPI returns the recognition result only (FR-034.1). {blue}The webhook is optional and is built only if ABC chooses it (Q-009).{/blue}

## 3. Reuse and change register

Skeleton facts (seen with `ls` on 5 Dec 2026): `apps/recognition_api/main.py` has `create_app` that raises `NotImplementedError`. The folders `dependencies`, `middleware`, `presenters`, `schemas` of `recognition_api` hold only `.gitkeep`; there is no `utils/`, `constants/` or `enums/` folder yet. Router stubs exist (`routers/enrollment`, `recognition`, `liveness`, `telemetry`, `keys`, `health`) with an empty `APIRouter`. In `admin_api`, `routers/workspace` has `keys_router.py`, `policy_router.py`, `sites_router.py` as stubs. All libraries hold only an empty `__init__.py` (`libs/webhooks` does not exist). `backend/config/` and `apps/control_panel/commands/` hold `.gitkeep`. `docs/openapi/` exists and is empty. `source-code/scripts/check.sh` runs the two structure checks only. `backend/tests/api`, `e2e`, `security` hold `.gitkeep`.

| Item | Platform or domain | In the skeleton today | Action | Story |
|---|---|---|---|---|
| `ApiKeyDependency`, `TenantDependency`, `RateLimitDependency` and the classes behind them | platform (EPIC-SEC-01) | not built | reuse; bound to every router of `/v1` in `create_app` | 002, 005 |
| `BodySizeMiddleware`, `RequestIdMiddleware` | platform (EPIC-SEC-01; request id extended by EPIC-API-06) | not built | reuse; `BodySizeMiddleware` is extended with the gzip guard | 004 |
| Exception handler and `BaseApiException` | platform (EPIC-SEC-01) | not built | reuse; `ErrorHandlerUtil` plugs the envelope into it | 001 |
| Request validator, image check, `LogMaskingService`, `AuditService`, `OutsideCallService`, repeat-protection helper, pipeline gates | platform (EPIC-SEC-01) | not built | reuse; named in the steps | 001 to 013 |
| `KeyService`, `KeyVerificationService`, key creation route | EPIC-TEN-05 | not built | reuse (contract C-TEN05-05 is theirs); this epic adds the scope guard only | 007 |
| `GET /v1/telemetry/logs` and the `is_test` marker in a log row | EPIC-TEN-07 | stub `routers/telemetry/logs_router.py` | reference only (C-TEN07-04); this epic fixes the rule `SandboxTrafficPolicy.log_marker` | 008 |
| `CheckPipelineService`, verify and identify routers | EPIC-API-02 | stubs only | reuse; they call `ReplyEnvelopePresenter`, `CheckResultPresenter`, `SandboxTrafficPolicy` and `WebhookDispatchService.enqueue` | 012, 013 |
| `apps/recognition_api/main.py` (`create_app`) | domain (module M009) | stub that raises `NotImplementedError` | extend | 001 |
| `apps/recognition_api/routers/keys/keys_router.py` | domain | empty router stub | extend: add the scope dependency only | 007 |
| Reason codes, envelope, safe-header and tier helpers in `libs/common` | base layer | `libs/common/__init__.py` only | new files | 001, 003, 004 |
| `libs/webhooks` (new library) | domain | does not exist | new; {blue}add it to the domain layer of `structure.config.json` (rule B3: every library is in a layer){/blue} | 013 |
| `apps/admin_api/routers/workspace/webhook_router.py` | domain | folder exists with other stubs | new file | 013 |
| `apps/worker/tasks/webhook_delivery_task.py` | domain | `tasks/.gitkeep` only | new | 013 |
| `SecretCipherService` (libs/common) | platform gap | not in EPIC-SEC-01 section 9c | new; {blue}suggested to add to the platform set (section 11 point 20){/blue} | 013 |
| `docs/openapi/openapi.json`, `scripts/check.sh`, `backend/scripts/export_openapi.py` | domain | folder empty; `check.sh` exists; script missing | new and extend | 009 |

**Platform change register.** (1) `ApiKeyAuthenticationService.authenticate` returns a key context with `is_test` (one field, section 11 point 7). (2) `JobNamesService` gains the job name `webhook_delivery` with a plain-data schema. (3) {blue}`SecretCipherService` is new and should join the platform security LLD.{/blue}

## 4. Architecture

### 4.1 Request path and middleware order

```mermaid
flowchart TD
  C[Terminal or client application] --> RI[RequestIdMiddleware EPIC-API-06]
  RI --> HS[HttpsOnlyMiddleware]
  HS --> CL[CallLogMiddleware]
  CL --> RC[ReplyCompressionMiddleware]
  RC --> RH[RateLimitHeaderMiddleware]
  RH --> BS[BodySizeMiddleware with GzipBodyUtil]
  BS --> D1[ApiKeyDependency]
  D1 --> D2[TenantDependency]
  D2 --> D3[RateLimitDependency]
  D3 --> D4[IdempotencyDependency on enrol and bulk]
  D4 --> RT[Router of the owner epic]
  RT --> SV[Service call]
  SV --> PR[ReplyEnvelopePresenter]
  RT -.->|any exception| EH[ErrorHandlerUtil]
  EH --> PR
  PR --> C
```

Order rule: the request-id middleware is outermost so that 401, 413, 429 and 503 replies also carry the id; the call-log middleware wraps everything below it so that refused calls are logged; the body cap runs before any parsing so that an oversize body is never read into work memory.

### 4.2 Back-end structure

```mermaid
flowchart LR
  subgraph app[apps/recognition_api]
    MW[middleware] --> DP[dependencies]
    DP --> RO[routers of API-01 to API-04, API-07]
    RO --> PRS[presenters]
    SCH[schemas] --> RO
    UT[utils]
  end
  subgraph common[libs/common]
    RC[ReasonCode, ReasonStatusPolicy]
    SH[SafeHeaderService]
    SC[SecretCipherService]
  end
  subgraph wh[libs/webhooks]
    WS[services] --> WP[policies]
    WS --> WR[repositories]
    WS --> WPO[ports]
  end
  app --> common
  app --> wh
  WK[apps/worker WebhookDeliveryTask] --> wh
  AD[apps/admin_api WebhookRouter] --> wh
  wh --> common
```

### 4.3 Status diagram: webhook delivery

A delivery is a row of `webhook_deliveries`. The retry plan is {blue}suggested: 1 min, 5 min, 15 min, 1 h, 3 h, then every 6 h until 24 h after the first try{/blue}; after 24 h the row is `failed` and the operator may replay it (HLD 13.4).

```mermaid
stateDiagram-v2
  [*] --> queued: matched check ends
  queued --> sending: worker takes the job
  sending --> sent: tenant address answers 2xx
  sending --> retrying: timeout, 5xx or breaker open
  retrying --> sending: wait over (back-off)
  retrying --> failed: 24 hours passed
  failed --> queued: operator replay
  sent --> [*]
```

The other objects have no lifecycle of their own: the key context is read per call; the idempotency marker expires by time.

### 4.4 Front-end folders

None. There is no screen and no front-end file. Test-key creation and the key list are screens of EPIC-TEN-05. {blue}A console page for the webhook address and the delivery log is not in the stories; it would be a new story (section 11 point 19).{/blue}

## 5. Data

The schema is not repeated; see HLD Appendix A and Annex C (`api_keys`, `verification_logs`, `tenants`). R means read, W means write.

| Story | Table or store | R/W | Note |
|---|---|---|---|
| 001, 003, 004, 005, 007, 009, 010, 012 | none | - | reply shape, input rules, headers, docs |
| 002 | `api_keys` (cached in Redis) | R | hash lookup on every call; cache cleared at revoke; fails closed |
| 002 | log stream (structured log; security events through `AuditService`) | W | one entry per call: request id, tenant, key id, route, outcome, time. No secret. |
| 006 | idempotency marker (Redis, platform store) | R/W | key = tenant, route, `Idempotency-Key`; stores the first result; {blue}kept 24 hours{/blue} |
| 008 | `tenants`, `verification_logs` | R | {blue}a sandbox flag on the tenant and an `is_test` column on the log row are needed (section 11 point 7); both are migrations owned by EPIC-PLT-01 and EPIC-TEN-07{/blue} |
| 013 | `webhook_settings` | R/W | new table: `tenant_id` (key), `url`, `secret_enc`, `enabled`, `updated_by`, `updated_at` |
| 013 | `webhook_deliveries` | R/W | new table: `id`, `tenant_id`, `request_id`, `event`, `status`, `attempts`, `next_attempt_at`, `last_http_status`, `last_error_code`, `created_at`, `finished_at`; index `(tenant_id, created_at desc)`; {blue}kept 3 months, like the check log (open: Requires Customer Input){/blue} |
| 014, 015, 011 | none | - | tests and a document |

Both new tables carry `tenant_id`, are filtered in the repository from the credential and are covered by row-level security (Annex C.3). They are created by one Alembic migration (`<revision>_webhooks.py`, slice L); no model code imports the database tools outside `models/` and `repositories/<entity>/database.py` (rule B5).

## 6. Slices

### 6.0 Shared foundation

No front-end foundation. The back-end foundation is slice A (reason codes, envelope, error handler, `create_app`) and `ApiContractSettings` (slice D). Everything else in the epic uses them. All other slices are vertical: one concern from middleware to test.

### 6.1 Slice A - Reply envelope, status codes and the fixed code list (US-API05-001, C-API05-01)

One reply shape and one failure body for every call. The list of codes is the master list of Annex D.5.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/libs/common/enums/reason_code_enum.py` | `ReasonCode` | US-API05-001 | C-API05-01 | ST-API05-001-BE-01 | new (master list of Annex D.5) |
| `backend/libs/common/policies/reason_status_policy.py` | `ReasonStatusPolicy`: `status_for`, `person_text_for`, `is_known` | US-API05-001 | C-API05-01 | ST-API05-001-BE-02 | new |
| `backend/libs/common/errors/invalid_image_exception.py` | `InvalidImageException` | US-API05-001 | C-API05-01 | ST-API05-001-BE-03 | new |
| `backend/libs/common/errors/payload_too_large_exception.py` | `PayloadTooLargeException` | US-API05-001 | C-API05-01 | ST-API05-001-BE-04 | new |
| `backend/apps/recognition_api/schemas/common/reply_envelope_schema.py` | `ReplyEnvelopeSchema`; `ErrorBodySchema` | US-API05-001 | C-API05-01 | ST-API05-001-BE-05 | new |
| `backend/apps/recognition_api/presenters/reply_envelope_presenter.py` | `ReplyEnvelopePresenter`: `ok`, `rejected`, `error`, `_allow_fields` | US-API05-001 | C-API05-01 | ST-API05-001-BE-06 | new |
| `backend/apps/recognition_api/utils/error_handler_util.py` | `ErrorHandlerUtil`: `handle_app_exception`, `handle_unknown` | US-API05-001 | C-API05-01 | ST-API05-001-BE-07 | new (plugs into the platform exception handler) |
| `backend/apps/recognition_api/main.py` | `create_app` | US-API05-001 | C-API05-01 | ST-API05-001-BE-08 | extend (skeleton raises NotImplementedError) |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `ReplyEnvelopePresenter.ok` | 1. Take the typed result of the router and the request id.<br>2. `_allow_fields`: copy only fields on the allow-list of the call's response schema (no secret, image, template, token). Control (A02, AC-SEC-API-05-11).<br>3. Return `request_id`, `outcome`, `data`, `error` = null. | `ReplyEnvelopeSchema`, `LogMaskingService.filter` |
| `ReplyEnvelopePresenter.error` | 1. Take the code, message, hint and optional `data` (signals).<br>2. Check the code with `ReasonStatusPolicy.is_known`; an unknown code becomes `SERVICE_UNAVAILABLE` and is logged.<br>3. Return `outcome` rejected or error, `data`, and `error` = code, message, hint. Control (A05, AC-SEC-API-05-09): never stack, query, path or library names. | `ReasonStatusPolicy.is_known`, `ReasonStatusPolicy.person_text_for` |
| `ErrorHandlerUtil.handle_app_exception` | 1. Read `code` and `data` from the `BaseApiException`.<br>2. Get the HTTP status from `ReasonStatusPolicy.status_for` (422 for a refused check, 200 is never used for an exception).<br>3. Build the body with `ReplyEnvelopePresenter.error`. | `ReasonStatusPolicy.status_for`, `ReplyEnvelopePresenter.error` |
| `ErrorHandlerUtil.handle_unknown` | 1. Log the exception with the request id (masked).<br>2. Control (A05): return the standard 503 or 500 body with no internal text; an unknown route returns the standard `NOT_FOUND` body. | `ReplyEnvelopePresenter.error`, `LogMaskingService.filter` |
| `ReasonStatusPolicy.status_for` | 1. Look up the code: 400 `INVALID_IMAGE`; 401 `UNAUTHORIZED`; 403 `FORBIDDEN`; 404 `NOT_FOUND`; 413; 422 for every quality, gate and spoof code; 429 `RATE_LIMITED`; 503 `SERVICE_UNAVAILABLE`; {blue}`TENANT_SUSPENDED` and `ALLOWANCE_EXCEEDED` as 403 (suggested; Annex D.2 does not say, section 11 point 2){/blue}. | `ReasonCode` |

```mermaid
sequenceDiagram
  participant R as Router (owner epic)
  participant S as Service
  participant P as ReplyEnvelopePresenter
  participant H as ErrorHandlerUtil
  R->>S: one call
  alt completed check (matched or not)
    S-->>R: typed result
    R->>P: ok(result, request_id)
    P-->>R: 200 envelope
  else refused or failed
    S-->>H: BaseApiException(code)
    H->>P: error(code, hint, data)
    P-->>H: envelope
    H-->>R: 400, 401, 403, 404, 413, 422, 429 or 503
  end
```

### 6.2 Slice B - Key sign-in: tenant and scope from the key (US-API05-002, C-API05-02)

The guards are platform classes. This slice binds them to every `/v1` router, makes the refusals visible in the log, and proves the behaviour.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/apps/recognition_api/dependencies/api_key_dependency.py` | `ApiKeyDependency`: `__call__` | US-API05-002 | C-API05-02 | ST-API05-002-BE-01 | reuse (built in EPIC-SEC-01; bound here to every /v1 router) |
| `backend/apps/recognition_api/dependencies/tenant_dependency.py` | `TenantDependency`: `__call__` | US-API05-002 | C-API05-02 | ST-API05-002-BE-02 | reuse (built in EPIC-SEC-01) |
| `backend/apps/recognition_api/middleware/call_log_middleware.py` | `CallLogMiddleware`: `dispatch`, `_entry` | US-API05-002 | C-API05-02 | ST-API05-002-BE-03 | new |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `ApiKeyDependency.__call__` | 1. Read `X-API-Key` (`<key_id>.<secret>`); never from the path or query.<br>2. Control (A07, A01, AC-SEC-API-05-01): `ApiKeyAuthenticationService.authenticate` looks the key up in the cache, then the database; no key, wrong key or revoked key gives 401 `UNAUTHORIZED` and no further work.<br>3. Control (A07, AC-SEC-API-05-04): `KeyService.hash_secret` and `KeyVerificationService.verify` compare the secret hash in constant time; revoke clears the cache entry with `KeyCacheService.invalidate`, so a revoked key is refused at once and in any case within 60 seconds.<br>4. Control (A04, AC-SEC-API-05-13): if both the cache and the database fail, raise 503 `SERVICE_UNAVAILABLE`; never allow by default.<br>5. Put tenant, scope and `is_test` in the request context. | `ApiKeyAuthenticationService.authenticate`, `KeyVerificationService.verify`, `KeyCacheService.invalidate` |
| `TenantDependency.__call__` | 1. Control (A01, AC-SEC-API-05-02): take the tenant from the key context only; `TenantScopeService.scope_for` is the only source for repositories.<br>2. A tenant, employee id or key id named in a body, path or query is never used as the tenant; a record of another tenant gives `NOT_FOUND`. | `TenantScopeService.scope_for` |
| `CallLogMiddleware.dispatch` | 1. Call the next layer and measure the outcome.<br>2. `_entry`: build the entry: request id, tenant (if known), key id (not the secret), route template, status, outcome, time. Control (A09, AC-SEC-API-05-12).<br>3. Failed key checks are written as security events through `AuditService.record`.<br>4. `LogMaskingService.filter` is applied; nothing from the body is logged. | `LogMaskingService.filter`, `AuditService.record` |

```mermaid
sequenceDiagram
  participant T as Terminal
  participant D as ApiKeyDependency
  participant K as ApiKeyAuthenticationService
  participant C as Key cache and database
  participant L as CallLogMiddleware
  T->>D: call with X-API-Key
  D->>K: authenticate(key)
  K->>C: lookup (cache, then database)
  alt unknown, wrong or revoked
    K-->>D: refused
    D-->>T: 401 envelope (no work done)
  else cache and database both fail
    K-->>D: error
    D-->>T: 503 envelope (fail closed)
  else good
    K-->>D: tenant, scope, is_test
  end
  D-->>L: outcome for the log entry
```

### 6.3 Slice C - Photo inputs: frames, single image, infrared image and the tier (US-API05-003, C-API05-03)

One schema for the photo fields shared by verify, identify, liveness and enrol. The behaviour of each call stays with its own epic.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/libs/common/enums/liveness_tier_enum.py` | `LivenessTier` | US-API05-003 | C-API05-03 | ST-API05-003-BE-01 | new |
| `backend/apps/recognition_api/schemas/faces/photo_inputs_schema.py` | `PhotoInputsSchema`: `check_counts`, `reject_links`, `select_tier` | US-API05-003 | C-API05-03 | ST-API05-003-BE-02 | new |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `PhotoInputsSchema.check_counts` | 1. Count `frames`: 2 to 5 images; 1 or 6 or more is refused with 400 naming the field. Control (A03, AC-SEC-API-05-07, AC-API-05-21).<br>2. Each image must be base64 text; the type (JPEG, PNG, WebP) is read from the content by the platform image check, not from a name. | image check (EPIC-SEC-01) |
| `PhotoInputsSchema.reject_links` | 1. Control (A10, AC-SEC-API-05-08): a value that starts with a scheme (`http`, `https`, `ftp`, `file`, `data:` with a host) or is not base64 is refused with `INVALID_IMAGE`. The class imports no HTTP client; a static test proves it. No connection is ever opened for an image. | - |
| `PhotoInputsSchema.select_tier` | 1. `frames` present: tier 2 (burst). `image` only: tier 1 (single, weaker). `ir_image` present as well: tier 3 is added. All three present: the strongest tier the input allows runs (edge case 9d).<br>2. Return the tier as `LivenessTier`; the owner epic adds it to the reply (AC-API-05-03 to -05). | `LivenessTier` |

### 6.4 Slice D - Body size, gzip and safe header values (US-API05-004, C-API05-04)

The body is limited while it is read, also after decompression. Two caller-supplied headers are cleaned by one helper that EPIC-API-06 also uses.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/config/api_contract.py` | `ApiContractSettings` | US-API05-004 | C-API05-04 | ST-API05-004-BE-01 | new (folder holds .gitkeep only) |
| `backend/apps/recognition_api/middleware/body_size_middleware.py` | `BodySizeMiddleware`: `dispatch` | US-API05-004 | C-API05-04 | ST-API05-004-BE-02 | extend (built in EPIC-SEC-01; adds the decompressed-size guard) |
| `backend/apps/recognition_api/utils/gzip_body_util.py` | `GzipBodyUtil`: `read_limited` | US-API05-004 | C-API05-04 | ST-API05-004-BE-03 | new |
| `backend/libs/common/services/safe_header_service.py` | `SafeHeaderService`: `clean_request_id`, `clean_idempotency_key` | US-API05-004 | C-API05-04 | ST-API05-004-BE-04 | new |
| `backend/apps/recognition_api/middleware/reply_compression_middleware.py` | `ReplyCompressionMiddleware`: `dispatch` | US-API05-004 | C-API05-04 | ST-API05-004-BE-05 | new (blue: Appendix B 8) |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `BodySizeMiddleware.dispatch` | 1. Refuse at once when `Content-Length` is above the cap of the route (50 MB general; a smaller cap for inspect-frame, set in `ApiContractSettings`): 413 `PayloadTooLargeException`.<br>2. If `Content-Encoding` is gzip, hand the stream to `GzipBodyUtil.read_limited`.<br>3. Control (A03, AC-SEC-API-05-06): an image above the longest-side cap is refused with `INVALID_IMAGE` by the image check; the body is never read whole into work memory first. | `GzipBodyUtil.read_limited`, `PayloadTooLargeException` |
| `GzipBodyUtil.read_limited` | 1. Read the compressed stream in blocks.<br>2. Control (A04, AC-SEC-API-05-06): count the decompressed bytes as they appear; stop and raise 413 as soon as the total passes 50 MB, so a small compressed bomb is stopped early.<br>3. Return the decompressed stream to the parser. | - |
| `SafeHeaderService.clean_request_id` | 1. Accept a value of up to 64 characters from `A-Z a-z 0-9 - _ .` only ({blue}suggested rule, Appendix B 9 of EPIC-API-06{/blue}).<br>2. Control (A03, AC-SEC-API-05-18): anything else (line break, too long, other characters) is replaced by a generated id; no extra header or log line can appear. | - |
| `SafeHeaderService.clean_idempotency_key` | 1. Same rule, up to 64 characters.<br>2. An unsafe `Idempotency-Key` is refused with 400 naming the header (a replaced key would make a repeat look new). | - |
| `ReplyCompressionMiddleware.dispatch` | 1. {blue}If the caller sends `Accept-Encoding: gzip`, compress a reply above a small size (suggested 1 KB). Request bodies are accepted gzip-compressed in any case (AC-API-05-10; Appendix B 8).{/blue}<br>2. Never compress a reply that carries a key secret in a way that changes its headers (the no-store header is kept). | - |

### 6.5 Slice E - Rate limit headers and HTTPS only (US-API05-005, C-API05-05)

The limit itself is the platform's. This slice shows the limit on every reply and refuses plain HTTP.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/apps/recognition_api/dependencies/rate_limit_dependency.py` | `RateLimitDependency`: `__call__` | US-API05-005 | C-API05-05 | ST-API05-005-BE-01 | reuse (built in EPIC-SEC-01) |
| `backend/apps/recognition_api/middleware/rate_limit_header_middleware.py` | `RateLimitHeaderMiddleware`: `dispatch` | US-API05-005 | C-API05-05 | ST-API05-005-BE-02 | new |
| `backend/apps/recognition_api/middleware/https_only_middleware.py` | `HttpsOnlyMiddleware`: `dispatch`, `_is_secure` | US-API05-005 | C-API05-05 | ST-API05-005-BE-03 | new |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `RateLimitDependency.__call__` | 1. Control (A04, AC-SEC-API-05-05): `RateLimitService.hit(key)` counts the call in the per-minute window (default 600; set per key by `rate_limit_rpm`).<br>2. Over the limit: 429 `RATE_LIMITED` with `Retry-After`; the call is not processed.<br>3. Store limit and remaining in the request state for the header middleware. | `RateLimitService.hit` |
| `RateLimitHeaderMiddleware.dispatch` | 1. After the call, copy `X-RateLimit-Limit` and `X-RateLimit-Remaining` from the request state to every reply, including 401 and 429 where they are known. | - |
| `HttpsOnlyMiddleware.dispatch` | 1. `_is_secure`: the request is secure when the scheme is https or when `X-Forwarded-Proto` is https from a trusted proxy address listed in `ApiContractSettings` (TLS ends at the proxy).<br>2. Control (A02, AC-SEC-API-05-10): a plain request in the production profile is refused {blue}(suggested: 403 `FORBIDDEN`, no redirect, so a secret is never sent twice; a 308 redirect in other profiles){/blue}.<br>3. Add `Cache-Control: no-store` to every reply on the paths of `no_store_prefixes` (default `/v1/api-keys`), where a key secret may be shown once. | `ApiContractSettings` |

### 6.6 Slice F - Idempotency-Key and paging (US-API05-006, C-API05-06)

Repeat protection and paging as shared helpers for the owner epics. The enrol behaviour is in EPIC-API-01.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/apps/recognition_api/dependencies/idempotency_dependency.py` | `IdempotencyDependency`: `__call__`, `store_result` | US-API05-006 | C-API05-06 | ST-API05-006-BE-01 | new (wraps the platform repeat-protection helper) |
| `backend/apps/recognition_api/utils/paging_util.py` | `PagingUtil`: `clamp_limit`, `encode_cursor`, `decode_cursor` | US-API05-006 | C-API05-06 | ST-API05-006-BE-02 | new |
| `backend/apps/recognition_api/schemas/common/page_schema.py` | `PageQuerySchema`; `PageSchema` | US-API05-006 | C-API05-06 | ST-API05-006-BE-03 | new |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `IdempotencyDependency.__call__` | 1. Read `Idempotency-Key` through `SafeHeaderService.clean_idempotency_key`.<br>2. Call the platform repeat-protection helper `begin(tenant, route, key)`: a first call returns a token and the route runs; a repeat returns the stored result of the first call and creates nothing new (AC-API-05-12).<br>3. A repeat that arrives while the first is still running waits for it (no second effect). | `SafeHeaderService.clean_idempotency_key`, repeat-protection helper (EPIC-SEC-01) |
| `IdempotencyDependency.store_result` | 1. After a good first call store status and body in the marker {blue}(24 hours){/blue}. The body is the envelope, which holds no template or image. | - |
| `PagingUtil.clamp_limit` | 1. Default 50; a `limit` above 200 is cut to 200 ({blue}or refused; Annex D.1 allows either; suggested: cut{/blue}); below 1 is refused. | - |
| `PagingUtil.encode_cursor` | 1. Build an opaque cursor from the last key of the page, signed with the tenant id so a cursor of another tenant is refused (A01). `decode_cursor` checks the signature and gives 400 on a bad cursor. | - |

### 6.7 Slice G - Key routes need an admin-scope key (US-API05-007, C-API05-07, reference only)

Key creation and revoke are owned by EPIC-TEN-05 (C-TEN05-05). This slice adds only the scope guard and its test. Stand-in until EPIC-TEN-05 is delivered: a test route in the contract tests.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/apps/recognition_api/dependencies/key_scope_dependency.py` | `KeyScopeDependency`: `require_admin` | US-API05-007 | C-API05-07 (owned by EPIC-TEN-05 C-TEN05-05) | ST-API05-007-BE-01 | new |
| `backend/apps/recognition_api/routers/keys/keys_router.py` | `KeysRouter` | US-API05-007 | C-API05-07 (owned by EPIC-TEN-05 C-TEN05-05) | ST-API05-007-BE-02 | extend (stub exists; handlers are built in EPIC-TEN-05) |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `KeyScopeDependency.require_admin` | 1. Read the scope from the key context.<br>2. Control (A01, AC-SEC-API-05-03): a `device` scope gets 403 `FORBIDDEN`, and a security-log entry through `AuditService.record`; only `admin` passes.<br>3. The key services of EPIC-TEN-05 are called only after this check. | `AuditService.record` |

### 6.8 Slice H - Test keys: sample data only, not counted, marked as test (US-API05-008, C-API05-08, reference only)

This is built on the choice suggested in section 11 point 7: {blue}the sandbox is a separate tenant created by Platform Super Admin; test keys (`sk_test_`) belong to it. Isolation then comes from the tenant filter itself.{/blue}

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/libs/access/services/api_key_authentication_service.py` | `ApiKeyAuthenticationService`: `authenticate` | US-API05-008 | C-API05-08 (owned by EPIC-TEN-07 C-TEN07-04) | ST-API05-008-BE-01 | extend (built in EPIC-SEC-01; adds `is_test` to the key context) |
| `backend/libs/access/policies/sandbox_traffic_policy.py` | `SandboxTrafficPolicy`: `is_test`, `counts_in_usage`, `log_marker` | US-API05-008 | C-API05-08 (owned by EPIC-TEN-07 C-TEN07-04) | ST-API05-008-BE-02 | new |
| `backend/apps/control_panel/commands/seed_demo_command.py` | `SeedDemoCommand`: `seed_sandbox` | US-API05-008 | C-API05-08 (owned by EPIC-TEN-07 C-TEN07-04) | ST-API05-008-BE-03 | new (named in the structure; the folder holds .gitkeep only) |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `ApiKeyAuthenticationService.authenticate` | 1. As in slice B, plus: set `is_test` in the key context from the tenant's sandbox flag (not from the key text). | - |
| `SandboxTrafficPolicy.is_test` | 1. Return the `is_test` flag of the key context. | - |
| `SandboxTrafficPolicy.counts_in_usage` | 1. Return false for a test key. The pipeline of EPIC-API-02 skips the usage increment (AC-API-05-18). | `SandboxTrafficPolicy.is_test` |
| `SandboxTrafficPolicy.log_marker` | 1. Return the marker `is_test = true` that `CheckLogService.write` stores; the log read of EPIC-TEN-07 shows it. Control (A01, AC-SEC-API-05-14): live and sample data never mix because the sandbox tenant has its own rows; a test key that names a live employee gets `NOT_FOUND`, and the reverse. | `TenantScopeService.scope_for` |
| `SeedDemoCommand.seed_sandbox` | 1. Create the sandbox tenant (if absent), synthetic employees and one `sk_test_` key; print the secret once. Idempotent; refuses to run with the production profile. | - |

### 6.9 Slice I - Versioned paths, OpenAPI file and the /docs page (US-API05-009, US-API05-010, C-API05-09, C-API05-10)

The reference is generated from code and checked in the build. The interactive page uses libraries from the lock file and is off or protected in production.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/scripts/export_openapi.py` | `OpenApiExporter`: `export`, `compare` | US-API05-009 | C-API05-09 | ST-API05-009-BE-01 | new |
| `docs/openapi/openapi.json` | generated file, committed | US-API05-009 | C-API05-09 | ST-API05-009-BE-02 | new (generated; folder exists and is empty) |
| `scripts/check.sh` | shell gate: adds export, compare and the dependency audit steps | US-API05-009 | C-API05-09 | ST-API05-009-BE-03 | extend (exists: two structure checks only) |
| `backend/apps/recognition_api/utils/docs_page_util.py` | `DocsPageUtil`: `mount_docs`, `_enabled` | US-API05-010 | C-API05-10 | ST-API05-010-BE-01 | new |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `OpenApiExporter.export` | 1. Build the app with `create_app` (test profile) and dump `app.openapi()` as sorted JSON.<br>2. Write to `docs/openapi/openapi.json`. | `create_app` |
| `OpenApiExporter.compare` | 1. Export to a temporary file and compare with the committed file.<br>2. Any difference fails `make check` with the changed paths listed (AC-API-05-15). Also checks that every path of FR-031.1 and Annex D.3 is present under `/v1` (AC-API-05-01). | `OpenApiExporter.export` |
| `scripts/check.sh (new steps)` | 1. Run the export compare.<br>2. Control (A06, AC-SEC-API-05-17): run the dependency audit of the platform gate; critical and high findings with a fix stop the build; install from the lock file only. | `PipelineGates.dependency_audit` (EPIC-SEC-01) |
| `DocsPageUtil.mount_docs` | 1. `_enabled`: read `docs_mode` from `ApiContractSettings`: `on` (sandbox, staging), `key` (needs a key) or `off`.<br>2. Control (A05, AC-SEC-API-05-16): {blue}in production the page and `/openapi.json` are off or behind a key (decision of Appendix B 5); no debug route exists.{/blue}<br>3. Serve the page assets from the locked package, not from a CDN. | `ApiContractSettings` |

Versioning (AC-API-05-11, {blue}blue{/blue}): the device API lives under `/v1` and the console API under `/admin/v1`. A breaking change is a new router prefix (`/v2`) mounted next to `/v1` in `create_app`; the old one keeps running for the notice period {blue}(suggested 6 months, stated in the guide){/blue}.

### 6.10 Slice J - Integration guide (US-API05-011)

A written document, {blue}suggested to be written by Deepmindz in English, with ABC supplying message wording{/blue}. It uses test values only; no secret appears in an example.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `docs/guides/FDAPI-Integration-Guide-v0.1.md` | document, no class | US-API05-011 | C-API05-10 | ST-API05-011-IN-01 | new (blue; location to be fixed, Appendix B 13) |

Content plan: get a key (Tenant Admin), enrol one employee, run a check; request and reply examples taken from the OpenAPI file; the code table of Annex D.5; capture guidelines (distance, lighting, number of photos; values from HLD 12.3); versioning and the notice period; the sandbox. Review with ABC.

### 6.11 Slice K - Result block for the terminal (US-API05-012, C-API05-11)

The reply carries the recognition result and nothing about attendance. Verify and identify routers (EPIC-API-02) call the presenter.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/apps/recognition_api/schemas/faces/check_result_schema.py` | `CheckResultSchema` | US-API05-012 | C-API05-11 | ST-API05-012-BE-01 | new |
| `backend/apps/recognition_api/presenters/check_result_presenter.py` | `CheckResultPresenter`: `present`, `_reason_on_no_match` | US-API05-012 | C-API05-11 | ST-API05-012-BE-02 | new |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `CheckResultPresenter.present` | 1. Take the check result of the pipeline (outcome, employee id, similarity, tier, stage timings, gate figures).<br>2. Copy only the allowed fields; no attendance, shift or late-mark field exists in the schema (AC-API-05-19).<br>3. `_reason_on_no_match`: for a completed non-match return HTTP 200 with `matched` false and the reason, so the terminal can show it (AC-API-05-24); FDAPI records no employee.<br>4. Return the result in the same reply, so no polling is needed (AC-API-05-20). | `CheckResultSchema`, `ReplyEnvelopePresenter.ok` |

### 6.12 Slice L - Optional signed webhook after a matched check (US-API05-013, C-API05-12 to -14)

{blue}Built only if ABC chooses the webhook way (Q-009). The slice is complete so that it can start the day the answer is yes; until then no row of `webhook_settings` exists and the pipeline hook does nothing.{/blue}

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/structure.config.json` | configuration, no class | US-API05-013 | C-API05-12 | ST-API05-013-BE-01 | extend (add `webhooks` to the domain layer) |
| `backend/libs/webhooks/__init__.py` | public door (rule B17) | US-API05-013 | C-API05-12 | ST-API05-013-BE-02 | new (blue: new library) |
| `backend/libs/webhooks/models/webhook_setting_model.py` | `WebhookSettingModel` | US-API05-013 | C-API05-13 | ST-API05-013-BE-03 | new |
| `backend/libs/webhooks/models/webhook_delivery_model.py` | `WebhookDeliveryModel` | US-API05-013 | C-API05-14 | ST-API05-013-BE-04 | new |
| `backend/libs/webhooks/repositories/webhook_setting/contract.py` | `WebhookSettingRepository`: `get`, `save` | US-API05-013 | C-API05-13 | ST-API05-013-BE-05 | new |
| `backend/libs/webhooks/repositories/webhook_setting/database.py` | `DatabaseWebhookSettingRepository`: `get`, `save` | US-API05-013 | C-API05-13 | ST-API05-013-BE-06 | new |
| `backend/libs/webhooks/repositories/webhook_setting/__init__.py` | exports the contract and the database version | US-API05-013 | C-API05-13 | ST-API05-013-BE-07 | new |
| `backend/libs/webhooks/repositories/webhook_delivery/contract.py` | `WebhookDeliveryRepository`: `add`, `mark`, `list_for_tenant` | US-API05-013 | C-API05-14 | ST-API05-013-BE-08 | new |
| `backend/libs/webhooks/repositories/webhook_delivery/database.py` | `DatabaseWebhookDeliveryRepository`: `add`, `mark`, `list_for_tenant` | US-API05-013 | C-API05-14 | ST-API05-013-BE-09 | new |
| `backend/libs/webhooks/repositories/webhook_delivery/__init__.py` | exports the contract and the database version | US-API05-013 | C-API05-14 | ST-API05-013-BE-10 | new |
| `backend/libs/webhooks/policies/webhook_address_policy.py` | `WebhookAddressPolicy`: `check`, `_is_public_address` | US-API05-013 | C-API05-13 | ST-API05-013-BE-11 | new |
| `backend/libs/webhooks/policies/webhook_retry_policy.py` | `WebhookRetryPolicy`: `next_delay`, `is_expired` | US-API05-013 | C-API05-12 | ST-API05-013-BE-12 | new |
| `backend/libs/webhooks/services/webhook_signing_service.py` | `WebhookSigningService`: `sign` | US-API05-013 | C-API05-12 | ST-API05-013-BE-13 | new |
| `backend/libs/common/services/secret_cipher_service.py` | `SecretCipherService`: `encrypt`, `decrypt` | US-API05-013 | C-API05-13 | ST-API05-013-BE-14 | new (blue: added to the platform set) |
| `backend/libs/webhooks/services/webhook_setting_service.py` | `WebhookSettingService`: `save`, `get` | US-API05-013 | C-API05-13 | ST-API05-013-BE-15 | new |
| `backend/libs/webhooks/services/webhook_dispatch_service.py` | `WebhookDispatchService`: `enqueue`, `deliver`, `_record` | US-API05-013 | C-API05-12 | ST-API05-013-BE-16 | new |
| `backend/libs/webhooks/ports/webhook_sender_port.py` | `WebhookSenderPort`: `post` | US-API05-013 | C-API05-12 | ST-API05-013-BE-17 | new |
| `backend/libs/webhooks/services/outside_call_sender_service.py` | `OutsideCallSenderService`: `post` | US-API05-013 | C-API05-12 | ST-API05-013-BE-18 | new (adapter over the platform outside-call client) |
| `backend/libs/webhooks/errors/webhook_address_rejected_exception.py` | `WebhookAddressRejectedException` | US-API05-013 | C-API05-13 | ST-API05-013-BE-19 | new |
| `backend/apps/worker/tasks/webhook_delivery_task.py` | `WebhookDeliveryTask`: `run` | US-API05-013 | C-API05-12 | ST-API05-013-BE-20 | new |
| `backend/libs/queues/services/job_names_service.py` | `JobNamesService` | US-API05-013 | C-API05-12 | ST-API05-013-BE-21 | extend (built in EPIC-SEC-01; adds the job name `webhook_delivery` and its plain-data schema) |
| `backend/apps/admin_api/routers/workspace/webhook_router.py` | `WebhookRouter`: `put_webhook`, `get_webhook`, `list_deliveries` | US-API05-013 | C-API05-13, C-API05-14 | ST-API05-013-BE-22 | new (folder holds keys, policy and sites routers) |
| `backend/apps/admin_api/schemas/webhook/webhook_setting_schema.py` | `WebhookSettingSchema`: `check_url` | US-API05-013 | C-API05-13 | ST-API05-013-BE-23 | new |
| `backend/apps/admin_api/schemas/webhook/webhook_delivery_schema.py` | `WebhookDeliverySchema` | US-API05-013 | C-API05-14 | ST-API05-013-BE-24 | new |
| `backend/apps/admin_api/presenters/webhook_presenter.py` | `WebhookPresenter`: `present_setting`, `present_delivery` | US-API05-013 | C-API05-13, C-API05-14 | ST-API05-013-BE-25 | new |
| `backend/migrations/versions/<revision>_webhooks.py` | `WebhooksMigration`: `upgrade`, `downgrade` | US-API05-013 | C-API05-13, C-API05-14 | ST-API05-013-BE-26 | new (revision id set when the file is created) |
| `backend/libs/webhooks/services/test_webhook_services.py` | test file | US-API05-015 | C-API05-12 | ST-API05-015-IN-07 | new |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `WebhookAddressPolicy.check` | 1. Control (A10, AC-SEC-API-05-15): the address must be https, have no user info, port 443 {blue}(or 8443){/blue}, and a host name, not an IP literal.<br>2. `_is_public_address`: resolve the host; refuse if any answer is private, loopback, link-local, multicast or reserved (10/8, 172.16/12, 192.168/16, 127/8, 169.254/16, ::1, fc00::/7, fe80::/10).<br>3. The same check runs again at every delivery (against name changes after saving). Redirects are never followed. | - |
| `WebhookSettingService.save` | 1. Only a Tenant Admin session reaches it (route guard; the address is chosen by the admin, never by a device call).<br>2. Call `WebhookAddressPolicy.check`; refused address gives 400 naming the field.<br>3. Control (A02): `SecretCipherService.encrypt` the secret before it is stored; the secret is never returned or logged.<br>4. Save the setting and an audit entry in one transaction. | `WebhookAddressPolicy.check`, `SecretCipherService.encrypt`, `AuditService.record` |
| `WebhookDispatchService.enqueue` | 1. Called after a matched check commits (hook in `CheckPipelineService`, EPIC-API-02).<br>2. If the tenant has no enabled setting, return (no row, no job).<br>3. Build the message: `event` `check.completed`, `request_id`, `tenant`, `group_id`, `outcome`, `employee_id`, `similarity`, `occurred_at`. No photo, no template.<br>4. Write the delivery row `queued`; queue the job `webhook_delivery` (plain data, schema in `JobNamesService`). | `WebhookDeliveryRepository.add`, `JobNamesService` |
| `WebhookDispatchService.deliver` | 1. Re-check the address; decrypt the secret with `SecretCipherService.decrypt`.<br>2. Control (A08, AC-SEC-API-05-15): `WebhookSigningService.sign` computes HMAC-SHA256 over timestamp, a dot and the body {blue}(headers `X-FDAPI-Timestamp` and `X-FDAPI-Signature: sha256=<hex>`){/blue}.<br>3. Post through `WebhookSenderPort.post` (adapter over `OutsideCallService`: timeout, back-off, breaker).<br>4. `_record`: mark the row sent, or retrying with `next_attempt_at` from `WebhookRetryPolicy.next_delay`, or failed when `is_expired` (24 hours). | `WebhookAddressPolicy.check`, `WebhookSigningService.sign`, `WebhookSenderPort.post`, `WebhookRetryPolicy.next_delay` |
| `OutsideCallSenderService.post` | 1. Control (A10): `OutsideCallService.call` with a connect timeout of {blue}3 s and a read timeout of 5 s{/blue}, growing retry, breaker and call cap (AC-SEC-PLT-52, 53); no redirect; the reply body is not stored. | `OutsideCallService.call` (EPIC-SEC-01) |

```mermaid
sequenceDiagram
  participant P as CheckPipelineService
  participant D as WebhookDispatchService
  participant Q as Queue (webhook_delivery)
  participant K as WebhookDeliveryTask
  participant X as Tenant HTTPS address
  P->>D: enqueue(matched result)
  D->>Q: job (plain data)
  Q->>K: run
  K->>D: deliver
  D->>X: POST signed body (timeout)
  alt 2xx
    X-->>D: ok
    D->>D: row sent
  else failure
    D->>D: row retrying with back-off, failed after 24 hours
  end
```

Tenant routes: `PUT /admin/v1/webhook` and `GET /admin/v1/webhook-deliveries` (paths suggested, Annex D is silent) are in `WebhookRouter`, thin: guard, schema, one service call. The role is Tenant Admin {blue}(section 11 point 15){/blue}.

### 6.13 Slice M - Terminal link end to end and the contract test pack (US-API05-014, US-API05-015)

Integration stories. They add a terminal simulator and the contract tests. Each story's own J, P, C and S cases are written into the files below by the TDD sub-tasks of slices A to L.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/tests/api/support/terminal_simulator.py` | `TerminalSimulator`: `send_burst`, `send_single`, `receive_webhook` | US-API05-014 | C-API05-11, C-API05-12 | ST-API05-014-IN-01 | new |
| `backend/tests/e2e/test_terminal_link.py` | test file | US-API05-014 | C-API05-11 to C-API05-14 | ST-API05-014-IN-02 | new |
| `backend/tests/api/test_contract_envelope.py` | test file | US-API05-015 | C-API05-01 | ST-API05-015-IN-01 | new |
| `backend/tests/api/test_contract_codes.py` | test file | US-API05-015 | C-API05-01, C-API05-03 | ST-API05-015-IN-02 | new |
| `backend/tests/api/test_contract_headers.py` | test file | US-API05-015 | C-API05-02, C-API05-04, C-API05-05 | ST-API05-015-IN-03 | new |
| `backend/tests/api/test_contract_versions.py` | test file | US-API05-015 | C-API05-09 | ST-API05-015-IN-04 | new |
| `backend/tests/api/test_contract_idempotency_paging.py` | test file | US-API05-015 | C-API05-06, C-API05-07, C-API05-08 | ST-API05-015-IN-05 | new |
| `backend/tests/security/test_contract_security.py` | test file (S tests of the 18 criteria) | US-API05-015 | C-API05-01 to C-API05-09 | ST-API05-015-IN-06 | new |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `TerminalSimulator.send_burst` | 1. Send 3 photos and a challenge to verify; read employee id and time from the reply (W12 steps 2 and 3). | `CheckResultPresenter.present` |
| `TerminalSimulator.send_single` | 1. Send one photo; the reply states tier 1 and the result is marked weaker (AC-API-05-22). | - |
| `TerminalSimulator.receive_webhook` | 1. A small HTTPS listener that checks the signature and the timestamp of a delivery (AC-API-05-23). | `WebhookSigningService.sign` |

## 7. Contract ownership

The contract tables are not repeated (see `stories.json` and Annex D). Reference-only rows are marked.

| Contract | Call | Owner | Owner story | Note |
|---|---|---|---|---|
| C-API05-01 | any `/v1` and `/admin/v1` call: reply envelope and status | this epic | US-API05-001 | slice A |
| C-API05-02 | device key header | this epic | US-API05-002 | slice B |
| C-API05-03 | photo inputs of verify, identify, liveness, enrol | this epic | US-API05-003 | slice C; behaviour owned by EPIC-API-01 to -03 |
| C-API05-04 | body size, gzip, header safety | this epic | US-API05-004 | slice D |
| C-API05-05 | rate limit headers and HTTPS only | this epic | US-API05-005 | slice E |
| C-API05-06 | idempotency and paging | this epic | US-API05-006 | slice F |
| C-API05-07 | `POST /v1/api-keys` | owned by EPIC-TEN-05 (C-TEN05-05); reference only here | US-API05-007 | this epic adds the scope guard; stand-in until EPIC-TEN-05 exists: a test route |
| C-API05-08 | `GET /v1/telemetry/logs` | owned by EPIC-TEN-07 (C-TEN07-04); reference only here | US-API05-008 | this epic fixes the test marker rule; stand-in: a recording fake of the log writer |
| C-API05-09 | `GET /openapi.json` (path suggested) | this epic | US-API05-009 | slice I |
| C-API05-10 | `GET /docs` | this epic | US-API05-010 | slice I |
| C-API05-11 | result block of verify and identify | this epic | US-API05-012 | slice K; routers owned by EPIC-API-02 |
| C-API05-12 | signed `check.completed` message sent by FDAPI | this epic | US-API05-013 | slice L (optional) |
| C-API05-13 | `PUT /admin/v1/webhook` (path suggested) | this epic | US-API05-013 | slice L |
| C-API05-14 | `GET /admin/v1/webhook-deliveries` (path suggested) | this epic | US-API05-013 | slice L |

From `contract-overlaps.md` (settled 5 Dec 2026): `POST /v1/api-keys` is owned by EPIC-TEN-05 and `GET /v1/telemetry/logs` by EPIC-TEN-07; the other epic keeps a reference-only contract, as here. `GET /health/live`, `/health/ready` and `/metrics` are owned by EPIC-API-06.

## 7a. Security controls (OWASP control table)

The secure coding baseline of the project. Controls reuse the platform classes of EPIC-SEC-01 (names from its section 9c; method names are to be aligned when its LLD is published). The code letters are an internal tag.

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | Any call with no key, a wrong key or a revoked key gets 401, does no work and is logged | US-API05-002 / C-API05-02 | ApiKeyAuthenticationService.authenticate | ST-API05-002-BE-01 | AC-SEC-API-05-01 | Reuse ApiKeyAuthenticationService (EPIC-SEC-01) |
| A01 | The tenant comes from the key only; another tenant's record gives NOT_FOUND | US-API05-002 / C-API05-02 | TenantScopeService.scope_for | ST-API05-002-BE-02 | AC-SEC-API-05-02 | Reuse TenantScopeService (EPIC-SEC-01) |
| A01 | A device-scope key cannot call the key-management routes (403 and a log entry) | US-API05-007 / C-API05-07 | KeyScopeDependency.require_admin | ST-API05-007-BE-01 | AC-SEC-API-05-03 | New: scope guard, using the key context of EPIC-SEC-01 |
| A01 | {blue}Test and live data never mix: each is NOT_FOUND to the other kind of key{/blue} | US-API05-008 / C-API05-08 | SandboxTrafficPolicy.log_marker | ST-API05-008-BE-02 | AC-SEC-API-05-14 | {blue}New: sandbox rule on top of TenantScopeService (EPIC-SEC-01){/blue} |
| A02 | Key secret stored as a hash and shown once; a revoked key is refused at once | US-API05-002 / C-API05-02 | KeyService.hash_secret | ST-API05-002-BE-01 | AC-SEC-API-05-04 | Reuse KeyService (EPIC-SEC-01) |
| A02 | Plain HTTP is refused; replies that carry a key secret are marked not to be stored | US-API05-005 / C-API05-05 | HttpsOnlyMiddleware.dispatch | ST-API05-005-BE-03 | AC-SEC-API-05-10 | New: HTTPS rule for the device API |
| A02 | No image, template, key secret, password or token in any reply or log line | US-API05-001 / C-API05-01 | ReplyEnvelopePresenter.ok | ST-API05-001-BE-06 | AC-SEC-API-05-11 | New: allow-list presenter on the shared presenter rule |
| A02 | {blue}The webhook secret is stored encrypted and never returned or logged{/blue} | US-API05-013 / C-API05-13 | SecretCipherService.encrypt | ST-API05-013-BE-14 | AC-SEC-API-05-15 | {blue}New: cipher helper, suggested for the platform set{/blue} |
| A03 | Caller-supplied X-Request-Id and Idempotency-Key with line breaks, over the length or unsafe are replaced or refused | US-API05-004 / C-API05-04 | SafeHeaderService.clean_request_id | ST-API05-004-BE-04 | AC-SEC-API-05-18 | New: one helper, also used by EPIC-API-06 |
| A03 | Wrong type, length, format or range, or an image of the wrong type by content, gives 400 naming the field | US-API05-003 / C-API05-03 | PhotoInputsSchema.check_counts | ST-API05-003-BE-02 | AC-SEC-API-05-07 | New: schema rule, on top of the shared request validator (EPIC-SEC-01) |
| A03 | An image over the longest-side cap is refused before it is read whole | US-API05-004 / C-API05-04 | BodySizeMiddleware.dispatch | ST-API05-004-BE-02 | AC-SEC-API-05-06 | Reuse BodySizeMiddleware (EPIC-SEC-01), extended here |
| A04 | A body over 50 MB after decompression is stopped while it is read | US-API05-004 / C-API05-04 | GzipBodyUtil.read_limited | ST-API05-004-BE-03 | AC-SEC-API-05-06 | New: decompressed-size guard |
| A04 | A key above its per-minute limit gets 429 with Retry-After and the rate headers | US-API05-005 / C-API05-05 | RateLimitService.hit | ST-API05-005-BE-01 | AC-SEC-API-05-05 | Reuse RateLimitService (EPIC-SEC-01) |
| A04 | If the key cache and the database both fail, the call is refused (503), never allowed | US-API05-002 / C-API05-02 | ApiKeyAuthenticationService.authenticate | ST-API05-002-BE-01 | AC-SEC-API-05-13 | Reuse ApiKeyAuthenticationService (EPIC-SEC-01) |
| A05 | A failure of any kind, or an unknown route, gets the standard failure body with no stack, query, path or library names | US-API05-001 / C-API05-01 | ErrorHandlerUtil.handle_unknown | ST-API05-001-BE-07 | AC-SEC-API-05-09 | New: plugs the envelope into the platform exception handler |
| A05 | {blue}In production `/docs` and the OpenAPI description are off or behind a key; no debug route{/blue} | US-API05-010 / C-API05-10 | DocsPageUtil.mount_docs | ST-API05-010-BE-01 | AC-SEC-API-05-16 | {blue}New: documentation switch{/blue} |
| A06 | Reference-page libraries come from the lock file and the dependency audit stops the build on critical and high findings | US-API05-009 / C-API05-09 | PipelineGates.dependency_audit | ST-API05-009-BE-03 | AC-SEC-API-05-17 | Reuse PipelineGates (EPIC-SEC-01) |
| A07 | Key header sign-in; revoke clears the cache so a revoked key is refused within 60 seconds | US-API05-002 / C-API05-02 | KeyCacheService.invalidate | ST-API05-002-BE-01 | AC-SEC-API-05-04 | Reuse KeyCacheService (EPIC-SEC-01) |
| A08 | {blue}A webhook message is signed (HMAC-SHA256 with timestamp) and holds no photo or template{/blue} | US-API05-013 / C-API05-12 | WebhookSigningService.sign | ST-API05-013-BE-13 | AC-SEC-API-05-15 | {blue}New: signing for the optional webhook{/blue} |
| A09 | Every call (accepted or refused) leaves an entry: request id, tenant, key id (not the secret), route, outcome, time | US-API05-002 / C-API05-02 | CallLogMiddleware.dispatch | ST-API05-002-BE-03 | AC-SEC-API-05-12 | New: call log; writes through AuditService (EPIC-SEC-01) |
| A09 | Sensitive fields are masked in replies and logs | US-API05-001 / C-API05-01 | LogMaskingService.filter | ST-API05-001-BE-06 | AC-SEC-API-05-11 | Reuse LogMaskingService (EPIC-SEC-01) |
| A10 | An image given as a link, including an internal address, is refused and no connection is opened | US-API05-003 / C-API05-03 | PhotoInputsSchema.reject_links | ST-API05-003-BE-02 | AC-SEC-API-05-08 | New: link refusal; the class imports no HTTP client |
| A10 | {blue}A webhook address must be https, chosen by the Tenant Admin, and not internal; delivery has timeout, retry and breaker{/blue} | US-API05-013 / C-API05-13 | WebhookAddressPolicy.check | ST-API05-013-BE-11 | AC-SEC-API-05-15 | {blue}New: address rule; delivery reuses OutsideCallService (EPIC-SEC-01){/blue} |

Criteria: all 18 `AC-SEC-API-05-01` to `-18` are in the table. {blue}Rows for -14, -15 and -16 are suggestions from the epic.{/blue} If Q-009 says no webhook, rows for -15 fall away and the baseline control rows that were N/A for webhooks stay N/A (Appendix B 6). Controls built ahead of a change request keep the CR-baseline mark of the epic. Pseudo-code tags `@owasp` follow in pass 2.

## 8. Integration and Dependencies

### 8.1 What this epic needs from others

| Needs | From | Status | Where used | How reached | Stand-in until it exists |
|---|---|---|---|---|---|
| Key guard, tenant filter, rate limit, body cap, request id, exception handler, validator, image check, repeat protection, log filter, audit, outside-call client, pipeline gates | EPIC-SEC-01 | INTERNAL-CONFIRMED (epic exists) | slices A to I, L | platform classes of its section 9c | fakes in `tests/api/support` |
| TBD-Future: EPIC-TEN-05 delivered; key creation, key services and test keys (Appendix B 7) | EPIC-TEN-05 | INTERNAL-TBD-Future | slices G, H | `KeyService`, `POST /v1/api-keys`; the sandbox seed | test route and a seeded sandbox key from `SeedDemoCommand` |
| TBD-Future: EPIC-TEN-05 delivered and Appendix B 7 decided; sandbox flag and `is_test` log column | EPIC-TEN-05, EPIC-PLT-01, EPIC-TEN-07 | INTERNAL-TBD-Future | slice H | `SandboxTrafficPolicy`, `CheckLogService.write` | recording fake of the log writer; flag read from the test tenant |
| Check pipeline, verify and identify routers, usage counter | EPIC-API-01, -02, -03, -04 | INTERNAL-TBD-Future | slices A, C, K, L | routers return typed results through the shared presenters; the pipeline calls `WebhookDispatchService.enqueue` and `SandboxTrafficPolicy` | fake routers that return the envelope in the contract tests |
| TBD-Future: Q-009 decided; webhook way and address of ABC's attendance system (Appendix B 6) | ABC (INT-02) | EXTERNAL-CONFIRMED for the terminal-passes-it-on way; webhook open | slice L | HTTPS POST of a signed message | the slice is built but dormant: no setting row, no job; the simulator receives test deliveries |
| TBD-Future: Q-002, Q-008, Q-009 answered by ABC; terminal make, model, photos per check (Appendix B 10) | ABC (INT-01) | EXTERNAL-CONFIRMED for the contract; device open | slices C, K, M | HTTPS REST with a device key | `TerminalSimulator` for burst and single-photo terminals |
| Object of the reference page decision (Appendix B 5), notice period (Appendix B 9), reply compression (Appendix B 8) | ABC and Deepmindz | open | slices D, I | settings in `ApiContractSettings` | defaults suggested in section 11 |

### 8.2 What other epics need from this one

| Epic | Needs | Provided by |
|---|---|---|
| EPIC-API-01, -02, -03, -04, -07 | reply envelope, status mapping, reason codes, photo inputs, tier | `ReplyEnvelopePresenter`, `ReasonStatusPolicy`, `ReasonCode`, `PhotoInputsSchema`, `LivenessTier` |
| EPIC-API-01 | idempotency on enrol, paging on `GET /v1/faces` | `IdempotencyDependency`, `PagingUtil` |
| EPIC-API-02 | result block; usage skip for test keys; webhook enqueue after a matched check | `CheckResultPresenter`, `SandboxTrafficPolicy.counts_in_usage`, `WebhookDispatchService.enqueue` |
| EPIC-API-04 | gate codes in the list; inspect-frame in the endpoint list | `ReasonCode`, `ReasonStatusPolicy` |
| EPIC-API-06 | one header-safety rule for `X-Request-Id` | `SafeHeaderService.clean_request_id` |
| EPIC-TEN-05 | admin-scope guard for key routes; test-key rule | `KeyScopeDependency`, `SandboxTrafficPolicy` |
| EPIC-TEN-07 | the `is_test` marker on a log row | `SandboxTrafficPolicy.log_marker` |
| EPIC-API-09 | contract conformance as acceptance (FR-045) | the contract pack (`tests/api/test_contract_*.py`) |

### 8.3 Risks

| Risk | Mitigation in this design |
|---|---|
| Terminal cannot send 3 photos or run the waiting rule | tier 1 and tier 2 both supported; simulator tests both |
| Contract and OpenAPI file drift | file generated from code and compared in `make check` (AC-API-05-15) |
| Test and live keys mix | {blue}sandbox as a separate tenant; isolation by the tenant filter; S test for AC-SEC-API-05-14{/blue} |
| Webhook chosen late; the baseline treats webhooks as absent | slice L is complete and dormant; Q-009 asked early |
| `/docs` exposed in production | documentation switch with `off` or `key` in production |
| Compressed-body attack | decompressed size counted while reading |

## 9. Build order

By dependency, not by story number. Sprint allocation comes at sprint planning.

| Step | Build | Stories | Why first |
|---|---|---|---|
| 1 | `ReasonCode`, `ReasonStatusPolicy`, the two exceptions, envelope schema and presenter, error handler, `create_app` | 001 | every other epic returns through them |
| 2 | `ApiContractSettings`, `SafeHeaderService`, `GzipBodyUtil`, `BodySizeMiddleware` extension | 004 | input safety before any business call |
| 3 | Bind the key and tenant dependencies; `CallLogMiddleware` | 002 | needs the envelope for refusals |
| 4 | `RateLimitHeaderMiddleware`, `HttpsOnlyMiddleware` | 005 | small; needs steps 1 and 3 |
| 5 | `LivenessTier`, `PhotoInputsSchema` | 003 | needed by EPIC-API-01 to -03 |
| 6 | `IdempotencyDependency`, paging helpers | 006 | needed by enrol and list calls |
| 7 | `CheckResultPresenter` | 012 | needed by EPIC-API-02 routers |
| 8 | `OpenApiExporter`, `check.sh` steps, `DocsPageUtil` | 009, 010 | after the routers exist, so the file is not empty |
| 9 | `KeyScopeDependency`, sandbox rule and seed | 007, 008 | needs EPIC-TEN-05 key services or the stand-in |
| 10 | Integration guide | 011 | needs the OpenAPI file |
| 11 | Webhook slice (library, migration, router, worker task) | 013 | last of the build; only when Q-009 says yes |
| 12 | Terminal simulator, contract pack | 014, 015 | run as soon as each piece exists; completed last |

## 10. Test plan summary

Tools: pytest for J and P (back end), Playwright for E and C (contract checks run through the API client), pytest in `tests/security` for S. Results go to `docs/releases/R<n>/sprints/S<nn>/test-results/<tool>/` as the stories state. There is no screen, so UX cases are 0.

Counts are taken from the test plans of the fifteen stories (`STORIES-API-05-rest-contract-and-terminal-link.html`, section 16 of each story).

| Story | J unit (pytest) | P API (pytest) | E end-to-end | C contract | S security | UX | All |
|---|---|---|---|---|---|---|---|
| US-API05-001 | 4 | 4 | 0 | 1 | 2 | 0 | 11 |
| US-API05-002 | 1 | 1 | 0 | 1 | 5 | 0 | 8 |
| US-API05-003 | 5 | 5 | 0 | 1 | 1 | 0 | 12 |
| US-API05-004 | 1 | 1 | 0 | 1 | 3 | 0 | 6 |
| US-API05-005 | 0 | 0 | 0 | 1 | 2 | 0 | 3 |
| US-API05-006 | 2 | 2 | 0 | 1 | 0 | 0 | 5 |
| US-API05-007 | 0 | 0 | 0 | 1 | 1 | 0 | 2 |
| US-API05-008 | 2 | 2 | 0 | 2 | 1 | 0 | 7 |
| US-API05-009 | 2 | 2 | 0 | 1 | 1 | 0 | 6 |
| US-API05-010 | 1 | 1 | 0 | 1 | 1 | 0 | 4 |
| US-API05-011 | 0 | 1 | 1 | 1 | 0 | 0 | 3 |
| US-API05-012 | 3 | 3 | 0 | 1 | 0 | 0 | 7 |
| US-API05-013 | 1 | 1 | 0 | 3 | 1 | 0 | 6 |
| US-API05-014 | 0 | 1 | 1 | 4 | 0 | 0 | 6 |
| US-API05-015 | 0 | 5 | 5 | 9 | 0 | 0 | 19 |
| **Total** | 22 | 29 | 7 | 29 | 18 | 0 | 105 |

Total 105 cases: J 22, P 29, E 7, C 29, S 18. The 18 security criteria of section 7a each have at least one S case (18 S cases in all, because some criteria have several cases). The dedicated OWASP, negative-case and performance suites (letters O, N, F) are named here once their skills exist.

| Journey | Covered by | Note |
|---|---|---|
| W12 Pass the result to attendance | E cases of US-API05-014 and -015 | burst and single-photo terminals; webhook case only if Q-009 is yes |
| WF- and IT- journeys | none assigned in the stories | the contract pack runs through the check journeys of EPIC-API-01 to -03 |

## 11. Open points

Each has a suggested answer (blue) until confirmed. Points 1 to 17 repeat Appendix B of the epic (same numbers); points 18 to 23 are design questions met while writing this LLD.

| # | Question | Suggested answer | Source |
|---|---|---|---|
| 1 | Endpoint list of FR-031.1 differs from Annex D.3 (challenge, series, parameters, evaluations; `{external_user_id}`) | {blue}Annex D.3 is the list; update FR-031.1 in the next FRD version.{/blue} | Appendix B 1 |
| 2 | Master code list: FR-031.3, Annex D.5 and HLD 13.4 differ; status of `TENANT_SUSPENDED` and `ALLOWANCE_EXCEEDED` | {blue}Annex D.5 is the master; replace `LIVENESS_FAILED` by the spoof codes; both tenant codes answer 403.{/blue} | Appendix B 2 |
| 3 | 413 is not in Annex D.2 | {blue}Add 413 to Annex D.2; `ReasonStatusPolicy` already maps it.{/blue} | Appendix B 3 |
| 4 | FR-031.1 says every endpoint needs a key, but health is public and `/docs` is not covered | {blue}Reword: every call except the written public routes.{/blue} | Appendix B 4 |
| 5 | `/docs` in production | {blue}On in sandbox and staging; in production behind a key or off, with the OpenAPI file and the guide handed over. `docs_mode` in settings.{/blue} | Appendix B 5 |
| 6 | Webhook versus the baseline statement 'no callbacks' | {blue}If Q-009 chooses the webhook, switch the baseline controls on (A08, A10) and keep AC-SEC-API-05-15.{/blue} | Appendix B 6 |
| 7 | Test keys: a flag on a key in the tenant, or a sandbox tenant | {blue}A sandbox tenant created by Platform Super Admin; `sk_test_` keys belong to it; `tenants.is_sandbox` and `verification_logs.is_test` are the two new fields. Then fix Annex D.3.{/blue} | Appendix B 7 |
| 8 | Reply compression and binary images | {blue}Keep base64 JSON; gzip the reply when `Accept-Encoding` says so.{/blue} | Appendix B 8 |
| 9 | Notice period for an old version | {blue}6 months, stated in the guide; ABC to confirm.{/blue} | Appendix B 9 |
| 10 | Terminal unknowns (make, photos per check, fields, wording) | {blue}Ask ABC; keep tiers 1 and 2; fields as in `CheckResultSchema`.{/blue} | Appendix B 10 |
| 11 | Idempotency on checks | {blue}Accept the header on checks too, or state the counting rule (Q-014); the helper already works for any route.{/blue} | Appendix B 11 |
| 12 | Rate limit 600 per key per minute | {blue}ABC to confirm; separate bucket for inspect-frame (EPIC-API-04).{/blue} | Appendix B 12 |
| 13 | Integration guide: author, language, format, place | {blue}Deepmindz, English, Markdown rendered to HTML, in `docs/guides/`.{/blue} | Appendix B 13 |
| 14 | Request examples | {blue}Take them from the OpenAPI file; do not invent them here.{/blue} | Appendix B 14 |
| 15 | Who may create test keys or set the webhook | {blue}Tenant Admin only; Viewer and Platform Support none.{/blue} | Appendix B 15 |
| 16 | Template size in the FRD glossary (128) against HLD (512) | {blue}Correct the glossary; no effect on this design.{/blue} | Appendix B 16 |
| 17 | Independent security testing not included | {blue}Keep as written (CR-baseline).{/blue} | Appendix B 17 |
| 18 | `libs/webhooks` as a new library in the domain layer | {blue}Yes; add it to `structure.config.json` (module M009; B14 says a new module area gets a new library).{/blue} | design question |
| 19 | A console page for the webhook address and delivery log | {blue}Not in the stories; add a story to EPIC-TEN-05 or EPIC-TEN-07 if ABC chooses the webhook.{/blue} | design question |
| 20 | Where `SecretCipherService` belongs | {blue}Add it to the platform set of EPIC-SEC-01 (key from settings, not from source); here it is listed as new.{/blue} | design question |
| 21 | Reason-code exceptions and the enum in `libs/common` | {blue}This epic owns the enum and policy; each business epic owns the exception files of its own codes (rule B7).{/blue} | design question |
| 22 | Method names of the platform classes (`authenticate`, `hit`, `invalidate`, `record`, `mask`) | {blue}Align this LLD with the LLD of EPIC-SEC-01 when it is published.{/blue} | design question |
| 23 | Plain value objects and the `utils/` folder in `apps/recognition_api` | {blue}Allowed by rule B1 (`utils`); confirm that the structure checker accepts `_util.py` there.{/blue} | design question |

## 12. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft (pass 1): sections 1 to 12, 7a control table | Deepmindz |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.
