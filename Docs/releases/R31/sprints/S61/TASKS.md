# Tasks R31 / S61 - Admin console: LGN01-015

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done 2026-12-07**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S60 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: hf-ui.css (P0)  [ST-LGN01-015-FE-05]
  - Story: US-LGN01-015 Administrator enters username and password on the sign-in page (v0.1)
  - Tests first: Write first: a Vitest case `frontend/src/styles/hf-styles.test.ts` that compares the copied file with the HF source byte for byte (and finds no demo account or demo code in the styles folder); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the c
  - Files: `frontend/src/styles/hf-ui.css` : New (copy of the HF file)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none
  - Acceptance: The file is identical to the HF source and the UX test of the states passes; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: useSignIn.submit (P0)  [ST-LGN01-015-FE-18]
  - Story: US-LGN01-015 Administrator enters username and password on the sign-in page (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/features/auth/hooks/useSignIn.test.ts` (G7); test cases it helps pass: TC-LGN01-015-J01, TC-LGN01-015-E01, TC-LGN01-015-J02, TC-LGN01-015-E02, TC-LGN01-015-S02; the API or journey cases are in the test-pack
  - Files: `frontend/src/features/auth/hooks/useSignIn.ts` : New
  - Pseudo-code: `frontend/src/features/auth/hooks/useSignIn.ts`
  - Depends on: ST-LGN01-015-FE-17; ST-LGN01-015-FE-19
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: auth.types.ts (P0)  [ST-LGN01-015-FE-20]
  - Story: US-LGN01-015 Administrator enters username and password on the sign-in page (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/features/auth/types/auth.types.test.ts` (G7); test cases it helps pass: TC-LGN01-015-J01, TC-LGN01-015-E01, TC-LGN01-015-J02, TC-LGN01-015-E02; the API or journey cases are in the test-pack card ST-LGN01-01
  - Files: `frontend/src/features/auth/types/auth.types.ts` : New
  - Pseudo-code: `frontend/src/features/auth/types/auth.types.ts`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: AUTH_TEXT.HF (P0)  [ST-LGN01-015-FE-21]
  - Story: US-LGN01-015 Administrator enters username and password on the sign-in page (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/features/auth/constants/auth.constants.test.ts` (G7); test cases it helps pass: TC-LGN01-015-J02, TC-LGN01-015-E02, TC-LGN01-015-J03, TC-LGN01-015-E03, TC-LGN01-015-S01; the API or journey cases are in the 
  - Files: `frontend/src/features/auth/constants/auth.constants.ts` : New
  - Pseudo-code: `frontend/src/features/auth/constants/auth.constants.ts`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: proxy.proxy ... (P0)  [ST-LGN01-015-FE-13]
  - Story: US-LGN01-015 Administrator enters username and password on the sign-in page (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/proxy.test.ts` (G7); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23.
  - Files: `frontend/src/proxy.ts` : New (planned in structure)
  - Pseudo-code: `frontend/src/proxy.ts`
  - Security: A01 · AC-SEC-LGN-01-04 · The browser sends a person with step 1 only to sign-in; the menu of a role shows only after the right code (the server refuses anyway)
  - Depends on: ST-LGN01-015-FE-03; ST-LGN01-015-FE-21
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the security test of `AC-SEC-LGN-01-04` (test_ac_sec_lgn_01_04) passes, and `@owasp A01 AC-SEC-LGN-01-04` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves ps Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: LoginRoute.render ... (P0)  [ST-LGN01-015-FE-14]
  - Story: US-LGN01-015 Administrator enters username and password on the sign-in page (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/features/auth/components/LoginRoute/LoginRoute.test.tsx` (G7); test cases it helps pass: TC-LGN01-015-J01, TC-LGN01-015-E01, TC-LGN01-015-J02, TC-LGN01-015-E02; the API or journey cases are in the test-pack
  - Files: `frontend/src/features/auth/components/LoginRoute/LoginRoute.tsx` : New
  - Pseudo-code: `frontend/src/features/auth/components/LoginRoute/LoginRoute.tsx`
  - Depends on: ST-LGN01-015-FE-03; ST-LGN01-015-FE-17; ST-LGN01-015-FE-18; ST-LGN01-015-FE-20; ST-LGN01-015-FE-21
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: AttemptsLeftNotice.render (P0)  [ST-LGN01-015-FE-16]
  - Story: US-LGN01-015 Administrator enters username and password on the sign-in page (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/features/auth/components/AttemptsLeftNotice/AttemptsLeftNotice.test.tsx` (G7); test cases it helps pass: TC-LGN01-015-J02, TC-LGN01-015-E02, TC-LGN01-015-S01; the API or journey cases are in the test-pack c
  - Files: `frontend/src/features/auth/components/AttemptsLeftNotice/AttemptsLeftNotice.tsx` : New
  - Pseudo-code: `frontend/src/features/auth/components/AttemptsLeftNotice/AttemptsLeftNotice.tsx`
  - Depends on: ST-LGN01-015-FE-03; ST-LGN01-015-FE-17; ST-LGN01-015-FE-18; ST-LGN01-015-FE-20; ST-LGN01-015-FE-21
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 9: SignInPage.render ... (P0)  [ST-LGN01-015-FE-15]
  - Story: US-LGN01-015 Administrator enters username and password on the sign-in page (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/features/auth/components/SignInPage/SignInPage.test.tsx` (G7); test cases it helps pass: TC-LGN01-015-J01, TC-LGN01-015-E01, TC-LGN01-015-J02, TC-LGN01-015-E02, TC-LGN01-015-S01; the API or journey cases ar
  - Files: `frontend/src/features/auth/components/SignInPage/SignInPage.tsx` : New (named in the epic)
  - Pseudo-code: `frontend/src/features/auth/components/SignInPage/SignInPage.tsx`
  - Security: A07 · AC-SEC-LGN-01-02 · The page shows one message for a wrong pair and the same layout for an unknown name
  - Depends on: ST-LGN01-015-FE-17; ST-LGN01-015-FE-18; ST-LGN01-015-FE-19; ST-LGN01-015-FE-14; ST-LGN01-015-FE-16; ST-LGN01-015-FE-03; ST-LGN01-015-FE-20; ST-LGN01-015-FE-21
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the security test TC-LGN01-015-S01 of `AC-SEC-LGN-01-02` passes, and `@owasp A07 AC-SEC-LGN-01-02` is in the class block of the pseudo- Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 10: Regression and close of the sprint: re-run every test of S01 to S61, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.

## Close of S61 (2026-12-07)
Done: all 10 tasks. Vitest 184 passed (was 149), backend 2657 passed / 2 skipped / 3 xfailed (unchanged), Playwright 13 passed and the 3 known failures of `standard-error.spec.ts` (need a running console), lint, structure (0 violations), typecheck, `npm audit` (0) clean; gates in `test-results/security/`.
Notes:
- Task 2 (hf-ui.css) was already built in S60; its test stayed green.
- Task 6 (proxy): the session cookies are limited to `/admin/v1...` paths (S57 design), so a page address never carries them and the proxy cannot judge a session. It marks every console page `no-store` / `X-Frame-Options: DENY`; the server refuses every call without a session. `keep_return_page` (US-LGN01-021) is a later card.
- The login routes answer a flat body (`{mfa_required}`, `{code, message, attempts_left}`), not the `{data}` envelope of `api-client.ts`; `useSignIn` therefore has its own small transport (`postAuth`). Reconcile the old `AuthService` paths in S62.
- `LoginRoute` takes the code step as `renderCode`; S62 passes `CodeStep`.
- Open for the owner: page path. The address map says `/sign-in` (Suggested) but the LLD page file is `app/(public)/login/page.tsx`; S62 builds the page at `/sign-in`.
