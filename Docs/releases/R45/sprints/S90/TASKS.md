# Tasks R45 / S90 - Invite form and role select on the user lists (front end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S89; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 — baseline = S89 closing (backend 3113, Vitest 650, Playwright 133 + 2 known + 1 skipped)

- [x] Task 2: Users: the service sends an invite and a role change (body as JSON, console header on) (P0)  [US-TEN09-002]
  - Tests first: `users.service.test.ts`
  - Files: `users.service.ts`, `users.types.ts`
  - Acceptance: tests pass; every status maps to one outcome; an answer that is not a person is a failure; a bad id is never sent.
  - Completed: 2026-12-08 — `UsersService.invite`, `setRole`, `readInvited`

- [x] Task 3: Users: the hook (one invite at a time, the new person joins the list, a role change updates the row) (P0)  [US-TEN09-002]
  - Tests first: `useUsers.test.tsx`
  - Files: `useUsers.ts`
  - Acceptance: tests pass; a second invite while one runs does nothing; an ended session ends the screen.
  - Completed: 2026-12-08 — `invite`, `setRole`

- [x] Task 4: Users: the invite form on both lists (address, role of the right side, one note per outcome) (P0)  [US-TEN09-002, US-PLT04-002]
  - Tests first: `UsersPage.test.tsx`
  - Files: `UsersPage.tsx`, `users.constants.ts`
  - Acceptance: tests pass; an empty address sends nothing; the platform list offers Support and Super Administrator, the tenant list Tenant Viewer.
  - Completed: 2026-12-08 — `InviteForm`

- [x] Task 5: Users: a role select on every row with the roles of the person's own side (P0)  [US-PLT04-005]
  - Tests first: `UsersPage.test.tsx`
  - Files: `UsersPage.tsx`
  - Acceptance: tests pass; the change gives the id and the role; the note says the person signs in again.
  - Completed: 2026-12-08 — role select and note

- [x] Task 6: Users: the route passes the new actions (P0)  [US-TEN09-002]
  - Tests first: `UsersRoute.test.tsx`
  - Files: `UsersRoute.tsx`
  - Acceptance: tests pass; an invite shows the new person in the list.
  - Completed: 2026-12-08 — route

- [x] Task 7: Browser tests of invite, a refused invite and a role change with screenshots (stubbed API) (P0)  [US-TEN09-002]
  - Tests first: `tests/e2e/users.spec.ts` (3 new)
  - Files: same
  - Acceptance: tests pass in a real browser.
  - Completed: 2026-12-08 — 3 cases

- [x] Task 8: Look-and-layout test: the invite form sits above the table with a filled Send button (P1)  [US-TEN09-002]
  - Tests first: `tests/ux/users.ux.spec.ts`
  - Files: same
  - Acceptance: button filled, form above the table.
  - Completed: 2026-12-08 — 1 case extended

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S90; write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 — closing: Vitest 674, Playwright 136 passed + 2 known failures + 1 skipped

- [x] Task 10: Release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R45/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-08 — gate saved to `test-results/regression/2026-12-08_release/`; Go
