# Tasks R95 / S190 - Menu, browser tests and close

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Menu, deploy and close.

- [x] Task 1: Baseline: run every test of S01 to S189 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S189.
  - Completed: 2026-12-10 - baseline = S189 closing

- [x] Task 2: Menu item Reports for the tenant Administrator; menu tests; browser tests of the page (P0)  [US-API06-001]
  - Tests first: `consoleNav.test.ts`; `reports.spec.ts` (`TC-API06-001-J40`, `J41`, `J42`)
  - Files: `consoleNav.ts`, `tests/e2e/reports.spec.ts`
  - Acceptance: the item shows for the Administrator only; the download, the 429 text and the menu are tested in a browser.
  - Completed: 2026-12-10 - built

- [x] Task 3: Runbook page updated; deploy the admin API and the console to Railway (P1)  [US-API06-001]
  - Tests first: by hand
  - Files: `Docs/runbook/REPORTS.md`
  - Acceptance: the page is on the deployed console.
  - Completed: 2026-12-10 - done

- [x] Task 4: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R95/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-10 - closing: backend 3878, Vitest 1344, Playwright 293, PostgreSQL 84
