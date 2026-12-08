# Tasks R46 / S92 - Send again and cancel on the user lists (front end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S91; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 — baseline = S91 closing (backend 3121, Vitest 674, Playwright 136 + 2 known + 1 skipped)

- [x] Task 2: Users: the service sends the invitation again or cancels it (P0)  [US-TEN09-003]
  - Tests first: `users.service.test.ts`
  - Files: `users.service.ts`
  - Acceptance: tests pass; every status maps to one outcome; a bad id is never sent.
  - Completed: 2026-12-08 — `UsersService.invitation`

- [x] Task 3: Users: the hook (one outcome per row, one call at a time) (P0)  [US-TEN09-003]
  - Tests first: `useUsers.test.tsx`
  - Files: `useUsers.ts`
  - Acceptance: tests pass; a refusal, a throw and an ended session are each handled.
  - Completed: 2026-12-08 — `resend`, `cancel`

- [x] Task 4: Users: Send again and Cancel invitation on a pending row, with one note per outcome (P0)  [US-TEN09-003, US-TEN09-004]
  - Tests first: `UsersPage.test.tsx`
  - Files: `UsersPage.tsx`, `users.constants.ts`
  - Acceptance: tests pass; a pending person has no Disable; a tenant Administrator has no Cancel; a cancelled row reads Cancelled with no buttons.
  - Completed: 2026-12-08 — page rows

- [x] Task 5: Users: the route passes the new actions (P0)  [US-TEN09-003]
  - Tests first: `UsersRoute.test.tsx`
  - Files: `UsersRoute.tsx`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 — route

- [x] Task 6: Browser tests: send again, cancel, mail failed, signed in already (stubbed API) (P0)  [US-TEN09-003]
  - Tests first: `tests/e2e/users.spec.ts` (2 new)
  - Files: same
  - Acceptance: tests pass in a real browser.
  - Completed: 2026-12-08 — 2 cases

- [x] Task 7: Regression and close of the sprint: re-run every test of S01 to S92; write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 — closing: Vitest 688, Playwright 138 passed + 2 known failures + 1 skipped

- [x] Task 8: Release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R46/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-08 — gate saved to `test-results/regression/2026-12-08_release/`; Go
