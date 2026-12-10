# Tasks R60 / S120 - Accuracy and Speed Dashboard page (front end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S119; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 - baseline = S119 closing (backend 3535, Vitest 1148, Playwright 238 + 2 known + 1 skipped)

- [x] Task 2: Readers of the three answers (parameters, evaluations, steps): complete and typed, or refused (P0)  [US-TEN10-001, 003]
  - Tests first: `AccuracyRoute.test.tsx`
  - Files: `accuracy.types.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `readParameters`, `readEvaluations`, `readSteps`

- [x] Task 3: Service: three reads and the CSV of a panel; each status has its own result; an unknown panel is refused before any call (P0)  [US-TEN10-009, 012]
  - Tests first: same
  - Files: `accuracy.service.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `AccuracyService`

- [x] Task 4: Hook: the three reads together, one export at a time, a note for the panel that was exported (P0)  [US-TEN10-009, 012, 014]
  - Tests first: same
  - Files: `useAccuracy.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `useAccuracy`

- [x] Task 5: Page: parameter table with each status as a word and a shape, source line, empty state and the older-than-90-days banner (P0)  [US-TEN10-009, 013]
  - Tests first: same
  - Files: `AccuracyPage.tsx`, `accuracy.constants.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - table and states

- [x] Task 6: Chart of the two curves with the chosen threshold in words, and the speed-by-step bars; graph and table for each panel (P0)  [US-TEN10-010, 011]
  - Tests first: same
  - Files: `AccuracyChart.tsx`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - SVG chart, solid and dotted lines

- [x] Task 7: Route, page under `/accuracy` and the Viewer read-only line; ended session opens Session ended with this page to return to (P0)  [US-TEN10-009, 014]
  - Tests first: same
  - Files: `AccuracyRoute.tsx`, `accuracy/page.tsx`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - route and page

- [x] Task 8: Browser tests: eight parameters and statuses, viewer and export, graph and table, no run yet, old run, failed read and retry, ended session, refusal; look-and-place test (P0)  [US-TEN10-009 to 014]
  - Tests first: `tests/e2e/accuracy.spec.ts` (7 new), `tests/ux/accuracy.ux.spec.ts` (1 new)
  - Files: same
  - Acceptance: tests pass in a real browser.
  - Completed: 2026-12-08 - 8 new cases

- [x] Task 9: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R60/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-08 - closing: Vitest 1155, Playwright 246 passed + 2 known failures + 1 skipped; gate saved to `test-results/regression/2026-12-08_release/`; Go
