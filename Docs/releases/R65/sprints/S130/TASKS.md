# Tasks R65 / S130 - Devices page

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S129 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S129.
  - Completed: 2026-12-09 - baseline = S129 closing (backend 3593, Vitest 1218, Playwright 260)

- [x] Task 2: Devices feature: types, service, hook (P0)  [US-API10-003]
  - Tests first: `devices.service.test.ts`, `DevicesRoute.test.tsx`
  - Files: `features/devices/{types,services,hooks,constants}`
  - Acceptance: an id is put in a path only when it has the form of an id; the code is held in memory only until dismissed.
  - Completed: 2026-12-09 - register / rename / revoke / new code

- [x] Task 3: Devices screen: add form, table, code box shown once, rename, revoke after a second click, new code; a Viewer sees the table only (P0)  [US-API10-003, 005]
  - Tests first: `DevicesRoute.test.tsx`
  - Files: `DevicesPage`, `DevicesRoute`, `app/(console)/devices/page.tsx`
  - Acceptance: every text from the server is shown as text.
  - Completed: 2026-12-09 - page + route

- [x] Task 4: Menu: Devices for the tenant roles (P0)  [US-API10-003]
  - Tests first: `consoleNav.test.ts`, `console-shell.spec.ts`
  - Files: `consoleNav.ts`
  - Acceptance: a Viewer sees the item and the page is read only.
  - Completed: 2026-12-09 - 1 item

- [x] Task 5: Browser tests and a look-and-fit test on a phone (P0)  [US-API10-003]
  - Tests first: `tests/e2e/devices.spec.ts`, `tests/ux/devices.ux.spec.ts`
  - Files: same
  - Acceptance: tests pass in a real browser.
  - Completed: 2026-12-09 - 3 + 1 cases

- [x] Task 6: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R65/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-09 - closing: Vitest 1231, Playwright 264 passed + 2 known failures + 1 skipped; Go
