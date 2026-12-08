# Sub-tasks US-PLT04-012 Super Administrator changes the role of a colleague

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT04-012 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT04-012 Super Administrator changes the role of a colleague (FE) |
| Epic | EPIC-PLT-04 Platform administrators |
| Goal | As a Platform Super Administrator, I want to change a colleague's role after a confirmation that names the new role, so that nobody is demoted by a stray click. |
| Built from | `LLD-EPIC-PLT-04-platform-administrators-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT04-012; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: none; uses: C-PLT04-05 |
| Sub-tasks | 3 cards (012-FE-01, 012-FE-02, 012-FE-03) |
| Security criteria | 1 of 3 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

HF page: `HF-PLT-08-platform-administrator-users.html` states main (blocked-change message).

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT04-012-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (Vitest) | End-to-end E (Playwright) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT04-012-01 | AC-PLT-08-09 | Given the last active Super Administrator (locked accounts do not count), when someone tries to change their role to View-only Support, then the change is refused, the role goes back, and the message 'This change is not allowed' says to make another administrator a Super Administrator first (decision P-D8). | `TC-PLT04-012-J01` | `TC-PLT04-012-E01` | - | `ST-PLT04-012-FE-01`, `ST-PLT04-012-FE-02` |
| AC-US-PLT04-012-02 | AC-PLT-08-10 | {blue}Given a Super Administrator, when they change the role of another user in the table and confirm, then the new role applies from that user's next request.{/blue} | `TC-PLT04-012-J02` | `TC-PLT04-012-E02` | - | `ST-PLT04-012-FE-01`, `ST-PLT04-012-FE-02` |
| AC-US-PLT04-012-03 | AC-SEC-PLT-08-04 | Given a request that sets a role other than the two listed, or that carries a role for a different user than the one named, when the server refuses it, then the page shows the refusal and the role goes back; a user cannot raise their own role. | - | - | `TC-PLT04-012-S01` | `ST-PLT04-012-FE-02` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `frontend/src/features/users/components/BlockedChangeMessage/BlockedChangeMessage.test.tsx` | Suggested name (not in the LLD). |
| E | `frontend/tests/e2e/blocked-change-message-012.spec.ts` | Suggested name (not in the LLD). |
| S | `frontend/src/features/users/components/BlockedChangeMessage/BlockedChangeMessage.test.tsx` | Suggested name (not in the LLD). |
| UX | `frontend/tests/ux/plt-08.spec.ts` | Suggested name (not in the LLD). |

UX cases (one per screen state, Playwright, owned by the test card `ST-PLT04-012-FE-02`): `UX-PLT-08-main-blocked-change`.

## 3. What must exist first

No sub-task of another story is needed first.

Platform and other-epic classes reused (not rebuilt here; each card names what it calls):

- Reuse ConfirmWithReason (EPIC-SEC-01, DR-06) as the base of the confirm dialog

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT04-012-FE-02` | every test case of this story as a placeholder: J01, E01, J02, E02, S01 | tests only (`frontend/src/features/users/components/BlockedChangeMessage/BlockedChangeMessage.tsx` and the files of section 2) |
| 1 | `ST-PLT04-012-FE-03` | supporting test beside the file | useChangeRole.ts: useChangeRole |
| 2 | `ST-PLT04-012-FE-01` | J01, E01, J02, E02 | ConfirmChangeDialog.tsx: ConfirmChangeDialog |
| 3 | `ST-PLT04-012-FE-02` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT04-012-FE-02`. The card order below is the LLD order.

### ST-PLT04-012-FE-01 ConfirmChangeDialog

| Row | Detail |
|---|---|
| Relative size | Medium (several states) |
| Files | `frontend/src/features/users/components/ConfirmChangeDialog/ConfirmChangeDialog.tsx` - New (not in the skeleton) |
| Classes and methods | ConfirmChangeDialog |
| What to do | 1. Build `ConfirmChangeDialog` in `ConfirmChangeDialog.tsx`. Names the person and the new role or the removal (suggested; the HF page shows none).<br>2. Props in, markup out. Text from the server is shown as plain text (`SafeText` of EPIC-SEC-01); never `dangerouslySetInnerHTML`.<br>3. Add `ConfirmChangeDialog.test.tsx` beside it and the export in `index.ts`. |
| Depends on | `ST-PLT04-012-FE-03`; Reuse ConfirmWithReason (EPIC-SEC-01, DR-06) as the base of the confirm dialog |
| Test first | `TC-PLT04-012-J01`, `TC-PLT04-012-E01`, `TC-PLT04-012-J02`, `TC-PLT04-012-E02` (write first from the pack; they fail before the code). Test file: `frontend/src/features/users/components/ConfirmChangeDialog/ConfirmChangeDialog.test.tsx` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT04-012-FE-01); no separate steps table |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`. Draws: Remove action (state main). UX test ids: `UX-PLT-08-main-blocked-change` (spec owned by `ST-PLT04-012-FE-02`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | the tests J01, E01, J02, E02 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-012-FE-02 BlockedChangeMessage

| Row | Detail |
|---|---|
| Relative size | Small (one small component) |
| Files | `frontend/src/features/users/components/BlockedChangeMessage/BlockedChangeMessage.tsx` - New (not in the skeleton) |
| Classes and methods | BlockedChangeMessage |
| What to do | 1. Build `BlockedChangeMessage` in `BlockedChangeMessage.tsx`. This change is not allowed; role goes back.<br>2. Props in, markup out. Text from the server is shown as plain text (`SafeText` of EPIC-SEC-01); never `dangerouslySetInnerHTML`.<br>3. Add `BlockedChangeMessage.test.tsx` beside it and the export in `index.ts`. |
| Depends on | `ST-PLT04-012-FE-03` |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT04-012-J01`, `TC-PLT04-012-J02` in `frontend/src/features/users/components/BlockedChangeMessage/BlockedChangeMessage.test.tsx`; E: `TC-PLT04-012-E01`, `TC-PLT04-012-E02` in `frontend/tests/e2e/blocked-change-message-012.spec.ts`; S: `TC-PLT04-012-S01` in `frontend/src/features/users/components/BlockedChangeMessage/BlockedChangeMessage.test.tsx` (security suite, saves under `test-results/security/`); UX: `UX-PLT-08-main-blocked-change` in `frontend/tests/ux/plt-08.spec.ts` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT04-012-FE-02); no separate steps table |
| OWASP | A01 · AC-SEC-PLT-08-04 · tested here (built in ST-PLT04-005-BE-03): Role limited to the two values; the role body is for the user named in the path; nobody raises their own role |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`. Draws: Role list and the This change is not allowed message (state main (blocked-change message)). UX test ids: `UX-PLT-08-main-blocked-change` (spec owned by `ST-PLT04-012-FE-02`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | the tests J01, E01, J02, E02, S01 pass; the security test `TC-PLT04-012-S01` of `AC-SEC-PLT-08-04` passes, and `@owasp A01 AC-SEC-PLT-08-04` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-012-FE-03 useChangeRole

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/features/users/hooks/useChangeRole.ts` - New (not in the skeleton) |
| Classes and methods | useChangeRole |
| What to do | 1. Write `useChangeRole` in `useChangeRole.ts` on TanStack Query (rule F8). <br>2. It calls only the service file of the feature; no direct API call. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `frontend/src/features/users/hooks/useChangeRole.test.ts`; it carries story US-PLT04-012 and the criteria of the cards that use it. The card is covered by `ST-PLT04-012-FE-02`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT04-012-FE-03); no separate steps table |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`. This card draws no block itself (supporting file: hook); the states it serves are main (blocked-change message). UX test ids: `UX-PLT-08-main-blocked-change`, owned by `ST-PLT04-012-FE-02`. |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401 (to sign-in), 403, 400 (field message), 429 (server message), 500 and network failure (standard message, no figures), late reply after the page changed (dropped): one Vitest case per class, ids `TC-PLT04-012-J01`, `TC-PLT04-012-E01`, `TC-PLT04-012-S01`; Late call: a reply that arrives after sign-out or after the dialog closed is dropped, and the page is not updated; one Vitest case; Not applicable here: rollback, date rule, identifiers in the path, credential question (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT04-012-FE-01` | AC-US-PLT04-012-01, AC-US-PLT04-012-02 | J01, E01, J02, E02 | `frontend/src/features/users/components/ConfirmChangeDialog/ConfirmChangeDialog.tsx` | 6.8 Slice H - PLT-08 table, add, pending, unlock, role, remove, Support (US-PLT04-008 to 014, front end) |
| `ST-PLT04-012-FE-02` | AC-US-PLT04-012-01, AC-US-PLT04-012-02, AC-US-PLT04-012-03 | J01, E01, J02, E02, S01 | `frontend/src/features/users/components/BlockedChangeMessage/BlockedChangeMessage.tsx` | 6.8 Slice H - PLT-08 table, add, pending, unlock, role, remove, Support (US-PLT04-008 to 014, front end) |
| `ST-PLT04-012-FE-03` | - | supporting | `frontend/src/features/users/hooks/useChangeRole.ts` | 6.8 Slice H - PLT-08 table, add, pending, unlock, role, remove, Support (US-PLT04-008 to 014, front end) |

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
| 1 | TBD-PLT04-03: Role change and remove are not in FR-005.2 (from FRD). | {blue}Stand-in until it exists: Built as suggested; can be switched off in the router include{/blue} | - |
| 2 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
