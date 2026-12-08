# LLD EPIC-API-01 Enrolment API

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this epic has no screen.

## 1. Purpose, scope and status

This LLD designs EPIC-API-01 Enrolment API: the one device-API call `POST /v1/faces/enroll` (FR-011.1 to FR-011.4, workflow W5). A caller sends an employee ID, a name, a group and a photo or a burst of 2 to 5 photos. FDAPI applies the stricter enrolment gate, checks that a real person is in the picture, stores a versioned face template and discards the photos. Enrolling an existing ID replaces the stored face in one unit of work. Every refusal returns a code from the rejection-code list. Module M003, back end only (`recognition_api`, `libs/employees`, `libs/pipeline`).

| Source | Version |
|---|---|
| Epic | EPIC-API-01 epic v0.1 (`epic.json`), 5 Dec 2026 |
| Stories | stories v0.1 (`stories.json`), 15 stories, 1 contract(s) owned |
| HLD | FDAPI HLD v0.9 and Annexes C (data model), D (API), G (security) |
| Security baseline | secure coding baseline v0.1 (`docs/foundation/SECURITY-BASELINE-v0.1.md`); EPIC-SEC-01 LLD not yet written (platform classes are cited by the names in its epic section 9c) |
| Project structure | FDAPI Project Structure v0.2 (rules B1 to B18) and the skeleton under `source-code/backend` |
| Skill | create-epic-lld v1.4 |

**Counts.**

| Item | Count |
|---|---|
| Stories | 15 (12 back end, 3 integration or test) |
| Contracts owned here | 1 (C-API01-01) |
| Contracts reference-only (owned elsewhere) | 1 used, not owned: C-API03-02 `POST /v1/sessions/challenge` (owned by EPIC-API-03; this epic only sends the `challenge_id` it returns) |
| Screens | 0 (API-only epic) |
| Slices | 6 (6.0 foundation excluded) |
| File-table rows | 70 (61 new, 9 extend, 0 keep; 19 of them are test files) |
| Classes and modules named (non-test) | 41 |
| Platform classes reused (wiring rows) | 19 |
| Reserved sub-tasks | 89 |
| Acceptance criteria | 19 functional and 17 security (AC-SEC) |

**In scope.** The enrol route and its schema, presenter and guards wiring; the enrolment profile of the gate (settings); the live-person hand-off; template storage and replace; idempotency; the log row; tests. The shared pipeline foundation (ports, stand-ins, decode and embed ports) that EPIC-API-02 and EPIC-API-03 reuse.

**Out of scope.** Console photo upload and bulk job (EPIC-TEN-03); employee list, edit, deactivate and delete (EPIC-TEN-02, EPIC-API-07); the live-person engine (EPIC-API-03); the presence gate engine and detector (EPIC-API-04); verify and identify (EPIC-API-02); consent and DPDP (Phase 3); model change and re-enrolment (HLD risk 7).

**Status.** Draft v0.1 for review. Pass 1 only (this document); the pseudo-code files follow when the LLD is accepted.

## 2. Approach in plain words

- **Reuse first.** Every file named below was looked up with `ls` in `source-code/backend`. The skeleton holds empty stubs only: routers with a prefix, empty library doors (`__init__.py` with an empty `__all__`), and empty folders with `.gitkeep`. No class has a body yet, so most rows are "new" or "extend".
- **Thin routers.** A router checks the guard, validates the schema and makes one service call. No repository and no database tool is imported (rule B4).
- **Small classes.** A service that would pass 250 lines, or a method that would pass 30 lines, is split here at design time. The slice tables name the split.
- **One owner per contract.** Each contract of this epic has one owner story (section 7). A contract owned by another epic is reference-only here: "owned by EPIC-X C-...; stand-in until it exists".
- **Assume, never block.** Work owned by a later or parallel epic is reached through a named port with a stand-in (section 8). Each port is a `typing.Protocol`; the real class of the other epic satisfies it without an adapter file.
- **Security controls are named, not redesigned.** The shared controls (key guard, tenant filter, validation base, rate limit, audit writer, error body) belong to EPIC-SEC-01. This LLD names the platform class and wires it. EPIC-SEC-01's LLD is written in parallel; a method name used here for a platform class is a suggestion until that LLD fixes it.
- **Test type letters.** J = back-end unit test (pytest; the stories keep the letter J from the skill), P = API test (pytest with httpx), E = end-to-end journey, C = contract test, S = security test. A module of functions (for example `api_key_dependency`) is written `module.function` in the Class.method columns.

**Design in one paragraph.** `faces_router.enroll` is thin. It calls `EnrollmentPipelineService.enroll` (libs/pipeline, the application core), which runs the shared `CaptureStageService` (decode, gate, live person), embeds the best photo through `FaceEmbedderPort`, and hands one command to `EnrollmentService.store` (libs/employees) that writes employee and template in one unit of work. The gate and the live-person engine are not in this epic: they are reached through `PresenceGatePort` and `LivePersonPort` (stand-ins until EPIC-API-04 and EPIC-API-03 exist). Domain libraries never import each other (rule B3): `libs/pipeline` joins `employees`, `liveness`, `presence_gate` and `ml_runtime`.

## 3. Reuse and change register

Platform means the item serves every epic and is built or owned by EPIC-SEC-01 or another shared epic. Domain means it belongs to this epic. Action: keep, extend, replace, new, reuse, stand-in.

| Item | Platform or domain | Exists today (seen with ls) | Action | Where and why |
|---|---|---|---|---|
| apps/recognition_api/main.py | Platform (shared) | Yes: stub, `create_app()` raises NotImplementedError | extend | Mount `/v1`, add routers, error handler, start-up check. The first epic built adds its lines; the others add theirs. |
| routers/enrollment/faces_router.py | Domain | Yes: stub with `prefix="/faces"` | extend | Keeps the prefix; adds `POST /enroll`. Full path `/v1/faces/enroll` matches C-API01-01. |
| apps/recognition_api/{dependencies,middleware,presenters,schemas}/ | Platform and domain | Yes: folders with `.gitkeep` only | new files | `.gitkeep` removed with the first file (G5). |
| api_key, tenant and rate-limit dependencies; body-size and request-ID middleware | Platform | No | reuse | Built in EPIC-SEC-01; wired in section 6.4. |
| Request-validation base, presenters base, base exception and handler, log filter, settings | Platform | No | reuse | EPIC-SEC-01 (9c). Not copied. |
| libs/employees, libs/pipeline, libs/ml_runtime, libs/common, libs/cache, libs/audit, libs/database, libs/access | Mixed | Yes: `__init__.py` with empty `__all__` only | extend (doors) and new files | Doors list what other code may import (B17). |
| libs/employees: models, repositories, enrollment service, errors, port | Domain | No | new | Tables `employees` and `face_templates` (Annex C C.2). |
| libs/pipeline: enrollment pipeline, capture stage, call record, ports and stand-ins | Domain (application core) | No | new | Capture stage and ports are reused by EPIC-API-02 and EPIC-API-03. |
| libs/ml_runtime: decoder and embedder ports, back-ends, factory | Platform (shared) | No | new | B16 and B18: `onnxruntime` and `cv2` only here, behind ports. |
| Detector, gate, live-person models | Domain of other epics | No | stand-in | EPIC-API-04 and EPIC-API-03. |
| libs/common: RejectionCode, RejectionReplyPolicy | Platform (shared) | No | new, stand-in for EPIC-API-05 | EPIC-API-05 owns the final list; this is the Annex D D.5 list. |
| migrations/versions/0004_biometrics.py | Domain | Folder with `.gitkeep` only | new | Employees and face templates; row-level security lines are in 0006 (EPIC-SEC-01). |
| config/enrolment.py, config/models.py | Domain and platform | Folder with `.gitkeep` only | new | Rule B12: settings only from `config/`. |
| tests/api, e2e, security, accuracy, load | Domain | Yes: folders with `.gitkeep` only | new files | See section 6.6. |
| tests/data/datasets.json, seed_test_data.py | Platform (test data) | Yes | extend (datasets.json); keep (seed script) | New set `enrollment-quality`. |
| pyproject.toml, structure.config.json | Platform | Yes | extend (pyproject); keep (structure config) | No new library: all libs named here are already in a layer of `structure.config.json`. |

{blue}Register change (suggested):{/blue} the epic section 9c puts `quality_gate_port.py` and `photo_rejected_exception.py` in `libs/employees`. Rule B3 does not let `employees` reach the gate, so the port is `PresenceGatePort` in `libs/pipeline/ports` and the exception is in `libs/pipeline/errors`. The employee service keeps a smaller port, `EnrollmentPort`.

## 4. Architecture

### 4.1 Back-end diagram

**Back end of the enrol call**

```mermaid
flowchart LR
    T[Terminal or integrator app] -->|HTTPS, X-API-Key| R[faces_router.enroll]
    R --> G[Guards: key, tenant, limit, size]
    R --> P[EnrollmentPipelineService]
    P --> K[CaptureStageService]
    K --> PG[PresenceGatePort]
    K --> LP[LivePersonPort]
    K --> DEC[ImageDecoderPort]
    P --> EMB[FaceEmbedderPort]
    P --> ES[EnrollmentService]
    ES --> REPO[Employee and template repositories]
    REPO --> DB[(PostgreSQL 16 and pgvector)]
    P --> CR[CallRecordService]
    CR --> LOG[CheckLogPort]
    R --> IDEM[idempotency_dependency]
    IDEM --> RD[(Redis)]
    G --> RD
```

### 4.2 Lifecycles

**Request states (US-API01-001)**

```mermaid
stateDiagram-v2
    [*] --> Received
    Received --> Checked: guards and schema pass
    Received --> Answered_refused: 401, 403, 413, 429, 400
    Checked --> Accepted: key, tenant, limit ok
    Accepted --> Answered_enrolled: gate, live person, store ok
    Accepted --> Answered_refused: 422 with reason code
    Accepted --> Answered_failed: 503, nothing stored
    Answered_enrolled --> [*]
    Answered_refused --> [*]
    Answered_failed --> [*]
```

**Face template of one employee (US-API01-004, 005)**

```mermaid
stateDiagram-v2
    [*] --> NoFace
    NoFace --> Current: first accepted photo
    Current --> Retired: new accepted photo (same transaction)
    Retired --> [*]
    Current --> Current: refused photo, nothing changes
```

### 4.3 Front-end folders

None. This is an API-only epic: no page, component or feature folder under `frontend/src` is added or changed. The console features that read the data written here (employee list, audit log, usage) belong to EPIC-TEN-02, EPIC-TEN-07 and EPIC-TEN-08.

### 4.4 Back-end folders touched

| Folder | Layer (rule B3) | What goes in |
|---|---|---|
| backend/apps/recognition_api/{routers,schemas,presenters,dependencies,middleware} | apps | Route, shapes, reply, guards wiring, idempotency |
| backend/libs/pipeline | application core (layer 4) | Enrollment pipeline, capture stage, call record, ports and stand-ins |
| backend/libs/employees | domain (layer 3) | Tables, repositories, enrollment service, errors, port |
| backend/libs/ml_runtime | technical (layer 2) | Decoder and embedder behind ports, factory |
| backend/libs/common | base (layer 1) | RejectionCode and reply policy |
| backend/migrations/versions | - | 0004_biometrics |
| backend/config | - | enrolment.py, models.py |
| backend/tests/{api,e2e,security,accuracy,load,data} | - | Tests |

## 5. Data

The schema is in Annex C (C.2, C.3, C.4, C.6) and is not repeated. `employees` unique key (tenant_id, group_id, external_user_id); `face_templates` one current row per employee, `embedding vector(512)`, HNSW cosine index. The template size is 512 (HLD, Annex C); the FRD text says 128 (open point 1).

| Story | Reads | Writes | Note |
|---|---|---|---|
| US-API01-001 | employees (group check) | employees (create or update) | Request fields only; tenant from the key |
| US-API01-002 | none | none | A refusal writes nothing except the log row |
| US-API01-003 | Redis challenge (read and delete) | none | Challenge is read and deleted in one step |
| US-API01-004 | employees | face_templates (vector, model version, quality figures, is_current) | No photo column exists |
| US-API01-005 | employees (row lock), face_templates | employees, face_templates (old not current, new current), one transaction | Rollback leaves the old face |
| US-API01-006 | Redis idempotency record | Redis idempotency record | No table |
| US-API01-007 | api_keys (hash), tenants (status) | security log | Read through the platform guards |
| US-API01-008 | Redis counters | Redis counters | No table |
| US-API01-009 | none | none | Logs and traces are scanned |
| US-API01-010 | none | check log row (append only); usage count only if Q-014 says so | Through `CheckLogPort` |
| US-API01-011 | model files, checksum record | none | Start-up |
| US-API01-012 | sandbox tenant data | employees, face_templates of the sandbox tenant | Same code path |
| US-API01-013 to US-API01-015 | test tenants | test data | Tests only |

## 6. Slices

Slice 6.0 is the thin foundation. Slices 6.1 to 6.6 are vertical: each follows one behaviour from the route to the data. Every story is in at least one slice. Sub-task ids are `ST-API01-<story no>-<BE|IN>-<nn>`; there is no front-end sub-task (FE) in this epic.

### 6.0 Foundation (thin, shared by the three device-API epics)

Stories: US-API01-002, US-API01-003, US-API01-004, US-API01-010. Built first. Only contracts, enums, settings, ports, stand-ins and the model factory. No business rule. EPIC-API-02 and EPIC-API-03 reuse these files; this epic is their one owner.

**File table.** Action: keep = exists and is not changed; extend = exists (checked with `ls`) and gets new content; new = does not exist yet.

| File | Action | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/libs/common/enums/rejection_code_enum.py` | new | RejectionCode.from_text | US-API01-002 | C-API01-01 | `ST-API01-002-BE-01` |
| `backend/libs/common/policies/rejection_reply_policy.py` | new | RejectionReplyPolicy.reply_for | US-API01-002 | C-API01-01 | `ST-API01-002-BE-02` |
| `backend/libs/ml_runtime/ports/image_decoder_port.py` | new | ImageDecoderPort.decode | US-API01-002 | - | `ST-API01-002-BE-03` |
| `backend/libs/ml_runtime/services/opencv_image_decoder_service.py` | new | OpenCvImageDecoderService.decode; OpenCvImageDecoderService._downscale | US-API01-002 | - | `ST-API01-002-BE-04` |
| `backend/libs/ml_runtime/ports/face_embedder_port.py` | new | FaceEmbedderPort.embed | US-API01-004 | - | `ST-API01-004-BE-01` |
| `backend/libs/ml_runtime/services/auraface_embedder_service.py` | new | AuraFaceEmbedderService.embed; AuraFaceEmbedderService._normalise | US-API01-004 | - | `ST-API01-004-BE-02` |
| `backend/libs/ml_runtime/ports/ml_fakes.py` | new | FakeImageDecoder.decode; FakeFaceEmbedder.embed | US-API01-002 | - | `ST-API01-002-BE-05` |
| `backend/libs/ml_runtime/factory.py` | new | MlFactory.image_decoder; MlFactory.face_embedder | US-API01-004 | - | `ST-API01-004-BE-03` |
| `backend/libs/ml_runtime/__init__.py` | extend (empty door today) | __all__ = ImageDecoderPort, FaceEmbedderPort, MlFactory | US-API01-004 | - | `ST-API01-004-BE-04` |
| `backend/libs/pipeline/ports/presence_gate_port.py` | new | PresenceGatePort.assess; GateVerdict; GateProfile | US-API01-002 | - | `ST-API01-002-BE-06` |
| `backend/libs/pipeline/ports/presence_gate_fakes.py` | new | FakePresenceGate.assess | US-API01-002 | - | `ST-API01-002-BE-07` |
| `backend/libs/pipeline/ports/live_person_port.py` | new | LivePersonPort.consume_challenge; LivePersonPort.check | US-API01-003 | - | `ST-API01-003-BE-01` |
| `backend/libs/pipeline/ports/live_person_fakes.py` | new | FakeLivePerson.check; FakeLivePerson.consume_challenge | US-API01-003 | - | `ST-API01-003-BE-02` |
| `backend/libs/pipeline/ports/policy_reader_port.py` | new | PolicyReaderPort.read; TenantCheckPolicy (threshold, min_threshold, presence_check_on, liveness_check_on, min_photos, standalone_liveness_on, infrared_on, weaker_tier_allowed, candidates_to_device) | US-API01-003 | - | `ST-API01-003-BE-03` |
| `backend/libs/pipeline/ports/policy_fakes.py` | new | DefaultPolicyReader.read | US-API01-003 | - | `ST-API01-003-BE-04` |
| `backend/libs/pipeline/ports/check_log_port.py` | new | CheckLogPort.write; UsageCounterPort.count; CallRow | US-API01-010 | - | `ST-API01-010-BE-01` |
| `backend/libs/pipeline/ports/check_log_fakes.py` | new | LoggingCheckLog.write; NullUsageCounter.count | US-API01-010 | - | `ST-API01-010-BE-02` |
| `backend/config/enrolment.py` | new | EnrolmentSettings (gate profile, field limits, same-ID scope) | US-API01-002 | - | `ST-API01-002-BE-08` |
| `backend/config/models.py` | new | ModelSettings (back-end names, model version) | US-API01-004 | - | `ST-API01-004-BE-05` |
| `backend/libs/pipeline/__init__.py` | extend (empty door today) | __all__ = EnrollmentPipelineService, CaptureStageService, ports | US-API01-002 | - | `ST-API01-002-BE-09` |
| `backend/libs/employees/__init__.py` | extend (empty door today) | __all__ = EnrollmentService, EnrollmentPort, EnrollCommand, EnrollResult | US-API01-004 | - | `ST-API01-004-BE-06` |

Folders `libs/common`, `libs/ml_runtime`, `libs/pipeline`, `libs/employees` and `config/` exist today; they hold only `__init__.py` or `.gitkeep`. The `.gitkeep` of a folder is removed when its first file arrives (rule G5). The detector and the stricter gate are not built here: they belong to EPIC-API-04 behind `PresenceGatePort`.

### 6.1 Enrol route, request, reply and safe errors

Stories: US-API01-001, US-API01-009. The one route `POST /v1/faces/enroll` (contract C-API01-01), its request and reply shapes, the presenter and the safe error and transport rules. A caller sends an ID, a name, a group and photos and gets the reply or a coded refusal.

**File table.** Action: keep = exists and is not changed; extend = exists (checked with `ls`) and gets new content; new = does not exist yet.

| File | Action | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/apps/recognition_api/routers/enrollment/faces_router.py` | extend (stub with prefix /faces today) | faces_router.enroll | US-API01-001 | C-API01-01 | `ST-API01-001-BE-01` |
| `backend/apps/recognition_api/schemas/common/photo_input_schema.py` | new | PhotoInput.check_photos; PhotoInput.check_challenge_id | US-API01-001 | C-API01-01 | `ST-API01-001-BE-02` |
| `backend/apps/recognition_api/schemas/enrollment/enroll_request_schema.py` | new | EnrollRequest.check_text_fields; EnrollRequest.check_metadata; EnrollRequest.to_command | US-API01-001 | C-API01-01 | `ST-API01-001-BE-03` |
| `backend/apps/recognition_api/schemas/enrollment/enroll_response_schema.py` | new | EnrollResponse.from_result; EnrollData; QualityFigures; LivenessResult | US-API01-001 | C-API01-01 | `ST-API01-001-BE-04` |
| `backend/apps/recognition_api/presenters/enroll_response_presenter.py` | new | EnrollResponsePresenter.present | US-API01-001 | C-API01-01 | `ST-API01-001-BE-05` |
| `backend/apps/recognition_api/dependencies/pipeline_dependency.py` | new | pipeline_dependency.get_enrollment_pipeline | US-API01-001 | C-API01-01 | `ST-API01-001-BE-06` |
| `backend/apps/recognition_api/main.py` | extend (create_app raises NotImplementedError today) | main.create_app (mount /v1, add the faces router) | US-API01-001 | C-API01-01 | `ST-API01-001-BE-07` |
| `backend/apps/recognition_api/main.py` | extend (same file, error and transport wiring) | main.create_app (register the standard error handler; refuse plain HTTP) | US-API01-009 | - | `ST-API01-009-BE-01` |
| `backend/apps/recognition_api/schemas/enrollment/test_enroll_request_schema.py` | new | TestEnrollRequest.test_bad_fields_named; TestEnrollRequest.test_frames_2_to_5; TestEnrollRequest.test_hostile_text_is_plain | US-API01-001 | C-API01-01 | `ST-API01-001-BE-08` |
| `backend/apps/recognition_api/presenters/test_enroll_error_mapping.py` | new | TestEnrollErrorMapping.test_unexpected_error_is_503_body | US-API01-009 | - | `ST-API01-009-BE-02` |

**Platform classes reused here** (built by another epic, not rebuilt; the sub-task here is the wiring and the test that proves the control).

| Class and method | Built by (epic and file) | Wired in | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| BaseApiException.to_failure_body | backend/libs/common/errors/base_exception.py (EPIC-SEC-01) | main.create_app handler; every refusal of this route | US-API01-009 | - | `ST-API01-009-BE-03` |
| AppSettings.require_secure_transport | backend/config/ (EPIC-SEC-01, Settings) | main.create_app | US-API01-009 | - | `ST-API01-009-BE-04` |
| LogMaskingService.filter | backend/libs/observability/services/ (EPIC-SEC-01) | main.create_app logging set-up | US-API01-009 | - | `ST-API01-009-BE-05` |
| api_key_dependency.require_api_key | backend/apps/recognition_api/dependencies/ (EPIC-SEC-01) | faces_router.enroll (a failure inside the key check refuses; it never allows) | US-API01-009 | - | `ST-API01-009-BE-06` |

**Steps: faces_router.enroll (US-API01-001, C-API01-01)**

| # | Step | Calls (Class.method) |
|---|---|---|
| 1 | Guards run first: key, tenant, rate limit, body size (platform; section 6.4). | api_key_dependency.require_api_key; tenant_dependency.require_tenant; rate_limit_dependency.require_rate_limit |
| 2 | Reserve the Idempotency-Key when one is sent; return the stored reply when it is a repeat (US-API01-006). | idempotency_dependency.require_idempotency |
| 3 | Validate headers and body. First failure gives 400 with the field name; unknown fields are refused. | EnrollRequest (Pydantic); PhotoInput.check_photos |
| 4 | Build the command from the validated request plus the tenant and key taken from the key. | EnrollRequest.to_command |
| 5 | One service call: gate, live person, embed, store. | EnrollmentPipelineService.enroll |
| 6 | Shape the reply; the headers are added by the middleware; complete the idempotency record. | EnrollResponsePresenter.present; idempotency_dependency.complete_idempotency |

**Steps: Request validation (US-API01-001; AC-SEC-API-01-04, 06)**

| # | Step | Calls (Class.method) |
|---|---|---|
| 1 | Each text field has a type, length and character rule: external_user_id (suggested 1 to 64), full_name (suggested 1 to 200), group_id. Line breaks and control characters are refused or removed. | EnrollRequest.check_text_fields |
| 2 | metadata is a flat object of plain-text values inside a size limit; nothing is evaluated. | EnrollRequest.check_metadata |
| 3 | frames holds 2 to 5 items, or image is present; frames wins when both are sent; a value that is not base64 (for example a web address) is INVALID_IMAGE and is never fetched. | PhotoInput.check_photos |
| 4 | challenge_id has a fixed length and character set. | PhotoInput.check_challenge_id |
| 5 | Unknown field names (for example a tenant name) are refused with 400 naming the field. | EnrollRequest (extra=forbid) |

**Enrolment call, key flow**

```mermaid
sequenceDiagram
    participant C as Caller
    participant R as faces_router.enroll
    participant G as Guards (EPIC-SEC-01)
    participant I as idempotency_dependency
    participant P as EnrollmentPipelineService
    participant K as CaptureStageService
    participant E as EnrollmentService
    participant L as CallRecordService
    C->>R: POST /v1/faces/enroll
    R->>G: key, tenant, rate limit, body size
    G-->>R: tenant and key scope
    R->>I: require_idempotency
    I-->>R: first call
    R->>P: enroll(command)
    P->>K: run(photos, enrol profile)
    K-->>P: best photo, gate figures, live verdict
    P->>E: store(command, template)
    E-->>P: EnrollResult
    P->>L: record(outcome)
    P-->>R: EnrollResult
    R-->>C: 200 enrolled or 422 with reason code
```

### 6.2 Strict photo gate and live-person step

Stories: US-API01-002, US-API01-003. Runs the stricter enrolment gate and the live-person check in order and stops at the first refusal. No template is computed for a refused photo. The gate and the live-person engine are other epics; this slice calls them through ports.

**File table.** Action: keep = exists and is not changed; extend = exists (checked with `ls`) and gets new content; new = does not exist yet.

| File | Action | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/libs/pipeline/services/enrollment_pipeline_service.py` | new | EnrollmentPipelineService.enroll; EnrollmentPipelineService._embed_best | US-API01-002 | C-API01-01 | `ST-API01-002-BE-10` |
| `backend/libs/pipeline/services/capture_stage_service.py` | new | CaptureStageService.run; CaptureStageService._pick_tier; CaptureStageService._gate; CaptureStageService._live | US-API01-002 | C-API01-01 | `ST-API01-002-BE-11` |
| `backend/libs/pipeline/policies/gate_profile_policy.py` | new | GateProfilePolicy.enrol_profile | US-API01-002 | C-API01-01 | `ST-API01-002-BE-12` |
| `backend/libs/pipeline/errors/photo_rejected_exception.py` | new | PhotoRejectedException.__init__ | US-API01-002 | C-API01-01 | `ST-API01-002-BE-13` |
| `backend/libs/pipeline/policies/enrol_requirement_policy.py` | new | EnrolRequirementPolicy.effective | US-API01-003 | C-API01-01 | `ST-API01-003-BE-05` |
| `backend/libs/pipeline/services/test_capture_stage_service.py` | new | TestCaptureStage.test_first_refusal_stops; TestCaptureStage.test_no_template_for_refusal; TestCaptureStage.test_stricter_than_check; TestCaptureStage.test_unreadable_image | US-API01-002 | - | `ST-API01-002-BE-14` |
| `backend/libs/pipeline/policies/test_enrol_requirement_policy.py` | new | TestEnrolRequirement.test_caller_cannot_loosen; TestEnrolRequirement.test_caller_can_tighten | US-API01-003 | - | `ST-API01-003-BE-06` |

**Steps: CaptureStageService.run (US-API01-002 and 003)**

| # | Step | Calls (Class.method) |
|---|---|---|
| 1 | If a challenge_id was sent, consume it once; unknown, expired, used or another tenant's challenge is INVALID_OR_REPLAYED_CHALLENGE and nothing else runs. | LivePersonPort.consume_challenge |
| 2 | Decode every photo in memory. An unreadable or wrong-type image is INVALID_IMAGE. The images are never written. | ImageDecoderPort.decode |
| 3 | Choose the tier from the input: frames (burst), image (single photo), ir_image added. | CaptureStageService._pick_tier |
| 4 | Run the gate with the enrolment profile: face height at least 20 percent and 80 pixels, sharpness 45, brightness 38 to 225, second face under 20 percent of the main face, centre and head pose. Return the first failing code with message and hint. | GateProfilePolicy.enrol_profile; PresenceGatePort.assess |
| 5 | Pick the best photo by the gate figures (the gate returns its index). | GateVerdict.best |
| 6 | Run the live-person check for the tier. A failed infrared check overrides a pass. A spoof returns its code and stops. | LivePersonPort.check |
| 7 | Return the best photo, the gate figures and the live verdict. Nothing is stored here. | CaptureResult |

**Steps: EnrolRequirementPolicy.effective (AC-SEC-API-01-14, blue)**

| # | Step | Calls (Class.method) |
|---|---|---|
| 1 | Read the tenant policy: live-person on or off and the minimum number of photos. | PolicyReaderPort.read |
| 2 | Take the caller's require_liveness. The result is on when the tenant says on, or when the caller says on. | EnrolRequirementPolicy.effective |
| 3 | A caller that sends fewer photos than the tenant minimum is refused with 400 naming frames; nothing loosens a check. | EnrolRequirementPolicy.effective |

**Steps: EnrollmentPipelineService.enroll (stays under 30 lines)**

| # | Step | Calls (Class.method) |
|---|---|---|
| 1 | Read the effective requirement. | EnrolRequirementPolicy.effective |
| 2 | Run the capture stage; a refusal raises PhotoRejectedException or the live-person refusal and ends the call. | CaptureStageService.run |
| 3 | Embed the best photo with the current model; record the model version. | FaceEmbedderPort.embed |
| 4 | Store employee and template in one unit of work. | EnrollmentService.store |
| 5 | Record the call (also on a refusal) and return. | CallRecordService.record |

**Stand-in rule (TBD-API01-01).** Until EPIC-API-04 and EPIC-API-03 are built, `pipeline_dependency.get_enrollment_pipeline` binds `FakePresenceGate` and `FakeLivePerson` when the setting `PIPELINE_STAND_INS=true` (development and test only; the production profile refuses to start with it on). Both fakes mark the reply data `stand_in: true` so a stand-in result is never mistaken for a real check.

### 6.3 Template storage and all-or-nothing replace

Stories: US-API01-004, US-API01-005. Stores employee and template together, replaces an existing face in one unit of work, and keeps only the template (never the photo). Tables are tenant-owned and locked by the tenant filter plus row-level security.

**File table.** Action: keep = exists and is not changed; extend = exists (checked with `ls`) and gets new content; new = does not exist yet.

| File | Action | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/libs/employees/models/employee_model.py` | new | EmployeeModel (table employees) | US-API01-005 | - | `ST-API01-005-BE-01` |
| `backend/libs/employees/models/face_template_model.py` | new | FaceTemplateModel (table face_templates, vector(512), is_current) | US-API01-004 | - | `ST-API01-004-BE-07` |
| `backend/libs/employees/repositories/employee/contract.py` | new | EmployeeRepository.get_for_update; EmployeeRepository.create; EmployeeRepository.update_details | US-API01-005 | - | `ST-API01-005-BE-02` |
| `backend/libs/employees/repositories/employee/database.py` | new | DatabaseEmployeeRepository.get_for_update; DatabaseEmployeeRepository.create; DatabaseEmployeeRepository.update_details | US-API01-005 | - | `ST-API01-005-BE-03` |
| `backend/libs/employees/repositories/employee/__init__.py` | new | door of the employee repository | US-API01-005 | - | `ST-API01-005-BE-04` |
| `backend/libs/employees/repositories/face_template/contract.py` | new | FaceTemplateRepository.retire_current; FaceTemplateRepository.add_current | US-API01-004 | - | `ST-API01-004-BE-08` |
| `backend/libs/employees/repositories/face_template/database.py` | new | DatabaseFaceTemplateRepository.retire_current; DatabaseFaceTemplateRepository.add_current | US-API01-004 | - | `ST-API01-004-BE-09` |
| `backend/libs/employees/repositories/face_template/__init__.py` | new | door of the template repository | US-API01-004 | - | `ST-API01-004-BE-10` |
| `backend/libs/employees/ports/enrollment_port.py` | new | EnrollmentPort.store; EnrollCommand; EnrollResult | US-API01-005 | C-API01-01 | `ST-API01-005-BE-05` |
| `backend/libs/employees/services/enrollment_service.py` | new | EnrollmentService.store; EnrollmentService._upsert_employee; EnrollmentService._replace_template | US-API01-005 | C-API01-01 | `ST-API01-005-BE-06` |
| `backend/libs/employees/errors/duplicate_employee_exception.py` | new | DuplicateEmployeeException.__init__ | US-API01-005 | - | `ST-API01-005-BE-07` |
| `backend/libs/employees/errors/employee_deactivated_exception.py` | new | EmployeeDeactivatedException.__init__ | US-API01-005 | - | `ST-API01-005-BE-08` |
| `backend/migrations/versions/0004_biometrics.py` | new (versions folder holds .gitkeep today) | upgrade; downgrade (employees, face_templates, partial unique index on is_current, HNSW cosine index m 16 ef_construction 64) | US-API01-004 | - | `ST-API01-004-BE-11` |
| `backend/libs/employees/repositories/face_template/test_face_template_repository.py` | new | TestFaceTemplateRepository.test_one_current_per_employee; TestFaceTemplateRepository.test_no_photo_column | US-API01-004 | - | `ST-API01-004-BE-12` |
| `backend/libs/employees/services/test_enrollment_service.py` | new | TestEnrollmentService.test_replace_swaps_template; TestEnrollmentService.test_rollback_on_failure; TestEnrollmentService.test_refusal_leaves_old_face | US-API01-005 | - | `ST-API01-005-BE-09` |

**Platform classes reused here** (built by another epic, not rebuilt; the sub-task here is the wiring and the test that proves the control).

| Class and method | Built by (epic and file) | Wired in | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| UnitOfWork.run | backend/libs/database/services/ (EPIC-SEC-01, repeat-protection and unit-of-work helpers; name suggested) | EnrollmentService.store | US-API01-005 | - | `ST-API01-005-BE-10` |

**Steps: EnrollmentService.store (US-API01-004 and 005)**

| # | Step | Calls (Class.method) |
|---|---|---|
| 1 | Open a unit of work bound to the tenant of the key (sets `app.tenant_id` for row-level security). | UnitOfWork.run |
| 2 | Read the employee by (tenant, group_id, external_user_id) with a row lock. | EmployeeRepository.get_for_update |
| 3 | If found and deactivated: refuse (stand-in for TBD-API01-03). If found: update name and details. If missing: create. | EnrollmentService._upsert_employee |
| 4 | Mark the old template not current; write the new template as current with model version and quality figures. | EnrollmentService._replace_template |
| 5 | Commit. On any failure roll back both rows and raise a 503 error; on a refused photo this method is never reached, so the old face stays. | UnitOfWork.run |
| 6 | Return the template version and whether the employee was created or replaced. Images are not an input of this class. | EnrollResult |

**Replace in one unit of work**

```mermaid
sequenceDiagram
    participant S as EnrollmentService
    participant U as UnitOfWork
    participant E as EmployeeRepository
    participant T as FaceTemplateRepository
    S->>U: run(tenant)
    U->>E: get_for_update(tenant, group, id)
    E-->>S: employee or none
    S->>E: create or update_details
    S->>T: retire_current(employee)
    S->>T: add_current(employee, vector, version)
    alt any step fails
        U-->>S: rollback, 503
    else all steps pass
        U-->>S: commit
    end
```

**Why the rows are safe.** `employees` has a unique key (tenant_id, group_id, external_user_id); `face_templates` has a partial unique index that allows one `is_current` row per employee. Two calls for the same new ID collide on the unique key; the loser re-reads and replaces (AC-SEC-API-01-15). Row-level security policies for both tables are written in the security migration (`0006`, EPIC-SEC-01); a test here fails if they are missing.

### 6.4 Safe retry, access and limits

Stories: US-API01-006, US-API01-007, US-API01-008, US-API01-012. A repeated call has no second effect. The key, scope, tenant, size and rate checks come from the platform and are wired here. A test key works in the sandbox.

**File table.** Action: keep = exists and is not changed; extend = exists (checked with `ls`) and gets new content; new = does not exist yet.

| File | Action | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/apps/recognition_api/dependencies/idempotency_dependency.py` | new | idempotency_dependency.require_idempotency; idempotency_dependency.complete_idempotency | US-API01-006 | C-API01-01 | `ST-API01-006-BE-01` |
| `backend/apps/recognition_api/dependencies/test_idempotency_dependency.py` | new | TestIdempotency.test_repeat_returns_first_result; TestIdempotency.test_same_key_other_body_is_400 | US-API01-006 | - | `ST-API01-006-BE-02` |
| `backend/apps/recognition_api/dependencies/test_enroll_guard_order.py` | new | TestGuardOrder.test_key_before_body_before_images | US-API01-007 | - | `ST-API01-007-BE-01` |
| `backend/apps/recognition_api/middleware/test_enroll_limits.py` | new | TestEnrollLimits.test_oversize_413_before_read | US-API01-008 | - | `ST-API01-008-BE-01` |
| `backend/tests/api/test_enroll_sandbox.py` | new | TestEnrollSandbox.test_test_key_stays_in_sandbox | US-API01-012 | C-API01-01 | `ST-API01-012-BE-01` |

**Platform classes reused here** (built by another epic, not rebuilt; the sub-task here is the wiring and the test that proves the control).

| Class and method | Built by (epic and file) | Wired in | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| IdempotencyStoreService.reserve | backend/libs/cache/services/idempotency_store_service.py (EPIC-SEC-01, repeat-protection helper; name suggested) | idempotency_dependency.require_idempotency | US-API01-006 | - | `ST-API01-006-BE-03` |
| ApiKeyAuthenticationService.authenticate | backend/libs/access/services/api_key_authentication_service.py (EPIC-SEC-01) | api_key_dependency.require_api_key on faces_router.enroll | US-API01-007 | C-API01-01 | `ST-API01-007-BE-02` |
| RolePermissionPolicy.allow_key_scope | backend/libs/access/policies/ (EPIC-SEC-01; method suggested) | api_key_dependency.require_api_key(scope=enroll) | US-API01-007 | C-API01-01 | `ST-API01-007-BE-03` |
| TenantScopeService.scope_for_key | backend/libs/access/services/tenant_scope_service.py (EPIC-SEC-01) | tenant_dependency.require_tenant (also refuses TENANT_SUSPENDED) | US-API01-007 | C-API01-01 | `ST-API01-007-BE-04` |
| RateLimitService.check_failed_auth | backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01; method suggested) | api_key_dependency.require_api_key (failed-key counter and the 5-minute alert) | US-API01-007 | - | `ST-API01-007-BE-05` |
| AuditService.record_security_event | backend/libs/audit/services/audit_service.py (EPIC-SEC-01; method suggested) | api_key_dependency.require_api_key (401 and 403 are logged) | US-API01-007 | - | `ST-API01-007-BE-06` |
| RateLimitService.check_rate | backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01) | rate_limit_dependency.require_rate_limit (per-minute limit and monthly allowance) | US-API01-008 | - | `ST-API01-008-BE-02` |
| BodySizeMiddleware.dispatch | backend/apps/recognition_api/middleware/body_size_middleware.py (EPIC-SEC-01) | main.create_app (413 before the body is read) | US-API01-008 | - | `ST-API01-008-BE-03` |
| ImageCheckService.check_image | backend/libs/ml_runtime/ (EPIC-SEC-01, Image check; extends the proof-of-concept check) | OpenCvImageDecoderService.decode (type by content, 12 MB, damaged) | US-API01-008 | - | `ST-API01-008-BE-04` |
| RequestIdMiddleware.dispatch | backend/apps/recognition_api/middleware/request_id_middleware.py (EPIC-SEC-01) | main.create_app (X-Request-Id and X-RateLimit headers) | US-API01-008 | - | `ST-API01-008-BE-05` |
| TenantScopeService.scope_for_key | backend/libs/access/services/tenant_scope_service.py (EPIC-SEC-01; sandbox branch by key prefix sk_test_) | tenant_dependency.require_tenant | US-API01-012 | - | `ST-API01-012-BE-02` |

**Steps: idempotency_dependency (US-API01-006)**

| # | Step | Calls (Class.method) |
|---|---|---|
| 1 | Read Idempotency-Key. When absent, run the call normally. | idempotency_dependency.require_idempotency |
| 2 | Take the key with set-if-absent, bound to the tenant and a hash of the body. | IdempotencyStoreService.reserve |
| 3 | If the key exists and is done, return the stored reply with the first request ID. If it is in progress, wait a short time for it, then return its outcome. | IdempotencyStoreService.reserve |
| 4 | If the key exists with another body hash: 400 {blue}(suggested){/blue}. | idempotency_dependency.require_idempotency |
| 5 | After the call, store the reply (success or refusal) with its lifetime {blue}(suggested 24 hours){/blue}. | idempotency_dependency.complete_idempotency |
| 6 | Two different keys for the same new ID are still safe: the row lock and the unique key give one employee. | EmployeeRepository.get_for_update |

**Order of the guards on the enrol route**

```mermaid
flowchart LR
    A[Request] --> B[BodySizeMiddleware: 413]
    B --> C[RequestIdMiddleware]
    C --> D[api_key_dependency: 401 or 403]
    D --> E[tenant_dependency: tenant from key, TENANT_SUSPENDED]
    E --> F[rate_limit_dependency: 429 or ALLOWANCE_EXCEEDED]
    F --> G[idempotency_dependency]
    G --> H[Schema check: 400]
    H --> I[EnrollmentPipelineService]
```

### 6.5 One log row per call and start-up checks

Stories: US-API01-010, US-API01-011. Every call (accepted, refused or failed) leaves one log row without image or template. The service refuses to become ready with a tampered model or a risky dependency.

**File table.** Action: keep = exists and is not changed; extend = exists (checked with `ls`) and gets new content; new = does not exist yet.

| File | Action | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/libs/pipeline/services/call_record_service.py` | new | CallRecordService.record; CallRecordService.replacement_details; CallRecordService._build_row | US-API01-010 | C-API01-01 | `ST-API01-010-BE-03` |
| `backend/apps/recognition_api/main.py` | extend (same file, start-up check) | main.create_app (call ModelIntegrityService.verify_all before ready) | US-API01-011 | - | `ST-API01-011-BE-01` |
| `backend/tests/security/test_enroll_startup_integrity.py` | new | TestStartupIntegrity.test_tampered_model_not_ready | US-API01-011 | - | `ST-API01-011-BE-02` |

**Platform classes reused here** (built by another epic, not rebuilt; the sub-task here is the wiring and the test that proves the control).

| Class and method | Built by (epic and file) | Wired in | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| CheckLogService.write | backend/libs/audit/services/check_log_service.py (EPIC-TEN-07, with AuditService of EPIC-SEC-01); stand-in LoggingCheckLog | CallRecordService.record through CheckLogPort | US-API01-010 | - | `ST-API01-010-BE-04` |
| ModelIntegrityService.verify_all | backend/libs/ml_runtime/ (EPIC-SEC-01, model fetch and integrity check; name suggested) | main.create_app start-up and the readiness probe | US-API01-011 | - | `ST-API01-011-BE-03` |
| PipelineGates.dependency_audit | build pipeline gate of `make check` (EPIC-SEC-01; name suggested) | the build; stops on a critical or high finding that has a fix | US-API01-011 | - | `ST-API01-011-BE-04` |

**Steps: CallRecordService.record (US-API01-010)**

| # | Step | Calls (Class.method) |
|---|---|---|
| 1 | Collect the outcome, reason code, stage timings and the request ID while the call runs. | CallRecordService._build_row |
| 2 | Build one row: time, tenant, key prefix, group, outcome, reason code, request ID, timings. No image, no template, no employee name. | CallRecordService._build_row |
| 3 | When a face was replaced, add the old and new template version numbers (not the template). | CallRecordService.replacement_details |
| 4 | Write the row through the port. A write failure is raised to the operations list and is not hidden. | CheckLogPort.write |
| 5 | Enrolment is not counted against the check allowance until Q-014 is answered; the usage port is called with count off. | UsageCounterPort.count |

### 6.6 Tests: end-to-end, security and quality set

Stories: US-API01-001, US-API01-013, US-API01-014, US-API01-015. The contract test and journeys, the key and tenant tests, and the quality and timing runs on the ABC picture set. Test files sit where the structure puts them (rule G7).

**File table.** Action: keep = exists and is not changed; extend = exists (checked with `ls`) and gets new content; new = does not exist yet.

| File | Action | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/tests/api/test_enroll_contract.py` | new | TestEnrollContract.test_reply_matches_openapi (one case per story) | US-API01-001 | C-API01-01 | `ST-API01-001-BE-09` |
| `backend/tests/api/test_enroll.py` | new | TestEnrollApi (good photo, burst, single, infrared, replace, refusals, retry) | US-API01-013 | C-API01-01 | `ST-API01-013-IN-01` |
| `backend/tests/e2e/test_enroll_verify_list_journey.py` | new | TestEnrollJourney.test_enrol_then_verify_then_list | US-API01-013 | C-API01-01 | `ST-API01-013-IN-02` |
| `backend/tests/security/test_tenant_boundary_enroll.py` | new | TestTenantBoundaryEnroll (two tenants, same face, RLS check) | US-API01-014 | C-API01-01 | `ST-API01-014-IN-01` |
| `backend/tests/security/test_enroll_input_security.py` | new | TestEnrollInputSecurity (hostile text, oversize, URL, replay, race) | US-API01-014 | C-API01-01 | `ST-API01-014-IN-02` |
| `backend/tests/accuracy/test_enrollment_quality_set.py` | new | TestEnrollmentQualitySet.test_codes_on_labelled_pictures | US-API01-015 | C-API01-01 | `ST-API01-015-IN-01` |
| `backend/tests/load/enroll_load_test.py` | new | EnrollLoadScript.run (1,000 requests; mean, p50, p95, p99, stage times) | US-API01-015 | C-API01-01 | `ST-API01-015-IN-02` |
| `backend/tests/data/datasets.json` | extend (exists; sets are accounts, tenants, states, masters, employees, check-log, evaluations, volumes) | add set enrollment-quality (labelled pictures list; made-up people) | US-API01-015 | - | `ST-API01-015-IN-03` |
| `backend/pyproject.toml` | extend (exists; dev group has pytest, ruff, mypy, httpx) | add load-test tool to the dev group; lock file refreshed | US-API01-015 | - | `ST-API01-015-IN-04` |

Folders `backend/tests/api`, `e2e`, `security`, `accuracy` and `load` exist and hold only `.gitkeep`; it is removed with the first file. `tests/data/seed_test_data.py` exists and is kept unchanged (its `employees` set is reused to prepare the two-tenant data).

## 7. Contract ownership

One owner per contract. The request and reply tables are not repeated: they are in `stories.json` and in the epic (API contract pages).

| Contract | Route | Owner story | Stories that use it | Owner epic |
|---|---|---|---|---|
| C-API01-01 | POST /v1/faces/enroll | US-API01-001 | US-API01-002, US-API01-003, US-API01-004, US-API01-005, US-API01-006, US-API01-007, US-API01-008, US-API01-009, US-API01-010, US-API01-012, US-API01-013, US-API01-014, US-API01-015 | Owner: EPIC-API-01 |
| C-API03-02 | POST /v1/sessions/challenge | US-API03-006 | US-API01-003 (sends challenge_id) | Owned by EPIC-API-03; stand-in until it exists |

Used but not owned: C-API03-02 (challenge, owned by EPIC-API-03 US-API03-006). Stand-in until it exists: `FakeLivePerson.consume_challenge`, which accepts a challenge_id of the form `test-ok` only.

## 7a. Security controls (OWASP control table)

The secure coding baseline names the controls; the code letters A01 to A10 are an internal tag. One row per control. A row marked Reuse names the platform class of EPIC-SEC-01 (or the class of the epic that built it) and the sub-task here that wires and proves it. A class marked suggested has a method name that EPIC-SEC-01's LLD may change. {blue}CR-baseline{/blue} marks are kept from the epic.

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | A key with no scope for this route is refused 403; the scope is checked on the route itself, not by the caller's software | US-API01-007; C-API01-01 | RolePermissionPolicy.allow_key_scope | ST-API01-007-BE-03 | AC-SEC-API-01-02 | Reuse RolePermissionPolicy (EPIC-SEC-01) |
| A01 | No key, unknown key, revoked key or only a console cookie is refused with the same 401 body | US-API01-007; C-API01-01 | ApiKeyAuthenticationService.authenticate | ST-API01-007-BE-02 | AC-SEC-API-01-01 | Reuse ApiKeyAuthenticationService (EPIC-SEC-01) |
| A01 | The tenant is taken from the key only; a tenant name or foreign group in the body is refused or finds nothing | US-API01-007; C-API01-01 | TenantScopeService.scope_for_key | ST-API01-007-BE-04 | AC-SEC-API-01-03 | Reuse TenantScopeService (EPIC-SEC-01) |
| A01 | Tenant filter in every query plus row-level security as the second lock; two-tenant tests prove a template of tenant B is never read or replaced | US-API01-004; C-API01-01 | DatabaseFaceTemplateRepository.add_current | ST-API01-004-BE-09 | AC-SEC-API-01-16 | New (follows Repositories of EPIC-SEC-01) |
| A01 | {blue}The server decides the liveness requirement; the caller's flag can only make checks stricter{/blue} | US-API01-003; C-API01-01 | EnrolRequirementPolicy.effective | ST-API01-003-BE-05 | AC-SEC-API-01-14 | New |
| A02 | No template, vector, photo or key secret in any reply; the presenter builds the reply from named fields only | US-API01-004; C-API01-01 | EnrollResponsePresenter.present | ST-API01-001-BE-05 | AC-SEC-API-01-08 | New (follows Presenters of EPIC-SEC-01) |
| A02 | Plain HTTP is refused or redirected before any image is read; database, cache and outside links use secure transport | US-API01-009; C-API01-01 | AppSettings.require_secure_transport | ST-API01-009-BE-04 | AC-SEC-API-01-09 | Reuse AppSettings (EPIC-SEC-01) |
| A03 | Every field has type, length, format and range; hostile text is kept as plain text; unknown fields are refused | US-API01-001; C-API01-01 | EnrollRequest.check_text_fields | ST-API01-001-BE-03 | AC-SEC-API-01-04 | New (builds on Request schemas of EPIC-SEC-01) |
| A03 | An image is accepted only by content (JPEG, PNG, WebP), within 12 MB and undamaged; INVALID_IMAGE otherwise; nothing is written to disk | US-API01-008; C-API01-01 | ImageCheckService.check_image | ST-API01-008-BE-04 | AC-SEC-API-01-05 | Reuse ImageCheckService (EPIC-SEC-01) |
| A04 | Request over 50 MB compressed is refused 413 before the body is read | US-API01-008; C-API01-01 | BodySizeMiddleware.dispatch | ST-API01-008-BE-03 | AC-SEC-API-01-05 | Reuse BodySizeMiddleware (EPIC-SEC-01) |
| A04 | 600 requests a minute per key by default (429 with Retry-After); used-up allowance gives ALLOWANCE_EXCEEDED; no image work is done | US-API01-008; C-API01-01 | RateLimitService.check_rate | ST-API01-008-BE-02 | AC-SEC-API-01-07 | Reuse RateLimitService (EPIC-SEC-01) |
| A04 | Employee and template are written together or not at all; a refused photo leaves the old face | US-API01-005; C-API01-01 | EnrollmentService.store | ST-API01-005-BE-06 | AC-SEC-API-01-11 | New (uses UnitOfWork of EPIC-SEC-01) |
| A04 | A repeated Idempotency-Key returns the first result; two calls for the same new ID create one employee (key claim plus row lock) | US-API01-006; C-API01-01 | IdempotencyStoreService.reserve | ST-API01-006-BE-03 | AC-SEC-API-01-15 | Reuse IdempotencyStoreService (EPIC-SEC-01) |
| A04 | {blue}A caller cannot switch a check off or send fewer photos than the tenant policy needs{/blue} | US-API01-003; C-API01-01 | EnrolRequirementPolicy.effective | ST-API01-003-BE-05 | AC-SEC-API-01-14 | New |
| A05 | One standard failure body; no stack, query, path or library name in a reply, error or trace | US-API01-009; C-API01-01 | BaseApiException.to_failure_body | ST-API01-009-BE-03 | AC-SEC-API-01-08 | Reuse BaseApiException (EPIC-SEC-01) |
| A05 | An error inside the key, scope or cache check refuses or answers 503; it never allows the call | US-API01-009; C-API01-01 | api_key_dependency.require_api_key | ST-API01-009-BE-06 | AC-SEC-API-01-11 | Reuse api_key_dependency (EPIC-SEC-01) |
| A06 | The build stops on a critical or high dependency finding that has a fix | US-API01-011 | PipelineGates.dependency_audit | ST-API01-011-BE-04 | AC-SEC-API-01-13 | Reuse Pipeline gates (EPIC-SEC-01) |
| A07 | Unknown, revoked and malformed keys get one identical reply; a revoked key is refused within 60 seconds; repeated wrong keys are limited and alerted | US-API01-007; C-API01-01 | RateLimitService.check_failed_auth | ST-API01-007-BE-05 | AC-SEC-API-01-12 | Reuse RateLimitService (EPIC-SEC-01) |
| A07 | Key lookup compares a hash in constant time; the reply never says whether the key id exists | US-API01-007; C-API01-01 | ApiKeyAuthenticationService.authenticate | ST-API01-007-BE-02 | AC-SEC-API-01-01 | Reuse ApiKeyAuthenticationService (EPIC-SEC-01) |
| A08 | Model files are checked against their recorded checksum at start-up; a mismatch keeps the service not ready | US-API01-011 | ModelIntegrityService.verify_all | ST-API01-011-BE-03 | AC-SEC-API-01-13 | Reuse ModelIntegrityService (EPIC-SEC-01) |
| A09 | One unchangeable log row per call, accepted, refused or failed, with no image or template | US-API01-010; C-API01-01 | CallRecordService.record | ST-API01-010-BE-03 | AC-SEC-API-01-10 | New (writes through CheckLogService of EPIC-TEN-07) |
| A09 | {blue}A replaced face is logged with the old and new template version (no template content){/blue} | US-API01-010; C-API01-01 | CallRecordService.replacement_details | ST-API01-010-BE-03 | AC-SEC-API-01-17 | New |
| A09 | Refused keys and scopes are written to the security log and counted for the alert | US-API01-007; C-API01-01 | AuditService.record_security_event | ST-API01-007-BE-06 | AC-SEC-API-01-12 | Reuse AuditService (EPIC-SEC-01) |
| A10 | A web address where an image is expected is refused INVALID_IMAGE; the server has no code that fetches an image address | US-API01-001; C-API01-01 | PhotoInput.check_photos | ST-API01-001-BE-02 | AC-SEC-API-01-06 | New (shared by EPIC-API-02 and EPIC-API-03) |

## 8. Integration and Dependencies

### 8.1 What this epic needs from others

| Need | From (epic) | Status | Used where | How reached (port) | Stand-in until it exists |
|---|---|---|---|---|---|
| Key, tenant, scope, rate and size guards; base exception; log filter; settings | EPIC-SEC-01 | INTERNAL-CONFIRMED | faces_router, main | plain functions and classes of the platform | Test doubles in `backend/tests/api/conftest.py` until built |
| Presence gate with the enrolment profile | EPIC-API-04 | INTERNAL-TBD-Future | CaptureStageService._gate | `PresenceGatePort.assess` | `FakePresenceGate` (one good centred face, `stand_in: true`) |
| Live-person check and challenge consume | EPIC-API-03 | INTERNAL-TBD-Future | CaptureStageService._live | `LivePersonPort.check`, `.consume_challenge` | `FakeLivePerson` (live; challenge `test-ok`) |
| Tenant policy (liveness on or off, minimum photos) | EPIC-TEN-06 | INTERNAL-TBD-Future | EnrolRequirementPolicy | `PolicyReaderPort.read` | `DefaultPolicyReader` (platform defaults: checks on) |
| Check log writer and usage counter | EPIC-TEN-07, EPIC-TEN-08 | INTERNAL-TBD-Future | CallRecordService | `CheckLogPort.write`, `UsageCounterPort.count` | `LoggingCheckLog` (structured line, no image); `NullUsageCounter` |
| Same ID in another group and deactivated employee rules | Product decision | INTERNAL-TBD-Future | EnrollmentService._upsert_employee | setting `same_id_scope` and `deactivated_policy` | Assumed: one employee per (tenant, group, ID); a deactivated employee is refused |
| Sandbox tenant and test keys | Not covered by an epic yet | INTERNAL-TBD-Future | tenant_dependency | `TenantScopeService.scope_for_key` sandbox branch | A test key is bound to a tenant flagged as sandbox; same code path |
| Rejection-code list and REST conventions | EPIC-API-05 | INTERNAL-TBD-Future (not a story TBD) | RejectionReplyPolicy | `RejectionCode`, `RejectionReplyPolicy.reply_for` | The Annex D D.5 list, written here |
| Groups, tenants, keys, limits | EPIC-TEN-04, EPIC-PLT-01, EPIC-TEN-05, EPIC-PLT-02 | INTERNAL-CONFIRMED | guards and group check | tables of those epics | Seed data of `seed_test_data.py` |
| PostgreSQL 16 with pgvector, Redis | Platform | INTERNAL-CONFIRMED | repositories, idempotency | SQLAlchemy 2 async; Redis client in libs/cache | docker-compose of the repository |

### 8.2 TBD-Future references of the stories

| TBD id | What is waiting | Port (named interface) | Stand-in | Resolution trigger |
|---|---|---|---|---|
| TBD-API01-01 | Live-person (EPIC-API-03) and presence gate (EPIC-API-04) | `LivePersonPort`, `PresenceGatePort` in `libs/pipeline/ports` | `FakeLivePerson`, `FakePresenceGate`; tenant policy by `DefaultPolicyReader` | Those epics reach their LLD or build |
| TBD-API01-02 | Check log and usage (EPIC-TEN-07, EPIC-TEN-08); Q-014 | `CheckLogPort.write`, `UsageCounterPort.count` | `LoggingCheckLog`, `NullUsageCounter` | Q-014 answered |
| TBD-API01-03 | Same ID in another group; deactivated employee (Appendix B 2 and 10) | settings `same_id_scope`, `deactivated_policy` read by `EnrollmentService` | Update inside the group; refuse the deactivated employee | Product owner decides |
| TBD-API01-04 | Sandbox tenant and test keys (FR-033 is blue) | `TenantScopeService.scope_for_key` sandbox branch | A test key bound to a flagged tenant; allowance not counted | FR-033 confirmed |

### 8.3 What other epics need from this one

| Epic | Needs | Given by (class or file) |
|---|---|---|
| EPIC-API-02, EPIC-API-03 | Pipeline ports and stand-ins, `CaptureStageService`, `PhotoInput`, `RejectionCode` and reply policy, decoder and embedder ports, `pipeline_dependency`, `CallRecordService` | libs/pipeline, libs/common, libs/ml_runtime, apps/recognition_api |
| EPIC-API-02 | Stored templates and the `employees` and `face_templates` tables | libs/employees models, migration 0004 |
| EPIC-TEN-02 | Employees created by this call (with metadata) | `employees` table |
| EPIC-TEN-03 | The same gate and pipeline for console upload | `EnrollmentPipelineService.enroll` |
| EPIC-TEN-07 | Log rows of every call | `CallRecordService.record`, `CheckLogPort` |
| EPIC-API-07 | Tables to delete from; no photo exists to delete | employees, face_templates |
| EPIC-API-09 | Quality set and load script | tests/accuracy, tests/load |

### 8.4 Risks

| # | Risk | Effect | Mitigation in this design |
|---|---|---|---|
| 1 | A stand-in gate or live-person check reaches production | Spoofed or poor photos are enrolled | `PIPELINE_STAND_INS` is refused by the production profile; replies carry `stand_in: true` |
| 2 | pgvector HNSW index on 512 numbers grows large and slows writes | Slow enrolment | Index built in the migration; load script measures the write time (US-API01-015) |
| 3 | POC code is not in this repository | Rework | Move the POC logic in library by library with tests; location to confirm (DQ-05) |
| 4 | Model licence and the digital HR photo spoof refusal | Genuine photos refused | Open points 11 (epic) and the quality set |
| 5 | Sequence of builds: EPIC-SEC-01 is late | No guards | Test doubles in conftest; route is not exposed without the guards |

## 9. Build order

By dependency, not by story number. Sprint allocation comes at sprint planning.

| Step | Build | Stories | Depends on | Why here |
|---|---|---|---|---|
| 1 | EPIC-SEC-01 platform classes (guards, base exception, settings) | - | - | Every route needs them |
| 2 | Foundation 6.0: enums, settings, ports, fakes, decoder and embedder, factory | 002, 003, 004, 010 | 1 | Ports first so later steps compile and test with stand-ins |
| 3 | Tables and repositories, migration 0004, `EnrollmentService` | 004, 005 | 2 | Domain core; testable without HTTP |
| 4 | Capture stage and enrollment pipeline | 002, 003 | 2, 3 | Joins the ports to the service |
| 5 | Route, schemas, presenter, error wiring | 001, 009 | 4 | Thin layer on a working pipeline |
| 6 | Idempotency, guards wiring, limits, sandbox | 006, 007, 008, 012 | 5 | Wraps the route |
| 7 | Call record, start-up checks | 010, 011 | 5 | Needs the finished flow |
| 8 | Tests: contract, journeys, security, quality set, load | 013, 014, 015 | 6, 7 | Proves the rest |
| 9 | Replace stand-ins as EPIC-API-03, API-04, TEN-06, TEN-07 and TEN-08 land | - | other epics | No change in this epic's code except the binding in `pipeline_dependency` |

## 10. Test plan summary

Counts are taken from the test plan of each story in `STORIES-EPIC-API-01-Enrolment-API-v0.1.html`. The S cases also prove the rows of section 7a. Back-end tests are pytest (letter J kept for unit tests); there is no screen, so there are no UX cases and no Vitest or Playwright browser cases.

| Type | Kind | Cases (from stories) | Where it lives |
|---|---|---|---|
| J | Unit (pytest, beside the code) | 19 | `backend/libs/**/test_*.py`, `backend/apps/**/test_*.py` |
| P | API (pytest and httpx against the app) | 25 | `backend/tests/api/` |
| E | End-to-end journey (see open point on Playwright) | 6 | `backend/tests/e2e/` |
| C | Contract (reply against the OpenAPI file) | 14 | `backend/tests/api/` (contract module) |
| S | Security (OWASP tags in 7a, tenant and key boundary) | 24 | `backend/tests/security/` |
| Total |  | 88 |  |

**Cases per story.**

| Story | J | P | E | C | S | Total |
|---|---|---|---|---|---|---|
| US-API01-001 | 3 | 3 | 0 | 1 | 2 | 9 |
| US-API01-002 | 4 | 4 | 0 | 1 | 0 | 9 |
| US-API01-003 | 2 | 2 | 0 | 1 | 1 | 6 |
| US-API01-004 | 2 | 2 | 0 | 1 | 2 | 7 |
| US-API01-005 | 3 | 3 | 0 | 1 | 1 | 8 |
| US-API01-006 | 1 | 1 | 0 | 1 | 1 | 4 |
| US-API01-007 | 1 | 1 | 0 | 1 | 4 | 7 |
| US-API01-008 | 1 | 1 | 0 | 1 | 2 | 5 |
| US-API01-009 | 1 | 1 | 0 | 1 | 3 | 6 |
| US-API01-010 | 0 | 0 | 0 | 1 | 2 | 3 |
| US-API01-011 | 0 | 0 | 0 | 0 | 1 | 1 |
| US-API01-012 | 1 | 1 | 0 | 1 | 0 | 3 |
| US-API01-013 | 0 | 2 | 2 | 1 | 0 | 5 |
| US-API01-014 | 0 | 0 | 0 | 1 | 5 | 6 |
| US-API01-015 | 0 | 4 | 4 | 1 | 0 | 9 |

S cases come from the story test plans and cover the codes in section 7a. The dedicated OWASP, negative-case and performance suites (letters O, N, F) are listed by name when their skills exist; the load run of US-API01-015 is the first use of F. Journeys: workflow W5 (enrol an employee through the API). There are no WF- or IT- ids in the stories of this epic.

## 11. Open points

Each point has a suggested answer in blue. The first group is Appendix B of the epic (numbers kept). The second group (DQ) are design questions found while writing this LLD.

| # | Open point (epic Appendix B) | Suggested answer | Who decides |
|---|---|---|---|
| 1 | Template size. FR-011.3 says a 128-number template; HLD 12.3, 12.4, Annex C C.4 and Annex G say 512 numbers (AuraFace-v1, vector(512)). | {blue}Correct the FRD wording to a versioned template of the model's size (512 for auraface-v1-r100-512d).{/blue} | Product owner |
| 2 | Same ID in another group. FR-011.4 says an existing user ID is updated; Annex C C.2 makes the key (tenant, group_id, external_user_id), so the same ID in another group would be a new employee. | {blue}Decide: one ID per tenant (update, even if the group changes), or one ID per group. Say what the reply states.{/blue} | Product owner |
| 3 | require_liveness and other caller fields. Annex D lets the caller send require_liveness; FR-011.2 says spoofed photos are blocked. | {blue}The tenant policy decides; a caller may only make checks stricter. See AC-SEC-API-01-14 (blue).{/blue} | Product owner, security lead |
| 4 | Which key scope may enrol. HLD 11 says a terminal or integrator key may enrol, and key calls need an administrator-scope key. Whether an administrator-scope key may also enrol is not stated. | {blue}State the scope-by-route table in Annex D; refuse any other scope with 403.{/blue} | Solution architect |
| 5 | Challenge at enrolment. Annex D and HLD 5.5 have POST /v1/sessions/challenge and a challenge_id on enrolment, but FR-031.1 does not list that endpoint and no requirement says whether the challenge is required. | {blue}Add a requirement for the challenge; decide required or optional per tier. See EPIC-API-03.{/blue} | Product owner |
| 6 | Counting. Does an enrolment count against the monthly allowance and appear in the check log (FR-023.1 says every check)? Annex D D.5 ALLOWANCE_EXCEEDED speaks of checks. | {blue}Suggested: log every enrolment; do not count it against the check allowance (Q-014).{/blue} | ABC (Q-014) |
| 7 | Status and code names. FR-031.3 names 401, 413 and 429; Annex D D.2 has no 413. FR-003.2 names RATE_LIMIT_EXCEEDED; Annex D D.5 names RATE_LIMITED. The enrolled outcome value is not named. | {blue}Align Annex D and FR-003.2/FR-031.3 to one list; add 413 and the enrolled outcome.{/blue} | Solution architect |
| 8 | Image formats and size. FR-031.4 says base64 or binary; Annex D says base64 in JSON. Annex D lists JPEG, PNG or WebP; the baseline lists JPEG and PNG (T-D3). FR-044.3 gives 12 MB per image and 1280 px downscale; Annex D gives 50 MB and a longest-side cap. | {blue}Fix one rule set in the OpenAPI file; Annex D to be corrected.{/blue} | Solution architect |
| 9 | TLS version. FR-044.2 says TLS 1.3; HLD 11, Annex G G.4 and the baseline say TLS 1.2 or higher. | {blue}Decide the minimum (suggested 1.2 or higher, 1.3 preferred) and correct the other text.{/blue} | Product owner |
| 10 | Deactivated employee re-enrolled. FR-013.3 (blue) deactivates an employee; what enrolment does to a deactivated one is not stated. | {blue}Suggested: refuse with a clear code until reactivated, or reactivate with the new photo (decide).{/blue} | Product owner |
| 11 | HR photos and the live-person check. W4 and FR-012.3 apply the live-person check to uploaded photos; a digital HR photo may be judged a print or screen. This call has require_liveness and FR-011.2 says spoofs are blocked. | {blue}Decide whether photos from HR are enrolled with the live-person check off (console only, logged) and live captures always with it on.{/blue} | Product owner, ABC |
| 12 | Field rules not stated. Length of external_user_id (64 is only an assumption, Q-010), full_name, metadata size and content; whether group_id must exist; Idempotency-Key lifetime and whether it is required. | {blue}Fix in the OpenAPI file; keep metadata to a small, plain-text allow-list.{/blue} | Solution architect |
| 13 | Roles. No console role calls this route. Role rules for Platform Support (read-only) and Viewer (no admin actions) do not apply to /v1 calls; the creation of the key is in EPIC-TEN-05. | {blue}State in the contract that /v1 accepts keys only.{/blue} | Solution architect |
| 14 | Webhook and terminal link. Out of this epic, but the baseline (section 3) says no callbacks or webhooks while Annex D D.6 and HLD INT-02 describe a webhook. | {blue}Settle with Q-009 (see EPIC-API-02, Appendix B).{/blue} | ABC (Q-009) |
| 15 | Security gaps from the baseline. G-1 (effort), G-2 and Q-018 (penetration test not included; Proposal wording), G-5 (plain vector stored). | {blue}As suggested in the baseline section 8.{/blue} | Project owner, ABC |
| 16 | Blocking queries. Q-002 and OI-002 (terminal and photos per check), Q-005 and Q-010 (employee numbers, ID format), Q-014 (counting). | {blue}Answer before the LLD of the gate settings.{/blue} | ABC |

**Design questions (DQ)**

| # | Design question | Suggested answer | Who decides |
|---|---|---|---|
| DQ-01 | Rule B7 says one exception file per rejection code (about 30). The stories name one `PhotoRejectedException`. | {blue}One exception class that carries a `RejectionCode`; messages and hints in `RejectionReplyPolicy`. Ask for B7 to read 'one exception per kind'.{/blue} | Solution architect |
| DQ-02 | The epic puts the quality-gate port in `libs/employees`; rule B3 forbids that library from reaching the gate. | {blue}Port in `libs/pipeline/ports` (this LLD); `employees` keeps `EnrollmentPort`.{/blue} | Solution architect |
| DQ-03 | Annex C puts `enrolment_jobs` in migration 0004 with employees and templates. The bulk job is EPIC-TEN-03. | {blue}0004 holds employees and face_templates here; `enrolment_jobs` is added by EPIC-TEN-03.{/blue} | Solution architect |
| DQ-04 | The story test plans name Playwright for the E cases of an API-only epic. | {blue}Write E cases as pytest journeys in `backend/tests/e2e` with httpx; keep Playwright for screens.{/blue} | Test lead |
| DQ-05 | The POC code is not in this repository. | {blue}Confirm where it lives; move it in library by library with its tests.{/blue} | Project owner |
| DQ-06 | A field in the body that the schema does not know (for example a tenant name). | {blue}Refuse with 400 naming the field (extra=forbid).{/blue} | Solution architect |
| DQ-07 | The challenge is consumed before the gate. A refused photo burns the challenge. | {blue}Accept: the terminal asks for a new challenge before the retake.{/blue} | Product owner |
| DQ-08 | Names of the key scopes (HLD 11 says terminal or integrator key; Appendix B item 4). | {blue}Scope name `enroll` for this route; one table of scope by route in Annex D.{/blue} | Solution architect |
| DQ-09 | Shared files (`main.py`, `pipeline_dependency.py`, ports) are touched by three epics. | {blue}This epic creates them; EPIC-API-02 and EPIC-API-03 extend them; one owner for review.{/blue} | Tech lead |

## 12. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the LLD (pass 1: document, no pseudo-code files yet). |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.
