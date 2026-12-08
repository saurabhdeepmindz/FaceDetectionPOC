# Sub-tasks US-TEN09-012 Pending invitation: banner, Send again, Cancel invitation

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN09-012. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN09-012 Pending invitation: banner, Send again, Cancel invitation (FE) |
| Epic | EPIC-TEN-09 (M002 Tenant Workspace Administration (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md` slice(s) S12 (6.12); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 5 cards (ST-TEN09-012-FE-01 to ST-TEN09-012-FE-05) |
| Contracts | none owned; uses C-TEN09-01, C-TEN09-03, C-TEN09-04 |
| Test cases | 9 (2 security) |
| Test-pack card | ST-TEN09-012-FE-05 |
| Register overrides on cards | 0 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN09-012.1 | AC-TEN-16-05 | {blue}Given a pending invitation, when the administrator presses Send again, then the page says a new link was sent and the earlier link no longer works.{/blue} | TC-TEN09-012-J01, TC-TEN09-012-E01 | ST-TEN09-012-FE-01, ST-TEN09-012-FE-02, ST-TEN09-012-FE-03, ST-TEN09-012-FE-05 |
| TEN09-012.2 | AC-TEN-16-06 | {blue}Given a pending invitation, when the administrator presses Cancel invitation, then the pending row goes and the banner goes.{/blue} | TC-TEN09-012-J02, TC-TEN09-012-E02 | ST-TEN09-012-FE-01, ST-TEN09-012-FE-02, ST-TEN09-012-FE-04, ST-TEN09-012-FE-05 |
| TEN09-012.3 | AC-SEC-TEN-16-11 | {blue}Given repeated Send again presses above the rate, when the server limits them, then the page shows the standard message with the wait time.{/blue} | TC-TEN09-012-S01 | ST-TEN09-012-FE-05 |
| TEN09-012.4 | AC-SEC-TEN-16-13 | {blue}Given Send again or Cancel invitation pressed twice, when the first call is running, then the buttons are off and one call only is sent.{/blue} | TC-TEN09-012-S02 | ST-TEN09-012-FE-05 |

Contract tests:

| Contract | Test case | Made to pass by |
|---|---|---|
| C-TEN09-01 | TC-TEN09-012-C01 | ST-TEN09-012-FE-03, ST-TEN09-012-FE-05 |
| C-TEN09-03 | TC-TEN09-012-C03 | ST-TEN09-012-FE-03, ST-TEN09-012-FE-05 |
| C-TEN09-04 | TC-TEN09-012-C04 | ST-TEN09-012-FE-03, ST-TEN09-012-FE-05 |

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
| 1 | ST-TEN09-012-FE-05 | TC-TEN09-012-E01, TC-TEN09-012-E02, TC-TEN09-012-S01, TC-TEN09-012-S02, TC-TEN09-012-C01, TC-TEN09-012-C03, TC-TEN09-012-C04 | the test file `frontend/tests/e2e/tenant-users/pending-invitation.spec.ts` itself (red) |
| 2 | ST-TEN09-012-FE-03 | TC-TEN09-012-J01, TC-TEN09-012-C01, TC-TEN09-012-C03, TC-TEN09-012-C04 | `frontend/src/features/users/hooks/useResendInvitation.ts`: useResendInvitation |
| 3 | ST-TEN09-012-FE-04 | TC-TEN09-012-J02 | `frontend/src/features/users/hooks/useCancelInvitation.ts`: useCancelInvitation |
| 4 | ST-TEN09-012-FE-01 | TC-TEN09-012-J01, TC-TEN09-012-E01, TC-TEN09-012-J02, TC-TEN09-012-E02 | `frontend/src/features/users/components/PendingInvitationBanner/`: PendingInvitationBanner: text, end date, Send again, Cancel invitation |
| 5 | ST-TEN09-012-FE-02 | TC-TEN09-012-J01, TC-TEN09-012-E01, TC-TEN09-012-J02, TC-TEN09-012-E02 | `frontend/src/features/users/components/UserRowActions/`: UserRowActions: Re-register second factor, Send again, Cancel ... |

## 5. The sub-tasks

### ST-TEN09-012-FE-01 PendingInvitationBanner: text, end date, Send again, Cancel invitation

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/users/components/PendingInvitationBanner/` (New) |
| Classes and methods | `PendingInvitationBanner`: text, end date, Send again, Cancel invitation. Contract: C-TEN09-01, C-TEN09-03, C-TEN09-04 |
| What to do | 1. Create `frontend/src/features/users/components/PendingInvitationBanner/`.<br>2. Build the component `PendingInvitationBanner`. Data only through the hook and service (F8); text is shown as text, never as markup.<br>3. LLD S12, PendingInvitationBanner, step 1: Show the banner when the list has a pending invitation: sent to the name or e-mail, valid 7 days with the end date, each send cancels the earlier link.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-012-FE-05 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN09-012-FE-05: TC-TEN09-012-J01, TC-TEN09-012-E01, TC-TEN09-012-J02, TC-TEN09-012-E02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S12 (6.12), table `Steps: `PendingInvitationBanner` and `UserRowActions`` |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): invite pending. UX test ids: UX-TEN16-03. |
| Done when | the tests named in Test first pass; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: uses the shared day helper `IstDayService`; a test with the clock at 23:00 local time (day 7 / day 90 edge); tests ST-TEN09-012-FE-05. |

### ST-TEN09-012-FE-02 UserRowActions: Re-register second factor, Send again, Cancel ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/users/components/UserRowActions/` (New) |
| Classes and methods | `UserRowActions`: Re-register second factor, Send again, Cancel invitation per row. Contract: C-TEN09-03, C-TEN09-04 |
| What to do | 1. Create `frontend/src/features/users/components/UserRowActions/`.<br>2. Build the component `UserRowActions`. Data only through the hook and service (F8); text is shown as text, never as markup.<br>3. The LLD gives no separate steps for this file: build what the file row says (`UserRowActions`: Re-register second factor, Send again, Cancel invitation per row).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-012-FE-05 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN09-012-FE-05: TC-TEN09-012-J01, TC-TEN09-012-E01, TC-TEN09-012-J02, TC-TEN09-012-E02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S12 (6.12), file table row ST-TEN09-012-FE-02 |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): invite pending. UX test ids: UX-TEN16-03. |
| Done when | the tests named in Test first pass; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-012-FE-03 useResendInvitation

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/users/hooks/useResendInvitation.ts` (New) |
| Classes and methods | `useResendInvitation`. Contract: C-TEN09-03 |
| What to do | 1. Create `frontend/src/features/users/hooks/useResendInvitation.ts`.<br>2. Add the hook `useResendInvitation` (TanStack Query). It owns loading, error and retry state; the key comes from the keys file.<br>3. LLD S12, PendingInvitationBanner, step 2: Send again: button off while the call runs; on success say a new link was sent and the earlier link stops; 429 shows the wait time.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-012-FE-05 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN09-012-FE-05: TC-TEN09-012-J01, TC-TEN09-012-C01, TC-TEN09-012-C03, TC-TEN09-012-C04. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S12 (6.12), table `Steps: `PendingInvitationBanner` and `UserRowActions`` |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): invite pending (not drawn by this card; it supports the screen). UX test ids: UX-TEN16-03. |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 429 (wait time), 5xx and network, each handled; tests TC-TEN09-012-E01, TC-TEN09-012-E02, TC-TEN09-012-C01, TC-TEN09-012-C03, TC-TEN09-012-C04. |

### ST-TEN09-012-FE-04 useCancelInvitation

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/users/hooks/useCancelInvitation.ts` (New) |
| Classes and methods | `useCancelInvitation`. Contract: C-TEN09-04 |
| What to do | 1. Create `frontend/src/features/users/hooks/useCancelInvitation.ts`.<br>2. Add the hook `useCancelInvitation` (TanStack Query). It owns loading, error and retry state; the key comes from the keys file.<br>3. LLD S12, PendingInvitationBanner, step 3: Cancel invitation: button off while the call runs; on success the pending row and the banner go.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-012-FE-05 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN09-012-FE-05: TC-TEN09-012-J02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S12 (6.12), table `Steps: `PendingInvitationBanner` and `UserRowActions`` |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): invite pending (not drawn by this card; it supports the screen). UX test ids: UX-TEN16-03. |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 429 (wait time), 5xx and network, each handled; tests TC-TEN09-012-E01, TC-TEN09-012-E02, TC-TEN09-012-C01, TC-TEN09-012-C03, TC-TEN09-012-C04. |

### ST-TEN09-012-FE-05 pending-invitation.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/tenant-users/pending-invitation.spec.ts` (New) |
| Classes and methods | Playwright: banner, send again, cancel, buttons off while running, limit message. Contract: C-TEN09-01, C-TEN09-03, C-TEN09-04 |
| What to do | 1. Create `frontend/tests/e2e/tenant-users/pending-invitation.spec.ts` (New) before any code card is started.<br>2. Write these cases, red first: Playwright: banner, send again, cancel, buttons off while running, limit message.<br>3. Name each case with its id: TC-TEN09-012-E01, TC-TEN09-012-E02, TC-TEN09-012-S01, TC-TEN09-012-S02, TC-TEN09-012-C01, TC-TEN09-012-C03, TC-TEN09-012-C04.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/e2e-playwright/, docs/releases/R<n>/sprints/S<nn>/test-results/security/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-012-E01, TC-TEN09-012-E02, TC-TEN09-012-S01, TC-TEN09-012-S02, TC-TEN09-012-C01, TC-TEN09-012-C03, TC-TEN09-012-C04. Pack card: ST-TEN09-012-FE-05. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S12 (6.12), file table row ST-TEN09-012-FE-05 |
| OWASP | A07 · AC-SEC-TEN-16-11 · proves the control built in ST-TEN09-002-BE-02: Repeated invitations, resends, resets and redeems are limited with the wait time; A04 · AC-SEC-TEN-16-13 · proves the control built in ST-TEN09-002-BE-07: Invite, resend and cancel pressed twice or replayed give one invitation and one e-mail; a failed step leaves nothing |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): invite pending (not drawn by this card; it supports the screen). UX test ids: UX-TEN16-03. |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN09-012-J01, TC-TEN09-012-E01, TC-TEN09-012-J02, TC-TEN09-012-E02, TC-TEN09-012-S01, TC-TEN09-012-S02, TC-TEN09-012-C01, TC-TEN09-012-C03, TC-TEN09-012-C04); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN09-012-FE-01 | TEN09-012.1, TEN09-012.2 | TC-TEN09-012-J01, TC-TEN09-012-E01, TC-TEN09-012-J02, TC-TEN09-012-E02 | `frontend/src/features/users/components/PendingInvitationBanner/` | S12 (6.12) |
| ST-TEN09-012-FE-02 | TEN09-012.1, TEN09-012.2 | TC-TEN09-012-J01, TC-TEN09-012-E01, TC-TEN09-012-J02, TC-TEN09-012-E02 | `frontend/src/features/users/components/UserRowActions/` | S12 (6.12) |
| ST-TEN09-012-FE-03 | TEN09-012.1, C-TEN09-01, C-TEN09-03, C-TEN09-04 | TC-TEN09-012-J01, TC-TEN09-012-C01, TC-TEN09-012-C03, TC-TEN09-012-C04 | `frontend/src/features/users/hooks/useResendInvitation.ts` | S12 (6.12) |
| ST-TEN09-012-FE-04 | TEN09-012.2 | TC-TEN09-012-J02 | `frontend/src/features/users/hooks/useCancelInvitation.ts` | S12 (6.12) |
| ST-TEN09-012-FE-05 | TEN09-012.1, TEN09-012.2, TEN09-012.3, TEN09-012.4, C-TEN09-01, C-TEN09-03, C-TEN09-04 | TC-TEN09-012-E01, TC-TEN09-012-E02, TC-TEN09-012-S01, TC-TEN09-012-S02, TC-TEN09-012-C01, TC-TEN09-012-C03, TC-TEN09-012-C04 | `frontend/tests/e2e/tenant-users/pending-invitation.spec.ts` | S12 (6.12) |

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
| 1 | Appendix B point 2: resend and cancel calls not in Annex D (paths suggested) | Point 2: Resend, cancel and redeem paths built as written (Suggested); table `invitations` and the 7-day rule built as Suggested. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN09-012 (5 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
