# Tasks R68 / S136 - The notice and the tenant picker, screens

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S135 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S135.
  - Completed: 2026-12-09 - baseline = S135 closing (backend 3614, Vitest 1261, Playwright 273)

- [x] Task 2: Parameters page: the notice of a decision with a Got it button (P0)  [US-PLT05-009]
  - Tests first: `ParametersRoute.test.tsx` (`TC-PLT05-009-J10`, `J11`), `parameters.service.test.ts` (`TC-PLT05-009-F10`)
  - Files: `ParametersPage.tsx`, `useParameters.ts`, `parameters.service.ts`
  - Acceptance: a note from the platform is shown as text; an expired request says it ran out after 14 days.
  - Completed: 2026-12-09 - notice block

- [x] Task 3: Platform Parameter History: choose the tenant by name (P0)  [US-PLT05-009]
  - Tests first: `HistoryRoute.test.tsx` (`TC-PLT05-009-J12`, `J13`)
  - Files: `HistoryPage.tsx`, `HistoryRoute.tsx`
  - Acceptance: when the tenants cannot be read the typed id is offered instead.
  - Completed: 2026-12-09 - select instead of a typed id

- [x] Task 4: Browser tests of both (P0)  [US-PLT05-009]
  - Tests first: `parameters.spec.ts` (`TC-PLT05-009-J32`, `J33`)
  - Files: same
  - Acceptance: pass in a real browser.
  - Completed: 2026-12-09 - 2 cases

- [x] Task 5: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R68/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-09 - closing: Vitest 1267, Playwright 275 passed + 2 known failures + 1 skipped; Go
