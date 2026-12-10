# Tasks R84 / S167 - The saved policy reaches the checks

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's instruction "go R84 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S166 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R83.
  - Completed: 2026-12-10 - baseline = R83 gate (backend 3742, Vitest 1332, Playwright 290, PostgreSQL 80)

- [x] Task 2: Saved policy reader for the device API: loads the tenant's saved strictness, face size and head angle, keeps them 30 seconds, falls back to the defaults (P0)  [US-TEN06-001, US-TEN06-004]
  - Tests first: `test_saved_policy_reader.py` (`TC-TEN06-004-P30`..`P32`, `S30`..`S32`)
  - Files: `saved_policy_reader.py`
  - Acceptance: a saved change is used within 30 seconds; a failed read never stops a check; tenants are kept apart.
  - Completed: 2026-12-10 - built

- [x] Task 3: Pipelines load the saved values before reading: verify, identify, enrol, liveness (`prepare_policy`), tenant gate profile in the capture stage (P0)  [US-TEN06-003]
  - Tests first: `test_saved_policy_reader.py` (`TC-TEN06-003-P30`, `P31`, `S30`)
  - Files: `policy_reader_port.py`, `check_pipeline_service.py`, `enrollment_pipeline_service.py`, `enrol_requirement_policy.py`, `liveness_only_pipeline_service.py`, `capture_stage_service.py`, `gate_profile_policy.py`
  - Acceptance: the strictness of the page is the `threshold_used` of the answer; the face size and head angle of the page steer the gate; with no saved values the old behaviour is unchanged.
  - Completed: 2026-12-10 - built

- [x] Task 4: Inspect-frame uses the saved face size and head angle (P1)  [US-API04-005]
  - Tests first: route tests unchanged; by hand with real photos
  - Files: `inspect_frame_service.py`, `inspect_frame_router.py`, `pipeline_wiring.py`
  - Acceptance: the guidance limits follow the tenant's page values.
  - Completed: 2026-12-10 - built
