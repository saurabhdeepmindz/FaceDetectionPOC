# Tasks R40 / S80 - Forgot-password page and the release gate (front end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. The page behind the Forgot password and I cannot use my app links (the link opened a missing page before this sprint), joined to the reset request route of S79.

- [x] Task 1: Baseline: run every test of S01 to S79 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Completed: 2026-12-08 — baseline copied from S79 closing (3034 / 437 / 95 / PostgreSQL 37)

- [x] Task 2: Form check and the wording of the page (P0)  [US-LGN01-020]
  - Tests first: `src/features/auth/schemas/resetRequestSchema.test.ts`; the wording is added to `auth.constants.ts` (suggested wording marked `[S]` in the release note)
  - Files: `frontend/src/features/auth/schemas/resetRequestSchema.ts`, `frontend/src/features/auth/constants/auth.constants.ts`
  - Acceptance: tests pass; a username of 1 to 254 characters with no control character and one of three kinds, nothing else.
  - Completed: 2026-12-08 — zod schema (strict) and the texts of the choice and of the confirmation; 4 tests (13 cases)

- [x] Task 3: Hook that asks for the reset (P0)  [US-LGN01-020]
  - Tests first: `src/features/auth/hooks/useResetRequest.test.ts`
  - Files: `frontend/src/features/auth/hooks/useResetRequest.ts`
  - Acceptance: tests pass; no call for a bad form; the same confirmation for every username; 429 and a lost connection have their own messages; a second click while a call runs does nothing.
  - Completed: 2026-12-08 — `useResetRequest` (202 asked, 429 throttled, 400 invalid, other unreachable); 4 tests (7 cases)

- [x] Task 4: The page (P0)  [US-LGN01-020]
  - Tests first: `ForgotPasswordPage.test.tsx`: HF wording, who approves it, no address field, the choice, the confirmation says nothing of the account, Back to sign in
  - Files: `frontend/src/features/auth/components/ForgotPasswordPage/`
  - Acceptance: tests pass; the page shows no demo account.
  - Completed: 2026-12-08 — `ForgotPasswordPage` (username, what to reset, who approves it, button, back); 6 tests

- [x] Task 5: Route, page file and the I cannot use my app link (P0)  [US-LGN01-020]
  - Tests first: `ForgotPasswordRoute.test.tsx`, `src/app/(public)/forgot-password/page.test.tsx`
  - Files: `frontend/src/features/auth/components/ForgotPasswordRoute/`, `frontend/src/app/(public)/forgot-password/page.tsx`, `frontend/src/app/(public)/login/page.tsx`
  - Acceptance: tests pass; `/forgot-password` opens; `?kind=second_factor` (from I cannot use my app on the code step) starts at the app choice; another value is ignored.
  - Completed: 2026-12-08 — route, public page inside the public shell, the code step link now opens the app choice; 2 + 3 tests

- [x] Task 6: Browser tests (P0)  [US-LGN01-020]
  - Tests first: `tests/e2e/forgot-password.spec.ts` (7 cases: wording, empty username, request body, same text for known and unknown, the limit, the app choice from the address, Back)
  - Files: same
  - Acceptance: pass in the browser; screenshots saved.
  - Completed: 2026-12-08 — 7 cases pass, screenshots in `tests/screenshots/`

- [x] Task 7: Look and layout tests (P1)  [US-LGN01-020]
  - Tests first: `tests/ux/forgot-password.ux.spec.ts` (2 cases: the card with one field and one full-width primary button; the confirmation as a coloured box)
  - Files: same
  - Acceptance: pass; screenshots saved.
  - Completed: 2026-12-08 — 2 cases pass

- [x] Task 8: Front-end gates (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: lint, structure, typecheck, npm audit clean.
  - Completed: 2026-12-08 — all clean (npm audit 0)

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S80, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 — closing: backend 3034 passed / 0 skipped / 3 xfailed; Vitest 464; Playwright 104 passed (+2 known failures, 1 skipped); PostgreSQL 37

- [x] Task 10: Release gate R40: regression of all releases, `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R40/test-results/regression/<date>_release/`, go / no-go into `RELEASE.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: no open S1 or S2 defect; PostgreSQL 16 run passes; go / no-go written.
  - Completed: 2026-12-08 — release gate R40 run; Go (see RELEASE.md)
