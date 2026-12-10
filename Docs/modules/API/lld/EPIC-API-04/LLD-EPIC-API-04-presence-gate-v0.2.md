# LLD EPIC-API-04 Presence gate (v0.2 - change list)

FaceDetectAPI (FDAPI) - Phase 1. Colour rule: black is stated or agreed; blue is Suggested, to confirm. Paths are relative to `source-code/backend/`. Version 0.2 is a change list over v0.1 (read v0.1 first); the code headers `@lld-synced v0.2` point here.

## 1. What changes and why
Change request CR-FDAPI-0001, story **US-API04-008** (release R103, sprints S205 and S206). The head angles of the gate (rule 4) were estimated from eye and nose distances. v0.2 measures them with a 3D fit and keeps the old estimate as the fallback. The gate rules, codes and limits of v0.1 are unchanged.

## 2. Reuse and change register
| Item | Platform or domain | Action | File |
|---|---|---|---|
| `SolvePnpHeadPoseService` | domain (module M006, runtime in `libs/ml_runtime`) | new: five face landmarks (nose tip, both eyes, both mouth corners) against a standard head shape; returns yaw, pitch, roll in degrees; any failure returns the landmark estimate | `libs/ml_runtime/services/solvepnp_head_pose_service.py` |
| `libs/ml_runtime/__init__.py` | door | extend: export the service | same |
| `ModelSettings.head_pose_method` | platform config | new field `pnp` (default) or `landmarks`; env `FDAPI_MODEL_HEAD_POSE_METHOD` | `config/models.py` |
| `pipeline_wiring.py` | composition | choose the head-pose service from the setting | `apps/recognition_api/runtime/pipeline_wiring.py` |

## 3. Behaviour
1. The detector gives five landmarks (nose tip, two eyes, two mouth corners); the service needs all five. It fits them with `solvePnP` (camera matrix from the frame size, no lens distortion) and converts the rotation to yaw, pitch and roll.
2. Sign convention: positive yaw is the nose to the right of the picture (the person's own left on an unmirrored camera).
3. If the fit fails, or a value is not finite, the landmark estimate is returned; the gate never errors on pose.
4. The gate limits (22 degrees yaw and pitch, 20 degrees roll) are unchanged and still read from policy.

## 4. Test cases
`TC-API04-008-P01` to `P08` (pose of synthetic faces at known angles, fallback, sign, wiring choice) and `S01`, `S02` (no input is trusted; no exception leaves the service). Files: `libs/ml_runtime/services/test_solvepnp_head_pose_service.py`, `libs/ml_runtime/test_ml_factory.py`.

## 5. Open points
Accuracy of the fit on real faces is checked on ABC's pictures (action A5, pending).
