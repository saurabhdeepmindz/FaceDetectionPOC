# LLD EPIC-API-03 Live-Person Check

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this epic has no screen.

## 1. Purpose, scope and status

This LLD designs EPIC-API-03 Live-Person Check: the burst check with two models and five ordered decision rules, the single-photo fallback, the infrared hook, the standalone call `POST /v1/faces/liveness` and the single-use challenge `POST /v1/sessions/challenge` (FR-017 to FR-020; workflows W6, W7, W8; module M005). The check runs inside enrol, verify and identify as well as alone. A spoof returns one reason code; no template is computed for a spoof. Back end only (`recognition_api`, `libs/liveness`, `libs/ml_runtime`, `libs/pipeline`, `libs/cache`).

| Source | Version |
|---|---|
| Epic | EPIC-API-03 epic v0.1 (`epic.json`), 5 Dec 2026 |
| Stories | stories v0.1 (`stories.json`), 16 stories, 2 contract(s) owned |
| HLD | FDAPI HLD v0.9 and Annexes C (data model), D (API), G (security) |
| Security baseline | secure coding baseline v0.1 (`docs/foundation/SECURITY-BASELINE-v0.1.md`); EPIC-SEC-01 LLD not yet written (platform classes are cited by the names in its epic section 9c) |
| Project structure | FDAPI Project Structure v0.2 (rules B1 to B18) and the skeleton under `source-code/backend` |
| Skill | create-epic-lld v1.4 |

**Counts.**

| Item | Count |
|---|---|
| Stories | 16 (13 back end, 3 integration or test) |
| Contracts owned here | 2 (C-API03-01, C-API03-02) |
| Contracts reference-only (owned elsewhere) | 0 (both contracts of this epic are owned here) |
| Screens | 0 (API-only epic) |
| Slices | 7 (6.0 foundation excluded) |
| File-table rows | 50 (43 new, 7 extend, 0 keep; 16 of them are test files) |
| Classes and modules named (non-test) | 33 |
| Platform classes reused (wiring rows) | 22 |
| Reserved sub-tasks | 72 |
| Acceptance criteria | 20 functional and 19 security (AC-SEC) |

**In scope.** Burst check, decision rules and settings; single-photo tier; infrared hook; the standalone route; the challenge route and store; the fail-closed rule; the model and signal ports with back-ends; the adapter that satisfies `LivePersonPort`; the log and alert wiring; the platform guard wiring; tests including APCER and BPCER.

**Out of scope.** The presence gate and detector (EPIC-API-04); enrol, verify and identify (EPIC-API-01, EPIC-API-02); the tenant switches (EPIC-PLT-02) and the policy screen (EPIC-TEN-06); the log viewer and counters (EPIC-TEN-07, EPIC-TEN-08); the rejection-code list (EPIC-API-05); 3D mask defence unless ABC asks (HLD 12.2, Q-SEC-01).

**Status.** Draft v0.1 for review. Pass 1 only (this document); the pseudo-code files follow when the LLD is accepted.

## 2. Approach in plain words

- **Reuse first.** Every file named below was looked up with `ls` in `source-code/backend`. The skeleton holds empty stubs only: routers with a prefix, empty library doors (`__init__.py` with an empty `__all__`), and empty folders with `.gitkeep`. No class has a body yet, so most rows are "new" or "extend".
- **Thin routers.** A router checks the guard, validates the schema and makes one service call. No repository and no database tool is imported (rule B4).
- **Small classes.** A service that would pass 250 lines, or a method that would pass 30 lines, is split here at design time. The slice tables name the split.
- **One owner per contract.** Each contract of this epic has one owner story (section 7). A contract owned by another epic is reference-only here: "owned by EPIC-X C-...; stand-in until it exists".
- **Assume, never block.** Work owned by a later or parallel epic is reached through a named port with a stand-in (section 8). Each port is a `typing.Protocol`; the real class of the other epic satisfies it without an adapter file.
- **Security controls are named, not redesigned.** The shared controls (key guard, tenant filter, validation base, rate limit, audit writer, error body) belong to EPIC-SEC-01. This LLD names the platform class and wires it. EPIC-SEC-01's LLD is written in parallel; a method name used here for a platform class is a suggestion until that LLD fixes it.
- **Test type letters.** J = back-end unit test (pytest; the stories keep the letter J from the skill), P = API test (pytest with httpx), E = end-to-end journey, C = contract test, S = security test. A module of functions (for example `api_key_dependency`) is written `module.function` in the Class.method columns.

**Design in one paragraph.** `libs/liveness` holds decision logic only: `LivenessCheckService` chooses the tier, `BurstLivenessService` and `SinglePhotoLivenessService` produce a verdict, `BurstDecisionPolicy` applies the five rules, `InfraredHookService` can only make a pass fail, `ChallengeService` issues and consumes the challenge. Everything that needs `onnxruntime` or `cv2` is behind three ports in `libs/ml_runtime`. `LivePersonStageService` (libs/pipeline) makes the liveness library satisfy the `LivePersonPort` that EPIC-API-01 defined, so enrol, verify and identify call the same code as the standalone route. All thresholds are settings in `config/liveness.py`; no request field can change one.

## 3. Reuse and change register

Platform means the item serves every epic and is built or owned by EPIC-SEC-01 or another shared epic. Domain means it belongs to this epic. Action: keep, extend, replace, new, reuse, stand-in.

| Item | Platform or domain | Exists today (seen with ls) | Action | Where and why |
|---|---|---|---|---|
| routers/liveness/liveness_router.py | Domain | Yes: stub with prefix /liveness | extend | Prefix becomes /faces and the route /liveness, giving `/v1/faces/liveness` (C-API03-01). |
| routers/liveness/challenge_router.py | Domain | No (folder exists) | new | Prefix /sessions, route /challenge, giving `/v1/sessions/challenge` (C-API03-02). |
| apps/recognition_api/main.py, dependencies/pipeline_dependency.py | Platform (shared) | main.py yes (stub); pipeline_dependency no | extend (file created by EPIC-API-01) | Adds the two routers and `get_liveness_pipeline`. |
| libs/liveness | Domain | Yes: `__init__.py` with empty `__all__` | extend (door) and new files | Services, policies, ports, enums, errors. |
| libs/ml_runtime: live-person model, burst signals and infrared ports and back-ends | Platform (shared) | Yes: `__init__.py` only | new files; extend (factory, fakes created by EPIC-API-01) | B16 and B18. |
| libs/cache: challenge store | Platform (shared lib) | Yes: `__init__.py` only | new file (epic-specific class in a shared library) | Layer 2 is below liveness (layer 3): allowed. |
| libs/pipeline: LivePersonStageService, LivenessOnlyPipelineService | Domain (application core) | Yes: empty door | new files | Adapter and the standalone pipeline. |
| Pipeline ports and stand-ins, CaptureStageService, PhotoInput, CallRecordService, RejectionCode | Platform (shared) | No | reuse | Built by EPIC-API-01. |
| Key, tenant and rate guards; body-size middleware; base exception; image check; audit; metrics and alerts; settings; unit of work | Platform | No | reuse | EPIC-SEC-01; wired in 6.6. |
| Presence gate | Domain of EPIC-API-04 | No | stand-in | `FakePresenceGate` (EPIC-API-01). |
| Tenant switches and weaker-tier flag | Domain of EPIC-PLT-02 and EPIC-TEN-06 | No | stand-in | `DefaultPolicyReader` (standalone on, infrared off, weaker tier allowed). |
| config/liveness.py | Domain | Folder with `.gitkeep` only | new | Rule B12. |
| tests/api, e2e, security, accuracy, data | Domain | Yes: folders with `.gitkeep` only; datasets.json exists | new files; extend (datasets.json) | See section 6.7. |
| structure.config.json | Platform | Yes | keep | `liveness`, `cache`, `ml_runtime`, `pipeline` already in layers. |

{blue}Register change (suggested):{/blue} the epic section 9c lists a `challenge service` in `libs/liveness/services` and `libs/cache`. This LLD names the two parts: `ChallengeService` (rules, in `libs/liveness`) and `RedisChallengeStoreService` (the one atomic read-and-delete, in `libs/cache`), joined by `ChallengeStorePort`. The three model ports are new names (the epic lists only 'models behind a port').

## 4. Architecture

### 4.1 Back-end diagram

**Back end of the live-person check**

```mermaid
flowchart LR
    T[Terminal or integrator app] -->|HTTPS, X-API-Key| LR[liveness_router.check]
    T --> CR[challenge_router.issue]
    LR --> G[Guards: key, tenant, limit, size]
    CR --> G
    LR --> LO[LivenessOnlyPipelineService]
    LO --> K[CaptureStageService from EPIC-API-01]
    K --> PG[PresenceGatePort]
    K --> LP[LivePersonPort]
    LP --> ST[LivePersonStageService]
    ST --> CH[ChallengeService]
    CH --> CS[ChallengeStorePort]
    CS --> RD[(Redis)]
    ST --> LC[LivenessCheckService]
    LC --> BL[BurstLivenessService]
    LC --> SP[SinglePhotoLivenessService]
    LC --> IR[InfraredHookService]
    BL --> BD[BurstDecisionPolicy]
    BL --> MP[LivePersonModelPort and BurstSignalsPort]
    SP --> MP
    IR --> IP[InfraredStatsPort]
    LO --> REC[CallRecordService]
    ST --> SA[SpoofAttemptService]
    CR --> CH
```

### 4.2 Lifecycles

**Request states of the standalone call (US-API03-001)**

```mermaid
stateDiagram-v2
    [*] --> Received
    Received --> Denied: 401, 403, 413, 429
    Received --> Checked: guards and schema pass
    Checked --> Answered_live: live verdict, 200
    Checked --> Answered_not_live: spoof reason, 200 or 422
    Checked --> Answered_failed: 503, never allowed
    Answered_live --> [*]
    Answered_not_live --> [*]
    Denied --> [*]
    Answered_failed --> [*]
```

### 4.3 Front-end folders

None. This is an API-only epic: no page, component or feature folder under `frontend/src` is added or changed. The console features that read the data written here (employee list, audit log, usage) belong to EPIC-TEN-02, EPIC-TEN-07 and EPIC-TEN-08.

### 4.4 Back-end folders touched

| Folder | Layer (rule B3) | What goes in |
|---|---|---|
| backend/apps/recognition_api/{routers/liveness,schemas/liveness,presenters,dependencies} | apps | Two routes, shapes, presenter |
| backend/libs/pipeline | application core (layer 4) | LivePersonStageService, LivenessOnlyPipelineService |
| backend/libs/liveness | domain (layer 3) | Tier services, decision policy, challenge, ports, enums, errors |
| backend/libs/ml_runtime | technical (layer 2) | Model, burst-signal and infrared back-ends behind ports |
| backend/libs/cache | technical (layer 2) | Challenge store back-end |
| backend/config | - | liveness.py |
| backend/tests/{api,e2e,security,accuracy,data} | - | Tests |

## 5. Data

This epic adds no table and no migration. The challenge lives in Redis for 45 seconds. The only write is the log row of EPIC-TEN-07, made through the port of EPIC-API-01.

| Story | Reads | Writes | Note |
|---|---|---|---|
| US-API03-001 | tenant switch (policy) | log row | No employee data is read or written |
| US-API03-002 | none | none | Photos stay in memory |
| US-API03-003 | settings | none | Thresholds are settings |
| US-API03-004 | none | none | Tier 1 |
| US-API03-005 | tenant switch (policy) | none | Tier 3 |
| US-API03-006 | Redis challenge | Redis challenge (put, read and delete) | 45 seconds, bound to tenant |
| US-API03-007 | Redis availability | log row (downgrade mark) | Fail closed |
| US-API03-008 | Redis counter | log row; Redis counter; alert | No image in any row |
| US-API03-009 to US-API03-013 | api_keys (hash), tenants (status), counters, model checksums | security log | Platform guards |
| US-API03-014 to US-API03-016 | test tenants and labelled sets | test data | Tests only |

## 6. Slices

Slice 6.0 is the thin foundation. Slices 6.1 to 6.7 are vertical. Every story is in at least one slice. Sub-task ids are `ST-API03-<story no>-<BE|IN>-<nn>`; there is no front-end sub-task in this epic.

### 6.0 Foundation (thin)

Stories: US-API03-001, US-API03-002, US-API03-003, US-API03-006. What EPIC-API-03 adds before the slices: the liveness door and its contract (`LivePersonCheckPort`), the pass codes, the two exceptions, the settings of every threshold, and the model ports. The pipeline ports, stand-ins, `PhotoInput`, `CaptureStageService`, `CallRecordService` and `RejectionCode` come from EPIC-API-01.

**File table.** Action: keep = exists and is not changed; extend = exists (checked with `ls`) and gets new content; new = does not exist yet.

| File | Action | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/libs/liveness/__init__.py` | extend (empty door today) | __all__ = LivenessCheckService, ChallengeService, LivePersonCheckPort, LivenessVerdict | US-API03-001 | - | `ST-API03-001-BE-01` |
| `backend/libs/liveness/ports/live_person_check_port.py` | new | LivePersonCheckPort.check; LivenessInput; LivenessVerdict | US-API03-001 | C-API03-01 | `ST-API03-001-BE-02` |
| `backend/libs/liveness/enums/live_pass_code_enum.py` | new | LivePassCode (LIVE_MULTI_FRAME_VERIFIED, LIVE_CHALLENGE_FLOW_VERIFIED, LIVE_PASSIVE_VERIFIED) | US-API03-003 | - | `ST-API03-003-BE-01` |
| `backend/libs/liveness/errors/spoof_rejected_exception.py` | new | SpoofRejectedException.__init__ | US-API03-003 | C-API03-01 | `ST-API03-003-BE-02` |
| `backend/libs/liveness/errors/invalid_challenge_exception.py` | new | InvalidChallengeException.__init__ | US-API03-006 | C-API03-02 | `ST-API03-006-BE-01` |
| `backend/config/liveness.py` | new | LivenessSettings (rule thresholds, challenge life 45 s, infrared contrast 14 and brightness 20 to 245, frames 2 to 5) | US-API03-003 | - | `ST-API03-003-BE-03` |
| `backend/libs/ml_runtime/ports/live_person_model_port.py` | new | LivePersonModelPort.score | US-API03-002 | - | `ST-API03-002-BE-01` |
| `backend/libs/ml_runtime/ports/burst_signals_port.py` | new | BurstSignalsPort.burst_signals; BurstSignals | US-API03-002 | - | `ST-API03-002-BE-02` |
| `backend/libs/ml_runtime/ports/infrared_stats_port.py` | new | InfraredStatsPort.infrared_stats; InfraredStats | US-API03-005 | - | `ST-API03-005-BE-01` |
| `backend/libs/ml_runtime/factory.py` | extend (created by EPIC-API-01) | MlFactory.live_person_model; MlFactory.burst_signals; MlFactory.infrared_stats | US-API03-002 | - | `ST-API03-002-BE-03` |
| `backend/libs/ml_runtime/ports/ml_fakes.py` | extend (created by EPIC-API-01) | FakeLivePersonModel.score; FakeBurstSignals.burst_signals; FakeInfraredStats.infrared_stats | US-API03-002 | - | `ST-API03-002-BE-04` |

B16 and B18: `onnxruntime` and `cv2` are imported only in `libs/ml_runtime`. The two live-person models and the optical-flow analysis therefore sit behind the three ports above; `libs/liveness` holds only decision logic and never names a back-end.

### 6.1 Standalone live-person call

Stories: US-API03-001. `POST /v1/faces/liveness` (contract C-API03-01): the live-person check alone. No search, no match, no template, no enrolled employee needed. The reply states the tier that ran. A tenant switch can turn the call off.

**File table.** Action: keep = exists and is not changed; extend = exists (checked with `ls`) and gets new content; new = does not exist yet.

| File | Action | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/apps/recognition_api/routers/liveness/liveness_router.py` | extend (stub with prefix /liveness today) | liveness_router.check | US-API03-001 | C-API03-01 | `ST-API03-001-BE-03` |
| `backend/apps/recognition_api/schemas/liveness/liveness_response_schema.py` | new | LivenessResponse.from_verdict; LivenessData | US-API03-001 | C-API03-01 | `ST-API03-001-BE-04` |
| `backend/apps/recognition_api/presenters/liveness_response_presenter.py` | new | LivenessResponsePresenter.present; LivenessResponsePresenter.visible_signals | US-API03-001 | C-API03-01 | `ST-API03-001-BE-05` |
| `backend/libs/pipeline/services/liveness_only_pipeline_service.py` | new | LivenessOnlyPipelineService.run | US-API03-001 | C-API03-01 | `ST-API03-001-BE-06` |
| `backend/apps/recognition_api/dependencies/pipeline_dependency.py` | extend (created by EPIC-API-01) | pipeline_dependency.get_liveness_pipeline | US-API03-001 | C-API03-01 | `ST-API03-001-BE-07` |
| `backend/libs/pipeline/services/test_liveness_only_pipeline_service.py` | new | TestLivenessOnly.test_switch_off_is_forbidden; TestLivenessOnly.test_no_employee_fields_in_reply; TestLivenessOnly.test_stops_after_live_step; TestLivenessOnly.test_tier_always_stated | US-API03-001 | C-API03-01 | `ST-API03-001-BE-08` |
| `backend/tests/api/test_liveness_contract.py` | new | TestLivenessContract.test_reply_matches_openapi (one case per story, both routes) | US-API03-001 | C-API03-01; C-API03-02 | `ST-API03-001-BE-09` |

**Platform classes reused here** (built by another epic, not rebuilt; the sub-task here is the wiring and the test that proves the control).

| Class and method | Built by (epic and file) | Wired in | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| CaptureStageService.run | backend/libs/pipeline/services/capture_stage_service.py (EPIC-API-01) | LivenessOnlyPipelineService.run (decode, gate, live person; no embed) | US-API03-001 | C-API03-01 | `ST-API03-001-BE-10` |
| PolicyReaderPort.read | backend/libs/pipeline/ports/policy_reader_port.py (EPIC-API-01; PolicyService by EPIC-TEN-06; switch from EPIC-PLT-02) | LivenessOnlyPipelineService.run (standalone switch) | US-API03-001 | - | `ST-API03-001-BE-11` |

**Steps: LivenessOnlyPipelineService.run (US-API03-001)**

| # | Step | Calls (Class.method) |
|---|---|---|
| 1 | Read the tenant switch for the standalone call; when it is off refuse with FORBIDDEN and run nothing (blue; stand-in: on). | PolicyReaderPort.read |
| 2 | Consume the challenge if one was sent. | LivePersonPort.consume_challenge |
| 3 | Decode the photos and run the presence gate with the check profile. Open point 5 of the epic asks whether the gate applies; HLD 12.4 says it does. | CaptureStageService.run |
| 4 | Run the live-person service for the tier chosen by the input (burst, single photo, infrared added). The call ends here: no embedding, no search, no storage. | LivenessCheckService.check |
| 5 | Record the call once, including a refusal. | CallRecordService.record |
| 6 | Build the reply: verdict, tier, score band, reason code. Full signals only for administrator-scope keys and the log. | LivenessResponsePresenter.present |

**Standalone call, key flow**

```mermaid
sequenceDiagram
    participant C as Caller
    participant R as liveness_router.check
    participant G as Guards (EPIC-SEC-01)
    participant P as LivenessOnlyPipelineService
    participant K as CaptureStageService
    participant S as LivenessCheckService
    participant L as CallRecordService
    C->>R: POST /v1/faces/liveness
    R->>G: key, tenant, limit, size
    R->>P: run(command)
    P->>K: run(photos, check profile)
    K->>S: check(input)
    S-->>K: LivenessVerdict
    K-->>P: verdict
    P->>L: record(outcome)
    P-->>R: LivenessVerdict
    R-->>C: 200 with is_live, tier, score band, reason
```

### 6.2 Burst check and the decision rules

Stories: US-API03-002, US-API03-003. Tier 2: two models score each photo, the burst is analysed for frozen frames, rigid flat motion, small movement and glare, and the first rule that fires decides. Each outcome has one reason code. This is the real work behind the `LivePersonPort` of EPIC-API-01.

**File table.** Action: keep = exists and is not changed; extend = exists (checked with `ls`) and gets new content; new = does not exist yet.

| File | Action | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/libs/liveness/services/burst_liveness_service.py` | new | BurstLivenessService.check; BurstLivenessService._score_frames; BurstLivenessService._majority | US-API03-002 | C-API03-01 | `ST-API03-002-BE-05` |
| `backend/libs/liveness/policies/burst_decision_policy.py` | new | BurstDecisionPolicy.decide; BurstDecisionPolicy._rule_frozen; BurstDecisionPolicy._rule_appearance; BurstDecisionPolicy._rule_planar; BurstDecisionPolicy._rule_borderline; BurstDecisionPolicy._rule_glare | US-API03-003 | C-API03-01 | `ST-API03-003-BE-04` |
| `backend/libs/liveness/services/liveness_check_service.py` | new | LivenessCheckService.check; LivenessCheckService._choose_tier; LivenessCheckService._combine | US-API03-002 | C-API03-01 | `ST-API03-002-BE-06` |
| `backend/libs/pipeline/services/live_person_stage_service.py` | new | LivePersonStageService.consume_challenge; LivePersonStageService.check | US-API03-002 | C-API03-01 | `ST-API03-002-BE-07` |
| `backend/libs/ml_runtime/services/minifasnet_live_person_service.py` | new | MiniFasNetLivePersonService.score; MiniFasNetLivePersonService._load_pair | US-API03-002 | - | `ST-API03-002-BE-08` |
| `backend/libs/ml_runtime/services/opencv_burst_signals_service.py` | new | OpenCvBurstSignalsService.burst_signals; OpenCvBurstSignalsService._face_change; OpenCvBurstSignalsService._flow; OpenCvBurstSignalsService._landmark_motion; OpenCvBurstSignalsService._glare | US-API03-002 | - | `ST-API03-002-BE-09` |
| `backend/libs/liveness/services/test_burst_liveness_service.py` | new | TestBurstLiveness.test_two_to_five_frames; TestBurstLiveness.test_majority_of_photos; TestBurstLiveness.test_burst_is_default; TestBurstLiveness.test_tier_and_score_in_verdict | US-API03-002 | - | `ST-API03-002-BE-10` |
| `backend/libs/liveness/policies/test_burst_decision_policy.py` | new | TestBurstDecision.test_rules_in_order; TestBurstDecision.test_first_rule_wins; TestBurstDecision.test_pass_codes | US-API03-003 | - | `ST-API03-003-BE-05` |

**Platform classes reused here** (built by another epic, not rebuilt; the sub-task here is the wiring and the test that proves the control).

| Class and method | Built by (epic and file) | Wired in | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| RejectionReplyPolicy.reply_for | backend/libs/common/policies/rejection_reply_policy.py (EPIC-API-01 stand-in; list owned by EPIC-API-05) | SpoofRejectedException (code, message and hint; no threshold or model name) | US-API03-003 | C-API03-01 | `ST-API03-003-BE-06` |

**Steps: BurstLivenessService.check (US-API03-002)**

| # | Step | Calls (Class.method) |
|---|---|---|
| 1 | Check the frame count against 2 to 5; otherwise 400 naming frames (the schema stops it first; this is the second lock). | LivenessSettings |
| 2 | Score each photo with both models through the port; take the mean, the lowest and the share labelled real (majority). | LivePersonModelPort.score; BurstLivenessService._majority |
| 3 | Ask the signal port for the largest pixel change inside the face, the rigidity and speed of the face flow against its surround, the landmark movement and the glare. | BurstSignalsPort.burst_signals |
| 4 | Pass scores and signals to the decision rules. | BurstDecisionPolicy.decide |
| 5 | Return tier 2, score and reason; keep the signals for the log only. Pass code is LIVE_CHALLENGE_FLOW_VERIFIED when a valid challenge was used, otherwise LIVE_MULTI_FRAME_VERIFIED. | LivenessVerdict |

**Steps: BurstDecisionPolicy.decide: rules in order, first that fires decides (US-API03-003)**

| # | Step | Calls (Class.method) |
|---|---|---|
| 1 | Rule 1, frozen or duplicated frames: largest pixel change inside the face below 0.45. | BurstDecisionPolicy._rule_frozen (STATIC_REPLAY_DETECTED) |
| 2 | Rule 2, appearance: mean real score below 0.58, or any photo below 0.42, or fewer than half the photos real. | BurstDecisionPolicy._rule_appearance (SPOOF_DETECTED_MULTI_FRAME_PAD) |
| 3 | Rule 3, flat rigid motion: rigidity at or above 0.88, face flow speed at or above 1.2 and mean score below 0.85. | BurstDecisionPolicy._rule_planar (PLANAR_MOTION_SPOOF_DETECTED) |
| 4 | Rule 4, borderline: score 0.58 to 0.78, landmark movement below 0.0022 and glare above 0.08. | BurstDecisionPolicy._rule_borderline (BORDERLINE_LOW_MOTION_SPOOF) |
| 5 | Rule 5, screen glare: mean score below 0.72 and glare above 0.14. | BurstDecisionPolicy._rule_glare (SCREEN_GLARE_SPOOF_SUSPECTED) |
| 6 | None fired: live, with the pass code. Every value above is a setting read from `LivenessSettings` (POC default, calibrated on ABC pictures); a caller can never change one. | LivePassCode |

**Decision rules of the burst**

```mermaid
flowchart TD
    S[Scores and signals] --> R1{Rule 1 frozen frames}
    R1 -->|yes| X1[STATIC_REPLAY_DETECTED]
    R1 -->|no| R2{Rule 2 appearance}
    R2 -->|yes| X2[SPOOF_DETECTED_MULTI_FRAME_PAD]
    R2 -->|no| R3{Rule 3 flat rigid motion}
    R3 -->|yes| X3[PLANAR_MOTION_SPOOF_DETECTED]
    R3 -->|no| R4{Rule 4 borderline and still}
    R4 -->|yes| X4[BORDERLINE_LOW_MOTION_SPOOF]
    R4 -->|no| R5{Rule 5 screen glare}
    R5 -->|yes| X5[SCREEN_GLARE_SPOOF_SUSPECTED]
    R5 -->|no| OK[LIVE_MULTI_FRAME_VERIFIED or LIVE_CHALLENGE_FLOW_VERIFIED]
```

`LivePersonStageService` is the adapter that makes `LivenessCheckService` satisfy the `LivePersonPort` of EPIC-API-01 (consume challenge, then check). It replaces `FakeLivePerson` in `pipeline_dependency`. It also holds the fail-closed rule of slice 6.4.

### 6.3 Single-photo fallback and infrared hook

Stories: US-API03-004, US-API03-005. Tier 1 for terminals that cannot send a burst (weaker, marked in the reply) and tier 3, the optional infrared image, switched on per tenant. A failed infrared check overrides a pass.

**File table.** Action: keep = exists and is not changed; extend = exists (checked with `ls`) and gets new content; new = does not exist yet.

| File | Action | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/libs/liveness/services/single_photo_liveness_service.py` | new | SinglePhotoLivenessService.check | US-API03-004 | C-API03-01 | `ST-API03-004-BE-01` |
| `backend/libs/liveness/services/infrared_hook_service.py` | new | InfraredHookService.check; InfraredHookService.combine | US-API03-005 | C-API03-01 | `ST-API03-005-BE-02` |
| `backend/libs/ml_runtime/services/opencv_infrared_stats_service.py` | new | OpenCvInfraredStatsService.infrared_stats | US-API03-005 | - | `ST-API03-005-BE-03` |
| `backend/libs/liveness/services/test_single_photo_liveness_service.py` | new | TestSinglePhoto.test_passes_at_058; TestSinglePhoto.test_print_or_screen_refused; TestSinglePhoto.test_marked_weaker_tier | US-API03-004 | - | `ST-API03-004-BE-02` |
| `backend/libs/liveness/services/test_infrared_hook_service.py` | new | TestInfraredHook.test_flat_surface_refused; TestInfraredHook.test_fail_overrides_pass; TestInfraredHook.test_switch_off_ignored_and_said | US-API03-005 | - | `ST-API03-005-BE-04` |

**Platform classes reused here** (built by another epic, not rebuilt; the sub-task here is the wiring and the test that proves the control).

| Class and method | Built by (epic and file) | Wired in | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| PolicyReaderPort.read | backend/libs/pipeline/ports/policy_reader_port.py (EPIC-API-01; switch from EPIC-PLT-02, FR-003.3 blue) | LivenessCheckService._choose_tier (infrared switch comes in the input) | US-API03-005 | - | `ST-API03-005-BE-05` |

**Steps: SinglePhotoLivenessService.check (US-API03-004)**

| # | Step | Calls (Class.method) |
|---|---|---|
| 1 | Decode is done by the capture stage; take the one image. | LivenessInput |
| 2 | Score it with both models. | LivePersonModelPort.score |
| 3 | Compare the real score with 0.58 (a setting). At or above: LIVE_PASSIVE_VERIFIED. Below: SPOOF_DETECTED_PASSIVE_PAD. | LivenessSettings |
| 4 | Return tier 1 and the reason; the presenter marks tier 1 as the weaker check. | LivenessVerdict |

**Steps: InfraredHookService (US-API03-005)**

| # | Step | Calls (Class.method) |
|---|---|---|
| 1 | Read the tenant switch for infrared (it arrives in the input; blue; stand-in: off). If off, ignore the image and note it in the reply. | LivenessInput |
| 2 | Measure contrast and mean brightness. | InfraredStatsPort.infrared_stats |
| 3 | Contrast below 14 or brightness outside 20 to 245: IR_FLAT_SURFACE_SPOOF; no live face: IR_NO_LIVE_FACE. | InfraredHookService.check |
| 4 | Combine with the other tiers: a failed infrared check overrides a pass of the burst or single photo. | InfraredHookService.combine |

### 6.4 Single-use challenge and fail-closed rules

Stories: US-API03-006, US-API03-007. `POST /v1/sessions/challenge` (contract C-API03-02) gives a challenge that lives 45 seconds and works once, bound to the tenant. When the cache is down a burst whose challenge cannot be checked is refused and never let through; the rate limit falls back to the in-process counter (DR-15) and limits the burst, it does not refuse it by itself.

**File table.** Action: keep = exists and is not changed; extend = exists (checked with `ls`) and gets new content; new = does not exist yet.

| File | Action | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/apps/recognition_api/routers/liveness/challenge_router.py` | new (folder routers/liveness exists) | challenge_router.issue | US-API03-006 | C-API03-02 | `ST-API03-006-BE-02` |
| `backend/apps/recognition_api/schemas/liveness/challenge_response_schema.py` | new | ChallengeResponse.from_challenge | US-API03-006 | C-API03-02 | `ST-API03-006-BE-03` |
| `backend/libs/liveness/services/challenge_service.py` | new | ChallengeService.issue; ChallengeService.consume; ChallengeService._flash_sequence | US-API03-006 | C-API03-02 | `ST-API03-006-BE-04` |
| `backend/libs/liveness/ports/challenge_store_port.py` | new | ChallengeStorePort.put; ChallengeStorePort.take | US-API03-006 | C-API03-02 | `ST-API03-006-BE-05` |
| `backend/libs/cache/services/redis_challenge_store_service.py` | new (libs/cache holds only its door today) | RedisChallengeStoreService.put; RedisChallengeStoreService.take (read and delete in one step, 45 s expiry) | US-API03-006 | C-API03-02 | `ST-API03-006-BE-06` |
| `backend/apps/recognition_api/main.py` | extend (also touched by EPIC-API-01 and EPIC-API-02) | main.create_app (include the liveness and challenge routers; start-up integrity) | US-API03-006 | C-API03-02 | `ST-API03-006-BE-07` |
| `backend/libs/liveness/policies/weaker_tier_policy.py` | new | WeakerTierPolicy.allow | US-API03-007 | - | `ST-API03-007-BE-01` |
| `backend/libs/liveness/policies/test_weaker_tier_policy.py` | new | TestWeakerTier.test_cache_down_burst_refused; TestWeakerTier.test_single_photo_only_if_policy_allows | US-API03-007 | - | `ST-API03-007-BE-02` |

**Platform classes reused here** (built by another epic, not rebuilt; the sub-task here is the wiring and the test that proves the control).

| Class and method | Built by (epic and file) | Wired in | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| RateLimitService.check_rate | backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01) | rate_limit_dependency.require_rate_limit on challenge_router.issue (a flood is counted and refused 429) | US-API03-006 | C-API03-02 | `ST-API03-006-BE-08` |

**Steps: ChallengeService (US-API03-006)**

| # | Step | Calls (Class.method) |
|---|---|---|
| 1 | Issue: the guards have set the tenant from the key. Make a random `challenge_id` from the secure random source (helper of EPIC-SEC-01). | ChallengeService.issue |
| 2 | Store it with the tenant and a 45-second expiry; the store removes it by itself after 45 seconds, so it cannot grow without limit. | RedisChallengeStoreService.put |
| 3 | Return `challenge_id`, `expires_at` and, when used, a `flash_sequence` (a list of colours; measured and returned but not part of the decision, HLD 12.2). | ChallengeService._flash_sequence |
| 4 | Consume: read and delete in one atomic step; compare the stored tenant with the caller's tenant. | RedisChallengeStoreService.take |
| 5 | Unknown, expired, already used or another tenant's challenge: InvalidChallengeException (INVALID_OR_REPLAYED_CHALLENGE). Two calls at the same moment: only one gets the value. | ChallengeService.consume |

**Steps: WeakerTierPolicy.allow and the fail-closed path (US-API03-007)**

| # | Step | Calls (Class.method) |
|---|---|---|
| 1 | Try to read the challenge. The rate counter is read from the cache, or from the in-process counter when the cache is down (DR-15). When the cache answers, nothing changes. | LivePersonStageService.consume_challenge |
| 2 | When the cache is down and the call is a burst and its challenge cannot be checked: refuse with SERVICE_UNAVAILABLE. It is never allowed through. The rate limit is not a reason to refuse: it falls back to the in-process counter. | LivePersonStageService.check |
| 3 | When the cache is down and the call is a single photo: allow it only if the tenant policy allows the weaker tier; the caller does not choose. | WeakerTierPolicy.allow |
| 4 | Mark the downgrade in the log row. | CallRecordService.record |

**Lifecycle of a challenge**

```mermaid
stateDiagram-v2
    [*] --> Issued: POST /v1/sessions/challenge
    Issued --> Consumed: first use by the same tenant
    Issued --> Expired: 45 seconds pass
    Issued --> Refused: used again, or another tenant
    Consumed --> [*]
    Expired --> [*]
    Refused --> [*]
```

### 6.5 Log of every live-person call and repeated spoof attempts

Stories: US-API03-008. Every live-person or challenge call leaves one log row without image. Repeated spoof refusals from one key raise an alert and are visible to the tenant; the key is not blocked by this alone.

**File table.** Action: keep = exists and is not changed; extend = exists (checked with `ls`) and gets new content; new = does not exist yet.

| File | Action | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/libs/liveness/services/spoof_attempt_service.py` | new | SpoofAttemptService.record_refusal; SpoofAttemptService._count_in_minute | US-API03-008 | C-API03-01 | `ST-API03-008-BE-01` |
| `backend/libs/liveness/services/test_spoof_attempt_service.py` | new | TestSpoofAttempts.test_alert_at_five_in_a_minute | US-API03-008 | - | `ST-API03-008-BE-02` |

**Platform classes reused here** (built by another epic, not rebuilt; the sub-task here is the wiring and the test that proves the control).

| Class and method | Built by (epic and file) | Wired in | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| CallRecordService.record | backend/libs/pipeline/services/call_record_service.py (EPIC-API-01; writes through CheckLogService of EPIC-TEN-07) | LivenessOnlyPipelineService.run and the challenge route (outcome, tier, score, reason, no image) | US-API03-008 | C-API03-01; C-API03-02 | `ST-API03-008-BE-03` |
| MetricsService.raise_alert | backend/libs/observability/services/metrics_service.py (EPIC-SEC-01; method suggested) | SpoofAttemptService.record_refusal (alert to the named owner) | US-API03-008 | - | `ST-API03-008-BE-04` |

**Steps: SpoofAttemptService.record_refusal (US-API03-008; AC-SEC-API-03-18, blue)**

| # | Step | Calls (Class.method) |
|---|---|---|
| 1 | A spoof refusal is raised by the check; the pipeline calls this method with the tenant and key prefix. | LivenessOnlyPipelineService.run |
| 2 | Count refusals of this key in the current minute (counter in the cache). | SpoofAttemptService._count_in_minute |
| 3 | At 5 in a minute (suggested threshold, a setting) raise an alert to the owner. The refusals are already in the tenant's log; the key is not blocked. | MetricsService.raise_alert |
| 4 | A cache failure here never changes the refusal: the call stays refused. | SpoofAttemptService.record_refusal |

### 6.6 Access, validation, limits, safe replies and start-up

Stories: US-API03-009, US-API03-010, US-API03-011, US-API03-012, US-API03-013. The key, scope, tenant, size, rate and error rules of the platform wired on both routes, plus the request schema that stops bad input at the door.

**File table.** Action: keep = exists and is not changed; extend = exists (checked with `ls`) and gets new content; new = does not exist yet.

| File | Action | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/apps/recognition_api/schemas/liveness/liveness_request_schema.py` | new | LivenessRequest.check_fields; LivenessRequest.to_command | US-API03-010 | C-API03-01 | `ST-API03-010-BE-01` |
| `backend/apps/recognition_api/schemas/liveness/test_liveness_request_schema.py` | new | TestLivenessRequest.test_frames_2_to_5; TestLivenessRequest.test_url_is_invalid_image; TestLivenessRequest.test_unknown_field_refused | US-API03-010 | - | `ST-API03-010-BE-02` |

**Platform classes reused here** (built by another epic, not rebuilt; the sub-task here is the wiring and the test that proves the control).

| Class and method | Built by (epic and file) | Wired in | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| ApiKeyAuthenticationService.authenticate | backend/libs/access/services/api_key_authentication_service.py (EPIC-SEC-01) | api_key_dependency.require_api_key on both routers | US-API03-009 | C-API03-01; C-API03-02 | `ST-API03-009-BE-01` |
| RolePermissionPolicy.allow_key_scope | backend/libs/access/policies/ (EPIC-SEC-01; method suggested) | api_key_dependency.require_api_key(scope=liveness or challenge) | US-API03-009 | C-API03-01; C-API03-02 | `ST-API03-009-BE-02` |
| TenantScopeService.scope_for_key | backend/libs/access/services/tenant_scope_service.py (EPIC-SEC-01) | tenant_dependency.require_tenant | US-API03-009 | C-API03-01; C-API03-02 | `ST-API03-009-BE-03` |
| RateLimitService.check_failed_auth | backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01; method suggested) | api_key_dependency.require_api_key | US-API03-009 | - | `ST-API03-009-BE-04` |
| AuditService.record_security_event | backend/libs/audit/services/audit_service.py (EPIC-SEC-01; method suggested) | api_key_dependency.require_api_key | US-API03-009 | - | `ST-API03-009-BE-05` |
| ImageCheckService.check_image | backend/libs/ml_runtime/ (EPIC-SEC-01, Image check) | OpenCvImageDecoderService.decode (EPIC-API-01) | US-API03-010 | - | `ST-API03-010-BE-03` |
| PhotoInput.check_photos | backend/apps/recognition_api/schemas/common/photo_input_schema.py (EPIC-API-01) | LivenessRequest extends PhotoInput | US-API03-010 | C-API03-01 | `ST-API03-010-BE-04` |
| BodySizeMiddleware.dispatch | backend/apps/recognition_api/middleware/body_size_middleware.py (EPIC-SEC-01) | main.create_app | US-API03-010 | - | `ST-API03-010-BE-05` |
| RateLimitService.check_rate | backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01) | rate_limit_dependency.require_rate_limit on /faces/liveness (per-minute limit and monthly allowance) | US-API03-011 | C-API03-01 | `ST-API03-011-BE-01` |
| BaseApiException.to_failure_body | backend/libs/common/errors/base_exception.py (EPIC-SEC-01) | main.create_app handler | US-API03-012 | - | `ST-API03-012-BE-01` |
| AppSettings.require_secure_transport | backend/config/ (EPIC-SEC-01, Settings) | main.create_app | US-API03-012 | - | `ST-API03-012-BE-02` |
| api_key_dependency.require_api_key | backend/apps/recognition_api/dependencies/ (EPIC-SEC-01) | both routers (an error inside a security check refuses; it never allows) | US-API03-012 | - | `ST-API03-012-BE-03` |
| UnitOfWork.run | backend/libs/database/services/ (EPIC-SEC-01; name suggested) | CallRecordService.record (the log row is the only write; undone completely on failure) | US-API03-012 | - | `ST-API03-012-BE-04` |
| ModelIntegrityService.verify_all | backend/libs/ml_runtime/ (EPIC-SEC-01; name suggested) | main.create_app start-up and readiness; covers the two live-person model files | US-API03-013 | - | `ST-API03-013-BE-01` |
| PipelineGates.dependency_audit | build pipeline gate of `make check` (EPIC-SEC-01; name suggested) | the build | US-API03-013 | - | `ST-API03-013-BE-02` |

### 6.7 Tests: live person inside the three calls, accuracy, replay and boundary

Stories: US-API03-014, US-API03-015, US-API03-016. The journey through verify, identify and enrol, the APCER and BPCER runs and single-photo timing, the replay and challenge tests, and the key, tenant and probing tests.

**File table.** Action: keep = exists and is not changed; extend = exists (checked with `ls`) and gets new content; new = does not exist yet.

| File | Action | Class and methods | Story | Contract | Reserved sub-task |
|---|---|---|---|---|---|
| `backend/tests/api/test_liveness.py` | new | TestLivenessApi (genuine and spoof bursts to the three calls; tiers; infrared; switch) | US-API03-014 | C-API03-01; C-API03-02 | `ST-API03-014-IN-01` |
| `backend/tests/e2e/test_liveness_in_calls_journey.py` | new | TestLivenessJourney.test_burst_runs_in_verify_identify_enrol | US-API03-014 | C-API03-01; C-API03-02 | `ST-API03-014-IN-02` |
| `backend/tests/security/test_challenge_replay.py` | new | TestChallengeReplay.test_second_use_refused; TestChallengeReplay.test_two_calls_one_wins; TestChallengeReplay.test_other_tenant_refused; TestChallengeReplay.test_expired_refused | US-API03-015 | C-API03-02 | `ST-API03-015-IN-01` |
| `backend/tests/accuracy/test_apcer_bpcer.py` | new | TestApcerBpcer.test_burst_single_infrared_reported_separately | US-API03-015 | C-API03-01 | `ST-API03-015-IN-02` |
| `backend/tests/api/test_liveness_single_photo_time.py` | new | TestSinglePhotoTime.test_about_32_ms_on_reference_cpu | US-API03-015 | C-API03-01 | `ST-API03-015-IN-03` |
| `backend/tests/security/test_tenant_boundary_liveness.py` | new | TestTenantBoundaryLiveness (two tenants, probing, same reply for unknown and enrolled person) | US-API03-016 | C-API03-01; C-API03-02 | `ST-API03-016-IN-01` |
| `backend/tests/data/datasets.json` | extend (exists; also extended by EPIC-API-01 and EPIC-API-02) | add set liveness-attacks (printed photo, phone screen, frozen frame, genuine; made-up people) | US-API03-015 | - | `ST-API03-015-IN-04` |

## 7. Contract ownership

One owner per contract. The request and reply tables are not repeated: they are in `stories.json` and in the epic (API contract pages).

| Contract | Route | Owner story | Stories that use it | Owner epic |
|---|---|---|---|---|
| C-API03-01 | POST /v1/faces/liveness | US-API03-001 | US-API03-002, US-API03-003, US-API03-004, US-API03-005, US-API03-007, US-API03-008, US-API03-009, US-API03-010, US-API03-011, US-API03-012, US-API03-014, US-API03-015, US-API03-016 | Owner: EPIC-API-03 |
| C-API03-02 | POST /v1/sessions/challenge | US-API03-006 | US-API03-009, US-API03-011, US-API03-012, US-API03-014, US-API03-015, US-API03-016 | Owner: EPIC-API-03 |

Both contracts of this epic are owned here. Used by others: C-API03-02 is consumed by EPIC-API-01 (enrol, US-API01-003) and EPIC-API-02 (verify and identify, US-API02-013) through `LivePersonPort.consume_challenge`; C-API03-01 is not called by them (they call the library through the port).

## 7a. Security controls (OWASP control table)

The secure coding baseline names the controls; the code letters A01 to A10 are an internal tag. One row per control. A row marked Reuse names the platform class of EPIC-SEC-01 (or the class of the epic that built it) and the sub-task here that wires and proves it. A class marked suggested has a method name that EPIC-SEC-01's LLD may change. {blue}CR-baseline{/blue} marks are kept from the epic.

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | No key, unknown key, revoked key or a console cookie is refused 401 with the same body | US-API03-009; both contracts | ApiKeyAuthenticationService.authenticate | ST-API03-009-BE-01 | AC-SEC-API-03-01 | Reuse ApiKeyAuthenticationService (EPIC-SEC-01) |
| A01 | A key whose scope does not allow the route is refused 403 on the route itself | US-API03-009; both contracts | RolePermissionPolicy.allow_key_scope | ST-API03-009-BE-02 | AC-SEC-API-03-02 | Reuse RolePermissionPolicy (EPIC-SEC-01) |
| A01 | The tenant comes from the key only | US-API03-009; both contracts | TenantScopeService.scope_for_key | ST-API03-009-BE-03 | AC-SEC-API-03-03 | Reuse TenantScopeService (EPIC-SEC-01) |
| A01 | The standalone call never reads or compares any employee: its pipeline has no path to the recognition or employee libraries, so it cannot be used to probe who is enrolled | US-API03-001; C-API03-01 | LivenessOnlyPipelineService.run | ST-API03-001-BE-06 | AC-SEC-API-03-16 | New |
| A01 | A challenge works only for the tenant that asked for it | US-API03-006; C-API03-02 | ChallengeService.consume | ST-API03-006-BE-04 | AC-SEC-API-03-14 | New (uses the single-use rule of EPIC-SEC-01) |
| A02 | The reply holds no employee ID, similarity or candidate; device keys get verdict, tier, score band and reason only | US-API03-001; C-API03-01 | LivenessResponsePresenter.present | ST-API03-001-BE-05 | AC-SEC-API-03-16 | New (follows Presenters of EPIC-SEC-01) |
| A02 | {blue}The refusal message and hint carry no threshold, model name or internal limit; detailed signals go to the log and to administrator-scope keys{/blue} | US-API03-003; C-API03-01 | BurstDecisionPolicy.decide | ST-API03-003-BE-04 | AC-SEC-API-03-17 | New |
| A02 | Plain HTTP is refused or redirected before any image is read; the cache and database links use secure transport | US-API03-012; both contracts | AppSettings.require_secure_transport | ST-API03-012-BE-02 | AC-SEC-API-03-09 | Reuse AppSettings (EPIC-SEC-01) |
| A02 | No photo, key secret or token in a reply, error or log line | US-API03-012; both contracts | LivenessResponsePresenter.present | ST-API03-001-BE-05 | AC-SEC-API-03-08 | New (follows Presenters of EPIC-SEC-01) |
| A03 | Every field has type, length, format and range; frames 2 to 5; hostile text stays plain text; unknown fields are refused | US-API03-010; C-API03-01 | LivenessRequest.check_fields | ST-API03-010-BE-01 | AC-SEC-API-03-04 | New (builds on Request schemas of EPIC-SEC-01) |
| A03 | An image is accepted only by content (JPEG, PNG, WebP), within 12 MB and undamaged; INVALID_IMAGE otherwise | US-API03-010; C-API03-01 | ImageCheckService.check_image | ST-API03-010-BE-03 | AC-SEC-API-03-05 | Reuse ImageCheckService (EPIC-SEC-01) |
| A04 | A request over 50 MB compressed is refused 413 before the body is read | US-API03-010; both contracts | BodySizeMiddleware.dispatch | ST-API03-010-BE-05 | AC-SEC-API-03-05 | Reuse BodySizeMiddleware (EPIC-SEC-01) |
| A04 | 600 requests a minute per key by default (429 with Retry-After); used-up allowance gives ALLOWANCE_EXCEEDED | US-API03-011; C-API03-01 | RateLimitService.check_rate | ST-API03-011-BE-01 | AC-SEC-API-03-07 | Reuse RateLimitService (EPIC-SEC-01) |
| A04 | A recorded burst replayed, or two calls using one challenge at once, gives one winner; the challenge is read and deleted in one atomic step and expires after 45 seconds | US-API03-006; C-API03-02 | RedisChallengeStoreService.take | ST-API03-006-BE-06 | AC-SEC-API-03-14 | New (uses the single-use rule of EPIC-SEC-01) |
| A04 | {blue}Challenge requests count against the same per-minute limit; a flood is refused 429 and stored challenges expire{/blue} | US-API03-006; C-API03-02 | RateLimitService.check_rate | ST-API03-006-BE-08 | AC-SEC-API-03-19 | Reuse RateLimitService (EPIC-SEC-01) |
| A04 | {blue}When the cache is down a burst whose challenge cannot be checked is refused and never allowed (the rate limit falls back to the in-process counter, DR-15); the single-photo tier is offered only if the tenant policy allows it{/blue} | US-API03-007; C-API03-01 | WeakerTierPolicy.allow | ST-API03-007-BE-01 | AC-SEC-API-03-15 | New |
| A04 | The log row is the only write; a failed write is undone completely | US-API03-012; both contracts | UnitOfWork.run | ST-API03-012-BE-04 | AC-SEC-API-03-11 | Reuse UnitOfWork (EPIC-SEC-01) |
| A05 | One standard failure body; no stack, query, path or library name | US-API03-012; both contracts | BaseApiException.to_failure_body | ST-API03-012-BE-01 | AC-SEC-API-03-08 | Reuse BaseApiException (EPIC-SEC-01) |
| A05 | An error inside the key, scope or cache check refuses or answers 503; it never allows the call | US-API03-012; both contracts | api_key_dependency.require_api_key | ST-API03-012-BE-03 | AC-SEC-API-03-11 | Reuse api_key_dependency (EPIC-SEC-01) |
| A05 | {blue}The spoof reply is built from the code, a short message and a hint only, through the one reply policy{/blue} | US-API03-003; C-API03-01 | RejectionReplyPolicy.reply_for | ST-API03-003-BE-06 | AC-SEC-API-03-17 | Reuse RejectionReplyPolicy (EPIC-API-01) |
| A06 | The build stops on a critical or high dependency finding that has a fix | US-API03-013 | PipelineGates.dependency_audit | ST-API03-013-BE-02 | AC-SEC-API-03-13 | Reuse Pipeline gates (EPIC-SEC-01) |
| A07 | Repeated wrong keys are limited and alerted; the reply never says whether the key id exists; revoked key refused within 60 seconds | US-API03-009; both contracts | RateLimitService.check_failed_auth | ST-API03-009-BE-04 | AC-SEC-API-03-12 | Reuse RateLimitService (EPIC-SEC-01) |
| A07 | Key lookup compares a hash in constant time; unknown, revoked and malformed keys get one identical reply | US-API03-009; both contracts | ApiKeyAuthenticationService.authenticate | ST-API03-009-BE-01 | AC-SEC-API-03-01 | Reuse ApiKeyAuthenticationService (EPIC-SEC-01) |
| A08 | The two live-person model files are checked against their recorded checksum at start-up; a mismatch keeps the service not ready | US-API03-013 | ModelIntegrityService.verify_all | ST-API03-013-BE-01 | AC-SEC-API-03-13 | Reuse ModelIntegrityService (EPIC-SEC-01) |
| A09 | One unchangeable log row per live-person or challenge call with outcome, tier, score band and reason code; no image | US-API03-008; both contracts | CallRecordService.record | ST-API03-008-BE-03 | AC-SEC-API-03-10 | Reuse CallRecordService (EPIC-API-01) |
| A09 | {blue}Repeated spoof refusals from one key (5 in a minute) raise an alert to the owner and show in the tenant log; the key is not blocked by this alone{/blue} | US-API03-008; C-API03-01 | SpoofAttemptService.record_refusal | ST-API03-008-BE-01 | AC-SEC-API-03-18 | New (alerts through MetricsService of EPIC-SEC-01) |
| A09 | Refused keys and scopes go to the security log and to the alert counter | US-API03-009; both contracts | AuditService.record_security_event | ST-API03-009-BE-05 | AC-SEC-API-03-12 | Reuse AuditService (EPIC-SEC-01) |
| A10 | A web address where an image is expected is refused INVALID_IMAGE; the server never fetches an image address | US-API03-010; C-API03-01 | PhotoInput.check_photos | ST-API03-010-BE-04 | AC-SEC-API-03-06 | Reuse PhotoInput (EPIC-API-01) |

## 8. Integration and Dependencies

### 8.1 What this epic needs from others

| Need | From (epic) | Status | Used where | How reached (port) | Stand-in until it exists |
|---|---|---|---|---|---|
| Key, tenant, scope, rate and size guards; base exception; audit; metrics and alerts; settings; image check; model integrity; unit of work | EPIC-SEC-01 | INTERNAL-CONFIRMED | both routers, main | platform classes | Test doubles in `backend/tests/api/conftest.py` (created by EPIC-API-01) |
| Capture stage, ports and stand-ins, PhotoInput, CallRecordService, rejection codes | EPIC-API-01 | INTERNAL-CONFIRMED | standalone pipeline, stage adapter | files named in section 6 | none needed if built in order |
| Presence gate for the standalone call | EPIC-API-04 | INTERNAL-TBD-Future (TBD-API03-01) | CaptureStageService (EPIC-API-01) | `PresenceGatePort.assess` | `FakePresenceGate` |
| Tenant switches for standalone call and infrared (FR-003.3, blue) | EPIC-PLT-02 | INTERNAL-TBD-Future (TBD-API03-02) | LivenessOnlyPipelineService, LivenessCheckService | `PolicyReaderPort.read` | `DefaultPolicyReader` (standalone on, infrared off) |
| What counts as a check (Q-014); usage of live-person calls | EPIC-TEN-08 | INTERNAL-TBD-Future (TBD-API03-03) | CallRecordService | `UsageCounterPort.count` | `LoggingUsageCounter` (EPIC-API-02) or `NullUsageCounter` (EPIC-API-01) |
| Reason-code list including the pass codes | EPIC-API-05 | INTERNAL-TBD-Future (TBD-API03-04) | RejectionReplyPolicy, LivePassCode | `RejectionCode` | Annex D D.5 list plus the three pass codes of HLD 12.2 |
| Policy flag that allows the weaker tier when the cache is down | EPIC-TEN-06 | INTERNAL-TBD-Future (TBD-API03-05) | WeakerTierPolicy | `PolicyReaderPort.read` | `DefaultPolicyReader` (allowed) |
| Optional infrared camera on ABC's terminal (INT-L) | ABC | INTERNAL-CONFIRMED hook; device not confirmed (Q-002) | InfraredHookService | `ir_image` field | Sample infrared data in tests |
| Redis (challenge and counters); live-person models | Platform | INTERNAL-CONFIRMED | ChallengeStorePort; LivePersonModelPort | Redis client; ONNX Runtime | docker-compose; `FakeLivePersonModel` |

### 8.2 TBD-Future references of the stories

| TBD id | What is waiting | Port (named interface) | Stand-in | Resolution trigger |
|---|---|---|---|---|
| TBD-API03-01 | Presence gate (EPIC-API-04) for the standalone call | `PresenceGatePort` | `FakePresenceGate` | EPIC-API-04 LLD or build |
| TBD-API03-02 | Tenant switches (EPIC-PLT-02; FR-003.3 is blue) | `PolicyReaderPort.read` | `DefaultPolicyReader` | FR-003.3 confirmed |
| TBD-API03-03 | What counts as a check (Q-014) | `UsageCounterPort.count` | `NullUsageCounter`; the call is logged | Q-014 answered |
| TBD-API03-04 | Reason-code list and pass codes (EPIC-API-05) | `RejectionCode`, `RejectionReplyPolicy.reply_for`, `LivePassCode` | Annex D D.5 list plus pass codes, written by EPIC-API-01 and here | EPIC-API-05 LLD |
| TBD-API03-05 | Policy flag for the weaker tier (EPIC-TEN-06) | `PolicyReaderPort.read` | `DefaultPolicyReader` | EPIC-TEN-06 built |

### 8.3 What other epics need from this one

| Epic | Needs | Given by (class or file) |
|---|---|---|
| EPIC-API-01, EPIC-API-02 | The real live-person engine and the challenge, behind the `LivePersonPort` they already call | `LivePersonStageService`, `ChallengeService` |
| EPIC-API-01, EPIC-API-02 | Challenge issue contract C-API03-02 | `challenge_router.issue` |
| EPIC-TEN-07 | Log rows of every live-person and challenge call, with tier, score band and reason | `CallRecordService.record` |
| EPIC-TEN-10 | APCER and BPCER and spoof counts by reason | log row fields and `tests/accuracy/test_apcer_bpcer.py` |
| EPIC-PLT-02, EPIC-TEN-06 | Names of the switches they must provide | `TenantCheckPolicy` fields: standalone_liveness_on, infrared_on, weaker_tier_allowed (EPIC-API-01 port) |
| EPIC-API-09 | Accuracy and timing runs | tests/accuracy, `test_liveness_single_photo_time.py` |

### 8.4 Risks

| # | Risk | Effect | Mitigation in this design |
|---|---|---|---|
| 1 | Live-person model licences may limit commercial or on-premise use (HLD risk 2) | Model cannot ship | Models sit behind `LivePersonModelPort`; a stronger or licensed model replaces the back-end only |
| 2 | Thresholds are POC values | Wrong APCER or BPCER | All values are settings; calibrate on ABC pictures; APCER and BPCER runs by tier |
| 3 | A reply that shows rule values lets an attacker tune a spoof | Spoofs pass | Device keys see reason and score band only (AC-SEC-API-03-17) |
| 4 | Forced downgrade by taking Redis down | Weaker tier used | Fail closed for burst; single photo only by tenant policy and logged |
| 5 | Optical-flow work is heavy and blocks other calls | Slow checks | Runs in the one bounded pool of `ml_runtime`; timing test per tier |
| 6 | ABC may have no infrared device (Q-002) | Tier 3 cannot be tested on ABC hardware | Test with sample infrared data; switch off by default |

## 9. Build order

By dependency, not by story number. Sprint allocation comes at sprint planning.

| Step | Build | Stories | Depends on | Why here |
|---|---|---|---|---|
| 1 | EPIC-SEC-01 platform classes | - | - | Guards, settings, base exception |
| 2 | EPIC-API-01 foundation (ports, CaptureStageService, stand-ins) | - | 1 | This epic fills the `LivePersonPort` |
| 3 | Foundation 6.0: door, port, enums, errors, settings, model ports, factory and fakes | 001, 002, 003, 005, 006 | 2 | Contracts first; fakes make every later step testable |
| 4 | Model back-ends and burst signals; decision policy; burst service | 002, 003 | 3 | Core of the epic |
| 5 | Single photo and infrared services | 004, 005 | 3 | Small, independent of the burst |
| 6 | Challenge store, challenge service, weaker-tier policy, challenge route | 006, 007 | 3 | Needed for replay protection and by EPIC-API-01 and EPIC-API-02 |
| 7 | Liveness facade, stage adapter, standalone pipeline, route, presenter | 001, 002 | 4, 5, 6 | Joins the pieces; replaces `FakeLivePerson` |
| 8 | Log and spoof-attempt wiring; platform guard wiring; start-up checks | 008, 009, 010, 011, 012, 013 | 7 | Wraps the routes |
| 9 | Tests: journey, replay, accuracy, timing, tenant boundary | 014, 015, 016 | 8 | Proves the rest |

## 10. Test plan summary

Counts are taken from the test plan of each story in `STORIES-EPIC-API-03-Live-Person-Check-v0.1.html`. The S cases also prove the rows of section 7a. Back-end tests are pytest (letter J kept for unit tests); there is no screen, so there are no UX cases and no Vitest or Playwright browser cases.

| Type | Kind | Cases (from stories) | Where it lives |
|---|---|---|---|
| J | Unit (pytest, beside the code) | 20 | `backend/libs/**/test_*.py`, `backend/apps/**/test_*.py` |
| P | API (pytest and httpx against the app) | 26 | `backend/tests/api/` |
| E | End-to-end journey (see open point on Playwright) | 6 | `backend/tests/e2e/` |
| C | Contract (reply against the OpenAPI file) | 21 | `backend/tests/api/` (contract module) |
| S | Security (OWASP tags in 7a, tenant and key boundary) | 25 | `backend/tests/security/` |
| Total |  | 98 |  |

**Cases per story.**

| Story | J | P | E | C | S | Total |
|---|---|---|---|---|---|---|
| US-API03-001 | 4 | 4 | 0 | 1 | 1 | 10 |
| US-API03-002 | 4 | 4 | 0 | 1 | 0 | 9 |
| US-API03-003 | 3 | 3 | 0 | 1 | 1 | 8 |
| US-API03-004 | 3 | 3 | 0 | 1 | 0 | 7 |
| US-API03-005 | 3 | 3 | 0 | 1 | 0 | 7 |
| US-API03-006 | 1 | 1 | 0 | 1 | 2 | 5 |
| US-API03-007 | 1 | 1 | 0 | 1 | 1 | 4 |
| US-API03-008 | 1 | 1 | 0 | 1 | 2 | 5 |
| US-API03-009 | 0 | 0 | 0 | 2 | 4 | 6 |
| US-API03-010 | 0 | 0 | 0 | 1 | 3 | 4 |
| US-API03-011 | 0 | 0 | 0 | 2 | 1 | 3 |
| US-API03-012 | 0 | 0 | 0 | 2 | 3 | 5 |
| US-API03-013 | 0 | 0 | 0 | 0 | 1 | 1 |
| US-API03-014 | 0 | 3 | 3 | 2 | 0 | 8 |
| US-API03-015 | 0 | 3 | 3 | 2 | 1 | 9 |
| US-API03-016 | 0 | 0 | 0 | 2 | 5 | 7 |

S cases come from the story test plans and cover the codes of section 7a. Journeys: workflows W6, W7 and W8 (the live-person check inside the gate flows). There are no WF- or IT- ids in the stories of this epic. The APCER and BPCER runs and the single-photo timing run are the first uses of the performance letter F for this epic.

## 11. Open points

Each point has a suggested answer in blue. The first group is Appendix B of the epic (numbers kept). The second group (DQ) are design questions found while writing this LLD.

| # | Open point (epic Appendix B) | Suggested answer | Who decides |
|---|---|---|---|
| 1 | Reason codes. FR-017.4 names 3 burst spoof codes; HLD 12.2 and Annex D D.5 add PLANAR_MOTION_SPOOF_DETECTED and BORDERLINE_LOW_MOTION_SPOOF. The pass codes (LIVE_MULTI_FRAME_VERIFIED, LIVE_CHALLENGE_FLOW_VERIFIED, LIVE_PASSIVE_VERIFIED) are in the HLD but not in D.5. HLD 13.4 uses LIVENESS_FAILED, which D.5 does not have. FR-003.2 and D.5 differ on the rate-limit code. | {blue}Add the two codes to FR-017.4 and FR-031.3; list the pass codes in D.5; drop LIVENESS_FAILED from HLD 13.4.{/blue} | Solution architect |
| 2 | Challenge. POST /v1/sessions/challenge (Annex D, HLD 5.5, 12.2) is not in the FR-031.1 endpoint list and no requirement covers it. Whether the challenge is required for the burst tier, or optional, is not stated. | {blue}Add a requirement; suggested: required for the burst tier, optional for single photo.{/blue} | Product owner |
| 3 | Standalone path. HLD 5.5 says /v1/liveness; Annex D and FR-020.1 say /v1/faces/liveness. | {blue}Use /v1/faces/liveness; correct HLD 5.5.{/blue} | Solution architect |
| 4 | Frames and image together. Precedence is not stated (FR-031.2). | {blue}Suggested: frames wins; refuse a request with exactly one frame.{/blue} | Solution architect |
| 5 | Presence gate on the standalone call. FR-020 is silent; HLD 12.4 says the live-person-only call stops after step 11 (so the gate at step 6 runs); Annex D lists no gate figures in the reply. | {blue}Decide whether the gate applies to the standalone call.{/blue} | Product owner |
| 6 | Counting and switching. FR-003.3 (blue) switches infrared and the standalone call per tenant; whether a standalone call counts against the allowance is open (Q-014); behaviour when the capability is off is not stated. | {blue}Suggested: refuse with FORBIDDEN when off; count one standalone call as a check (Q-014).{/blue} | ABC (Q-014), product owner |
| 7 | Infrared. FR-019.3 (blue) depends on ABC's device (Q-002); ABC is assumed to have none, so the tier cannot be tested on ABC's hardware. An ir_image sent while the feature is off: ignore or refuse. | {blue}Test with sample infrared data; suggested: ignore and say so.{/blue} | ABC (Q-002) |
| 8 | Signals in the reply. Annex D lists signals in the liveness reply to a device key; this tells an attacker which rule fired and by how much. | {blue}Return verdict, tier, score band and reason code to device keys; full signals to administrator-scope keys and the log.{/blue} | Product owner, security lead |
| 9 | Burst spacing. FR-017.1 says photos about 300 ms apart; the request has no per-photo time stamps in Annex D, so the server cannot check the spacing. | {blue}Check frame count and frame difference only, or add a capture time per frame.{/blue} | Solution architect |
| 10 | Downgrade. When Redis is down the burst tier fails closed and the single-photo tier is offered (HLD 13.4); an attacker could try to force a downgrade. | {blue}Allow the downgrade only where the tenant policy says so, and log it (blue criterion).{/blue} | Product owner |
| 11 | Thresholds. All decision values are POC defaults (0.58, 0.42, 0.45 and so on); they must be calibrated on ABC pictures (OI-005; Annex E). The screen-colour flash is returned but not in the decision. A 3D mask is in scope only if asked (Q-SEC-01 in HLD Appendix C, a different id from Q-018; baseline G-4). | {blue}Calibrate before go-live; ask ABC the attack level.{/blue} | ABC, Deepmindz |
| 12 | Digital HR photos. The single-photo passive check may refuse genuine digital photos submitted for enrolment (see EPIC-API-01, Appendix B item 11). | {blue}Decide how HR photos are handled.{/blue} | Product owner |
| 13 | Model licences (HLD risk 2, G.5-10) for the live-person models may limit commercial or on-premise use. | {blue}Complete the legal review before build.{/blue} | Deepmindz legal |
| 14 | Roles. No console role calls these routes. Role rules for Platform Support and Viewer do not apply to /v1. | {blue}State that /v1 accepts keys only.{/blue} | Solution architect |
| 15 | Security gaps from the baseline. G-1 (effort), G-2 and Q-018 (no penetration test; Proposal wording), G-5 (plain vector, not used here). Device trust and the injection of images without a camera remain a customer-side risk (Annex G T2). | {blue}As suggested in the baseline section 8.{/blue} | Project owner, ABC |
| 16 | Blocking queries. Q-001 and Q-002 (photos per check, device, infrared), Q-008 (mode), Q-014 (counting). | {blue}Answer before the LLD of the burst settings.{/blue} | ABC |

**Design questions (DQ)**

| # | Design question | Suggested answer | Who decides |
|---|---|---|---|
| DQ-01 | For the standalone call a non-live result can be HTTP 200 (a completed check) or 422 (a refused check). The epic leaves it open. | {blue}200 with `is_live: false` and the reason for the standalone call (the check completed); 422 inside enrol, verify and identify, where the whole call is refused.{/blue} | Solution architect |
| DQ-02 | Is the challenge required for a burst? The epic allows a call without one, but its open point 2 suggests required. | {blue}Setting `challenge_required_for_burst`, default off in this draft; switch on after ABC confirms the terminal can ask for a challenge.{/blue} | Product owner |
| DQ-03 | Optical flow and glare need `cv2`, which only `ml_runtime` may import (B16). | {blue}Two ports (`BurstSignalsPort`, `InfraredStatsPort`) with OpenCV back-ends in `ml_runtime`; `libs/liveness` stays pure logic.{/blue} | Solution architect |
| DQ-04 | Skeleton route prefix is /liveness; the contract path is /v1/faces/liveness (HLD 5.5 says /v1/liveness). | {blue}Prefix /faces and route /liveness; correct HLD 5.5.{/blue} | Solution architect |
| DQ-05 | Who sees the full signals of a verdict. | {blue}Device keys: verdict, tier, score band, reason. Administrator-scope keys and the log: full signals. Scope names as in EPIC-API-02 DQ-07.{/blue} | Product owner |
| DQ-06 | An epic-specific class (`RedisChallengeStoreService`) goes into the shared library `libs/cache`. | {blue}Accept; it follows the same rules as the other cache services and is owned by this epic.{/blue} | Tech lead |
| DQ-07 | Defaults of the stand-in policy for the new switches. | {blue}Standalone on, infrared off, weaker tier allowed, in development and test only.{/blue} | Product owner |
| DQ-08 | The screen-colour flash is measured and returned but not part of the decision (HLD 12.2). | {blue}Keep `flash_sequence` in the reply as the HLD says; decide use after the attack tests (HLD 15.3).{/blue} | ABC and Deepmindz |
| DQ-09 | `LivePersonStageService` belongs to this epic but replaces a stand-in in a file of EPIC-API-01 (`pipeline_dependency`). | {blue}One line changes in `pipeline_dependency`; EPIC-API-03 makes it when it is built.{/blue} | Tech lead |

## 12. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the LLD (pass 1: document, no pseudo-code files yet). |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.
