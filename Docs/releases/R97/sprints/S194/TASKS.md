# Tasks R97 / S194 - Runbook page and close

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Page and close.

- [x] Task 1: Baseline: run every test of S01 to S193 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S193.
  - Completed: 2026-12-10 - baseline = S193 closing

- [x] Task 2: Runbook page with both tables and the reading: when the hourly roll-up pays off (P1)  [US-TEN01-006]
  - Tests first: none
  - Files: `Docs/runbook/DASHBOARD-SPEED.md`
  - Acceptance: the owner can decide on the roll-up from numbers.
  - Completed: 2026-12-10 - written

- [x] Task 3: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R97/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-10 - closing: backend 3887, Vitest 1344, Playwright 293, PostgreSQL 86
