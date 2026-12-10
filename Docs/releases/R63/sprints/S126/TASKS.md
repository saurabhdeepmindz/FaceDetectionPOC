# Tasks R63 / S126 - Parameters, Approvals and History screens; strictness request

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S125 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S125.
  - Completed: 2026-12-09 - baseline = S125 closing (backend 3575, Vitest 1156, Playwright 246)

- [x] Task 2: Types, service and constants of the parameters feature (P0)  [US-PLT05-003, 004, 006, 008]
  - Tests first: `parameters.types.test.ts`, `parameters.service.test.ts`, `parameters.constants.test.ts`
  - Files: `features/parameters/{types,services,constants}`
  - Acceptance: a typed value can never add a query parameter; a bad id is refused before a call.
  - Completed: 2026-12-09 - readers, one method per route

- [x] Task 3: Parameters screen: value in force, range, waiting request with Withdraw, ask form with value and reason (P0)  [US-PLT05-003, 004, 005]
  - Tests first: `useParameters.test.tsx`, `ParametersRoute.test.tsx`
  - Files: `ParametersPage`, `ParametersRoute`, `useParameters`
  - Acceptance: the Viewer reads only; reasons shown as text.
  - Completed: 2026-12-09 - page + hook + route

- [x] Task 4: Parameter Approvals screen: queue by state, approve with note, reject with reason; Support reads (P0)  [US-PLT05-006, 007]
  - Tests first: `useApprovals.test.tsx`, `ApprovalsRoute.test.tsx`
  - Files: `ApprovalsPage`, `ApprovalsRoute`, `useApprovals`
  - Acceptance: reject disabled until 3 characters; refusals shown on the row.
  - Completed: 2026-12-09 - page + hook + route

- [x] Task 5: Parameter History screen: filter, rows with who asked and who decided, more rows, CSV export; tenant and platform versions (P0)  [US-PLT05-008, 009]
  - Tests first: `useParameterHistory.test.tsx`, `HistoryRoute.test.tsx`
  - Files: `HistoryPage`, `HistoryRoute`, `useParameterHistory`
  - Acceptance: a tenant person never sends a tenant; a badly typed filter is refused in the browser.
  - Completed: 2026-12-09 - page + hook + route

- [x] Task 6: Menu items and pages: Parameters, Parameter History, Parameter Approvals, platform Parameter History (P0)  [US-PLT05-003, 006, 008]
  - Tests first: `consoleNav.test.ts`
  - Files: `consoleNav.ts`, four `page.tsx`
  - Acceptance: each role sees only the pages the server lists for it.
  - Completed: 2026-12-09 - 4 pages, 4 menu items

- [x] Task 7: Match Strictness page becomes a request: reason box, Ask for approval, waiting change shown under its value (P0)  [US-PLT05-020]
  - Tests first: `usePolicy.test.tsx`, `policy.service.test.ts`, `MatchPolicyPage.test.tsx`, `MatchPolicyRoute.test.tsx`
  - Files: `features/policy`
  - Acceptance: nothing is saved until approved; the two thresholds are sent in hundredths.
  - Completed: 2026-12-09 - `request(changes, reason)`

- [x] Task 8: Browser tests: ask, withdraw, viewer, ended session, approve, reject, support read, history export, strictness request, waiting note; look tests (P0)  [US-PLT05-003 to 009, 020]
  - Tests first: `tests/e2e/parameters.spec.ts`, `tests/e2e/policy.spec.ts`, `tests/ux/parameters.ux.spec.ts`, `tests/ux/policy.ux.spec.ts`
  - Files: same
  - Acceptance: tests pass in a real browser.
  - Completed: 2026-12-09 - 10 new cases, 5 changed

- [x] Task 9: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R63/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-09 - closing: Vitest 1209, Playwright 257 passed + 2 known failures + 1 skipped; Go
