# Tasks R64 / S128 - Action Log screen and menu

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S127 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S127.
  - Completed: 2026-12-09 - baseline = S127 closing (backend 3575, Vitest 1209, Playwright 257)

- [x] Task 2: Action Log feature: types, service, hook (P0)  [US-PLT04-007]
  - Tests first: `actionlog.service.test.ts`, `ActionLogRoute.test.tsx` (`filterOk`)
  - Files: `features/actionlog/{types,services,hooks,constants}`
  - Acceptance: only checked dates and a whole cursor reach the server.
  - Completed: 2026-12-09 - read(filter, before)

- [x] Task 3: Action Log screen: date filter, rows with when (IST), who, what, on, result; more rows; Support is told it reads only (P0)  [US-PLT04-007]
  - Tests first: `ActionLogRoute.test.tsx`
  - Files: `ActionLogPage`, `ActionLogRoute`, `app/(console)/platform/action-log/page.tsx`
  - Acceptance: every cell is shown as text.
  - Completed: 2026-12-09 - page + route

- [x] Task 4: Menu: Action Log for both platform roles; Platform Administrator Users now also shown to Support (read-only page) (P0)  [US-PLT04-007, 009]
  - Tests first: `consoleNav.test.ts`, `ConsoleShell.test.tsx`, `console-shell.spec.ts`
  - Files: `consoleNav.ts`
  - Acceptance: each role sees only the pages the server lists for it.
  - Completed: 2026-12-09 - 2 items changed

- [x] Task 5: Browser tests: super administrator reads, filters and pages; Support reads and is told read only; ended session (P0)  [US-PLT04-007]
  - Tests first: `tests/e2e/action-log.spec.ts`
  - Files: same
  - Acceptance: tests pass in a real browser.
  - Completed: 2026-12-09 - 3 cases

- [x] Task 6: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R64/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-09 - closing: Vitest 1218, Playwright 260 passed + 2 known failures + 1 skipped; Go
