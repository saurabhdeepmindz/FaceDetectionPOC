# Tasks R71 / S142 - Screens and corrections

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Screens of the same release.

- [x] Task 1: Baseline: run every test of S01 to S141 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S141.
  - Completed: 2026-12-09 - baseline = S141 closing (backend 3647, Vitest 1267, Playwright 275)

- [x] Task 2: Users page: Remove on a tenant Administrator and the last-Administrator refusal in words (P0)  [US-PLT04-017]
  - Tests first: `UsersPage.test.tsx` (`TC-PLT04-017-J10`), `users.service.test.ts` (`TC-PLT04-017-F10`)
  - Files: `UsersPage.tsx`, `users.service.ts`, `useUsers.ts`, `users.constants.ts`
  - Acceptance: the 409 is told apart by its code; the page says to invite another Administrator first.
  - Completed: 2026-12-09 - kind last_tenant_admin

- [x] Task 3: Tenant detail: the day an offboarded tenant's usage records are kept until (P0)  [US-PLT01-014]
  - Tests first: `TenantDetailPage.test.tsx` (`TC-PLT01-014-J10`, `J11`)
  - Files: `tenant.types.ts`, `TenantDetailPage.tsx`, `tenant.constants.ts`
  - Acceptance: shown only for an offboarded tenant; wording marked suggested.
  - Completed: 2026-12-09 - kept-until line

- [x] Task 4: Browser test of the removal (P0)  [US-PLT04-017]
  - Tests first: `people.spec.ts` (`TC-PLT04-017-J30`)
  - Files: same
  - Acceptance: removal then the refusal on the last one.
  - Completed: 2026-12-09 - 1 case

- [x] Task 5: Pending list and epic map corrected; regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`, `Docs/releases/R71/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-09 - closing: Vitest 1271, Playwright 276 passed + 2 known failures + 1 skipped; Go
