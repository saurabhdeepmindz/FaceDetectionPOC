# Tasks R66 / S132 - Last seen and the device in the check log

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S131 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S131.
  - Completed: 2026-12-09 - baseline = S131 closing (backend 3597, Vitest 1231, Playwright 264)

- [x] Task 2: Devices page: a Last seen column (IST, or a dash) (P0)  [US-API10-006]
  - Tests first: `DevicesRoute.test.tsx` (`TC-API10-006-J10`)
  - Files: `DevicesPage.tsx`, `devices.constants.ts`
  - Acceptance: a device never seen shows a dash.
  - Completed: 2026-12-09 - 1 column

- [x] Task 3: Audit Log Viewer: the device name beside the key, as text (P0)  [US-API10-007]
  - Tests first: `AuditLogPage.test.tsx` (`TC-API10-007-J01`), `auditLog.types.test.ts` (`TC-API10-007-F01`)
  - Files: `auditLog.types.ts`, `AuditLogPage.tsx`
  - Acceptance: a name with markup is shown as text; a row without a device is unchanged.
  - Completed: 2026-12-09 - device field

- [x] Task 4: Browser test of the check log with a device (P0)  [US-API10-007]
  - Tests first: `tests/e2e/audit-log.spec.ts` (`TC-API10-007-J30`)
  - Files: same
  - Acceptance: passes in a real browser.
  - Completed: 2026-12-09 - 1 case

- [x] Task 5: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R66/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-09 - closing: Vitest 1234, Playwright 265 passed + 2 known failures + 1 skipped; Go
