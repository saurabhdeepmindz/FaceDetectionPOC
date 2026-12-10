# Tasks R55 / S110 - The Platform Overview page (front end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S109; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 - baseline = S109 closing (backend 3398, Vitest 1032, Playwright 196 + 2 known + 1 skipped)

- [x] Task 2: Reader of the overview answer (exact shape or nothing) (P0)  [US-PLT03-006]
  - Tests first: `PlatformOverviewPage.test.tsx`
  - Files: `overview.types.ts`
  - Acceptance: tests pass; a missing or mistyped figure is no reply.
  - Completed: 2026-12-08 - `readPlatformOverview`

- [x] Task 3: Service and hook: read once, again on retry; each status has its own result (P0)  [US-PLT03-006]
  - Tests first: same
  - Files: `overview.service.ts`, `usePlatformOverview.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `OverviewService`, `usePlatformOverview`

- [x] Task 4: Page: four tiles (Active, Suspended, Offboarded, Checks this month) that open the tenant list or the usage report (P0)  [US-PLT03-006]
  - Tests first: same
  - Files: `PlatformOverviewPage.tsx`, `tenant.constants.ts`
  - Acceptance: tests pass; figures are the server's.
  - Completed: 2026-12-08 - tiles

- [x] Task 5: Busiest tenants card with a share bar and the note on how a check is counted; Close to their allowance card with a Limits button that opens the tenant (P0)  [US-PLT03-006]
  - Tests first: same
  - Files: same
  - Acceptance: tests pass; tenant names are plain text.
  - Completed: 2026-12-08 - two cards

- [x] Task 6: No tenants yet card with Create tenant for a Super Administrator; View-only Support gets a read-only note and no Create tenant button (P0)  [US-PLT03-007, 008]
  - Tests first: same
  - Files: same
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - empty state and support note

- [x] Task 7: Route and console page `/platform/overview`; an ended session opens the Session ended page (P0)  [US-PLT03-006]
  - Tests first: same (route)
  - Files: `PlatformOverviewRoute.tsx`, `app/(console)/platform/overview/page.tsx`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - page `/platform/overview`

- [x] Task 8: Browser tests: the tiles and cards, the buttons open their pages, no tenants yet, support, overview equals the usage report total, retry and ended session; look-and-place test (P0)  [US-PLT03-006, 007, 008, 013]
  - Tests first: `tests/e2e/platform-overview.spec.ts` (6 new), `tests/ux/platform-overview.ux.spec.ts` (1 new)
  - Files: same
  - Acceptance: tests pass in a real browser.
  - Completed: 2026-12-08 - 7 new cases

- [x] Task 9: Regression and close of the sprint (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 - closing: Vitest 1042, Playwright 203 passed + 2 known failures + 1 skipped

- [x] Task 10: Release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R55/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-08 - gate saved to `test-results/regression/2026-12-08_release/`; Go
