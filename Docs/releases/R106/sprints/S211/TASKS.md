# Tasks R106 / S211 - Head-turn challenge and completion route

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (10 December 2026)**. Cut by the owner's instruction to implement the P1 action items of the gap analysis.

- [x] Task 1: Tests first: policy, services, Redis turn store, pipeline, the route, the error body details (P0)  [US-API03-018]
  - Completed: 10 December 2026 - built

- [x] Task 2: Burst decision returns `HEAD_TURN_CHALLENGE_REQUIRED` for a plainly present but unclear face (mean score at or above 0.36, or 0.26 when dim) (P0)  [US-API03-018]
  - Completed: 10 December 2026 - built

- [x] Task 3: Build `HeadTurnChallengeService`, `HeadTurnCheckService` and `RedisTurnStoreService` (single-use, tenant-bound, no photo or face record kept) (P0)  [US-API03-018]
  - Completed: 10 December 2026 - built

- [x] Task 4: Add `CheckPipelineService.complete` and the route `POST /v1/faces/challenge-complete`; standard error body gets `details` (P0)  [US-API03-018]
  - Completed: 10 December 2026 - built

- [x] Task 5: New pass code `LIVE_3D_HEAD_TURN_VERIFIED`; single-photo, enrolment and standalone routes never offer a challenge (P0)  [US-API03-018]
  - Completed: 10 December 2026 - built

- [x] Task 6: Regenerate the OpenAPI files, the reason-code list and the integration guide (P0)  [US-API03-018]
  - Completed: 10 December 2026 - built
