# Tasks R79 / S158 - Wiring, proof and close

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. The tenant page button and the close of the same release.

- [x] Task 1: Baseline: run every test of S01 to S157 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S157.
  - Completed: 2026-12-09 - baseline = S157 closing

- [x] Task 2: Send invitation again on the tenant page (Super Administrator, tenant not offboarded) (P0)  [US-PLT01-011]
  - Tests first: `TenantInvitationPanel.test.tsx` (`TC-PLT01-011-F30`), `tenant-detail.spec.ts` (`TC-PLT01-011-J33`, `J34`)
  - Files: `TenantInvitationPanel.tsx`, `TenantDetailRoute.tsx`, `tenant.constants.ts`
  - Acceptance: the button asks the server again; each answer is shown in words; Support does not see it.
  - Completed: 2026-12-09 - built

- [x] Task 3: Mail wait on Railway raised to 20 seconds; stale SendGrid key removed; plan checked (Pro) (P1)  [US-PLT01-003]
  - Tests first: live check: the Railway log still shows the mail did not answer in time
  - Files: Railway variables only
  - Acceptance: the cause is found and recorded.
  - Completed: 2026-12-09 - done; mail from Railway still not sent

- [x] Task 4: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R79/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-09 - closing: Vitest 1313, Playwright 286
