# Tasks R58 / S116 - The Dashboard page (front end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S115; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 - baseline = S115 closing (backend 3470, Vitest 1102, Playwright 220 + 2 known + 1 skipped)

- [x] Task 2: Readers of the summary and series answers (exact shape or nothing) (P0)  [US-TEN01-003]
  - Tests first: `kpis.types.test.ts`
  - Files: `kpis.types.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `readKpiSummary`, `readKpiSeries`

- [x] Task 3: Service: summary, series and CSV download; each status has its own result (P0)  [US-TEN01-003, 013]
  - Tests first: `kpis.service.test.ts`
  - Files: `kpis.service.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `KpisService`

- [x] Task 4: Hook: window and gate filters, Apply, Refresh, one read at a time, failed read and Try again (P0)  [US-TEN01-008, 011]
  - Tests first: `useDashboard.test.tsx`
  - Files: `useDashboard.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `useDashboard`

- [x] Task 5: Page: four tiles, allowance meter and warning, panels (outcome mix, refusals by reason, checks over time, response time) as graph or table (P0)  [US-TEN01-003, 007, 009, 012]
  - Tests first: `DashboardPage.test.tsx`
  - Files: `DashboardPage.tsx`, `PanelCard`, `SeriesChart`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - page and panels

- [x] Task 6: Export CSV on each panel with its own note; too many exports said in words (P0)  [US-TEN01-013]
  - Tests first: same
  - Files: same
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - export

- [x] Task 7: No checks yet with Go to API Keys; suspended banner; Viewer read-only line (P0)  [US-TEN01-014, 015]
  - Tests first: same
  - Files: same
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - states

- [x] Task 8: Route and console page `/dashboard`; an ended session opens Session ended (P0)  [US-TEN01-003]
  - Tests first: `DashboardRoute.test.tsx`
  - Files: `DashboardRoute.tsx`, `app/(console)/dashboard/page.tsx`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - page `/dashboard`

- [x] Task 9: Browser tests: tiles and allowance, Viewer and filters, graph and table, CSV, too many exports, no data, suspended, failed read, ended session; look-and-place test (P0)  [US-TEN01-003 to 015]
  - Tests first: `tests/e2e/dashboard.spec.ts` (9 new), `tests/ux/dashboard.ux.spec.ts` (1 new)
  - Files: same
  - Acceptance: tests pass in a real browser.
  - Completed: 2026-12-08 - 10 new cases

- [x] Task 10: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R58/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-08 - closing: Vitest 1130, Playwright 230 passed + 2 known failures + 1 skipped; gate saved to `test-results/regression/2026-12-08_release/`; Go
