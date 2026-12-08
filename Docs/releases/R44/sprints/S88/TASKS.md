# Tasks R44 / S88 - Disable and Enable on the user lists (front end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S87; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 — baseline = S87 closing (backend 3103, Vitest 634, Playwright 131 + 2 known + 1 skipped)

- [x] Task 2: Users: the service calls disable and enable (P0)  [US-LGN01-003]
  - Tests first: `users.service.test.ts`
  - Files: `users.service.ts`
  - Acceptance: tests pass; the state the server answers is read; an answer without it is a failure; an id that is not an identifier is never sent.
  - Completed: 2026-12-08 — `UsersService.change`

- [x] Task 3: Users: the hook (one change at a time, outcome per row, the row takes the new state) (P0)  [US-LGN01-003]
  - Tests first: `useUsers.test.tsx`
  - Files: `useUsers.ts`
  - Acceptance: tests pass; a second click while it runs does nothing; a refusal keeps the row; an ended session ends the screen.
  - Completed: 2026-12-08 — `disable`, `enable`

- [x] Task 4: Users: the page with Disable and Enable and the wording (P0)  [US-LGN01-003]
  - Tests first: `UsersPage.test.tsx`
  - Files: `UsersPage.tsx`, `users.constants.ts`
  - Acceptance: tests pass; Disable for anyone not disabled, Enable for a disabled person; no Locked mark or Unlock for a disabled person.
  - Completed: 2026-12-08 — buttons and notes

- [x] Task 5: Users: the route passes the new actions (P0)  [US-LGN01-003]
  - Tests first: `UsersRoute.test.tsx`
  - Files: `UsersRoute.tsx`
  - Acceptance: tests pass; a click calls the service and the row shows the new state and Enable.
  - Completed: 2026-12-08 — route

- [x] Task 6: Browser tests of Disable and Enable with screenshots (stubbed API) (P0)  [US-LGN01-003]
  - Tests first: `tests/e2e/users.spec.ts` (2 new)
  - Files: same
  - Acceptance: tests pass in a real browser.
  - Completed: 2026-12-08 — 2 cases

- [x] Task 7: Look-and-layout test: the Disable button is an outline button (P1)  [US-LGN01-003]
  - Tests first: `tests/ux/users.ux.spec.ts`
  - Files: same
  - Acceptance: button visible and not the filled colour.
  - Completed: 2026-12-08 — 1 case extended

- [x] Task 8: Regression and close of the sprint: re-run every test of S01 to S88; write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 — closing: Vitest 650, Playwright 133 passed + 2 known failures + 1 skipped

- [x] Task 9: Release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R44/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-08 — gate saved to `test-results/regression/2026-12-08_release/`; Go
