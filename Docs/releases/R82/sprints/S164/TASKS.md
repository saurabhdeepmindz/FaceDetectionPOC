# Tasks R82 / S164 - Console page and close

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. The page and the close of the release.

- [x] Task 1: Baseline: run every test of S01 to S163 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S163.
  - Completed: 2026-12-10 - baseline = S163 closing

- [x] Task 2: Models and Parameters page and menu item for the platform roles (P0)  [US-PLT05-001]
  - Tests first: `models.types.test.ts` (`U30`), `models.service.test.ts` (`J30`), `useModelsView.test.tsx` (`H30`), `PlatformModelsPage.test.tsx` (`F30`), `platform-models.spec.ts` (`TC-PLT05-001-J33`, `E33`)
  - Files: `features/platform-models/*`, `platform/models/page.tsx`, `consoleNav.ts`
  - Acceptance: mode, models and parameters drawn as text; refusals shown.
  - Completed: 2026-12-10 - built

- [x] Task 3: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R82/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-10 - closing: Vitest 1332, Playwright 290
