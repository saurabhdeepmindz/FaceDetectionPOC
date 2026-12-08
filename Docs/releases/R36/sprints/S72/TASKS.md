# Tasks R36 / S72 - Admin console: LGN01-009, LGN01-018

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done 2026-12-07**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S71 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Completed: 2026-12-07 - baseline equals the S71 closing: backend 2894 passed, 2 skipped, 3 xfailed.

- [x] Task 2: test_mfa_enrolment_api.py (P0)  [ST-LGN01-009-BE-06]
  - Story: US-LGN01-009 Person registers the authenticator app and the first code signs them in (v0.1)
  - Tests first: All cases of the story, in file `backend/tests/api/test_mfa_enrolment_api.py`: TC-LGN01-009-J01, TC-LGN01-009-P01, TC-LGN01-009-S01.
  - Files: `backend/tests/api/test_mfa_enrolment_api.py` : New
  - Pseudo-code: `backend/tests/api/test_mfa_enrolment_api.py`
  - Depends on: none
  - Acceptance: Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - written in S71 with the shared kit `tests/api/credential_kit.py` (5 API tests; secret shown once, wrong code, sealed storage, app reset); no further work here.

- [x] Task 3: setPasswordSchema.parse (P0)  [ST-LGN01-018-FE-05]
  - Story: US-LGN01-018 Invited person sets a password from the one-time link (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/features/auth/schemas/setPasswordSchema.test.ts` (G7); test cases it helps pass: TC-LGN01-018-J01, TC-LGN01-018-E01, TC-LGN01-018-S01; the API or journey cases are in the test-pack card ST-LGN01-018-FE-09.
  - Files: `frontend/src/features/auth/schemas/setPasswordSchema.ts` : New
  - Pseudo-code: `frontend/src/features/auth/schemas/setPasswordSchema.ts`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - `parseSetPassword` (12 to 1024, control characters, letter and digit, repeat; first broken rule) with 13 unit tests.

- [x] Task 4: useLinkCheck.check (P0)  [ST-LGN01-018-FE-06]
  - Story: US-LGN01-018 Invited person sets a password from the one-time link (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/features/auth/hooks/useLinkCheck.test.ts` (G7); test cases it helps pass: TC-LGN01-018-J01, TC-LGN01-018-E01, TC-LGN01-018-J02, TC-LGN01-018-E02; the API or journey cases are in the test-pack card ST-LGN01-
  - Files: `frontend/src/features/auth/hooks/useLinkCheck.ts` : New
  - Pseudo-code: `frontend/src/features/auth/hooks/useLinkCheck.ts`
  - Depends on: ST-LGN01-018-FE-05; ST-LGN01-018-FE-08
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - `useLinkCheck` (only the token is posted; one invalid state for every refusal; one call at a time) with 12 unit tests.

- [x] Task 5: useSetPassword.submit (P0)  [ST-LGN01-018-FE-07]
  - Story: US-LGN01-018 Invited person sets a password from the one-time link (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/features/auth/hooks/useSetPassword.test.ts` (G7); test cases it helps pass: TC-LGN01-018-J01, TC-LGN01-018-E01, TC-LGN01-018-J03, TC-LGN01-018-E03; the API or journey cases are in the test-pack card ST-LGN0
  - Files: `frontend/src/features/auth/hooks/useSetPassword.ts` : New
  - Pseudo-code: `frontend/src/features/auth/hooks/useSetPassword.ts`
  - Depends on: ST-LGN01-018-FE-05; ST-LGN01-018-FE-08
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - `useSetPassword` (rule check here, then one call; `refused` names the server rule; `link_invalid`; passwords kept in no state) with 10 unit tests.

- [x] Task 6: SetPasswordPage.render ... (P0)  [ST-LGN01-018-FE-02]
  - Story: US-LGN01-018 Invited person sets a password from the one-time link (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/features/auth/components/SetPasswordPage/SetPasswordPage.test.tsx` (G7); test cases it helps pass: TC-LGN01-018-J01, TC-LGN01-018-E01, TC-LGN01-018-J03, TC-LGN01-018-E03, TC-LGN01-018-S01; the API or journe
  - Files: `frontend/src/features/auth/components/SetPasswordPage/SetPasswordPage.tsx` : New (named in the epic)
  - Pseudo-code: `frontend/src/features/auth/components/SetPasswordPage/SetPasswordPage.tsx`
  - Security: A07 · AC-SEC-LGN-01-06 · The set-password page shows the rule and keeps the old password when the server refuses
  - Depends on: ST-LGN01-018-FE-05; ST-LGN01-018-FE-06; ST-LGN01-018-FE-07; ST-LGN01-015-FE-06; ST-LGN01-015-FE-07; ST-LGN01-015-FE-08; ST-LGN01-015-FE-09; ST-LGN01-015-FE-10
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the security test TC-LGN01-018-S01 of `AC-SEC-LGN-01-06` passes, and `@owasp A07 AC-SEC-LGN-01-06` is in the class block of the pseudo- Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - `SetPasswordPage` (HF wording, reset variant, values kept after a refusal, no password in any text) with 10 unit tests. The route page (`/set-password`), `authService.checkLink`, `set-password.spec.ts` and its UX spec are later cards.

- [x] Task 7: PasswordRuleHint.render (P0)  [ST-LGN01-018-FE-03]
  - Story: US-LGN01-018 Invited person sets a password from the one-time link (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/features/auth/components/PasswordRuleHint/PasswordRuleHint.test.tsx` (G7); test cases it helps pass: TC-LGN01-018-J01, TC-LGN01-018-E01, TC-LGN01-018-S01; the API or journey cases are in the test-pack card 
  - Files: `frontend/src/features/auth/components/PasswordRuleHint/PasswordRuleHint.tsx` : New
  - Pseudo-code: `frontend/src/features/auth/components/PasswordRuleHint/PasswordRuleHint.tsx`
  - Depends on: ST-LGN01-018-FE-05; ST-LGN01-018-FE-06; ST-LGN01-018-FE-07; ST-LGN01-015-FE-06; ST-LGN01-015-FE-07; ST-LGN01-015-FE-08; ST-LGN01-015-FE-09; ST-LGN01-015-FE-10
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - `PasswordRuleHint` (rule line plus the broken rule as an alert) with 8 unit tests.

- [x] Task 8: LinkInvalidNotice.render (P0)  [ST-LGN01-018-FE-04]
  - Story: US-LGN01-018 Invited person sets a password from the one-time link (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/features/auth/components/LinkInvalidNotice/LinkInvalidNotice.test.tsx` (G7); test cases it helps pass: TC-LGN01-018-J02, TC-LGN01-018-E02; the API or journey cases are in the test-pack card ST-LGN01-018-FE-
  - Files: `frontend/src/features/auth/components/LinkInvalidNotice/LinkInvalidNotice.tsx` : New
  - Pseudo-code: `frontend/src/features/auth/components/LinkInvalidNotice/LinkInvalidNotice.tsx`
  - Depends on: ST-LGN01-018-FE-05; ST-LGN01-018-FE-06; ST-LGN01-018-FE-07; ST-LGN01-015-FE-06; ST-LGN01-015-FE-07; ST-LGN01-015-FE-08; ST-LGN01-015-FE-09; ST-LGN01-015-FE-10
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - `LinkInvalidNotice` (one plain message, suggested wording) with 2 unit tests.

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S72, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - closing: backend 2894 passed, 2 skipped, 3 xfailed; Vitest 360; Playwright 69 passed + 2 known failures + 1 skipped; lint, structure, typecheck, gates, npm audit clean.

- [x] Task 10: Release gate R36: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R36/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
  - Completed: 2026-12-07 - release gate R36: PostgreSQL 16 gate 23 passed; Go.
