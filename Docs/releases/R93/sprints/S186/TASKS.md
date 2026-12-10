# Tasks R93 / S186 - Documents and close

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Documents and the close of the release.

- [x] Task 1: Baseline: run every test of S01 to S185 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S185.
  - Completed: 2026-12-10 - baseline = S185 closing

- [x] Task 2: OpenAPI files made again; runbook page `Docs/runbook/REPORTS.md` (P1)  [US-API06-001]
  - Tests first: `TC-API05-001-P34` and the route inventory
  - Files: `Docs/openapi/*`, `Docs/runbook/REPORTS.md`
  - Acceptance: the route is in the contract and described.
  - Completed: 2026-12-10 - written

- [x] Task 3: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R93/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-10 - closing: backend 3873, Vitest 1337, Playwright 290, PostgreSQL 84
