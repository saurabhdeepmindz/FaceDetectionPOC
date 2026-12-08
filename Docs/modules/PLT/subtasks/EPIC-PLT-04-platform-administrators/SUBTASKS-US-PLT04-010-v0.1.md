# Sub-tasks US-PLT04-010 Super Administrator sees an invitation that is pending and sends it again

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT04-010 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT04-010 Super Administrator sees an invitation that is pending and sends it again (FE) |
| Epic | EPIC-PLT-04 Platform administrators |
| Goal | As a Platform Super Administrator, I want to see when an invitation was sent and send it again, so that a colleague who did not receive it can still join. |
| Built from | `LLD-EPIC-PLT-04-platform-administrators-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT04-010; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: none; uses: C-PLT04-03, C-PLT04-01 |
| Sub-tasks | 2 cards (010-FE-01, 010-FE-02) |
| Security criteria | 1 of 3 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

HF page: `HF-PLT-08-platform-administrator-users.html` states invite-pending.

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT04-010-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (Vitest) | End-to-end E (Playwright) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT04-010-01 | AC-PLT-08-05 | {blue}Given an Invite pending row, when it is read, then it shows the date the invitation was sent to the address and that the one-time link is valid for 7 days, and offers Send again; sending again cancels the earlier link.{/blue} | `TC-PLT04-010-J01` | `TC-PLT04-010-E01` | - | `ST-PLT04-010-FE-01` |
| AC-US-PLT04-010-02 | AC-PLT-08-06 | Given the invited person completes the invitation (EPIC-LGN-01), when they have set the password and registered the second factor, then the row shows Registered and Active. | `TC-PLT04-010-J02` | `TC-PLT04-010-E02` | - | `ST-PLT04-010-FE-01` |
| AC-US-PLT04-010-03 | AC-SEC-PLT-08-06 | Given Send again pressed twice (double click, retry), when the second arrives, then only the newest link works; repeated resends are limited and the page shows the limit message. | - | - | `TC-PLT04-010-S01` | `ST-PLT04-010-FE-01` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `frontend/src/features/users/components/InvitePendingBox/InvitePendingBox.test.tsx` | Suggested name (not in the LLD). |
| E | `frontend/tests/e2e/invite-pending-box-010.spec.ts` | Suggested name (not in the LLD). |
| S | `frontend/src/features/users/components/InvitePendingBox/InvitePendingBox.test.tsx` | Suggested name (not in the LLD). |
| UX | `frontend/tests/ux/plt-08.spec.ts` | Suggested name (not in the LLD). |

UX cases (one per screen state, Playwright, owned by the test card `ST-PLT04-010-FE-01`): `UX-PLT-08-invite-pending`.

## 3. What must exist first

No sub-task of another story is needed first.

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT04-010-FE-01` | every test case of this story as a placeholder: J01, E01, J02, E02, S01 | tests only (`frontend/src/features/users/components/InvitePendingBox/InvitePendingBox.tsx` and the files of section 2) |
| 1 | `ST-PLT04-010-FE-02` | supporting test beside the file | useResendInvitation.ts: useResendInvitation |
| 2 | `ST-PLT04-010-FE-01` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT04-010-FE-01`. The card order below is the LLD order.

### ST-PLT04-010-FE-01 InvitePendingBox

| Row | Detail |
|---|---|
| Relative size | Small (one small component) |
| Files | `frontend/src/features/users/components/InvitePendingBox/InvitePendingBox.tsx` - New (not in the skeleton) |
| Classes and methods | InvitePendingBox |
| What to do | 1. Build `InvitePendingBox` in `InvitePendingBox.tsx`. Sent date, 7 days, Send again.<br>2. Props in, markup out. Text from the server is shown as plain text (`SafeText` of EPIC-SEC-01); never `dangerouslySetInnerHTML`.<br>3. Add `InvitePendingBox.test.tsx` beside it and the export in `index.ts`. |
| Depends on | `ST-PLT04-010-FE-02` |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT04-010-J01`, `TC-PLT04-010-J02` in `frontend/src/features/users/components/InvitePendingBox/InvitePendingBox.test.tsx`; E: `TC-PLT04-010-E01`, `TC-PLT04-010-E02` in `frontend/tests/e2e/invite-pending-box-010.spec.ts`; S: `TC-PLT04-010-S01` in `frontend/src/features/users/components/InvitePendingBox/InvitePendingBox.test.tsx` (security suite, saves under `test-results/security/`); UX: `UX-PLT-08-invite-pending` in `frontend/tests/ux/plt-08.spec.ts` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT04-010-FE-01); no separate steps table |
| OWASP | A04 · AC-SEC-PLT-08-06 · tested here (built in ST-PLT04-002-BE-07): A double click or retry of Send invitation makes one user; repeated resends are limited |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`. Draws: Invite pending box with Send again (state invite-pending). UX test ids: `UX-PLT-08-invite-pending` (spec owned by `ST-PLT04-010-FE-01`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | the tests J01, E01, J02, E02, S01 pass; the security test `TC-PLT04-010-S01` of `AC-SEC-PLT-08-06` passes, and `@owasp A04 AC-SEC-PLT-08-06` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Date rule: uses the shared day helper `istDay.ts` (front end), no hand-made date; a test with the clock at 23:00 local time (18:30 UTC) and one across midnight IST; Not applicable here: branch table, rollback, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-010-FE-02 useResendInvitation

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/features/users/hooks/useResendInvitation.ts` - New (not in the skeleton) |
| Classes and methods | useResendInvitation |
| What to do | 1. Write `useResendInvitation` in `useResendInvitation.ts` on TanStack Query (rule F8). One call at a time; 429 shows try again later.<br>2. It calls only the service file of the feature; no direct API call. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `frontend/src/features/users/hooks/useResendInvitation.test.ts`; it carries story US-PLT04-010 and the criteria of the cards that use it. The card is covered by `ST-PLT04-010-FE-01`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT04-010-FE-02); no separate steps table |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`. This card draws no block itself (supporting file: hook); the states it serves are invite-pending. UX test ids: `UX-PLT-08-invite-pending`, owned by `ST-PLT04-010-FE-01`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401 (to sign-in), 403, 400 (field message), 429 (server message), 500 and network failure (standard message, no figures), late reply after the page changed (dropped): one Vitest case per class, ids `TC-PLT04-010-S01`; Not applicable here: rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT04-010-FE-01` | AC-US-PLT04-010-01, AC-US-PLT04-010-02, AC-US-PLT04-010-03 | J01, E01, J02, E02, S01 | `frontend/src/features/users/components/InvitePendingBox/InvitePendingBox.tsx` | 6.8 Slice H - PLT-08 table, add, pending, unlock, role, remove, Support (US-PLT04-008 to 014, front end) |
| `ST-PLT04-010-FE-02` | - | supporting | `frontend/src/features/users/hooks/useResendInvitation.ts` | 6.8 Slice H - PLT-08 table, add, pending, unlock, role, remove, Support (US-PLT04-008 to 014, front end) |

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
| 1 | TBD-PLT04-07: Invitation validity 7 days and send-again-cancels (not confirmed for platform users) (from T-D8 assumption). | {blue}Stand-in until it exists: 7 days; fake issuer in tests{/blue} | - |
| 2 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
