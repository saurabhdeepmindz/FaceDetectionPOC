# Sub-tasks US-LGN01-018 Invited person sets a password from the one-time link (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose and status

One card per sub-task id that the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids are fixed by the LLD and are not changed here. Hours are shared out at sprint planning, never here.

| Item | Value |
|---|---|
| Story | US-LGN01-018 Invited person sets a password from the one-time link (FE) |
| Epic | EPIC-LGN-01 Administrator sign-in and recovery |
| Built from | Story set v0.1 (`stories.json`), LLD EPIC-LGN-01 v0.1 (slice S9), decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where it differs from the LLD) |
| Sub-task count | 10 |
| Criteria | 4 (1 security) |
| Story size (from the story) | Medium |
| Pseudo-code | Not yet written (pass 2). Each card names the LLD table its steps come from. |
| Version | v0.1, 5 December 2026 |
| Status | Draft for review |

## 2. Acceptance criteria and tests

Test case ids use the form `TC-LGN01-018-<letter><nn>`. Letters for this story: J = Unit test (Vitest, beside the code); E = Journey test (Playwright); S = security test (one per security criterion, in the security suite). Security criteria are counted separately.

| Criterion | Epic criterion | What it says | Test case(s) | Test name or file | Sub-tasks that make it pass |
|---|---|---|---|---|---|
| AC-US-LGN01-018-01 | AC-LGN-01-13 | Given an invited person with a valid one-time link (valid 7 days, decision T-D8), when they open it, then the 'Set your password' page asks for a new password and a repeat, accepts only a password of at least 12 characters with a letter and a digit that is the same in both fields, and then continues to second-factor set-up. | TC-LGN01-018-J01 (J); TC-LGN01-018-E01 (E) | J: unit tests of `page`, `SetPasswordPage`, `PasswordRuleHint`, `setPasswordSchema`, `useLinkCheck`, `useSetPassword`, `authService`; E: set-password.spec.ts: valid link, value removed from address | `ST-LGN01-018-FE-01`, `ST-LGN01-018-FE-02`, `ST-LGN01-018-FE-03`, `ST-LGN01-018-FE-05`, `ST-LGN01-018-FE-06`, `ST-LGN01-018-FE-07`, `ST-LGN01-018-FE-08`, `ST-LGN01-018-FE-09` (test pack) |
| {blue}AC-US-LGN01-018-02{/blue} | AC-LGN-01-14 | {blue}Given an invitation link that is used, expired or replaced by a newer one, when it is opened, then a plain message says the link is no longer valid and to ask an administrator to send it again; nothing is changed. The wording is not drawn yet.{/blue} | TC-LGN01-018-J02 (J); TC-LGN01-018-E02 (E) | J: unit tests of `LinkInvalidNotice`, `useLinkCheck`; E: set-password.spec.ts: used link message | `ST-LGN01-018-FE-04`, `ST-LGN01-018-FE-06`, `ST-LGN01-018-FE-09` (test pack) |
| AC-US-LGN01-018-03 | AC-LGN-01-18 | Given an approved reset, when the person opens the one-time link, then they set a new password and, if the second factor was reset, register the app again before they are signed in; the earlier password and app no longer work. | TC-LGN01-018-J03 (J); TC-LGN01-018-E03 (E) | J: unit tests of `SetPasswordPage`, `useSetPassword`; E: set-password.spec.ts: reset path | `ST-LGN01-018-FE-02`, `ST-LGN01-018-FE-07`, `ST-LGN01-018-FE-09` (test pack) |
| AC-US-LGN01-018-04 | AC-SEC-LGN-01-06 | Given a new password that is shorter than 12 characters, lacks a letter or a digit, repeats one of the last five, or is on the list of common passwords, when it is set, then the page shows the rule stated and the old password stays. | TC-LGN01-018-S01 (S) | `test_ac_sec_lgn_01_06` in `frontend/tests/e2e (security case, S-FE)`; also: set-password.spec.ts: rule refusals | `ST-LGN01-018-FE-02`, `ST-LGN01-018-FE-03`, `ST-LGN01-018-FE-05`, `ST-LGN01-018-FE-09` (test pack) |

The test-pack card of this story is `ST-LGN01-018-FE-09`. It is not done last: every other card starts by writing its own tests from it.

## 3. What must exist first

No foundation sub-tasks `ST-LGN01-000-..` are reserved in the LLD (section 6.0 lists no ids). What the cards of this story need that is not built by this story:

| Needs | Owner | Stand-in until it exists |
|---|---|---|
| Console base: stylesheets, ui pieces, `PublicShell`, `apiClient`, address map, session store, `proxy.ts` (ST-LGN01-015-FE-02 to -13, per DR-06) | This epic, story US-LGN01-015 | None; build story 015 first |
| Contract C-LGN01-06 POST /admin/v1/auth/links/check (path suggested) (built in story 007) | This epic | Mocked answers of the contract in the Playwright tests; the real call when the story is built |
| Contract C-LGN01-07 POST /admin/v1/auth/set-password (path suggested) (built in story 008) | This epic | Mocked answers of the contract in the Playwright tests; the real call when the story is built |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 0 | `ST-LGN01-018-FE-09` | All cases of section 2, as failing tests (S cases as placeholders) | Closes last; written first |
| 1 | `ST-LGN01-018-FE-10` | UX-LGN-01-set-password | set-password.ux.spec.ts |
| 2 | `ST-LGN01-018-FE-05` | Unit test of the card; TC-LGN01-018-J01, TC-LGN01-018-S01 | setPasswordSchema.parse |
| 3 | `ST-LGN01-018-FE-08` | Unit test of the card; TC-LGN01-018-J01 | authService.checkLink ... |
| 4 | `ST-LGN01-018-FE-06` | Unit test of the card; TC-LGN01-018-J01, TC-LGN01-018-J02 | useLinkCheck.check |
| 5 | `ST-LGN01-018-FE-07` | Unit test of the card; TC-LGN01-018-J01, TC-LGN01-018-J03 | useSetPassword.submit |
| 6 | `ST-LGN01-018-FE-02` | Unit test of the card; TC-LGN01-018-J01, TC-LGN01-018-J03, TC-LGN01-018-S01 | SetPasswordPage.render ... |
| 7 | `ST-LGN01-018-FE-03` | Unit test of the card; TC-LGN01-018-J01, TC-LGN01-018-S01 | PasswordRuleHint.render |
| 8 | `ST-LGN01-018-FE-04` | Unit test of the card; TC-LGN01-018-J02 | LinkInvalidNotice.render |
| 9 | `ST-LGN01-018-FE-01` | Unit test of the card; TC-LGN01-018-J01 | page.default |

## 5. The sub-tasks

Each card has the rows: Relative size, Files, Classes and methods, What to do, Depends on, Test first, Pseudo-code, OWASP (only where the LLD control table gives the card a control), HF reference, Done when, Prevention checks. Cards follow the LLD order.

### ST-LGN01-018-FE-01 page.default

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/app/(public)/set-password/page.tsx` : New (address Suggested) |
| Classes and methods | page: default export renders SetPasswordPage |
| What to do | Add the route page file: it only renders the component named (default export). No logic in the page file. |
| Depends on | ST-LGN01-018-FE-02 (SetPasswordPage); ST-LGN01-018-FE-03 (PasswordRuleHint); ST-LGN01-018-FE-04 (LinkInvalidNotice) |
| Test first | Write first: unit test beside the code: `frontend/src/app/(public)/set-password/page.test.tsx` (G7); test cases it helps pass: TC-LGN01-018-J01, TC-LGN01-018-E01; the API or journey cases are in the test-pack card ST-LGN01-018-FE-09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9, file table row ST-LGN01-018-FE-01 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): set-password; this card draws or serves: page; UX test ids: UX-LGN-01-set-password |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-018-FE-02 SetPasswordPage.render ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/auth/components/SetPasswordPage/SetPasswordPage.tsx` : New (named in the epic) |
| Classes and methods | SetPasswordPage: render, onSubmit |
| What to do | Write the component named with the methods listed. Texts come from AUTH_TEXT (HF wording); no inline strings; markup typed by the user is shown as text.<br>Your part of the steps (LLD S9, 'Steps: Front-end handling of set-password and set-up (US-LGN01-018, 019)'):<br>3. Next step from the answer: set-up of the app, or sign-in when only the password was reset. |
| Depends on | ST-LGN01-018-FE-05 (setPasswordSchema); ST-LGN01-018-FE-06 (useLinkCheck); ST-LGN01-018-FE-07 (useSetPassword); ST-LGN01-015-FE-06 (Button); ST-LGN01-015-FE-07 (Input); ST-LGN01-015-FE-08 (Card); ST-LGN01-015-FE-09 (Alert); ST-LGN01-015-FE-10 (PublicShell) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/components/SetPasswordPage/SetPasswordPage.test.tsx` (G7); test cases it helps pass: TC-LGN01-018-J01, TC-LGN01-018-E01, TC-LGN01-018-J03, TC-LGN01-018-E03, TC-LGN01-018-S01; the API or journey cases are in the test-pack card ST-LGN01-018-FE-09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9, table 'Steps: Front-end handling of set-password and set-up (US-LGN01-018, 019)' |
| OWASP | A07 · AC-SEC-LGN-01-06 · The set-password page shows the rule and keeps the old password when the server refuses |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): set-password; this card draws or serves: SetPasswordPage; UX test ids: UX-LGN-01-set-password |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the security test TC-LGN01-018-S01 of `AC-SEC-LGN-01-06` passes, and `@owasp A07 AC-SEC-LGN-01-06` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Credential question: the form carries a new password, so method=post and no value in the address, no-store on the reply; markup test in set-password.spec.ts (TC-LGN01-018-E01). Not applicable: rollback, date rule. |

### ST-LGN01-018-FE-03 PasswordRuleHint.render

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/auth/components/PasswordRuleHint/PasswordRuleHint.tsx` : New |
| Classes and methods | PasswordRuleHint: render (shows the full rule when the server refuses) |
| What to do | Write the component named with the methods listed. Texts come from AUTH_TEXT (HF wording); no inline strings; markup typed by the user is shown as text.<br>Your part of the steps (LLD S9, 'Steps: Front-end handling of set-password and set-up (US-LGN01-018, 019)'):<br>2. Check length, a letter and a digit, and equal fields before sending; show the server's rule on refusal.<br>Rules from the LLD: shows the full rule when the server refuses. |
| Depends on | ST-LGN01-018-FE-05 (setPasswordSchema); ST-LGN01-018-FE-06 (useLinkCheck); ST-LGN01-018-FE-07 (useSetPassword); ST-LGN01-015-FE-06 (Button); ST-LGN01-015-FE-07 (Input); ST-LGN01-015-FE-08 (Card); ST-LGN01-015-FE-09 (Alert); ST-LGN01-015-FE-10 (PublicShell) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/components/PasswordRuleHint/PasswordRuleHint.test.tsx` (G7); test cases it helps pass: TC-LGN01-018-J01, TC-LGN01-018-E01, TC-LGN01-018-S01; the API or journey cases are in the test-pack card ST-LGN01-018-FE-09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9, table 'Steps: Front-end handling of set-password and set-up (US-LGN01-018, 019)' |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): set-password; this card draws or serves: PasswordRuleHint; UX test ids: UX-LGN-01-set-password |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-018-FE-04 LinkInvalidNotice.render

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/auth/components/LinkInvalidNotice/LinkInvalidNotice.tsx` : New |
| Classes and methods | LinkInvalidNotice: render (wording not drawn yet (Suggested text in the criterion)) |
| What to do | Write the component named with the methods listed. Texts come from AUTH_TEXT (HF wording); no inline strings; markup typed by the user is shown as text.<br>Your part of the steps (LLD S9, 'Steps: Front-end handling of set-password and set-up (US-LGN01-018, 019)'):<br>1. Open: read the link value, remove it from the address, post it; invalid link shows the plain message and nothing else.<br>Rules from the LLD: wording not drawn yet (Suggested text in the criterion). |
| Depends on | ST-LGN01-018-FE-05 (setPasswordSchema); ST-LGN01-018-FE-06 (useLinkCheck); ST-LGN01-018-FE-07 (useSetPassword); ST-LGN01-015-FE-06 (Button); ST-LGN01-015-FE-07 (Input); ST-LGN01-015-FE-08 (Card); ST-LGN01-015-FE-09 (Alert); ST-LGN01-015-FE-10 (PublicShell) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/components/LinkInvalidNotice/LinkInvalidNotice.test.tsx` (G7); test cases it helps pass: TC-LGN01-018-J02, TC-LGN01-018-E02; the API or journey cases are in the test-pack card ST-LGN01-018-FE-09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9, table 'Steps: Front-end handling of set-password and set-up (US-LGN01-018, 019)' |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): set-password; this card draws or serves: LinkInvalidNotice; UX test ids: UX-LGN-01-set-password |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-018-FE-05 setPasswordSchema.parse

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/auth/schemas/setPasswordSchema.ts` : New |
| Classes and methods | setPasswordSchema: parse |
| What to do | Write the schema named (zod). It checks the same rules as the server, which checks again.<br>Your part of the steps (LLD S9, 'Steps: Front-end handling of set-password and set-up (US-LGN01-018, 019)'):<br>2. Check length, a letter and a digit, and equal fields before sending; show the server's rule on refusal. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/schemas/setPasswordSchema.test.ts` (G7); test cases it helps pass: TC-LGN01-018-J01, TC-LGN01-018-E01, TC-LGN01-018-S01; the API or journey cases are in the test-pack card ST-LGN01-018-FE-09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9, table 'Steps: Front-end handling of set-password and set-up (US-LGN01-018, 019)' |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): set-password; not a screen block; it supports the states (setPasswordSchema); UX test ids: UX-LGN-01-set-password |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-018-FE-06 useLinkCheck.check

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/auth/hooks/useLinkCheck.ts` : New |
| Classes and methods | useLinkCheck: check (reads the value, removes it from the address, posts it) |
| What to do | Write the hook named. It calls the service, keeps state in the component only, and never writes a password, code or secret to storage or the address.<br>Your part of the steps (LLD S9, 'Steps: Front-end handling of set-password and set-up (US-LGN01-018, 019)'):<br>1. Open: read the link value, remove it from the address, post it; invalid link shows the plain message and nothing else.<br>Rules from the LLD: reads the value, removes it from the address, posts it. |
| Depends on | ST-LGN01-018-FE-05 (setPasswordSchema); ST-LGN01-018-FE-08 (authService) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/hooks/useLinkCheck.test.ts` (G7); test cases it helps pass: TC-LGN01-018-J01, TC-LGN01-018-E01, TC-LGN01-018-J02, TC-LGN01-018-E02; the API or journey cases are in the test-pack card ST-LGN01-018-FE-09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9, table 'Steps: Front-end handling of set-password and set-up (US-LGN01-018, 019)' |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): set-password; not a screen block; it supports the states (useLinkCheck); UX test ids: UX-LGN-01-set-password |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-018-FE-07 useSetPassword.submit

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/auth/hooks/useSetPassword.ts` : New |
| Classes and methods | useSetPassword: submit |
| What to do | Write the hook named. It calls the service, keeps state in the component only, and never writes a password, code or secret to storage or the address.<br>Your part of the steps (LLD S9, 'Steps: Front-end handling of set-password and set-up (US-LGN01-018, 019)'):<br>2. Check length, a letter and a digit, and equal fields before sending; show the server's rule on refusal. |
| Depends on | ST-LGN01-018-FE-05 (setPasswordSchema); ST-LGN01-018-FE-08 (authService) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/hooks/useSetPassword.test.ts` (G7); test cases it helps pass: TC-LGN01-018-J01, TC-LGN01-018-E01, TC-LGN01-018-J03, TC-LGN01-018-E03; the API or journey cases are in the test-pack card ST-LGN01-018-FE-09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9, table 'Steps: Front-end handling of set-password and set-up (US-LGN01-018, 019)' |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): set-password; not a screen block; it supports the states (useSetPassword); UX test ids: UX-LGN-01-set-password |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-018-FE-08 authService.checkLink ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/auth/services/auth.service.ts` : Extend (same file) |
| Classes and methods | authService: checkLink, setPassword |
| What to do | Write the service function(s) named. Each one calls apiClient for its contract; no logic. |
| Depends on | ST-LGN01-015-FE-11 (apiClient); ST-LGN01-015-FE-19 (authService); console base of ST-LGN01-015 (api client, address map, PublicShell, ui kit) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/services/auth.service.test.ts` (G7); test cases it helps pass: TC-LGN01-018-J01, TC-LGN01-018-E01; the API or journey cases are in the test-pack card ST-LGN01-018-FE-09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9, file table row ST-LGN01-018-FE-08 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): set-password; not a screen block; it supports the states (authService); UX test ids: UX-LGN-01-set-password |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-018-FE-09 set-password.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/set-password.spec.ts` : New |
| Classes and methods | valid link, rule refusals, used link message, value removed from address, reset path |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: valid link; rule refusals; used link message; value removed from address; reset path.<br>Security tests: S01 (`test_ac_sec_lgn_01_06`). Each is written first as a placeholder from the criterion's Given / When / Then, runs in the security suite and saves under `.../test-results/security/`. |
| Depends on | No other card of this epic |
| Test first | All cases of the story, in file `frontend/tests/e2e/set-password.spec.ts`: TC-LGN01-018-J01, TC-LGN01-018-E01, TC-LGN01-018-J02, TC-LGN01-018-E02, TC-LGN01-018-J03, TC-LGN01-018-E03, TC-LGN01-018-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9, file table row ST-LGN01-018-FE-09 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): set-password; this card tests the screen journey; UX test ids: UX-LGN-01-set-password |
| Done when | Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-018-FE-10 set-password.ux.spec.ts

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/tests/ux/set-password.ux.spec.ts` : New |
| Classes and methods | UX-LGN-01-set-password (and the link-invalid variant) |
| What to do | Write the UX state test(s) UX-LGN-01-set-password: open the HF page state beside the built page and compare the computed styles, positions and wording. It owns the UX spec of the story. Record any accepted difference. |
| Depends on | No other card of this epic |
| Test first | UX-LGN-01-set-password (the UX spec; write it before the screen cards are closed). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9, file table row ST-LGN01-018-FE-10 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): set-password; this card owns the UX spec for the states; UX test ids: UX-LGN-01-set-password |
| Done when | The UX test of each state passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-LGN01-018-FE-01` | AC-LGN-01-13 | TC-LGN01-018-J01 | `frontend/src/app/(public)/set-password/page.tsx` | LLD S9 |
| `ST-LGN01-018-FE-02` | AC-LGN-01-13, AC-LGN-01-18, AC-SEC-LGN-01-06 | TC-LGN01-018-J01, TC-LGN01-018-J03, TC-LGN01-018-S01 | `frontend/src/features/auth/components/SetPasswordPage/SetPasswordPage.tsx` | LLD S9 |
| `ST-LGN01-018-FE-03` | AC-LGN-01-13, AC-SEC-LGN-01-06 | TC-LGN01-018-J01, TC-LGN01-018-S01 | `frontend/src/features/auth/components/PasswordRuleHint/PasswordRuleHint.tsx` | LLD S9 |
| `ST-LGN01-018-FE-04` | AC-LGN-01-14 | TC-LGN01-018-J02 | `frontend/src/features/auth/components/LinkInvalidNotice/LinkInvalidNotice.tsx` | LLD S9 |
| `ST-LGN01-018-FE-05` | AC-LGN-01-13, AC-SEC-LGN-01-06 | TC-LGN01-018-J01, TC-LGN01-018-S01 | `frontend/src/features/auth/schemas/setPasswordSchema.ts` | LLD S9 |
| `ST-LGN01-018-FE-06` | AC-LGN-01-13, AC-LGN-01-14 | TC-LGN01-018-J01, TC-LGN01-018-J02 | `frontend/src/features/auth/hooks/useLinkCheck.ts` | LLD S9 |
| `ST-LGN01-018-FE-07` | AC-LGN-01-13, AC-LGN-01-18 | TC-LGN01-018-J01, TC-LGN01-018-J03 | `frontend/src/features/auth/hooks/useSetPassword.ts` | LLD S9 |
| `ST-LGN01-018-FE-08` | AC-LGN-01-13 | TC-LGN01-018-J01 | `frontend/src/features/auth/services/auth.service.ts` | LLD S9 |
| `ST-LGN01-018-FE-09` | all | all | `frontend/tests/e2e/set-password.spec.ts` | LLD S9 |
| `ST-LGN01-018-FE-10` | supports AC-LGN-01-13 | supporting | `frontend/tests/ux/set-password.ux.spec.ts` | LLD S9 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2). Until it exists, build from the 'What to do' steps of the card.
- Test first: write the tests of the card before the code; the test-pack card holds the cases of the story.
- Update the LLD with the code: if the build differs, change the LLD file table and tell the owner.
- Status values in the class block: pseudo, then elaborated, then built. A card with an OWASP row is not marked built until its security test passes and `@owasp` is in the class block.
- No secrets in logs: a password, a code, a link value or a secret never reaches a log line, an address, a body or an audit entry.
- Reuse the EPIC-SEC-01 classes; do not copy them. Where the decision register (DR-nn) and the LLD differ, the register applies.
- Limits: no file over 250 lines, no method over 30 lines.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | TBD-LGN01-07: Validity of the reset link | {blue}7 days like the invitation (`link_days`){/blue} | Open |
| 2 | TBD-LGN01-12: Password rule beyond 12 characters; common list source | {blue}Full rule from `PasswordPolicy`; shown on refusal{/blue} | Open |
| 3 | The link value moves out of the address at once (fragment, LLD D7). | {blue}Fragment; confirm with ABC{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-task cards (pass 1; pseudo-code not yet written) | Deepmindz |
