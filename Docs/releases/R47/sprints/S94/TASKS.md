# Tasks R47 / S94 - API keys page (front end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S93; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 — baseline = S93 closing (backend 3129, Vitest 688, Playwright 138 + 2 known + 1 skipped)

- [x] Task 2: API keys: the readers of a key row and of a new key (a damaged answer is a failure) (P0)  [US-TEN05-001]
  - Tests first: `keys.types.test.ts`
  - Files: `features/api-keys/types/keys.types.ts`
  - Acceptance: tests pass; a new key must start with its own id.
  - Completed: 2026-12-08 — `readKeys`, `readCreated`

- [x] Task 3: API keys: the service (list, make, revoke; every status maps to one outcome; a bad id is never sent) (P0)  [US-TEN05-001, US-TEN05-002, US-TEN05-003]
  - Tests first: `keys.service.test.ts`
  - Files: `keys.service.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 — `KeysService`

- [x] Task 4: API keys: the hook (the whole key lives in memory until closed; one call at a time) (P0)  [US-TEN05-002]
  - Tests first: `useKeys.test.tsx`
  - Files: `useKeys.ts`
  - Acceptance: tests pass; the list is reloaded quietly after a make or a revoke.
  - Completed: 2026-12-08 — `useKeys`

- [x] Task 5: API keys: the page (list, make form, once-only key panel with Copy, revoke confirmation) and the route (P0)  [US-TEN05-001, US-TEN05-002, US-TEN05-003]
  - Tests first: `KeysPage.test.tsx`, `KeysRoute.test.tsx`
  - Files: `KeysPage.tsx`, `KeysRoute.tsx`, `keys.constants.ts`
  - Acceptance: tests pass; labels are text only; Keep it asks nothing of the server.
  - Completed: 2026-12-08 — page and route

- [x] Task 6: API keys: the page file `app/(console)/api-keys/page.tsx` (the menu item already existed) (P0)  [US-TEN05-001]
  - Tests first: `page.test.tsx`
  - Files: `app/(console)/api-keys/page.tsx`
  - Acceptance: tests pass; an ended session returns to this page.
  - Completed: 2026-12-08 — page file

- [x] Task 7: Browser tests: list, make and see the key once, revoke, a refused make, an ended session; one look-and-place test (P0)  [US-TEN05-001, US-TEN05-002, US-TEN05-003]
  - Tests first: `tests/e2e/api-keys.spec.ts` (5), `tests/ux/api-keys.ux.spec.ts` (1)
  - Files: same
  - Acceptance: tests pass in a real browser; the key is not on the page after Close or a reload.
  - Completed: 2026-12-08 — 6 cases

- [x] Task 8: Regression and close of the sprint: re-run every test of S01 to S94; write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 — closing: Vitest 756, Playwright 144 passed + 2 known failures + 1 skipped

- [x] Task 9: Release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R47/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-08 — gate saved to `test-results/regression/2026-12-08_release/`; Go
