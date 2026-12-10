# Tasks R100 / S200 - Close

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Gate and close.

- [x] Task 1: Baseline: run every test of S01 to S199 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S199.
  - Completed: 2026-12-10 - baseline = S199 closing

- [x] Task 2: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R100/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-10 - closing: backend 3899, Vitest 1345, Playwright 292, PostgreSQL 97
