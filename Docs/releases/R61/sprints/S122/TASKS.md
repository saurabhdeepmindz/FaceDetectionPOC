# Tasks R61 / S122 - Reason dialog and roles note (front end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S121; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 - baseline = S121 closing (backend 3536, Vitest 1155, Playwright 246 + 2 known + 1 skipped)

- [x] Task 2: Service and hook send the reason with the new status (P0)  [US-PLT01-008, 009]
  - Tests first: `tenants.detail.service.test.ts`, `useTenantDetail.test.tsx`
  - Files: `tenants.service.ts`, `useTenantDetail.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `changeStatus(id, status, reason, confirm)`

- [x] Task 3: One dialog for Suspend, Reactivate and Offboard: the question, a required reason, for an offboard the short code typed again; Cancel sends nothing (P0)  [US-PLT01-008, 009]
  - Tests first: `TenantDetailPage.test.tsx`, `TenantDetailRoute.test.tsx`
  - Files: `TenantDetailPage.tsx`, `tenant.constants.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `status-dialog`

- [x] Task 4: Roles note on the Tenant Users page (not on the platform list) (P0)  [US-TEN09-014]
  - Tests first: `UsersPage.test.tsx`
  - Files: `UsersPage.tsx`, `users.constants.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `roles-note`

- [x] Task 5: Browser tests: suspend and reactivate with a reason, offboard with reason and code, refused step, roles note; look test follows the new dialog (P0)  [US-PLT01-008, 009, US-TEN09-014]
  - Tests first: `tests/e2e/tenant-detail.spec.ts`, `tests/e2e/users.spec.ts`, `tests/ux/tenant-detail.ux.spec.ts`
  - Files: same
  - Acceptance: tests pass in a real browser.
  - Completed: 2026-12-08 - 4 cases changed, 1 added

- [x] Task 6: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R61/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-08 - closing: Vitest 1156, Playwright 246 passed + 2 known failures + 1 skipped; gate saved to `test-results/regression/2026-12-08_release/`; Go
