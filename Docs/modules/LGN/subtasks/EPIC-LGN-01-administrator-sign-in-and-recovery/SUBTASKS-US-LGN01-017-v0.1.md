# Sub-tasks US-LGN01-017 Locked administrator sees who unlocks the account (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose and status

One card per sub-task id that the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids are fixed by the LLD and are not changed here. Hours are shared out at sprint planning, never here.

| Item | Value |
|---|---|
| Story | US-LGN01-017 Locked administrator sees who unlocks the account (FE) |
| Epic | EPIC-LGN-01 Administrator sign-in and recovery |
| Built from | Story set v0.1 (`stories.json`), LLD EPIC-LGN-01 v0.1 (slice S8), decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where it differs from the LLD) |
| Sub-task count | 3 |
| Criteria | 3 (0 security) |
| Story size (from the story) | Low |
| Pseudo-code | Not yet written (pass 2). Each card names the LLD table its steps come from. |
| Version | v0.1, 5 December 2026 |
| Status | Draft for review |

## 2. Acceptance criteria and tests

Test case ids use the form `TC-LGN01-017-<letter><nn>`. Letters for this story: J = Unit test (Vitest, beside the code); E = Journey test (Playwright); S = security test (one per security criterion, in the security suite). Security criteria are counted separately.

| Criterion | Epic criterion | What it says | Test case(s) | Test name or file | Sub-tasks that make it pass |
|---|---|---|---|---|---|
| AC-US-LGN01-017-01 | AC-LGN-01-06 | Given an account with four wrong attempts, when the fifth wrong attempt is made, then the reply is the same generic 'The username or password is not right' reply as for a wrong password (status 401), the account stays locked until an administrator unlocks it (no waiting time), and the owner is told by a mailed recovery notice whose link opens this page. | TC-LGN01-017-J01 (J); TC-LGN01-017-E01 (E) | J: unit tests of `AccountLockedNotice`; E: account-locked.spec.ts: fifth wrong attempt and right values while locked both show the same generic wrong-pair message | `ST-LGN01-017-FE-01`, `ST-LGN01-017-FE-02` (test pack) |
| AC-US-LGN01-017-02 | AC-LGN-01-07 | Given a locked account, when the owner enters the right password and the right code, then sign-in is refused with the same generic 'The username or password is not right' reply as for a wrong password (status 401) and no session is issued. | TC-LGN01-017-J02 (J); TC-LGN01-017-E02 (E) | J: unit tests of `AccountLockedNotice`; E: account-locked.spec.ts: right values while locked get the same generic reply | `ST-LGN01-017-FE-01`, `ST-LGN01-017-FE-02` (test pack) |
| AC-US-LGN01-017-03 | AC-LGN-01-09 | Given the recovery notice page opened from the mailed link, when it is read, then it names who unlocks: a tenant user is reset by an Administrator of the same tenant, a tenant Administrator by a Platform Super Administrator, a platform user by another Super Administrator (decision L-D3). | TC-LGN01-017-J03 (J); TC-LGN01-017-E03 (E) | J: unit tests of `AccountLockedNotice`; E: account-locked.spec.ts: the page opened from the mailed link names who unlocks | `ST-LGN01-017-FE-01`, `ST-LGN01-017-FE-02` (test pack) |

The test-pack card of this story is `ST-LGN01-017-FE-02`. It is not done last: every other card starts by writing its own tests from it.

## 3. What must exist first

No foundation sub-tasks `ST-LGN01-000-..` are reserved in the LLD (section 6.0 lists no ids). What the cards of this story need that is not built by this story:

| Needs | Owner | Stand-in until it exists |
|---|---|---|
| Console base: stylesheets, ui pieces, `PublicShell`, `apiClient`, address map, session store, `proxy.ts` (ST-LGN01-015-FE-02 to -13, per DR-06) | This epic, story US-LGN01-015 | None; build story 015 first |
| Contract C-LGN01-01 POST /admin/v1/auth/login (built in story 001) | This epic | Mocked answers of the contract in the Playwright tests; the real call when the story is built |
| Contract C-LGN01-02 POST /admin/v1/auth/mfa (built in story 002) | This epic | Mocked answers of the contract in the Playwright tests; the real call when the story is built |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 0 | `ST-LGN01-017-FE-02` | All cases of section 2, as failing tests (S cases as placeholders) | Closes last; written first |
| 1 | `ST-LGN01-017-FE-03` | UX-LGN-01-account-locked | account-locked.ux.spec.ts |
| 2 | `ST-LGN01-017-FE-01` | Unit test of the card; TC-LGN01-017-J01, TC-LGN01-017-J02, TC-LGN01-017-J03 | AccountLockedNotice.render ... |

## 5. The sub-tasks

Each card has the rows: Relative size, Files, Classes and methods, What to do, Depends on, Test first, Pseudo-code, OWASP (only where the LLD control table gives the card a control), HF reference, Done when, Prevention checks. Cards follow the LLD order.

### ST-LGN01-017-FE-01 AccountLockedNotice.render ... (recovery notice; no locked page)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/auth/components/AccountLockedNotice/AccountLockedNotice.tsx` : New (named in the epic) |
| Classes and methods | AccountLockedNotice (recovery notice): render, onBack (the recovery notice page opened from the mailed link, never from the sign-in form (DR-15); wording incl. who unlocks (L-D3); no unlock action) |
| What to do | Write the component named with the methods listed. Texts come from AUTH_TEXT (HF wording); no inline strings; markup typed by the user is shown as text.<br>Steps (LLD S8, 'Steps: Front-end handling of CodeStep and AccountLockedNotice (US-LGN01-016, 017)'), all of them:<br>4. No locked page is shown to the person signing in (DR-15): a locked account arrives as the same 401 as a wrong password and redirects to the generic sign-in error; a 401 at step 2 returns to step 1 with a message. The recovery notice page is opened only from the mailed recovery link and shows who unlocks (L-D3).<br>Rules from the LLD, amended by DR-15: the page is opened from the mailed link only, never from the sign-in form; wording incl. who unlocks (L-D3); no unlock action. |
| Depends on | ST-LGN01-015-FE-14 (LoginRoute); ST-LGN01-015-FE-06 (Button); ST-LGN01-015-FE-07 (Input); ST-LGN01-015-FE-08 (Card); ST-LGN01-015-FE-09 (Alert); ST-LGN01-015-FE-10 (PublicShell) |
| Test first | Write first: unit test beside the code: `frontend/src/features/auth/components/AccountLockedNotice/AccountLockedNotice.test.tsx` (G7); test cases it helps pass: TC-LGN01-017-J01, TC-LGN01-017-E01, TC-LGN01-017-J02, TC-LGN01-017-E02, TC-LGN01-017-J03, TC-LGN01-017-E03; the API or journey cases are in the test-pack card ST-LGN01-017-FE-02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8, table 'Steps: Front-end handling of CodeStep and AccountLockedNotice (US-LGN01-016, 017)' |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): account-locked; this card draws or serves: AccountLockedNotice; UX test ids: UX-LGN-01-account-locked |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-017-FE-02 account-locked.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/account-locked.spec.ts` : New |
| Classes and methods | fifth wrong attempt shows the generic sign-in error (no locked page), right values still refused with the same generic reply, recovery notice opened from the mailed link names who unlocks |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD, amended by DR-15: fifth wrong attempt shows the same generic sign-in error as a wrong password (no locked page); right values still refused with that same reply (a locked-account attempt equals a wrong-password response); the recovery notice opened from the mailed link names who unlocks. |
| Depends on | No other card of this epic |
| Test first | All cases of the story, in file `frontend/tests/e2e/account-locked.spec.ts`: TC-LGN01-017-J01, TC-LGN01-017-E01, TC-LGN01-017-J02, TC-LGN01-017-E02, TC-LGN01-017-J03, TC-LGN01-017-E03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8, file table row ST-LGN01-017-FE-02 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): account-locked; this card tests the screen journey; UX test ids: UX-LGN-01-account-locked |
| Done when | Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-017-FE-03 account-locked.ux.spec.ts

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/tests/ux/account-locked.ux.spec.ts` : New |
| Classes and methods | UX-LGN-01-account-locked |
| What to do | Write the UX state test(s) UX-LGN-01-account-locked (DR-15: the state is the recovery notice, not a page shown at sign-in): open the HF page state beside the built page and compare the computed styles, positions and wording. It owns the UX spec of the story. Record any accepted difference. |
| Depends on | No other card of this epic |
| Test first | UX-LGN-01-account-locked (the UX spec; write it before the screen cards are closed). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8, file table row ST-LGN01-017-FE-03 (no steps table for this item; the 'Classes and methods' text is the brief) |
| HF reference | `HF-LGN-01-admin-login.html` (folder `docs/HF-Mockups/HighFidelityMockups/01-Login/`), state(s): account-locked; this card owns the UX spec for the states; UX test ids: UX-LGN-01-account-locked |
| Done when | The UX test of each state passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-LGN01-017-FE-01` | AC-LGN-01-06, AC-LGN-01-07, AC-LGN-01-09 | TC-LGN01-017-J01, TC-LGN01-017-J02, TC-LGN01-017-J03 | `frontend/src/features/auth/components/AccountLockedNotice/AccountLockedNotice.tsx` | LLD S8 |
| `ST-LGN01-017-FE-02` | all | all | `frontend/tests/e2e/account-locked.spec.ts` | LLD S8 |
| `ST-LGN01-017-FE-03` | supports AC-LGN-01-06 | supporting | `frontend/tests/ux/account-locked.ux.spec.ts` | LLD S8 |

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
| 1 | TBD-LGN01-04: When the locked answer may be shown | {blue}Never at sign-in: same generic reply as a wrong password (DR-15){/blue} | Decided by DR-15 (5 Dec 2026) |
| 2 | DR-15 same-message rule against the Locked page (see story 001). | {blue}Decided 5 Dec 2026: DR-15 stands (same message). Stories 003 and 017, AC-LGN-01-06/07/09, the LLD and the HF page (state account-locked, now the recovery notice) are amended; the cards follow DR-15.{/blue} | Decided 5 Dec 2026 |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-task cards (pass 1; pseudo-code not yet written) | Deepmindz |
