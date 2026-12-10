# LLD EPIC-API-03 Live-person check (v0.2 - change list)

FaceDetectAPI (FDAPI) - Phase 1. Colour rule: black is stated or agreed; blue is Suggested, to confirm. Paths are relative to `source-code/backend/`. Version 0.2 is a change list over v0.1 (read v0.1 first); the code headers `@lld-synced v0.2` point here.

## 1. What changes and why
Change request CR-FDAPI-0001. Two stories: **US-API03-017 Low-light relief** (release R104, S207 and S208) and **US-API03-018 Head-turn challenge** (release R106, S211 and S212). The five ordered burst rules and the pass codes of v0.1 are unchanged; the policy gets one earlier softening step and one new outcome.

## 2. US-API03-017 Low-light relief (R104)
| Item | Action | File |
|---|---|---|
| `LowLightEnhancerService` | new: if the mean grey level of the face crop is under the setting, apply gamma and local contrast; returns the crop and a dim flag | `libs/ml_runtime/services/low_light_enhancer_service.py` |
| `FaceCropLivePersonService` | brighten the crop before the model reads it; set the dim flag on the signals | `libs/ml_runtime/services/face_crop_live_person_service.py`, port `libs/ml_runtime/ports/live_person_model_port.py` |
| `BurstDecisionPolicy` | for a dim face the pass mark may fall by the relief values but never below the floors; a dark picture never raises a pass | `libs/liveness/policies/burst_decision_policy.py` |
| Burst and single-photo services | pass the dim flag | `libs/liveness/services/{burst,single_photo}_liveness_service.py` |
| `LivenessSettings.low_light_*` | new: `enabled`, `face_brightness` 78, `mean_relief` 0.07, `photo_relief` 0.06, `mean_floor` 0.45, `photo_floor` 0.30 (all with ranges) | `config/liveness.py` |

Tests: `TC-API03-017-P01` to `P14`, `S04` to `S09` (`test_low_light_enhancer_service.py`, `test_low_light_relief.py`).

## 3. US-API03-018 Head-turn challenge (R106)
New outcome `HEAD_TURN_CHALLENGE_REQUIRED`: the burst is plainly a face (mean score at or above `head_turn_floor` 0.36, or 0.26 for a dim face) but the decision would be a challengeable refusal. The reply carries a one-time token, the direction (`turn_left` or `turn_right`), the seconds allowed and the number of photos. The terminal calls `POST /v1/faces/challenge-complete` with the token and 2 to 5 new photos.

| Item | Action | File |
|---|---|---|
| `BurstDecisionPolicy._softened` | return `HEAD_TURN_CHALLENGE_REQUIRED` for challengeable codes when allowed | `libs/liveness/policies/burst_decision_policy.py` |
| `HeadTurnChallengeService` | make the challenge: random token (digits and letters, 32 or more), random direction, time to live; saves it in the turn store | `libs/liveness/services/head_turn_challenge_service.py` |
| `HeadTurnCheckService` | on completion judge the new burst: the head must have turned the right way by at least the minimum yaw change; the same person throughout the burst | `libs/liveness/services/head_turn_check_service.py` |
| `TurnStorePort` and `RedisTurnStoreService` | save and `consume` (read and delete in one step); holds tenant, call, group, user, direction, top_k and threshold only | `libs/liveness/ports/turn_store_port.py`, `libs/cache/services/redis_turn_store_service.py` |
| `LIVE_3D_HEAD_TURN_VERIFIED` | new pass code | `libs/liveness/enums/live_pass_code_enum.py` |
| `CheckPipelineService.complete` | consume the token (tenant-bound); unknown, used or expired token gives `INVALID_OR_REPLAYED_CHALLENGE`; store failure gives 503; then run the whole check again on the new photos | `libs/pipeline/services/check_pipeline_service.py` |
| `HeadTurnRequiredException`, error body `details` | carry token and direction in the standard error reply | `libs/pipeline/errors/head_turn_required_exception.py`, `libs/common/models/error_body_model.py`, `libs/common/services/error_body_service.py` |
| Route and schema | `POST /v1/faces/challenge-complete` (device key, same guards as the other check routes) | `apps/recognition_api/routers/liveness/challenge_complete_router.py`, `.../schemas/liveness/challenge_complete_request_schema.py`, `.../dependencies/pipeline_dependency.py` |
| `allow_challenge` | the single-photo, enrolment and standalone routes never offer a challenge | `libs/liveness/ports/live_person_check_port.py` and the stage services |
| `LivenessSettings.head_turn_*` | new: `enabled`, `floor`, `floor_dim`, `life_seconds` 35, `min_yaw_change` 9 degrees, `same_person_min` 0.30 (with ranges) | `config/liveness.py` |

Privacy and safety rules: no photo and no face record is stored; the token is single-use and bound to its tenant; identity and liveness come from the completion photos only; a challenge can only be asked of a burst that has already shown a plain face; an `INVALID_OR_REPLAYED_CHALLENGE` reply does not say which of unknown, used or expired applies.

Tests: `TC-API03-018-P01` to `P26`, `S01` to `S28` (`test_head_turn_policy.py`, `test_head_turn_services.py`, `test_redis_turn_store_service.py`, `test_head_turn_pipeline.py`, `tests/api/test_challenge_complete_route.py`, `test_error_body_details.py`, `test_liveness_door.py`).

## 4. Open points
- A flat photo turned in front of the camera could fake a yaw change. Defence: planar-motion rule 3, passive models, the same-person check. To be measured on ABC's pictures (action A5, pending).
- The new reply code and route change the terminal contract: the terminal needs the "turn your head" step (owner to confirm; change request).
