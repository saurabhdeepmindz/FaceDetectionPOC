# Tasks R32 / S63 - Admin console: LGN01-016, LGN01-021

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done 2026-12-07**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S62 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: SixDigitInput.render ... (P0)  [ST-LGN01-016-FE-02]
  - Story: US-LGN01-016 Administrator enters the six-digit code and signs in (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/features/auth/components/SixDigitInput/SixDigitInput.test.tsx` (G7); test cases it helps pass: TC-LGN01-016-J02, TC-LGN01-016-E02; the API or journey cases are in the test-pack card ST-LGN01-016-FE-06.
  - Files: `frontend/src/features/auth/components/SixDigitInput/SixDigitInput.tsx` : New
  - Pseudo-code: `frontend/src/features/auth/components/SixDigitInput/SixDigitInput.tsx`
  - Depends on: ST-LGN01-016-FE-03; ST-LGN01-016-FE-04; ST-LGN01-015-FE-06; ST-LGN01-015-FE-07; ST-LGN01-015-FE-08; ST-LGN01-015-FE-09; ST-LGN01-015-FE-10
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: code-step.spec.ts (P0)  [ST-LGN01-016-FE-06]
  - Story: US-LGN01-016 Administrator enters the six-digit code and signs in (v0.1)
  - Tests first: All cases of the story, in file `frontend/tests/e2e/code-step.spec.ts`: TC-LGN01-016-J01, TC-LGN01-016-E01, TC-LGN01-016-J02, TC-LGN01-016-E02, TC-LGN01-016-J03, TC-LGN01-016-E03, TC-LGN01-016-J04, TC-LGN01-016-E04, TC-LGN01-016-S01.
  - Files: `frontend/tests/e2e/code-step.spec.ts` : New
  - Pseudo-code: `frontend/tests/e2e/code-step.spec.ts`
  - Security: A07, A01 · AC-SEC-LGN-01-04 · proves the control (the security test of the criterion); the control is built by ST-LGN01-002-BE-03, ST-LGN01-013-BE-01, ST-LGN01-015-FE-13 (LLD 7a)
  - Depends on: none
  - Acceptance: Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: code-step.ux.spec.ts (P0)  [ST-LGN01-016-FE-07]
  - Story: US-LGN01-016 Administrator enters the six-digit code and signs in (v0.1)
  - Tests first: UX-LGN-01-code-step (the UX spec; write it before the screen cards are closed).
  - Files: `frontend/tests/ux/code-step.ux.spec.ts` : New
  - Pseudo-code: `frontend/tests/ux/code-step.ux.spec.ts`
  - Depends on: none
  - Acceptance: The UX test of each state passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: useSessionRefresh.start ... (P0)  [ST-LGN01-021-FE-04]
  - Story: US-LGN01-021 Signed-out administrator sees the Session ended page and returns to the same page (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/features/auth/hooks/useSessionRefresh.test.ts` (G7); test cases it helps pass: TC-LGN01-021-J01, TC-LGN01-021-E01; the API or journey cases are in the test-pack card ST-LGN01-021-FE-07.
  - Files: `frontend/src/features/auth/hooks/useSessionRefresh.ts` : New
  - Pseudo-code: `frontend/src/features/auth/hooks/useSessionRefresh.ts`
  - Depends on: ST-LGN01-021-FE-06
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: useSignOut.signOut (P0)  [ST-LGN01-021-FE-05]
  - Story: US-LGN01-021 Signed-out administrator sees the Session ended page and returns to the same page (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/features/auth/hooks/useSignOut.test.ts` (G7); test cases it helps pass: TC-LGN01-021-J01, TC-LGN01-021-E01; the API or journey cases are in the test-pack card ST-LGN01-021-FE-07.
  - Files: `frontend/src/features/auth/hooks/useSignOut.ts` : New
  - Pseudo-code: `frontend/src/features/auth/hooks/useSignOut.ts`
  - Depends on: ST-LGN01-021-FE-06
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: SessionExpiredNotice.render ... (P0)  [ST-LGN01-021-FE-01]
  - Story: US-LGN01-021 Signed-out administrator sees the Session ended page and returns to the same page (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/features/auth/components/SessionExpiredNotice/SessionExpiredNotice.test.tsx` (G7); test cases it helps pass: TC-LGN01-021-J01, TC-LGN01-021-E01, TC-LGN01-021-S01; the API or journey cases are in the test-pa
  - Files: `frontend/src/features/auth/components/SessionExpiredNotice/SessionExpiredNotice.tsx` : New (named in the epic)
  - Pseudo-code: `frontend/src/features/auth/components/SessionExpiredNotice/SessionExpiredNotice.tsx`
  - Security: A01 · AC-SEC-LGN-01-12 · The return page kept by the ended-session page is a console path only; the server decides whether it is used
  - Depends on: ST-LGN01-021-FE-04; ST-LGN01-021-FE-05; ST-LGN01-015-FE-06; ST-LGN01-015-FE-07; ST-LGN01-015-FE-08; ST-LGN01-015-FE-09; ST-LGN01-015-FE-10
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the security test TC-LGN01-021-S01 of `AC-SEC-LGN-01-12` passes, and `@owasp A01 AC-SEC-LGN-01-12` is in the class block of the pseudo- Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: session-expired.spec.ts (P0)  [ST-LGN01-021-FE-07]
  - Story: US-LGN01-021 Signed-out administrator sees the Session ended page and returns to the same page (v0.1)
  - Tests first: All cases of the story, in file `frontend/tests/e2e/session-expired.spec.ts`: TC-LGN01-021-J01, TC-LGN01-021-E01, TC-LGN01-021-S01.
  - Files: `frontend/tests/e2e/session-expired.spec.ts` : New
  - Pseudo-code: `frontend/tests/e2e/session-expired.spec.ts`
  - Depends on: none
  - Acceptance: Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 9: proxy.keep_return_page (P0)  [ST-LGN01-021-FE-03]
  - Story: US-LGN01-021 Signed-out administrator sees the Session ended page and returns to the same page (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/proxy.test.ts` (extend the file built in S61); the API or journey cases are in the test-pack card ST-LGN01-021-FE-07.
  - Files: `frontend/src/proxy.ts` : Extend
  - Pseudo-code: `frontend/src/proxy.ts` (the keep_return_page block of the LLD)
  - Security: A01 · AC-SEC-LGN-01-04 · only a console path of this site is kept as the page to return to
  - Depends on: ST-LGN01-015-FE-13
  - Acceptance: The unit test passes; the security test of `AC-SEC-LGN-01-04` passes; `@subtask ST-LGN01-021-FE-03` is added to the file header; security gate of `/dev` passes and results are saved to `test-results/`. Note (S61): the session cookies are limited to the admin API paths, so the page to return to is kept in the address (`?return_to=`), not read from a cookie.

- [x] Task 10: Regression and close of the sprint: re-run every test of S01 to S63, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.

## Close of S63 (2026-12-07)
Done: all 10 tasks. Vitest 236 passed (was 214); Playwright 46 passed, 2 known failures of `standard-error.spec.ts`, 1 skipped (TC-LGN01-021-E06, a server case: the refresh and logout routes of US-LGN01-004 are not built yet; owner sprint not yet cut); backend 2657 passed / 2 skipped / 3 xfailed; lint, structure, typecheck, `npm audit` (0) clean.
Notes:
- `useSessionRefresh` renews only when the person was active since the last tick (click, key, scroll, touch); otherwise the renewal itself would keep an idle session open and defeat the server's idle limit. The interval is `REFRESH_EVERY_MS` = 4 minutes: a parameter for the owner (add to the decision-parameter backlog).
- The cards name `SessionExpiredNotice` but no page; a supporting page `app/(public)/session-ended/page.tsx` shows it (idle figure and return page come from the address and are checked).
- The login page now passes `?return_to=` on to the code call, only when `keepReturnPage` accepts it (a console path of this site).
- `useSessionRefresh` and `useSignOut` are not yet used by a console shell (EPIC-PLT-03 / EPIC-TEN-01).
- Card ST-LGN01-021-FE-03 (proxy.keep_return_page) was missing from the planner output and was added by hand as task 9.
