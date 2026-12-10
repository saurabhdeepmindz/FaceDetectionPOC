# Tasks R85 / S170 - The integration guide and close

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. The guide and the close of the release.

- [x] Task 1: Baseline: run every test of S01 to S169 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S169.
  - Completed: 2026-12-10 - baseline = S169 closing

- [x] Task 2: Integration guide for ABC's developers (md and html): calls, fields, terminal flow, errors and retries, example code, ABC decisions, go-live list (P0)  [US-API05-001]
  - Tests first: `test_export_reason_codes.py` (`TC-API05-001-P34`: the guide names every route; the reference is current)
  - Files: `Docs/integration/INTEGRATION-GUIDE.md`, `README.md`, html
  - Acceptance: a developer can enrol, verify and handle every failure from the guide alone.
  - Completed: 2026-12-10 - written

- [x] Task 3: Real answers copied into the guide from the PC run with the real models (P1)  [US-API05-001]
  - Tests first: by hand
  - Files: `INTEGRATION-GUIDE.md`
  - Acceptance: the shown answers are real ones.
  - Completed: 2026-12-10 - done

- [x] Task 4: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R85/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-10 - closing: Vitest 1332, Playwright 290
