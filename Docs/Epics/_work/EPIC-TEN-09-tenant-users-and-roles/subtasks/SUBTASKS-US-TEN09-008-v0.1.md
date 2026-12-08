# Sub-tasks US-TEN09-008 First sign-in from the invitation and effect of the reset

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN09-008. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN09-008 First sign-in from the invitation and effect of the reset (INT) |
| Epic | EPIC-TEN-09 (M002 Tenant Workspace Administration (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md` slice(s) S8 (6.8); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 2 cards (ST-TEN09-008-IN-01 to ST-TEN09-008-IN-02) |
| Contracts | none owned; uses none |
| Test cases | 6 (2 security) |
| Test-pack card | ST-TEN09-008-IN-01 |
| Register overrides on cards | 0 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN09-008.1 | AC-TEN-16-07 | {blue}Given an invited person who opens the link in time, when they set a password and register the second factor on the sign-in screen, then their row shows Registered and they have the role the Administrator chose.{/blue} | TC-TEN09-008-P01, TC-TEN09-008-E01 | ST-TEN09-008-IN-01, ST-TEN09-008-IN-02 |
| TEN09-008.2 | AC-TEN-16-10 | {blue}Given the Re-register second factor dialog was approved for a named user, when the user next signs in, then the old authenticator is refused and the user sets up the authenticator again.{/blue} | TC-TEN09-008-P02, TC-TEN09-008-E02 | ST-TEN09-008-IN-01, ST-TEN09-008-IN-02 |
| TEN09-008.3 | AC-SEC-TEN-16-07 | {blue}Given an invitation link, when it is used a second time after the first sign-in, then it is refused with one message.{/blue} | TC-TEN09-008-S01 | ST-TEN09-008-IN-01 |
| TEN09-008.4 | AC-SEC-TEN-16-09 | {blue}Given an approved reset, when the user signs in with the old authenticator code or an old session, then it is refused at once and the user must register again.{/blue} | TC-TEN09-008-S02 | ST-TEN09-008-IN-01 |

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (no `ST-TEN09-000-..` ids). The prerequisites below are reached through platform classes and ports with stand-ins (LLD section 8).

| Prerequisite | Source | Stand-in until it exists |
|---|---|---|
| none beyond the story's own cards | - | - |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN09-008-IN-01 | TC-TEN09-008-P01, TC-TEN09-008-P02, TC-TEN09-008-S01, TC-TEN09-008-S02 | the test file `backend/tests/api/accounts/test_invitation_to_first_signin_api.py` itself (red) |
| 2 | ST-TEN09-008-IN-02 | TC-TEN09-008-E01, TC-TEN09-008-E02 | the test file `frontend/tests/e2e/tenant-users/invitation-and-reset-journey.spec.ts` itself (red) |

## 5. The sub-tasks

### ST-TEN09-008-IN-01 test_invitation_to_first_signin_api.py

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/api/accounts/test_invitation_to_first_signin_api.py` (New) |
| Classes and methods | `TestInvitationToFirstSignIn` (P, S: invite, read link from the mail stub, redeem, set password, register, list shows Registered; second use refused). Contract: C-TEN09-02, C-TEN09-05, C-TEN09-06 |
| What to do | 1. Create `backend/tests/api/accounts/test_invitation_to_first_signin_api.py` (New) before any code card is started.<br>2. Write these cases, red first: P, S: invite, read link from the mail stub, redeem, set password, register, list shows Registered; second use refused.<br>3. Name each case with its id: TC-TEN09-008-P01, TC-TEN09-008-P02, TC-TEN09-008-S01, TC-TEN09-008-S02.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/api-pytest/, docs/releases/R<n>/sprints/S<nn>/test-results/security/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-008-P01, TC-TEN09-008-P02, TC-TEN09-008-S01, TC-TEN09-008-S02. Pack card: ST-TEN09-008-IN-01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 (6.8), file table row ST-TEN09-008-IN-01 |
| OWASP | A07 · AC-SEC-TEN-16-07 · proves the control built in ST-TEN09-006-BE-04: An invitation link is used once; refused after use, after 7 days, after cancel or after a newer link, with one message; A07 · AC-SEC-TEN-16-09 · proves the control built in ST-TEN09-005-BE-02: After a reset the old authenticator code and old sessions are refused at once |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN09-008-P01, TC-TEN09-008-E01, TC-TEN09-008-P02, TC-TEN09-008-E02, TC-TEN09-008-S01, TC-TEN09-008-S02); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN09-008-IN-02 invitation-and-reset-journey.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/tenant-users/invitation-and-reset-journey.spec.ts` (New) |
| Classes and methods | Playwright: invite, sign-in screen, list shows Registered; approve reset, old code refused, set up again. Contract: C-TEN09-02, C-TEN09-05, C-TEN09-06 |
| What to do | 1. Create `frontend/tests/e2e/tenant-users/invitation-and-reset-journey.spec.ts` (New) before any code card is started.<br>2. Write these cases, red first: Playwright: invite, sign-in screen, list shows Registered; approve reset, old code refused, set up again.<br>3. Name each case with its id: TC-TEN09-008-E01, TC-TEN09-008-E02.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/e2e-playwright/. |
| Depends on | ST-TEN09-002-BE-16 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN09-008-E01, TC-TEN09-008-E02. Pack card: ST-TEN09-008-IN-01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 (6.8), file table row ST-TEN09-008-IN-02 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN09-008-IN-01 | TEN09-008.1, TEN09-008.2, TEN09-008.3, TEN09-008.4 | TC-TEN09-008-P01, TC-TEN09-008-P02, TC-TEN09-008-S01, TC-TEN09-008-S02 | `backend/tests/api/accounts/test_invitation_to_first_signin_api.py` | S8 (6.8) |
| ST-TEN09-008-IN-02 | TEN09-008.1, TEN09-008.2 | TC-TEN09-008-E01, TC-TEN09-008-E02 | `frontend/tests/e2e/tenant-users/invitation-and-reset-journey.spec.ts` | S8 (6.8) |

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
| 1 | TBD-Future EPIC-LGN-01: stories of the sign-in screen state Set password from the invitation and of the reset (FR-006.1, FR-006.4) | Journey tests (S8) use the LGN-01 screens by their route; story ids filled in when the LGN-01 story set is final. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN09-008 (2 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
