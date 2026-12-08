# Sub-tasks US-LGN01-021 Signed-out administrator sees the Session ended page and returns to the same page (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose and status

One card per sub-task id that the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids are fixed by the LLD and are not changed here. Hours are shared out at sprint planning, never here.

| Item | Value |
|---|---|
| Story | US-LGN01-021 Signed-out administrator sees the Session ended page and returns to the same page (FE) |
| Epic | EPIC-LGN-01 Administrator sign-in and recovery |
| Built from | Story set v0.1 (`stories.json`), LLD EPIC-LGN-01 v0.1 (slice S10), decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where it differs from the LLD) |
| Sub-task count | 8 |
| Criteria | 2 (1 security) |
| Story size (from the story) | Medium |
| Pseudo-code | Not yet written (pass 2). Each card names the LLD table its steps come from. |
| Version | v0.1, 5 December 2026 |
| Status | Draft for review |

## 2. Acceptance criteria and tests

Test case ids use the form `TC-LGN01-021-<letter><nn>`. Letters for this story: J = Unit test (Vitest, beside the code); E = Journey test (Playwright); S = security test (one per security criterion, in the security suite). Security criteria are counted separately.

| Criterion | Epic criterion | What it says | Test case(s) | Test name or file | Sub-tasks that make it pass |
|---|---|---|---|---|---|
| AC-US-LGN01-021-01 | AC-LGN-01-10 | Given a signed-in administrator who does nothing for the idle limit, when they next act, then the 'Your session ended' page is shown with the idle time, and signing in again returns them to the page they were on (decision L-D5). | TC-LGN01-021-J01 (J); TC-LGN01-021-E01 (E) | J: unit tests of `SessionExpiredNotice`, `apiClient`, `useSessionRefresh`, `useSignOut`, `authService`; E: session-expired.spec.ts: idle end shows the page with minutes, sign-out shows no ended page | `ST-LGN01-021-FE-01`, `ST-LGN01-021-FE-02`, `ST-LGN01-021-FE-04`, `ST-LGN01-021-FE-05`, `ST-LGN01-021-FE-06`, `ST-LGN01-021-FE-07` (test pack) |
| {blue}AC-US-LGN01-021-02{/blue} | AC-SEC-LGN-01-12 | {blue}Given the page to return to after sign-in, when it points outside the console or to a page the role may not open, then it is ignored and the landing page of the role is used.{/blue} | TC-LGN01-021-S01 (S) | `test_ac_sec_lgn_01_12` in `frontend/tests/e2e (security case, S-FE)`; also: session-expired.spec.ts: sign in again returns to the page, outside return page ignored | `ST-LGN01-021-FE-01`, `ST-LGN01-021-FE-03`, `ST-LGN01-021-FE-07` (test pack) |

The test-pack card of this story is `ST-LGN01-021-FE-07`. It is not done last: every other card starts by writing its own tests from it.

## 3. What must exist first

No foundation sub-tasks `ST-LGN01-000-..` are reserved in the LLD (section 6.0 lists no ids). What the cards of this story need that is not built by this story:

| Needs | Owner | Stand-in until it exists |
|---|---|---|
| Console base: stylesheets, ui pieces, `PublicShell`, `apiClient`, address map, session store, `proxy.ts` (ST-LGN01-015-FE-02 to -13, per DR-06) | This epic, story US-LGN01-015 | None; build story 015 first |
| Contract C-LGN01-04 POST /admin/v1/auth/refresh (built in story 004) | This epic | Mocked answers of the contract in the Playwright tests; the real call when the story is built |
| Contract C-LGN01-02 POST /admin/v1/auth/mfa (built in story 002) | This epic | Mocked answers of the contract in the Playwright tests; the real call when the story is built |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 0 | `ST-LGN01-021-FE-07` | All cases of section 2, as failing tests (S cases as placeholders) | Closes last; written first |
| 1 | `ST-LGN01-021-FE-08` | UX-LGN-01-session-expired | session-expired.ux.spec.ts |
| 2 | `ST-LGN01-021-FE-02` | Unit test of the card; TC-LGN01-021-J01 | apiClient.handleUnauthorized |
| 3 | `ST-LGN01-021-FE-06` | Unit test of the card; TC-LGN01-021-J01 | authService.refresh ... |
| 4 | `ST-LGN01-021-FE-04` | Unit test of the card; TC-LGN01-021-J01 | useSessionRefresh.start ... |
| 5 | `ST-LGN01-021-FE-05` | Unit test of the card; TC-LGN01-021-J01 | useSignOut.signOut |
| 6 | `ST-LGN01-021-FE-01` | Unit test of the card; TC-LGN01-021-J01, TC-LGN01-021-S01 | SessionExpiredNotice.render ... |
| 7 | `ST-LGN01-021-FE-03` | Unit test of the card; TC-LGN01-021-S01 | proxy.keep_return_page |

## 5. The sub-tasks

Each card has the rows: Relative size, Files, Classes and methods, What to do, Depends on, Test first, Pseudo-code, OWASP (only where the LLD control table gives the card a control), HF reference, Done when, Prevention checks. Cards follow the LLD order.

### ST-LGN01-021-FE-01 SessionExpiredNotice.render ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/auth/components/SessionExpiredNotice/SessionExpiredNotice.tsx` : New (named in the epic) |
| Classes and methods | SessionExpiredNotice: render, onSignInAgain (idle figure comes from the answer; warns that unsaved input is lost) |
| What to do | Write the component named with the methods listed. Texts come from AUTH_TEXT (HF wording); no inline strings; markup typed by the user is shown as text.<br>Your part of the steps (LLD S10, 'Steps: Front-end handling of forgot password and session end (US-LGN01-020, 021)'):<br>2. A 401 with `idle_minutes` anywhere in the console opens the ended page and keeps the address of the page as the return page.<br>3. Sign in again; after the code the return page goes with the code call; the server accepts it only if the role may open it (control step for AC-SEC-LGN-01-12).<br>Rules from the LLD: idle figure comes from the answer; warns that unsaved input is lost. |
| Depends on | ST-LGN01-021-FE-04 (useSessionRefresh); ST-LGN01-021-FE-05 (useSignOut); ST-LGN01-015-FE-06 (Button); ST-LGN01-015-FE-07 (Input); ST-LGN01-015-FE-08 (Card); ST-LGN01-015-FE-09 (Alert); ST-LGN01-015-FE-10 (PublicShell) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/components/SessionExpiredNotice/SessionExpiredNotice.test.tsx` (G7); test cases it helps pass: TC-LGN01-021-J01, TC-LGN01-021-E01, TC-LGN01-021-S01; the API or journey cases are in the test-pack card ST-LGN01-021-FE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10, table 'Steps: Front-end handling of forgot password and session end (US-LGN01-020, 021)' |
| OWASP | A01 · AC-SEC-LGN-01-12 · The return page kept by the ended-session page is a console path only; the server decides whether it is used |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): session-expired; this card draws or serves: SessionExpiredNotice; UX test ids: UX-LGN-01-session-expired |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the security test TC-LGN01-021-S01 of `AC-SEC-LGN-01-12` passes, and `@owasp A01 AC-SEC-LGN-01-12` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-021-FE-02 apiClient.handleUnauthorized

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/lib/api-client.ts` : Extend (same file) |
| Classes and methods | apiClient: handleUnauthorized (idle answer opens the ended page with the return page) |
| What to do | Write the shared client named. It sends cookies only (no token in script), reads the standard error body and handles 401 as the LLD says.<br>Rules from the LLD: idle answer opens the ended page with the return page. |
| Depends on | No other card of this epic; console base of ST-LGN01-015 (api client, address map, PublicShell, ui kit) |
| Test first | Write first: unit test beside the code: `frontend/src/lib/api-client.test.ts` (G7); test cases it helps pass: TC-LGN01-021-J01, TC-LGN01-021-E01; the API or journey cases are in the test-pack card ST-LGN01-021-FE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10, file table row ST-LGN01-021-FE-02 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): session-expired; not a screen block; it supports the states (apiClient); UX test ids: UX-LGN-01-session-expired |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table of handleUnauthorized: 401 with idle_minutes opens the ended page, plain 401 goes to sign-in (a locked account gives this same 401, DR-15; no 423 branch), 403, 429, 500, network down, late call. Cases in session-expired.spec.ts (TC-LGN01-021-E01). Not applicable: rollback, date rule, form. |

### ST-LGN01-021-FE-03 proxy.keep_return_page

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/proxy.ts` : Extend (same file) |
| Classes and methods | proxy: keep_return_page (the return page is a console path only; the server decides) |
| What to do | Write / extend proxy.ts as named. It sends a signed-out person to /login; the server still refuses, so this is only convenience.<br>Rules from the LLD: the return page is a console path only; the server decides. |
| Depends on | ST-LGN01-015-FE-03 (ROUTES); console base of ST-LGN01-015 (api client, address map, PublicShell, ui kit) |
| Test first | Write first: unit test beside the code: `frontend/src/proxy.test.ts` (G7); test cases it helps pass: TC-LGN01-021-S01; the API or journey cases are in the test-pack card ST-LGN01-021-FE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10, file table row ST-LGN01-021-FE-03 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): session-expired; not a screen block; it supports the states (proxy); UX test ids: UX-LGN-01-session-expired |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table of proxy return page: console path kept, outside path dropped, path the role may not open left to the server. Case: TC-LGN01-021-E02 and TC-LGN01-021-S01. Not applicable: rollback, date rule, form. |

### ST-LGN01-021-FE-04 useSessionRefresh.start ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/auth/hooks/useSessionRefresh.ts` : New |
| Classes and methods | useSessionRefresh: start, stop (called by the console shells (EPIC-PLT-03, EPIC-TEN-01)) |
| What to do | Write the hook named. It calls the service, keeps state in the component only, and never writes a password, code or secret to storage or the address.<br>Your part of the steps (LLD S10, 'Steps: Front-end handling of forgot password and session end (US-LGN01-020, 021)'):<br>4. A refresh every few minutes keeps an active session open; sign-out ends it on the server first.<br>Rules from the LLD: called by the console shells (EPIC-PLT-03, EPIC-TEN-01). |
| Depends on | ST-LGN01-021-FE-06 (authService) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/hooks/useSessionRefresh.test.ts` (G7); test cases it helps pass: TC-LGN01-021-J01, TC-LGN01-021-E01; the API or journey cases are in the test-pack card ST-LGN01-021-FE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10, table 'Steps: Front-end handling of forgot password and session end (US-LGN01-020, 021)' |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): session-expired; not a screen block; it supports the states (useSessionRefresh); UX test ids: UX-LGN-01-session-expired |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Late call: stop() cancels a refresh still on its way; a refresh answer that arrives after sign-out is dropped (case in session-expired.spec.ts, TC-LGN01-021-E01). Not applicable: rollback, date rule, form. |

### ST-LGN01-021-FE-05 useSignOut.signOut

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/auth/hooks/useSignOut.ts` : New |
| Classes and methods | useSignOut: signOut (called by the menu entry of every shell; C-LGN01-05 has no screen of its own here) |
| What to do | Write the hook named. It calls the service, keeps state in the component only, and never writes a password, code or secret to storage or the address.<br>Your part of the steps (LLD S10, 'Steps: Front-end handling of forgot password and session end (US-LGN01-020, 021)'):<br>4. A refresh every few minutes keeps an active session open; sign-out ends it on the server first.<br>Rules from the LLD: called by the menu entry of every shell; C-LGN01-05 has no screen of its own here. |
| Depends on | ST-LGN01-021-FE-06 (authService) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/hooks/useSignOut.test.ts` (G7); test cases it helps pass: TC-LGN01-021-J01, TC-LGN01-021-E01; the API or journey cases are in the test-pack card ST-LGN01-021-FE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10, table 'Steps: Front-end handling of forgot password and session end (US-LGN01-020, 021)' |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): session-expired; not a screen block; it supports the states (useSignOut); UX test ids: UX-LGN-01-session-expired |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Late call: signOut ends the session on the server first, then clears the page state; a call still on its way after sign-out is refused with 401 and shows no ended page (case in session-expired.spec.ts). Not applicable: rollback, date rule, form. |

### ST-LGN01-021-FE-06 authService.refresh ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/auth/services/auth.service.ts` : Extend (same file) |
| Classes and methods | authService: refresh, logout |
| What to do | Write the service function(s) named. Each one calls apiClient for its contract; no logic. |
| Depends on | ST-LGN01-015-FE-11 (apiClient); ST-LGN01-015-FE-19 (authService); console base of ST-LGN01-015 (api client, address map, PublicShell, ui kit) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/services/auth.service.test.ts` (G7); test cases it helps pass: TC-LGN01-021-J01, TC-LGN01-021-E01; the API or journey cases are in the test-pack card ST-LGN01-021-FE-07. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10, file table row ST-LGN01-021-FE-06 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): session-expired; not a screen block; it supports the states (authService); UX test ids: UX-LGN-01-session-expired |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-021-FE-07 session-expired.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/session-expired.spec.ts` : New |
| Classes and methods | idle end shows the page with minutes, sign in again returns to the page, outside return page ignored, sign-out shows no ended page |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: idle end shows the page with minutes; sign in again returns to the page; outside return page ignored; sign-out shows no ended page.<br>Security tests: S01 (`test_ac_sec_lgn_01_12`). Each is written first as a placeholder from the criterion's Given / When / Then, runs in the security suite and saves under `.../test-results/security/`. |
| Depends on | No other card of this epic |
| Test first | All cases of the story, in file `frontend/tests/e2e/session-expired.spec.ts`: TC-LGN01-021-J01, TC-LGN01-021-E01, TC-LGN01-021-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10, file table row ST-LGN01-021-FE-07 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): session-expired; this card tests the screen journey; UX test ids: UX-LGN-01-session-expired |
| Done when | Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-021-FE-08 session-expired.ux.spec.ts

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/tests/ux/session-expired.ux.spec.ts` : New |
| Classes and methods | UX-LGN-01-session-expired |
| What to do | Write the UX state test(s) UX-LGN-01-session-expired: open the HF page state beside the built page and compare the computed styles, positions and wording. It owns the UX spec of the story. Record any accepted difference. |
| Depends on | No other card of this epic |
| Test first | UX-LGN-01-session-expired (the UX spec; write it before the screen cards are closed). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10, file table row ST-LGN01-021-FE-08 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): session-expired; this card owns the UX spec for the states; UX test ids: UX-LGN-01-session-expired |
| Done when | The UX test of each state passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-LGN01-021-FE-01` | AC-LGN-01-10, AC-SEC-LGN-01-12 | TC-LGN01-021-J01, TC-LGN01-021-S01 | `frontend/src/features/auth/components/SessionExpiredNotice/SessionExpiredNotice.tsx` | LLD S10 |
| `ST-LGN01-021-FE-02` | AC-LGN-01-10 | TC-LGN01-021-J01 | `frontend/src/lib/api-client.ts` | LLD S10 |
| `ST-LGN01-021-FE-03` | AC-SEC-LGN-01-12 | TC-LGN01-021-S01 | `frontend/src/proxy.ts` | LLD S10 |
| `ST-LGN01-021-FE-04` | AC-LGN-01-10 | TC-LGN01-021-J01 | `frontend/src/features/auth/hooks/useSessionRefresh.ts` | LLD S10 |
| `ST-LGN01-021-FE-05` | AC-LGN-01-10 | TC-LGN01-021-J01 | `frontend/src/features/auth/hooks/useSignOut.ts` | LLD S10 |
| `ST-LGN01-021-FE-06` | AC-LGN-01-10 | TC-LGN01-021-J01 | `frontend/src/features/auth/services/auth.service.ts` | LLD S10 |
| `ST-LGN01-021-FE-07` | all | all | `frontend/tests/e2e/session-expired.spec.ts` | LLD S10 |
| `ST-LGN01-021-FE-08` | supports AC-LGN-01-10 | supporting | `frontend/tests/ux/session-expired.ux.spec.ts` | LLD S10 |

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
| 1 | TBD-LGN01-11: Return page rules and unsaved input | {blue}Console pages of the role only; the page says unsaved input is lost{/blue} | Open |
| 2 | DR-15: the session is opaque and server-side; the page keeps no token. | {blue}As the register states{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-task cards (pass 1; pseudo-code not yet written) | Deepmindz |
