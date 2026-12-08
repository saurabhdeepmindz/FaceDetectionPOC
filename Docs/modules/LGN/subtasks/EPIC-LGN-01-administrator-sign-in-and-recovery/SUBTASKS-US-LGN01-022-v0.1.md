# Sub-tasks US-LGN01-022 Both consoles work end to end: invitation, sign-in, lock and unlock, reset and landing pages (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose and status

One card per sub-task id that the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids are fixed by the LLD and are not changed here. Hours are shared out at sprint planning, never here.

| Item | Value |
|---|---|
| Story | US-LGN01-022 Both consoles work end to end: invitation, sign-in, lock and unlock, reset and landing pages (INT) |
| Epic | EPIC-LGN-01 Administrator sign-in and recovery |
| Built from | Story set v0.1 (`stories.json`), LLD EPIC-LGN-01 v0.1 (slice S11), decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where it differs from the LLD) |
| Sub-task count | 3 |
| Criteria | 3 (1 security) |
| Story size (from the story) | High |
| Pseudo-code | Not yet written (pass 2). Each card names the LLD table its steps come from. |
| Version | v0.1, 5 December 2026 |
| Status | Draft for review |

## 2. Acceptance criteria and tests

Test case ids use the form `TC-LGN01-022-<letter><nn>`. Letters for this story: P = API chain test (pytest); E = Journey test (Playwright); S = security test (one per security criterion, in the security suite). Security criteria are counted separately.

| Criterion | Epic criterion | What it says | Test case(s) | Test name or file | Sub-tasks that make it pass |
|---|---|---|---|---|---|
| AC-US-LGN01-022-01 | AC-LGN-01-01 | Given an administrator with an account and a registered app, when they sign in, then the platform roles see the platform menu and the tenant roles the tenant menu, and the role comes from the account. | TC-LGN01-022-P01 (P); TC-LGN01-022-E01 (E) | P: `test_invitation_to_first_sign_in, test_four_roles_own_menu`; E: admin-sign-in-chain.spec.ts: invitation, set password, set up app, sign in, platform and tenant landing | `ST-LGN01-022-IN-01`, `ST-LGN01-022-IN-02`, `ST-LGN01-022-IN-03` |
| AC-US-LGN01-022-02 | AC-LGN-01-08 | Given a locked account, when the named administrator unlocks it from PLT-08 or TEN-16, then the owner signs in again with the same password and second factor, and the count starts at zero. | TC-LGN01-022-P02 (P); TC-LGN01-022-E02 (E) | P: `test_lock_unlock_same_password_and_app`; E: admin-sign-in-chain.spec.ts: lock and unlock | `ST-LGN01-022-IN-01`, `ST-LGN01-022-IN-02`, `ST-LGN01-022-IN-03` |
| AC-US-LGN01-022-03 | AC-SEC-LGN-01-10 | Given a reset request of a tenant user, when an Administrator of another tenant tries to approve it, then the server refuses it and the refusal is logged. | TC-LGN01-022-S01 (S) | `test_ac_sec_lgn_01_10` in `backend/tests/security/test_sign_in_controls.py`; also: `test_other_tenant_approval_refused` | `ST-LGN01-022-IN-01`, `ST-LGN01-022-IN-02` |

The test-pack card of this story is `ST-LGN01-022-IN-02`. It is not done last: every other card starts by writing its own tests from it.

## 3. What must exist first

No foundation sub-tasks `ST-LGN01-000-..` are reserved in the LLD (section 6.0 lists no ids). What the cards of this story need that is not built by this story:

| Needs | Owner | Stand-in until it exists |
|---|---|---|
| Unlock and Approve actions of the user lists | EPIC-PLT-04, EPIC-TEN-09 | `ApproverClient` calls C-LGN01-03 and C-LGN01-11 directly (LLD 8.1) |
| E-mail service INT-04 behind `MailSenderPort` (DR-04) | Host e-mail service via EPIC-SEC-01 outside-call client | Local file adapter in tests and development, refused in the production profile |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 0 | `ST-LGN01-022-IN-02` | All cases of section 2, as failing tests (S cases as placeholders) | Closes last; written first |
| 1 | `ST-LGN01-022-IN-01` | Unit test of the card; TC-LGN01-022-P01, TC-LGN01-022-P02, TC-LGN01-022-S01 | auth_chain_fakes.py |
| 2 | `ST-LGN01-022-IN-03` | Unit test of the card; TC-LGN01-022-P01, TC-LGN01-022-P02 | admin-sign-in-chain.spec.ts |

## 5. The sub-tasks

Each card has the rows: Relative size, Files, Classes and methods, What to do, Depends on, Test first, Pseudo-code, OWASP (only where the LLD control table gives the card a control), Done when, Prevention checks. Cards follow the LLD order.

### ST-LGN01-022-IN-01 auth_chain_fakes.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/auth_chain_fakes.py` : New |
| Classes and methods | ApproverClient: unlock, approve; FakeFirstAdminInvite: create (stand-ins for the PLT-08 and TEN-16 actions and for the PLT-01 invitation; removed when those epics exist) |
| What to do | Write the two test stand-ins: `ApproverClient` (calls the unlock and approve contracts C-LGN01-03 and C-LGN01-11 through a test client) and `FakeFirstAdminInvite` (stands in for the EPIC-PLT-01 invitation). Remove them when EPIC-PLT-04, EPIC-TEN-09 and EPIC-PLT-01 exist. |
| Depends on | No other card of this epic |
| Test first | Test card of an INT or test-support file; its cases are in section 2 of this document and in the test-pack card ST-LGN01-022-IN-02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S11, file table row ST-LGN01-022-IN-01 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | Both stand-ins work in the chain tests and are marked for removal; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-022-IN-02 test_sign_in_chain_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_sign_in_chain_api.py` : New |
| Classes and methods | test_invitation_to_first_sign_in, test_four_roles_own_menu, test_lock_unlock_same_password_and_app, test_reset_request_approve_use_once, test_old_password_and_app_stop, test_other_tenant_approval_refused, test_rollback_set_password_and_register |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: `test_invitation_to_first_sign_in`; `test_four_roles_own_menu`; `test_lock_unlock_same_password_and_app`; `test_reset_request_approve_use_once`; `test_old_password_and_app_stop`; `test_other_tenant_approval_refused`; `test_rollback_set_password_and_register`.<br>Security tests: S01 (`test_ac_sec_lgn_01_10`). Each is written first as a placeholder from the criterion's Given / When / Then, runs in the security suite and saves under `.../test-results/security/`. |
| Depends on | No other card of this epic |
| Test first | All cases of the story, in file `backend/tests/api/test_sign_in_chain_api.py`: TC-LGN01-022-P01, TC-LGN01-022-E01, TC-LGN01-022-P02, TC-LGN01-022-E02, TC-LGN01-022-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S11, file table row ST-LGN01-022-IN-02 (no steps table for this item; the 'Classes and methods' text is the brief) |
| OWASP | A01 · AC-SEC-LGN-01-10 · proves the control (the security test of the criterion); the control is built by ST-LGN01-003-BE-03, ST-LGN01-003-BE-09, ST-LGN01-011-BE-03 (LLD 7a) |
| Done when | Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: test_rollback_set_password_and_register in the chain (sets the password, fails the registration, shows the password step is undone or restartable as the LLD states). Not applicable: date rule, form. |

### ST-LGN01-022-IN-03 admin-sign-in-chain.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/admin-sign-in-chain.spec.ts` : New |
| Classes and methods | invitation, set password, set up app, sign in, platform and tenant landing, lock and unlock, reset |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: invitation; set password; set up app; sign in; platform and tenant landing; lock and unlock; reset. |
| Depends on | No other card of this epic |
| Test first | Test card of an INT or test-support file; its cases are in section 2 of this document and in the test-pack card ST-LGN01-022-IN-02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S11, file table row ST-LGN01-022-IN-03 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-LGN01-022-IN-01` | AC-LGN-01-01, AC-LGN-01-08, AC-SEC-LGN-01-10 | TC-LGN01-022-P01, TC-LGN01-022-P02, TC-LGN01-022-S01 | `backend/tests/api/auth_chain_fakes.py` | LLD S11 |
| `ST-LGN01-022-IN-02` | all | all | `backend/tests/api/test_sign_in_chain_api.py` | LLD S11 |
| `ST-LGN01-022-IN-03` | AC-LGN-01-01, AC-LGN-01-08 | TC-LGN01-022-P01, TC-LGN01-022-P02 | `frontend/tests/e2e/admin-sign-in-chain.spec.ts` | LLD S11 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2). Until it exists, build from the 'What to do' steps of the card.
- Test first: write the tests of the card before the code; the test-pack card holds the cases of the story.
- Update the LLD with the code: if the build differs, change the LLD file table and tell the owner.
- Status values in the class block: pseudo, then elaborated, then built. A card with an OWASP row is not marked built until its security test passes and `@owasp` is in the class block.
- No secrets in logs: a password, a code, a link value or a secret never reaches a log line, an address, a body or an audit entry.
- Reuse the EPIC-SEC-01 classes; do not copy them. Where the decision register (DR-nn) and the LLD differ, the register applies.
- Limits: no file over 250 lines, no method over 30 lines.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | TBD-LGN01-06: Where the Approve action lives | {blue}C-LGN01-11 and the list reader built here; chain tests call it directly{/blue} | Open |
| 2 | TBD-LGN01-16: Single sign-on (Q-IAM-01) | {blue}Not built; `SessionIssueService.issue_session` is the one door{/blue} | Open |
| 3 | DR-07: Approve and Unlock buttons come from EPIC-PLT-04 and EPIC-TEN-09; the chain uses ApproverClient until then. | {blue}Repeat the chain on the real epics when they exist{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-task cards (pass 1; pseudo-code not yet written) | Deepmindz |
