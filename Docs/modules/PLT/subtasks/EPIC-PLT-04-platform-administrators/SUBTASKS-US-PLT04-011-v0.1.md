# Sub-tasks US-PLT04-011 Super Administrator unlocks a locked colleague

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT04-011 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT04-011 Super Administrator unlocks a locked colleague (FE) |
| Epic | EPIC-PLT-04 Platform administrators |
| Goal | As a Platform Super Administrator, I want to unlock a colleague after a clear confirmation, so that they are back at work without a password change. |
| Built from | `LLD-EPIC-PLT-04-platform-administrators-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT04-011; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: none; uses: C-PLT04-04 |
| Sub-tasks | 2 cards (011-FE-01, 011-FE-02) |
| Security criteria | 0 of 1 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

HF page: `HF-PLT-08-platform-administrator-users.html` states unlock-confirmation.

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT04-011-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (Vitest) | End-to-end E (Playwright) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT04-011-01 | AC-PLT-08-08 | Given a Locked account, when the Super Administrator chooses Unlock, then a dialog says that unlocking does not change the password or the second factor; when it is confirmed, then the state becomes Active, the person can sign in with the same password and code, and the count of wrong attempts starts again at zero; when it is cancelled, nothing changes. | `TC-PLT04-011-J01` | `TC-PLT04-011-E01` | - | `ST-PLT04-011-FE-01` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `frontend/src/features/users/components/UnlockDialog/UnlockDialog.test.tsx` | Suggested name (not in the LLD). |
| E | `frontend/tests/e2e/unlock-dialog-011.spec.ts` | Suggested name (not in the LLD). |
| UX | `frontend/tests/ux/plt-08.spec.ts` | Suggested name (not in the LLD). |

UX cases (one per screen state, Playwright, owned by the test card `ST-PLT04-011-FE-01`): `UX-PLT-08-unlock-confirmation`.

## 3. What must exist first

No sub-task of another story is needed first.

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT04-011-FE-01` | every test case of this story as a placeholder: J01, E01 | tests only (`frontend/src/features/users/components/UnlockDialog/UnlockDialog.tsx` and the files of section 2) |
| 1 | `ST-PLT04-011-FE-02` | supporting test beside the file | useUnlockUser.ts: useUnlockUser |
| 2 | `ST-PLT04-011-FE-01` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT04-011-FE-01`. The card order below is the LLD order.

### ST-PLT04-011-FE-01 UnlockDialog

| Row | Detail |
|---|---|
| Relative size | Medium (several states) |
| Files | `frontend/src/features/users/components/UnlockDialog/UnlockDialog.tsx` - New (not in the skeleton) |
| Classes and methods | UnlockDialog |
| What to do | 1. Build `UnlockDialog` in `UnlockDialog.tsx`. Text of T-D2; Cancel changes nothing.<br>2. Props in, markup out. Text from the server is shown as plain text (`SafeText` of EPIC-SEC-01); never `dangerouslySetInnerHTML`.<br>3. Add `UnlockDialog.test.tsx` beside it and the export in `index.ts`. |
| Depends on | `ST-PLT04-011-FE-02` |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT04-011-J01` in `frontend/src/features/users/components/UnlockDialog/UnlockDialog.test.tsx`; E: `TC-PLT04-011-E01` in `frontend/tests/e2e/unlock-dialog-011.spec.ts`; UX: `UX-PLT-08-unlock-confirmation` in `frontend/tests/ux/plt-08.spec.ts` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT04-011-FE-01); no separate steps table |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`. Draws: Unlock account dialog (state unlock-confirmation). UX test ids: `UX-PLT-08-unlock-confirmation` (spec owned by `ST-PLT04-011-FE-01`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | the tests J01, E01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-011-FE-02 useUnlockUser

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/features/users/hooks/useUnlockUser.ts` - New (not in the skeleton) |
| Classes and methods | useUnlockUser |
| What to do | 1. Write `useUnlockUser` in `useUnlockUser.ts` on TanStack Query (rule F8). <br>2. It calls only the service file of the feature; no direct API call. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `frontend/src/features/users/hooks/useUnlockUser.test.ts`; it carries story US-PLT04-011 and the criteria of the cards that use it. The card is covered by `ST-PLT04-011-FE-01`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT04-011-FE-02); no separate steps table |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`. This card draws no block itself (supporting file: hook); the states it serves are unlock-confirmation. UX test ids: `UX-PLT-08-unlock-confirmation`, owned by `ST-PLT04-011-FE-01`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401 (to sign-in), 403, 400 (field message), 429 (server message), 500 and network failure (standard message, no figures), late reply after the page changed (dropped): one Vitest case per class, ids `TC-PLT04-011-J01`, `TC-PLT04-011-E01`; Late call: a reply that arrives after sign-out or after the dialog closed is dropped, and the page is not updated; one Vitest case; Not applicable here: rollback, date rule, identifiers in the path, credential question (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT04-011-FE-01` | AC-US-PLT04-011-01 | J01, E01 | `frontend/src/features/users/components/UnlockDialog/UnlockDialog.tsx` | 6.8 Slice H - PLT-08 table, add, pending, unlock, role, remove, Support (US-PLT04-008 to 014, front end) |
| `ST-PLT04-011-FE-02` | - | supporting | `frontend/src/features/users/hooks/useUnlockUser.ts` | 6.8 Slice H - PLT-08 table, add, pending, unlock, role, remove, Support (US-PLT04-008 to 014, front end) |

## 7. Rules for the developer

- Start each card from the copied pseudo-code once pass 2 exists; until then build from the LLD steps table named on the card.
- Test first: write the card's tests from the test pack, see them fail, then write the code.
- Update the LLD with the code: a changed file, class or method is written back to `LLD-EPIC-PLT-04-platform-administrators-v0.1.md` (next version) in the same change.
- Status values of the pseudo-code header: pseudo, elaborated, built. A security card is not built until its `S` test passes and `@owasp` is in the class block.
- No secret, password, link, personal value or full e-mail address in a log, a test name or a failure body (mask e-mail addresses).
- Classes stay under 250 lines and methods under 30; only repositories touch the database; read settings only through `config/`.
- One owner per class and per route (DR-01): where a card says Reuse, call the owner's class; never copy it.

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | TBD-PLT04-09: Annex D has no unlock, resend, reset-second-factor route for platform users (from Annex D.4). | {blue}Stand-in until it exists: Suggested paths in this LLD{/blue} | - |
| 2 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
