# Sub-tasks US-PLT04-009 Super Administrator adds a platform administrator

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT04-009 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT04-009 Super Administrator adds a platform administrator (FE) |
| Epic | EPIC-PLT-04 Platform administrators |
| Goal | As a Platform Super Administrator, I want a dialog where I enter name, e-mail and role and send the invitation, so that a new colleague can join. |
| Built from | `LLD-EPIC-PLT-04-platform-administrators-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT04-009; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: none; uses: C-PLT04-02 |
| Sub-tasks | 4 cards (009-FE-01, 009-FE-02, 009-FE-03, 009-FE-04) |
| Security criteria | 2 of 6 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

HF page: `HF-PLT-08-platform-administrator-users.html` states add-user.

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT04-009-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (Vitest) | End-to-end E (Playwright) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT04-009-01 | AC-PLT-08-02 | Given the Add platform administrator button, when it is pressed, then a dialog asks for name, e-mail and role and explains that Super Administrator can change everything and View-only Support reads Overview, Tenant List, Usage Report and Limits and Features. | `TC-PLT04-009-J01` | `TC-PLT04-009-E01` | - | `ST-PLT04-009-FE-02` |
| AC-US-PLT04-009-02 | AC-PLT-08-03 | Given valid name, e-mail and role, when Send invitation is pressed, then the user is created with that role, a one-time invitation is sent, a message says the invitation is valid for 7 days, and the user appears as Invite pending with second factor Not registered. | `TC-PLT04-009-J02` | `TC-PLT04-009-E02` | - | `ST-PLT04-009-FE-02` |
| AC-US-PLT04-009-03 | AC-PLT-08-04 | Given the dialog with an empty name, an empty or wrong e-mail or no role, when Send invitation is pressed, then the fields are marked, nothing is created and no e-mail is sent. | `TC-PLT04-009-J03` | `TC-PLT04-009-E03` | - | `ST-PLT04-009-FE-02` |
| AC-US-PLT04-009-04 | AC-PLT-08-14 | {blue}Given an e-mail that already belongs to a platform user, when the invitation is sent, then it is refused with a message and nothing is created.{/blue} | `TC-PLT04-009-J04` | `TC-PLT04-009-E04` | - | `ST-PLT04-009-FE-02` |
| AC-US-PLT04-009-05 | AC-SEC-PLT-08-05 | Given a name, an e-mail or a role with a wrong type, length or format, or an e-mail already in use, when the server refuses it, then the dialog shows the standard error naming the field and nothing is saved; markup, quote characters and line breaks stay plain text. | - | - | `TC-PLT04-009-S01` | `ST-PLT04-009-FE-02` |
| AC-US-PLT04-009-06 | AC-SEC-PLT-08-06 | Given Send invitation pressed twice (double click, retry), when the second arrives, then there is no second user. | - | - | `TC-PLT04-009-S02` | `ST-PLT04-009-FE-02` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `frontend/src/features/users/components/InviteUserDialog/InviteUserDialog.test.tsx` | Suggested name (not in the LLD). |
| E | `frontend/tests/e2e/invite-user-dialog-009.spec.ts` | Suggested name (not in the LLD). |
| S | `frontend/src/features/users/components/InviteUserDialog/InviteUserDialog.test.tsx` | Suggested name (not in the LLD). |
| UX | `frontend/tests/ux/plt-08.spec.ts` | Suggested name (not in the LLD). |

UX cases (one per screen state, Playwright, owned by the test card `ST-PLT04-009-FE-02`): `UX-PLT-08-add-user`.

## 3. What must exist first

No sub-task of another story is needed first.

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT04-009-FE-02` | every test case of this story as a placeholder: J01, E01, J02, E02, J03, E03, J04, E04, S01, S02 | tests only (`frontend/src/features/users/components/InviteUserDialog/InviteUserDialog.tsx` and the files of section 2) |
| 1 | `ST-PLT04-009-FE-01` | supporting test beside the file | userSchema.ts: inviteUserSchema (zod) |
| 2 | `ST-PLT04-009-FE-04` | supporting test beside the file | useAddPlatformUser.ts: useAddPlatformUser |
| 3 | `ST-PLT04-009-FE-03` | supporting test beside the file | RoleSelect.tsx: RoleSelect |
| 4 | `ST-PLT04-009-FE-02` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT04-009-FE-02`. The card order below is the LLD order.

### ST-PLT04-009-FE-01 inviteUserSchema

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/features/users/schemas/userSchema.ts` - New (not in the skeleton) |
| Classes and methods | inviteUserSchema (zod) |
| What to do | 1. Write `inviteUserSchema` (zod) in `userSchema.ts`. Comfort check; the server decides.<br>2. A comfort check only; the server decides. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `frontend/src/features/users/schemas/userSchema.test.ts`; it carries story US-PLT04-009 and the criteria of the cards that use it. The card is covered by `ST-PLT04-009-FE-02`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT04-009-FE-01); no separate steps table |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`. This card draws no block itself (supporting file: fe schema); the states it serves are add-user. UX test ids: `UX-PLT-08-add-user`, owned by `ST-PLT04-009-FE-02`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-009-FE-02 InviteUserDialog

| Row | Detail |
|---|---|
| Relative size | Medium (several states) |
| Files | `frontend/src/features/users/components/InviteUserDialog/InviteUserDialog.tsx` - New (not in the skeleton) |
| Classes and methods | InviteUserDialog |
| What to do | 1. Build `InviteUserDialog` in `InviteUserDialog.tsx`. Name, e-mail, role; button disabled while the call runs; one call per double click.<br>2. Props in, markup out. Text from the server is shown as plain text (`SafeText` of EPIC-SEC-01); never `dangerouslySetInnerHTML`.<br>3. Add `InviteUserDialog.test.tsx` beside it and the export in `index.ts`. |
| Depends on | `ST-PLT04-009-FE-04` |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT04-009-J01`, `TC-PLT04-009-J02`, `TC-PLT04-009-J03`, `TC-PLT04-009-J04` in `frontend/src/features/users/components/InviteUserDialog/InviteUserDialog.test.tsx`; E: `TC-PLT04-009-E01`, `TC-PLT04-009-E02`, `TC-PLT04-009-E03`, `TC-PLT04-009-E04` in `frontend/tests/e2e/invite-user-dialog-009.spec.ts`; S: `TC-PLT04-009-S01`, `TC-PLT04-009-S02` in `frontend/src/features/users/components/InviteUserDialog/InviteUserDialog.test.tsx` (security suite, saves under `test-results/security/`); UX: `UX-PLT-08-add-user` in `frontend/tests/ux/plt-08.spec.ts` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT04-009-FE-02); no separate steps table |
| OWASP | A03 · AC-SEC-PLT-08-05 · tested here (built in ST-PLT04-002-BE-05, ST-PLT04-008-FE-08): Name, e-mail and role checked by type, length, format; used e-mail refused; plain text everywhere; A04 · AC-SEC-PLT-08-06 · tested here (built in ST-PLT04-002-BE-07): A double click or retry of Send invitation makes one user; repeated resends are limited |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`. Draws: Add platform administrator dialog (state add-user). UX test ids: `UX-PLT-08-add-user` (spec owned by `ST-PLT04-009-FE-02`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | the tests J01, E01, J02, E02, J03, E03, J04, E04, S01, S02 pass; the security test `TC-PLT04-009-S01` of `AC-SEC-PLT-08-05` passes, and `@owasp A03 AC-SEC-PLT-08-05` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-009-S02` of `AC-SEC-PLT-08-06` passes, and `@owasp A04 AC-SEC-PLT-08-06` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Credential question: the form carries an e-mail address, so `method="post"`, name and e-mail only in the body, and a markup test (no `GET`, no value in the address); Not applicable here: branch table, rollback, date rule, identifiers in the path, late call (no such call or shape in this file) |

### ST-PLT04-009-FE-03 RoleSelect

| Row | Detail |
|---|---|
| Relative size | Small (one small component) |
| Files | `frontend/src/features/users/components/RoleSelect/RoleSelect.tsx` - New (not in the skeleton) |
| Classes and methods | RoleSelect |
| What to do | 1. Build `RoleSelect` in `RoleSelect.tsx`. Two roles only; disabled for Support and for the You row.<br>2. Props in, markup out. Text from the server is shown as plain text (`SafeText` of EPIC-SEC-01); never `dangerouslySetInnerHTML`.<br>3. Add `RoleSelect.test.tsx` beside it and the export in `index.ts`. |
| Depends on | `ST-PLT04-009-FE-04` |
| Test first | Supporting test with no TC id of its own: `frontend/src/features/users/components/RoleSelect/RoleSelect.test.tsx`; it carries story US-PLT04-009 and the criteria of the cards that use it. The card is covered by `ST-PLT04-009-FE-02`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT04-009-FE-03); no separate steps table |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`. Draws: Table: Name and e-mail, Role, Second factor, State, Actions; You row (state main); Role list and the This change is not allowed message (state main (blocked-change message)). UX test ids: `UX-PLT-08-add-user` (spec owned by `ST-PLT04-009-FE-02`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-009-FE-04 useAddPlatformUser

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/features/users/hooks/useAddPlatformUser.ts` - New (not in the skeleton) |
| Classes and methods | useAddPlatformUser |
| What to do | 1. Write `useAddPlatformUser` in `useAddPlatformUser.ts` on TanStack Query (rule F8). Sends an Idempotency-Key.<br>2. It calls only the service file of the feature; no direct API call. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `frontend/src/features/users/hooks/useAddPlatformUser.test.ts`; it carries story US-PLT04-009 and the criteria of the cards that use it. The card is covered by `ST-PLT04-009-FE-02`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT04-009-FE-04); no separate steps table |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`. This card draws no block itself (supporting file: hook); the states it serves are add-user. UX test ids: `UX-PLT-08-add-user`, owned by `ST-PLT04-009-FE-02`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401 (to sign-in), 403, 400 (field message), 429 (server message), 500 and network failure (standard message, no figures), late reply after the page changed (dropped): one Vitest case per class, ids `TC-PLT04-009-J01`, `TC-PLT04-009-E01`, `TC-PLT04-009-J03`, `TC-PLT04-009-E03`, `TC-PLT04-009-J04`, `TC-PLT04-009-E04`, `TC-PLT04-009-S01`; Not applicable here: rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT04-009-FE-01` | - | supporting | `frontend/src/features/users/schemas/userSchema.ts` | 6.8 Slice H - PLT-08 table, add, pending, unlock, role, remove, Support (US-PLT04-008 to 014, front end) |
| `ST-PLT04-009-FE-02` | AC-US-PLT04-009-01, AC-US-PLT04-009-02, AC-US-PLT04-009-03, AC-US-PLT04-009-04, AC-US-PLT04-009-05, AC-US-PLT04-009-06 | J01, E01, J02, E02, J03, E03, J04, E04, S01, S02 | `frontend/src/features/users/components/InviteUserDialog/InviteUserDialog.tsx` | 6.8 Slice H - PLT-08 table, add, pending, unlock, role, remove, Support (US-PLT04-008 to 014, front end) |
| `ST-PLT04-009-FE-03` | - | supporting | `frontend/src/features/users/components/RoleSelect/RoleSelect.tsx` | 6.8 Slice H - PLT-08 table, add, pending, unlock, role, remove, Support (US-PLT04-008 to 014, front end) |
| `ST-PLT04-009-FE-04` | - | supporting | `frontend/src/features/users/hooks/useAddPlatformUser.ts` | 6.8 Slice H - PLT-08 table, add, pending, unlock, role, remove, Support (US-PLT04-008 to 014, front end) |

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
| 1 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
