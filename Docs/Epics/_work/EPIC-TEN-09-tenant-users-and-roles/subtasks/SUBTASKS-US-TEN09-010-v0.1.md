# Sub-tasks US-TEN09-010 User table with role and second-factor state

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN09-010. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN09-010 User table with role and second-factor state (FE) |
| Epic | EPIC-TEN-09 (M002 Tenant Workspace Administration (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md` slice(s) S10 (6.10); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 12 cards (ST-TEN09-010-FE-01 to ST-TEN09-010-FE-12) |
| Contracts | none owned; uses C-TEN09-01 |
| Test cases | 9 (2 security) |
| Test-pack card | ST-TEN09-010-FE-11 |
| Register overrides on cards | 1 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN09-010.1 | AC-TEN-16-01 | {blue}Given an administrator, when they open Tenant Users and Roles, then the table lists each user of the tenant with name, e-mail, role (Administrator or Viewer) and second-factor state (Registered, Not registered yet or Pending).{/blue} | TC-TEN09-010-J01, TC-TEN09-010-E01 | ST-TEN09-010-FE-01, ST-TEN09-010-FE-03, ST-TEN09-010-FE-04, ST-TEN09-010-FE-11 |
| TEN09-010.2 | AC-TEN-16-08 | Given a signed-in user of tenant A, when the user table is shown, then it lists users of tenant A only. | TC-TEN09-010-J02, TC-TEN09-010-E02 | ST-TEN09-010-FE-01, ST-TEN09-010-FE-03, ST-TEN09-010-FE-04, ST-TEN09-010-FE-11 |
| TEN09-010.3 | AC-TEN-16-09 | Given a user of tenant A who changes the address or an identifier to reach tenant B's page or user, when the server refuses it, then the page shows nothing of tenant B and a plain message. | TC-TEN09-010-J03, TC-TEN09-010-E03 | ST-TEN09-010-FE-01, ST-TEN09-010-FE-03, ST-TEN09-010-FE-11 |
| TEN09-010.4 | AC-SEC-TEN-16-12 | Given names and e-mails from the server, when they are shown, then they are shown as text and never as markup. | TC-TEN09-010-S01 | ST-TEN09-010-FE-11 |
| TEN09-010.5 | AC-SEC-TEN-16-17 | Given any failure of the list, when the page shows it, then only the plain message and the request id are shown, never a stack, query or path. | TC-TEN09-010-S02 | ST-TEN09-010-FE-11 |

Contract tests:

| Contract | Test case | Made to pass by |
|---|---|---|
| C-TEN09-01 | TC-TEN09-010-C01 | ST-TEN09-010-FE-05, ST-TEN09-010-FE-11 |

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
| 1 | ST-TEN09-010-FE-11 | TC-TEN09-010-E01, TC-TEN09-010-E02, TC-TEN09-010-E03, TC-TEN09-010-S01, TC-TEN09-010-S02, TC-TEN09-010-C01 | the test file `frontend/tests/e2e/tenant-users/user-table.spec.ts` itself (red) |
| 2 | ST-TEN09-010-FE-12 | supporting cases | the test file `frontend/tests/ux/tenant-users.ux.spec.ts` itself (red) |
| 3 | ST-TEN09-010-FE-09 | smoke case | `frontend/src/features/users/types/tenantUsers.types.ts`: TenantUser, SecondFactorState, PendingInvitation |
| 4 | ST-TEN09-010-FE-08 | smoke case | `frontend/src/features/users/schemas/tenantUsersReplySchema.ts`: tenantUsersReplySchema (zod) |
| 5 | ST-TEN09-010-FE-05 | TC-TEN09-010-C01 | `frontend/src/features/users/services/tenantUsers.service.ts`: getTenantUsers, inviteUser, resendInvitation, cancelInvitation, ... |
| 6 | ST-TEN09-010-FE-06 | smoke case | `frontend/src/features/users/hooks/useTenantUsers.ts`: useTenantUsers (TanStack Query), keys in users.keys.ts |
| 7 | ST-TEN09-010-FE-07 | smoke case | `frontend/src/features/users/hooks/users.keys.ts`: usersKeys |
| 8 | ST-TEN09-010-FE-03 | TC-TEN09-010-J01, TC-TEN09-010-E01, TC-TEN09-010-J02, TC-TEN09-010-E02, TC-TEN09-010-J03, TC-TEN09-010-E03 | `frontend/src/features/users/components/TenantUsersPage/`: TenantUsersPage: loads the list, chooses the state, shows the Invite ... |
| 9 | ST-TEN09-010-FE-04 | TC-TEN09-010-J01, TC-TEN09-010-E01, TC-TEN09-010-J02, TC-TEN09-010-E02 | `frontend/src/features/users/components/UserTable/`: UserTable: User (name, e-mail as text), Role, Second factor, Actions |
| 10 | ST-TEN09-010-FE-01 | TC-TEN09-010-J01, TC-TEN09-010-E01, TC-TEN09-010-J02, TC-TEN09-010-E02, TC-TEN09-010-J03, TC-TEN09-010-E03 | `frontend/src/app/(tenant)/users/tenantusers/page.tsx`: page.tsx: thin, renders TenantUsersPage |
| 11 | ST-TEN09-010-FE-02 | smoke case | `frontend/src/constants/addressMap.ts`: ROUTES.tenantUsers = '/users/tenantusers' (one entry) |
| 12 | ST-TEN09-010-FE-10 | smoke case | `frontend/src/features/users/index.ts`: export TenantUsersPage (public door, F7) |

## 5. The sub-tasks

### ST-TEN09-010-FE-01 page.tsx: thin, renders TenantUsersPage

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/app/(tenant)/users/tenantusers/page.tsx` (New; `src/app` has only .gitkeep) |
| Classes and methods | `page.tsx`: thin, renders `TenantUsersPage`. Contract: C-TEN09-01 |
| What to do | 1. Create `frontend/src/app/(tenant)/users/tenantusers/page.tsx`.<br>2. Add the thin page file: it only renders the page component; no data call and no logic.<br>3. LLD S10, TenantUsersPage, step 1: Call the hook; parse the reply with the zod schema.<br>4. LLD S10, TenantUsersPage, step 2: Draw the table: name with e-mail under it (as text, never markup), role, second-factor state as text.<br>5. LLD S10, TenantUsersPage, step 3: Role from the session store: Administrator sees `Invite user` and the row actions; Viewer sees `ViewerNote` and none of them.<br>6. LLD S10, TenantUsersPage, step 4: Show the roles note.<br>7. LLD S10, TenantUsersPage, step 5: 403 from a platform user or a Viewer write: plain message, nothing changes; 401: go to sign-in; other failures: plain message and request id.<br>8. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-010-FE-06 (`useTenantUsers`); ST-TEN09-010-FE-08 (`tenantUsersReplySchema`); ST-TEN09-010-FE-04 (`UserTable`); ST-TEN09-010-FE-03 (`TenantUsersPage`); ST-TEN09-014-FE-02 (`ViewerNote`); ST-TEN09-014-FE-01 (`RolesNote`); ST-TEN09-014-FE-03 (`RequestErrorNotice`); ST-TEN09-010-FE-11 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN09-010-FE-11: TC-TEN09-010-J01, TC-TEN09-010-E01, TC-TEN09-010-J02, TC-TEN09-010-E02, TC-TEN09-010-J03, TC-TEN09-010-E03. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10 (6.10), table `Steps: `TenantUsersPage` (stories US-TEN09-010, 014)` |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): main. UX test ids: UX-TEN16-01. |
| Done when | the tests named in Test first pass; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-010-FE-02 ROUTES.tenantUsers = '/users/tenantusers'

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/constants/addressMap.ts` (Extend (created by EPIC-LGN-01; New if built first)). **Register DR-06:** The address map is part of the console base built first by EPIC-LGN-01. |
| Classes and methods | `ROUTES.tenantUsers = '/users/tenantusers'` (one entry) |
| What to do | 1. Register DR-06: The address map is part of the console base built first by EPIC-LGN-01.<br>2. Extend `frontend/src/constants/addressMap.ts`.<br>3. Add the single route entry named in the LLD to the address map; no other entry changes.<br>4. The LLD gives no separate steps for this file: build what the file row says (`ROUTES.tenantUsers = '/users/tenantusers'` (one entry)).<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-010-FE-11 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN09-010-FE-11; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10 (6.10), file table row ST-TEN09-010-FE-02 |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): main, invite pending (not drawn by this card; it supports the screen). UX test ids: UX-TEN16-01, UX-TEN16-03. |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-010-FE-03 TenantUsersPage: loads the list, chooses the state, shows the Invite ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/users/components/TenantUsersPage/` (New; `components/` has only .gitkeep (delete it)) |
| Classes and methods | `TenantUsersPage`: loads the list, chooses the state, shows the Invite button for an Administrator. Contract: C-TEN09-01 |
| What to do | 1. Create `frontend/src/features/users/components/TenantUsersPage/`.<br>2. Build the component `TenantUsersPage`. Data only through the hook and service (F8); text is shown as text, never as markup.<br>3. LLD S10, TenantUsersPage, step 1: Call the hook; parse the reply with the zod schema.<br>4. LLD S10, TenantUsersPage, step 2: Draw the table: name with e-mail under it (as text, never markup), role, second-factor state as text.<br>5. LLD S10, TenantUsersPage, step 3: Role from the session store: Administrator sees `Invite user` and the row actions; Viewer sees `ViewerNote` and none of them.<br>6. LLD S10, TenantUsersPage, step 4: Show the roles note.<br>7. LLD S10, TenantUsersPage, step 5: 403 from a platform user or a Viewer write: plain message, nothing changes; 401: go to sign-in; other failures: plain message and request id.<br>8. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-010-FE-06 (`useTenantUsers`); ST-TEN09-010-FE-08 (`tenantUsersReplySchema`); ST-TEN09-010-FE-04 (`UserTable`); ST-TEN09-014-FE-02 (`ViewerNote`); ST-TEN09-014-FE-01 (`RolesNote`); ST-TEN09-014-FE-03 (`RequestErrorNotice`); ST-TEN09-010-FE-11 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN09-010-FE-11: TC-TEN09-010-J01, TC-TEN09-010-E01, TC-TEN09-010-J02, TC-TEN09-010-E02, TC-TEN09-010-J03, TC-TEN09-010-E03. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10 (6.10), table `Steps: `TenantUsersPage` (stories US-TEN09-010, 014)` |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): main. UX test ids: UX-TEN16-01. |
| Done when | the tests named in Test first pass; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-010-FE-04 UserTable: User , Role, Second factor, Actions

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/users/components/UserTable/` (New) |
| Classes and methods | `UserTable`: User (name, e-mail as text), Role, Second factor, Actions. Contract: C-TEN09-01 |
| What to do | 1. Create `frontend/src/features/users/components/UserTable/`.<br>2. Build the component `UserTable`. Data only through the hook and service (F8); text is shown as text, never as markup.<br>3. LLD S10, TenantUsersPage, step 2: Draw the table: name with e-mail under it (as text, never markup), role, second-factor state as text.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-010-FE-11 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN09-010-FE-11: TC-TEN09-010-J01, TC-TEN09-010-E01, TC-TEN09-010-J02, TC-TEN09-010-E02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10 (6.10), table `Steps: `TenantUsersPage` (stories US-TEN09-010, 014)` |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): main, invite pending. UX test ids: UX-TEN16-01, UX-TEN16-03. |
| Done when | the tests named in Test first pass; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-010-FE-05 getTenantUsers, inviteUser, resendInvitation, cancelInvitation, ...

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/users/services/tenantUsers.service.ts` (New; Named apart from the platform users service of EPIC-PLT-04 (F17)) |
| Classes and methods | `getTenantUsers`, `inviteUser`, `resendInvitation`, `cancelInvitation`, `resetSecondFactor`. Contract: C-TEN09-01 |
| What to do | 1. Create `frontend/src/features/users/services/tenantUsers.service.ts`.<br>2. Add the service functions `getTenantUsers`, `inviteUser`, `resendInvitation`, `cancelInvitation`, `resetSecondFactor`: one door to the API client; no component calls the API directly.<br>3. The LLD gives no separate steps for this file: build what the file row says (`getTenantUsers`, `inviteUser`, `resendInvitation`, `cancelInvitation`, `resetSecondFactor`).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-010-FE-11 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN09-010-FE-11: TC-TEN09-010-C01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10 (6.10), file table row ST-TEN09-010-FE-05 |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): main, invite pending (not drawn by this card; it supports the screen). UX test ids: UX-TEN16-01, UX-TEN16-03. |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401 go to sign-in, 403 plain message, 429 wait time, 5xx and network plain message with request id, late call ignored; tests TC-TEN09-010-E01, TC-TEN09-010-E02, TC-TEN09-010-E03, TC-TEN09-010-C01. |

### ST-TEN09-010-FE-06 useTenantUsers , keys in users.keys.ts

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/users/hooks/useTenantUsers.ts` (New) |
| Classes and methods | `useTenantUsers` (TanStack Query), keys in `users.keys.ts`. Contract: C-TEN09-01 |
| What to do | 1. Create `frontend/src/features/users/hooks/useTenantUsers.ts`.<br>2. Add the hook `useTenantUsers`, `users.keys.ts` (TanStack Query). It owns loading, error and retry state; the key comes from the keys file.<br>3. LLD S10, TenantUsersPage, step 1: Call the hook; parse the reply with the zod schema.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-010-FE-08 (`tenantUsersReplySchema`); ST-TEN09-010-FE-11 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN09-010-FE-11; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10 (6.10), table `Steps: `TenantUsersPage` (stories US-TEN09-010, 014)` |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): main, invite pending (not drawn by this card; it supports the screen). UX test ids: UX-TEN16-01, UX-TEN16-03. |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 429 (wait time), 5xx and network, each handled; tests TC-TEN09-010-E01, TC-TEN09-010-E02, TC-TEN09-010-E03, TC-TEN09-010-C01. |

### ST-TEN09-010-FE-07 usersKeys

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/users/hooks/users.keys.ts` (New) |
| Classes and methods | `usersKeys` |
| What to do | 1. Create `frontend/src/features/users/hooks/users.keys.ts`.<br>2. Add the hook `usersKeys` (TanStack Query). It owns loading, error and retry state; the key comes from the keys file.<br>3. The LLD gives no separate steps for this file: build what the file row says (`usersKeys`).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-010-FE-11 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN09-010-FE-11; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10 (6.10), file table row ST-TEN09-010-FE-07 |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): main, invite pending (not drawn by this card; it supports the screen). UX test ids: UX-TEN16-01, UX-TEN16-03. |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 429 (wait time), 5xx and network, each handled; tests TC-TEN09-010-E01, TC-TEN09-010-E02, TC-TEN09-010-E03, TC-TEN09-010-C01. |

### ST-TEN09-010-FE-08 tenantUsersReplySchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/users/schemas/tenantUsersReplySchema.ts` (New) |
| Classes and methods | `tenantUsersReplySchema` (zod). Contract: C-TEN09-01 |
| What to do | 1. Create `frontend/src/features/users/schemas/tenantUsersReplySchema.ts`.<br>2. Add the zod schema `tenantUsersReplySchema`. It parses the server reply (or checks the form) and refuses what does not fit.<br>3. LLD S10, TenantUsersPage, step 1: Call the hook; parse the reply with the zod schema.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-010-FE-11 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN09-010-FE-11; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10 (6.10), table `Steps: `TenantUsersPage` (stories US-TEN09-010, 014)` |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): main, invite pending (not drawn by this card; it supports the screen). UX test ids: UX-TEN16-01, UX-TEN16-03. |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-010-FE-09 TenantUser, SecondFactorState, PendingInvitation

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/users/types/tenantUsers.types.ts` (New) |
| Classes and methods | `TenantUser`, `SecondFactorState`, `PendingInvitation`. Contract: C-TEN09-01 |
| What to do | 1. Create `frontend/src/features/users/types/tenantUsers.types.ts`.<br>2. Add the types `TenantUser`, `SecondFactorState`, `PendingInvitation`. Types only, no logic.<br>3. The LLD gives no separate steps for this file: build what the file row says (`TenantUser`, `SecondFactorState`, `PendingInvitation`).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-010-FE-11 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN09-010-FE-11; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10 (6.10), file table row ST-TEN09-010-FE-09 |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): main, invite pending (not drawn by this card; it supports the screen). UX test ids: UX-TEN16-01, UX-TEN16-03. |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-010-FE-10 export TenantUsersPage

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/users/index.ts` (Extend (exists, skeleton)) |
| Classes and methods | export `TenantUsersPage` (public door, F7) |
| What to do | 1. Extend `frontend/src/features/users/index.ts`.<br>2. Extend the feature door `index.ts`: export only what the LLD names (F7).<br>3. LLD S10, TenantUsersPage, step 1: Call the hook; parse the reply with the zod schema.<br>4. LLD S10, TenantUsersPage, step 2: Draw the table: name with e-mail under it (as text, never markup), role, second-factor state as text.<br>5. LLD S10, TenantUsersPage, step 3: Role from the session store: Administrator sees `Invite user` and the row actions; Viewer sees `ViewerNote` and none of them.<br>6. LLD S10, TenantUsersPage, step 4: Show the roles note.<br>7. LLD S10, TenantUsersPage, step 5: 403 from a platform user or a Viewer write: plain message, nothing changes; 401: go to sign-in; other failures: plain message and request id.<br>8. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-010-FE-06 (`useTenantUsers`); ST-TEN09-010-FE-08 (`tenantUsersReplySchema`); ST-TEN09-010-FE-04 (`UserTable`); ST-TEN09-010-FE-01 (`TenantUsersPage`); ST-TEN09-014-FE-02 (`ViewerNote`); ST-TEN09-014-FE-01 (`RolesNote`); ST-TEN09-014-FE-03 (`RequestErrorNotice`); ST-TEN09-010-FE-11 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN09-010-FE-11; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10 (6.10), table `Steps: `TenantUsersPage` (stories US-TEN09-010, 014)` |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): main. UX test ids: UX-TEN16-01. |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-010-FE-11 user-table.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/tenant-users/user-table.spec.ts` (New) |
| Classes and methods | Playwright: table of the tenant only, states, text not markup, plain error. Contract: C-TEN09-01 |
| What to do | 1. Create `frontend/tests/e2e/tenant-users/user-table.spec.ts` (New) before any code card is started.<br>2. Write these cases, red first: Playwright: table of the tenant only, states, text not markup, plain error.<br>3. Name each case with its id: TC-TEN09-010-E01, TC-TEN09-010-E02, TC-TEN09-010-E03, TC-TEN09-010-S01, TC-TEN09-010-S02, TC-TEN09-010-C01.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/e2e-playwright/, docs/releases/R<n>/sprints/S<nn>/test-results/security/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-010-E01, TC-TEN09-010-E02, TC-TEN09-010-E03, TC-TEN09-010-S01, TC-TEN09-010-S02, TC-TEN09-010-C01. Pack card: ST-TEN09-010-FE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10 (6.10), file table row ST-TEN09-010-FE-11 |
| OWASP | A03 · AC-SEC-TEN-16-12 · proves the control built in ST-TEN09-002-BE-03: E-mail checked for format, 254 characters, line breaks, markup and hostile text; role from the list; shown back as text; A05 · AC-SEC-TEN-16-17 · proves the control built in ST-TEN09-001-BE-01: Any failure answers with the standard failure body, no stack, query or path |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): main, invite pending (not drawn by this card; it supports the screen). UX test ids: UX-TEN16-01, UX-TEN16-03. |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN09-010-J01, TC-TEN09-010-E01, TC-TEN09-010-J02, TC-TEN09-010-E02, TC-TEN09-010-J03, TC-TEN09-010-E03, TC-TEN09-010-S01, TC-TEN09-010-S02, TC-TEN09-010-C01); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-010-FE-12 tenant-users.ux.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/ux/tenant-users.ux.spec.ts` (New) |
| Classes and methods | Playwright and axe: one case per HF state (main, invite dialog, invite pending, re-register dialog). Contract: C-TEN09-01 |
| What to do | 1. Create `frontend/tests/ux/tenant-users.ux.spec.ts` (New) before any code card is started.<br>2. Write these cases, red first: main, invite dialog, invite pending, re-register dialog.<br>3. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>4. One case per HF state with axe (focus, keyboard, text carries the meaning, not colour). |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: supporting cases without their own test id (they carry the story and criterion). Pack card: ST-TEN09-010-FE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S10 (6.10), file table row ST-TEN09-010-FE-12 |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, all four states; this card owns the UX spec: UX-TEN16-01, UX-TEN16-02, UX-TEN16-03, UX-TEN16-04 (one case per state, with axe). |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN09-010-FE-01 | TEN09-010.1, TEN09-010.2, TEN09-010.3 | TC-TEN09-010-J01, TC-TEN09-010-E01, TC-TEN09-010-J02, TC-TEN09-010-E02, TC-TEN09-010-J03, TC-TEN09-010-E03 | `frontend/src/app/(tenant)/users/tenantusers/page.tsx` | S10 (6.10) |
| ST-TEN09-010-FE-02 | - | - | `frontend/src/constants/addressMap.ts` | S10 (6.10) |
| ST-TEN09-010-FE-03 | TEN09-010.1, TEN09-010.2, TEN09-010.3 | TC-TEN09-010-J01, TC-TEN09-010-E01, TC-TEN09-010-J02, TC-TEN09-010-E02, TC-TEN09-010-J03, TC-TEN09-010-E03 | `frontend/src/features/users/components/TenantUsersPage/` | S10 (6.10) |
| ST-TEN09-010-FE-04 | TEN09-010.1, TEN09-010.2 | TC-TEN09-010-J01, TC-TEN09-010-E01, TC-TEN09-010-J02, TC-TEN09-010-E02 | `frontend/src/features/users/components/UserTable/` | S10 (6.10) |
| ST-TEN09-010-FE-05 | C-TEN09-01 | TC-TEN09-010-C01 | `frontend/src/features/users/services/tenantUsers.service.ts` | S10 (6.10) |
| ST-TEN09-010-FE-06 | - | - | `frontend/src/features/users/hooks/useTenantUsers.ts` | S10 (6.10) |
| ST-TEN09-010-FE-07 | - | - | `frontend/src/features/users/hooks/users.keys.ts` | S10 (6.10) |
| ST-TEN09-010-FE-08 | - | - | `frontend/src/features/users/schemas/tenantUsersReplySchema.ts` | S10 (6.10) |
| ST-TEN09-010-FE-09 | - | - | `frontend/src/features/users/types/tenantUsers.types.ts` | S10 (6.10) |
| ST-TEN09-010-FE-10 | - | - | `frontend/src/features/users/index.ts` | S10 (6.10) |
| ST-TEN09-010-FE-11 | TEN09-010.1, TEN09-010.2, TEN09-010.3, TEN09-010.4, TEN09-010.5, C-TEN09-01 | TC-TEN09-010-E01, TC-TEN09-010-E02, TC-TEN09-010-E03, TC-TEN09-010-S01, TC-TEN09-010-S02, TC-TEN09-010-C01 | `frontend/tests/e2e/tenant-users/user-table.spec.ts` | S10 (6.10) |
| ST-TEN09-010-FE-12 | - | - | `frontend/tests/ux/tenant-users.ux.spec.ts` | S10 (6.10) |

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
| 1 | Appendix B point 6: second-factor states; the source of the shown name when only an e-mail is invited | Point 6: Three states derived by `SecondFactorStatePolicy`; Re-register is offered on a not-registered user until decided. | Open |
| 2 | Register DR-06 over the LLD: ST-TEN09-010-FE-02: LLD says 'New. File created by the first screen epic', the register gives 'Extend (created by EPIC-LGN-01; New if built first)' | {blue}The address map is part of the console base built first by EPIC-LGN-01.{/blue} | Decided by register DR-06 |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN09-010 (12 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
