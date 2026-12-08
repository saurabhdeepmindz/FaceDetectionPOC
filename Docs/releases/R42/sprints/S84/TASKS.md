# Tasks R42 / S84 - Unlock button, tenant detail with state and limits (front end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S83; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 — baseline = S83 closing (backend 3074, Vitest 536, Playwright 115 + 2 known + 1 skipped)

- [x] Task 2: Reset Requests: the unlock call in the service and the hook (one click at a time, outcome per row) (P0)  [US-LGN01-003]
  - Tests first: `resetRequests.service.test.ts`, `useOpenRequests.test.tsx`
  - Files: `features/approvals/services`, `hooks`
  - Acceptance: tests pass; no key is needed; an id that is not an identifier is never sent; a 401 ends the screen.
  - Completed: 2026-12-08 — `unlock`, `unlocks` map

- [x] Task 3: Reset Requests: Unlock button and notes on the page (P0)  [US-LGN01-003]
  - Tests first: `ResetRequestsPage.test.tsx`, `ResetRequestsRoute.test.tsx`
  - Files: `ResetRequestsPage.tsx`, `ResetRequestsRoute.tsx`, `approvals.constants.ts`
  - Acceptance: tests pass; Unlock shows only for a locked person; after an unlock the mark and the button go and Approve stays.
  - Completed: 2026-12-08 — button and notes

- [x] Task 4: Tenant detail: reading, service (get, change status, set limits) and the PUT transport (P0)  [US-PLT01-004]
  - Tests first: `tenants.detail.service.test.ts`
  - Files: `tenant.types.ts`, `tenants.service.ts`
  - Acceptance: tests pass; only a complete answer is accepted; each status becomes a named result.
  - Completed: 2026-12-08 — `getTenant`, `changeStatus`, `setLimits`

- [x] Task 5: Tenant detail: hook with one change at a time (P0)  [US-PLT01-004]
  - Tests first: `useTenantDetail.test.tsx`
  - Files: `useTenantDetail.ts`
  - Acceptance: tests pass; the page shows the tenant the server sent; a step not allowed loads the tenant again.
  - Completed: 2026-12-08 — `useTenantDetail`

- [x] Task 6: Tenant detail: page, route and page file at `/platform/tenants/[id]`; the list name opens it (P0)  [US-PLT01-004]
  - Tests first: `TenantDetailPage.test.tsx`, `TenantDetailRoute.test.tsx`, `page.test.tsx`, `TenantListPage.test.tsx`
  - Files: `features/tenants/components`, `app/(console)/platform/tenants/[id]/page.tsx`
  - Acceptance: tests pass; suspend, reactivate, offboard with the short code typed again, limits checked before sending; a role that may not change sees text only.
  - Completed: 2026-12-08 — page, route, page file

- [x] Task 7: Browser tests of the tenant detail and the unlock with screenshots (stubbed API) (P0)  [US-PLT01-004, US-LGN01-003]
  - Tests first: `tests/e2e/tenant-detail.spec.ts` (8), `tests/e2e/reset-requests.spec.ts` (2 new)
  - Files: same
  - Acceptance: tests pass in a real browser.
  - Completed: 2026-12-08 — 10 cases

- [x] Task 8: Look-and-layout test of the tenant detail (P1)  [US-PLT01-004]
  - Tests first: `tests/ux/tenant-detail.ux.spec.ts`
  - Files: same
  - Acceptance: two cards, coloured badge, primary button colour, the confirm box.
  - Completed: 2026-12-08 — 1 case

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S84; write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 — closing: Vitest 594, Playwright 126 passed + 2 known failures + 1 skipped

- [x] Task 10: Release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R42/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-08 — gate saved to `test-results/regression/2026-12-08_release/`; Go
