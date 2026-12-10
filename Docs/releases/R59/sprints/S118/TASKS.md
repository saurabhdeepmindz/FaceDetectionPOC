# Tasks R59 / S118 - Remove, reset and the View-only Support view (front end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S117; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 - baseline = S117 closing (backend 3505, Vitest 1130, Playwright 230 + 2 known + 1 skipped)

- [x] Task 2: Reader of the read-only mark of the list answer (P0)  [US-PLT04-014]
  - Tests first: `users.types.test.ts`
  - Files: `users.types.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `readReadOnly`

- [x] Task 3: Service: remove (DELETE) and reset second factor; each status has its own result (P0)  [US-PLT04-013, US-TEN09-013]
  - Tests first: `users.service.test.ts`
  - Files: `users.service.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `remove`, `resetFactor`

- [x] Task 4: Hook: remove drops the row and names the person, the last Super Administrator in words, reset outcomes, one call at a time (P0)  [US-PLT04-013, US-TEN09-013]
  - Tests first: `useUsers.test.tsx`
  - Files: `useUsers.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `useUsers`

- [x] Task 5: Page: Remove and Reset second factor each with a question that names the person, Cancel sends nothing (P0)  [US-PLT04-013, US-TEN09-013]
  - Tests first: `UsersPage.test.tsx`
  - Files: `UsersPage.tsx`, `users.constants.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - questions

- [x] Task 6: View-only Support note; no action, no role list and no invite form for Support (P0)  [US-PLT04-014]
  - Tests first: same
  - Files: same
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - read-only view

- [x] Task 7: Route passes the new actions; the removed-person notice (P0)  [US-PLT04-013]
  - Tests first: `UsersRoute.test.tsx`
  - Files: `UsersRoute.tsx`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - route

- [x] Task 8: Browser tests: remove with a question, Cancel, last Super Administrator, second-factor reset and its failures, Support view, ended session; look-and-place test (P0)  [US-PLT04-013, 014, US-TEN09-013]
  - Tests first: `tests/e2e/people.spec.ts` (7 new), `tests/ux/people.ux.spec.ts` (1 new)
  - Files: same
  - Acceptance: tests pass in a real browser.
  - Completed: 2026-12-08 - 8 new cases

- [x] Task 9: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R59/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-08 - closing: Vitest 1148, Playwright 238 passed + 2 known failures + 1 skipped; gate saved to `test-results/regression/2026-12-08_release/`; Go
