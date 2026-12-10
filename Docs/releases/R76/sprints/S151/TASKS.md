# Tasks R76 / S151 - Automatic refresh of the Dashboard

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Cut by the owner's instruction "go R76 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S150 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R75.
  - Completed: 2026-12-09 - baseline = R76 gate (backend 3709, Vitest 1307, Playwright 283, PostgreSQL 79)

- [x] Task 2: Hook: the automatic refresh (off, 30 s, 1 min, 5 min), quiet read, paused while the tab is hidden, last good figures kept on a failed read (P0)  [US-TEN01-003]
  - Tests first: `useDashboard.test.tsx` (`TC-TEN01-003-H30`)
  - Files: `monitoring/hooks/useDashboard.ts`
  - Acceptance: reads again on the interval without the loading state; stops when switched off; ends the session screen when the session has ended.
  - Completed: 2026-12-09 - built

- [x] Task 3: Dashboard page: the Refresh automatically choice and its wording (P0)  [US-TEN01-003]
  - Tests first: `DashboardPage.test.tsx` (`TC-TEN01-003-C30`)
  - Files: `DashboardPage.tsx`, `DashboardRoute.tsx`, `dashboard.constants.ts`
  - Acceptance: the choice shows in the filter bar; the chosen seconds reach the hook.
  - Completed: 2026-12-09 - built

- [x] Task 4: Browser test of the automatic refresh (P0)  [US-TEN01-003]
  - Tests first: `dashboard.spec.ts` (`TC-TEN01-003-J32`)
  - Files: `tests/e2e/dashboard.spec.ts`
  - Acceptance: a chosen interval reads again without a loading flash; switched off, no further reads.
  - Completed: 2026-12-09 - built
