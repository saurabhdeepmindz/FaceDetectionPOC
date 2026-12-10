# Tasks R76 / S152 - Close

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. The close of the same release.

- [x] Task 1: Baseline: run every test of S01 to S151 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S151.
  - Completed: 2026-12-09 - baseline = S151 closing

- [x] Task 2: RUN-LOCAL step 42 (how to try the automatic refresh) (P1)  [US-TEN01-003]
  - Tests first: none
  - Files: `Docs/runbook/RUN-LOCAL.md`
  - Acceptance: the step names the choice and what to expect.
  - Completed: 2026-12-09 - written

- [x] Task 3: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R76/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-09 - closing: Vitest 1311, Playwright 284
