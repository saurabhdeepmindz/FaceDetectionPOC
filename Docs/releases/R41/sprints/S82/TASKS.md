# Tasks R41 / S82 - Reset Requests page and Tenant List page (front end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S81; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 — baseline = S81 closing (backend 3059, Vitest 464, Playwright 104 + 2 known + 1 skipped)

- [x] Task 2: Approvals: reading the list and the service (list, approve with a key) (P0)  [US-LGN01-011]
  - Tests first: `src/features/approvals/types/resetRequests.types.test.ts`, `services/resetRequests.service.test.ts`
  - Files: `features/approvals/types`, `services`
  - Acceptance: tests pass; only a complete, well-typed answer is accepted; 401, 403, 404, 409, 503 each become a named result.
  - Completed: 2026-12-08 — `readOpenRequests`, `ResetRequestsService`

- [x] Task 3: Approvals: hook with one key per click and the outcome of each row (P0)  [US-LGN01-011]
  - Tests first: `hooks/useOpenRequests.test.tsx`
  - Files: `features/approvals/hooks/useOpenRequests.ts`
  - Acceptance: tests pass; a second click on a running row does nothing; an ended session ends the screen.
  - Completed: 2026-12-08 — `useOpenRequests`

- [x] Task 4: Approvals: Reset Requests page, route, page file and menu item (P0)  [US-LGN01-011]
  - Tests first: `ResetRequestsPage.test.tsx`, `ResetRequestsRoute.test.tsx`, `app/(console)/reset-requests/page.test.tsx`, `consoleNav.test.ts`
  - Files: `features/approvals/components`, `app/(console)/reset-requests/page.tsx`, `consoleNav.ts`
  - Acceptance: tests pass; the table has person, role, what to reset, asked, runs out, action; a locked person is marked; the empty card; the menu item shows for a Super Administrator and a Tenant Administrator only.
  - Completed: 2026-12-08 — page, route, page file and nav item; the console page lists in the test mirror the server

- [x] Task 5: Tenant list: the hook (search, status, page; newest answer only) (P0)  [US-PLT01-007]
  - Tests first: `hooks/useTenantList.test.tsx`
  - Files: `features/tenants/hooks/useTenantList.ts`
  - Acceptance: tests pass; a new search or status goes back to the first page; a 401 ends the screen.
  - Completed: 2026-12-08 — `useTenantList`

- [x] Task 6: Tenant list: page, route and page file at `/platform/tenants` (P0)  [US-PLT01-007]
  - Tests first: `TenantListPage.test.tsx`, `TenantListRoute.test.tsx`, `app/(console)/platform/tenants/page.test.tsx`
  - Files: `features/tenants/components`, `app/(console)/platform/tenants/page.tsx`, `tenant.constants.ts`
  - Acceptance: tests pass; wording as the high-fidelity page; Create tenant for a super administrator only, a view-only note for support; the empty card with Clear filter; names shown as text only.
  - Completed: 2026-12-08 — `TenantListPage`, `TenantListRoute`, page file

- [x] Task 7: Browser tests of both pages with screenshots (stubbed API) (P0)  [US-LGN01-011, US-PLT01-007]
  - Tests first: `tests/e2e/reset-requests.spec.ts` (4), `tests/e2e/tenant-list.spec.ts` (5)
  - Files: same
  - Acceptance: tests pass in a real browser.
  - Completed: 2026-12-08 — 9 cases; console-shell spec updated for the sixth menu item

- [x] Task 8: Look-and-layout tests of both pages (P1)  [US-LGN01-011, US-PLT01-007]
  - Tests first: `tests/ux/reset-requests.ux.spec.ts`, `tests/ux/tenant-list.ux.spec.ts`
  - Files: same
  - Acceptance: columns, coloured badge, primary button colour, filters above the table.
  - Completed: 2026-12-08 — 2 cases

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S82; write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 — closing: Vitest 536, Playwright 115 passed + 2 known failures + 1 skipped

- [x] Task 10: Release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R41/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-08 — gate saved to `test-results/regression/2026-12-08_release/`; Go
