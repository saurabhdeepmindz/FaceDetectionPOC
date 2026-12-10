# Tasks R53 / S106 - The Tenant Usage page (front end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S105; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 - baseline = S105 closing (backend 3344, Vitest 991, Playwright 180 + 2 known + 1 skipped)

- [x] Task 2: Reader of the usage answer (exact shape or nothing) and the month choices (P0)  [US-TEN08-001]
  - Tests first: `usage.types.test.ts`
  - Files: `usage.types.ts`
  - Acceptance: tests pass; a missing or mistyped figure is no reply.
  - Completed: 2026-12-08 - `readUsageReport`, `monthChoices`

- [x] Task 3: Service: read a month, read the CSV of a period; each status has its own result; a badly written month or date is never sent (P0)  [US-TEN08-001, 002]
  - Tests first: `usage.service.test.ts`
  - Files: `usage.service.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `UsageService`

- [x] Task 4: Hook: reads the chosen month, exports the days shown, one export at a time, session-ended and failures (P0)  [US-TEN08-001, 002]
  - Tests first: `useUsage.test.tsx`
  - Files: `useUsage.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `useUsage`

- [x] Task 5: Page: the meter (checks used, bar, 80 per cent warning, used-up message), month choice, the days table newest first with a total, No usage yet, the Viewer line, Export CSV (P0)  [US-TEN08-001, 002]
  - Tests first: `UsagePage.test.tsx`
  - Files: `UsagePage.tsx`, `usage.constants.ts`
  - Acceptance: tests pass; the figures are the server's, never added up on the page.
  - Completed: 2026-12-08 - `UsagePage`

- [x] Task 6: Route and the console page `/usage`: saves the CSV as a file, opens the Session ended page when the session has ended (P0)  [US-TEN08-001, 002]
  - Tests first: `UsageRoute.test.tsx`
  - Files: `UsageRoute.tsx`, `app/(console)/usage/page.tsx`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - page `/usage`

- [x] Task 7: Browser tests: meter and days, Viewer line with warning and a month change, No usage yet, CSV download named for the period, too many exports, retry after a failed read, ended session (P0)  [US-TEN08-001, 002]
  - Tests first: `tests/e2e/usage.spec.ts` (7 new)
  - Files: same
  - Acceptance: tests pass in a real browser.
  - Completed: 2026-12-08 - 7 new cases

- [x] Task 8: Look-and-place test: the meter above the days, a coloured warning, a total row, no sideways scroll (P0)  [US-TEN08-001]
  - Tests first: `tests/ux/usage.ux.spec.ts` (1 new)
  - Files: same
  - Acceptance: passes.
  - Completed: 2026-12-08 - 1 new case

- [x] Task 9: Regression and close of the sprint (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 - closing: Vitest 1016, Playwright 188 passed + 2 known failures + 1 skipped

- [x] Task 10: Release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R53/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-08 - gate saved to `test-results/regression/2026-12-08_release/`; Go
