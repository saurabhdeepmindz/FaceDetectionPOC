# Tasks R89 / S178 - Console Delete button and close

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. The button and the close of the release.

- [x] Task 1: Baseline: run every test of S01 to S177 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S177.
  - Completed: 2026-12-10 - baseline = S177 closing

- [x] Task 2: Console Delete button: service `erase`, hook `erase`, page button with a confirmation question, row message, no button for a Viewer (P0)  [US-API07-002]
  - Tests first: `employees.service.test.ts` (`TC-API07-002-J70`, `S70`), `useEmployees.test.tsx` (`J71`), `EmployeesPage.test.tsx` (`J72`, `S71`)
  - Files: `employees.service.ts`, `useEmployees.ts`, `EmployeesPage.tsx`, `EmployeesRoute.tsx`, `employees.constants.ts`
  - Acceptance: the button asks first; the server decides again; the row shows the result.
  - Completed: 2026-12-10 - built

- [x] Task 3: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R89/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-10 - closing: backend 3819, Vitest 1337, Playwright 290, PostgreSQL 84
