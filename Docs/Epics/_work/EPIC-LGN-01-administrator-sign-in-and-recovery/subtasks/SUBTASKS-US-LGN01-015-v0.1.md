# Sub-tasks US-LGN01-015 Administrator enters username and password on the sign-in page (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose and status

One card per sub-task id that the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids are fixed by the LLD and are not changed here. Hours are shared out at sprint planning, never here.

| Item | Value |
|---|---|
| Story | US-LGN01-015 Administrator enters username and password on the sign-in page (FE) |
| Epic | EPIC-LGN-01 Administrator sign-in and recovery |
| Built from | Story set v0.1 (`stories.json`), LLD EPIC-LGN-01 v0.1 (slice S7), decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where it differs from the LLD) |
| Sub-task count | 24 |
| Criteria | 5 (2 security) |
| Story size (from the story) | Medium |
| Pseudo-code | Not yet written (pass 2). Each card names the LLD table its steps come from. |
| Version | v0.1, 5 December 2026 |
| Status | Draft for review |

## 2. Acceptance criteria and tests

Test case ids use the form `TC-LGN01-015-<letter><nn>`. Letters for this story: J = Unit test (Vitest, beside the code); E = Journey test (Playwright); S = security test (one per security criterion, in the security suite). Security criteria are counted separately.

| Criterion | Epic criterion | What it says | Test case(s) | Test name or file | Sub-tasks that make it pass |
|---|---|---|---|---|---|
| AC-US-LGN01-015-01 | AC-LGN-01-02 | Given the sign-in page, when the username or the password is empty and Continue is pressed, then the page does not go to step 2 and marks the empty field as required. | TC-LGN01-015-J01 (J); TC-LGN01-015-E01 (E) | J: unit tests of `LoginRoute`, `SignInPage`, `signInSchema`, `useSignIn`, `authService`, `exports`; E: sign-in.spec.ts: empty fields | `ST-LGN01-015-FE-14`, `ST-LGN01-015-FE-15`, `ST-LGN01-015-FE-17`, `ST-LGN01-015-FE-18`, `ST-LGN01-015-FE-19`, `ST-LGN01-015-FE-20`, `ST-LGN01-015-FE-22`, `ST-LGN01-015-FE-23` (test pack) |
| AC-US-LGN01-015-02 | AC-LGN-01-03 | Given a wrong username or a wrong password, when Continue is pressed, then the page shows one message, 'The username or password is not right', that does not say which one was wrong, together with the attempts left before the lock (decision L-D2). | TC-LGN01-015-J02 (J); TC-LGN01-015-E02 (E) | J: unit tests of `LoginRoute`, `SignInPage`, `AttemptsLeftNotice`, `useSignIn`, `authService`, `AUTH_TEXT`; E: sign-in.spec.ts: wrong pair | `ST-LGN01-015-FE-14`, `ST-LGN01-015-FE-15`, `ST-LGN01-015-FE-16`, `ST-LGN01-015-FE-18`, `ST-LGN01-015-FE-19`, `ST-LGN01-015-FE-20`, `ST-LGN01-015-FE-21`, `ST-LGN01-015-FE-23` (test pack) |
| {blue}AC-US-LGN01-015-03{/blue} | AC-LGN-01-20 | {blue}Given the review page of the mock-up, when the product is built, then the Demo accounts panel and the demo codes do not exist on the sign-in page.{/blue} | TC-LGN01-015-J03 (J); TC-LGN01-015-E03 (E) | J: unit tests of `page`, `PublicLayout`, `ROUTES`, `Button`, `Input`, `Card`, `Alert`, `PublicShell`, `apiClient`, `sessionStore`, `proxy`, `AUTH_TEXT`; E: sign-in.spec.ts: no demo panel | `ST-LGN01-015-FE-01`, `ST-LGN01-015-FE-02`, `ST-LGN01-015-FE-03`, `ST-LGN01-015-FE-04`, `ST-LGN01-015-FE-05`, `ST-LGN01-015-FE-06`, `ST-LGN01-015-FE-07`, `ST-LGN01-015-FE-08`, `ST-LGN01-015-FE-09`, `ST-LGN01-015-FE-10`, `ST-LGN01-015-FE-11`, `ST-LGN01-015-FE-12`, `ST-LGN01-015-FE-13`, `ST-LGN01-015-FE-21`, `ST-LGN01-015-FE-23` (test pack) |
| AC-US-LGN01-015-04 | AC-SEC-LGN-01-02 | Given a username that does not exist and a username that exists with a wrong password, when each is submitted, then the page shows the same text and the same layout, and the attempts-left figure does not reveal whether the account exists. | TC-LGN01-015-S01 (S) | `test_ac_sec_lgn_01_02` in `frontend/tests/e2e (security case, S-FE)`; also: sign-in.spec.ts: same text for unknown user, rate limit | `ST-LGN01-015-FE-15`, `ST-LGN01-015-FE-16`, `ST-LGN01-015-FE-21`, `ST-LGN01-015-FE-23` (test pack) |
| AC-US-LGN01-015-05 | AC-SEC-LGN-01-13 | Given a username or password with markup or quote characters, when it is typed and sent, then the page sends it as plain text, shows a server refusal naming the field, and markup stays plain text everywhere it is shown. | TC-LGN01-015-S02 (S) | `test_ac_sec_lgn_01_13` in `frontend/tests/e2e (security case, S-FE)`; also: sign-in.spec.ts: markup stays text | `ST-LGN01-015-FE-17`, `ST-LGN01-015-FE-18`, `ST-LGN01-015-FE-19`, `ST-LGN01-015-FE-23` (test pack) |

The test-pack card of this story is `ST-LGN01-015-FE-23`. It is not done last: every other card starts by writing its own tests from it.

## 3. What must exist first

No foundation sub-tasks `ST-LGN01-000-..` are reserved in the LLD (section 6.0 lists no ids). What the cards of this story need that is not built by this story:

| Needs | Owner | Stand-in until it exists |
|---|---|---|
| Backend contract C-LGN01-01 and C-LGN01-02 (stories 001, 002) | This epic | Mock responses of the contract in the Playwright tests |
| Landing pages Platform Overview and Tenant Dashboard | EPIC-PLT-03, EPIC-TEN-01 | Two placeholder pages at the landing addresses (LLD 6.0) |
| Contract C-LGN01-01 POST /admin/v1/auth/login (built in story 001) | This epic | Mocked answers of the contract in the Playwright tests; the real call when the story is built |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 0 | `ST-LGN01-015-FE-23` | All cases of section 2, as failing tests (S cases as placeholders) | Closes last; written first |
| 1 | `ST-LGN01-015-FE-24` | UX-LGN-01-main, UX-LGN-01-sign-in-error | sign-in.ux.spec.ts |
| 2 | `ST-LGN01-015-FE-20` | Unit test of the card; TC-LGN01-015-J01, TC-LGN01-015-J02 | auth.types.ts |
| 3 | `ST-LGN01-015-FE-03` | Unit test of the card; TC-LGN01-015-J03 | ROUTES.login ... |
| 4 | `ST-LGN01-015-FE-21` | Unit test of the card; TC-LGN01-015-J02, TC-LGN01-015-J03, TC-LGN01-015-S01 | AUTH_TEXT.HF |
| 5 | `ST-LGN01-015-FE-04` | Unit test of the card; TC-LGN01-015-J03 | hf-tokens.css |
| 6 | `ST-LGN01-015-FE-05` | Unit test of the card; TC-LGN01-015-J03 | hf-ui.css |
| 7 | `ST-LGN01-015-FE-17` | Unit test of the card; TC-LGN01-015-J01, TC-LGN01-015-S02 | signInSchema.parse |
| 8 | `ST-LGN01-015-FE-11` | Unit test of the card; TC-LGN01-015-J03 | apiClient.request ... |
| 9 | `ST-LGN01-015-FE-12` | Unit test of the card; TC-LGN01-015-J03 | sessionStore.setRole ... |
| 10 | `ST-LGN01-015-FE-06` | Unit test of the card; TC-LGN01-015-J03 | Button.render |
| 11 | `ST-LGN01-015-FE-07` | Unit test of the card; TC-LGN01-015-J03 | Input.render |
| 12 | `ST-LGN01-015-FE-08` | Unit test of the card; TC-LGN01-015-J03 | Card.render |
| 13 | `ST-LGN01-015-FE-09` | Unit test of the card; TC-LGN01-015-J03 | Alert.render |
| 14 | `ST-LGN01-015-FE-10` | Unit test of the card; TC-LGN01-015-J03 | PublicShell.render |
| 15 | `ST-LGN01-015-FE-02` | Unit test of the card; TC-LGN01-015-J03 | PublicLayout.render |
| 16 | `ST-LGN01-015-FE-19` | Unit test of the card; TC-LGN01-015-J01, TC-LGN01-015-J02, TC-LGN01-015-S02 | authService.login |
| 17 | `ST-LGN01-015-FE-18` | Unit test of the card; TC-LGN01-015-J01, TC-LGN01-015-J02, TC-LGN01-015-S02 | useSignIn.submit |
| 18 | `ST-LGN01-015-FE-14` | Unit test of the card; TC-LGN01-015-J01, TC-LGN01-015-J02 | LoginRoute.render ... |
| 19 | `ST-LGN01-015-FE-15` | Unit test of the card; TC-LGN01-015-J01, TC-LGN01-015-J02, TC-LGN01-015-S01 | SignInPage.render ... |
| 20 | `ST-LGN01-015-FE-16` | Unit test of the card; TC-LGN01-015-J02, TC-LGN01-015-S01 | AttemptsLeftNotice.render |
| 21 | `ST-LGN01-015-FE-01` | Unit test of the card; TC-LGN01-015-J03 | page.default |
| 22 | `ST-LGN01-015-FE-13` | Unit test of the card; TC-LGN01-015-J03 | proxy.proxy ... |
| 23 | `ST-LGN01-015-FE-22` | Unit test of the card; TC-LGN01-015-J01 | exports.LoginRoute ... |

## 5. The sub-tasks

Each card has the rows: Relative size, Files, Classes and methods, What to do, Depends on, Test first, Pseudo-code, OWASP (only where the LLD control table gives the card a control), HF reference, Done when, Prevention checks. Cards follow the LLD order.

### ST-LGN01-015-FE-01 page.default

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/app/(public)/login/page.tsx` : New (named in structure 2.2) |
| Classes and methods | page: default export renders LoginRoute |
| What to do | Add the route page file: it only renders the component named (default export). No logic in the page file. |
| Depends on | ST-LGN01-015-FE-14 (LoginRoute); ST-LGN01-015-FE-15 (SignInPage); ST-LGN01-015-FE-16 (AttemptsLeftNotice) |
| Test first | Write first: unit test beside the code: `frontend/src/app/(public)/login/page.test.tsx` (G7); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, file table row ST-LGN01-015-FE-01 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; this card draws or serves: page; UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-015-FE-02 PublicLayout.render

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/app/(public)/layout.tsx` : New |
| Classes and methods | PublicLayout: render (route group `(public)` wraps the pages in PublicShell) |
| What to do | Write the layout of the (public) route group so every page in it is wrapped in PublicShell.<br>Rules from the LLD: route group `(public)` wraps the pages in PublicShell. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `frontend/src/app/(public)/layout.test.tsx` (G7); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, file table row ST-LGN01-015-FE-02 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; not a screen block; it supports the states (PublicLayout); UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-015-FE-03 ROUTES.login ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/constants/addressMap.ts` : New (first front-end epic; PLT-01 and others extend) |
| Classes and methods | ROUTES: login, setPassword, secondFactorSetup, forgotPassword, platformOverview, tenantDashboard (F18: every address in one file) |
| What to do | Write the constants file named; every address or text in one place (no copies in components).<br>Rules from the LLD: F18: every address in one file. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `frontend/src/constants/addressMap.test.ts` (G7); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, file table row ST-LGN01-015-FE-03 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; not a screen block; it supports the states (ROUTES); UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-015-FE-04 hf-tokens.css

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/styles/hf-tokens.css` : New (copy of the HF file) |
| Classes and methods | design tokens of the HF pages (source `docs/HF-Mockups/HighFidelityMockups/01-Login/assets/hf-tokens.css`; the matching `hf-ui.css` is copied the same way) |
| What to do | Copy the HF stylesheet into the front-end styles folder without changing a value. Do not copy hf-shell.js or hf-config.js (demo accounts).<br>Rules from the LLD: source `docs/HF-Mockups/HighFidelityMockups/01-Login/assets/hf-tokens.css`; the matching `hf-ui.css` is copied the same way. |
| Depends on | No other card of this epic |
| Test first | Write first: a Vitest case `frontend/src/styles/hf-styles.test.ts` that compares the copied file with the HF source byte for byte (and finds no demo account or demo code in the styles folder); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the cases are in the test-pack card ST-LGN01-015-FE-23. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, file table row ST-LGN01-015-FE-04 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; this card draws or serves: hf-tokens.css; UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | The file is identical to the HF source and the UX test of the states passes; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-015-FE-05 hf-ui.css

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/styles/hf-ui.css` : New (copy of the HF file) |
| Classes and methods | blocks used here: card, field, input, btn, alert, step |
| What to do | Copy the HF stylesheet into the front-end styles folder without changing a value. Do not copy hf-shell.js or hf-config.js (demo accounts). |
| Depends on | No other card of this epic |
| Test first | Write first: a Vitest case `frontend/src/styles/hf-styles.test.ts` that compares the copied file with the HF source byte for byte (and finds no demo account or demo code in the styles folder); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the cases are in the test-pack card ST-LGN01-015-FE-23. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, file table row ST-LGN01-015-FE-05 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; this card draws or serves: hf-ui.css; UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | The file is identical to the HF source and the UX test of the states passes; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-015-FE-06 Button.render

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/components/ui/Button/Button.tsx` : New (shared ui) |
| Classes and methods | Button: render |
| What to do | Write the shared ui piece named; props typed, no inline style that the HF stylesheet already gives. Later screens reuse it. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `frontend/src/components/ui/Button/Button.test.tsx` (G7); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, file table row ST-LGN01-015-FE-06 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; this card draws or serves: Button; UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-015-FE-07 Input.render

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/components/ui/Input/Input.tsx` : New (shared ui) |
| Classes and methods | Input: render |
| What to do | Write the shared ui piece named; props typed, no inline style that the HF stylesheet already gives. Later screens reuse it. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `frontend/src/components/ui/Input/Input.test.tsx` (G7); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, file table row ST-LGN01-015-FE-07 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; this card draws or serves: Input; UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-015-FE-08 Card.render

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/components/ui/Card/Card.tsx` : New (shared ui) |
| Classes and methods | Card: render |
| What to do | Write the shared ui piece named; props typed, no inline style that the HF stylesheet already gives. Later screens reuse it. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `frontend/src/components/ui/Card/Card.test.tsx` (G7); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, file table row ST-LGN01-015-FE-08 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; this card draws or serves: Card; UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-015-FE-09 Alert.render

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/components/ui/Alert/Alert.tsx` : New (shared ui) |
| Classes and methods | Alert: render |
| What to do | Write the shared ui piece named; props typed, no inline style that the HF stylesheet already gives. Later screens reuse it. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `frontend/src/components/ui/Alert/Alert.test.tsx` (G7); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, file table row ST-LGN01-015-FE-09 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; this card draws or serves: Alert; UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-015-FE-10 PublicShell.render

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/components/layout/PublicShell/PublicShell.tsx` : New (shared layout) |
| Classes and methods | PublicShell: render |
| What to do | Write the shared ui piece named; props typed, no inline style that the HF stylesheet already gives. Later screens reuse it. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `frontend/src/components/layout/PublicShell/PublicShell.test.tsx` (G7); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, file table row ST-LGN01-015-FE-10 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; this card draws or serves: PublicShell; UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-015-FE-11 apiClient.request ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/lib/api-client.ts` : New (shared lib) |
| Classes and methods | apiClient: request, handleUnauthorized (cookies only; no token in script; 401 handling is extended in slice S10) |
| What to do | Write the shared client named. It sends cookies only (no token in script), reads the standard error body and handles 401 as the LLD says.<br>Rules from the LLD: cookies only; no token in script; 401 handling is extended in slice S10. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `frontend/src/lib/api-client.test.ts` (G7); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, file table row ST-LGN01-015-FE-11 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; not a screen block; it supports the states (apiClient); UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table of apiClient: 401 wrong pair (a locked account gives this same 401 reply, DR-15), 401 idle end, 403, 429, 500, network down, late call. Playwright cases in sign-in.spec.ts (TC-LGN01-015-E02 for 401 and the supporting cases for the others; supporting cases carry AC-US-LGN01-015-02). Not applicable: rollback, date rule, path identifier, form. |

### ST-LGN01-015-FE-12 sessionStore.setRole ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/store/sessionStore.ts` : New (shared store) |
| Classes and methods | sessionStore: setRole, clear (holds the role and the landing page only; no token) |
| What to do | Write the small store named. It holds the role and the landing page only; no token, no secret.<br>Rules from the LLD: holds the role and the landing page only; no token. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `frontend/src/store/sessionStore.test.ts` (G7); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, file table row ST-LGN01-015-FE-12 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; not a screen block; it supports the states (sessionStore); UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-015-FE-13 proxy.proxy ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/proxy.ts` : New (planned in structure) |
| Classes and methods | proxy: proxy, isPublicPath (sends a signed-out person to /login; the server still refuses) |
| What to do | Write / extend proxy.ts as named. It sends a signed-out person to /login; the server still refuses, so this is only convenience.<br>Rules from the LLD: sends a signed-out person to /login; the server still refuses. |
| Depends on | ST-LGN01-015-FE-03 (ROUTES); ST-LGN01-015-FE-21 (AUTH_TEXT) |
| Test first | Write first: unit test beside the code: `frontend/src/proxy.test.ts` (G7); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, file table row ST-LGN01-015-FE-13 (no steps table for this item; the 'Classes and methods' text is the brief) |
| OWASP | A01 · AC-SEC-LGN-01-04 · The browser sends a person with step 1 only to sign-in; the menu of a role shows only after the right code (the server refuses anyway) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; not a screen block; it supports the states (proxy); UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test of `AC-SEC-LGN-01-04` (test_ac_sec_lgn_01_04) passes, and `@owasp A01 AC-SEC-LGN-01-04` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table of proxy: no cookie goes to /login, step 1 only goes to /login, session present passes, a console path is kept as the return page, a path outside the console is dropped. Cases: TC-LGN01-016-E01 and TC-LGN01-016-S01. Not applicable: rollback, date rule, form. |

### ST-LGN01-015-FE-14 LoginRoute.render ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/auth/components/LoginRoute/LoginRoute.tsx` : New |
| Classes and methods | LoginRoute: render, selectState (chooses sign-in, code, session-ended or forgot state; no locked page is shown, DR-15) |
| What to do | Write the component named with the methods listed. Texts come from AUTH_TEXT (HF wording); no inline strings; markup typed by the user is shown as text.<br>Your part of the steps (LLD S7, 'Steps: Front-end handling of SignInPage (US-LGN01-015)'):<br>3. mfa_required: show the code step. 401: show one message with the attempts left. a locked account arrives as the same 401 and shows the same single generic message (no locked page, no 423 branch). 429: show the standard message and keep the username.<br>Rules from the LLD, amended by DR-15: chooses sign-in, code, recovery notice (opened from the mailed link only), session-ended or forgot state; no locked state is reached from the sign-in form. |
| Depends on | ST-LGN01-015-FE-03 (ROUTES); ST-LGN01-015-FE-17 (signInSchema); ST-LGN01-015-FE-18 (useSignIn); ST-LGN01-015-FE-20 (auth.types.ts); ST-LGN01-015-FE-21 (AUTH_TEXT) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/components/LoginRoute/LoginRoute.test.tsx` (G7); test cases it helps pass: TC-LGN01-015-J01, TC-LGN01-015-E01, TC-LGN01-015-J02, TC-LGN01-015-E02; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, table 'Steps: Front-end handling of SignInPage (US-LGN01-015)' |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; this card draws or serves: LoginRoute; UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-015-FE-15 SignInPage.render ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/auth/components/SignInPage/SignInPage.tsx` : New (named in the epic) |
| Classes and methods | SignInPage: render, onSubmit, onForgot |
| What to do | Write the component named with the methods listed. Texts come from AUTH_TEXT (HF wording); no inline strings; markup typed by the user is shown as text.<br>Steps (LLD S7, 'Steps: Front-end handling of SignInPage (US-LGN01-015)'), all of them:<br>1. Empty username or password: mark the field required and do not leave step 1 (control step for AC-SEC-LGN-01-13).<br>2. Send both values in the POST body; the password is cleared after every answer.<br>3. mfa_required: show the code step. 401: show one message with the attempts left. a locked account arrives as the same 401 and shows the same single generic message (no locked page, no 423 branch). 429: show the standard message and keep the username.<br>4. Forgot password opens the request page. |
| Depends on | ST-LGN01-015-FE-17 (signInSchema); ST-LGN01-015-FE-18 (useSignIn); ST-LGN01-015-FE-19 (authService); ST-LGN01-015-FE-14 (LoginRoute); ST-LGN01-015-FE-16 (AttemptsLeftNotice); ST-LGN01-015-FE-03 (ROUTES); ST-LGN01-015-FE-20 (auth.types.ts); ST-LGN01-015-FE-21 (AUTH_TEXT) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/components/SignInPage/SignInPage.test.tsx` (G7); test cases it helps pass: TC-LGN01-015-J01, TC-LGN01-015-E01, TC-LGN01-015-J02, TC-LGN01-015-E02, TC-LGN01-015-S01; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, table 'Steps: Front-end handling of SignInPage (US-LGN01-015)' |
| OWASP | A07 · AC-SEC-LGN-01-02 · The page shows one message for a wrong pair and the same layout for an unknown name |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; this card draws or serves: SignInPage; UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the security test TC-LGN01-015-S01 of `AC-SEC-LGN-01-02` passes, and `@owasp A07 AC-SEC-LGN-01-02` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Credential question: the form carries a password and a username, so method=post and no value in the address; a markup test in sign-in.spec.ts (TC-LGN01-015-E01, E02). Late call: not applicable. Not applicable: branch table, rollback, date rule. |

### ST-LGN01-015-FE-16 AttemptsLeftNotice.render

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/auth/components/AttemptsLeftNotice/AttemptsLeftNotice.tsx` : New |
| Classes and methods | AttemptsLeftNotice: render (used by the code step as well) |
| What to do | Write the component named with the methods listed. Texts come from AUTH_TEXT (HF wording); no inline strings; markup typed by the user is shown as text.<br>Your part of the steps (LLD S7, 'Steps: Front-end handling of SignInPage (US-LGN01-015)'):<br>3. mfa_required: show the code step. 401: show one message with the attempts left. a locked account arrives as the same 401 and shows the same single generic message (no locked page, no 423 branch). 429: show the standard message and keep the username.<br>Rules from the LLD: used by the code step as well. |
| Depends on | ST-LGN01-015-FE-03 (ROUTES); ST-LGN01-015-FE-17 (signInSchema); ST-LGN01-015-FE-18 (useSignIn); ST-LGN01-015-FE-20 (auth.types.ts); ST-LGN01-015-FE-21 (AUTH_TEXT) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/components/AttemptsLeftNotice/AttemptsLeftNotice.test.tsx` (G7); test cases it helps pass: TC-LGN01-015-J02, TC-LGN01-015-E02, TC-LGN01-015-S01; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, table 'Steps: Front-end handling of SignInPage (US-LGN01-015)' |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; this card draws or serves: AttemptsLeftNotice; UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-015-FE-17 signInSchema.parse

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/auth/schemas/signInSchema.ts` : New |
| Classes and methods | signInSchema: parse (the epic names one `authSchema.ts`; split here, one schema per file) |
| What to do | Write the schema named (zod). It checks the same rules as the server, which checks again.<br>Your part of the steps (LLD S7, 'Steps: Front-end handling of SignInPage (US-LGN01-015)'):<br>1. Empty username or password: mark the field required and do not leave step 1 (control step for AC-SEC-LGN-01-13).<br>Rules from the LLD: the epic names one `authSchema.ts`; split here, one schema per file. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/schemas/signInSchema.test.ts` (G7); test cases it helps pass: TC-LGN01-015-J01, TC-LGN01-015-E01, TC-LGN01-015-S02; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, table 'Steps: Front-end handling of SignInPage (US-LGN01-015)' |
| OWASP | A03 · AC-SEC-LGN-01-13 · The sign-in form sends markup and quote characters as plain text and shows them as text |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; not a screen block; it supports the states (signInSchema); UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-015-S02 of `AC-SEC-LGN-01-13` passes, and `@owasp A03 AC-SEC-LGN-01-13` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-015-FE-18 useSignIn.submit

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/auth/hooks/useSignIn.ts` : New |
| Classes and methods | useSignIn: submit |
| What to do | Write the hook named. It calls the service, keeps state in the component only, and never writes a password, code or secret to storage or the address.<br>Your part of the steps (LLD S7, 'Steps: Front-end handling of SignInPage (US-LGN01-015)'):<br>2. Send both values in the POST body; the password is cleared after every answer. |
| Depends on | ST-LGN01-015-FE-17 (signInSchema); ST-LGN01-015-FE-19 (authService) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/hooks/useSignIn.test.ts` (G7); test cases it helps pass: TC-LGN01-015-J01, TC-LGN01-015-E01, TC-LGN01-015-J02, TC-LGN01-015-E02, TC-LGN01-015-S02; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, table 'Steps: Front-end handling of SignInPage (US-LGN01-015)' |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; not a screen block; it supports the states (useSignIn); UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-015-FE-19 authService.login

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/auth/services/auth.service.ts` : New |
| Classes and methods | authService: login |
| What to do | Write the service function(s) named. Each one calls apiClient for its contract; no logic.<br>Your part of the steps (LLD S7, 'Steps: Front-end handling of SignInPage (US-LGN01-015)'):<br>2. Send both values in the POST body; the password is cleared after every answer. |
| Depends on | ST-LGN01-015-FE-11 (apiClient) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/services/auth.service.test.ts` (G7); test cases it helps pass: TC-LGN01-015-J01, TC-LGN01-015-E01, TC-LGN01-015-J02, TC-LGN01-015-E02, TC-LGN01-015-S02; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, table 'Steps: Front-end handling of SignInPage (US-LGN01-015)' |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; not a screen block; it supports the states (authService); UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-015-FE-20 auth.types.ts

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/auth/types/auth.types.ts` : New |
| Classes and methods | SignInAnswer, AuthRole |
| What to do | Write the types named; no logic. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/types/auth.types.test.ts` (G7); test cases it helps pass: TC-LGN01-015-J01, TC-LGN01-015-E01, TC-LGN01-015-J02, TC-LGN01-015-E02; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, file table row ST-LGN01-015-FE-20 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; not a screen block; it supports the states (auth.types.ts); UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-015-FE-21 AUTH_TEXT.HF

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/auth/constants/auth.constants.ts` : New |
| Classes and methods | AUTH_TEXT: HF wording of all eight states |
| What to do | Write the constants file named; every address or text in one place (no copies in components). |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/constants/auth.constants.test.ts` (G7); test cases it helps pass: TC-LGN01-015-J02, TC-LGN01-015-E02, TC-LGN01-015-J03, TC-LGN01-015-E03, TC-LGN01-015-S01; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, file table row ST-LGN01-015-FE-21 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; not a screen block; it supports the states (AUTH_TEXT); UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-015-FE-22 exports.LoginRoute ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/auth/index.ts` : Extend (skeleton, `export {}`) |
| Classes and methods | exports: LoginRoute, useSessionRefresh, useSignOut |
| What to do | Export what is named from the feature index; nothing else may be imported from inside the feature. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/index.test.ts` (G7); test cases it helps pass: TC-LGN01-015-J01, TC-LGN01-015-E01; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, file table row ST-LGN01-015-FE-22 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; not a screen block; it supports the states (exports); UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-015-FE-23 sign-in.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/sign-in.spec.ts` : New |
| Classes and methods | empty fields, wrong pair, same text for unknown user, rate limit, markup stays text, no demo panel |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: empty fields; wrong pair; same text for unknown user; rate limit; markup stays text; no demo panel.<br>Security tests: S01 (`test_ac_sec_lgn_01_02`), S02 (`test_ac_sec_lgn_01_13`). Each is written first as a placeholder from the criterion's Given / When / Then, runs in the security suite and saves under `.../test-results/security/`. |
| Depends on | No other card of this epic |
| Test first | All cases of the story, in file `frontend/tests/e2e/sign-in.spec.ts`: TC-LGN01-015-J01, TC-LGN01-015-E01, TC-LGN01-015-J02, TC-LGN01-015-E02, TC-LGN01-015-J03, TC-LGN01-015-E03, TC-LGN01-015-S01, TC-LGN01-015-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, file table row ST-LGN01-015-FE-23 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; this card tests the screen journey; UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-015-FE-24 sign-in.ux.spec.ts

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/tests/ux/sign-in.ux.spec.ts` : New |
| Classes and methods | UX-LGN-01-main, UX-LGN-01-sign-in-error |
| What to do | Write the UX state test(s) UX-LGN-01-main, UX-LGN-01-sign-in-error: open the HF page state beside the built page and compare the computed styles, positions and wording. It owns the UX spec of the story. Record any accepted difference. |
| Depends on | No other card of this epic |
| Test first | UX-LGN-01-main, UX-LGN-01-sign-in-error (the UX spec; write it before the screen cards are closed). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7, file table row ST-LGN01-015-FE-24 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): main, sign-in-error; this card owns the UX spec for the states; UX test ids: UX-LGN-01-main, UX-LGN-01-sign-in-error |
| Done when | The UX test of each state passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-LGN01-015-FE-01` | AC-LGN-01-20 | TC-LGN01-015-J03 | `frontend/src/app/(public)/login/page.tsx` | LLD S7 |
| `ST-LGN01-015-FE-02` | AC-LGN-01-20 | TC-LGN01-015-J03 | `frontend/src/app/(public)/layout.tsx` | LLD S7 |
| `ST-LGN01-015-FE-03` | AC-LGN-01-20 | TC-LGN01-015-J03 | `frontend/src/constants/addressMap.ts` | LLD S7 |
| `ST-LGN01-015-FE-04` | AC-LGN-01-20 | TC-LGN01-015-J03 | `frontend/src/styles/hf-tokens.css` | LLD S7 |
| `ST-LGN01-015-FE-05` | AC-LGN-01-20 | TC-LGN01-015-J03 | `frontend/src/styles/hf-ui.css` | LLD S7 |
| `ST-LGN01-015-FE-06` | AC-LGN-01-20 | TC-LGN01-015-J03 | `frontend/src/components/ui/Button/Button.tsx` | LLD S7 |
| `ST-LGN01-015-FE-07` | AC-LGN-01-20 | TC-LGN01-015-J03 | `frontend/src/components/ui/Input/Input.tsx` | LLD S7 |
| `ST-LGN01-015-FE-08` | AC-LGN-01-20 | TC-LGN01-015-J03 | `frontend/src/components/ui/Card/Card.tsx` | LLD S7 |
| `ST-LGN01-015-FE-09` | AC-LGN-01-20 | TC-LGN01-015-J03 | `frontend/src/components/ui/Alert/Alert.tsx` | LLD S7 |
| `ST-LGN01-015-FE-10` | AC-LGN-01-20 | TC-LGN01-015-J03 | `frontend/src/components/layout/PublicShell/PublicShell.tsx` | LLD S7 |
| `ST-LGN01-015-FE-11` | AC-LGN-01-20 | TC-LGN01-015-J03 | `frontend/src/lib/api-client.ts` | LLD S7 |
| `ST-LGN01-015-FE-12` | AC-LGN-01-20 | TC-LGN01-015-J03 | `frontend/src/store/sessionStore.ts` | LLD S7 |
| `ST-LGN01-015-FE-13` | AC-LGN-01-20 | TC-LGN01-015-J03 | `frontend/src/proxy.ts` | LLD S7 |
| `ST-LGN01-015-FE-14` | AC-LGN-01-02, AC-LGN-01-03 | TC-LGN01-015-J01, TC-LGN01-015-J02 | `frontend/src/features/auth/components/LoginRoute/LoginRoute.tsx` | LLD S7 |
| `ST-LGN01-015-FE-15` | AC-LGN-01-02, AC-LGN-01-03, AC-SEC-LGN-01-02 | TC-LGN01-015-J01, TC-LGN01-015-J02, TC-LGN01-015-S01 | `frontend/src/features/auth/components/SignInPage/SignInPage.tsx` | LLD S7 |
| `ST-LGN01-015-FE-16` | AC-LGN-01-03, AC-SEC-LGN-01-02 | TC-LGN01-015-J02, TC-LGN01-015-S01 | `frontend/src/features/auth/components/AttemptsLeftNotice/AttemptsLeftNotice.tsx` | LLD S7 |
| `ST-LGN01-015-FE-17` | AC-LGN-01-02, AC-SEC-LGN-01-13 | TC-LGN01-015-J01, TC-LGN01-015-S02 | `frontend/src/features/auth/schemas/signInSchema.ts` | LLD S7 |
| `ST-LGN01-015-FE-18` | AC-LGN-01-02, AC-LGN-01-03, AC-SEC-LGN-01-13 | TC-LGN01-015-J01, TC-LGN01-015-J02, TC-LGN01-015-S02 | `frontend/src/features/auth/hooks/useSignIn.ts` | LLD S7 |
| `ST-LGN01-015-FE-19` | AC-LGN-01-02, AC-LGN-01-03, AC-SEC-LGN-01-13 | TC-LGN01-015-J01, TC-LGN01-015-J02, TC-LGN01-015-S02 | `frontend/src/features/auth/services/auth.service.ts` | LLD S7 |
| `ST-LGN01-015-FE-20` | AC-LGN-01-02, AC-LGN-01-03 | TC-LGN01-015-J01, TC-LGN01-015-J02 | `frontend/src/features/auth/types/auth.types.ts` | LLD S7 |
| `ST-LGN01-015-FE-21` | AC-LGN-01-03, AC-LGN-01-20, AC-SEC-LGN-01-02 | TC-LGN01-015-J02, TC-LGN01-015-J03, TC-LGN01-015-S01 | `frontend/src/features/auth/constants/auth.constants.ts` | LLD S7 |
| `ST-LGN01-015-FE-22` | AC-LGN-01-02 | TC-LGN01-015-J01 | `frontend/src/features/auth/index.ts` | LLD S7 |
| `ST-LGN01-015-FE-23` | all | all | `frontend/tests/e2e/sign-in.spec.ts` | LLD S7 |
| `ST-LGN01-015-FE-24` | supports AC-LGN-01-02 | supporting | `frontend/tests/ux/sign-in.ux.spec.ts` | LLD S7 |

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
| 1 | DR-06: this story builds the console base (stylesheets, ApiClient, proxy.ts, ui kit, address map) first; later epics extend it. | {blue}As the register states{/blue} | Open |
| 2 | No Coming soon card: the LLD reserves none for this page. | {blue}None needed{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-task cards (pass 1; pseudo-code not yet written) | Deepmindz |
