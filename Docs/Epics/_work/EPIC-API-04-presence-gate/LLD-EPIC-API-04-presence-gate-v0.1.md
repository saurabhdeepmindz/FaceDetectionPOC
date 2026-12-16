# LLD EPIC-API-04 Presence gate (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Letter J keeps its meaning of back-end unit test (here pytest, beside the code); P is an API test in `tests/api`, E end-to-end, C contract, S security.

## 1. Purpose, scope and status

This is the low-level design of the presence gate: the five rules every check passes before any matching (face height, one foreground face, centre zone, head angles, limits per tenant or group) and the fast guidance call `POST /v1/faces/inspect-frame`. It is back end only. No screen belongs to this epic; the limits are set on the match-policy screen of EPIC-TEN-06.

| Item | Count or value |
|---|---|
| Stories | 7 (5 back end, 2 integration) |
| Contracts | 5 (all owned here; C-API04-03 and C-API04-04 are the gate-limit fields of routes whose handlers are built in EPIC-TEN-06) |
| Screens | 0 (API-only epic) |
| Slices | 6 (A gate rules, B refusal reply and fail closed, C limits per group, D protect limit changes, E inspect-frame, F terminal fallback and test pack) |
| File rows | 46 |
| Classes (distinct) | 34 |
| Reserved sub-tasks | 46 |
| Criteria | 28 (17 functional AC-API-04, 11 security AC-SEC-API-04) |
| Sources and versions | Epic v0.1 and stories v0.1 (5 Dec 2026); HLD v0.9 (5.5, 5.6, 12.3, 15); Annex C, D, G; security baseline v0.1; Project Structure v0.2; EPIC-SEC-01 epic and stories v0.1 (its LLD is written in parallel, so its classes are cited by the names in its section 9c) |
| Status | Draft for review. Pass 1 (LLD document). Pseudo-code comes after acceptance. |

## 2. Approach in plain words

- **Reuse first.** The guard classes (key, tenant, rate limit, role, audit, standard error body, model integrity) belong to EPIC-SEC-01. This LLD names them and wires them; it never writes a second copy.
- **One gate, written once.** `PresenceGateService` is a pure calculation on faces that are already detected. Every check (verify, identify, liveness, enrol) and the guidance call use the same service, so the rules cannot drift apart.
- **Thin router, small classes.** The router has one route and one service call. A rule is one method of `GateRulesPolicy` (under 30 lines); the service only orders them.
- **One contract owner.** Each of the 5 contracts has one owner story (section 7). The reply shape and the code list belong to EPIC-API-05; this epic fixes the gate part only.
- **Never block on others.** Limits come through a port (`GateLimitsPort`) with a stand-in that returns the standard values of HLD 12.3. The pipeline of EPIC-API-02 is reached through one step class (`GateStepService`) with a fake pipeline for tests.
- **Fail closed.** A model failure or a checksum mismatch ends in 503 `SERVICE_UNAVAILABLE`. The gate never passes a frame by default.
- **No state.** The gate keeps nothing between frames. The 0.6-second waiting rule runs in the terminal (FR-022.2); {blue}the server `dwell_service.py` named in the Project Structure is not built (Appendix B 1; section 11 point 1){/blue}.

## 3. Reuse and change register

Skeleton facts (seen with `ls` on 5 Dec 2026): `libs/presence_gate/__init__.py`, `libs/policy/__init__.py`, `libs/pipeline/__init__.py` and `libs/ml_runtime/__init__.py` exist and are empty (`__all__` is an empty list). The folders `apps/recognition_api/dependencies`, `middleware`, `presenters`, `schemas` and `backend/config` hold only `.gitkeep`. Routers exist as empty stubs for enrollment, recognition, liveness, telemetry, keys and health. There is no `routers/presence_gate/` folder yet. No service, policy or exception file exists in any library.

| Item | Platform or domain | In the skeleton today | Action | Story |
|---|---|---|---|---|
| `libs/presence_gate` (door, models, errors, services, policies, ports) | domain (module M006) | package with empty `__init__.py` | extend: add the files of slices A to E | 001 to 005 |
| `GateStepService`, `GateLimitsAdapterService`, `GateRangesAdapterService` | domain glue in core layer `libs/pipeline` | package with empty `__init__.py` | new files only; `CheckPipelineService` stays with EPIC-API-02 | 002, 003, 004 |
| `apps/recognition_api/routers/presence_gate/` | domain | folder missing (Project Structure rule B15: one folder per module) | new | 005 |
| `apps/recognition_api/schemas/presence_gate/`, `presenters/` | domain | `.gitkeep` only | new files | 002, 005 |
| `backend/config/presence_gate.py` | domain | `config/` holds `.gitkeep` | new | 003 |
| `dwell_service.py` (Project Structure 4.2) | domain | not present | not built: the waiting rule runs in the terminal (FR-022.2) | - |
| `ApiKeyAuthenticationService`, `TenantScopeService` | platform (EPIC-SEC-01) | not built yet | reuse; named in slices C and E | 003, 005 |
| `RateLimitService`, `body_size_middleware`, `request_id_middleware` | platform (EPIC-SEC-01, API-06) | not built yet | reuse; inspect-frame uses its own rate bucket and body cap by settings, no code change | 005 |
| `RolePermissionPolicy` | platform (EPIC-SEC-01) | not built yet | extend by one permission row `gate_limits.write` (Tenant Admin 20001 only) | 004 |
| `AuditService`, `LogMaskingService`, `BaseApiException` and its handler | platform (EPIC-SEC-01) | not built yet | reuse; the gate exceptions extend `BaseApiException` | 001, 002, 004, 005 |
| `ModelIntegrityCheck`, `FaceDetectorPort`, `HeadPosePort`, image check | platform (EPIC-SEC-01, `libs/ml_runtime`) | not built yet | reuse; `FrameAnalysisService` calls the ports only (rule B16) | 001, 002 |
| `CheckLogService.write` | EPIC-TEN-07 (contract C-TEN07-05) | not built yet | reuse; stand-in is a fake in the pipeline tests | 002 |
| `CheckPipelineService` | EPIC-API-02 | not built yet | reuse; it calls `GateStepService.run` once per check | 001, 002 |
| `PolicyService` / `policy_port` (C-TEN06-05) | EPIC-TEN-06 | not built yet | reuse through `GateLimitsPort`; stand-in returns the standard values | 003 |
| ReasonCode list and reply envelope | EPIC-API-05 | not built yet | reuse; the gate exceptions carry the code text, which API-05 tests against its list | 001, 002 |

**Platform change register (nothing is redesigned).** (1) One permission row `gate_limits.write` in `RolePermissionPolicy` (section 11 point 6). (2) {blue}Columns not yet in `site_policies` or `verification_logs` (Annex C): centre zone, dominance ratio and minimum pixels for the policy; gate figures for the check log. Both are migration questions for EPIC-TEN-06 and EPIC-TEN-07 (section 11 points 4 and 5).{/blue}

## 4. Architecture

### 4.1 Back-end layers and calls

```mermaid
flowchart LR
  T[Terminal] -->|inspect-frame| R[InspectFrameRouter]
  T -->|verify, identify, liveness, enrol| P[CheckPipelineService EPIC-API-02]
  R --> IS[InspectFrameService]
  IS --> FA[FrameAnalysisService]
  P --> GS[GateStepService]
  GS --> FA
  GS --> GA[PresenceGateService]
  IS --> GA
  GA --> RU[GateRulesPolicy]
  GA --> FF[FaceFiguresService]
  GS --> LA[GateLimitsAdapterService]
  IS --> LA
  LA --> PO[GateLimitsPort]
  PO -.->|EPIC-TEN-06 later| PS[policy_port]
  PO -.->|stand-in| SL[StandardLimitsService]
  FA --> ML[ml_runtime ports: detector and head pose]
  GS --> CL[CheckLogService EPIC-TEN-07]
```

Layers (rule B3): `presence_gate` is in the domain layer and never imports `policy` (a peer). It reaches limits through `GateLimitsPort`; the adapter sits in the core layer (`libs/pipeline`), which may import both. `FrameAnalysisService` uses `ml_runtime` (technical layer, below).

### 4.2 Order of the rules inside the gate

The order below follows the story algorithm of US-API04-001. {blue}The order is an LLD choice (edge case 9d of the epic): the first rule that fires decides. Suggested to confirm: height, centre, head angles, then dominance.{/blue}

```mermaid
flowchart TD
  S[Faces and limits] --> N{Any face with confidence 0.72?}
  N -- no --> NF[NO_FACE]
  N -- yes --> M[Take the largest face]
  M --> H{Height at least limit and 80 px?}
  H -- no --> RT[ROAMING_TOO_FAR]
  H -- yes --> C{Centre inside zone?}
  C -- no --> FO[FACE_OFF_CENTER]
  C -- yes --> Y{Yaw, pitch, roll inside?}
  Y -- no --> HP[HEAD_TURNED_AWAY or HEAD_TILTED_AWAY or HEAD_TILTED_ROLL]
  Y -- yes --> D{Other faces?}
  D -- none --> OK[Passed]
  D -- yes --> R{Largest area at least 1.8 times next?}
  R -- no --> MF[MULTIPLE_FOREGROUND_FACES]
  R -- yes --> IG[Passed, others counted as background_faces_ignored]
```

### 4.3 Status diagram

The gate has no lifecycle and keeps no state between frames (AC-API-04-15). The only stored object it touches, the refused check row, is written once and never changed. No status diagram applies.

### 4.4 Front-end folders

None. The epic has no screen and no front-end file. The console screen for the limits is EPIC-TEN-06 (`features/policy`, `PresenceLimitsForm`).

## 5. Data

The schema is not repeated. See HLD Appendix A and Annex C (`site_policies`, `verification_logs`, `admin_audit_log`). R means read, W means write.

| Story | Table or store | R/W | Note |
|---|---|---|---|
| US-API04-001 | none | - | pure calculation on detected faces |
| US-API04-002 | `verification_logs` | W | one row per refused check, written by `CheckLogService.write` (EPIC-TEN-07) in the check's transaction; {blue}needs a `gate_figures` jsonb column (section 11 point 5){/blue} |
| US-API04-003 | `site_policies` | R | through `policy_port` (EPIC-TEN-06); today the table has `min_face_ratio` (0.18) and the three angles; {blue}centre zone, dominance ratio and minimum pixels are missing (section 11 point 4){/blue} |
| US-API04-004 | `site_policies`, `admin_audit_log` | W | save and audit in one transaction, done by `policy_service.save` of EPIC-TEN-06; this epic supplies the range check and the change detail |
| US-API04-005 | none | - | nothing is read from or written to storage; nothing is logged or counted |
| US-API04-006, US-API04-007 | none | - | tests only |

Unit note: `site_policies.min_face_ratio` is a fraction (0.18) and the gate works in percent (18). `GateLimitsAdapterService._to_overrides` converts once, at the boundary.

## 6. Slices

### 6.0 Shared foundation

There is no front-end foundation (no screen, no stylesheet, no frame component). The back-end foundation is thin and sits in slice A and slice C: the library door and value objects (`GateLimits`, `FrameFaces`, `GateResult`), the seven gate exceptions (one per code, rule B7) and `PresenceGateSettings`. Every other slice uses them.

{blue}Value objects live in `libs/presence_gate/models/` as plain frozen dataclasses with no database import. The structure rule describes `models/` as table models; section 11 point 8 asks to confirm or to allow-list this.{/blue}

### 6.1 Slice A - Gate rules (US-API04-001, C-API04-01)

Pure calculation. One service orders four rules; each rule is one small method. Seven exceptions give the stable codes. The rows of this slice are also the foundation of the library.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/libs/presence_gate/models/gate_limits_model.py` | `GateLimits`: `as_figures` | US-API04-001 | C-API04-01 | ST-API04-001-BE-01 | new |
| `backend/libs/presence_gate/models/frame_faces_model.py` | `FrameFaces`: `largest`, `count` | US-API04-001 | C-API04-01 | ST-API04-001-BE-02 | new |
| `backend/libs/presence_gate/models/gate_result_model.py` | `GateFigures`; `GateResult`: `refused` | US-API04-001 | C-API04-01 | ST-API04-001-BE-03 | new |
| `backend/libs/presence_gate/errors/no_face_exception.py` | `NoFaceException` | US-API04-001 | C-API04-01 | ST-API04-001-BE-04 | new |
| `backend/libs/presence_gate/errors/roaming_too_far_exception.py` | `RoamingTooFarException` | US-API04-001 | C-API04-01 | ST-API04-001-BE-05 | new |
| `backend/libs/presence_gate/errors/face_off_center_exception.py` | `FaceOffCenterException` | US-API04-001 | C-API04-01 | ST-API04-001-BE-06 | new |
| `backend/libs/presence_gate/errors/head_turned_away_exception.py` | `HeadTurnedAwayException` | US-API04-001 | C-API04-01 | ST-API04-001-BE-07 | new |
| `backend/libs/presence_gate/errors/head_tilted_away_exception.py` | `HeadTiltedAwayException` | US-API04-001 | C-API04-01 | ST-API04-001-BE-08 | new |
| `backend/libs/presence_gate/errors/head_tilted_roll_exception.py` | `HeadTiltedRollException` | US-API04-001 | C-API04-01 | ST-API04-001-BE-09 | new |
| `backend/libs/presence_gate/errors/multiple_foreground_faces_exception.py` | `MultipleForegroundFacesException` | US-API04-001 | C-API04-01 | ST-API04-001-BE-10 | new |
| `backend/libs/presence_gate/services/face_figures_service.py` | `FaceFiguresService`: `measure`, `area_of`, `centre_offset_pct` | US-API04-001 | C-API04-01 | ST-API04-001-BE-11 | new |
| `backend/libs/presence_gate/policies/gate_rules_policy.py` | `GateRulesPolicy`: `check_height`, `check_centre`, `check_pose`, `check_dominance` | US-API04-001 | C-API04-01 | ST-API04-001-BE-12 | new |
| `backend/libs/presence_gate/services/presence_gate_service.py` | `PresenceGateService`: `assess`, `evaluate`, `_main_face` | US-API04-001 | C-API04-01 | ST-API04-001-BE-13 | new (POC logic to be moved in) |
| `backend/libs/presence_gate/services/frame_analysis_service.py` | `FrameAnalysisService`: `analyse` | US-API04-001 | C-API04-01 | ST-API04-001-BE-14 | new |
| `backend/libs/presence_gate/__init__.py` | public door: exports the service, policies, models, errors and port (rule B17) | US-API04-001 | C-API04-01 | ST-API04-001-BE-15 | extend (exists, empty `__all__`) |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `PresenceGateService.assess` | 1. Take `FrameFaces` and `GateLimits`. If no face has confidence at least 0.72, return a refused `GateResult` with `NO_FACE` and zero figures.<br>2. `_main_face`: order faces by area with `FaceFiguresService.area_of`; take the largest.<br>3. Measure the largest face with `FaceFiguresService.measure` (height %, centre offset %, yaw, pitch, roll).<br>4. Run `GateRulesPolicy.check_height`, `check_centre`, `check_pose` in this order; the first refusal ends the call with its code and the figures.<br>5. If more than one face: `GateRulesPolicy.check_dominance`; a pass returns the count of the others as `background_faces_ignored`.<br>6. Return a passed `GateResult` with the figures. | `FaceFiguresService.area_of`, `FaceFiguresService.measure`, `GateRulesPolicy.check_height`, `GateRulesPolicy.check_centre`, `GateRulesPolicy.check_pose`, `GateRulesPolicy.check_dominance` |
| `PresenceGateService.evaluate` | 1. Call `assess`.<br>2. If refused, raise the exception of the code (a small table from code to exception class); the exception carries the figures and the code.<br>3. If passed, return the `GateResult` to the pipeline. The gate never decides a match or a spoof. | `PresenceGateService.assess` |
| `GateRulesPolicy.check_height` | 1. Height % must be at least the limit (18, or 20 at enrolment) and the height in pixels at least 80; else `RoamingTooFarException`. | `GateLimits` |
| `GateRulesPolicy.check_pose` | 1. Yaw above the limit gives `HeadTurnedAwayException`; pitch gives `HeadTiltedAwayException`; roll gives `HeadTiltedRollException`. {blue}Mapping as suggested in Appendix B 3.{/blue} | - |
| `GateRulesPolicy.check_dominance` | 1. Compare the area of the largest face with the next; below the ratio (1.8) raise `MultipleForegroundFacesException`; at or above it return the number of faces ignored. | `FaceFiguresService.area_of` |
| `FrameAnalysisService.analyse` | 1. Ask the image check (platform) to decode the frame; a bad image raises the platform `INVALID_IMAGE` error.<br>2. Ask `FaceDetectorPort.detect` for faces and `HeadPosePort.estimate` for each face. Control (fail closed): a port failure or a checksum mismatch raises `GateModelUnavailableException` (slice B).<br>3. Return `FrameFaces` with the frame size. | `FaceDetectorPort.detect`, `HeadPosePort.estimate`, `ModelIntegrityCheck.verify` |

```mermaid
sequenceDiagram
  participant P as CheckPipelineService
  participant G as GateStepService
  participant A as FrameAnalysisService
  participant S as PresenceGateService
  participant R as GateRulesPolicy
  P->>G: run(context, frame)
  G->>A: analyse(frame)
  A-->>G: FrameFaces
  G->>S: evaluate(FrameFaces, limits)
  S->>R: check_height, check_centre, check_pose
  S->>R: check_dominance
  S-->>G: GateResult (passed, figures)
  G-->>P: GateResult
```

### 6.2 Slice B - Refusal reply, fail closed and audit row (US-API04-002, C-API04-02)

One step class gives the pipeline a single call. It writes the refused-check row and builds nothing itself; the reply is made by a presenter.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/libs/presence_gate/errors/gate_model_unavailable_exception.py` | `GateModelUnavailableException` | US-API04-002 | C-API04-02 | ST-API04-002-BE-01 | new |
| `backend/libs/presence_gate/policies/gate_hint_policy.py` | `GateHintPolicy`: `hint_for` | US-API04-002 | C-API04-02 | ST-API04-002-BE-02 | new |
| `backend/apps/recognition_api/presenters/gate_refusal_presenter.py` | `GateRefusalPresenter`: `present` | US-API04-002 | C-API04-02 | ST-API04-002-BE-03 | new |
| `backend/apps/recognition_api/schemas/presence_gate/gate_figures_schema.py` | `GateFiguresSchema` | US-API04-002 | C-API04-02 | ST-API04-002-BE-04 | new |
| `backend/libs/pipeline/services/gate_step_service.py` | `GateStepService`: `run`, `record_refusal` | US-API04-002 | C-API04-02 | ST-API04-002-BE-05 | new (file in the pipeline lib of EPIC-API-02) |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `GateStepService.run` | 1. Read the limits with `GateLimitsAdapterService.read` (tenant from the key context).<br>2. Analyse the frame with `FrameAnalysisService.analyse`.<br>3. Evaluate with `PresenceGateService.evaluate`.<br>4. On a gate exception call `record_refusal`, then re-raise it for the standard handler (422).<br>5. Control (fail closed, AC-SEC-API-04-08): a `GateModelUnavailableException` is re-raised as 503 and never turned into a pass.<br>6. On a pass return the `GateResult` to the pipeline, which goes on to the live-person step. | `GateLimitsAdapterService.read`, `FrameAnalysisService.analyse`, `PresenceGateService.evaluate`, `GateStepService.record_refusal` |
| `GateStepService.record_refusal` | 1. Build the row values: request id, tenant, endpoint, reason code, gate figures, time. No image, no template.<br>2. Control (audit, AC-SEC-API-04-09): call `CheckLogService.write` inside the check's transaction. | `CheckLogService.write` (EPIC-TEN-07), `LogMaskingService.filter` |
| `GateRefusalPresenter.present` | 1. Take the exception, the request id and the hint from `GateHintPolicy.hint_for`.<br>2. Build the envelope through the `ReplyEnvelopePresenter` of EPIC-API-05: `outcome` rejected, `data` = `GateFiguresSchema`, `error` = code, message, hint, HTTP 422 (503 for a model failure).<br>3. Only the allowed fields are copied; no stack, no internal text. | `ReplyEnvelopePresenter.rejected` (EPIC-API-05), `GateHintPolicy.hint_for` |

```mermaid
sequenceDiagram
  participant P as CheckPipelineService
  participant G as GateStepService
  participant S as PresenceGateService
  participant L as CheckLogService
  participant H as Exception handler
  P->>G: run(context, frame)
  G->>S: evaluate
  S-->>G: RoamingTooFarException (figures)
  G->>L: write(refused check row)
  G-->>H: raise
  H-->>P: 422 envelope with code, hint, figures
```

### 6.3 Slice C - Limits per group, standard values when none are set (US-API04-003, C-API04-03)

The gate reads its limits through a port. Until EPIC-TEN-06 is delivered the stand-in returns no override, so the standard values apply. The tenant always comes from the key.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/libs/presence_gate/ports/gate_limits_port.py` | `GateLimitsPort`: `read` | US-API04-003 | C-API04-03 | ST-API04-003-BE-01 | new |
| `backend/libs/presence_gate/policies/presence_limits_policy.py` | `PresenceLimitsPolicy`: `standard`, `resolve` | US-API04-003 | C-API04-03 | ST-API04-003-BE-02 | new |
| `backend/libs/presence_gate/services/standard_limits_service.py` | `StandardLimitsService`: `read` | US-API04-003 | C-API04-03 | ST-API04-003-BE-03 | new (stand-in) |
| `backend/config/presence_gate.py` | `PresenceGateSettings` | US-API04-003 | C-API04-03 | ST-API04-003-BE-04 | new (folder holds .gitkeep only) |
| `backend/libs/pipeline/services/gate_limits_adapter_service.py` | `GateLimitsAdapterService`: `read`, `_to_overrides` | US-API04-003 | C-API04-03 | ST-API04-003-BE-05 | new (file in the pipeline lib) |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `PresenceLimitsPolicy.resolve` | 1. Start from `standard` (values of `PresenceGateSettings`: 18, 32, 22, 22, 20, 1.8, 80, 0.72).<br>2. Apply the overrides of the group (only known field names).<br>3. For `mode` enroll raise the minimum face height to at least 20 % (the larger of the override and 20).<br>4. Return `GateLimits`. An override can never switch a rule off (range check is on save, slice D). | `PresenceLimitsPolicy.standard` |
| `GateLimitsAdapterService.read` | 1. Take the tenant from the key context (`TenantScopeService.scope_for`); never from the request.<br>2. Control (A01, AC-SEC-API-04-02): ignore any tenant or group name in the body or query; a group not of the tenant gives no override.<br>3. Call `GateLimitsPort.read(tenant_id, group_id)`; convert `min_face_ratio` to percent in `_to_overrides`.<br>4. Return the overrides to `PresenceLimitsPolicy.resolve`. | `TenantScopeService.scope_for`, `GateLimitsPort.read`, `PresenceLimitsPolicy.resolve` |

**Stand-in.** `StandardLimitsService.read` returns an empty override set. It is bound by default in `create_app`; the adapter of EPIC-TEN-06 replaces it by a settings change, not by a code change in the gate.

### 6.4 Slice D - Protect gate-limit changes: range, roles and audit (US-API04-004, C-API04-04)

The route and its screen belong to EPIC-TEN-06. This epic owns the rules of the gate-limit fields: the allowed range of each limit, who may change it, and what the audit entry says. EPIC-TEN-06's `policy_service.save` calls the adapter below through a port that it declares.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/libs/presence_gate/policies/presence_ranges_policy.py` | `PresenceRangesPolicy`: `ranges`, `validate`, `diff` | US-API04-004 | C-API04-04 | ST-API04-004-BE-01 | new |
| `backend/libs/pipeline/services/gate_ranges_adapter_service.py` | `GateRangesAdapterService`: `validate_for_save`, `audit_detail` | US-API04-004 | C-API04-04 | ST-API04-004-BE-02 | new (file in the pipeline lib) |
| `backend/libs/access/policies/role_permission_policy.py` | `RolePermissionPolicy`: `allows` | US-API04-004 | C-API04-04 | ST-API04-004-BE-03 | extend (file built by EPIC-SEC-01; one permission row `gate_limits.write`) |
| `backend/tests/api/support/gate_limits_route_fake.py` | `GateLimitsRouteFake`: `put_limits` | US-API04-004 | C-API04-04 | ST-API04-004-IN-01 | new (stand-in route for tests only) |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `PresenceRangesPolicy.validate` | 1. For each given field check type and the platform range of `ranges()`.<br>2. Control (A04, AC-SEC-API-04-11): a value outside the range, for example face height 0 %, becomes a violation that names the field and the range; nothing is saved.<br>3. Return the list of violations (empty when good). | `PresenceRangesPolicy.ranges` |
| `PresenceRangesPolicy.diff` | 1. Compare the old and new values field by field.<br>2. Return one entry per changed field: field, old value, new value. | - |
| `GateRangesAdapterService.validate_for_save` | 1. Call `PresenceRangesPolicy.validate`.<br>2. Map each violation to the range error of EPIC-TEN-06 (`PlatformLimitsPolicy`), field named.<br>3. Raise nothing else; the old value stays because nothing is saved. | `PresenceRangesPolicy.validate` |
| `GateRangesAdapterService.audit_detail` | 1. Control (A09, AC-SEC-API-04-10): build the audit detail from `PresenceRangesPolicy.diff` (who, which limit, from which value to which).<br>2. `policy_service.save` passes it to `AuditService.record` in the same transaction. | `PresenceRangesPolicy.diff`, `AuditService.record` |
| `RolePermissionPolicy.allows` | 1. Control (A01, AC-SEC-API-04-03 and -04): the permission `gate_limits.write` is granted to Tenant Admin (20001) only; a device-scope key, Viewer (20002) and Platform Support (10002) are refused with 403 `FORBIDDEN` and a security-log entry. {blue}Platform Super Admin (10001) only where EPIC-TEN-06 allows it.{/blue} | `AuditService.record` |

```mermaid
sequenceDiagram
  participant U as Tenant Admin (console)
  participant R as PUT policy route (EPIC-TEN-06)
  participant P as RolePermissionPolicy
  participant A as GateRangesAdapterService
  participant V as PresenceRangesPolicy
  participant Au as AuditService
  U->>R: save gate limits
  R->>P: allows(role, gate_limits.write)
  P-->>R: yes (device key or other role: 403)
  R->>A: validate_for_save(values)
  A->>V: validate(values)
  V-->>A: violations (empty)
  R->>Au: record(audit_detail from diff)
  R-->>U: saved policy
```

**Stand-in.** Until EPIC-TEN-06 delivers the route, `GateLimitsRouteFake.put_limits` (tests only, never shipped) calls the same adapter, role check and audit, so the S tests run now.

### 6.5 Slice E - Inspect-frame guidance call (US-API04-005, C-API04-05)

One route, one service call. The reply carries the gate figures and a hint. Nothing is logged, counted or kept; the service holds no state between frames. The platform guards run first, so a bad key costs no image work.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/apps/recognition_api/routers/presence_gate/inspect_frame_router.py` | `InspectFrameRouter`: `post_inspect_frame` | US-API04-005 | C-API04-05 | ST-API04-005-BE-01 | new |
| `backend/apps/recognition_api/routers/presence_gate/__init__.py` | exports `router` only | US-API04-005 | C-API04-05 | ST-API04-005-BE-02 | new |
| `backend/apps/recognition_api/schemas/presence_gate/inspect_frame_request_schema.py` | `InspectFrameRequestSchema`: `check_image`, `check_mode` | US-API04-005 | C-API04-05 | ST-API04-005-BE-03 | new |
| `backend/apps/recognition_api/schemas/presence_gate/inspect_frame_response_schema.py` | `InspectFrameResponseSchema` | US-API04-005 | C-API04-05 | ST-API04-005-BE-04 | new |
| `backend/apps/recognition_api/presenters/inspect_frame_presenter.py` | `InspectFramePresenter`: `present` | US-API04-005 | C-API04-05 | ST-API04-005-BE-05 | new |
| `backend/libs/presence_gate/services/inspect_frame_service.py` | `InspectFrameService`: `inspect`, `_hint_for` | US-API04-005 | C-API04-05 | ST-API04-005-BE-06 | new |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `InspectFrameRouter.post_inspect_frame` | 1. Control (A07, A01, AC-SEC-API-04-01): `ApiKeyAuthenticationService.authenticate` runs as a route dependency; no key, wrong key or revoked key gives 401 and a security-log entry before any image work. {blue}Scope `device` is required; an admin-scope key is refused (section 11 point 9).{/blue}<br>2. Control (A04, AC-SEC-API-04-06): `RateLimitService.hit` with the bucket `inspect_frame`; over the limit gives 429 with `Retry-After`.<br>3. Control (A04): `body_size_middleware` refuses a body over the inspect-frame cap with 413 before the body is read.<br>4. Validate the body with `InspectFrameRequestSchema`.<br>5. Call `InspectFrameService.inspect(tenant_id, image, mode)` once.<br>6. Return the envelope through `InspectFramePresenter.present`. | `ApiKeyAuthenticationService.authenticate`, `TenantScopeService.scope_for`, `RateLimitService.hit`, `InspectFrameRequestSchema.check_image`, `InspectFrameService.inspect`, `InspectFramePresenter.present` |
| `InspectFrameRequestSchema.check_image` | 1. Control (A03, AC-SEC-API-04-05): the value must be base64; the type is read from the content (JPEG, PNG or WebP), not from a name; unreadable or oversize gives `INVALID_IMAGE` (400).<br>2. Reuse the platform image check; add no second decoder.<br>3. Unknown fields, including any tenant or group name, are dropped and never read (AC-SEC-API-04-02). | image check (EPIC-SEC-01) |
| `InspectFrameRequestSchema.check_mode` | 1. Control (A03): `mode` must be exactly `verify` or `enroll`; anything else gives 400 `INVALID_IMAGE` naming the field. | - |
| `InspectFrameService.inspect` | 1. Read the limits with `GateLimitsAdapterService.read`; resolve for `mode` with `PresenceLimitsPolicy.resolve` (enroll gives the 20 % minimum).<br>2. Analyse the frame with `FrameAnalysisService.analyse`.<br>3. Call `PresenceGateService.assess` (the non-raising call): a refusal code is not an error here; it is returned as a hint with the figures (HTTP 200).<br>4. `_hint_for`: take the hint text from `GateHintPolicy.hint_for`.<br>5. Write nothing to the check log or the usage counter (AC-API-04-13, AC-API-04-14). Keep nothing between calls (AC-API-04-15).<br>6. A model failure raises `GateModelUnavailableException` (503). | `GateLimitsAdapterService.read`, `PresenceLimitsPolicy.resolve`, `FrameAnalysisService.analyse`, `PresenceGateService.assess`, `GateHintPolicy.hint_for` |
| `InspectFramePresenter.present` | 1. Control (A02, A09, AC-SEC-API-04-07): copy only the allowed fields: ready flag, code, hint and the figures. No image, template, key or tenant detail.<br>2. Wrap in the standard envelope (EPIC-API-05) with the request id.<br>3. `LogMaskingService.filter` keeps the same fields out of the logs. | `ReplyEnvelopePresenter.ok` (EPIC-API-05), `LogMaskingService.filter` |

```mermaid
sequenceDiagram
  participant T as Terminal
  participant R as InspectFrameRouter
  participant K as ApiKeyAuthenticationService
  participant L as RateLimitService
  participant S as InspectFrameService
  participant G as PresenceGateService
  T->>R: POST /v1/faces/inspect-frame (key, image, mode)
  R->>K: authenticate(key)
  K-->>R: tenant, scope device
  R->>L: hit(key, inspect_frame)
  R->>S: inspect(tenant, image, mode)
  S->>G: assess(FrameFaces, limits)
  G-->>S: GateResult (figures, code or passed)
  S-->>R: figures and hint
  R-->>T: 200 envelope (about 15 ms)
```

{blue}Suggested reply fields (Appendix B 11): `ready` (true or false), `code` (null or a gate code), `hint`, `face_height_pct`, `face_center_offset_pct`, `yaw`, `pitch`, `roll`, `faces_found`, `background_faces_ignored`. Field names are fixed in the OpenAPI file.{/blue}

### 6.6 Slice F - Terminal fallback and test pack (US-API04-006, US-API04-007)

Integration stories. They add tests and a calibration run, no production class. Each story's own J, P, C and S cases are written into the files below by the TDD sub-tasks of slices A to E; this slice reserves the files.

| File | Class and methods | Story | Contract | Sub-task | Action |
|---|---|---|---|---|---|
| `backend/tests/api/test_gate_terminal_fallback.py` | test file | US-API04-006 | C-API04-01, C-API04-02 | ST-API04-006-IN-01 | new |
| `backend/tests/e2e/test_gate_terminal_guide.py` | test file (uses the terminal simulator of EPIC-API-05) | US-API04-006 | C-API04-01, C-API04-02 | ST-API04-006-IN-02 | new |
| `backend/tests/api/test_inspect_frame.py` | test file | US-API04-007 | C-API04-05 | ST-API04-007-IN-01 | new |
| `backend/tests/api/test_gate_in_checks.py` | test file (fake pipeline) | US-API04-007 | C-API04-01, C-API04-02 | ST-API04-007-IN-02 | new |
| `backend/libs/presence_gate/services/test_presence_gate_service.py` | test file | US-API04-007 | C-API04-01 | ST-API04-007-IN-03 | new |
| `backend/libs/presence_gate/policies/test_gate_rules_policy.py` | test file | US-API04-007 | C-API04-01 | ST-API04-007-IN-04 | new |
| `backend/libs/presence_gate/policies/test_presence_limits_policy.py` | test file | US-API04-007 | C-API04-03 | ST-API04-007-IN-05 | new |
| `backend/libs/presence_gate/policies/test_presence_ranges_policy.py` | test file | US-API04-007 | C-API04-04 | ST-API04-007-IN-06 | new |
| `backend/libs/pipeline/services/test_gate_step_service.py` | test file | US-API04-007 | C-API04-02 | ST-API04-007-IN-07 | new |
| `backend/tests/security/test_gate_security.py` | test file (S tests of the 11 criteria) | US-API04-007 | C-API04-04, C-API04-05 | ST-API04-007-IN-08 | new |
| `backend/tests/accuracy/test_gate_calibration.py` | test file; reads ABC pictures when supplied (`tests/data/datasets.json` exists) | US-API04-007 | C-API04-01 | ST-API04-007-IN-09 | new |

**Steps of the non-trivial methods**

| Method | Steps (control steps are marked) | Calls (Class.method) |
|---|---|---|
| `test_gate_terminal_fallback` | 1. Prepare a simulator that sends checks without calling inspect-frame (AC-API-04-17).<br>2. Send a frame with a face too small and one off centre; expect the codes and hints.<br>3. Send a good frame; expect the check to go on to the live-person step. | `GateStepService.run` |
| `test_gate_calibration` | 1. Collect ABC's pictures (TBD-Future: ABC test pictures).<br>2. Run the gate suite; compare against the limits.<br>3. Record the result per rule in the test-results folder. Acceptance of speed (about 15 ms) belongs to EPIC-API-09. | `PresenceGateService.assess` |

## 7. Contract ownership

The contract tables are not repeated (see `stories.json` and Annex D.3 to D.5).

| Contract | Call | Owner story | Built by | Notes |
|---|---|---|---|---|
| C-API04-01 | gate step inside every check | US-API04-001 | this epic (slice A) | gate codes and figures; called from the API-01, API-02 and API-03 pipelines |
| C-API04-02 | gate refusal reply | US-API04-002 | this epic (slice B) | the envelope shape is owned by EPIC-API-05; this contract fixes the gate part |
| C-API04-03 | gate-limit fields as read at check time | US-API04-003 | this epic builds the reader (slice C) | the route handler belongs to EPIC-TEN-06; stand-in until it exists |
| C-API04-04 | gate-limit fields on save | US-API04-004 | this epic builds the range, role and audit rules (slice D) | route handler and screen owned by EPIC-TEN-06; stand-in test route |
| C-API04-05 | `POST /v1/faces/inspect-frame` | US-API04-005 | this epic (slice E) | the endpoint list and code list are owned by EPIC-API-05 (C-API05-01) |

Reference only (owned elsewhere, called here): C-TEN06-05 `policy_port.read` (EPIC-TEN-06), C-TEN07-05 `check_log_service.write` (EPIC-TEN-07), C-API05-01 reply envelope (EPIC-API-05); stand-ins as in section 8. Route overlap recorded in `contract-overlaps.md`: the gate-limit fields sit on the policy route owned by EPIC-TEN-06, and the policy scope (tenant or site) is open (section 11 point 3).

## 7a. Security controls (OWASP control table)

The secure coding baseline of the project. Controls reuse the platform classes of EPIC-SEC-01 (names from its section 9c; method names are to be aligned when its LLD is published). The code letters are an internal tag.

| Code | Control (plain words) | Story or contract | Class.method | Sub-task | Epic criterion | Reuse or new |
|---|---|---|---|---|---|---|
| A01 | A call with no key, a wrong key or a revoked key is refused with 401 before any image work | US-API04-005 / C-API04-05 | ApiKeyAuthenticationService.authenticate | ST-API04-005-BE-01 | AC-SEC-API-04-01 | Reuse ApiKeyAuthenticationService (EPIC-SEC-01) |
| A01 | The tenant comes from the key only; a foreign tenant or group name is ignored | US-API04-003 / C-API04-03 | TenantScopeService.scope_for | ST-API04-003-BE-05 | AC-SEC-API-04-02 | Reuse TenantScopeService (EPIC-SEC-01) |
| A01 | A device-scope key cannot change gate limits (403 and a log entry) | US-API04-004 / C-API04-04 | RolePermissionPolicy.allows | ST-API04-004-BE-03 | AC-SEC-API-04-03 | Reuse RolePermissionPolicy (EPIC-SEC-01); one permission row added |
| A01 | {blue}Only Tenant Admin (20001) may save a gate limit; Viewer and Platform Support are refused{/blue} | US-API04-004 / C-API04-04 | RolePermissionPolicy.allows | ST-API04-004-BE-03 | AC-SEC-API-04-04 | {blue}Reuse RolePermissionPolicy (EPIC-SEC-01){/blue} |
| A02 | Reply and presenter carry only codes, figures and the request id; no image, template or key | US-API04-005 / C-API04-05 | InspectFramePresenter.present | ST-API04-005-BE-05 | AC-SEC-API-04-07 | New: allow-list presenter, on the shared presenter rule |
| A03 | Image checked by content and size, `mode` checked against the list; refused with INVALID_IMAGE or 413 | US-API04-005 / C-API04-05 | InspectFrameRequestSchema.check_image | ST-API04-005-BE-03 | AC-SEC-API-04-05 | New: schema rule, reusing the platform image check |
| A04 | Per-key rate limit with its own bucket for inspect-frame; 429 with Retry-After | US-API04-005 / C-API04-05 | RateLimitService.hit | ST-API04-005-BE-01 | AC-SEC-API-04-06 | Reuse RateLimitService (EPIC-SEC-01) |
| A04 | Model failure or checksum mismatch refuses the check with 503; never a pass by default | US-API04-002 / C-API04-02 | GateStepService.run | ST-API04-002-BE-05 | AC-SEC-API-04-08 | New: fail-closed step |
| A04 | {blue}A gate limit outside the platform range is refused with the field named; the old value stays{/blue} | US-API04-004 / C-API04-04 | PresenceRangesPolicy.validate | ST-API04-004-BE-01 | AC-SEC-API-04-11 | {blue}New: range rule for the gate fields{/blue} |
| A05 | N/A | - | N/A | - | - | No new settings, headers or error pages: the standard error body and header set are EPIC-SEC-01 (AC-SEC-PLT-28); this epic only returns gate codes through them |
| A06 | N/A | - | N/A | - | - | The epic adds no library; model files are checked by hash under AC-SEC-PLT-44 (EPIC-SEC-01) |
| A07 | Key sign-in on inspect-frame and every check (key header, hashed key, revoke within 60 s) | US-API04-005 / C-API04-05 | ApiKeyAuthenticationService.authenticate | ST-API04-005-BE-01 | AC-SEC-API-04-01 | Reuse ApiKeyAuthenticationService (EPIC-SEC-01) |
| A08 | Model files are checked against their stored checksum on load; a mismatch fails closed | US-API04-002 / C-API04-02 | ModelIntegrityCheck.verify | ST-API04-002-BE-05 | AC-SEC-API-04-08 | Reuse ModelIntegrityCheck (EPIC-SEC-01) |
| A09 | Every refused check writes a row with request id, tenant, code, figures and time; no image | US-API04-002 / C-API04-02 | GateStepService.record_refusal | ST-API04-002-BE-05 | AC-SEC-API-04-09 | New: writes through CheckLogService (EPIC-TEN-07) |
| A09 | Logs and metrics keep no image, template or key; inspect-frame is not logged | US-API04-005 / C-API04-05 | LogMaskingService.filter | ST-API04-005-BE-05 | AC-SEC-API-04-07 | Reuse LogMaskingService (EPIC-SEC-01) |
| A09 | A saved limit leaves an audit entry: who, which limit, from which value to which, when | US-API04-004 / C-API04-04 | AuditService.record | ST-API04-004-BE-02 | AC-SEC-API-04-10 | Reuse AuditService (EPIC-SEC-01); detail built by GateRangesAdapterService |
| A10 | N/A | - | N/A | - | - | This epic calls no outside system; images are never fetched from a link |

Criteria: all 11 `AC-SEC-API-04-01` to `-11` are in the table. {blue}Rows for -04 and -11 are suggestions from the epic.{/blue} Controls built ahead of a change request keep the CR-baseline mark of the epic (section 13 of the epic). Pseudo-code tags `@owasp` follow in pass 2.

## 8. Integration and Dependencies

### 8.1 What this epic needs from others

| Needs | From | Status | Where used | How reached | Stand-in until it exists |
|---|---|---|---|---|---|
| Key guard, tenant filter, rate limit, body cap, request id, error body, audit, log filter, model integrity | EPIC-SEC-01 | INTERNAL-CONFIRMED (epic exists) | slices B, C, D, E | platform classes of its section 9c | fakes in `tests/api/support`; the route fake of slice D |
| TBD-Future: EPIC-TEN-06 delivered (policy_service); gate limits of a group | EPIC-TEN-06 | INTERNAL-TBD-Future | slice C | `GateLimitsPort.read`, adapter `GateLimitsAdapterService` | `StandardLimitsService`: standard values of HLD 12.3 (does not block) |
| TBD-Future: EPIC-TEN-06 delivered; range and role rules on the policy route | EPIC-TEN-06 | INTERNAL-TBD-Future | slice D | port declared by EPIC-TEN-06; adapter `GateRangesAdapterService` | `GateLimitsRouteFake` (tests only) |
| TBD-Future: pipeline service of EPIC-API-02; the pipeline calls the gate | EPIC-API-02, EPIC-API-03 | INTERNAL-TBD-Future | slices A, B | `GateStepService.run` and `PresenceGateService.evaluate(frame_faces, limits)` | fake pipeline in `tests/api/test_gate_in_checks.py` |
| Check log write | EPIC-TEN-07 (C-TEN07-05) | INTERNAL-TBD-Future | slice B | `CheckLogService.write` | recording fake in the `GateStepService` tests |
| Reply envelope and reason-code list | EPIC-API-05 | INTERNAL-TBD-Future | slices B, E | `ReplyEnvelopePresenter`, `ReasonCode` | plain dictionary in the presenters, replaced when API-05 is built |
| TBD-Future: Q-002 / OI-002 terminal capability answered; waiting rule and guide | ABC (INT-01) | EXTERNAL-CONFIRMED for the contract; capability open | slice F | HTTPS REST with a device key | terminal simulator; the gate works inside every check without the guide (AC-API-04-17) |
| TBD-Future: ABC test pictures under agreement (HLD 15.3, OI-005) | ABC | open | slice F calibration | files in a test folder, never committed | synthetic pictures from `tests/data/datasets.json`; limits stay at the standard values |

### 8.2 What other epics need from this one

| Epic | Needs | Provided by |
|---|---|---|
| EPIC-API-01 enrolment | the same gate in enrol mode (20 % minimum) | `GateStepService.run` with `mode` enroll; `PresenceLimitsPolicy.resolve` |
| EPIC-API-02 recognition | gate first in verify and identify; `background_faces_ignored` in the reply | `GateStepService.run`; `GateResult` |
| EPIC-API-03 live-person check | live-person starts only after the gate passes | `GateStepService.run` returns before the liveness step |
| EPIC-API-05 contract | gate codes and status in the code list; inspect-frame in the endpoint list | the seven gate exceptions; C-API04-05 |
| EPIC-TEN-06 policy screen | range and role rules, audit detail for the gate-limit fields | `GateRangesAdapterService`; `RolePermissionPolicy` row |
| EPIC-TEN-07 audit log | refused rows with figures | `GateStepService.record_refusal` |
| EPIC-API-09 acceptance | guidance speed and calibration proof | `test_gate_calibration.py`, `test_inspect_frame.py` |

### 8.3 Risks

| Risk | Mitigation in this design |
|---|---|
| Terminal cannot run the waiting rule or show a guide | the gate works inside every check; a test proves it (US-API04-006) |
| Guidance calls reach the 600 per minute limit | separate rate bucket for inspect-frame {blue}(suggested 1800 per key per minute; ABC to give the number of gates){/blue} |
| POC values refuse genuine people on ABC's lighting | limits are settings and per-group overrides; calibration run in slice F |
| Limits loosened until the gate refuses nobody | platform range check (`PresenceRangesPolicy`) |
| 15 ms target missed | decode, detect and pose share one bounded thread pool of `ml_runtime`; {blue}smaller body cap and a smaller frame for inspect-frame (Appendix B 13){/blue} |

## 9. Build order

By dependency, not by story number. Sprint allocation comes at sprint planning.

| Step | Build | Stories | Why first |
|---|---|---|---|
| 1 | Library door, value objects, seven exceptions, `FaceFiguresService` | 001 | everything uses them |
| 2 | `GateRulesPolicy`, `PresenceGateService`, `FrameAnalysisService` with fake ports | 001 | pure logic, testable with no model files |
| 3 | `PresenceGateSettings`, `GateLimitsPort`, `StandardLimitsService`, `PresenceLimitsPolicy` | 003 | gives the standard limits to the gate |
| 4 | `GateModelUnavailableException`, `GateHintPolicy`, presenter, `GateFiguresSchema`, `GateStepService` | 002 | refusal reply and fail closed; needs steps 1 to 3 |
| 5 | `GateLimitsAdapterService` | 003 | needs the pipeline lib folder and the EPIC-SEC-01 tenant scope |
| 6 | `InspectFrameService`, schemas, presenter, router | 005 | needs steps 1 to 4 and the platform guards |
| 7 | `PresenceRangesPolicy`, `GateRangesAdapterService`, permission row, route fake | 004 | independent of steps 4 to 6; needs the EPIC-SEC-01 role policy |
| 8 | Terminal fallback test; calibration run; test pack completion | 006, 007 | last: needs the pipeline fake and, for calibration, ABC pictures |

## 10. Test plan summary

Tools: pytest for J and P (back end), Playwright for E and C (contract checks run through the API client), pytest in `tests/security` for S. Results go to `docs/releases/R<n>/sprints/S<nn>/test-results/<tool>/` as the stories state. There is no screen, so UX cases are 0.

Counts are taken from the test plans of the seven stories (`STORIES-API-04-presence-gate.html`, section 16 of each story).

| Story | J unit (pytest) | P API (pytest) | E end-to-end | C contract | S security | UX | All |
|---|---|---|---|---|---|---|---|
| US-API04-001 | 5 | 5 | 0 | 1 | 0 | 0 | 11 |
| US-API04-002 | 2 | 2 | 0 | 1 | 2 | 0 | 7 |
| US-API04-003 | 2 | 2 | 0 | 1 | 1 | 0 | 6 |
| US-API04-004 | 1 | 1 | 0 | 1 | 4 | 0 | 7 |
| US-API04-005 | 6 | 6 | 0 | 1 | 4 | 0 | 17 |
| US-API04-006 | 0 | 1 | 1 | 2 | 0 | 0 | 4 |
| US-API04-007 | 0 | 5 | 5 | 5 | 0 | 0 | 15 |
| **Total** | 16 | 22 | 6 | 12 | 11 | 0 | 67 |

Total 67 cases: J 16, P 22, E 6, C 12, S 11. The 11 S cases are one per security criterion and match the 11 rows of criteria in section 7a. The dedicated OWASP, negative-case and performance suites (letters O, N, F) are named here once their skills exist.

| Journey | Covered by | Note |
|---|---|---|
| W8 Guide the person and trigger the check | E cases of US-API04-006 and US-API04-007 | the waiting rule is the terminal's; the E case uses the simulator |
| WF- and IT- journeys | none assigned in the stories | the gate takes part in the check journeys of EPIC-API-01, -02 and -03 through `test_gate_in_checks.py` |

## 11. Open points

Each has a suggested answer (blue) until confirmed. Points 1, 2, 3, 6, 7, 10 and 11 come from Appendix B of the epic; points 4, 5, 8, 9 and 12 are design questions met while writing this LLD.

| # | Question | Suggested answer | Source |
|---|---|---|---|
| 1 | Keep a server `dwell_service.py`? | {blue}No. Drop it; the waiting rule runs in the terminal. Keep only for a demo web page that uses a webcam, if one is built.{/blue} | Appendix B 1 |
| 2 | Terminal capability for guide and waiting rule | {blue}Keep the fallback (checks without guide, AC-API-04-17); ask ABC for the terminal make and model.{/blue} | Appendix B 2 (Q-002) |
| 3 | Level of the limits: tenant, site or group; the route is `/admin/v1/policy` in EPIC-TEN-06 and `/admin/v1/sites/{id}/policy` in Annex D.4 | {blue}Per site with a group override, as the epic suggests; `GateLimitsPort.read(tenant_id, group_id)` already takes both, so the answer changes only the adapter.{/blue} | Appendix B 4; contract-overlaps |
| 4 | `site_policies` has no centre zone, dominance ratio or minimum pixels | {blue}Add three columns in the workspace migration of EPIC-TEN-06; until then these three stay at the standard values.{/blue} | design question |
| 5 | `verification_logs` has no column for gate figures (AC-SEC-API-04-09) | {blue}Add `gate_figures jsonb not null default '{}'` in the operations migration (EPIC-TEN-07).{/blue} | design question |
| 6 | Role for gate limits | {blue}Tenant Admin only; Platform Support read-only; one permission row `gate_limits.write` in `RolePermissionPolicy`. Confirm with EPIC-TEN-06.{/blue} | Appendix B 12 |
| 7 | Platform ranges of the limits (values, who changes them) | {blue}Face height 10 to 35 %, minimum pixels 40 to 200, centre zone 20 to 50 %, yaw and pitch 10 to 35 degrees, roll 10 to 30, dominance 1.2 to 3.0; held in `PresenceGateSettings`, changed by Platform Super Admin only. ABC to confirm after calibration.{/blue} | Appendix B 8 |
| 8 | Plain value objects in `libs/*/models/` | {blue}Allow them (frozen dataclasses with no database import) or move them to a `values/` folder; confirm with the structure checker.{/blue} | design question |
| 9 | May an admin-scope key call inspect-frame? Which group applies, since the request has no `group_id`? | {blue}Device scope only. Use the tenant-level limits; add an optional `group_id`, checked against the tenant, if ABC needs per-group guides.{/blue} | design question |
| 10 | Rate limit and size cap of inspect-frame; usage and logging | {blue}Own bucket (1800 per key per minute), smaller body cap, not counted in usage, not logged (AC-API-04-14 stays blue).{/blue} | Appendix B 6, Appendix B 7, Appendix B 13 |
| 11 | Head-pose code mapping; reading of 'equally close'; picture-quality codes (`TOO_BLURRY`, `TOO_DARK`, `TOO_BRIGHT`) at check time; reply field names and hint wording | {blue}Yaw gives TURNED_AWAY, pitch and roll give the two tilt codes; 'equally close' means ratio under 1.8; picture-quality refusals go to EPIC-API-02; names fixed in the OpenAPI file; ABC supplies hint wording.{/blue} | Appendix B 3, Appendix B 9, Appendix B 10, Appendix B 11 |
| 12 | Method names of the platform classes (for example `ApiKeyAuthenticationService.authenticate`, `RateLimitService.hit`) | {blue}Align this LLD with the LLD of EPIC-SEC-01 when it is published; class names are from its section 9c.{/blue} | design question |

## 12. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft (pass 1): sections 1 to 12, 7a control table | Deepmindz |
| change record R128 | 16 December 2026 | `inspect-frame` uses the capture stage's gate and profile (`CaptureInspectService` over `CaptureStageService.inspect`) instead of the separate presence gate limits, so it agrees with verify, identify and enrol; refusals carry the figures (FR-022.3). The old `InspectFrameService` is no longer wired. Open: an optional group in the request. | Deepmindz |

**Decision register (5 Dec 2026).** The cross-epic decisions DR-01 to DR-22 in `docs/foundation/DECISIONS-LLD-v0.1.md` bind the sub-tasks and the next version of this LLD (v0.2). Where this document differs from the register (migration numbers, owners of shared classes, routes, table columns, names), the register applies.
