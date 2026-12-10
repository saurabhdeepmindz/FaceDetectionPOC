# Tasks R83 / S165 - The two standalone routes

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's instruction "go R83 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S164 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R82.
  - Completed: 2026-12-10 - baseline = R82 gate (backend 3739, Vitest 1332, Playwright 290, PostgreSQL 80)

- [x] Task 2: Wire the standalone live-person route: the liveness pipeline is installed with the shared capture stage, the policy reader and the call log (P0)  [US-API03-001]
  - Tests first: `test_real_wiring.py` (`TC-API03-001-P30`, `P31`); by hand with real photos
  - Files: `pipeline_wiring.py`
  - Acceptance: with the tenant capability on, two frames give `live`; with it off, 403 FEATURE_NOT_ENABLED.
  - Completed: 2026-12-10 - built

- [x] Task 3: Wire the inspect-frame route: frame analysis from the real detector, pose and decoder; platform default limits (P0)  [US-API04-005]
  - Tests first: `test_real_wiring.py` (`TC-API03-001-P30`), `test_default_gate_limits_service.py` (`TC-API04-005-P30`)
  - Files: `pipeline_wiring.py`, `default_gate_limits_service.py`, `real_wiring.py`
  - Acceptance: a good picture is ready; a small face gives ROAMING_TOO_FAR with a hint; stand-in mode leaves it at 503.
  - Completed: 2026-12-10 - built
