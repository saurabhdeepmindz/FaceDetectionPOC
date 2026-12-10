# Tasks R103 / S205 - 3D head pose (solvePnP)

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (10 December 2026)**. Cut by the owner's instruction to implement the P1 action items of the gap analysis.

- [x] Task 1: Tests first: pose of synthetic faces at known angles, the sign convention, the fallback, the wiring choice (P0)  [US-API04-008]
  - Completed: 10 December 2026 - built

- [x] Task 2: Build `SolvePnpHeadPoseService` (five landmarks against an average face; any failure falls back to the landmark estimate) (P0)  [US-API04-008]
  - Completed: 10 December 2026 - built

- [x] Task 3: Add `ModelSettings.head_pose_method` (`pnp` default, `landmarks`) and choose the service in `pipeline_wiring.py` (P0)  [US-API04-008]
  - Completed: 10 December 2026 - built

- [x] Task 4: Export from the `libs/ml_runtime` door; header and RTM lines on every file (P0)  [US-API04-008]
  - Completed: 10 December 2026 - built
