# Tasks R97 / S193 - Dashboard speed measurement

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's instruction "go R97 as you recommend"; the roll-up was replaced by a measurement first (see RELEASE.md).

- [x] Task 1: Baseline: run every test of S01 to S192 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R96.
  - Completed: 2026-12-10 - baseline = R96 gate (backend 3884, Vitest 1344, Playwright 293, PostgreSQL 86)

- [x] Task 2: Speed script `scripts/dashboard_speed_check.py` and `scripts/db/run_dashboard_speed.sh`: made-up checks of one made-up tenant, each dashboard read timed five times for 1, 7 and 31 days, everything removed afterwards (P0)  [US-TEN01-006]
  - Tests first: `test_dashboard_speed_check.py` (`TC-TEN01-006-S01`..`S03`)
  - Files: `dashboard_speed_check.py`, `run_dashboard_speed.sh`
  - Acceptance: counts and times only; the address of the database comes from the environment.
  - Completed: 2026-12-10 - built

- [x] Task 3: Measurement on real PostgreSQL 16 with 300,000 and 3,000,000 checks (P0)  [US-TEN01-006]
  - Tests first: by run; results kept
  - Files: `test-results/speed/dashboard-speed-300k.txt`, `dashboard-speed-3m.txt`
  - Acceptance: the table shows where the raw-log reads become slow.
  - Completed: 2026-12-10 - done: slowest read 0.7 s at 300,000 checks, 3.6 s at 3,000,000
