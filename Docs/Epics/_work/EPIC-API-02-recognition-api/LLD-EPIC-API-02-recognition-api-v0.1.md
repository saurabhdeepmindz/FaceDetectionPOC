# LLD EPIC-API-02 Recognition API (verify, identify, decision)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this epic has no screen.

## 1. Purpose, scope and status

This LLD designs EPIC-API-02 Recognition API: `POST /v1/faces/verify` (1:1, is this person the named employee) and `POST /v1/faces/identify` (1:N, who is this person in one group), with the decision in the same reply (FR-014, FR-015, FR-016; workflows W6 and W7; module M004). Both calls run presence and live-person checks before any comparison, search or compare in the database filtered by tenant and group, decide with the site threshold, and write one log row and one usage count. Back end only (`recognition_api`, `libs/recognition`, `libs/pipeline`).

| Source | Version |
|---|---|
| Epic | EPIC-API-02 epic v0.1 (`epic.json`), 5 Dec 2026 |
| Stories | stories v0.1 (`stories.json`), 17 stories, 2 contract(s) owned |
| HLD | FDAPI HLD v0.9 and Annexes C (data model), D (API), G (security) |
| Security baseline | secure coding baseline v0.1 (`docs/foundation/SECURITY-BASELINE-v0.1.md`); EPIC-SEC-01 LLD not yet written (platform classes are cited by the names in its epic section 9c) |
| Project structure | FDAPI Project Structure v0.2 (rules B1 to B18) and the skeleton under `source-code/backend` |
| Skill | create-epic-lld v1.4 |

**Counts.**

| Item | Count |
|---|---|
| Stories | 17 (14 back end, 3 integration or test) |
| Contracts owned here | 2 (C-API02-01, C-API02-02) |
| Contracts reference-only (owned elsewhere) | 1 used, not owned: C-API03-02 `POST /v1/sessions/challenge` (owned by EPIC-API-03; this epic only consumes the `challenge_id` it issues) |
| Screens | 0 (API-only epic) |
| Slices | 6 (6.0 foundation excluded) |
| File-table rows | 48 (38 new, 10 extend, 0 keep; 18 of them are test files) |
| Classes and modules named (non-test) | 22 |
| Platform classes reused (wiring rows) | 21 |
| Reserved sub-tasks | 69 |
| Acceptance criteria | 20 functional and 20 security (AC-SEC) |

**In scope.** Both routes with schemas and presenters; the shared check path (`CheckPipelineService`); verify and identify services; the vector-search repository and the search-mode choice; the decision and threshold rule; the reply headers; the log and count wiring; the wiring of the platform guards; tests including accuracy, recall and load.

**Out of scope.** The presence gate and the live-person engines (EPIC-API-04, EPIC-API-03); the policy screen and the policy service (EPIC-TEN-06); the log viewer and usage counters (EPIC-TEN-07, EPIC-TEN-08); the rejection-code list and the terminal link or webhook (EPIC-API-05); enrolment (EPIC-API-01); right to delete (EPIC-API-07); attendance, shifts and late marks (ABC's system, FR-034).

**Status.** Draft v0.1 for review. Pass 1 only (this document); the pseudo-code files follow when the LLD is accepted.

## 2. Approach in plain words

- **Reuse first.** Every file named below was looked up with `ls` in `source-code/backend`. The skeleton holds empty stubs only: routers with a prefix, empty library doors (`__init__.py` with an empty `__all__`), and empty folders with `.gitkeep`. No class has a body yet, so most rows are "new" or "extend".
- **Thin routers.** A router checks the guard, validates the schema and makes one service call. No repository and no database tool is imported (rule B4).
- **Small classes.** A service that would pass 250 lines, or a method that would pass 30 lines, is split here at design time. The slice tables name the split.
- **One owner per contract.** Each contract of this epic has one owner story (section 7). A contract owned by another epic is reference-only here: "owned by EPIC-X C-...; stand-in until it exists".
- **Assume, never block.** Work owned by a later or parallel epic is reached through a named port with a stand-in (section 8). Each port is a `typing.Protocol`; the real class of the other epic satisfies it without an adapter file.
- **Security controls are named, not redesigned.** The shared controls (key guard, tenant filter, validation base, rate limit, audit writer, error body) belong to EPIC-SEC-01. This LLD names the platform class and wires it. EPIC-SEC-01's LLD is written in parallel; a method name used here for a platform class is a suggestion until that LLD fixes it.
- **Test type letters.** J = back-end unit test (pytest; the stories keep the letter J from the skill), P = API test (pytest with httpx), E = end-to-end journey, C = contract test, S = security test. A module of functions (for example `api_key_dependency`) is written `module.function` in the Class.method columns.

**Design in one paragraph.** The two routers are thin. Both call `CheckPipelineService` (libs/pipeline), which consumes the challenge once, reads the tenant policy, runs the shared `CaptureStageService` of EPIC-API-01 (gate and live person) with the check profile, embeds the best photo, and calls `VerifyService` or `IdentifyService` in `libs/recognition`. `DecisionService` applies the threshold. `libs/recognition` never imports `libs/employees` (rule B3): it reads the templates through its own read-only mapping `TemplateIndexRow`, so the repository stays inside the library that needs it. The search runs in the database and returns ids and scores, never vectors.

## 3. Reuse and change register

Platform means the item serves every epic and is built or owned by EPIC-SEC-01 or another shared epic. Domain means it belongs to this epic. Action: keep, extend, replace, new, reuse, stand-in.

| Item | Platform or domain | Exists today (seen with ls) | Action | Where and why |
|---|---|---|---|---|
| routers/recognition/verify_router.py, identify_router.py | Domain | Yes: stubs with prefixes /verify and /identify | extend | Prefix becomes /faces and the routes /verify and /identify, so the full paths are `/v1/faces/verify` and `/v1/faces/identify` (contracts C-API02-01 and C-API02-02). |
| apps/recognition_api/main.py, dependencies/pipeline_dependency.py | Platform (shared) | main.py yes (stub); pipeline_dependency no | extend (file created by EPIC-API-01) | Adds the two routers and `get_check_pipeline`. |
| libs/recognition | Domain | Yes: `__init__.py` with empty `__all__` | extend (door) and new files | Services, repository, policy, model, error. |
| libs/pipeline (CheckPipelineService) | Domain (application core) | Yes: empty door | new file | Joins gate, live person, embed, recognition, policy, log. |
| CaptureStageService, ports and stand-ins, PhotoInput, CallRecordService, RejectionCode and reply policy | Platform (shared) | No | reuse | Built by EPIC-API-01; not rebuilt here. |
| Key, tenant and rate guards; body-size and request-ID middleware; base exception; image check; audit; settings | Platform | No | reuse | EPIC-SEC-01; wired in section 6.5. |
| PolicyService (threshold, limits, switches) | Domain of EPIC-TEN-06 | No | stand-in | `DefaultPolicyReader` (EPIC-API-01): threshold 0.42, checks on. |
| Presence gate and live-person engines | Domain of EPIC-API-04 and EPIC-API-03 | No | stand-in | `FakePresenceGate`, `FakeLivePerson` (EPIC-API-01). |
| tables employees and face_templates, migration 0004 | Domain of EPIC-API-01 | No (migrations folder holds `.gitkeep`) | reuse | This epic adds no table and no migration. |
| config/recognition.py | Domain | Folder with `.gitkeep` only | new | Rule B12. |
| tests/api, e2e, security, accuracy, load, data | Domain | Yes: folders with `.gitkeep` only; datasets.json exists | new files; extend (datasets.json) | See section 6.6. |
| structure.config.json | Platform | Yes | keep | `recognition` and `pipeline` are already in layers 3 and 4. |

{blue}Register change (suggested):{/blue} the repository `vector_search` stays in `libs/recognition` as the epic says, but the table `face_templates` belongs to `libs/employees` (rule B6). Rule B3 forbids one domain library from importing another, so `libs/recognition` has a read-only mapping `TemplateIndexRow` of the same table, with no migration. The alternative is a `nearest` method in the `employees` repository behind a port filled by `libs/pipeline` (DQ-01).

## 4. Architecture

### 4.1 Back-end diagram

**Back end of verify and identify**

```mermaid
flowchart LR
    T[Terminal or integrator app] -->|HTTPS, X-API-Key| VR[verify_router.verify]
    T --> IR[identify_router.identify]
    VR --> G[Guards: key, tenant, limit, size]
    IR --> G
    VR --> P[CheckPipelineService]
    IR --> P
    P --> CH[LivePersonPort.consume_challenge]
    P --> K[CaptureStageService from EPIC-API-01]
    K --> PG[PresenceGatePort]
    K --> LP[LivePersonPort]
    P --> EMB[FaceEmbedderPort]
    P --> VS[VerifyService]
    P --> IS[IdentifyService]
    VS --> VEC[VectorSearchRepository]
    IS --> VEC
    VEC --> DB[(PostgreSQL 16, pgvector HNSW)]
    VS --> DEC[DecisionService]
    IS --> DEC
    DEC --> POL[PolicyReaderPort]
    P --> CR[CallRecordService]
    CR --> LOG[CheckLogPort and UsageCounterPort]
```

### 4.2 Lifecycles

**Check outcome (US-API02-001, 003, 007)**

```mermaid
stateDiagram-v2
    [*] --> Received
    Received --> Answered_matched: 200 matched
    Received --> Answered_not_matched: 200 not matched
    Received --> Answered_refused: 422 with reason code
    Received --> Answered_denied: 401, 403, 429
    Received --> Answered_failed: 503
    Answered_matched --> [*]
    Answered_not_matched --> [*]
    Answered_refused --> [*]
    Answered_denied --> [*]
    Answered_failed --> [*]
```

### 4.3 Front-end folders

None. This is an API-only epic: no page, component or feature folder under `frontend/src` is added or changed. The console features that read the data written here (employee list, audit log, usage) belong to EPIC-TEN-02, EPIC-TEN-07 and EPIC-TEN-08.

### 4.4 Back-end folders touched

| Folder | Layer (rule B3) | What goes in |
|---|---|---|
| backend/apps/recognition_api/{routers/recognition,schemas/recognition,presenters,dependencies,middleware} | apps | Two routes, shapes, replies, timing middleware |
| backend/libs/pipeline | application core (layer 4) | CheckPipelineService |
| backend/libs/recognition | domain (layer 3) | Verify, identify, decision, vector search, search mode, error, read-only model |
| backend/config | - | recognition.py |
| backend/tests/{api,e2e,security,accuracy,load,data} | - | Tests |

## 5. Data

The schema is in Annex C (C.2, C.3, C.4) and is not repeated. This epic adds no table. It reads `face_templates` (HNSW cosine index, `is_current`) joined to `employees` (status) through the read-only mapping, and writes the check log and usage rows through the ports of EPIC-API-01.

| Story | Reads | Writes | Note |
|---|---|---|---|
| US-API02-001 | employees, face_templates (one current row) | none | Similarity is computed in the database |
| US-API02-002 | tenant policy | none | A refusal writes only the log row |
| US-API02-003 | face_templates through the vector index, employees | none | Top k ids and scores only |
| US-API02-004 | face_templates (index) | none | Tenant filter plus row-level security |
| US-API02-005 | employees.status | none | Active only |
| US-API02-006 | tenant policy (threshold, minimum) | none | No table of this epic |
| US-API02-007 | none | none | Headers and reasons |
| US-API02-008 | none | check log row, usage count (one transaction) | Through the ports; Q-014 says every processed check counts once |
| US-API02-009 | api_keys (hash), tenants (status) | security log | Platform guards |
| US-API02-010 to US-API02-014 | counters in Redis; model checksum record | none | No table |
| US-API02-015 to US-API02-017 | test tenants and labelled sets | test data | Tests only |

## 6. Slices

Slice 6.0 is the thin foundation. Slices 6.1 to 6.6 are vertical. Every story is in at least one slice. Sub-task ids are `ST-API02-<story no>-<BE|IN>-<nn>`; there is no front-end sub-task in this epic.

### 6.0 Foundation (thin)

Stories: US-API02-001, US-API02-004, US-API02-006. What EPIC-API-02 adds before the slices: the recognition library door, its error, its read-only table mapping and its settings. The pipeline ports, stand-ins, `PhotoInput`, `CaptureStageService`, `CallRecordService`, `RejectionCode` and the decoder and embedder ports are built by EPIC-API-01 and only reused here.

**File table.** Action: keep = exists and is not changed; extend = exists (checked with `ls`) and gets new content; new = does not exist yet.

| File | Action | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/libs/recognition/__init__.py` | extend (empty door today) | __all__ = VerifyService, IdentifyService, DecisionService, VectorSearchRepository | US-API02-001 | - | `ST-API02-001-BE-01` |
| `backend/libs/recognition/errors/user_not_enrolled_exception.py` | new | UserNotEnrolledException.__init__ | US-API02-001 | C-API02-01 | `ST-API02-001-BE-02` |
| `backend/libs/recognition/models/template_index_model.py` | new | TemplateIndexRow (read-only mapping of face_templates joined to employees; no migration) | US-API02-004 | - | `ST-API02-004-BE-01` |
| `backend/config/recognition.py` | new | RecognitionSettings (default threshold 0.42, platform minimum, top_k default and limit, ef_search 40, exact-scan limit 5,000) | US-API02-006 | - | `ST-API02-006-BE-01` |
| `backend/libs/pipeline/__init__.py` | extend (empty door today; EPIC-API-01 also extends it) | __all__ add CheckPipelineService | US-API02-001 | - | `ST-API02-001-BE-03` |

Reused from EPIC-API-01 (its LLD, slice 6.0): `PresenceGatePort`, `LivePersonPort`, `PolicyReaderPort` and their stand-ins, `CheckLogPort`, `UsageCounterPort`, `FaceEmbedderPort`, `ImageDecoderPort`, `MlFactory`, `RejectionCode`, `RejectionReplyPolicy`. If EPIC-API-02 is built first, it creates the file named there and EPIC-API-01 extends it.

### 6.1 Verify one named employee

Stories: US-API02-001. `POST /v1/faces/verify` (contract C-API02-01): is this person the named employee? Only that employee's current template is compared. The comparison runs in the database, so a vector never travels.

**File table.** Action: keep = exists and is not changed; extend = exists (checked with `ls`) and gets new content; new = does not exist yet.

| File | Action | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/apps/recognition_api/routers/recognition/verify_router.py` | extend (stub with prefix /verify today) | verify_router.verify | US-API02-001 | C-API02-01 | `ST-API02-001-BE-04` |
| `backend/apps/recognition_api/schemas/recognition/verify_response_schema.py` | new | VerifyResponse.from_result; VerifyData | US-API02-001 | C-API02-01 | `ST-API02-001-BE-05` |
| `backend/apps/recognition_api/presenters/verify_response_presenter.py` | new | VerifyResponsePresenter.present; VerifyResponsePresenter._clamp | US-API02-001 | C-API02-01 | `ST-API02-001-BE-06` |
| `backend/libs/recognition/services/verify_service.py` | new | VerifyService.verify; VerifyService._compare | US-API02-001 | C-API02-01 | `ST-API02-001-BE-07` |
| `backend/apps/recognition_api/dependencies/pipeline_dependency.py` | extend (created by EPIC-API-01) | pipeline_dependency.get_check_pipeline | US-API02-001 | C-API02-01 | `ST-API02-001-BE-08` |
| `backend/libs/recognition/services/test_verify_service.py` | new | TestVerifyService.test_only_named_employee_compared; TestVerifyService.test_not_enrolled_same_for_other_tenant; TestVerifyService.test_non_match_is_normal; TestVerifyService.test_no_vector_in_result | US-API02-001 | C-API02-01 | `ST-API02-001-BE-09` |
| `backend/tests/api/test_verify_identify_contract.py` | new | TestRecognitionContract.test_reply_matches_openapi (one case per story, both routes) | US-API02-001 | C-API02-01 | `ST-API02-001-BE-10` |

**Steps: VerifyService.verify (US-API02-001)**

| # | Step | Calls (Class.method) |
|---|---|---|
| 1 | Take the tenant from the key (never the body) and the checked request: group_id, external_user_id, the best photo's vector. | CheckPipelineService.verify |
| 2 | Ask the repository for the similarity between the vector and the one current, active template of that employee in that group. | VectorSearchRepository.similarity_to_employee |
| 3 | If there is no such active employee in this tenant, raise USER_NOT_ENROLLED. The reply is identical for an ID that exists only in another tenant (AC-SEC-API-02-16). | UserNotEnrolledException |
| 4 | Hand the score to the decision step with the threshold. | DecisionService.decide |
| 5 | Return matched or not matched with the score. A non-match is an ordinary result, HTTP 200. | VerifyResult |

**Verify call, key flow**

```mermaid
sequenceDiagram
    participant C as Terminal
    participant R as verify_router.verify
    participant G as Guards (EPIC-SEC-01)
    participant P as CheckPipelineService
    participant K as CaptureStageService
    participant V as VerifyService
    participant D as VectorSearchRepository
    participant X as DecisionService
    participant L as CallRecordService
    C->>R: POST /v1/faces/verify
    R->>G: key, tenant, limit, size
    R->>P: verify(command)
    P->>K: run(photos, check profile)
    K-->>P: best photo, gate, live verdict
    P->>V: verify(vector, employee)
    V->>D: similarity_to_employee
    D-->>V: score or none
    V->>X: decide(score, threshold)
    X-->>V: matched or not
    P->>L: record(outcome, count)
    P-->>R: VerifyResult
    R-->>C: 200 with decision, or 422 with reason code
```

### 6.2 Identify in one group and the vector search

Stories: US-API02-003, US-API02-004, US-API02-005. `POST /v1/faces/identify` (contract C-API02-02): who is this person, searching one group of the tenant? The nearest-neighbour search is filtered by tenant, group and active status; row-level security is the second lock.

**File table.** Action: keep = exists and is not changed; extend = exists (checked with `ls`) and gets new content; new = does not exist yet.

| File | Action | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/apps/recognition_api/routers/recognition/identify_router.py` | extend (stub with prefix /identify today) | identify_router.identify | US-API02-003 | C-API02-02 | `ST-API02-003-BE-01` |
| `backend/apps/recognition_api/schemas/recognition/identify_response_schema.py` | new | IdentifyResponse.from_result; Candidate | US-API02-003 | C-API02-02 | `ST-API02-003-BE-02` |
| `backend/apps/recognition_api/presenters/identify_response_presenter.py` | new | IdentifyResponsePresenter.present; IdentifyResponsePresenter.visible_candidates | US-API02-003 | C-API02-02 | `ST-API02-003-BE-03` |
| `backend/libs/recognition/services/identify_service.py` | new | IdentifyService.identify; IdentifyService._best | US-API02-003 | C-API02-02 | `ST-API02-003-BE-04` |
| `backend/libs/recognition/repositories/vector_search/contract.py` | new | VectorSearchRepository.nearest; VectorSearchRepository.similarity_to_employee | US-API02-004 | C-API02-02 | `ST-API02-004-BE-02` |
| `backend/libs/recognition/repositories/vector_search/database.py` | new | DatabaseVectorSearchRepository.nearest; DatabaseVectorSearchRepository.similarity_to_employee; DatabaseVectorSearchRepository._set_search_options | US-API02-004 | C-API02-02 | `ST-API02-004-BE-03` |
| `backend/libs/recognition/repositories/vector_search/__init__.py` | new | door of the vector-search repository | US-API02-004 | - | `ST-API02-004-BE-04` |
| `backend/libs/recognition/services/group_size_service.py` | new | GroupSizeService.count (cached) | US-API02-004 | C-API02-02 | `ST-API02-004-BE-05` |
| `backend/libs/recognition/policies/search_mode_policy.py` | new | SearchModePolicy.choose (exact scan below the limit, index above) | US-API02-004 | C-API02-02 | `ST-API02-004-BE-06` |
| `backend/libs/recognition/repositories/vector_search/database.py` | new (same file as the row above; active-only filter) | DatabaseVectorSearchRepository.nearest (employees.status = active) | US-API02-005 | C-API02-02 | `ST-API02-005-BE-01` |
| `backend/libs/recognition/services/test_identify_service.py` | new | TestIdentifyService.test_matched_above_threshold; TestIdentifyService.test_not_matched_best_score; TestIdentifyService.test_top_k_range; TestIdentifyService.test_other_group_never_returned | US-API02-003 | C-API02-02 | `ST-API02-003-BE-05` |
| `backend/libs/recognition/repositories/vector_search/test_vector_search_repository.py` | new | TestVectorSearch.test_filter_tenant_group; TestVectorSearch.test_recall_vs_exact_scan | US-API02-004 | C-API02-02 | `ST-API02-004-BE-07` |
| `backend/libs/recognition/services/test_active_only.py` | new | TestActiveOnly.test_deactivated_never_recognised | US-API02-005 | - | `ST-API02-005-BE-02` |

**Steps: IdentifyService.identify and the search (US-API02-003 and 004)**

| # | Step | Calls (Class.method) |
|---|---|---|
| 1 | Receive the vector, the tenant (from the key), the group and top_k (1 to 10; suggested default 3). | CheckPipelineService.identify |
| 2 | Count the faces of the group; the count is cached for a short time. | GroupSizeService.count |
| 3 | Choose exact scan for groups below about 5,000 faces, the HNSW index above. | SearchModePolicy.choose |
| 4 | Set the search options inside the transaction: `hnsw.ef_search = 40`, `hnsw.iterative_scan = relaxed_order`. | DatabaseVectorSearchRepository._set_search_options |
| 5 | Run the query filtered by tenant, group, `is_current` and active status, ordered by cosine distance, limit top_k. Return ids and scores only, never vectors. | DatabaseVectorSearchRepository.nearest |
| 6 | Take the best candidate and let the decision step compare it with the threshold. Name the matched employee only when it reaches the threshold. | DecisionService.decide |
| 7 | Shape the reply: candidates by key scope, similarity clamped to 0.0 to 1.0, background faces ignored, timings. | IdentifyResponsePresenter.present |

**Identify call, key flow**

```mermaid
sequenceDiagram
    participant C as Terminal
    participant R as identify_router.identify
    participant P as CheckPipelineService
    participant K as CaptureStageService
    participant I as IdentifyService
    participant S as GroupSizeService
    participant D as VectorSearchRepository
    participant X as DecisionService
    C->>R: POST /v1/faces/identify
    R->>P: identify(command)
    P->>K: run(photos, check profile)
    K-->>P: best photo, gate, live verdict
    P->>I: identify(vector, group, top_k)
    I->>S: count(group)
    I->>D: nearest(tenant, group, vector, k)
    D-->>I: ids and scores
    I->>X: decide(best score)
    X-->>I: matched or not
    I-->>P: IdentifyResult
    P-->>R: IdentifyResult
    R-->>C: 200 with decision and candidates
```

### 6.3 The shared check path: presence, live person, threshold, challenge

Stories: US-API02-002, US-API02-006, US-API02-013. One tested path for both routes: challenge, capture stage (gate and live person), embed, then verify or identify, then the decision. A refusal before the live-person decision ends the check. The threshold is read from the tenant policy and a caller can only make matching stricter.

**File table.** Action: keep = exists and is not changed; extend = exists (checked with `ls`) and gets new content; new = does not exist yet.

| File | Action | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/libs/pipeline/services/check_pipeline_service.py` | new | CheckPipelineService.verify; CheckPipelineService.identify; CheckPipelineService._capture; CheckPipelineService.skipped_checks | US-API02-002 | C-API02-01; C-API02-02 | `ST-API02-002-BE-01` |
| `backend/libs/pipeline/services/check_pipeline_service.py` | new (same file; challenge step) | CheckPipelineService.consume_challenge | US-API02-013 | C-API02-01; C-API02-02 | `ST-API02-013-BE-01` |
| `backend/libs/pipeline/policies/gate_profile_policy.py` | extend (created by EPIC-API-01) | GateProfilePolicy.check_profile (face height 18 percent, sharpness 30; same other limits) | US-API02-002 | - | `ST-API02-002-BE-02` |
| `backend/libs/recognition/services/decision_service.py` | new | DecisionService.decide; DecisionService.effective_threshold; Decision | US-API02-006 | C-API02-01; C-API02-02 | `ST-API02-006-BE-02` |
| `backend/libs/pipeline/services/test_check_pipeline_service.py` | new | TestCheckPipeline.test_gate_then_live_then_compare; TestCheckPipeline.test_refusal_stops_before_compare; TestCheckPipeline.test_check_off_is_marked_not_run | US-API02-002 | - | `ST-API02-002-BE-03` |
| `backend/libs/recognition/services/test_decision_service.py` | new | TestDecision.test_default_threshold_042; TestDecision.test_request_threshold_clamped; TestDecision.test_reply_names_threshold | US-API02-006 | - | `ST-API02-006-BE-03` |

**Platform classes reused here** (built by another epic, not rebuilt; the sub-task here is the wiring and the test that proves the control).

| Class and method | Built by (epic and file) | Wired in | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| CaptureStageService.run | backend/libs/pipeline/services/capture_stage_service.py (EPIC-API-01) | CheckPipelineService._capture (profile check) | US-API02-002 | C-API02-01; C-API02-02 | `ST-API02-002-BE-04` |
| PolicyReaderPort.read | backend/libs/pipeline/ports/policy_reader_port.py (EPIC-API-01; real PolicyService by EPIC-TEN-06) | CheckPipelineService.skipped_checks; DecisionService.effective_threshold | US-API02-006 | - | `ST-API02-006-BE-04` |
| LivePersonPort.consume_challenge | backend/libs/pipeline/ports/live_person_port.py (EPIC-API-01 port; ChallengeService by EPIC-API-03) | CheckPipelineService.consume_challenge | US-API02-013 | - | `ST-API02-013-BE-02` |

**Steps: CheckPipelineService.verify and identify (US-API02-002, 006, 013)**

| # | Step | Calls (Class.method) |
|---|---|---|
| 1 | If challenge_id was sent, consume it once. Unknown, expired, used or another tenant's challenge is INVALID_OR_REPLAYED_CHALLENGE; no decision is returned. | CheckPipelineService.consume_challenge |
| 2 | Read the tenant policy: presence check on or off, live-person check on or off, threshold and platform minimum. | PolicyReaderPort.read |
| 3 | Run the capture stage with the check profile; stop with the code on a refusal. | CaptureStageService.run |
| 4 | Embed the best photo. | FaceEmbedderPort.embed |
| 5 | Verify or identify; the decision step applies the threshold. | VerifyService.verify; IdentifyService.identify |
| 6 | Record the call once (also a refusal) with one usage count, in one unit of work. | CallRecordService.record |
| 7 | List the checks that were off so the reply and the log row say 'not run' for each. | CheckPipelineService.skipped_checks |

**Steps: DecisionService.effective_threshold (US-API02-006; AC-SEC-API-02-14, blue)**

| # | Step | Calls (Class.method) |
|---|---|---|
| 1 | Read the site threshold (default 0.42) and the lowest value the platform allows for the tenant. | PolicyReaderPort.read |
| 2 | If the request carries a threshold below the platform minimum, raise it to the minimum (or refuse; open point 2) and note that it was changed. | DecisionService.effective_threshold |
| 3 | A threshold above the site value is allowed: a caller can only make matching stricter. | DecisionService.effective_threshold |
| 4 | The reply names the threshold used; the log row notes the use of a request threshold. | DecisionService.decide |

**Lifecycle of one check**

```mermaid
stateDiagram-v2
    [*] --> Received
    Received --> Refused_access: 401, 403, 413, 429
    Received --> ChallengeChecked
    ChallengeChecked --> Refused_challenge: INVALID_OR_REPLAYED_CHALLENGE
    ChallengeChecked --> Captured: gate and live person pass
    ChallengeChecked --> Refused_capture: presence or spoof code
    Captured --> Decided: compare and threshold
    Decided --> Answered_matched
    Decided --> Answered_not_matched
    Answered_matched --> Recorded
    Answered_not_matched --> Recorded
    Refused_capture --> Recorded
    Refused_challenge --> Recorded
    Recorded --> [*]
```

### 6.4 Reply headers, reason for every refusal, log row and usage count

Stories: US-API02-007, US-API02-008. Every reply carries the request ID, the processing time and the rate-limit headers. Every refusal has a reason code and a message. Every check leaves one log row and one usage count in one transaction.

**File table.** Action: keep = exists and is not changed; extend = exists (checked with `ls`) and gets new content; new = does not exist yet.

| File | Action | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/apps/recognition_api/middleware/processing_time_middleware.py` | new | ProcessingTimeMiddleware.dispatch (sets X-Processing-Ms and request.state.processing_ms) | US-API02-007 | C-API02-01; C-API02-02 | `ST-API02-007-BE-01` |
| `backend/apps/recognition_api/middleware/test_processing_time_middleware.py` | new | TestProcessingTime.test_header_and_field_present; TestProcessingTime.test_request_id_kept | US-API02-007 | - | `ST-API02-007-BE-02` |
| `backend/libs/pipeline/ports/check_log_port.py` | extend (created by EPIC-API-01) | CallRow (add matched, threshold_used, checks_skipped, candidate_count) | US-API02-008 | - | `ST-API02-008-BE-01` |
| `backend/libs/pipeline/ports/check_log_fakes.py` | extend (created by EPIC-API-01) | LoggingUsageCounter.count (stand-in: counts one per check in a structured line) | US-API02-008 | - | `ST-API02-008-BE-02` |
| `backend/libs/pipeline/services/test_check_record_rows.py` | new | TestCheckRecordRows.test_one_row_and_one_count_per_outcome | US-API02-008 | - | `ST-API02-008-BE-03` |

**Platform classes reused here** (built by another epic, not rebuilt; the sub-task here is the wiring and the test that proves the control).

| Class and method | Built by (epic and file) | Wired in | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| RequestIdMiddleware.dispatch | backend/apps/recognition_api/middleware/request_id_middleware.py (EPIC-SEC-01) | main.create_app (X-Request-Id and X-RateLimit headers) | US-API02-007 | - | `ST-API02-007-BE-03` |
| RejectionReplyPolicy.reply_for | backend/libs/common/policies/rejection_reply_policy.py (EPIC-API-01 stand-in; list owned by EPIC-API-05) | CheckPipelineService (every refusal maps to code, message, hint) | US-API02-007 | - | `ST-API02-007-BE-04` |
| CallRecordService.record | backend/libs/pipeline/services/call_record_service.py (EPIC-API-01; writes through CheckLogService of EPIC-TEN-07) | CheckPipelineService.verify and .identify, with count on | US-API02-008 | C-API02-01; C-API02-02 | `ST-API02-008-BE-04` |
| UnitOfWork.run | backend/libs/database/services/ (EPIC-SEC-01, unit-of-work helper; name suggested) | CallRecordService.record (log row and usage count commit together, Annex C C.6) | US-API02-008 | - | `ST-API02-008-BE-05` |

### 6.5 Access, validation, limits, safe replies and start-up

Stories: US-API02-009, US-API02-010, US-API02-011, US-API02-012, US-API02-014. The key, scope, tenant, size, rate and error rules of the platform wired on both routes, plus the request schemas that stop bad input at the door.

**File table.** Action: keep = exists and is not changed; extend = exists (checked with `ls`) and gets new content; new = does not exist yet.

| File | Action | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/apps/recognition_api/schemas/recognition/verify_request_schema.py` | new | VerifyRequest.check_fields; VerifyRequest.to_command | US-API02-010 | C-API02-01 | `ST-API02-010-BE-01` |
| `backend/apps/recognition_api/schemas/recognition/identify_request_schema.py` | new | IdentifyRequest.check_fields; IdentifyRequest.to_command | US-API02-010 | C-API02-02 | `ST-API02-010-BE-02` |
| `backend/apps/recognition_api/main.py` | extend (also touched by EPIC-API-01) | main.create_app (include verify and identify routers; start-up integrity check) | US-API02-014 | - | `ST-API02-014-BE-01` |
| `backend/apps/recognition_api/schemas/recognition/test_recognition_request_schemas.py` | new | TestRecognitionRequests.test_top_k_1_to_10; TestRecognitionRequests.test_threshold_range; TestRecognitionRequests.test_unknown_field_refused | US-API02-010 | - | `ST-API02-010-BE-03` |

**Platform classes reused here** (built by another epic, not rebuilt; the sub-task here is the wiring and the test that proves the control).

| Class and method | Built by (epic and file) | Wired in | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| ApiKeyAuthenticationService.authenticate | backend/libs/access/services/api_key_authentication_service.py (EPIC-SEC-01) | api_key_dependency.require_api_key on both routers | US-API02-009 | C-API02-01; C-API02-02 | `ST-API02-009-BE-01` |
| RolePermissionPolicy.allow_key_scope | backend/libs/access/policies/ (EPIC-SEC-01; method suggested) | api_key_dependency.require_api_key(scope=verify or identify) | US-API02-009 | C-API02-01; C-API02-02 | `ST-API02-009-BE-02` |
| TenantScopeService.scope_for_key | backend/libs/access/services/tenant_scope_service.py (EPIC-SEC-01) | tenant_dependency.require_tenant | US-API02-009 | C-API02-01; C-API02-02 | `ST-API02-009-BE-03` |
| RateLimitService.check_failed_auth | backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01; method suggested) | api_key_dependency.require_api_key | US-API02-009 | - | `ST-API02-009-BE-04` |
| AuditService.record_security_event | backend/libs/audit/services/audit_service.py (EPIC-SEC-01; method suggested) | api_key_dependency.require_api_key | US-API02-009 | - | `ST-API02-009-BE-05` |
| ImageCheckService.check_image | backend/libs/ml_runtime/ (EPIC-SEC-01, Image check) | OpenCvImageDecoderService.decode (EPIC-API-01) | US-API02-010 | - | `ST-API02-010-BE-04` |
| PhotoInput.check_photos | backend/apps/recognition_api/schemas/common/photo_input_schema.py (EPIC-API-01) | VerifyRequest and IdentifyRequest extend PhotoInput | US-API02-010 | C-API02-01; C-API02-02 | `ST-API02-010-BE-05` |
| BodySizeMiddleware.dispatch | backend/apps/recognition_api/middleware/body_size_middleware.py (EPIC-SEC-01) | main.create_app | US-API02-010 | - | `ST-API02-010-BE-06` |
| RateLimitService.check_rate | backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01) | rate_limit_dependency.require_rate_limit on both routers | US-API02-011 | - | `ST-API02-011-BE-01` |
| BaseApiException.to_failure_body | backend/libs/common/errors/base_exception.py (EPIC-SEC-01) | main.create_app handler | US-API02-012 | - | `ST-API02-012-BE-01` |
| AppSettings.require_secure_transport | backend/config/ (EPIC-SEC-01, Settings) | main.create_app | US-API02-012 | - | `ST-API02-012-BE-02` |
| api_key_dependency.require_api_key | backend/apps/recognition_api/dependencies/ (EPIC-SEC-01) | both routers (an error inside a security check refuses; it never allows) | US-API02-012 | - | `ST-API02-012-BE-03` |
| ModelIntegrityService.verify_all | backend/libs/ml_runtime/ (EPIC-SEC-01; name suggested) | main.create_app start-up and readiness | US-API02-014 | - | `ST-API02-014-BE-02` |
| PipelineGates.dependency_audit | build pipeline gate of `make check` (EPIC-SEC-01; name suggested) | the build | US-API02-014 | - | `ST-API02-014-BE-03` |

### 6.6 Tests: terminal journey, tenant and search boundary, accuracy and load

Stories: US-API02-015, US-API02-016, US-API02-017. The end-to-end journey with a stand-in attendance system, the key and tenant tests, and the speed, search-time, recall and accuracy runs.

**File table.** Action: keep = exists and is not changed; extend = exists (checked with `ls`) and gets new content; new = does not exist yet.

| File | Action | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/tests/api/test_verify_identify.py` | new | TestVerifyIdentifyApi (both routes, tiers, refusals, same-call decision) | US-API02-015 | C-API02-01; C-API02-02 | `ST-API02-015-IN-01` |
| `backend/tests/api/attendance_fakes.py` | new | FakeAttendanceSystem.record (stand-in for ABC's system; TBD-API02-06) | US-API02-015 | - | `ST-API02-015-IN-02` |
| `backend/tests/e2e/test_terminal_result_journey.py` | new | TestTerminalJourney.test_result_in_same_call_no_later_message | US-API02-015 | C-API02-01; C-API02-02 | `ST-API02-015-IN-03` |
| `backend/tests/security/test_tenant_boundary_recognition.py` | new | TestTenantBoundaryRecognition (two tenants, identical embedding, RLS check, ID probing) | US-API02-016 | C-API02-01; C-API02-02 | `ST-API02-016-IN-01` |
| `backend/tests/accuracy/test_far_frr_apcer_bpcer.py` | new | TestFarFrrApcerBpcer.test_curves_on_labelled_set | US-API02-017 | C-API02-01; C-API02-02 | `ST-API02-017-IN-01` |
| `backend/tests/api/test_search_recall.py` | new | TestSearchRecall.test_recall_99_and_under_5ms_at_100k | US-API02-017 | C-API02-02 | `ST-API02-017-IN-02` |
| `backend/tests/load/locustfile.py` | new | VerifyIdentifyUser (15 to 25 checks per second plan) | US-API02-017 | C-API02-01; C-API02-02 | `ST-API02-017-IN-03` |
| `backend/tests/data/datasets.json` | extend (exists; also extended by EPIC-API-01) | add set recognition-accuracy (labelled genuine, impostor and spoof pictures; made-up people) | US-API02-017 | - | `ST-API02-017-IN-04` |

`tests/load/locustfile.py` needs a load tool in the dev group of `pyproject.toml`; EPIC-API-01 adds it (one edit, one owner).

## 7. Contract ownership

One owner per contract. The request and reply tables are not repeated: they are in `stories.json` and in the epic (API contract pages).

| Contract | Route | Owner story | Stories that use it | Owner epic |
|---|---|---|---|---|
| C-API02-01 | POST /v1/faces/verify | US-API02-001 | US-API02-002, US-API02-005, US-API02-006, US-API02-007, US-API02-008, US-API02-009, US-API02-010, US-API02-011, US-API02-012, US-API02-013, US-API02-015, US-API02-016, US-API02-017 | Owner: EPIC-API-02 |
| C-API02-02 | POST /v1/faces/identify | US-API02-003 | US-API02-004, US-API02-005, US-API02-006, US-API02-007, US-API02-008, US-API02-009, US-API02-010, US-API02-011, US-API02-012, US-API02-013, US-API02-015, US-API02-016, US-API02-017 | Owner: EPIC-API-02 |
| C-API03-02 | POST /v1/sessions/challenge | US-API03-006 | US-API02-013 (consumes the challenge_id) | Owned by EPIC-API-03; stand-in until it exists |

Used but not owned: C-API03-02 (challenge, owned by EPIC-API-03 US-API03-006). Stand-in until it exists: `FakeLivePerson.consume_challenge` of EPIC-API-01.

## 7a. Security controls (OWASP control table)

The secure coding baseline names the controls; the code letters A01 to A10 are an internal tag. One row per control. A row marked Reuse names the platform class of EPIC-SEC-01 (or the class of the epic that built it) and the sub-task here that wires and proves it. A class marked suggested has a method name that EPIC-SEC-01's LLD may change. {blue}CR-baseline{/blue} marks are kept from the epic.

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | No key, unknown key, revoked key or a console cookie is refused 401 with the same body; no image is processed and no search is made | US-API02-009; both contracts | ApiKeyAuthenticationService.authenticate | ST-API02-009-BE-01 | AC-SEC-API-02-01 | Reuse ApiKeyAuthenticationService (EPIC-SEC-01) |
| A01 | A key whose scope does not allow the route is refused 403 on the route itself | US-API02-009; both contracts | RolePermissionPolicy.allow_key_scope | ST-API02-009-BE-02 | AC-SEC-API-02-02 | Reuse RolePermissionPolicy (EPIC-SEC-01) |
| A01 | The tenant comes from the key only; a tenant name or a foreign group in the body finds nothing | US-API02-009; both contracts | TenantScopeService.scope_for_key | ST-API02-009-BE-03 | AC-SEC-API-02-03 | Reuse TenantScopeService (EPIC-SEC-01) |
| A01 | An ID that exists only in another tenant gets the same reply as an ID that exists nowhere (USER_NOT_ENROLLED) | US-API02-001; C-API02-01 | VerifyService.verify | ST-API02-001-BE-07 | AC-SEC-API-02-16 | New |
| A01 | The reply names only employees of the caller's tenant and group; no template or vector; similarity clamped 0.0 to 1.0 | US-API02-003; C-API02-02 | IdentifyResponsePresenter.present | ST-API02-003-BE-03 | AC-SEC-API-02-15 | New (follows Presenters of EPIC-SEC-01) |
| A01 | {blue}Names of ranked candidates go only to administrator-scope keys; a device key sees the best score and the decision{/blue} | US-API02-003; C-API02-02 | IdentifyResponsePresenter.visible_candidates | ST-API02-003-BE-03 | AC-SEC-API-02-18 | New |
| A01 | The search is filtered by tenant, group and active status, and row-level security returns only that tenant's faces even if the filter is forgotten | US-API02-004; C-API02-02 | DatabaseVectorSearchRepository.nearest | ST-API02-004-BE-03 | AC-SEC-API-02-20 | New (follows Repositories of EPIC-SEC-01) |
| A01 | {blue}A request threshold below the platform minimum is raised or refused; a caller cannot loosen matching{/blue} | US-API02-006; both contracts | DecisionService.effective_threshold | ST-API02-006-BE-02 | AC-SEC-API-02-14 | New |
| A02 | No template, vector, photo, key secret or token in a reply, error or log line; the presenter builds the reply from named fields only | US-API02-012; both contracts | VerifyResponsePresenter.present | ST-API02-001-BE-06 | AC-SEC-API-02-08 | New (follows Presenters of EPIC-SEC-01) |
| A02 | Plain HTTP is refused or redirected before any image is read; database, cache and outside links use secure transport | US-API02-012; both contracts | AppSettings.require_secure_transport | ST-API02-012-BE-02 | AC-SEC-API-02-09 | Reuse AppSettings (EPIC-SEC-01) |
| A02 | Similarity is clamped and no vector leaves the database or the server | US-API02-003; C-API02-02 | IdentifyResponsePresenter.present | ST-API02-003-BE-03 | AC-SEC-API-02-15 | New (follows Presenters of EPIC-SEC-01) |
| A02 | {blue}The names of lookalike staff are not shown to a device key on a non-match{/blue} | US-API02-003; C-API02-02 | IdentifyResponsePresenter.visible_candidates | ST-API02-003-BE-03 | AC-SEC-API-02-18 | New |
| A03 | Every field has type, length, format and range (top_k 1 to 10, threshold range); hostile text stays plain text; unknown fields are refused | US-API02-010; both contracts | VerifyRequest.check_fields | ST-API02-010-BE-01 | AC-SEC-API-02-04 | New (builds on Request schemas of EPIC-SEC-01) |
| A03 | An image is accepted only by content (JPEG, PNG, WebP), within 12 MB and undamaged; INVALID_IMAGE otherwise | US-API02-010; both contracts | ImageCheckService.check_image | ST-API02-010-BE-04 | AC-SEC-API-02-05 | Reuse ImageCheckService (EPIC-SEC-01) |
| A04 | A request over 50 MB compressed is refused 413 before the body is read | US-API02-010; both contracts | BodySizeMiddleware.dispatch | ST-API02-010-BE-06 | AC-SEC-API-02-05 | Reuse BodySizeMiddleware (EPIC-SEC-01) |
| A04 | 600 requests a minute per key by default (429 with Retry-After); used-up allowance gives ALLOWANCE_EXCEEDED; no image work is done | US-API02-011; both contracts | RateLimitService.check_rate | ST-API02-011-BE-01 | AC-SEC-API-02-07 | Reuse RateLimitService (EPIC-SEC-01) |
| A04 | Log row and usage count commit together; a failed multi-step write is undone completely | US-API02-012; both contracts | UnitOfWork.run | ST-API02-008-BE-05 | AC-SEC-API-02-11 | Reuse UnitOfWork (EPIC-SEC-01) |
| A04 | A captured request replayed with a used or expired challenge is refused INVALID_OR_REPLAYED_CHALLENGE; no decision is returned | US-API02-013; both contracts | CheckPipelineService.consume_challenge | ST-API02-013-BE-01 | AC-SEC-API-02-19 | New (uses the challenge service of EPIC-API-03) |
| A04 | {blue}No request field can switch a check off or loosen it; unknown fields are refused{/blue} | US-API02-002; both contracts | IdentifyRequest.check_fields | ST-API02-010-BE-02 | AC-SEC-API-02-17 | New |
| A05 | One standard failure body; no stack, query, path or library name | US-API02-012; both contracts | BaseApiException.to_failure_body | ST-API02-012-BE-01 | AC-SEC-API-02-08 | Reuse BaseApiException (EPIC-SEC-01) |
| A05 | An error inside the key, scope or cache check refuses or answers 503; it never allows the check | US-API02-012; both contracts | api_key_dependency.require_api_key | ST-API02-012-BE-03 | AC-SEC-API-02-11 | Reuse api_key_dependency (EPIC-SEC-01) |
| A06 | The build stops on a critical or high dependency finding that has a fix | US-API02-014 | PipelineGates.dependency_audit | ST-API02-014-BE-03 | AC-SEC-API-02-13 | Reuse Pipeline gates (EPIC-SEC-01) |
| A07 | Repeated wrong keys are limited and alerted; the reply never says whether the key id exists; revoked key refused within 60 seconds | US-API02-009; both contracts | RateLimitService.check_failed_auth | ST-API02-009-BE-04 | AC-SEC-API-02-12 | Reuse RateLimitService (EPIC-SEC-01) |
| A07 | Key lookup compares a hash in constant time; unknown, revoked and malformed keys get one identical reply | US-API02-009; both contracts | ApiKeyAuthenticationService.authenticate | ST-API02-009-BE-01 | AC-SEC-API-02-01 | Reuse ApiKeyAuthenticationService (EPIC-SEC-01) |
| A08 | Model files are checked against their recorded checksum at start-up; a mismatch keeps the service not ready | US-API02-014 | ModelIntegrityService.verify_all | ST-API02-014-BE-02 | AC-SEC-API-02-13 | Reuse ModelIntegrityService (EPIC-SEC-01) |
| A09 | One unchangeable log row per check, accepted, refused or failed, with no image or template | US-API02-008; both contracts | CallRecordService.record | ST-API02-008-BE-04 | AC-SEC-API-02-10 | Reuse CallRecordService (EPIC-API-01) |
| A09 | Refused keys and scopes go to the security log and to the alert counter | US-API02-009; both contracts | AuditService.record_security_event | ST-API02-009-BE-05 | AC-SEC-API-02-12 | Reuse AuditService (EPIC-SEC-01) |
| A09 | {blue}Every reply and log row made while a presence or live-person check is off says the check was not run; the policy change itself is an audited action of EPIC-TEN-06{/blue} | US-API02-002; both contracts | CheckPipelineService.skipped_checks | ST-API02-002-BE-01 | AC-SEC-API-02-17 | New (policy audit: AuditService, EPIC-SEC-01) |
| A10 | A web address where an image is expected is refused INVALID_IMAGE; the server never fetches an image address | US-API02-010; both contracts | PhotoInput.check_photos | ST-API02-010-BE-05 | AC-SEC-API-02-06 | Reuse PhotoInput (EPIC-API-01) |

## 8. Integration and Dependencies

### 8.1 What this epic needs from others

| Need | From (epic) | Status | Used where | How reached (port) | Stand-in until it exists |
|---|---|---|---|---|---|
| Key, tenant, scope, rate and size guards; base exception; audit; settings; image check; model integrity | EPIC-SEC-01 | INTERNAL-CONFIRMED | both routers, main | platform classes | Test doubles in `backend/tests/api/conftest.py` (created by EPIC-API-01) |
| Capture stage, ports and stand-ins, PhotoInput, CallRecordService, rejection codes, decoder and embedder | EPIC-API-01 | INTERNAL-CONFIRMED | CheckPipelineService | files named in 6.0 note | none needed if built in order |
| Presence gate | EPIC-API-04 | INTERNAL-TBD-Future (TBD-API02-01) | CaptureStageService | `PresenceGatePort.assess` | `FakePresenceGate` |
| Live-person check and challenge | EPIC-API-03 | INTERNAL-TBD-Future (TBD-API02-01) | CaptureStageService, CheckPipelineService.consume_challenge | `LivePersonPort` | `FakeLivePerson` |
| Match strictness and policy | EPIC-TEN-06 | INTERNAL-TBD-Future (TBD-API02-02) | DecisionService, CheckPipelineService | `PolicyReaderPort.read` | `DefaultPolicyReader` (0.42; checks on) |
| Check log and usage counter; what counts as a check (Q-014) | EPIC-TEN-07, EPIC-TEN-08 | INTERNAL-TBD-Future (TBD-API02-03) | CallRecordService | `CheckLogPort.write`, `UsageCounterPort.count` | `LoggingCheckLog`, `LoggingUsageCounter` |
| Deactivated employee (FR-013.3 is blue) | EPIC-TEN-02 | INTERNAL-TBD-Future (TBD-API02-04) | DatabaseVectorSearchRepository | column `employees.status` | Filter `status = active`; every employee is active until deactivation exists |
| Rejection-code list and REST conventions | EPIC-API-05 | INTERNAL-TBD-Future (TBD-API02-05) | RejectionReplyPolicy | `RejectionCode` | Annex D D.5 list (EPIC-API-01) |
| Terminal link to ABC's attendance system (Q-009) | EPIC-API-05 | INTERNAL-TBD-Future (TBD-API02-06) | tests only | none: FDAPI returns the result only | `FakeAttendanceSystem` in tests |
| Employees enrolled; keys; tenant limits | EPIC-API-01 or TEN-03; TEN-05; PLT-02 | INTERNAL-CONFIRMED | search and guards | tables of those epics | Seed data |
| PostgreSQL 16 with pgvector HNSW; Redis | Platform | INTERNAL-CONFIRMED | repository, limits, challenge | SQLAlchemy 2 async; Redis client | docker-compose |

### 8.2 TBD-Future references of the stories

| TBD id | What is waiting | Port (named interface) | Stand-in | Resolution trigger |
|---|---|---|---|---|
| TBD-API02-01 | Presence gate (EPIC-API-04) and live-person check (EPIC-API-03) | `PresenceGatePort`, `LivePersonPort` | `FakePresenceGate`, `FakeLivePerson` | Their LLD or build |
| TBD-API02-02 | Match strictness and policy (EPIC-TEN-06) | `PolicyReaderPort.read` | `DefaultPolicyReader` | EPIC-TEN-06 built |
| TBD-API02-03 | Check log and usage (EPIC-TEN-07, EPIC-TEN-08); Q-014 | `CheckLogPort`, `UsageCounterPort` | `LoggingCheckLog`, `LoggingUsageCounter` | Q-014 answered |
| TBD-API02-04 | Deactivation of an employee (FR-013.3, blue) | column `employees.status` read by the repository | Filter on active; all employees active | FR-013.3 confirmed |
| TBD-API02-05 | Rejection-code list (EPIC-API-05) | `RejectionCode`, `RejectionReplyPolicy.reply_for` | List of Annex D D.5 written by EPIC-API-01 | EPIC-API-05 LLD |
| TBD-API02-06 | Terminal link and webhook (EPIC-API-05; Q-009) | none: no webhook is sent | `FakeAttendanceSystem` in tests | Q-009 answered |

### 8.3 What other epics need from this one

| Epic | Needs | Given by (class or file) |
|---|---|---|
| EPIC-TEN-07 | Log rows of every check | `CallRecordService.record` |
| EPIC-TEN-08 | One usage count per check | `UsageCounterPort.count` called by `CallRecordService` |
| EPIC-TEN-10 | Stage timings, outcomes and scores for the accuracy and speed dashboard | log row fields (`CallRow`) |
| EPIC-API-09 | Accuracy, recall and load runs | tests/accuracy, tests/load, test_search_recall.py |
| EPIC-API-07 | Deletion must remove a template from the search | `TemplateIndexRow` is a view of the same table: no copy to clean |
| EPIC-API-03, EPIC-API-04 | `CheckPipelineService` calls their ports in the same order as the enrol path | `CaptureStageService` (EPIC-API-01) |

### 8.4 Risks

| # | Risk | Effect | Mitigation in this design |
|---|---|---|---|
| 1 | Search over 100,000 faces is slower than 5 ms or recall is below 99 percent | Missed matches or slow gates | HNSW with iterative scan, exact scan for small groups, recall and timing test (US-API02-017) |
| 2 | The read-only mapping drifts from the owner table | Search breaks | Mapping lists columns used; a test compares it with the `employees` and `face_templates` models of EPIC-API-01 |
| 3 | Decision threshold is a POC value | Wrong accuracy | Calibrate on ABC pictures (Annex E); threshold is a setting |
| 4 | Stand-in gate or live check reaches production | Spoofs accepted | Stand-in flag refused by the production profile (EPIC-API-01) |
| 5 | Terminal mode and device unknown (Q-008, Q-002, OI-002) | Tier and timing assumptions change | Both routes and all three tiers are built; single-photo tier marked weaker |

## 9. Build order

By dependency, not by story number. Sprint allocation comes at sprint planning.

| Step | Build | Stories | Depends on | Why here |
|---|---|---|---|---|
| 1 | EPIC-SEC-01 platform classes | - | - | Guards and base classes |
| 2 | EPIC-API-01 foundation, tables and capture stage | - | 1 | This epic reuses them |
| 3 | Recognition foundation: door, error, read-only model, settings | 001, 004, 006 | 2 | Needed by the repository and services |
| 4 | Vector-search repository, search mode, group size | 004, 005 | 3 | Core of identify; testable with a database |
| 5 | Decision service and threshold rule | 006 | 3 | Used by both services |
| 6 | Verify and identify services | 001, 003 | 4, 5 | Business rules without HTTP |
| 7 | Check pipeline, challenge step, policy read | 002, 013 | 6 | Joins the stages |
| 8 | Routers, schemas, presenters, timing middleware | 001, 003, 007, 010 | 7 | Thin layer |
| 9 | Log and count wiring, platform guard wiring, start-up check | 008, 009, 011, 012, 014 | 8 | Wraps the routes |
| 10 | Tests: contract, journey, tenant boundary, recall, accuracy, load | 015, 016, 017 | 9 | Proves the rest |
| 11 | Replace stand-ins as API-03, API-04, TEN-06, TEN-07, TEN-08 land | - | other epics | Only the binding in `pipeline_dependency` changes |

## 10. Test plan summary

Counts are taken from the test plan of each story in `STORIES-EPIC-API-02-Recognition-API-v0.1.html`. The S cases also prove the rows of section 7a. Back-end tests are pytest (letter J kept for unit tests); there is no screen, so there are no UX cases and no Vitest or Playwright browser cases.

| Type | Kind | Cases (from stories) | Where it lives |
|---|---|---|---|
| J | Unit (pytest, beside the code) | 19 | `backend/libs/**/test_*.py`, `backend/apps/**/test_*.py` |
| P | API (pytest and httpx against the app) | 23 | `backend/tests/api/` |
| E | End-to-end journey (see open point on Playwright) | 4 | `backend/tests/e2e/` |
| C | Contract (reply against the OpenAPI file) | 28 | `backend/tests/api/` (contract module) |
| S | Security (OWASP tags in 7a, tenant and key boundary) | 26 | `backend/tests/security/` |
| Total |  | 100 |  |

**Cases per story.**

| Story | J | P | E | C | S | Total |
|---|---|---|---|---|---|---|
| US-API02-001 | 4 | 4 | 0 | 1 | 1 | 10 |
| US-API02-002 | 3 | 3 | 0 | 1 | 1 | 8 |
| US-API02-003 | 4 | 4 | 0 | 1 | 2 | 11 |
| US-API02-004 | 1 | 1 | 0 | 1 | 1 | 4 |
| US-API02-005 | 1 | 1 | 0 | 2 | 0 | 4 |
| US-API02-006 | 3 | 3 | 0 | 2 | 1 | 9 |
| US-API02-007 | 2 | 2 | 0 | 2 | 0 | 6 |
| US-API02-008 | 1 | 1 | 0 | 2 | 1 | 5 |
| US-API02-009 | 0 | 0 | 0 | 2 | 4 | 6 |
| US-API02-010 | 0 | 0 | 0 | 2 | 3 | 5 |
| US-API02-011 | 0 | 0 | 0 | 2 | 1 | 3 |
| US-API02-012 | 0 | 0 | 0 | 2 | 3 | 5 |
| US-API02-013 | 0 | 0 | 0 | 2 | 1 | 3 |
| US-API02-014 | 0 | 0 | 0 | 0 | 1 | 1 |
| US-API02-015 | 0 | 2 | 2 | 2 | 0 | 6 |
| US-API02-016 | 0 | 0 | 0 | 2 | 6 | 8 |
| US-API02-017 | 0 | 2 | 2 | 2 | 0 | 6 |

S cases come from the story test plans and cover the codes of section 7a. Journeys: workflows W6 (identify at the gate) and W7 (verify against an employee ID). There are no WF- or IT- ids in the stories of this epic. The accuracy, recall and load runs of US-API02-017 are the first uses of the performance letter F.

## 11. Open points

Each point has a suggested answer in blue. The first group is Appendix B of the epic (numbers kept). The second group (DQ) are design questions found while writing this LLD.

| # | Open point (epic Appendix B) | Suggested answer | Who decides |
|---|---|---|---|
| 1 | Group on identify. FR-015.1 says search across the tenant or the named group; FR-015.4 says only the group named; Annex D lists group_id as the search scope. | {blue}Decide: group_id required (suggested), or whole-tenant search allowed for some keys.{/blue} | Product owner |
| 2 | Threshold in the request. Annex D lets the caller send threshold; FR-009.1 says strictness is adjusted only within limits set by the platform administrator. A caller could loosen matching. | {blue}Ignore the field, or accept it only inside the platform limits and log it (AC-SEC-API-02-14, blue).{/blue} | Product owner, security lead |
| 3 | Reply fields. FR-014.2 wants the threshold used in the reply; Annex D verify reply does not list it. FR-016.3 wants the processing time; Annex D D.1 names X-Request-Id only. The outcome value for a completed non-match is not named (D.2 names matched, rejected, error). | {blue}Add the threshold, the processing time and an outcome value (suggested not_matched) to Annex D.{/blue} | Solution architect |
| 4 | Unknown employee. Annex D D.2 says 404 when the employee is not found; D.5 lists USER_NOT_ENROLLED as a code and D.2 says 422 for a refused check. | {blue}Pick one status for USER_NOT_ENROLLED (suggested 422 with the code).{/blue} | Solution architect |
| 5 | Code names. FR-003.2 says RATE_LIMIT_EXCEEDED; Annex D D.5 says RATE_LIMITED. HLD 13.4 uses LIVENESS_FAILED, not in D.5. FR-031.3 names 413; D.2 has no 413. | {blue}One code list in the OpenAPI file; align FRD, HLD and Annex D.{/blue} | Solution architect |
| 6 | Names of candidates. On a non-match the identify reply returns ranked candidates; this shows the terminal who looks like the person. | {blue}Show the best score only to a device key; show candidates to an administrator-scope key and in the console log (blue criterion).{/blue} | Product owner, ABC |
| 7 | top_k and candidates. Default top_k and whether candidates below the threshold are returned are not stated. | {blue}Suggested default 3; return candidates below the threshold only to administrator-scope keys.{/blue} | Solution architect |
| 8 | Deactivated employees. FR-013.3 (blue) says a deactivated employee is not recognised; the search rule is not written in FR-015. | {blue}Exclude them in the search filter (blue criterion).{/blue} | Product owner |
| 9 | Both frames and image sent. Precedence not stated (FR-031.2 says frames activates burst, image single). | {blue}Suggested: frames wins; refuse a mismatch with 400.{/blue} | Solution architect |
| 10 | Switching checks off. FR-014.4 allows the tenant policy to switch presence and live-person checks off; who may do it, and whether the reply says so, is not stated. Switching off weakens attendance fraud protection. | {blue}Platform administrator only, audited, shown in the reply (blue criterion).{/blue} | Product owner, ABC |
| 11 | Timing figures. FR-016.2 says 145 to 180 ms CPU; FR-043.5 and HLD say 104 ms (1:N) and 61 ms (1:1) measured in the POC; p95 under 250 ms. Q-007 end-to-end under 1 second is an assumption. All are targets (OI-005). | {blue}State which figure is the acceptance figure in the FRD; validate on ABC's site (Annex E).{/blue} | Product owner |
| 12 | Webhook. Annex D D.6 and HLD INT-02 describe a signed webhook; the secure coding baseline (section 3 and SC-A08-07) says no callbacks or webhooks, and the Q-009 suggestion is that the terminal passes the result on. | {blue}Settle with Q-009; if no webhook, remove D.6; if yes, baseline control SC-A08-07 changes.{/blue} | ABC (Q-009), project owner |
| 13 | Counting. Q-014 is open on whether refused checks count; W6 and W7 write a count on every outcome. | {blue}Follow the Q-014 suggestion (every processed check counts once, including refused ones).{/blue} | ABC (Q-014) |
| 14 | Mode and device. Q-008 (identify or verify), Q-002 and OI-002 (device, photos per check, dwell rule) block the choice of tier and the integration guide. | {blue}Answer before LLD.{/blue} | ABC |
| 15 | Roles. No console role calls these routes. Role rules for Platform Support and Viewer do not apply to /v1; only log rows are visible (EPIC-TEN-07). | {blue}State that /v1 accepts keys only.{/blue} | Solution architect |
| 16 | Similarity range. FR-014.2 says 0.0 to 1.0; cosine similarity can be negative. | {blue}Clamp to 0.0 to 1.0 in the reply.{/blue} | Solution architect |
| 17 | Security gaps from the baseline. G-1 (effort), G-2 and Q-018 (no penetration test), G-5 (plain vector); TLS version differs (FR-044.2 says 1.3, HLD says 1.2 or higher). | {blue}As suggested in the baseline section 8; decide the TLS minimum.{/blue} | Project owner, ABC |

**Design questions (DQ)**

| # | Design question | Suggested answer | Who decides |
|---|---|---|---|
| DQ-01 | `vector_search` sits in `libs/recognition` but reads a table owned by `libs/employees` (rules B3 and B6). | {blue}Read-only mapping `TemplateIndexRow` in `libs/recognition`, tested against the owner models. Alternative: query in `employees` behind a port filled by `libs/pipeline`.{/blue} | Solution architect |
| DQ-02 | Skeleton routers use prefixes /verify and /identify; the contract paths are /v1/faces/verify and /v1/faces/identify. | {blue}Change the prefix to /faces and the routes to /verify and /identify. The OpenAPI file wins over Annex D.{/blue} | Solution architect |
| DQ-03 | Verify computes the similarity in SQL so the stored vector never leaves the database. | {blue}Accept; the unit tests use a fake repository.{/blue} | Solution architect |
| DQ-04 | Exact scan for groups under about 5,000 faces: leave to the planner or force it. | {blue}Force it with a session setting chosen by `SearchModePolicy`; cache the group size for 60 seconds.{/blue} | Solution architect |
| DQ-05 | The header name and the field for processing time are not in Annex D. | {blue}Header `X-Processing-Ms` and field `processing_ms`.{/blue} | Solution architect |
| DQ-06 | The log row of EPIC-TEN-07 may need more fields than `CallRow` (matched, threshold, checks skipped). | {blue}Add the fields to `CallRow`; EPIC-TEN-07 reads the same row.{/blue} | Tech lead |
| DQ-07 | Device keys and administrator-scope keys decide who sees candidate names. | {blue}Scope names `device` and `admin`; one table of scope by route in Annex D.{/blue} | Product owner |
| DQ-08 | When Redis is down the rate limit falls back to the in-process counter (DR-15), a burst whose challenge cannot be checked is refused, and key lookups go to the database (HLD 13.4). | {blue}Platform behaviour of EPIC-SEC-01; this epic adds a test that no check is allowed without the challenge and limit checks.{/blue} | Solution architect |

## 12. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the LLD (pass 1: document, no pseudo-code files yet). |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.
