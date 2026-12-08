# Sub-tasks US-LGN01-019 Person registers the authenticator app on the second-factor set-up page (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose and status

One card per sub-task id that the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids are fixed by the LLD and are not changed here. Hours are shared out at sprint planning, never here.

| Item | Value |
|---|---|
| Story | US-LGN01-019 Person registers the authenticator app on the second-factor set-up page (FE) |
| Epic | EPIC-LGN-01 Administrator sign-in and recovery |
| Built from | Story set v0.1 (`stories.json`), LLD EPIC-LGN-01 v0.1 (slice S9), decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where it differs from the LLD) |
| Sub-task count | 8 |
| Criteria | 2 (1 security) |
| Story size (from the story) | Medium |
| Pseudo-code | Not yet written (pass 2). Each card names the LLD table its steps come from. |
| Version | v0.1, 5 December 2026 |
| Status | Draft for review |

## 2. Acceptance criteria and tests

Test case ids use the form `TC-LGN01-019-<letter><nn>`. Letters for this story: J = Unit test (Vitest, beside the code); E = Journey test (Playwright); S = security test (one per security criterion, in the security suite). Security criteria are counted separately.

| Criterion | Epic criterion | What it says | Test case(s) | Test name or file | Sub-tasks that make it pass |
|---|---|---|---|---|---|
| AC-US-LGN01-019-01 | AC-LGN-01-15 | Given the first-time second-factor set-up page, when the person enters the first six-digit code from the app, then only a correct code completes set-up and signs them in; a wrong code keeps them on the page with the wrong-code message. | TC-LGN01-019-J01 (J); TC-LGN01-019-E01 (E) | J: unit tests of `page`, `SecondFactorSetupPage`, `SecretShownOnce`, `QrCodeImage`, `useMfaSetup`, `authService`; E: second-factor-setup.spec.ts: right first code signs in, wrong code stays | `ST-LGN01-019-FE-01`, `ST-LGN01-019-FE-02`, `ST-LGN01-019-FE-03`, `ST-LGN01-019-FE-04`, `ST-LGN01-019-FE-05`, `ST-LGN01-019-FE-06`, `ST-LGN01-019-FE-07` (test pack) |
| AC-US-LGN01-019-02 | AC-SEC-LGN-01-14 | Given a second-factor secret, when the page is shown, then the secret appears only on this set-up page, is not placed in the address or kept by the browser, and is gone after the page is left. | TC-LGN01-019-S01 (S) | `test_ac_sec_lgn_01_14` in `frontend/tests/e2e (security case, S-FE)`; also: second-factor-setup.spec.ts: secret shown once, reload gives a new secret | `ST-LGN01-019-FE-02`, `ST-LGN01-019-FE-03`, `ST-LGN01-019-FE-04`, `ST-LGN01-019-FE-05`, `ST-LGN01-019-FE-07` (test pack) |

The test-pack card of this story is `ST-LGN01-019-FE-07`. It is not done last: every other card starts by writing its own tests from it.

## 3. What must exist first

No foundation sub-tasks `ST-LGN01-000-..` are reserved in the LLD (section 6.0 lists no ids). What the cards of this story need that is not built by this story:

| Needs | Owner | Stand-in until it exists |
|---|---|---|
| `SecretShownOnce` (called, not rebuilt) | EPIC-SEC-01 | Plain fake in `tests/` with the same method names (LLD 6.0) |
| Console base: stylesheets, ui pieces, `PublicShell`, `apiClient`, address map, session store, `proxy.ts` (ST-LGN01-015-FE-02 to -13, per DR-06) | This epic, story US-LGN01-015 | None; build story 015 first |
| Contract C-LGN01-08 POST /admin/v1/auth/mfa/setup (path suggested) (built in story 009) | This epic | Mocked answers of the contract in the Playwright tests; the real call when the story is built |
| Contract C-LGN01-09 POST /admin/v1/auth/mfa/register (path suggested) (built in story 009) | This epic | Mocked answers of the contract in the Playwright tests; the real call when the story is built |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 0 | `ST-LGN01-019-FE-07` | All cases of section 2, as failing tests (S cases as placeholders) | Closes last; written first |
| 1 | `ST-LGN01-019-FE-08` | UX-LGN-01-first-time-second-factor-set-up | second-factor-setup.ux.spec.ts |
| 2 | `ST-LGN01-019-FE-03` | Unit test of the card; TC-LGN01-019-J01, TC-LGN01-019-S01 | SecretShownOnce.render |
| 3 | `ST-LGN01-019-FE-06` | Unit test of the card; TC-LGN01-019-J01 | authService.startMfaSetup ... |
| 4 | `ST-LGN01-019-FE-05` | Unit test of the card; TC-LGN01-019-J01, TC-LGN01-019-S01 | useMfaSetup.start ... |
| 5 | `ST-LGN01-019-FE-02` | Unit test of the card; TC-LGN01-019-J01, TC-LGN01-019-S01 | SecondFactorSetupPage.render ... |
| 6 | `ST-LGN01-019-FE-04` | Unit test of the card; TC-LGN01-019-J01, TC-LGN01-019-S01 | QrCodeImage.render |
| 7 | `ST-LGN01-019-FE-01` | Unit test of the card; TC-LGN01-019-J01 | page.default |

## 5. The sub-tasks

Each card has the rows: Relative size, Files, Classes and methods, What to do, Depends on, Test first, Pseudo-code, OWASP (only where the LLD control table gives the card a control), HF reference, Done when, Prevention checks. Cards follow the LLD order.

### ST-LGN01-019-FE-01 page.default

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/app/(public)/second-factor-setup/page.tsx` : New (address Suggested) |
| Classes and methods | page: default export renders SecondFactorSetupPage |
| What to do | Add the route page file: it only renders the component named (default export). No logic in the page file. |
| Depends on | ST-LGN01-019-FE-02 (SecondFactorSetupPage); ST-LGN01-019-FE-04 (QrCodeImage) |
| Test first | Write first: unit test beside the code: `frontend/src/app/(public)/second-factor-setup/page.test.tsx` (G7); test cases it helps pass: TC-LGN01-019-J01, TC-LGN01-019-E01; the API or journey cases are in the test-pack card ST-LGN01-019-FE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9, file table row ST-LGN01-019-FE-01 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): first-time-second-factor-set-up; this card draws or serves: page; UX test ids: UX-LGN-01-first-time-second-factor-set-up |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-019-FE-02 SecondFactorSetupPage.render ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/auth/components/SecondFactorSetupPage/SecondFactorSetupPage.tsx` : New (named in the epic) |
| Classes and methods | SecondFactorSetupPage: render, onConfirm |
| What to do | Write the component named with the methods listed. Texts come from AUTH_TEXT (HF wording); no inline strings; markup typed by the user is shown as text.<br>Your part of the steps (LLD S9, 'Steps: Front-end handling of set-password and set-up (US-LGN01-018, 019)'):<br>5. Confirm with the first code; a wrong code keeps the person on the page; success goes to the landing page. |
| Depends on | ST-LGN01-019-FE-05 (useMfaSetup); ST-LGN01-015-FE-06 (Button); ST-LGN01-015-FE-07 (Input); ST-LGN01-015-FE-08 (Card); ST-LGN01-015-FE-09 (Alert); ST-LGN01-015-FE-10 (PublicShell); platform: Reuse SecretShownOnce (EPIC-SEC-01) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/components/SecondFactorSetupPage/SecondFactorSetupPage.test.tsx` (G7); test cases it helps pass: TC-LGN01-019-J01, TC-LGN01-019-E01, TC-LGN01-019-S01; the API or journey cases are in the test-pack card ST-LGN01-019-FE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9, table 'Steps: Front-end handling of set-password and set-up (US-LGN01-018, 019)' |
| OWASP | A02 · AC-SEC-LGN-01-14 · The set-up page shows the secret only on that page; it is not kept in storage or address and is gone when the page is left |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): first-time-second-factor-set-up; this card draws or serves: SecondFactorSetupPage; UX test ids: UX-LGN-01-first-time-second-factor-set-up |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the security test TC-LGN01-019-S01 of `AC-SEC-LGN-01-14` passes, and `@owasp A02 AC-SEC-LGN-01-14` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Credential question: the form carries a six-digit code and the page shows a secret, so method=post and nothing in the address or storage; markup test in second-factor-setup.spec.ts (TC-LGN01-019-E01, S01). Not applicable: rollback, date rule. |

### ST-LGN01-019-FE-03 SecretShownOnce.render

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/components/console/SecretShownOnce/SecretShownOnce.tsx` : Reuse (EPIC-SEC-01) - stand-in below |
| Classes and methods | SecretShownOnce: render (if not yet built, a minimal version is made here and handed to SEC-01) |
| What to do | Do not rebuild `SecretShownOnce`. Call the EPIC-SEC-01 class from the flow and write the test that proves the behaviour this story needs from it. Until it exists, use the plain fake in `tests/` with the same method names (LLD 6.0); the flow code does not change when the real class arrives.<br>Your part of the steps (LLD S9, 'Steps: Front-end handling of set-password and set-up (US-LGN01-018, 019)'):<br>4. Set-up: fetch the secret once and show it as text and as a QR code; keep it only in the page.<br>Rules from the LLD: if not yet built, a minimal version is made here and handed to SEC-01. |
| Depends on | No other card of this epic; Reuse SecretShownOnce (EPIC-SEC-01), or its fake in tests/ until it exists |
| Test first | Write first: the call test in `frontend/src/components/console/SecretShownOnce/SecretShownOnce.test.tsx` (a test of the behaviour this story needs from the platform class); test cases it helps pass: TC-LGN01-019-J01, TC-LGN01-019-E01, TC-LGN01-019-S01; the API or journey cases are in the test-pack card ST-LGN01-019-FE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9, table 'Steps: Front-end handling of set-password and set-up (US-LGN01-018, 019)' |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): first-time-second-factor-set-up; this card draws or serves: SecretShownOnce; UX test ids: UX-LGN-01-first-time-second-factor-set-up |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-019-FE-04 QrCodeImage.render

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/auth/components/QrCodeImage/QrCodeImage.tsx` : New (Suggested) |
| Classes and methods | QrCodeImage: render (drawn in the browser from the otpauth address; no outside QR service) |
| What to do | Write the component named with the methods listed. Texts come from AUTH_TEXT (HF wording); no inline strings; markup typed by the user is shown as text.<br>Your part of the steps (LLD S9, 'Steps: Front-end handling of set-password and set-up (US-LGN01-018, 019)'):<br>4. Set-up: fetch the secret once and show it as text and as a QR code; keep it only in the page.<br>Rules from the LLD: drawn in the browser from the otpauth address; no outside QR service. |
| Depends on | ST-LGN01-019-FE-05 (useMfaSetup); ST-LGN01-015-FE-06 (Button); ST-LGN01-015-FE-07 (Input); ST-LGN01-015-FE-08 (Card); ST-LGN01-015-FE-09 (Alert); ST-LGN01-015-FE-10 (PublicShell) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/components/QrCodeImage/QrCodeImage.test.tsx` (G7); test cases it helps pass: TC-LGN01-019-J01, TC-LGN01-019-E01, TC-LGN01-019-S01; the API or journey cases are in the test-pack card ST-LGN01-019-FE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9, table 'Steps: Front-end handling of set-password and set-up (US-LGN01-018, 019)' |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): first-time-second-factor-set-up; this card draws or serves: QrCodeImage; UX test ids: UX-LGN-01-first-time-second-factor-set-up |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-019-FE-05 useMfaSetup.start ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/auth/hooks/useMfaSetup.ts` : New |
| Classes and methods | useMfaSetup: start, confirm (secret kept in component state only, never in storage or address) |
| What to do | Write the hook named. It calls the service, keeps state in the component only, and never writes a password, code or secret to storage or the address.<br>Your part of the steps (LLD S9, 'Steps: Front-end handling of set-password and set-up (US-LGN01-018, 019)'):<br>4. Set-up: fetch the secret once and show it as text and as a QR code; keep it only in the page.<br>5. Confirm with the first code; a wrong code keeps the person on the page; success goes to the landing page.<br>Rules from the LLD: secret kept in component state only, never in storage or address. |
| Depends on | ST-LGN01-019-FE-06 (authService) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/hooks/useMfaSetup.test.ts` (G7); test cases it helps pass: TC-LGN01-019-J01, TC-LGN01-019-E01, TC-LGN01-019-S01; the API or journey cases are in the test-pack card ST-LGN01-019-FE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9, table 'Steps: Front-end handling of set-password and set-up (US-LGN01-018, 019)' |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): first-time-second-factor-set-up; not a screen block; it supports the states (useMfaSetup); UX test ids: UX-LGN-01-first-time-second-factor-set-up |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-019-FE-06 authService.startMfaSetup ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/auth/services/auth.service.ts` : Extend (same file) |
| Classes and methods | authService: startMfaSetup, registerMfa |
| What to do | Write the service function(s) named. Each one calls apiClient for its contract; no logic. |
| Depends on | ST-LGN01-015-FE-11 (apiClient); ST-LGN01-015-FE-19 (authService); console base of ST-LGN01-015 (api client, address map, PublicShell, ui kit) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/services/auth.service.test.ts` (G7); test cases it helps pass: TC-LGN01-019-J01, TC-LGN01-019-E01; the API or journey cases are in the test-pack card ST-LGN01-019-FE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9, file table row ST-LGN01-019-FE-06 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): first-time-second-factor-set-up; not a screen block; it supports the states (authService); UX test ids: UX-LGN-01-first-time-second-factor-set-up |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-019-FE-07 second-factor-setup.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/second-factor-setup.spec.ts` : New |
| Classes and methods | secret shown once, right first code signs in, wrong code stays, reload gives a new secret |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: secret shown once; right first code signs in; wrong code stays; reload gives a new secret.<br>Security tests: S01 (`test_ac_sec_lgn_01_14`). Each is written first as a placeholder from the criterion's Given / When / Then, runs in the security suite and saves under `.../test-results/security/`. |
| Depends on | No other card of this epic |
| Test first | All cases of the story, in file `frontend/tests/e2e/second-factor-setup.spec.ts`: TC-LGN01-019-J01, TC-LGN01-019-E01, TC-LGN01-019-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9, file table row ST-LGN01-019-FE-07 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): first-time-second-factor-set-up; this card tests the screen journey; UX test ids: UX-LGN-01-first-time-second-factor-set-up |
| Done when | Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-019-FE-08 second-factor-setup.ux.spec.ts

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/tests/ux/second-factor-setup.ux.spec.ts` : New |
| Classes and methods | UX-LGN-01-first-time-second-factor-set-up |
| What to do | Write the UX state test(s) UX-LGN-01-first-time-second-factor-set-up: open the HF page state beside the built page and compare the computed styles, positions and wording. It owns the UX spec of the story. Record any accepted difference. |
| Depends on | No other card of this epic |
| Test first | UX-LGN-01-first-time-second-factor-set-up (the UX spec; write it before the screen cards are closed). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9, file table row ST-LGN01-019-FE-08 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): first-time-second-factor-set-up; this card owns the UX spec for the states; UX test ids: UX-LGN-01-first-time-second-factor-set-up |
| Done when | The UX test of each state passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-LGN01-019-FE-01` | AC-LGN-01-15 | TC-LGN01-019-J01 | `frontend/src/app/(public)/second-factor-setup/page.tsx` | LLD S9 |
| `ST-LGN01-019-FE-02` | AC-LGN-01-15, AC-SEC-LGN-01-14 | TC-LGN01-019-J01, TC-LGN01-019-S01 | `frontend/src/features/auth/components/SecondFactorSetupPage/SecondFactorSetupPage.tsx` | LLD S9 |
| `ST-LGN01-019-FE-03` | AC-LGN-01-15, AC-SEC-LGN-01-14 | TC-LGN01-019-J01, TC-LGN01-019-S01 | `frontend/src/components/console/SecretShownOnce/SecretShownOnce.tsx` | LLD S9 |
| `ST-LGN01-019-FE-04` | AC-LGN-01-15, AC-SEC-LGN-01-14 | TC-LGN01-019-J01, TC-LGN01-019-S01 | `frontend/src/features/auth/components/QrCodeImage/QrCodeImage.tsx` | LLD S9 |
| `ST-LGN01-019-FE-05` | AC-LGN-01-15, AC-SEC-LGN-01-14 | TC-LGN01-019-J01, TC-LGN01-019-S01 | `frontend/src/features/auth/hooks/useMfaSetup.ts` | LLD S9 |
| `ST-LGN01-019-FE-06` | AC-LGN-01-15 | TC-LGN01-019-J01 | `frontend/src/features/auth/services/auth.service.ts` | LLD S9 |
| `ST-LGN01-019-FE-07` | all | all | `frontend/tests/e2e/second-factor-setup.spec.ts` | LLD S9 |
| `ST-LGN01-019-FE-08` | supports AC-LGN-01-15 | supporting | `frontend/tests/ux/second-factor-setup.ux.spec.ts` | LLD S9 |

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
| 1 | TBD-LGN01-13: QR code and what happens to the old secret | {blue}QR drawn in the browser; the new registration ends the old app{/blue} | Open |
| 2 | DR-06 and DR-10: SecretShownOnce is EPIC-SEC-01's; a minimal stand-in is made here until it exists. | {blue}Hand the stand-in over{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-task cards (pass 1; pseudo-code not yet written) | Deepmindz |
