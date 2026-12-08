# Tasks R31 / S62 - Admin console: LGN01-015, LGN01-016

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done 2026-12-07**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S61 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: page.default (P0)  [ST-LGN01-015-FE-01]
  - Story: US-LGN01-015 Administrator enters username and password on the sign-in page (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/app/(public)/login/page.test.tsx` (G7); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23.
  - Files: `frontend/src/app/(public)/login/page.tsx` : New (named in structure 2.2)
  - Pseudo-code: `frontend/src/app/(public)/login/page.tsx`
  - Depends on: ST-LGN01-015-FE-14; ST-LGN01-015-FE-15; ST-LGN01-015-FE-16
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: exports.LoginRoute ... (P0)  [ST-LGN01-015-FE-22]
  - Story: US-LGN01-015 Administrator enters username and password on the sign-in page (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/features/auth/index.test.ts` (G7); test cases it helps pass: TC-LGN01-015-J01, TC-LGN01-015-E01; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23.
  - Files: `frontend/src/features/auth/index.ts` : Extend (skeleton, `export {}`)
  - Pseudo-code: `frontend/src/features/auth/index.ts`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: sign-in.spec.ts (P0)  [ST-LGN01-015-FE-23]
  - Story: US-LGN01-015 Administrator enters username and password on the sign-in page (v0.1)
  - Tests first: All cases of the story, in file `frontend/tests/e2e/sign-in.spec.ts`: TC-LGN01-015-J01, TC-LGN01-015-E01, TC-LGN01-015-J02, TC-LGN01-015-E02, TC-LGN01-015-J03, TC-LGN01-015-E03, TC-LGN01-015-S01, TC-LGN01-015-S02.
  - Files: `frontend/tests/e2e/sign-in.spec.ts` : New
  - Pseudo-code: `frontend/tests/e2e/sign-in.spec.ts`
  - Depends on: none
  - Acceptance: Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: sign-in.ux.spec.ts (P0)  [ST-LGN01-015-FE-24]
  - Story: US-LGN01-015 Administrator enters username and password on the sign-in page (v0.1)
  - Tests first: UX-LGN-01-main, UX-LGN-01-sign-in-error (the UX spec; write it before the screen cards are closed).
  - Files: `frontend/tests/ux/sign-in.ux.spec.ts` : New
  - Pseudo-code: `frontend/tests/ux/sign-in.ux.spec.ts`
  - Depends on: none
  - Acceptance: The UX test of each state passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: codeSchema.parse (P0)  [ST-LGN01-016-FE-03]
  - Story: US-LGN01-016 Administrator enters the six-digit code and signs in (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/features/auth/schemas/codeSchema.test.ts` (G7); test cases it helps pass: TC-LGN01-016-J01, TC-LGN01-016-E01; the API or journey cases are in the test-pack card ST-LGN01-016-FE-06.
  - Files: `frontend/src/features/auth/schemas/codeSchema.ts` : New
  - Pseudo-code: `frontend/src/features/auth/schemas/codeSchema.ts`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: useCodeSignIn.submit (P0)  [ST-LGN01-016-FE-04]
  - Story: US-LGN01-016 Administrator enters the six-digit code and signs in (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/features/auth/hooks/useCodeSignIn.test.ts` (G7); test cases it helps pass: TC-LGN01-016-J01, TC-LGN01-016-E01, TC-LGN01-016-J03, TC-LGN01-016-E03; the API or journey cases are in the test-pack card ST-LGN01
  - Files: `frontend/src/features/auth/hooks/useCodeSignIn.ts` : New
  - Pseudo-code: `frontend/src/features/auth/hooks/useCodeSignIn.ts`
  - Depends on: ST-LGN01-016-FE-03; ST-LGN01-016-FE-05
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: CodeStep.render ... (P0)  [ST-LGN01-016-FE-01]
  - Story: US-LGN01-016 Administrator enters the six-digit code and signs in (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/features/auth/components/CodeStep/CodeStep.test.tsx` (G7); test cases it helps pass: TC-LGN01-016-J01, TC-LGN01-016-E01, TC-LGN01-016-J02, TC-LGN01-016-E02, TC-LGN01-016-J03, TC-LGN01-016-E03, TC-LGN01-016-
  - Files: `frontend/src/features/auth/components/CodeStep/CodeStep.tsx` : New (named in the epic)
  - Pseudo-code: `frontend/src/features/auth/components/CodeStep/CodeStep.tsx`
  - Depends on: ST-LGN01-015-FE-14; ST-LGN01-016-FE-03; ST-LGN01-016-FE-04; ST-LGN01-015-FE-12; ST-LGN01-015-FE-16; ST-LGN01-015-FE-13; ST-LGN01-015-FE-06; ST-LGN01-015-FE-07; ST-LGN01-015-FE-08; ST-LGN01-015-FE-09; ST-LGN01-015-FE-10
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S62, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.

- [x] Task 10: Release gate R31: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R31/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.

## Close of S62 (2026-12-07)
Done: all 10 tasks. Vitest 214 passed (was 184); Playwright 24 passed, 2 known failures of `standard-error.spec.ts` (need a screen that shows API error messages; owner sprint is later); backend 2657 passed / 2 skipped / 3 xfailed; lint, structure, typecheck, `npm audit` (0) clean.
Notes:
- Login address is `/login` (matches the LLD page file); the earlier suggested `/sign-in` is dropped. Owner to confirm.
- `hf-login.css` holds the page rules that the HF page keeps in its inline style (demo rules left out); a test compares them with the HF page.
- A root `src/app/layout.tsx` was added (loads the three style files); Next needs one.
- `features/auth/index.test.ts` lives in `utils/authDoor.test.ts` (structure rule F14).
- `playwright.config.ts` now starts the console itself on port 3417 (3000 and 3100 are used by other services here) and also runs `tests/ux`.
- Still open: the older `AuthService` paths (`/admin/v1/auth/sign-in`, `/second-factor`) differ from the login routes now used by the page; reconcile in a later sprint.
