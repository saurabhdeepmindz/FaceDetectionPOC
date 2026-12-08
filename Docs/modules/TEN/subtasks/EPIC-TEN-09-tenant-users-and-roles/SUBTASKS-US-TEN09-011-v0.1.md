# Sub-tasks US-TEN09-011 Invite a colleague dialog

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN09-011. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN09-011 Invite a colleague dialog (FE) |
| Epic | EPIC-TEN-09 (M002 Tenant Workspace Administration (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md` slice(s) S11 (6.11); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 5 cards (ST-TEN09-011-FE-01 to ST-TEN09-011-FE-05) |
| Contracts | none owned; uses C-TEN09-02 |
| Test cases | 12 (5 security) |
| Test-pack card | ST-TEN09-011-FE-05 |
| Register overrides on cards | 0 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN09-011.1 | AC-TEN-16-02 | {blue}Given the Invite a colleague dialog, when the administrator enters a valid e-mail, chooses a role and presses Send invitation, then the page shows the pending state naming the invited person and the end date.{/blue} | TC-TEN09-011-J01, TC-TEN09-011-E01 | ST-TEN09-011-FE-01, ST-TEN09-011-FE-02, ST-TEN09-011-FE-04, ST-TEN09-011-FE-05 |
| TEN09-011.2 | AC-TEN-16-03 | {blue}Given the dialog, when the e-mail is empty or not an e-mail address, or the role is not chosen, then the dialog shows a message beside the field and nothing is sent.{/blue} | TC-TEN09-011-J02, TC-TEN09-011-E02 | ST-TEN09-011-FE-01, ST-TEN09-011-FE-02, ST-TEN09-011-FE-04, ST-TEN09-011-FE-05 |
| TEN09-011.3 | AC-TEN-16-04 | {blue}Given the role list, when the administrator opens it, then only Administrator and Viewer are offered, and Viewer is preselected.{/blue} | TC-TEN09-011-J03, TC-TEN09-011-E03 | ST-TEN09-011-FE-02, ST-TEN09-011-FE-01, ST-TEN09-011-FE-05 |
| TEN09-011.4 | AC-SEC-TEN-16-10 | {blue}Given an e-mail that has an account in another tenant, when the invitation is sent, then the page shows the same message as for a new e-mail and says nothing about other tenants.{/blue} | TC-TEN09-011-S01 | ST-TEN09-011-FE-05 |
| TEN09-011.5 | AC-SEC-TEN-16-11 | {blue}Given repeated invitations above the rate, when the server limits them, then the dialog shows the standard message with the wait time and Send invitation stays off until it ends.{/blue} | TC-TEN09-011-S02 | ST-TEN09-011-FE-05 |
| TEN09-011.6 | AC-SEC-TEN-16-12 | Given an e-mail with line breaks, markup or hostile text, when the server refuses it, then the dialog shows the message naming the field and shows what was typed as text only. | TC-TEN09-011-S03 | ST-TEN09-011-FE-05 |
| TEN09-011.7 | AC-SEC-TEN-16-13 | {blue}Given Send invitation pressed twice, when the first call is running, then the button is off and one call only is sent.{/blue} | TC-TEN09-011-S04 | ST-TEN09-011-FE-05 |
| TEN09-011.8 | AC-SEC-TEN-16-16 | {blue}Given the e-mail service failed, when the server answers, then the dialog says the invitation was not sent, shows no internal detail and the Administrator may try again.{/blue} | TC-TEN09-011-S05 | ST-TEN09-011-FE-05 |

Contract tests:

| Contract | Test case | Made to pass by |
|---|---|---|
| C-TEN09-02 | TC-TEN09-011-C02 | ST-TEN09-011-FE-03, ST-TEN09-011-FE-05 |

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
| 1 | ST-TEN09-011-FE-05 | TC-TEN09-011-E01, TC-TEN09-011-E02, TC-TEN09-011-E03, TC-TEN09-011-S01, TC-TEN09-011-S02, TC-TEN09-011-S03, TC-TEN09-011-S04, TC-TEN09-011-S05, TC-TEN09-011-C02 | the test file `frontend/tests/e2e/tenant-users/invite-dialog.spec.ts` itself (red) |
| 2 | ST-TEN09-011-FE-02 | TC-TEN09-011-J01, TC-TEN09-011-J02, TC-TEN09-011-J03 | `frontend/src/features/users/schemas/inviteUserSchema.ts`: inviteUserSchema (e-mail up to 254, role Administrator or Viewer, ... |
| 3 | ST-TEN09-011-FE-04 | TC-TEN09-011-J01, TC-TEN09-011-J02 | `frontend/src/features/users/utils/idempotencyKey.ts`: newIdempotencyKey (one key per opened dialog) |
| 4 | ST-TEN09-011-FE-03 | TC-TEN09-011-C02 | `frontend/src/features/users/hooks/useInviteUser.ts`: useInviteUser (mutation; error, retryAfter) |
| 5 | ST-TEN09-011-FE-01 | TC-TEN09-011-J01, TC-TEN09-011-E01, TC-TEN09-011-J02, TC-TEN09-011-E02, TC-TEN09-011-E03 | `frontend/src/features/users/components/InviteUserDialog/`: InviteUserDialog: onSubmit, field messages, button off while one call ... |

## 5. The sub-tasks

### ST-TEN09-011-FE-01 InviteUserDialog: onSubmit, field messages, button off while one call ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/users/components/InviteUserDialog/` (New) |
| Classes and methods | `InviteUserDialog`: `onSubmit`, field messages, button off while one call runs. Contract: C-TEN09-02 |
| What to do | 1. Create `frontend/src/features/users/components/InviteUserDialog/`.<br>2. Build the component `InviteUserDialog`, `onSubmit`. Data only through the hook and service (F8); text is shown as text, never as markup.<br>3. LLD S11, InviteUserDialog.onSubmit, step 1: Check the e-mail and role with the schema; show the message beside the field; send nothing when it fails.<br>4. LLD S11, InviteUserDialog.onSubmit, step 2: Press: the button goes off at once and one call is sent with the same `Idempotency-Key`.<br>5. LLD S11, InviteUserDialog.onSubmit, step 3: 201: close, show the pending banner naming the e-mail (the name is not asked; the e-mail is shown until a name exists).<br>6. LLD S11, InviteUserDialog.onSubmit, step 4: 400 naming a field: show it; the typed text is shown as text only. 429: standard message with the wait time, button off until it ends. Mail failure: not sent, no internal detail, try again allowed.<br>7. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-011-FE-02 (`inviteUserSchema`); ST-TEN09-011-FE-03 (`useInviteUser`); ST-TEN09-011-FE-04 (`newIdempotencyKey`); ST-TEN09-012-FE-01 (`PendingInvitationBanner`); ST-TEN09-014-FE-03 (`RequestErrorNotice`); ST-TEN09-011-FE-05 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN09-011-FE-05: TC-TEN09-011-J01, TC-TEN09-011-E01, TC-TEN09-011-J02, TC-TEN09-011-E02, TC-TEN09-011-E03. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S11 (6.11), table `Steps: `InviteUserDialog.onSubmit`` |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): invite dialog. UX test ids: UX-TEN16-02. |
| Done when | the tests named in Test first pass; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Credential question: the form carries an e-mail address, so the form uses `method="post"` and a markup test proves it; test TC-TEN09-011-J01, TC-TEN09-011-E01, TC-TEN09-011-J02. |

### ST-TEN09-011-FE-02 inviteUserSchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/users/schemas/inviteUserSchema.ts` (New) |
| Classes and methods | `inviteUserSchema` (e-mail up to 254, role Administrator or Viewer, Viewer preselected). Contract: C-TEN09-02 |
| What to do | 1. Create `frontend/src/features/users/schemas/inviteUserSchema.ts`.<br>2. Add the zod schema `inviteUserSchema`. It parses the server reply (or checks the form) and refuses what does not fit.<br>3. LLD S11, InviteUserDialog.onSubmit, step 1: Check the e-mail and role with the schema; show the message beside the field; send nothing when it fails.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-011-FE-05 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN09-011-FE-05: TC-TEN09-011-J01, TC-TEN09-011-J02, TC-TEN09-011-J03. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S11 (6.11), table `Steps: `InviteUserDialog.onSubmit`` |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): invite dialog (not drawn by this card; it supports the screen). UX test ids: UX-TEN16-02. |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-011-FE-03 useInviteUser

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/users/hooks/useInviteUser.ts` (New) |
| Classes and methods | `useInviteUser` (mutation; error, `retryAfter`). Contract: C-TEN09-02 |
| What to do | 1. Create `frontend/src/features/users/hooks/useInviteUser.ts`.<br>2. Add the hook `useInviteUser`, `retryAfter` (TanStack Query). It owns loading, error and retry state; the key comes from the keys file.<br>3. LLD S11, InviteUserDialog.onSubmit, step 2: Press: the button goes off at once and one call is sent with the same `Idempotency-Key`.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-011-FE-04 (`newIdempotencyKey`); ST-TEN09-011-FE-05 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN09-011-FE-05: TC-TEN09-011-C02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S11 (6.11), table `Steps: `InviteUserDialog.onSubmit`` |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): invite dialog (not drawn by this card; it supports the screen). UX test ids: UX-TEN16-02. |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 429 (wait time), 5xx and network, each handled; tests TC-TEN09-011-E01, TC-TEN09-011-E02, TC-TEN09-011-E03, TC-TEN09-011-C02. |

### ST-TEN09-011-FE-04 newIdempotencyKey

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/users/utils/idempotencyKey.ts` (New; `utils/` allowed by F6; not in the repo) |
| Classes and methods | `newIdempotencyKey` (one key per opened dialog). Contract: C-TEN09-02 |
| What to do | 1. Create `frontend/src/features/users/utils/idempotencyKey.ts`.<br>2. Add the helper `newIdempotencyKey`.<br>3. LLD S11, InviteUserDialog.onSubmit, step 2: Press: the button goes off at once and one call is sent with the same `Idempotency-Key`.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-011-FE-05 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN09-011-FE-05: TC-TEN09-011-J01, TC-TEN09-011-J02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S11 (6.11), table `Steps: `InviteUserDialog.onSubmit`` |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): invite dialog (not drawn by this card; it supports the screen). UX test ids: UX-TEN16-02. |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-011-FE-05 invite-dialog.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/tenant-users/invite-dialog.spec.ts` (New) |
| Classes and methods | Playwright: valid, invalid, role list, same message for another tenant, limit, hostile text, twice pressed, mail failure. Contract: C-TEN09-02 |
| What to do | 1. Create `frontend/tests/e2e/tenant-users/invite-dialog.spec.ts` (New) before any code card is started.<br>2. Write these cases, red first: Playwright: valid, invalid, role list, same message for another tenant, limit, hostile text, twice pressed, mail failure.<br>3. Name each case with its id: TC-TEN09-011-E01, TC-TEN09-011-E02, TC-TEN09-011-E03, TC-TEN09-011-S01, TC-TEN09-011-S02, TC-TEN09-011-S03, TC-TEN09-011-S04, TC-TEN09-011-S05, TC-TEN09-011-C02.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/e2e-playwright/, docs/releases/R<n>/sprints/S<nn>/test-results/security/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-011-E01, TC-TEN09-011-E02, TC-TEN09-011-E03, TC-TEN09-011-S01, TC-TEN09-011-S02, TC-TEN09-011-S03, TC-TEN09-011-S04, TC-TEN09-011-S05, TC-TEN09-011-C02. Pack card: ST-TEN09-011-FE-05. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S11 (6.11), file table row ST-TEN09-011-FE-05 |
| OWASP | A07 · AC-SEC-TEN-16-10 · proves the control built in ST-TEN09-002-BE-07: An e-mail with an account in another tenant gets the same reply as a new e-mail; A07 · AC-SEC-TEN-16-11 · proves the control built in ST-TEN09-002-BE-02: Repeated invitations, resends, resets and redeems are limited with the wait time; A03 · AC-SEC-TEN-16-12 · proves the control built in ST-TEN09-002-BE-03: E-mail checked for format, 254 characters, line breaks, markup and hostile text; role from the list; shown back as text; A04 · AC-SEC-TEN-16-13 · proves the control built in ST-TEN09-002-BE-07: Invite, resend and cancel pressed twice or replayed give one invitation and one e-mail; a failed step leaves nothing; A10 · AC-SEC-TEN-16-16 · proves the control built in ST-TEN09-007-IN-02: The e-mail call times out, the Administrator is told it was not sent, no half invitation remains, no provider detail |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): invite dialog (not drawn by this card; it supports the screen). UX test ids: UX-TEN16-02. |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN09-011-J01, TC-TEN09-011-E01, TC-TEN09-011-J02, TC-TEN09-011-E02, TC-TEN09-011-J03, TC-TEN09-011-E03, TC-TEN09-011-S01, TC-TEN09-011-S02, TC-TEN09-011-S03, TC-TEN09-011-S04, TC-TEN09-011-S05, TC-TEN09-011-C02); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN09-011-FE-01 | TEN09-011.1, TEN09-011.2, TEN09-011.3 | TC-TEN09-011-J01, TC-TEN09-011-E01, TC-TEN09-011-J02, TC-TEN09-011-E02, TC-TEN09-011-E03 | `frontend/src/features/users/components/InviteUserDialog/` | S11 (6.11) |
| ST-TEN09-011-FE-02 | TEN09-011.1, TEN09-011.2, TEN09-011.3 | TC-TEN09-011-J01, TC-TEN09-011-J02, TC-TEN09-011-J03 | `frontend/src/features/users/schemas/inviteUserSchema.ts` | S11 (6.11) |
| ST-TEN09-011-FE-03 | C-TEN09-02 | TC-TEN09-011-C02 | `frontend/src/features/users/hooks/useInviteUser.ts` | S11 (6.11) |
| ST-TEN09-011-FE-04 | TEN09-011.1, TEN09-011.2 | TC-TEN09-011-J01, TC-TEN09-011-J02 | `frontend/src/features/users/utils/idempotencyKey.ts` | S11 (6.11) |
| ST-TEN09-011-FE-05 | TEN09-011.1, TEN09-011.2, TEN09-011.3, TEN09-011.4, TEN09-011.5, TEN09-011.6, TEN09-011.7, TEN09-011.8, C-TEN09-02 | TC-TEN09-011-E01, TC-TEN09-011-E02, TC-TEN09-011-E03, TC-TEN09-011-S01, TC-TEN09-011-S02, TC-TEN09-011-S03, TC-TEN09-011-S04, TC-TEN09-011-S05, TC-TEN09-011-C02 | `frontend/tests/e2e/tenant-users/invite-dialog.spec.ts` | S11 (6.11) |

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
| 1 | Appendix B point 5: the e-mail as sign-in name; the source of the name shown in the pending banner | Point 5: The invited person is identified by the validated e-mail; the shown name is the e-mail until a name exists; the cross-tenant e-mail rule keeps the same reply. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN09-011 (5 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
