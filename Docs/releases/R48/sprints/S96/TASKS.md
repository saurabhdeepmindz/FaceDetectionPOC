# Tasks R48 / S96 - Sites and Groups page (front end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S95; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 — baseline = S95 closing (backend 3172, Vitest 756, Playwright 144 + 2 known + 1 skipped)

- [x] Task 2: Sites: the readers of an entry and of the list (a damaged answer is a failure) (P0)  [US-TEN04-006]
  - Tests first: `sites.types.test.ts`
  - Files: `features/sites/types/sites.types.ts`
  - Acceptance: tests pass; the group id must have its shape; the count must be a whole number.
  - Completed: 2026-12-08 — `readSite`, `readSites`

- [x] Task 3: Sites: the service (list, add with a fresh Idempotency-Key, rename, change state; each 409 reason is its own outcome; a bad id is never sent) (P0)  [US-TEN04-006 to 009]
  - Tests first: `sites.service.test.ts`
  - Files: `sites.service.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 — `SitesService`

- [x] Task 4: Sites: the hook (one outcome per row, one call at a time, the list read again quietly after a change) (P0)  [US-TEN04-007 to 009]
  - Tests first: `useSites.test.tsx`
  - Files: `useSites.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 — `useSites`

- [x] Task 5: Sites: the page (table, add form, rename in the row, Deactivate and Activate with the last-active warning; read-only for a viewer) and the route (P0)  [US-TEN04-006 to 010]
  - Tests first: `SitesPage.test.tsx`, `SitesRoute.test.tsx`
  - Files: `SitesPage.tsx`, `SitesRoute.tsx`, `sites.constants.ts`
  - Acceptance: tests pass; names are text only; a viewer has no form, no Action column and no button.
  - Completed: 2026-12-08 — page and route

- [x] Task 6: The page file `app/(console)/sites/page.tsx` and the menu: a viewer now sees Sites and Groups (read only) (P0)  [US-TEN04-010]
  - Tests first: `page.test.tsx`, `consoleNav.test.ts`
  - Files: `app/(console)/sites/page.tsx`, `consoleNav.ts`
  - Acceptance: tests pass; only a tenant administrator gets the change buttons.
  - Completed: 2026-12-08 — page file; menu item for both tenant roles

- [x] Task 7: Browser tests: list, viewer read-only, add, duplicate, rename, deactivate and activate, an ended session; one look-and-place test (P0)  [US-TEN04-006 to 010]
  - Tests first: `tests/e2e/sites.spec.ts` (7), `tests/ux/sites.ux.spec.ts` (1)
  - Files: same
  - Acceptance: tests pass in a real browser.
  - Completed: 2026-12-08 — 8 cases

- [x] Task 8: Regression and close of the sprint: re-run every test of S01 to S96; write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 — closing: Vitest 828, Playwright 152 passed + 2 known failures + 1 skipped

- [x] Task 9: Release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R48/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-08 — gate saved to `test-results/regression/2026-12-08_release/`; Go
