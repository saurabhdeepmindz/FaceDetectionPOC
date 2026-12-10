# Tasks R57 / S114 - The Match Strictness and Policy page (front end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S113; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 - baseline = S113 closing (backend 3449, Vitest 1077, Playwright 211 + 2 known + 1 skipped)

- [x] Task 2: Reader of the policy answer (exact shape or nothing) (P0)  [US-TEN06-001]
  - Tests first: `policy.types.test.ts`
  - Files: `policy.types.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `readPolicy`

- [x] Task 3: Service: read, save the four numbers; a value that is not a number is refused before any call; each status has its own result (P0)  [US-TEN06-001, 002]
  - Tests first: `policy.service.test.ts`
  - Files: `policy.service.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `PolicyService`

- [x] Task 4: Hook: typed values, the range message of each field, Cancel, one save at a time, ranges read again after a refusal (P0)  [US-TEN06-005, 007, 008, 010]
  - Tests first: `usePolicy.test.tsx`
  - Files: `usePolicy.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - `usePolicy`

- [x] Task 5: Page: four fields with their allowed range, sliders for strictness and pass mark, the standard-values or last-change line (P0)  [US-TEN06-005, 006, 009]
  - Tests first: `MatchPolicyPage.test.tsx`
  - Files: `MatchPolicyPage.tsx`, `policy.constants.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - page

- [x] Task 6: Value outside the allowed range said in words under the field; Save changes off while a value is bad or nothing changed (P0)  [US-TEN06-008]
  - Tests first: same
  - Files: same
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - field messages

- [x] Task 7: Saved note naming the changed values; a refused save in words; Saving state (P0)  [US-TEN06-007]
  - Tests first: same
  - Files: same
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - notes

- [x] Task 8: Route and console page `/policy`; an ended session opens the Session ended page (P0)  [US-TEN06-005]
  - Tests first: `MatchPolicyRoute.test.tsx`
  - Files: `MatchPolicyRoute.tsx`, `app/(console)/policy/page.tsx`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 - page `/policy`

- [x] Task 9: Browser tests: values and ranges, save and record, outside the range and Cancel, a refused save, failed read and retry, ended session, 403; look-and-place test (P0)  [US-TEN06-005, 007, 008, 011]
  - Tests first: `tests/e2e/policy.spec.ts` (7 new), `tests/ux/policy.ux.spec.ts` (1 new)
  - Files: same
  - Acceptance: tests pass in a real browser.
  - Completed: 2026-12-08 - 8 new cases

- [x] Task 10: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R57/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-08 - closing: Vitest 1102, Playwright 220 passed + 2 known failures + 1 skipped; gate saved to `test-results/regression/2026-12-08_release/`; Go
