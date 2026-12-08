# Sub-tasks US-LGN01-020 Person asks for a password or app reset on the forgot-password page (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose and status

One card per sub-task id that the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids are fixed by the LLD and are not changed here. Hours are shared out at sprint planning, never here.

| Item | Value |
|---|---|
| Story | US-LGN01-020 Person asks for a password or app reset on the forgot-password page (FE) |
| Epic | EPIC-LGN-01 Administrator sign-in and recovery |
| Built from | Story set v0.1 (`stories.json`), LLD EPIC-LGN-01 v0.1 (slice S10), decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where it differs from the LLD) |
| Sub-task count | 7 |
| Criteria | 3 (1 security) |
| Story size (from the story) | Low |
| Pseudo-code | Not yet written (pass 2). Each card names the LLD table its steps come from. |
| Version | v0.1, 5 December 2026 |
| Status | Draft for review |

## 2. Acceptance criteria and tests

Test case ids use the form `TC-LGN01-020-<letter><nn>`. Letters for this story: J = Unit test (Vitest, beside the code); E = Journey test (Playwright); S = security test (one per security criterion, in the security suite). Security criteria are counted separately.

| Criterion | Epic criterion | What it says | Test case(s) | Test name or file | Sub-tasks that make it pass |
|---|---|---|---|---|---|
| AC-US-LGN01-020-01 | AC-LGN-01-16 | Given Forgot your password, when the person enters their username and asks for a reset, then a request goes to the approver named by rule L-D3 and the person is told that the approver was asked; the person receives a link only once the request is approved. | TC-LGN01-020-J01 (J); TC-LGN01-020-E01 (E) | J: unit tests of `page`, `ForgotPasswordPage`, `resetRequestSchema`, `useResetRequest`, `authService`; E: forgot-password.spec.ts: empty username, same confirmation for known and unknown | `ST-LGN01-020-FE-01`, `ST-LGN01-020-FE-02`, `ST-LGN01-020-FE-03`, `ST-LGN01-020-FE-04`, `ST-LGN01-020-FE-05`, `ST-LGN01-020-FE-06` (test pack) |
| AC-US-LGN01-020-02 | AC-LGN-01-17 | Given the person cannot use their app, when they choose I cannot use my app, then they reach the same administrator-approved route and can ask for the second factor to be registered again; no text message or recovery code is offered. The wording of that request is not drawn yet; the page now speaks only of a password. | TC-LGN01-020-J02 (J); TC-LGN01-020-E02 (E) | J: unit tests of `ForgotPasswordPage`; E: forgot-password.spec.ts: I cannot use my app opens it | `ST-LGN01-020-FE-02`, `ST-LGN01-020-FE-06` (test pack) |
| AC-US-LGN01-020-03 | AC-SEC-LGN-01-03 | Given repeated reset requests from one source, when the limit is passed, then the page shows the standard limit message, and it does not say whether the account exists. | TC-LGN01-020-S01 (S) | `test_ac_sec_lgn_01_03` in `frontend/tests/e2e (security case, S-FE)`; also: forgot-password.spec.ts: limit message | `ST-LGN01-020-FE-02`, `ST-LGN01-020-FE-04`, `ST-LGN01-020-FE-06` (test pack) |

The test-pack card of this story is `ST-LGN01-020-FE-06`. It is not done last: every other card starts by writing its own tests from it.

## 3. What must exist first

No foundation sub-tasks `ST-LGN01-000-..` are reserved in the LLD (section 6.0 lists no ids). What the cards of this story need that is not built by this story:

| Needs | Owner | Stand-in until it exists |
|---|---|---|
| Console base: stylesheets, ui pieces, `PublicShell`, `apiClient`, address map, session store, `proxy.ts` (ST-LGN01-015-FE-02 to -13, per DR-06) | This epic, story US-LGN01-015 | None; build story 015 first |
| Contract C-LGN01-10 POST /admin/v1/auth/reset-requests (path suggested) (built in story 010) | This epic | Mocked answers of the contract in the Playwright tests; the real call when the story is built |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 0 | `ST-LGN01-020-FE-06` | All cases of section 2, as failing tests (S cases as placeholders) | Closes last; written first |
| 1 | `ST-LGN01-020-FE-07` | UX-LGN-01-forgot-password | forgot-password.ux.spec.ts |
| 2 | `ST-LGN01-020-FE-03` | Unit test of the card; TC-LGN01-020-J01 | resetRequestSchema.parse |
| 3 | `ST-LGN01-020-FE-05` | Unit test of the card; TC-LGN01-020-J01 | authService.requestReset |
| 4 | `ST-LGN01-020-FE-04` | Unit test of the card; TC-LGN01-020-J01, TC-LGN01-020-S01 | useResetRequest.submit |
| 5 | `ST-LGN01-020-FE-02` | Unit test of the card; TC-LGN01-020-J01, TC-LGN01-020-J02, TC-LGN01-020-S01 | ForgotPasswordPage.render ... |
| 6 | `ST-LGN01-020-FE-01` | Unit test of the card; TC-LGN01-020-J01 | page.default |

## 5. The sub-tasks

Each card has the rows: Relative size, Files, Classes and methods, What to do, Depends on, Test first, Pseudo-code, OWASP (only where the LLD control table gives the card a control), HF reference, Done when, Prevention checks. Cards follow the LLD order.

### ST-LGN01-020-FE-01 page.default

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/app/(public)/forgot-password/page.tsx` : New (address Suggested) |
| Classes and methods | page: default export renders ForgotPasswordPage |
| What to do | Add the route page file: it only renders the component named (default export). No logic in the page file. |
| Depends on | ST-LGN01-020-FE-02 (ForgotPasswordPage) |
| Test first | Write first: unit test beside the code: `frontend/src/app/(public)/forgot-password/page.test.tsx` (G7); test cases it helps pass: TC-LGN01-020-J01, TC-LGN01-020-E01; the API or journey cases are in the test-pack card ST-LGN01-020-FE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10, file table row ST-LGN01-020-FE-01 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): forgot-password; this card draws or serves: page; UX test ids: UX-LGN-01-forgot-password |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-020-FE-02 ForgotPasswordPage.render ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/auth/components/ForgotPasswordPage/ForgotPasswordPage.tsx` : New (named in the epic) |
| Classes and methods | ForgotPasswordPage: render, onSubmit, onBack |
| What to do | Write the component named with the methods listed. Texts come from AUTH_TEXT (HF wording); no inline strings; markup typed by the user is shown as text. |
| Depends on | ST-LGN01-020-FE-03 (resetRequestSchema); ST-LGN01-020-FE-04 (useResetRequest); ST-LGN01-015-FE-06 (Button); ST-LGN01-015-FE-07 (Input); ST-LGN01-015-FE-08 (Card); ST-LGN01-015-FE-09 (Alert); ST-LGN01-015-FE-10 (PublicShell) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/components/ForgotPasswordPage/ForgotPasswordPage.test.tsx` (G7); test cases it helps pass: TC-LGN01-020-J01, TC-LGN01-020-E01, TC-LGN01-020-J02, TC-LGN01-020-E02, TC-LGN01-020-S01; the API or journey cases are in the test-pack card ST-LGN01-020-FE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10, file table row ST-LGN01-020-FE-02 (no steps table for this item; the 'Classes and methods' text is the brief) |
| OWASP | A07 · AC-SEC-LGN-01-03 · The reset page shows the standard limit message and never says whether the account exists |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): forgot-password; this card draws or serves: ForgotPasswordPage; UX test ids: UX-LGN-01-forgot-password |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the security test TC-LGN01-020-S01 of `AC-SEC-LGN-01-03` passes, and `@owasp A07 AC-SEC-LGN-01-03` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Credential question: the form carries a username (the e-mail address of the account), so method=post and no value in the address; markup test in forgot-password.spec.ts (TC-LGN01-020-E01). Not applicable: rollback, date rule. |

### ST-LGN01-020-FE-03 resetRequestSchema.parse

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/auth/schemas/resetRequestSchema.ts` : New |
| Classes and methods | resetRequestSchema: parse |
| What to do | Write the schema named (zod). It checks the same rules as the server, which checks again.<br>Your part of the steps (LLD S10, 'Steps: Front-end handling of forgot password and session end (US-LGN01-020, 021)'):<br>1. Request: check the username, send it, show 'the approver was asked' for every answer; 429 shows the standard limit message. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/schemas/resetRequestSchema.test.ts` (G7); test cases it helps pass: TC-LGN01-020-J01, TC-LGN01-020-E01; the API or journey cases are in the test-pack card ST-LGN01-020-FE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10, table 'Steps: Front-end handling of forgot password and session end (US-LGN01-020, 021)' |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): forgot-password; not a screen block; it supports the states (resetRequestSchema); UX test ids: UX-LGN-01-forgot-password |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-020-FE-04 useResetRequest.submit

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/auth/hooks/useResetRequest.ts` : New |
| Classes and methods | useResetRequest: submit (same confirmation for every username) |
| What to do | Write the hook named. It calls the service, keeps state in the component only, and never writes a password, code or secret to storage or the address.<br>Your part of the steps (LLD S10, 'Steps: Front-end handling of forgot password and session end (US-LGN01-020, 021)'):<br>1. Request: check the username, send it, show 'the approver was asked' for every answer; 429 shows the standard limit message.<br>Rules from the LLD: same confirmation for every username. |
| Depends on | ST-LGN01-020-FE-03 (resetRequestSchema); ST-LGN01-020-FE-05 (authService) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/hooks/useResetRequest.test.ts` (G7); test cases it helps pass: TC-LGN01-020-J01, TC-LGN01-020-E01, TC-LGN01-020-S01; the API or journey cases are in the test-pack card ST-LGN01-020-FE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10, table 'Steps: Front-end handling of forgot password and session end (US-LGN01-020, 021)' |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): forgot-password; not a screen block; it supports the states (useResetRequest); UX test ids: UX-LGN-01-forgot-password |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-020-FE-05 authService.requestReset

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/auth/services/auth.service.ts` : Extend (same file) |
| Classes and methods | authService: requestReset |
| What to do | Write the service function(s) named. Each one calls apiClient for its contract; no logic. |
| Depends on | ST-LGN01-015-FE-11 (apiClient); ST-LGN01-015-FE-19 (authService); console base of ST-LGN01-015 (api client, address map, PublicShell, ui kit) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/services/auth.service.test.ts` (G7); test cases it helps pass: TC-LGN01-020-J01, TC-LGN01-020-E01; the API or journey cases are in the test-pack card ST-LGN01-020-FE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10, file table row ST-LGN01-020-FE-05 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): forgot-password; not a screen block; it supports the states (authService); UX test ids: UX-LGN-01-forgot-password |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-020-FE-06 forgot-password.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/forgot-password.spec.ts` : New |
| Classes and methods | empty username, same confirmation for known and unknown, limit message, I cannot use my app opens it |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: empty username; same confirmation for known and unknown; limit message; I cannot use my app opens it.<br>Security tests: S01 (`test_ac_sec_lgn_01_03`). Each is written first as a placeholder from the criterion's Given / When / Then, runs in the security suite and saves under `.../test-results/security/`. |
| Depends on | No other card of this epic |
| Test first | All cases of the story, in file `frontend/tests/e2e/forgot-password.spec.ts`: TC-LGN01-020-J01, TC-LGN01-020-E01, TC-LGN01-020-J02, TC-LGN01-020-E02, TC-LGN01-020-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10, file table row ST-LGN01-020-FE-06 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): forgot-password; this card tests the screen journey; UX test ids: UX-LGN-01-forgot-password |
| Done when | Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-020-FE-07 forgot-password.ux.spec.ts

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/tests/ux/forgot-password.ux.spec.ts` : New |
| Classes and methods | UX-LGN-01-forgot-password |
| What to do | Write the UX state test(s) UX-LGN-01-forgot-password: open the HF page state beside the built page and compare the computed styles, positions and wording. It owns the UX spec of the story. Record any accepted difference. |
| Depends on | No other card of this epic |
| Test first | UX-LGN-01-forgot-password (the UX spec; write it before the screen cards are closed). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10, file table row ST-LGN01-020-FE-07 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): forgot-password; this card owns the UX spec for the states; UX test ids: UX-LGN-01-forgot-password |
| Done when | The UX test of each state passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-LGN01-020-FE-01` | AC-LGN-01-16 | TC-LGN01-020-J01 | `frontend/src/app/(public)/forgot-password/page.tsx` | LLD S10 |
| `ST-LGN01-020-FE-02` | AC-LGN-01-16, AC-LGN-01-17, AC-SEC-LGN-01-03 | TC-LGN01-020-J01, TC-LGN01-020-J02, TC-LGN01-020-S01 | `frontend/src/features/auth/components/ForgotPasswordPage/ForgotPasswordPage.tsx` | LLD S10 |
| `ST-LGN01-020-FE-03` | AC-LGN-01-16 | TC-LGN01-020-J01 | `frontend/src/features/auth/schemas/resetRequestSchema.ts` | LLD S10 |
| `ST-LGN01-020-FE-04` | AC-LGN-01-16, AC-SEC-LGN-01-03 | TC-LGN01-020-J01, TC-LGN01-020-S01 | `frontend/src/features/auth/hooks/useResetRequest.ts` | LLD S10 |
| `ST-LGN01-020-FE-05` | AC-LGN-01-16 | TC-LGN01-020-J01 | `frontend/src/features/auth/services/auth.service.ts` | LLD S10 |
| `ST-LGN01-020-FE-06` | all | all | `frontend/tests/e2e/forgot-password.spec.ts` | LLD S10 |
| `ST-LGN01-020-FE-07` | supports AC-LGN-01-16 | supporting | `frontend/tests/ux/forgot-password.ux.spec.ts` | LLD S10 |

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
| 1 | TBD-LGN01-05: Reset of password, app or both | {blue}`kind` accepted and recorded; page shows password wording{/blue} | Open |
| 2 | TBD-LGN01-06: Where the Approve action lives | {blue}C-LGN01-11 and the list reader built here; chain tests call it directly{/blue} | Open |
| 3 | DR-07: the page asks for a password reset only; the app reset (kind) choice is Suggested. | {blue}As TBD-LGN01-05{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-task cards (pass 1; pseudo-code not yet written) | Deepmindz |
