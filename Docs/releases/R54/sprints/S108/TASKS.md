# Tasks R54 / S108 - The Platform Usage Report page (front end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S107; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 - baseline = S107 closing (backend 3387, Vitest 1016, Playwright 188 + 2 known + 1 skipped)

- [x] Task 2: Reader of the platform usage answer (exact shape or nothing) (P0)  [US-PLT03-009]
  - Tests first: `platform-usage.service.test.ts`
  - Files: `usage.types.ts`
  - Acceptance: tests pass; a missing or mistyped figure is no reply.
  - Completed: 2026-12-08 - `readPlatformUsageReport`

- [x] Task 3: Service: read the report for a period and tenant, read the CSV; each status has its own result; a badly written month or tenant is never sent (P0)  [US-PLT03-009, 011]
  - Tests first: `platform-usage.service.test.ts`
  - Files: `usage.service.ts`
  - Acceptance: tests pass; the byte order mark is kept in the saved file.
  - Completed: 2026-12-08 - `platformReport`, `exportPlatformCsv`

- [x] Task 4: Hook: reads the filter, reads again when it changes and tells the address, one export at a time, session-ended and failures (P0)  [US-PLT03-009, 011]
  - Tests first: `usePlatformUsage.test.tsx`
  - Files: `usePlatformUsage.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `usePlatformUsage`

- [x] Task 5: Page: period and tenant lists, a row for each tenant and a total row, the how-counted box, No checks in this period, a warning if the outcomes do not add up, Export CSV (P0)  [US-PLT03-009, 010, 011]
  - Tests first: `PlatformUsagePage.test.tsx`
  - Files: `PlatformUsagePage.tsx`, `usage.constants.ts`
  - Acceptance: tests pass; tenant names are plain text; no price or invoice anywhere.
  - Completed: 2026-12-08 - `PlatformUsagePage`

- [x] Task 6: Route and the console page `/platform/usage`: the period and tenant are kept in the address, the CSV is saved as a file, an ended session opens the Session ended page (P0)  [US-PLT03-009, 011]
  - Tests first: `usePlatformUsage.test.tsx` (route)
  - Files: `PlatformUsageRoute.tsx`, `app/(console)/platform/usage/page.tsx`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - page `/platform/usage`

- [x] Task 7: Browser tests: the table and names as text, a choice asks again and shows in the address, the address is read on opening, No checks in this period, CSV download named for the period, too many exports, retry and ended session (P0)  [US-PLT03-009, 010, 011]
  - Tests first: `tests/e2e/platform-usage.spec.ts` (7 new)
  - Files: same
  - Acceptance: tests pass in a real browser.
  - Completed: 2026-12-08 - 7 new cases

- [x] Task 8: Look-and-place test: the table above the how-counted box, a coloured warning, a total row, no sideways scroll (P0)  [US-PLT03-009]
  - Tests first: `tests/ux/platform-usage.ux.spec.ts` (1 new)
  - Files: same
  - Acceptance: passes.
  - Completed: 2026-12-08 - 1 new case

- [x] Task 9: Regression and close of the sprint (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 - closing: Vitest 1032, Playwright 196 passed + 2 known failures + 1 skipped

- [x] Task 10: Release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R54/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-08 - gate saved to `test-results/regression/2026-12-08_release/`; Go
