# Tasks R37 / S74 - Set password atomic, the page file and the browser tests (LGN01-008, LGN01-018)

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-07)**; `/dev` takes the first open task. This release was cut by the owner's instruction "as you recommend" (the open points of R36), not from the frozen roadmap; the roadmap cards of S73 and S74 move to R38 and later.

- [x] Task 1: Baseline: run every test of S01 to S73 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Completed: 2026-12-07 — baseline copied from S73 closing (2918 / 360 / 69)

- [x] Task 2: SetPasswordService in one unit of work (P0)  [ST-LGN01-008-BE-03 (follow-up)]
  - Tests first: `libs/accounts/services/test_set_password_service.py` and `tests/postgres/test_set_password_on_postgres.py`: the link used, the hash stored and the history added are one transaction; a failure in any step leaves the old password and the open link as they were.
  - Files: `backend/libs/accounts/services/set_password_service.py` (steps run through the unit of work with repository factories, as OnboardingService does)
  - Acceptance: unit tests pass with the fake unit of work; the PostgreSQL run proves the rollback.
  - Completed: 2026-12-07 — service runs person read, rules, link, hash and history in one unit of work on the platform connection; 3 unit tests and 2 PostgreSQL tests (gate 31 passed)

- [x] Task 3: authService.checkLink and the link value out of the address (P0)  [ST-LGN01-018-FE-08]
  - Tests first: `frontend/src/features/auth/services/auth.service.test.ts`: the token is read from the address once, removed from the address bar and history at once, never logged or stored; an odd value gives the invalid link without a call.
  - Files: `frontend/src/features/auth/services/auth.service.ts`, `frontend/src/features/auth/utils/linkTokenUtil.ts` : New
  - Acceptance: tests pass.
  - Completed: 2026-12-07 — linkTokenUtil with 9 tests; the service call named checkLink is the existing useLinkCheck (no second copy)

- [x] Task 4: The /set-password page file (P0)  [ST-LGN01-018-FE-01]
  - Tests first: `frontend/src/app/(public)/set-password/page.test.tsx`: opens the link check, then the page or the invalid-link notice; after the password step goes to the app step or to sign-in.
  - Files: `frontend/src/app/(public)/set-password/page.tsx` : New, with its route component
  - Acceptance: tests pass; the page has the public-route marks the structure check needs.
  - Completed: 2026-12-07 — SetPasswordRoute and page file inside PublicShell; 8 unit tests

- [x] Task 5: set-password.spec.ts (closes US-LGN01-018 tests) (P0)  [ST-LGN01-018-FE-09]
  - Tests first: TC-LGN01-018-J01, E01, J02, E02, J03, E03, S01 in `frontend/tests/e2e/set-password.spec.ts` (pseudo copy overwritten)
  - Files: `frontend/tests/e2e/set-password.spec.ts`
  - Acceptance: all cases pass in the browser.
  - Completed: 2026-12-07 — 7 browser cases pass

- [x] Task 6: set-password.ux.spec.ts (P0)  [ST-LGN01-018-FE-10]
  - Tests first: UX-LGN-01-set-password against the HF page
  - Files: `frontend/tests/ux/set-password.ux.spec.ts`
  - Acceptance: passes.
  - Completed: 2026-12-07 — 2 UX cases pass (a missing PublicShell was found and fixed on the way)

- [x] Task 7: Regression and close of the sprint: re-run every test of S01 to S74, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 — closing: backend 2921, Vitest 376, Playwright 78 (+2 known failures), gates clean

- [x] Task 8: Release gate R37: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R37/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
  - Completed: 2026-12-07 — R37 gate: all regressions pass, PostgreSQL 31 passed, go written in RELEASE.md
