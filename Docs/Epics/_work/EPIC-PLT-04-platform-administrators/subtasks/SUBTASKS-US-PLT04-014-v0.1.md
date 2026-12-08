# Sub-tasks US-PLT04-014 Platform View-only Support reads the list but cannot manage administrators

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT04-014 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT04-014 Platform View-only Support reads the list but cannot manage administrators (FE) |
| Epic | EPIC-PLT-04 Platform administrators |
| Goal | As a Platform View-only Support user, I want to see the list and be told what my role cannot do, so that I am not offered actions that will be refused. |
| Built from | `LLD-EPIC-PLT-04-platform-administrators-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT04-014; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: none; uses: C-PLT04-01 |
| Sub-tasks | 1 cards (014-FE-01) |
| Security criteria | 1 of 2 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

HF page: `HF-PLT-08-platform-administrator-users.html` states main (View-only Support variant).

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT04-014-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (Vitest) | End-to-end E (Playwright) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT04-014-01 | AC-PLT-08-13 | Given a View-only Support user, when they open the page, then they see the list and a note that adding, unlocking and changing administrators are not available to their role; Add platform administrator, Unlock, Remove and Send again are not shown and the role lists are disabled (decision P-D7). | `TC-PLT04-014-J01` | `TC-PLT04-014-E01` | - | `ST-PLT04-014-FE-01` |
| AC-US-PLT04-014-02 | AC-SEC-PLT-08-01 | Given a user who is not a Platform Super Administrator, when they call add, send again, unlock, change role or remove directly, then the server refuses and the page shows the standard refusal message; the hidden button is not the control. | - | - | `TC-PLT04-014-S01` | `ST-PLT04-014-FE-01` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `frontend/src/features/users/components/SupportNote/SupportNote.test.tsx` | Suggested name (not in the LLD). |
| E | `frontend/tests/e2e/support-note-014.spec.ts` | Suggested name (not in the LLD). |
| S | `frontend/src/features/users/components/SupportNote/SupportNote.test.tsx` | Suggested name (not in the LLD). |
| UX | `frontend/tests/ux/plt-08.spec.ts` | Suggested name (not in the LLD). |

UX cases (one per screen state, Playwright, owned by the test card `ST-PLT04-014-FE-01`): `UX-PLT-08-main-view-only-support`.

## 3. What must exist first

No sub-task of another story is needed first.

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT04-014-FE-01` | every test case of this story as a placeholder: J01, E01, S01 | tests only (`frontend/src/features/users/components/SupportNote/SupportNote.tsx` and the files of section 2) |
| 1 | `ST-PLT04-014-FE-01` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT04-014-FE-01`. The card order below is the LLD order.

### ST-PLT04-014-FE-01 SupportNote

| Row | Detail |
|---|---|
| Relative size | Small (one small component) |
| Files | `frontend/src/components/console/ViewerNote/ViewerNote.tsx` - Reuse (built by EPIC-TEN-01). LLD says New `SupportNote` in `features/users/components/SupportNote`; the register wins (DR-06, DR-01) |
| Classes and methods | ViewerNote |
| What to do | 1. Use `ViewerNote` of EPIC-TEN-01 on `PlatformUsersPage` for a View-only Support user, with the HF Support-variant wording.<br>2. For that role: hide the Add, Send again, Unlock, Remove actions and disable the role lists (`RoleSelect` disabled). The server still refuses every change route (AC-SEC-PLT-08-01); the hidden button is not the control.<br>3. No new file is created by this card; it adds the use of the shared note and its test. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT04-014-J01` in `frontend/src/features/users/components/SupportNote/SupportNote.test.tsx`; E: `TC-PLT04-014-E01` in `frontend/tests/e2e/support-note-014.spec.ts`; S: `TC-PLT04-014-S01` in `frontend/src/features/users/components/SupportNote/SupportNote.test.tsx` (security suite, saves under `test-results/security/`); UX: `UX-PLT-08-main-view-only-support` in `frontend/tests/ux/plt-08.spec.ts` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT04-014-FE-01); no separate steps table |
| OWASP | A01, A09 · AC-SEC-PLT-08-01 · tested here (built in ST-PLT04-001-BE-11): Only a Super Administrator may add, resend, unlock, change role or remove; Support, tenant roles and no session are refused; tenant credentials never reach the platform routes |
| HF reference | File `HF-PLT-08-platform-administrator-users.html`. Draws: View-only Support note, hidden actions, disabled role lists (state main (Support variant)). UX test ids: `UX-PLT-08-main-view-only-support` (spec owned by `ST-PLT04-014-FE-01`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | the tests J01, E01, S01 pass; the security test `TC-PLT04-014-S01` of `AC-SEC-PLT-08-01` passes, and `@owasp A01 AC-SEC-PLT-08-01`, `@owasp A09 AC-SEC-PLT-08-01` are in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT04-014-FE-01` | AC-US-PLT04-014-01, AC-US-PLT04-014-02 | J01, E01, S01 | `frontend/src/components/console/ViewerNote/ViewerNote.tsx` | 6.8 Slice H - PLT-08 table, add, pending, unlock, role, remove, Support (US-PLT04-008 to 014, front end) |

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
| 1 | `ST-PLT04-014-FE-01`: LLD says New `SupportNote` in `features/users/components/SupportNote`; the register (DR-06, DR-01) says one read-only notice named `ViewerNote`, built by EPIC-TEN-01; no second copy. | {blue}Follow the register; the LLD v0.2 folds it in.{/blue} | - |
| 2 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
