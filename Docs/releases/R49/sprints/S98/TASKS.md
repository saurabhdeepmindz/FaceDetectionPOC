# Tasks R49 / S98 - Employee List page (front end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S97; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 — baseline = S97 closing (backend 3212, Vitest 828, Playwright 152 + 2 known + 1 skipped)

- [x] Task 2: Employees: the readers of a row, a page and the group choices (no field for a face template) (P0)  [US-TEN02-005]
  - Tests first: `employees.types.test.ts`
  - Files: `features/employees/types/employees.types.ts`
  - Acceptance: tests pass; extra fields are dropped.
  - Completed: 2026-12-08 — `readEmployee`, `readPage`, `readGroups`

- [x] Task 3: Employees: the service (list with only the set parameters, groups, edit with the version, state change; each 409 reason is its own outcome; a bad id is never sent) (P0)  [US-TEN02-005 to 007]
  - Tests first: `employees.service.test.ts`
  - Files: `employees.service.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 — `EmployeesService`

- [x] Task 4: Employees: the hook (a new search starts again, Show more adds, a saved row is replaced by the answer, one call per row) (P0)  [US-TEN02-005 to 007]
  - Tests first: `useEmployees.test.tsx`
  - Files: `useEmployees.ts`
  - Acceptance: tests pass; a late answer of an older search is dropped.
  - Completed: 2026-12-08 — `useEmployees`

- [x] Task 5: Employees: the page (search and filters, table, Show more, Edit in the row, Deactivate and Activate; read-only for a viewer) and the route (P0)  [US-TEN02-005 to 009]
  - Tests first: `EmployeesPage.test.tsx`, `EmployeesRoute.test.tsx`
  - Files: `EmployeesPage.tsx`, `EmployeesRoute.tsx`, `employees.constants.ts`
  - Acceptance: tests pass; names and details are text only; a viewer has no Action column and no button; the edit form offers active groups and the person's own group.
  - Completed: 2026-12-08 — page and route

- [x] Task 6: The page file `app/(console)/employees/page.tsx` (the menu item already existed for both tenant roles) (P0)  [US-TEN02-009]
  - Tests first: `page.test.tsx`
  - Files: `app/(console)/employees/page.tsx`
  - Acceptance: tests pass; only a tenant administrator gets the change buttons.
  - Completed: 2026-12-08 — page file

- [x] Task 7: Browser tests: list, viewer read-only, search and filters, Show more, edit, a stale save, deactivate and activate, an ended session; one look-and-place test (P0)  [US-TEN02-005 to 009]
  - Tests first: `tests/e2e/employees.spec.ts` (8), `tests/ux/employees.ux.spec.ts` (1)
  - Files: same
  - Acceptance: tests pass in a real browser.
  - Completed: 2026-12-08 — 9 cases

- [x] Task 8: Regression and close of the sprint: re-run every test of S01 to S98; write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 — closing: Vitest 904, Playwright 161 passed + 2 known failures + 1 skipped

- [x] Task 9: Release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R49/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-08 — gate saved to `test-results/regression/2026-12-08_release/`; Go
