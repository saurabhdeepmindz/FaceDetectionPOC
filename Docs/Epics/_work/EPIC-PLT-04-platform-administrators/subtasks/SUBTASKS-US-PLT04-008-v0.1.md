# Sub-tasks US-PLT04-008 Super Administrator reads the table of platform administrators

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT04-008 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT04-008 Super Administrator reads the table of platform administrators (FE) |
| Epic | EPIC-PLT-04 Platform administrators |
| Goal | As a Platform Super Administrator, I want a table of platform administrators with role, second factor and state, so that I can see who has access and who needs help. |
| Built from | `LLD-EPIC-PLT-04-platform-administrators-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT04-008; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: none; uses: C-PLT04-01 |
| Sub-tasks | 12 cards (008-FE-01, 008-FE-02, 008-FE-03, 008-FE-04, 008-FE-05, 008-FE-06, 008-FE-07, 008-FE-08, 008-FE-09, 008-FE-10, 008-FE-11, 008-FE-12) |
| Security criteria | 1 of 5 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

HF page: `HF-PLT-08-platform-administrator-users.html` states main.

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT04-008-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (Vitest) | End-to-end E (Playwright) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT04-008-01 | AC-PLT-08-01 | Given a Super Administrator, when the page opens, then it lists every platform administrator with name and e-mail, role (Super Administrator or View-only Support), second factor (Registered or Not registered), state (Active, Locked or Invite pending) and the actions for that row. | `TC-PLT04-008-J01` | `TC-PLT04-008-E01` | - | `ST-PLT04-008-FE-09` |
| AC-US-PLT04-008-02 | AC-PLT-08-07 | Given an account that was locked by five wrong sign-in attempts, when the row is read, then the state is Locked and the action is Unlock. | `TC-PLT04-008-J02` | `TC-PLT04-008-E02` | - | `ST-PLT04-008-FE-07` |
| AC-US-PLT04-008-03 | AC-PLT-08-12 | {blue}Given the row of the signed-in person, when the table is read, then it shows 'You' and offers no Remove or Unlock for that row.{/blue} | `TC-PLT04-008-J03` | `TC-PLT04-008-E03` | - | `ST-PLT04-008-FE-07` |
| AC-US-PLT04-008-04 | AC-PLT-08-15 | Given any action of a platform administrator, when it happens, then it is recorded with the user, the time and the action, and the page states this. | `TC-PLT04-008-J04` | `TC-PLT04-008-E04` | - | `ST-PLT04-008-FE-07` |
| AC-US-PLT04-008-05 | AC-SEC-PLT-08-05 | Given a name or e-mail that holds markup, quote characters or line breaks, when it is shown in the table, then it stays plain text. | - | - | `TC-PLT04-008-S01` | `ST-PLT04-008-FE-08` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `frontend/src/features/users/components/PlatformUsersPage/PlatformUsersPage.test.tsx` | Suggested name (not in the LLD). |
| E | `frontend/tests/e2e/platform-users-page-008.spec.ts` | Suggested name (not in the LLD). |
| S | `frontend/src/features/users/components/PlatformUsersTable/PlatformUsersTable.test.tsx` | Suggested name (not in the LLD). |
| UX | `frontend/tests/ux/plt-08.spec.ts` | Suggested name (not in the LLD). |

UX cases (one per screen state, Playwright, owned by the test card `ST-PLT04-008-FE-07`): `UX-PLT-08-main`.

## 3. What must exist first

Sub-tasks of other stories of this epic that these cards use (build them first, or use the stand-in named on the card):

| Sub-task | What | Needed by |
|---|---|---|
| `ST-PLT04-001-BE-01` | `backend/libs/accounts/enums/platform_role_enum.py` (PlatformRole) | `ST-PLT04-008-FE-12` |

Platform and other-epic classes reused (not rebuilt here; each card names what it calls):

- Reuse PlatformShell (EPIC-PLT-03, DR-06)
- Reuse SafeText (EPIC-SEC-01, DR-06)
- Reuse ViewerNote (EPIC-TEN-01, DR-06)
- Reuse console output rule (EPIC-SEC-01)
- Reuse the ported tokens and base styles (EPIC-LGN-01, DR-06)

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT04-008-FE-07` | every test case of this story as a placeholder: J01, E01, J02, E02, J03, E03, J04, E04, S01 | tests only (`frontend/src/features/users/components/PlatformUsersPage/PlatformUsersPage.tsx` and the files of section 2) |
| 1 | `ST-PLT04-008-FE-01` | supporting test beside the file | style sheet port: design tokens, base styles |
| 2 | `ST-PLT04-008-FE-02` | supporting test beside the file | PlatformShell.tsx: PlatformShell |
| 3 | `ST-PLT04-008-FE-04` | supporting test beside the file | addressMap.ts: ROUTES.platformUsers |
| 4 | `ST-PLT04-008-FE-03` | supporting test beside the file | Pill.tsx: Pill |
| 5 | `ST-PLT04-008-FE-12` | supporting test beside the file | user.types.ts: PlatformUser, PlatformRole, UserState |
| 6 | `ST-PLT04-008-FE-11` | supporting test beside the file | users.service.ts: listPlatformUsers, addPlatformUser, resendInvitation, unlockUser, changeRole, removeUser |
| 7 | `ST-PLT04-008-FE-10` | supporting test beside the file | usePlatformUsers.ts: usePlatformUsers |
| 8 | `ST-PLT04-008-FE-08` | S01 | PlatformUsersTable.tsx: PlatformUsersTable.render |
| 9 | `ST-PLT04-008-FE-09` | J01, E01 | LastSuperAdminBanner.tsx: LastSuperAdminBanner |
| 10 | `ST-PLT04-008-FE-06` | supporting test beside the file | PlatformUsersRoute.tsx: PlatformUsersRoute |
| 11 | `ST-PLT04-008-FE-05` | supporting test beside the file | page.tsx: page (thin) |
| 12 | `ST-PLT04-008-FE-07` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT04-008-FE-07`. The card order below is the LLD order.

### ST-PLT04-008-FE-01 HF style sheet port (tokens and base styles)

| Row | Detail |
|---|---|
| Relative size | Medium (one screen or one job) |
| Files | `frontend/tokens/ and frontend/src/styles/ (port of hf-tokens.css, hf-ui.css)` - Reuse (ported once by EPIC-LGN-01). LLD says Reuse (IA 01 port); if not yet ported this sub-task does it; the register wins (DR-06) |
| Classes and methods | design tokens, base styles |
| What to do | 1. Do not port the style sheets. Use the tokens and base styles ported by EPIC-LGN-01 (DR-06).<br>2. Check that the tokens PLT-08 uses exist (state pills Active, Locked, Invite pending, second-factor Registered or Not registered, banner, dialog). If one is missing, ask EPIC-LGN-01; no private copy. |
| Depends on | Reuse the ported tokens and base styles (EPIC-LGN-01, DR-06) |
| Test first | Supporting test with no TC id of its own: `frontend/tokens/ and frontend/src/styles/ (port of hf-tokens.css, hf-ui.test.tsx`; it carries story US-PLT04-008 and the criteria of the cards that use it. The card is covered by `ST-PLT04-008-FE-07`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT04-008-FE-01); no separate steps table |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`: the frame and style sheet of every state (main); not drawn by this card. UX ids: `UX-PLT-08-main`, proved by `ST-PLT04-008-FE-07`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-008-FE-02 PlatformShell

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/components/layout/PlatformShell/PlatformShell.tsx` - Reuse |
| Classes and methods | PlatformShell |
| What to do | 1. Build `PlatformShell` (frame: side menu, top bar, breadcrumb) in `PlatformShell.tsx`. Frame; not drawn here.<br>2. Takes the page as children; no page logic. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `frontend/src/components/layout/PlatformShell/PlatformShell.test.tsx`; it carries story US-PLT04-008 and the criteria of the cards that use it. The card is covered by `ST-PLT04-008-FE-07`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT04-008-FE-02); no separate steps table |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`: the frame and style sheet of every state (main); not drawn by this card. UX ids: `UX-PLT-08-main`, proved by `ST-PLT04-008-FE-07`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-008-FE-03 Pill

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/components/ui/Pill/Pill.tsx` - New (not in the skeleton) |
| Classes and methods | Pill |
| What to do | 1. Build `Pill` in `Pill.tsx`. State labels. Shared with EPIC-PLT-03.<br>2. Presentational only: props in, markup out. Text from the server is drawn through `SafeText` (EPIC-SEC-01). |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `frontend/src/components/ui/Pill/Pill.test.tsx`; it carries story US-PLT04-008 and the criteria of the cards that use it. The card is covered by `ST-PLT04-008-FE-07`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT04-008-FE-03); no separate steps table |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`. Draws: Table: Name and e-mail, Role, Second factor, State, Actions; You row (state main). UX test ids: `UX-PLT-08-main` (spec owned by `ST-PLT04-008-FE-07`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-008-FE-04 ROUTES

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/constants/addressMap.ts` - New (not in the skeleton) |
| Classes and methods | ROUTES.platformUsers |
| What to do | 1. Add the route constants `ROUTES.platformUsers` to `addressMap.ts` (rule F18: one place for addresses). /administration/platformusers (F18). |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `frontend/src/constants/addressMap.test.tsx`; it carries story US-PLT04-008 and the criteria of the cards that use it. The card is covered by `ST-PLT04-008-FE-07`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT04-008-FE-04); no separate steps table |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`. This card draws no block itself (supporting file: constants); the states it serves are main. UX test ids: `UX-PLT-08-main`, owned by `ST-PLT04-008-FE-07`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-008-FE-05 page route platformusers

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/app/(platform)/administration/platformusers/page.tsx` - New (not in the skeleton) |
| Classes and methods | page (thin) |
| What to do | 1. Create the route file `page.tsx`: thin, it only renders the page component of this story. Renders PlatformUsersRoute.<br>2. No data call and no logic here. |
| Depends on | `ST-PLT04-008-FE-06`; `ST-PLT04-008-FE-07` |
| Test first | Supporting test with no TC id of its own: `frontend/src/app/(platform)/administration/platformusers/page.test.tsx`; it carries story US-PLT04-008 and the criteria of the cards that use it. The card is covered by `ST-PLT04-008-FE-07`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT04-008-FE-05); no separate steps table |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`. This card draws no block itself (supporting file: app page); the states it serves are main. UX test ids: `UX-PLT-08-main`, owned by `ST-PLT04-008-FE-07`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-008-FE-06 PlatformUsersRoute

| Row | Detail |
|---|---|
| Relative size | Medium (one screen or one job) |
| Files | `frontend/src/features/users/components/PlatformUsersRoute/PlatformUsersRoute.tsx` - New (not in the skeleton) |
| Classes and methods | PlatformUsersRoute |
| What to do | 1. Build `PlatformUsersRoute` in `PlatformUsersRoute.tsx`: it reads the address query values (rule F3) and renders the page with them. Reads cursor from the address (F3). |
| Depends on | `ST-PLT04-008-FE-08`; `ST-PLT04-008-FE-09`; `ST-PLT04-008-FE-10`; `ST-PLT04-008-FE-11`; `ST-PLT04-008-FE-12` |
| Test first | Supporting test with no TC id of its own: `frontend/src/features/users/components/PlatformUsersRoute/PlatformUsersRoute.test.tsx`; it carries story US-PLT04-008 and the criteria of the cards that use it. The card is covered by `ST-PLT04-008-FE-07`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT04-008-FE-06); no separate steps table |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`. This card draws no block itself (supporting file: route); the states it serves are main. UX test ids: `UX-PLT-08-main`, owned by `ST-PLT04-008-FE-07`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-008-FE-07 PlatformUsersPage

| Row | Detail |
|---|---|
| Relative size | Medium (one screen or one job) |
| Files | `frontend/src/features/users/components/PlatformUsersPage/PlatformUsersPage.tsx` - New (not in the skeleton) |
| Classes and methods | PlatformUsersPage |
| What to do | 1. Build `PlatformUsersPage` in `PlatformUsersPage.tsx`. Banner, table, action-record line; chooses the Support variant from the session role.<br>2. The page decides nothing: it draws what the hook returns and picks the state (main, empty, error) from the reply.<br>3. A 401 sends the user to sign-in; any other failure shows the standard message and no figures. |
| Depends on | `ST-PLT04-008-FE-08`; `ST-PLT04-008-FE-09`; `ST-PLT04-008-FE-10`; `ST-PLT04-008-FE-11`; `ST-PLT04-008-FE-12`; Reuse PlatformShell (EPIC-PLT-03, DR-06); Reuse ViewerNote (EPIC-TEN-01, DR-06) |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT04-008-J01`, `TC-PLT04-008-J02`, `TC-PLT04-008-J03`, `TC-PLT04-008-J04` in `frontend/src/features/users/components/PlatformUsersPage/PlatformUsersPage.test.tsx`; E: `TC-PLT04-008-E01`, `TC-PLT04-008-E02`, `TC-PLT04-008-E03`, `TC-PLT04-008-E04` in `frontend/tests/e2e/platform-users-page-008.spec.ts`; S: `TC-PLT04-008-S01` in `frontend/src/features/users/components/PlatformUsersTable/PlatformUsersTable.test.tsx` (security suite, saves under `test-results/security/`); UX: `UX-PLT-08-main` in `frontend/tests/ux/plt-08.spec.ts` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT04-008-FE-07); no separate steps table |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`. Draws: Title, subtitle, P-D8 banner, action-record line (state main). UX test ids: `UX-PLT-08-main` (spec owned by `ST-PLT04-008-FE-07`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | the tests J01, E01, J02, E02, J03, E03, J04, E04, S01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-008-FE-08 PlatformUsersTable

| Row | Detail |
|---|---|
| Relative size | Medium (several states) |
| Files | `frontend/src/features/users/components/PlatformUsersTable/PlatformUsersTable.tsx` - New (not in the skeleton) |
| Classes and methods | PlatformUsersTable.render |
| What to do | 1. Build `PlatformUsersTable` in `PlatformUsersTable.tsx`. Name and e-mail as text; You row without actions.<br>2. Props in, markup out. Text from the server is shown as plain text (`SafeText` of EPIC-SEC-01); never `dangerouslySetInnerHTML`.<br>3. Add `PlatformUsersTable.test.tsx` beside it and the export in `index.ts`. |
| Depends on | `ST-PLT04-008-FE-03`; `ST-PLT04-008-FE-10`; `ST-PLT04-008-FE-12`; Reuse console output rule (EPIC-SEC-01); Reuse SafeText (EPIC-SEC-01, DR-06) |
| Test first | `TC-PLT04-008-S01` (write first from the pack; they fail before the code). Test file: `frontend/src/features/users/components/PlatformUsersTable/PlatformUsersTable.test.tsx` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT04-008-FE-08); no separate steps table |
| OWASP | A03 · AC-SEC-PLT-08-05 · Name and e-mail with markup, quotes or line breaks shown as text in the table |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`. Draws: Table: Name and e-mail, Role, Second factor, State, Actions; You row (state main); Remove action (state main). UX test ids: `UX-PLT-08-main` (spec owned by `ST-PLT04-008-FE-07`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | the tests S01 pass; the security test `TC-PLT04-008-S01` of `AC-SEC-PLT-08-05` passes, and `@owasp A03 AC-SEC-PLT-08-05` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-008-FE-09 LastSuperAdminBanner

| Row | Detail |
|---|---|
| Relative size | Small (one small component) |
| Files | `frontend/src/features/users/components/LastSuperAdminBanner/LastSuperAdminBanner.tsx` - New (not in the skeleton) |
| Classes and methods | LastSuperAdminBanner |
| What to do | 1. Build `LastSuperAdminBanner` in `LastSuperAdminBanner.tsx`. The P-D8 banner.<br>2. Props in, markup out. Text from the server is shown as plain text (`SafeText` of EPIC-SEC-01); never `dangerouslySetInnerHTML`.<br>3. Add `LastSuperAdminBanner.test.tsx` beside it and the export in `index.ts`. |
| Depends on | `ST-PLT04-008-FE-03`; `ST-PLT04-008-FE-10`; `ST-PLT04-008-FE-12` |
| Test first | `TC-PLT04-008-J01`, `TC-PLT04-008-E01` (write first from the pack; they fail before the code). Test file: `frontend/src/features/users/components/LastSuperAdminBanner/LastSuperAdminBanner.test.tsx` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT04-008-FE-09); no separate steps table |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`. Draws: Title, subtitle, P-D8 banner, action-record line (state main). UX test ids: `UX-PLT-08-main` (spec owned by `ST-PLT04-008-FE-07`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | the tests J01, E01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-008-FE-10 usePlatformUsers

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/features/users/hooks/usePlatformUsers.ts` - New (not in the skeleton) |
| Classes and methods | usePlatformUsers |
| What to do | 1. Write `usePlatformUsers` in `usePlatformUsers.ts` on TanStack Query (rule F8). Query; also users.keys.ts (shared with EPIC-TEN-09).<br>2. It calls only the service file of the feature; no direct API call. |
| Depends on | `ST-PLT04-008-FE-11`; `ST-PLT04-008-FE-12` |
| Test first | Supporting test with no TC id of its own: `frontend/src/features/users/hooks/usePlatformUsers.test.ts`; it carries story US-PLT04-008 and the criteria of the cards that use it. The card is covered by `ST-PLT04-008-FE-07`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT04-008-FE-10); no separate steps table |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`. This card draws no block itself (supporting file: hook); the states it serves are main. UX test ids: `UX-PLT-08-main`, owned by `ST-PLT04-008-FE-07`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401 (to sign-in), 403, 400 (field message), 429 (server message), 500 and network failure (standard message, no figures), late reply after the page changed (dropped): one Vitest case per class, ids `TC-PLT04-008-J01`, `TC-PLT04-008-E01`, `TC-PLT04-008-J02`, `TC-PLT04-008-E02`; Not applicable here: rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-008-FE-11 listPlatformUsers

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/features/users/services/users.service.ts` - New (not in the skeleton) |
| Classes and methods | listPlatformUsers, addPlatformUser, resendInvitation, unlockUser, changeRole, removeUser |
| What to do | 1. Write `listPlatformUsers` in `users.service.ts`. Only file that calls the api-client for these routes (F8).<br>2. The only file of the feature that calls the shared `ApiClient` (EPIC-LGN-01); one function per route. |
| Depends on | `ST-PLT04-008-FE-12`; Reuse ApiClient (EPIC-LGN-01, DR-06) |
| Test first | Supporting test with no TC id of its own: `frontend/src/features/users/services/users.service.test.ts`; it carries story US-PLT04-008 and the criteria of the cards that use it. The card is covered by `ST-PLT04-008-FE-07`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT04-008-FE-11); no separate steps table |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`. This card draws no block itself (supporting file: fe service); the states it serves are main. UX test ids: `UX-PLT-08-main`, owned by `ST-PLT04-008-FE-07`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401 (to sign-in), 403, 400 (field message), 429 (server message), 500 and network failure (standard message, no figures), late reply after the page changed (dropped): one Vitest case per class, ids `TC-PLT04-008-J01`, `TC-PLT04-008-E01`, `TC-PLT04-008-J02`, `TC-PLT04-008-E02`; Late call: a reply that arrives after sign-out or after the dialog closed is dropped, and the page is not updated; one Vitest case; Not applicable here: rollback, date rule, identifiers in the path, credential question (no such call or shape in this file) |

### ST-PLT04-008-FE-12 PlatformUser

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/features/users/types/user.types.ts` - New (not in the skeleton) |
| Classes and methods | PlatformUser, PlatformRole, UserState |
| What to do | 1. Write the types `PlatformUser, PlatformRole, UserState` in `user.types.ts` to match the contract reply.  |
| Depends on | `ST-PLT04-001-BE-01` |
| Test first | Supporting test with no TC id of its own: `frontend/src/features/users/types/user.types.test.ts`; it carries story US-PLT04-008 and the criteria of the cards that use it. The card is covered by `ST-PLT04-008-FE-07`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT04-008-FE-12); no separate steps table |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`. This card draws no block itself (supporting file: types); the states it serves are main. UX test ids: `UX-PLT-08-main`, owned by `ST-PLT04-008-FE-07`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT04-008-FE-01` | - | supporting | `frontend/tokens/ and frontend/src/styles/ (port of hf-tokens.css, hf-ui.css)` | 6.0 Foundation (shared, thin) |
| `ST-PLT04-008-FE-02` | - | supporting | `frontend/src/components/layout/PlatformShell/PlatformShell.tsx` | 6.0 Foundation (shared, thin) |
| `ST-PLT04-008-FE-03` | - | supporting | `frontend/src/components/ui/Pill/Pill.tsx` | 6.0 Foundation (shared, thin) |
| `ST-PLT04-008-FE-04` | - | supporting | `frontend/src/constants/addressMap.ts` | 6.0 Foundation (shared, thin) |
| `ST-PLT04-008-FE-05` | - | supporting | `frontend/src/app/(platform)/administration/platformusers/page.tsx` | 6.8 Slice H - PLT-08 table, add, pending, unlock, role, remove, Support (US-PLT04-008 to 014, front end) |
| `ST-PLT04-008-FE-06` | - | supporting | `frontend/src/features/users/components/PlatformUsersRoute/PlatformUsersRoute.tsx` | 6.8 Slice H - PLT-08 table, add, pending, unlock, role, remove, Support (US-PLT04-008 to 014, front end) |
| `ST-PLT04-008-FE-07` | AC-US-PLT04-008-01, AC-US-PLT04-008-02, AC-US-PLT04-008-03, AC-US-PLT04-008-04, AC-US-PLT04-008-05 | J01, E01, J02, E02, J03, E03, J04, E04, S01 | `frontend/src/features/users/components/PlatformUsersPage/PlatformUsersPage.tsx` | 6.8 Slice H - PLT-08 table, add, pending, unlock, role, remove, Support (US-PLT04-008 to 014, front end) |
| `ST-PLT04-008-FE-08` | AC-US-PLT04-008-05 | S01 | `frontend/src/features/users/components/PlatformUsersTable/PlatformUsersTable.tsx` | 6.8 Slice H - PLT-08 table, add, pending, unlock, role, remove, Support (US-PLT04-008 to 014, front end) |
| `ST-PLT04-008-FE-09` | AC-US-PLT04-008-01 | J01, E01 | `frontend/src/features/users/components/LastSuperAdminBanner/LastSuperAdminBanner.tsx` | 6.8 Slice H - PLT-08 table, add, pending, unlock, role, remove, Support (US-PLT04-008 to 014, front end) |
| `ST-PLT04-008-FE-10` | - | supporting | `frontend/src/features/users/hooks/usePlatformUsers.ts` | 6.8 Slice H - PLT-08 table, add, pending, unlock, role, remove, Support (US-PLT04-008 to 014, front end) |
| `ST-PLT04-008-FE-11` | - | supporting | `frontend/src/features/users/services/users.service.ts` | 6.8 Slice H - PLT-08 table, add, pending, unlock, role, remove, Support (US-PLT04-008 to 014, front end) |
| `ST-PLT04-008-FE-12` | - | supporting | `frontend/src/features/users/types/user.types.ts` | 6.8 Slice H - PLT-08 table, add, pending, unlock, role, remove, Support (US-PLT04-008 to 014, front end) |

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
| 1 | `ST-PLT04-008-FE-01`: LLD says Reuse (IA 01 port); if not yet ported this sub-task does it; the register (DR-06) says EPIC-LGN-01 ports the style sheets first; no epic repeats the port. | {blue}Follow the register; the LLD v0.2 folds it in.{/blue} | - |
| 2 | `ST-PLT04-008-FE-04`: `addressMap.ts` does not exist in the skeleton; DR-06 makes EPIC-LGN-01 create it first. | {blue}Extend it; add only `ROUTES.platformUsers`.{/blue} | - |
| 3 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
