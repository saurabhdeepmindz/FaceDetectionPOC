# Tasks R87 / S173 - Models loaded at start

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's instruction "go R87 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S172 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R86.
  - Completed: 2026-12-10 - baseline = R86 gate (backend 3771, Vitest 1332, Playwright 290, PostgreSQL 80)

- [x] Task 2: Warm-up of the real models: `warm_up` on the face detector, the face model and the live-person models; `WarmUpService`; started in the background at start-up (P0)  [US-API06-002]
  - Tests first: `test_warm_up_service.py` (`TC-API06-002-P35`..`P37`, `S36`)
  - Files: `yunet_face_detector_service.py`, `auraface_embedder_service.py`, `minifasnet_live_person_service.py`, `face_crop_live_person_service.py`, `warm_up_service.py`, `pipeline_wiring.py`, `main.py`
  - Acceptance: the first check after a start is as fast as the next.
  - Completed: 2026-12-10 - built

- [x] Task 3: `/health/ready` says ready only after the warm-up is done (P0)  [US-API06-002]
  - Tests first: `test_warm_up_service.py` (`TC-API06-002-S37`)
  - Files: `readiness_wiring.py`
  - Acceptance: while loading, 503 with `models` failed; then 200.
  - Completed: 2026-12-10 - built
