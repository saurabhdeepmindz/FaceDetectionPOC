# Tasks R78 / S155 - Real face parts

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Cut by the owner's instruction "go R78 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S154 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R77.
  - Completed: 2026-12-09 - baseline = R77 gate (backend 3710, Vitest 1311, Playwright 284, PostgreSQL 80)

- [x] Task 2: Face detector on YuNet (boxes and five landmarks), head angles from the landmarks (P0)  [US-API04-001]
  - Tests first: `test_face_pixel_services.py` (`TC-API04-001-P20` to `P24`, `S20`)
  - Files: `yunet_face_detector_service.py`, `landmark_head_pose_service.py`, `face_detector_port.py`
  - Acceptance: faces best first with landmarks; no face is an empty list; a missing model is 503; yaw, pitch, roll from geometry.
  - Completed: 2026-12-09 - built

- [x] Task 3: Picture figures for the gate: face size, position, angles, sharpness, brightness (P0)  [US-API01-002, US-API04-001]
  - Tests first: `test_image_figures_service.py` (`TC-API01-002-P20`, `P21`, `S20`)
  - Files: `image_figures_service.py`, `opencv_picture_stats_service.py`
  - Acceptance: the existing gate rules run on real measurements.
  - Completed: 2026-12-09 - built

- [x] Task 4: Aligned face template (find, straighten to 112 by 112, AuraFace) and live-person score on the 2.7 and 4.0 face crops (MiniFASNet pair) (P0)  [US-API01-004, US-API03-002]
  - Tests first: `test_face_pixel_services.py` (`TC-API01-004-P20`, `S20`, `TC-API03-002-P20`, `S20`, `S21`)
  - Files: `aligned_face_embedder_service.py`, `face_crop_live_person_service.py`
  - Acceptance: the recogniser gets a 112 crop; each liveness model its own crop; no face is never live.
  - Completed: 2026-12-09 - built

- [x] Task 5: Frames of different sizes are a client error (400), not a fault (P1)  [US-API03-002]
  - Tests first: `TC-API03-002-S22`, `TC-API03-002-P04`
  - Files: `opencv_burst_signals_service.py`
  - Acceptance: a mixed-size burst answers 400.
  - Completed: 2026-12-09 - fixed
