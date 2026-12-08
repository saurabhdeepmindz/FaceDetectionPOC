# Sub-tasks US-TEN09-009 Users and roles test pack: tenant isolation and role matrix

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN09-009. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN09-009 Users and roles test pack: tenant isolation and role matrix (INT) |
| Epic | EPIC-TEN-09 (M002 Tenant Workspace Administration (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md` slice(s) S9 (6.9); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 2 cards (ST-TEN09-009-IN-01 to ST-TEN09-009-IN-02) |
| Contracts | none owned; uses none |
| Test cases | 7 (5 security) |
| Test-pack card | ST-TEN09-009-IN-01 |
| Register overrides on cards | 0 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN09-009.1 | AC-TEN-16-11 | {blue}Given a Viewer, when they use the console, then they read Dashboard, Usage, Audit log and Accuracy and speed and change nothing; the other menu items, including this page, are hidden (T-D9).{/blue} | TC-TEN09-009-P01, TC-TEN09-009-E01 | ST-TEN09-009-IN-01, ST-TEN09-009-IN-02 |
| TEN09-009.2 | AC-SEC-TEN-16-01 | Given users of two tenants, when each calls the list, invite, resend, cancel and reset with the other tenant's identifiers, then nothing of the other tenant is returned or changed and every attempt is recorded. | TC-TEN09-009-S01 | ST-TEN09-009-IN-01 |
| TEN09-009.3 | AC-SEC-TEN-16-02 | {blue}Given a Viewer, when every write route of this epic is called directly, then every call is refused and nothing changes.{/blue} | TC-TEN09-009-S02 | ST-TEN09-009-IN-01 |
| TEN09-009.4 | AC-SEC-TEN-16-03 | {blue}Given a Platform Super Admin and a Platform Support user, when they call every tenant user route, then every call is refused.{/blue} | TC-TEN09-009-S03 | ST-TEN09-009-IN-01 |
| TEN09-009.5 | AC-SEC-TEN-16-05 | {blue}Given an Administrator and a Viewer, when each tries to raise their own role or invite a platform role, then the server refuses it.{/blue} | TC-TEN09-009-S04 | ST-TEN09-009-IN-01 |
| TEN09-009.6 | AC-SEC-TEN-16-18 | {blue}Given the build of this epic, when the dependency audit runs, then critical and high findings with a fix stop the build; this epic adds no new library.{/blue} | TC-TEN09-009-S05 | ST-TEN09-009-IN-01 |

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (no `ST-TEN09-000-..` ids). The prerequisites below are reached through platform classes and ports with stand-ins (LLD section 8).

| Prerequisite | Source | Stand-in until it exists |
|---|---|---|
| none beyond the story's own cards | - | - |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN09-009-IN-01 | TC-TEN09-009-P01, TC-TEN09-009-S01, TC-TEN09-009-S02, TC-TEN09-009-S03, TC-TEN09-009-S04, TC-TEN09-009-S05 | the test file `backend/tests/security/accounts/test_tenant_users_role_matrix.py` itself (red) |
| 2 | ST-TEN09-009-IN-02 | TC-TEN09-009-E01 | the test file `frontend/tests/e2e/tenant-users/viewer-menu.spec.ts` itself (red) |

## 5. The sub-tasks

### ST-TEN09-009-IN-01 test_tenant_users_role_matrix.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/accounts/test_tenant_users_role_matrix.py` (New) |
| Classes and methods | `TestTenantUsersRoleMatrix`, `TestTenantUsersDependencyAudit` (two tenants, Administrator, Viewer, Super Admin, Support; every route). Contract: C-TEN09-01 to C-TEN09-06 |
| What to do | 1. Create `backend/tests/security/accounts/test_tenant_users_role_matrix.py` (New) before any code card is started.<br>2. Write these cases, red first: two tenants, Administrator, Viewer, Super Admin, Support; every route.<br>3. Name each case with its id: TC-TEN09-009-P01, TC-TEN09-009-S01, TC-TEN09-009-S02, TC-TEN09-009-S03, TC-TEN09-009-S04, TC-TEN09-009-S05.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/api-pytest/, docs/releases/R<n>/sprints/S<nn>/test-results/security/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-009-P01, TC-TEN09-009-S01, TC-TEN09-009-S02, TC-TEN09-009-S03, TC-TEN09-009-S04, TC-TEN09-009-S05. Pack card: ST-TEN09-009-IN-01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9 (6.9), file table row ST-TEN09-009-IN-01 |
| OWASP | A06 · AC-SEC-TEN-16-18 · Dependency audit stops the build on a critical or high finding with a fix; no new library; A01 · AC-SEC-TEN-16-01 · proves the control built in ST-TEN09-001-BE-02: A user of tenant A cannot list, invite, resend, cancel or reset anything of tenant B: the tenant comes from the session, other identifiers are ignored and recorded; A01 · AC-SEC-TEN-16-02 · proves the control built in ST-TEN09-001-BE-02: A Viewer calling a write route directly is refused, nothing changes, the refusal is recorded; A01 · AC-SEC-TEN-16-03 · proves the control built in ST-TEN09-001-BE-02: Platform Super Admin and Platform Support are refused on every tenant user route; A01 · AC-SEC-TEN-16-05 · proves the control built in ST-TEN09-002-BE-06: No one raises their own role or invites a role above their own |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN09-009-P01, TC-TEN09-009-E01, TC-TEN09-009-S01, TC-TEN09-009-S02, TC-TEN09-009-S03, TC-TEN09-009-S04, TC-TEN09-009-S05); the security test(s) `TC-TEN09-009-S05` of AC-SEC-TEN-16-18 pass, and `@owasp A06 AC-SEC-TEN-16-18` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-009-IN-02 viewer-menu.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/tenant-users/viewer-menu.spec.ts` (New) |
| Classes and methods | Playwright: Viewer sees four pages and this page is hidden. Contract: C-TEN09-01 |
| What to do | 1. Create `frontend/tests/e2e/tenant-users/viewer-menu.spec.ts` (New) before any code card is started.<br>2. Write these cases, red first: Playwright: Viewer sees four pages and this page is hidden.<br>3. Name each case with its id: TC-TEN09-009-E01.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/e2e-playwright/. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-009-E01. Pack card: ST-TEN09-009-IN-01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9 (6.9), file table row ST-TEN09-009-IN-02 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN09-009-IN-01 | TEN09-009.1, TEN09-009.2, TEN09-009.3, TEN09-009.4, TEN09-009.5, TEN09-009.6 | TC-TEN09-009-P01, TC-TEN09-009-S01, TC-TEN09-009-S02, TC-TEN09-009-S03, TC-TEN09-009-S04, TC-TEN09-009-S05 | `backend/tests/security/accounts/test_tenant_users_role_matrix.py` | S9 (6.9) |
| ST-TEN09-009-IN-02 | TEN09-009.1 | TC-TEN09-009-E01 | `frontend/tests/e2e/tenant-users/viewer-menu.spec.ts` | S9 (6.9) |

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
| 1 | none raised for this story | - | - |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN09-009 (2 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
