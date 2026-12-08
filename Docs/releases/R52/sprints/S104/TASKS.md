# Tasks R52 / S104 - Allowance and capabilities on the tenant page (front end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S103; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 - baseline = S103 closing (backend 3300, Vitest 963, Playwright 175 + 2 known + 1 skipped)

- [x] Task 2: Readers of the capability switches and of the allowance (exact shape or nothing) (P0)  [US-PLT02-009, 010]
  - Tests first: `tenant-limits.types.test.ts`
  - Files: `tenant-limits.types.ts`
  - Acceptance: tests pass; a missing or mistyped figure is no reply.
  - Completed: 2026-12-08 - `readFeatures`, `readAllowance`

- [x] Task 3: Service: read and set the switches, read the allowance; each status has its own result; a tenant id of another form is never sent (P0)  [US-PLT02-009, 010]
  - Tests first: `tenant-limits.service.test.ts`
  - Files: `tenant-limits.service.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `TenantLimitsService`

- [x] Task 4: Hook: both parts load together; a failed allowance read keeps the capabilities; a save shows the server's answer; a second save while one runs does nothing (P0)  [US-PLT02-009, 010]
  - Tests first: `useTenantLimits.test.tsx`
  - Files: `useTenantLimits.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `useTenantLimits`

- [x] Task 5: Panel: the allowance card (checks used, bar, warning from 80 per cent, used-up message) and the capabilities card (two ticks and a save button; text only for a role that may not change) (P0)  [US-PLT02-009, 010]
  - Tests first: `TenantLimitsPanel.test.tsx`
  - Files: `TenantLimitsPanel.tsx`
  - Acceptance: tests pass; the figures are the server's, never added up on the page.
  - Completed: 2026-12-08 - `TenantLimitsPanel`

- [x] Task 6: Wiring: the tenant page gets a slot under the limits card; the route fills it and reports an ended session (P0)  [US-PLT02-009, 010]
  - Tests first: `TenantDetailRoute.test.tsx` (4 new)
  - Files: `TenantDetailPage.tsx`, `TenantDetailRoute.tsx`
  - Acceptance: tests pass; support sees ticks without a save button.
  - Completed: 2026-12-08 - page slot

- [x] Task 7: Browser tests: allowance with the warning, one capability switched on and the one change sent, support has no save button, a refused change shows its reason (P0)  [US-PLT02-009, 010]
  - Tests first: `tests/e2e/tenant-detail.spec.ts` (4 new)
  - Files: same
  - Acceptance: tests pass in a real browser.
  - Completed: 2026-12-08 - 4 new cases

- [x] Task 8: Look-and-place test: four cards one under the other, a coloured warning, the brand-colour save button (P0)  [US-PLT02-009]
  - Tests first: `tests/ux/tenant-detail.ux.spec.ts` (1 new)
  - Files: same
  - Acceptance: passes.
  - Completed: 2026-12-08 - 1 new case

- [x] Task 9: Regression and close of the sprint (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 - closing: Vitest 991, Playwright 180 passed + 2 known failures + 1 skipped

- [x] Task 10: Release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R52/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-08 - gate saved to `test-results/regression/2026-12-08_release/`; Go
