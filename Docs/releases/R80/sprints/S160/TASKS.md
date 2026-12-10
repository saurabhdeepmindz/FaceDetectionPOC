# Tasks R80 / S160 - Wiring, proof and close

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. The tenant page button and the close of the same release.

- [x] Task 1: Baseline: run every test of S01 to S159 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S159.
  - Completed: 2026-12-09 - baseline = S159 closing

- [x] Task 2: Make invitation link, Copy link and Hide link on the tenant page (P0)  [US-PLT01-015]
  - Tests first: `TenantInvitationPanel.test.tsx` (`TC-PLT01-015-F30`), `useInvitationLink.test.tsx` (`H30`), `tenants.service.test.ts` (`J02`, `E02`, `S01`), `tenant-detail.spec.ts` (`TC-PLT01-015-J33`, `E33`)
  - Files: `TenantInvitationPanel.tsx`, `useInvitationLink.ts`, `tenants.service.ts`, `TenantDetailRoute.tsx`
  - Acceptance: the link is shown once, held in memory only, copied on request; only a web address is accepted.
  - Completed: 2026-12-09 - built

- [x] Task 3: Hand-over guide for a tenant without e-mail (P1)  [US-PLT01-015]
  - Tests first: none
  - Files: `Docs/runbook/TENANT-HANDOVER-WITHOUT-EMAIL.md`
  - Acceptance: an administrator can follow it end to end.
  - Completed: 2026-12-09 - written

- [x] Task 4: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R80/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-09 - closing: Vitest 1322, Playwright 288
