# Sub-tasks US-TEN09-014 Roles note, read-only view for a Viewer and end of session

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN09-014. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN09-014 Roles note, read-only view for a Viewer and end of session (FE) |
| Epic | EPIC-TEN-09 (M002 Tenant Workspace Administration (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md` slice(s) S10 (6.10); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 4 cards (ST-TEN09-014-FE-01 to ST-TEN09-014-FE-04) |
| Contracts | none owned; uses C-TEN09-01 |
| Test cases | 7 (2 security) |
| Test-pack card | ST-TEN09-014-FE-04 |
| Register overrides on cards | 1 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN09-014.1 | AC-TEN-16-11 | {blue}Given a Viewer who reaches the page, when it is shown, then the notice You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9). is shown and the buttons Invite user, Re-register second factor, Send again and Cancel invitation are hidden; the menu hides this page.{/blue} | TC-TEN09-014-J01, TC-TEN09-014-E01 | ST-TEN09-014-FE-02, ST-TEN09-014-FE-03, ST-TEN09-014-FE-01, ST-TEN09-014-FE-04 |
| TEN09-014.2 | AC-TEN-16-12 | {blue}Given the roles note on the page, when it is read, then it says: Administrator changes settings. Viewer reads Dashboard, Usage, Audit log and Accuracy and speed, and changes nothing; the other menu items are hidden for a Viewer (T-D9).{/blue} | TC-TEN09-014-J02, TC-TEN09-014-E02 | ST-TEN09-014-FE-01, ST-TEN09-014-FE-02, ST-TEN09-014-FE-03, ST-TEN09-014-FE-04 |
| TEN09-014.3 | AC-SEC-TEN-16-02 | {blue}Given a Viewer whose direct call to an action is refused by the server, when the page receives the refusal, then it shows a plain message and nothing changes.{/blue} | TC-TEN09-014-S01 | ST-TEN09-014-FE-04 |
| TEN09-014.4 | AC-SEC-TEN-16-03 | {blue}Given a platform user reaches the page, when the server refuses the calls, then the page shows a plain message that platform users are managed on the platform pages, and no tenant user.{/blue} | TC-TEN09-014-S02 | ST-TEN09-014-FE-04 |

Contract tests:

| Contract | Test case | Made to pass by |
|---|---|---|
| C-TEN09-01 | TC-TEN09-014-C01 | ST-TEN09-014-FE-04 |

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (no `ST-TEN09-000-..` ids). The prerequisites below are reached through platform classes and ports with stand-ins (LLD section 8).

| Prerequisite | Source | Stand-in until it exists |
|---|---|---|
| Foundation (LLD 6.0): Ported stylesheet `hf-tokens.css`, `hf-ui.css` (`.page-head`, `.card`, `.tbl`, `.alert`, `.btn`, `.modal`, `.field`, `.pill`) | HF source `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/assets/`; target `frontend/tokens/` and Tailwind classes (F11) | `tokens/`, `styles/` exist, empty |
| Foundation (LLD 6.0): `TenantShell`, `SideMenu` (Viewer menu hides this page), `TopBar`, `Breadcrumbs` | `frontend/src/components/layout/`, `app/(tenant)/layout.tsx` | Not in the repo |
| Foundation (LLD 6.0): `Button`, `Input`, `Select`, `Modal`, `Card`, `Table`, `Alert`, `Pill`, `PageHeader` | `frontend/src/components/ui/` | Not in the repo |
| Foundation (LLD 6.0): `ConfirmWithReason`, `EmptyState` | `frontend/src/components/console/` (EPIC-SEC-01) | Not in the repo |
| Foundation (LLD 6.0): `api-client.ts`, `errors.ts`; session store (role, tenant) | `frontend/src/lib/`, `frontend/src/store/` | Not in the repo |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN09-014-FE-04 | TC-TEN09-014-E01, TC-TEN09-014-E02, TC-TEN09-014-S01, TC-TEN09-014-S02, TC-TEN09-014-C01 | the test file `frontend/tests/e2e/tenant-users/roles-and-viewer.spec.ts` itself (red) |
| 2 | ST-TEN09-014-FE-02 | TC-TEN09-014-J01, TC-TEN09-014-J02 | `frontend/src/components/console/ViewerNote/`: ViewerNote (shared; the one read-only notice) |
| 3 | ST-TEN09-014-FE-03 | TC-TEN09-014-J01, TC-TEN09-014-J02 | `frontend/src/components/console/RequestErrorNotice/`: RequestErrorNotice (shared) |
| 4 | ST-TEN09-014-FE-01 | TC-TEN09-014-E01, TC-TEN09-014-J02, TC-TEN09-014-E02 | `frontend/src/features/users/components/RolesNote/`: RolesNote: fixed text of T-D9 |

## 5. The sub-tasks

### ST-TEN09-014-FE-01 RolesNote: fixed text of T-D9

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/users/components/RolesNote/` (New) |
| Classes and methods | `RolesNote`: fixed text of T-D9. Contract: C-TEN09-01 |
| What to do | 1. Create `frontend/src/features/users/components/RolesNote/`.<br>2. Build the component `RolesNote`. Data only through the hook and service (F8); text is shown as text, never as markup.<br>3. LLD S10, TenantUsersPage, step 4: Show the roles note.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-014-FE-04 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN09-014-FE-04: TC-TEN09-014-E01, TC-TEN09-014-J02, TC-TEN09-014-E02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10 (6.10), table `Steps: `TenantUsersPage` (stories US-TEN09-010, 014)` |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): main. UX test ids: UX-TEN16-01. |
| Done when | the tests named in Test first pass; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-014-FE-02 ViewerNote

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/components/console/ViewerNote/` (Reuse (shared console piece; owner EPIC-TEN-01)). **Register DR-06:** The name `ReadOnlyNotice` is retired; the one read-only notice is `ViewerNote`, built by EPIC-TEN-01. |
| Classes and methods | `ViewerNote` (shared; the one read-only notice). Contract: C-TEN09-01 (LLD says: `ReadOnlyNotice` (shared; see EPIC-TEN-08 S5)) |
| What to do | 1. Register DR-06: The name `ReadOnlyNotice` is retired; the one read-only notice is `ViewerNote`, built by EPIC-TEN-01.<br>2. Do not rebuild `frontend/src/components/console/ViewerNote/`: it belongs to another epic or is shared. Call it and test the behaviour this story needs; if it is not in the repo yet, use the stand-in named in LLD 8.2 and say so in the pull request.<br>3. What this story needs from it: `ViewerNote` (shared; the one read-only notice).<br>4. LLD S10, TenantUsersPage, step 3: Role from the session store: Administrator sees `Invite user` and the row actions; Viewer sees `ViewerNote` and none of them.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-014-FE-04 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN09-014-FE-04: TC-TEN09-014-J01, TC-TEN09-014-J02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10 (6.10), table `Steps: `TenantUsersPage` (stories US-TEN09-010, 014)` |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): main. UX test ids: UX-TEN16-01. |
| Done when | the tests named in Test first pass; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-014-FE-03 RequestErrorNotice

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/components/console/RequestErrorNotice/` (Reuse (shared console piece; New if built here first). Shared console piece) |
| Classes and methods | `RequestErrorNotice` (shared). Contract: C-TEN09-01 |
| What to do | 1. Do not rebuild `frontend/src/components/console/RequestErrorNotice/`: it belongs to another epic or is shared. Call it and test the behaviour this story needs; if it is not in the repo yet, use the stand-in named in LLD 8.2 and say so in the pull request.<br>2. What this story needs from it: `RequestErrorNotice` (shared).<br>3. LLD S10, TenantUsersPage, step 5: 403 from a platform user or a Viewer write: plain message, nothing changes; 401: go to sign-in; other failures: plain message and request id.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-014-FE-04 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN09-014-FE-04: TC-TEN09-014-J01, TC-TEN09-014-J02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10 (6.10), table `Steps: `TenantUsersPage` (stories US-TEN09-010, 014)` |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): main (not drawn by this card; it supports the screen). UX test ids: UX-TEN16-01. |
| Done when | the tests named in Test first pass; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-014-FE-04 roles-and-viewer.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/tenant-users/roles-and-viewer.spec.ts` (New) |
| Classes and methods | Playwright: roles note, Viewer notice and hidden buttons, refusal messages. Contract: C-TEN09-01 |
| What to do | 1. Create `frontend/tests/e2e/tenant-users/roles-and-viewer.spec.ts` (New) before any code card is started.<br>2. Write these cases, red first: Playwright: roles note, Viewer notice and hidden buttons, refusal messages.<br>3. Name each case with its id: TC-TEN09-014-E01, TC-TEN09-014-E02, TC-TEN09-014-S01, TC-TEN09-014-S02, TC-TEN09-014-C01.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/e2e-playwright/, docs/releases/R<n>/sprints/S<nn>/test-results/security/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-014-E01, TC-TEN09-014-E02, TC-TEN09-014-S01, TC-TEN09-014-S02, TC-TEN09-014-C01. Pack card: ST-TEN09-014-FE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10 (6.10), file table row ST-TEN09-014-FE-04 |
| OWASP | A01 · AC-SEC-TEN-16-02 · proves the control built in ST-TEN09-001-BE-02: A Viewer calling a write route directly is refused, nothing changes, the refusal is recorded; A01 · AC-SEC-TEN-16-03 · proves the control built in ST-TEN09-001-BE-02: Platform Super Admin and Platform Support are refused on every tenant user route |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): main (not drawn by this card; it supports the screen). UX test ids: UX-TEN16-01. |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN09-014-J01, TC-TEN09-014-E01, TC-TEN09-014-J02, TC-TEN09-014-E02, TC-TEN09-014-S01, TC-TEN09-014-S02, TC-TEN09-014-C01); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN09-014-FE-01 | TEN09-014.1, TEN09-014.2 | TC-TEN09-014-E01, TC-TEN09-014-J02, TC-TEN09-014-E02 | `frontend/src/features/users/components/RolesNote/` | S10 (6.10) |
| ST-TEN09-014-FE-02 | TEN09-014.1, TEN09-014.2 | TC-TEN09-014-J01, TC-TEN09-014-J02 | `frontend/src/components/console/ViewerNote/` | S10 (6.10) |
| ST-TEN09-014-FE-03 | TEN09-014.1, TEN09-014.2 | TC-TEN09-014-J01, TC-TEN09-014-J02 | `frontend/src/components/console/RequestErrorNotice/` | S10 (6.10) |
| ST-TEN09-014-FE-04 | TEN09-014.1, TEN09-014.2, TEN09-014.3, TEN09-014.4, C-TEN09-01 | TC-TEN09-014-E01, TC-TEN09-014-E02, TC-TEN09-014-S01, TC-TEN09-014-S02, TC-TEN09-014-C01 | `frontend/tests/e2e/tenant-users/roles-and-viewer.spec.ts` | S10 (6.10) |

## 7. Rules for the developer

- Start from the pseudo-code once pass 2 exists; until then build from the LLD steps named on the card, and copy the pseudo-code into the file when it arrives.
- Test first: write the cases of the test-pack card as red tests, then build.
- Update the LLD with the code in the same change; `@status` goes pseudo -> elaborated -> built.
- Where the decision register differs from the LLD, the register wins; the card says which DR.
- No password, hash, token, link or secret in any log or reply; the secure coding baseline applies to every card.
- Reuse the platform class named on the card; never rebuild it.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | Appendix B point 1: Viewer rights and the read-only notice on a page hidden from the Viewer (the HF notice also mentions export; Decided 5 Dec 2026: Viewer may export (DR-20 v0.2); story and HF text stand) | Point 1: Viewer may read the list by the API; the menu hides this page; Viewer sees `ReadOnlyNotice` and no write control if the page is reached. | Open |
| 2 | Register DR-06 over the LLD: ST-TEN09-014-FE-02: LLD says `frontend/src/components/console/ReadOnlyNotice/`, the register gives `frontend/src/components/console/ViewerNote/` | {blue}The name `ReadOnlyNotice` is retired; the one read-only notice is `ViewerNote`, built by EPIC-TEN-01.{/blue} | Decided by register DR-06 |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN09-014 (4 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
