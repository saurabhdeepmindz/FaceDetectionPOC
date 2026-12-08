# Sub-tasks US-TEN09-013 Re-register second factor dialog

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN09-013. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN09-013 Re-register second factor dialog (FE) |
| Epic | EPIC-TEN-09 (M002 Tenant Workspace Administration (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md` slice(s) S13 (6.13); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 3 cards (ST-TEN09-013-FE-01 to ST-TEN09-013-FE-03) |
| Contracts | none owned; uses C-TEN09-05 |
| Test cases | 5 (2 security) |
| Test-pack card | ST-TEN09-013-FE-03 |
| Register overrides on cards | 0 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN09-013.1 | AC-TEN-16-10 | {blue}Given the Re-register second factor dialog for a named user, when an Administrator of the same tenant presses Approve reset, then the page says the user's current authenticator stops working at once and the user sets up the authenticator again at the next sign-in.{/blue} | TC-TEN09-013-J01, TC-TEN09-013-E01 | ST-TEN09-013-FE-01, ST-TEN09-013-FE-02, ST-TEN09-013-FE-03 |
| TEN09-013.2 | AC-SEC-TEN-16-06 | Given the server refuses the reset (Viewer, user of another tenant or platform user), when the dialog receives the refusal, then it shows a plain message and nothing changes in the table. | TC-TEN09-013-S01 | ST-TEN09-013-FE-03 |
| TEN09-013.3 | AC-SEC-TEN-16-11 | {blue}Given repeated resets above the rate, when the server limits them, then the dialog shows the standard message with the wait time.{/blue} | TC-TEN09-013-S02 | ST-TEN09-013-FE-03 |

Contract tests:

| Contract | Test case | Made to pass by |
|---|---|---|
| C-TEN09-05 | TC-TEN09-013-C05 | ST-TEN09-013-FE-02, ST-TEN09-013-FE-03 |

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (no `ST-TEN09-000-..` ids). The prerequisites below are reached through platform classes and ports with stand-ins (LLD section 8).

| Prerequisite | Source | Stand-in until it exists |
|---|---|---|
| Reuse ConfirmWithReason (EPIC-SEC-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Foundation (LLD 6.0): Ported stylesheet `hf-tokens.css`, `hf-ui.css` (`.page-head`, `.card`, `.tbl`, `.alert`, `.btn`, `.modal`, `.field`, `.pill`) | HF source `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/assets/`; target `frontend/tokens/` and Tailwind classes (F11) | `tokens/`, `styles/` exist, empty |
| Foundation (LLD 6.0): `TenantShell`, `SideMenu` (Viewer menu hides this page), `TopBar`, `Breadcrumbs` | `frontend/src/components/layout/`, `app/(tenant)/layout.tsx` | Not in the repo |
| Foundation (LLD 6.0): `Button`, `Input`, `Select`, `Modal`, `Card`, `Table`, `Alert`, `Pill`, `PageHeader` | `frontend/src/components/ui/` | Not in the repo |
| Foundation (LLD 6.0): `ConfirmWithReason`, `EmptyState` | `frontend/src/components/console/` (EPIC-SEC-01) | Not in the repo |
| Foundation (LLD 6.0): `api-client.ts`, `errors.ts`; session store (role, tenant) | `frontend/src/lib/`, `frontend/src/store/` | Not in the repo |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN09-013-FE-03 | TC-TEN09-013-E01, TC-TEN09-013-S01, TC-TEN09-013-S02, TC-TEN09-013-C05 | the test file `frontend/tests/e2e/tenant-users/re-register-dialog.spec.ts` itself (red) |
| 2 | ST-TEN09-013-FE-02 | TC-TEN09-013-J01, TC-TEN09-013-C05 | `frontend/src/features/users/hooks/useResetSecondFactor.ts`: useResetSecondFactor |
| 3 | ST-TEN09-013-FE-01 | TC-TEN09-013-J01, TC-TEN09-013-E01 | `frontend/src/features/users/components/ReRegisterSecondFactorDialog/`: ReRegisterSecondFactorDialog: names the user, onApprove, plain ... |

## 5. The sub-tasks

### ST-TEN09-013-FE-01 ReRegisterSecondFactorDialog: names the user, onApprove, plain ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/users/components/ReRegisterSecondFactorDialog/` (New; Uses `ConfirmWithReason` of EPIC-SEC-01 (not in the repo yet)) |
| Classes and methods | `ReRegisterSecondFactorDialog`: names the user, `onApprove`, plain refusal message. Contract: C-TEN09-05 |
| What to do | 1. Create `frontend/src/features/users/components/ReRegisterSecondFactorDialog/`.<br>2. Build the component `ReRegisterSecondFactorDialog`, `onApprove`. Data only through the hook and service (F8); text is shown as text, never as markup.<br>3. LLD S13, ReRegisterSecondFactorDialog.onApprove, step 1: Open from the row action; the dialog names the user. {blue}Neutral wording instead of His (reported).{/blue}<br>4. LLD S13, ReRegisterSecondFactorDialog.onApprove, step 2: Approve reset: one call; success says the authenticator stops working at once and the user sets it up again at the next sign-in.<br>5. LLD S13, ReRegisterSecondFactorDialog.onApprove, step 3: 403 (Viewer, other tenant, platform user): plain message, table unchanged. 429: standard message with the wait time.<br>6. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN09-012-FE-02 (`UserRowActions`); ST-TEN09-013-FE-02 (`useResetSecondFactor`); Reuse ConfirmWithReason (EPIC-SEC-01); ST-TEN09-014-FE-03 (`RequestErrorNotice`); ST-TEN09-013-FE-03 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN09-013-FE-03: TC-TEN09-013-J01, TC-TEN09-013-E01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S13 (6.13), table `Steps: `ReRegisterSecondFactorDialog.onApprove`` |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): re-register dialog. UX test ids: UX-TEN16-04. |
| Done when | the tests named in Test first pass; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Credential question: no code, password or e-mail address typed here; not applicable. |

### ST-TEN09-013-FE-02 useResetSecondFactor

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/users/hooks/useResetSecondFactor.ts` (New) |
| Classes and methods | `useResetSecondFactor`. Contract: C-TEN09-05 |
| What to do | 1. Create `frontend/src/features/users/hooks/useResetSecondFactor.ts`.<br>2. Add the hook `useResetSecondFactor` (TanStack Query). It owns loading, error and retry state; the key comes from the keys file.<br>3. LLD S13, ReRegisterSecondFactorDialog.onApprove, step 2: Approve reset: one call; success says the authenticator stops working at once and the user sets it up again at the next sign-in.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | Reuse ConfirmWithReason (EPIC-SEC-01); ST-TEN09-013-FE-03 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN09-013-FE-03: TC-TEN09-013-J01, TC-TEN09-013-C05. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S13 (6.13), table `Steps: `ReRegisterSecondFactorDialog.onApprove`` |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): re-register dialog (not drawn by this card; it supports the screen). UX test ids: UX-TEN16-04. |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 429 (wait time), 5xx and network, each handled; tests TC-TEN09-013-E01, TC-TEN09-013-C05. |

### ST-TEN09-013-FE-03 re-register-dialog.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/tenant-users/re-register-dialog.spec.ts` (New) |
| Classes and methods | Playwright: approve, refusal message, limit message. Contract: C-TEN09-05 |
| What to do | 1. Create `frontend/tests/e2e/tenant-users/re-register-dialog.spec.ts` (New) before any code card is started.<br>2. Write these cases, red first: Playwright: approve, refusal message, limit message.<br>3. Name each case with its id: TC-TEN09-013-E01, TC-TEN09-013-S01, TC-TEN09-013-S02, TC-TEN09-013-C05.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/e2e-playwright/, docs/releases/R<n>/sprints/S<nn>/test-results/security/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-013-E01, TC-TEN09-013-S01, TC-TEN09-013-S02, TC-TEN09-013-C05. Pack card: ST-TEN09-013-FE-03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S13 (6.13), file table row ST-TEN09-013-FE-03 |
| OWASP | A01 · AC-SEC-TEN-16-06 · proves the control built in ST-TEN09-005-BE-02: Only an Administrator of the same tenant can approve a second-factor reset; A07 · AC-SEC-TEN-16-11 · proves the control built in ST-TEN09-002-BE-02: Repeated invitations, resends, resets and redeems are limited with the wait time |
| HF reference | `HF-TEN-16-tenant-users-and-roles.html`, state(s): re-register dialog (not drawn by this card; it supports the screen). UX test ids: UX-TEN16-04. |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN09-013-J01, TC-TEN09-013-E01, TC-TEN09-013-S01, TC-TEN09-013-S02, TC-TEN09-013-C05); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN09-013-FE-01 | TEN09-013.1 | TC-TEN09-013-J01, TC-TEN09-013-E01 | `frontend/src/features/users/components/ReRegisterSecondFactorDialog/` | S13 (6.13) |
| ST-TEN09-013-FE-02 | TEN09-013.1, C-TEN09-05 | TC-TEN09-013-J01, TC-TEN09-013-C05 | `frontend/src/features/users/hooks/useResetSecondFactor.ts` | S13 (6.13) |
| ST-TEN09-013-FE-03 | TEN09-013.1, TEN09-013.2, TEN09-013.3, C-TEN09-05 | TC-TEN09-013-E01, TC-TEN09-013-S01, TC-TEN09-013-S02, TC-TEN09-013-C05 | `frontend/tests/e2e/tenant-users/re-register-dialog.spec.ts` | S13 (6.13) |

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
| 1 | Appendix B point 4: own reset and the single-administrator tenant | Point 4: Self-approval refused by default and a tenant with one administrator needs a platform path (Suggested); an Open point, not a blocker. | Open |
| 2 | Appendix B point 6: the action is offered on a user who has not registered yet | Point 6: Three states derived by `SecondFactorStatePolicy`; Re-register is offered on a not-registered user until decided. | Open |
| 3 | The Re-register action carries the request id (DR-07); the HF dialog has no request id field | {blue}Take the request id from the open reset request read (`ResetRequestRepository.list_open_for_approver`); confirm with EPIC-LGN-01.{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN09-013 (3 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
