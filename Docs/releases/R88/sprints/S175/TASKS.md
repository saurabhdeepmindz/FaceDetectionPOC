# Tasks R88 / S175 - Live-person pass mark connected (Option A)

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's decision on Option A (10 December 2026).

- [x] Task 1: Baseline: run every test of S01 to S174 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R87.
  - Completed: 2026-12-10 - baseline = R87 gate (backend 3785, Vitest 1332, Playwright 290, PostgreSQL 80)

- [x] Task 2: Option A: the saved live-person pass mark is used by the checks (`pass_mark` in `LivenessInput`; single photo and the mean limit of the burst rule 2; read through `SavedPolicyReader.pass_mark_for`) (P0)  [US-TEN06-004]
  - Tests first: `test_pass_mark.py` (`TC-TEN06-004-P50`..`P53`, `S50`), `test_saved_policy_reader.py` (`P54`, `P55`)
  - Files: `live_person_check_port.py`, `single_photo_liveness_service.py`, `burst_liveness_service.py`, `burst_decision_policy.py`, `live_person_stage_service.py`, `capture_stage_service.py`, `saved_policy_reader.py`, `pipeline_wiring.py`
  - Acceptance: a saved pass mark changes the decision; no saved value keeps today's behaviour.
  - Completed: 2026-12-10 - built

- [x] Task 3: New start value and lowest value 0.58 (the tested platform limit) and migration 0033 (P0)  [US-TEN06-001]
  - Tests first: `test_policy_service.py`, `test_parameter_services.py`, `test_parameters_on_postgres.py`
  - Files: `policy_values_model.py`, `parameter_catalogue_policy.py`, `0033_liveness_pass_mark_connected.py`
  - Acceptance: no tenant can be weaker than the tested limit; saved 0.85 or lower than 0.58 becomes 0.58.
  - Completed: 2026-12-10 - built

- [x] Task 4: Documents: integration guide section 6 names the pass mark (P1)  [US-TEN06-004]
  - Tests first: `TC-API05-001-P34`
  - Files: `Docs/integration/INTEGRATION-GUIDE.md`
  - Acceptance: the guide states the default and range.
  - Completed: 2026-12-10 - written
