# Tasks R43 / S86 - User list pages (front end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S85; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 — baseline = S85 closing (backend 3084, Vitest 594, Playwright 126 + 2 known + 1 skipped)

- [x] Task 2: Users: reading the list and the service (list, unlock) (P0)  [US-LGN01-003]
  - Tests first: `users.types.test.ts`, `users.service.test.ts`
  - Files: `features/users/types`, `services`
  - Acceptance: tests pass; only a complete answer is accepted; an id that is not an identifier is never sent.
  - Completed: 2026-12-08 — `readUsers`, `UsersService`

- [x] Task 3: Users: the hook (one unlock at a time, outcome per row) (P0)  [US-LGN01-003]
  - Tests first: `useUsers.test.tsx`
  - Files: `useUsers.ts`
  - Acceptance: tests pass; a second click while it runs does nothing; an ended session ends the screen.
  - Completed: 2026-12-08 — `useUsers`

- [x] Task 4: Users: the page with Unlock and the wording of both lists (P0)  [US-LGN01-003]
  - Tests first: `UsersPage.test.tsx`
  - Files: `UsersPage.tsx`, `users.constants.ts`
  - Acceptance: tests pass; own title for each list; Unlock only for a locked person; names as text only.
  - Completed: 2026-12-08 — `UsersPage`

- [x] Task 5: Users: route and the two page files (`/users`, `/platform/administrators`) (P0)  [US-LGN01-003]
  - Tests first: `UsersRoute.test.tsx`, both `page.test.tsx`
  - Files: `UsersRoute.tsx`, `app/(console)/users/page.tsx`, `app/(console)/platform/administrators/page.tsx`
  - Acceptance: tests pass; each menu item that was a coming-soon page now opens its list.
  - Completed: 2026-12-08 — route and two page files; the menu items already existed

- [x] Task 6: Browser tests of both lists with screenshots (stubbed API) (P0)  [US-LGN01-003]
  - Tests first: `tests/e2e/users.spec.ts` (4)
  - Files: same
  - Acceptance: tests pass in a real browser.
  - Completed: 2026-12-08 — 4 cases

- [x] Task 7: Look-and-layout test of the user list (P1)  [US-LGN01-003]
  - Tests first: `tests/ux/users.ux.spec.ts`
  - Files: same
  - Acceptance: four columns, coloured badge, outline Unlock button.
  - Completed: 2026-12-08 — 1 case

- [x] Task 8: Regression and close of the sprint: re-run every test of S01 to S86; write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 — closing: Vitest 634, Playwright 131 passed + 2 known failures + 1 skipped

- [x] Task 9: Release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R43/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-08 — gate saved to `test-results/regression/2026-12-08_release/`; Go
