# Sub-tasks US-LGN01-014 First Super Administrator is created by a command, with no default credentials (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose and status

One card per sub-task id that the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids are fixed by the LLD and are not changed here. Hours are shared out at sprint planning, never here.

| Item | Value |
|---|---|
| Story | US-LGN01-014 First Super Administrator is created by a command, with no default credentials (BE) |
| Epic | EPIC-LGN-01 Administrator sign-in and recovery |
| Built from | Story set v0.1 (`stories.json`), LLD EPIC-LGN-01 v0.1 (slice S6), decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where it differs from the LLD) |
| Sub-task count | 4 |
| Criteria | 1 (1 security) |
| Story size (from the story) | Low |
| Pseudo-code | Not yet written (pass 2). Each card names the LLD table its steps come from. |
| Version | v0.1, 5 December 2026 |
| Status | Draft for review |

## 2. Acceptance criteria and tests

Test case ids use the form `TC-LGN01-014-<letter><nn>`. Letters for this story: J = Unit test (pytest, beside the code); P = API test (pytest, httpx); S = security test (one per security criterion, in the security suite). Security criteria are counted separately.

| Criterion | Epic criterion | What it says | Test case(s) | Test name or file | Sub-tasks that make it pass |
|---|---|---|---|---|---|
| AC-US-LGN01-014-01 | AC-SEC-LGN-01-18 | Given the production system, when it is inspected, then there are no demo accounts, no demo codes and no default credentials, and the first Super Administrator was created by the command and holds no preset password. | TC-LGN01-014-S01 (S) | `test_ac_sec_lgn_01_18` in `backend/tests/security/test_create_super_admin_command.py`; also: `test_creates_without_password`, `test_invitation_sent`, `test_second_run_refused`, `test_audit_entry`, `test_no_default_credential_in_production_profile` | `ST-LGN01-014-BE-01`, `ST-LGN01-014-BE-02`, `ST-LGN01-014-BE-03`, `ST-LGN01-014-BE-04` (test pack) |

This story has no non-security criterion, so there are no J, P or E cases; the S case of each criterion is the test.

The test-pack card of this story is `ST-LGN01-014-BE-04`. It is not done last: every other card starts by writing its own tests from it.

## 3. What must exist first

No foundation sub-tasks `ST-LGN01-000-..` are reserved in the LLD (section 6.0 lists no ids). What the cards of this story need that is not built by this story:

| Needs | Owner | Stand-in until it exists |
|---|---|---|
| E-mail service INT-04 behind `MailSenderPort` (DR-04) | Host e-mail service via EPIC-SEC-01 outside-call client | Local file adapter in tests and development, refused in the production profile |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 0 | `ST-LGN01-014-BE-04` | All cases of section 2, as failing tests (S cases as placeholders) | Closes last; written first |
| 1 | `ST-LGN01-014-BE-01` | Unit test of the card; TC-LGN01-014-S01 | CreateSuperAdminCommand.run ... |
| 2 | `ST-LGN01-014-BE-03` | Unit test of the card; TC-LGN01-014-S01 | UnlockAccountCommand.run |
| 3 | `ST-LGN01-014-BE-02` | Unit test of the card; TC-LGN01-014-S01 | main.register_commands |

## 5. The sub-tasks

Each card has the rows: Relative size, Files, Classes and methods, What to do, Depends on, Test first, Pseudo-code, OWASP (only where the LLD control table gives the card a control), Done when, Prevention checks. Cards follow the LLD order.

### ST-LGN01-014-BE-01 CreateSuperAdminCommand.run ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/control_panel/commands/create_super_admin_command.py` : New (planned in structure) |
| Classes and methods | CreateSuperAdminCommand: run, parse_args, validate_email (no password set or printed; a second run for the same e-mail is refused) |
| What to do | Write the command class named with its run method. It runs on the host only and prints no secret.<br>Rules from the LLD: no password set or printed; a second run for the same e-mail is refused. |
| Depends on | No other card of this epic; platform: Reuse the production settings check (EPIC-SEC-01) |
| Test first | Write first: unit test beside the code: `backend/apps/control_panel/commands/test_create_super_admin_command.py` (G7); test cases it helps pass: TC-LGN01-014-S01; the API or journey cases are in the test-pack card ST-LGN01-014-BE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6, file table row ST-LGN01-014-BE-01 (no steps table for this item; the 'Classes and methods' text is the brief) |
| OWASP | A05 · AC-SEC-LGN-01-18 · The production system has no demo account, no demo code and no default credential; the first Super Administrator holds no preset password |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the security test TC-LGN01-014-S01 of `AC-SEC-LGN-01-18` passes, and `@owasp A05 AC-SEC-LGN-01-18` is in the class block of the pseudo-code; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-014-BE-02 main.register_commands

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/control_panel/main.py` : Extend (skeleton, `create_app` raises NotImplementedError) |
| Classes and methods | main: register_commands (adds the command entry point) |
| What to do | Extend create_app / the entry point as named: register routers or commands under /admin/v1 and set the default guard and the standard handler. Add only what is named; other epics add theirs to the same function.<br>Rules from the LLD: adds the command entry point. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/apps/control_panel/test_main.py` (G7); test cases it helps pass: TC-LGN01-014-S01; the API or journey cases are in the test-pack card ST-LGN01-014-BE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6, file table row ST-LGN01-014-BE-02 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-014-BE-03 UnlockAccountCommand.run

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/control_panel/commands/unlock_account_command.py` : New (Suggested, TBD-LGN01-08)<br>**Register DR-15:** The command is named UnlockAccountCommand. LLD says UnlockSuperAdminCommand. |
| Classes and methods | UnlockAccountCommand: run (host-run recovery when the only Platform Super Administrator is locked; who may run it is open) |
| What to do | Write the command class named with its run method. It runs on the host only and prints no secret.<br>Rules from the LLD: recovery when the only Super Administrator is locked; who may run it is open. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/apps/control_panel/commands/test_unlock_account_command.py` (G7); test cases it helps pass: TC-LGN01-014-S01; the API or journey cases are in the test-pack card ST-LGN01-014-BE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6, file table row ST-LGN01-014-BE-03 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-014-BE-04 test_create_super_admin_command.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_create_super_admin_command.py` : New |
| Classes and methods | test_creates_without_password, test_invitation_sent, test_second_run_refused, test_audit_entry, test_no_default_credential_in_production_profile |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: `test_creates_without_password`; `test_invitation_sent`; `test_second_run_refused`; `test_audit_entry`; `test_no_default_credential_in_production_profile`.<br>Security tests: S01 (`test_ac_sec_lgn_01_18`). Each is written first as a placeholder from the criterion's Given / When / Then, runs in the security suite and saves under `.../test-results/security/`. |
| Depends on | No other card of this epic |
| Test first | All cases of the story, in file `backend/tests/security/test_create_super_admin_command.py`: TC-LGN01-014-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6, file table row ST-LGN01-014-BE-04 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-LGN01-014-BE-01` | AC-SEC-LGN-01-18 | TC-LGN01-014-S01 | `backend/apps/control_panel/commands/create_super_admin_command.py` | LLD S6 |
| `ST-LGN01-014-BE-02` | AC-SEC-LGN-01-18 | TC-LGN01-014-S01 | `backend/apps/control_panel/main.py` | LLD S6 |
| `ST-LGN01-014-BE-03` | AC-SEC-LGN-01-18 | TC-LGN01-014-S01 | `backend/apps/control_panel/commands/unlock_account_command.py` | LLD S6 |
| `ST-LGN01-014-BE-04` | all | all | `backend/tests/security/test_create_super_admin_command.py` | LLD S6 |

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
| 1 | TBD-LGN01-08: Recovery when the only Super Administrator is locked | {blue}`UnlockSuperAdminCommand` Suggested; who may run it open{/blue} | Open |
| 2 | DR-15: the recovery command is UnlockAccountCommand, host-run. | {blue}Who may run it on the host stays open (TBD-LGN01-08){/blue} | Open |
| 3 | `ST-LGN01-014-BE-03`: register DR-15 applied; says UnlockSuperAdminCommand. | {blue}Card follows the register{/blue} | Decided by register |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-task cards (pass 1; pseudo-code not yet written) | Deepmindz |
