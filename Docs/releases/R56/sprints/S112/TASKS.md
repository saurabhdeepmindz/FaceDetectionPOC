# Tasks R56 / S112 - The Audit Log Viewer page (front end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S111; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 - baseline = S111 closing (backend 3425, Vitest 1042, Playwright 203 + 2 known + 1 skipped)

- [x] Task 2: Readers of the page and detail answers (exact shape or nothing) (P0)  [US-TEN07-002, 003]
  - Tests first: `auditLog.types.test.ts`
  - Files: `auditLog.types.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `readLogPage`, `readLogDetail`

- [x] Task 3: Service: page with filters and cursor, detail, CSV; a badly written filter is refused before any call; each status has its own result (P0)  [US-TEN07-002, 003, 004]
  - Tests first: `auditLog.service.test.ts`
  - Files: `auditLog.service.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `AuditLogService`

- [x] Task 4: Hook: apply and clear the filters, load more, open one check, export one at a time, ended session (P0)  [US-TEN07-002, 003, 004]
  - Tests first: `useAuditLog.test.tsx`
  - Files: `useAuditLog.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `useAuditLog`

- [x] Task 5: Page: filters, nine columns with IST time, Load more, empty card, window in words; values from the server as plain text (P0)  [US-TEN07-002]
  - Tests first: `AuditLogPage.test.tsx`
  - Files: `AuditLogPage.tsx`, `auditLog.constants.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - page

- [x] Task 6: Detail panel: steps, strictness used, liveness pass mark; check gone and failed read in words (P0)  [US-TEN07-003]
  - Tests first: same
  - Files: same
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - detail

- [x] Task 7: Export CSV button with its outcome in words; the Viewer reads and exports (P0)  [US-TEN07-004]
  - Tests first: same
  - Files: same
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - export

- [x] Task 8: Route and console page `/audit`; an ended session opens the Session ended page (P0)  [US-TEN07-002]
  - Tests first: `AuditLogRoute.test.tsx`
  - Files: `AuditLogRoute.tsx`, `app/(console)/audit/page.tsx`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - page `/audit`

- [x] Task 9: Browser tests: list, viewer, filters and load more, empty, detail, export, errors, ended session, platform refused; look-and-place test (P0)  [US-TEN07-002, 003, 004]
  - Tests first: `tests/e2e/audit-log.spec.ts` (8 new), `tests/ux/audit-log.ux.spec.ts` (1 new)
  - Files: same
  - Acceptance: tests pass in a real browser.
  - Completed: 2026-12-08 - 9 new cases

- [x] Task 10: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R56/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-08 - closing: Vitest 1077, Playwright 211 passed + 2 known failures + 1 skipped; gate saved to `test-results/regression/2026-12-08_release/`; Go
