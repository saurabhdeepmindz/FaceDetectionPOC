# Tasks R94 / S188 - Deploy, conformance run and close

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Run and close.

- [x] Task 1: Baseline: run every test of S01 to S187 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S187.
  - Completed: 2026-12-10 - baseline = S187 closing

- [x] Task 2: Deploy to Railway and run the conformance pack again with a tenant key (Recognition only) (P0)  [US-API05-015]
  - Tests first: by hand
  - Files: none
  - Acceptance: the pack gives 11 of 12.
  - Completed: 2026-12-10 - done: 11 of 12; the open documentation page of the test service is the 12th, on purpose

- [x] Task 3: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R94/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-10 - closing: backend 3877, Vitest 1337, Playwright 290, PostgreSQL 84
