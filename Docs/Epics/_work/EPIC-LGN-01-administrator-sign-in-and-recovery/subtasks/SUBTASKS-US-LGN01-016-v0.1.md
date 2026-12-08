# Sub-tasks US-LGN01-016 Administrator enters the six-digit code and signs in (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose and status

One card per sub-task id that the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids are fixed by the LLD and are not changed here. Hours are shared out at sprint planning, never here.

| Item | Value |
|---|---|
| Story | US-LGN01-016 Administrator enters the six-digit code and signs in (FE) |
| Epic | EPIC-LGN-01 Administrator sign-in and recovery |
| Built from | Story set v0.1 (`stories.json`), LLD EPIC-LGN-01 v0.1 (slice S8), decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where it differs from the LLD) |
| Sub-task count | 7 |
| Criteria | 5 (1 security) |
| Story size (from the story) | Medium |
| Pseudo-code | Not yet written (pass 2). Each card names the LLD table its steps come from. |
| Version | v0.1, 5 December 2026 |
| Status | Draft for review |

## 2. Acceptance criteria and tests

Test case ids use the form `TC-LGN01-016-<letter><nn>`. Letters for this story: J = Unit test (Vitest, beside the code); E = Journey test (Playwright); S = security test (one per security criterion, in the security suite). Security criteria are counted separately.

| Criterion | Epic criterion | What it says | Test case(s) | Test name or file | Sub-tasks that make it pass |
|---|---|---|---|---|---|
| AC-US-LGN01-016-01 | AC-LGN-01-01 | Given an administrator with a registered app, when they enter the right username and password and then the right six-digit code, then they are signed in and see the menu of their role (platform roles the platform menu, tenant roles the tenant menu). | TC-LGN01-016-J01 (J); TC-LGN01-016-E01 (E) | J: unit tests of `CodeStep`, `codeSchema`, `useCodeSignIn`, `authService`; E: code-step.spec.ts: right code lands on role menu | `ST-LGN01-016-FE-01`, `ST-LGN01-016-FE-03`, `ST-LGN01-016-FE-04`, `ST-LGN01-016-FE-05`, `ST-LGN01-016-FE-06` (test pack) |
| AC-US-LGN01-016-02 | AC-LGN-01-04 | Given step 2 is shown, when the person looks at it, then it asks for a six-digit code from the authenticator app, offers Sign in, Back and I cannot use my app, and offers no text message and no recovery codes (decision L-D4). | TC-LGN01-016-J02 (J); TC-LGN01-016-E02 (E) | J: unit tests of `CodeStep`, `SixDigitInput`; E: code-step.ux.spec.ts: UX-LGN-01-code-step | `ST-LGN01-016-FE-01`, `ST-LGN01-016-FE-02`, `ST-LGN01-016-FE-06` (test pack) |
| AC-US-LGN01-016-03 | AC-LGN-01-05 | Given step 2, when the code is wrong, then the message 'That code is not right' is shown with the attempts left, and it does not say whether the password was right (decision L-D2). | TC-LGN01-016-J03 (J); TC-LGN01-016-E03 (E) | J: unit tests of `CodeStep`, `useCodeSignIn`; E: code-step.spec.ts: wrong code message | `ST-LGN01-016-FE-01`, `ST-LGN01-016-FE-04`, `ST-LGN01-016-FE-06` (test pack) |
| {blue}AC-US-LGN01-016-04{/blue} | AC-LGN-01-12 | {blue}Given step 2, when the person presses Back, then they return to step 1 and the password must be entered again.{/blue} | TC-LGN01-016-J04 (J); TC-LGN01-016-E04 (E) | J: unit tests of `CodeStep`; E: code-step.spec.ts: back to step 1 | `ST-LGN01-016-FE-01`, `ST-LGN01-016-FE-06` (test pack) |
| AC-US-LGN01-016-05 | AC-SEC-LGN-01-04 | Given a person who has passed step 1 only, when they open any console page directly, then the page sends them to sign-in because the server refuses the request; the menu of the role is shown only after the correct code. | TC-LGN01-016-S01 (S) | `test_ac_sec_lgn_01_04` in `frontend/tests/e2e (security case, S-FE)`; also: code-step.spec.ts: direct page open after step 1 only | , `ST-LGN01-016-FE-06` (test pack) |

The test-pack card of this story is `ST-LGN01-016-FE-06`. It is not done last: every other card starts by writing its own tests from it.

## 3. What must exist first

No foundation sub-tasks `ST-LGN01-000-..` are reserved in the LLD (section 6.0 lists no ids). What the cards of this story need that is not built by this story:

| Needs | Owner | Stand-in until it exists |
|---|---|---|
| Console base: stylesheets, ui pieces, `PublicShell`, `apiClient`, address map, session store, `proxy.ts` (ST-LGN01-015-FE-02 to -13, per DR-06) | This epic, story US-LGN01-015 | None; build story 015 first |
| Contract C-LGN01-02 POST /admin/v1/auth/mfa (built in story 002) | This epic | Mocked answers of the contract in the Playwright tests; the real call when the story is built |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 0 | `ST-LGN01-016-FE-06` | All cases of section 2, as failing tests (S cases as placeholders) | Closes last; written first |
| 1 | `ST-LGN01-016-FE-07` | UX-LGN-01-code-step | code-step.ux.spec.ts |
| 2 | `ST-LGN01-016-FE-03` | Unit test of the card; TC-LGN01-016-J01 | codeSchema.parse |
| 3 | `ST-LGN01-016-FE-05` | Unit test of the card; TC-LGN01-016-J01 | authService.submitCode |
| 4 | `ST-LGN01-016-FE-04` | Unit test of the card; TC-LGN01-016-J01, TC-LGN01-016-J03 | useCodeSignIn.submit |
| 5 | `ST-LGN01-016-FE-01` | Unit test of the card; TC-LGN01-016-J01, TC-LGN01-016-J02, TC-LGN01-016-J03, TC-LGN01-016-J04 | CodeStep.render ... |
| 6 | `ST-LGN01-016-FE-02` | Unit test of the card; TC-LGN01-016-J02 | SixDigitInput.render ... |

## 5. The sub-tasks

Each card has the rows: Relative size, Files, Classes and methods, What to do, Depends on, Test first, Pseudo-code, OWASP (only where the LLD control table gives the card a control), HF reference, Done when, Prevention checks. Cards follow the LLD order.

### ST-LGN01-016-FE-01 CodeStep.render ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/auth/components/CodeStep/CodeStep.tsx` : New (named in the epic) |
| Classes and methods | CodeStep: render, onSubmit, onBack, onCannotUseApp |
| What to do | Write the component named with the methods listed. Texts come from AUTH_TEXT (HF wording); no inline strings; markup typed by the user is shown as text.<br>Steps (LLD S8, 'Steps: Front-end handling of CodeStep and AccountLockedNotice (US-LGN01-016, 017)'), all of them:<br>1. Show the code step only after `mfa_required`; Back returns to step 1 and drops the password and the step-1 value.<br>2. Send six digits with the return page; on success go to `redirect_to` and store the role.<br>3. Wrong code: 'That code is not right' with attempts left; says nothing about the password. A locked account gives the same generic reply as a wrong password (DR-15); no locked page is shown.<br>5. A person with step 1 only who opens a console page is sent to sign-in, because the server refuses (control step for AC-SEC-LGN-01-04). |
| Depends on | ST-LGN01-015-FE-14 (LoginRoute); ST-LGN01-016-FE-03 (codeSchema); ST-LGN01-016-FE-04 (useCodeSignIn); ST-LGN01-015-FE-12 (sessionStore); ST-LGN01-015-FE-16 (AttemptsLeftNotice); ST-LGN01-015-FE-13 (proxy); ST-LGN01-015-FE-06 (Button); ST-LGN01-015-FE-07 (Input); ST-LGN01-015-FE-08 (Card); ST-LGN01-015-FE-09 (Alert); ST-LGN01-015-FE-10 (PublicShell) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/components/CodeStep/CodeStep.test.tsx` (G7); test cases it helps pass: TC-LGN01-016-J01, TC-LGN01-016-E01, TC-LGN01-016-J02, TC-LGN01-016-E02, TC-LGN01-016-J03, TC-LGN01-016-E03, TC-LGN01-016-J04, TC-LGN01-016-E04; the API or journey cases are in the test-pack card ST-LGN01-016-FE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8, table 'Steps: Front-end handling of CodeStep and AccountLockedNotice (US-LGN01-016, 017)' |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): code-step; this card draws or serves: CodeStep; UX test ids: UX-LGN-01-code-step |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Credential question: the form carries a six-digit code, so method=post and no value in the address; markup test in code-step.spec.ts (TC-LGN01-016-E01). Not applicable: rollback, date rule. |

### ST-LGN01-016-FE-02 SixDigitInput.render ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/auth/components/SixDigitInput/SixDigitInput.tsx` : New |
| Classes and methods | SixDigitInput: render, onChange (digits only; shared by the set-up page) |
| What to do | Write the component named with the methods listed. Texts come from AUTH_TEXT (HF wording); no inline strings; markup typed by the user is shown as text.<br>Rules from the LLD: digits only; shared by the set-up page. |
| Depends on | ST-LGN01-016-FE-03 (codeSchema); ST-LGN01-016-FE-04 (useCodeSignIn); ST-LGN01-015-FE-06 (Button); ST-LGN01-015-FE-07 (Input); ST-LGN01-015-FE-08 (Card); ST-LGN01-015-FE-09 (Alert); ST-LGN01-015-FE-10 (PublicShell) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/components/SixDigitInput/SixDigitInput.test.tsx` (G7); test cases it helps pass: TC-LGN01-016-J02, TC-LGN01-016-E02; the API or journey cases are in the test-pack card ST-LGN01-016-FE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8, file table row ST-LGN01-016-FE-02 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): code-step; this card draws or serves: SixDigitInput; UX test ids: UX-LGN-01-code-step |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-016-FE-03 codeSchema.parse

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/auth/schemas/codeSchema.ts` : New |
| Classes and methods | codeSchema: parse |
| What to do | Write the schema named (zod). It checks the same rules as the server, which checks again.<br>Your part of the steps (LLD S8, 'Steps: Front-end handling of CodeStep and AccountLockedNotice (US-LGN01-016, 017)'):<br>2. Send six digits with the return page; on success go to `redirect_to` and store the role. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/schemas/codeSchema.test.ts` (G7); test cases it helps pass: TC-LGN01-016-J01, TC-LGN01-016-E01; the API or journey cases are in the test-pack card ST-LGN01-016-FE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8, table 'Steps: Front-end handling of CodeStep and AccountLockedNotice (US-LGN01-016, 017)' |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): code-step; not a screen block; it supports the states (codeSchema); UX test ids: UX-LGN-01-code-step |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-016-FE-04 useCodeSignIn.submit

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/auth/hooks/useCodeSignIn.ts` : New |
| Classes and methods | useCodeSignIn: submit (on success goes to `redirect_to` of the answer) |
| What to do | Write the hook named. It calls the service, keeps state in the component only, and never writes a password, code or secret to storage or the address.<br>Your part of the steps (LLD S8, 'Steps: Front-end handling of CodeStep and AccountLockedNotice (US-LGN01-016, 017)'):<br>2. Send six digits with the return page; on success go to `redirect_to` and store the role.<br>Rules from the LLD: on success goes to `redirect_to` of the answer. |
| Depends on | ST-LGN01-016-FE-03 (codeSchema); ST-LGN01-016-FE-05 (authService) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/hooks/useCodeSignIn.test.ts` (G7); test cases it helps pass: TC-LGN01-016-J01, TC-LGN01-016-E01, TC-LGN01-016-J03, TC-LGN01-016-E03; the API or journey cases are in the test-pack card ST-LGN01-016-FE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8, table 'Steps: Front-end handling of CodeStep and AccountLockedNotice (US-LGN01-016, 017)' |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): code-step; not a screen block; it supports the states (useCodeSignIn); UX test ids: UX-LGN-01-code-step |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-016-FE-05 authService.submitCode

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/auth/services/auth.service.ts` : Extend (same file) |
| Classes and methods | authService: submitCode |
| What to do | Write the service function(s) named. Each one calls apiClient for its contract; no logic. |
| Depends on | ST-LGN01-015-FE-11 (apiClient); ST-LGN01-015-FE-19 (authService); console base of ST-LGN01-015 (api client, address map, PublicShell, ui kit) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/services/auth.service.test.ts` (G7); test cases it helps pass: TC-LGN01-016-J01, TC-LGN01-016-E01; the API or journey cases are in the test-pack card ST-LGN01-016-FE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8, file table row ST-LGN01-016-FE-05 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): code-step; not a screen block; it supports the states (authService); UX test ids: UX-LGN-01-code-step |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-016-FE-06 code-step.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/code-step.spec.ts` : New |
| Classes and methods | right code lands on role menu, wrong code message, back to step 1, direct page open after step 1 only |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: right code lands on role menu; wrong code message; back to step 1; direct page open after step 1 only.<br>Security tests: S01 (`test_ac_sec_lgn_01_04`). Each is written first as a placeholder from the criterion's Given / When / Then, runs in the security suite and saves under `.../test-results/security/`. |
| Depends on | No other card of this epic |
| Test first | All cases of the story, in file `frontend/tests/e2e/code-step.spec.ts`: TC-LGN01-016-J01, TC-LGN01-016-E01, TC-LGN01-016-J02, TC-LGN01-016-E02, TC-LGN01-016-J03, TC-LGN01-016-E03, TC-LGN01-016-J04, TC-LGN01-016-E04, TC-LGN01-016-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8, file table row ST-LGN01-016-FE-06 (no steps table for this item; the 'Classes and methods' text is the brief) |
| OWASP | A07, A01 · AC-SEC-LGN-01-04 · proves the control (the security test of the criterion); the control is built by ST-LGN01-002-BE-03, ST-LGN01-013-BE-01, ST-LGN01-015-FE-13 (LLD 7a) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): code-step; this card tests the screen journey; UX test ids: UX-LGN-01-code-step |
| Done when | Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-016-FE-07 code-step.ux.spec.ts

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/tests/ux/code-step.ux.spec.ts` : New |
| Classes and methods | UX-LGN-01-code-step |
| What to do | Write the UX state test(s) UX-LGN-01-code-step: open the HF page state beside the built page and compare the computed styles, positions and wording. It owns the UX spec of the story. Record any accepted difference. |
| Depends on | No other card of this epic |
| Test first | UX-LGN-01-code-step (the UX spec; write it before the screen cards are closed). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8, file table row ST-LGN01-016-FE-07 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): code-step; this card owns the UX spec for the states; UX test ids: UX-LGN-01-code-step |
| Done when | The UX test of each state passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-LGN01-016-FE-01` | AC-LGN-01-01, AC-LGN-01-04, AC-LGN-01-05, AC-LGN-01-12 | TC-LGN01-016-J01, TC-LGN01-016-J02, TC-LGN01-016-J03, TC-LGN01-016-J04 | `frontend/src/features/auth/components/CodeStep/CodeStep.tsx` | LLD S8 |
| `ST-LGN01-016-FE-02` | AC-LGN-01-04 | TC-LGN01-016-J02 | `frontend/src/features/auth/components/SixDigitInput/SixDigitInput.tsx` | LLD S8 |
| `ST-LGN01-016-FE-03` | AC-LGN-01-01 | TC-LGN01-016-J01 | `frontend/src/features/auth/schemas/codeSchema.ts` | LLD S8 |
| `ST-LGN01-016-FE-04` | AC-LGN-01-01, AC-LGN-01-05 | TC-LGN01-016-J01, TC-LGN01-016-J03 | `frontend/src/features/auth/hooks/useCodeSignIn.ts` | LLD S8 |
| `ST-LGN01-016-FE-05` | AC-LGN-01-01 | TC-LGN01-016-J01 | `frontend/src/features/auth/services/auth.service.ts` | LLD S8 |
| `ST-LGN01-016-FE-06` | all | all | `frontend/tests/e2e/code-step.spec.ts` | LLD S8 |
| `ST-LGN01-016-FE-07` | supports AC-LGN-01-01 | supporting | `frontend/tests/ux/code-step.ux.spec.ts` | LLD S8 |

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
| 1 | TBD-LGN01-03: Single submit or two calls; Back behaviour | {blue}Two calls as in Annex D; Back drops the step-1 value{/blue} | Open |
| 2 | DR-15 same-message rule (see story 001) against the 423 branch of this page. | {blue}Decided 5 Dec 2026: DR-15 stands (same message). Stories 003 and 017, AC-LGN-01-06/07/09, the LLD and the HF page (state account-locked, now the recovery notice) are amended; the cards follow DR-15.{/blue} | Decided 5 Dec 2026 |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-task cards (pass 1; pseudo-code not yet written) | Deepmindz |
