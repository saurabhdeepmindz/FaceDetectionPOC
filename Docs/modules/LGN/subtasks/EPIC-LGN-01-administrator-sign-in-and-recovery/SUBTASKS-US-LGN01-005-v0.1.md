# Sub-tasks US-LGN01-005 Platform owner changes the lock limit and the idle limit without a code change (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed.

## 1. Purpose and status

One card per sub-task id that the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids are fixed by the LLD and are not changed here. Hours are shared out at sprint planning, never here.

| Item | Value |
|---|---|
| Story | US-LGN01-005 Platform owner changes the lock limit and the idle limit without a code change (BE) |
| Epic | EPIC-LGN-01 Administrator sign-in and recovery |
| Built from | Story set v0.1 (`stories.json`), LLD EPIC-LGN-01 v0.1 (slice S2), decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where it differs from the LLD) |
| Sub-task count | 3 |
| Criteria | 1 (0 security) |
| Story size (from the story) | Low |
| Pseudo-code | Not yet written (pass 2). Each card names the LLD table its steps come from. |
| Version | v0.1, 5 December 2026 |
| Status | Draft for review |

## 2. Acceptance criteria and tests

Test case ids use the form `TC-LGN01-005-<letter><nn>`. Letters for this story: J = Unit test (pytest, beside the code); P = API test (pytest, httpx); S = security test (one per security criterion, in the security suite). Security criteria are counted separately.

| Criterion | Epic criterion | What it says | Test case(s) | Test name or file | Sub-tasks that make it pass |
|---|---|---|---|---|---|
| AC-US-LGN01-005-01 | AC-LGN-01-11 | Given the idle limit (15 minutes, decision T-D2) and the lock limit (5), when the platform owner changes either setting without a code change, then the new value applies to the next session or the next sign-in. | TC-LGN01-005-J01 (J); TC-LGN01-005-P01 (P) | J: unit tests of `AuthSettings`, `AuthSettingsService`; P: `test_new_lock_limit_next_attempt`, `test_new_idle_next_refresh`, `test_zero_refused_at_start`, `test_change_is_audited` in `backend/tests/api/test_auth_settings_api.py` | `ST-LGN01-005-BE-01`, `ST-LGN01-005-BE-02`, `ST-LGN01-005-BE-03` (test pack) |

The test-pack card of this story is `ST-LGN01-005-BE-03`. It is not done last: every other card starts by writing its own tests from it.

## 3. What must exist first

No foundation sub-tasks `ST-LGN01-000-..` are reserved in the LLD (section 6.0 lists no ids). What the cards of this story need that is not built by this story:

| Needs | Owner | Stand-in until it exists |
|---|---|---|

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 0 | `ST-LGN01-005-BE-03` | All cases of section 2, as failing tests (S cases as placeholders) | Closes last; written first |
| 1 | `ST-LGN01-005-BE-01` | Unit test of the card; TC-LGN01-005-J01 | AuthSettings.lock_limit ... |
| 2 | `ST-LGN01-005-BE-02` | Unit test of the card; TC-LGN01-005-J01 | AuthSettingsService.current ... |

## 5. The sub-tasks

Each card has the rows: Relative size, Files, Classes and methods, What to do, Depends on, Test first, Pseudo-code, OWASP (only where the LLD control table gives the card a control), Done when, Prevention checks. Cards follow the LLD order.

### ST-LGN01-005-BE-01 AuthSettings.lock_limit ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/config/auth.py` : New (structure 2.3 names config/)<br>**Register DR-15:** Second factor is required for all four console roles, as a setting on by default. LLD lists no such setting. |
| Classes and methods | AuthSettings: lock_limit, idle_minutes, access_minutes, refresh_hours, step_one_minutes, flow_minutes, link_days, totp_window; validate_ranges (defaults 5 and 15 (T-D2, CQ-02); an out-of-range value stops the start); AuthSettings also holds second_factor_required (default on; second factor is required for all four console roles) |
| What to do | Write the settings class(es) named. Values are read from the environment; an out-of-range value stops the start.<br>Also (register): AuthSettings also holds second_factor_required (default on; second factor is required for all four console roles).<br>Rules from the LLD: defaults 5 and 15 (T-D2, CQ-02); an out-of-range value stops the start. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/config/test_auth.py` (G7); test cases it helps pass: TC-LGN01-005-J01, TC-LGN01-005-P01; the API or journey cases are in the test-pack card ST-LGN01-005-BE-03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, file table row ST-LGN01-005-BE-01 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-005-BE-02 AuthSettingsService.current ...

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/accounts/services/auth_settings_service.py` : New |
| Classes and methods | AuthSettingsService: current, record_if_changed (read at use, not only at start-up; a changed value is written to the audit log) |
| What to do | Write the service method(s) named, following the steps below. Call the repositories, policies and platform classes listed under 'Depends on'; keep each method under 30 lines and the class under 250.<br>Rules from the LLD: read at use, not only at start-up; a changed value is written to the audit log. |
| Depends on | No other card of this epic |
| Test first | Write first: unit test beside the code: `backend/libs/accounts/services/test_auth_settings_service.py` (G7); test cases it helps pass: TC-LGN01-005-J01, TC-LGN01-005-P01; the API or journey cases are in the test-pack card ST-LGN01-005-BE-03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, file table row ST-LGN01-005-BE-02 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | The unit test of this card passes and the test cases it serves (see Test first) are green; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

### ST-LGN01-005-BE-03 test_auth_settings_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_auth_settings_api.py` : New |
| Classes and methods | test_new_lock_limit_next_attempt, test_new_idle_next_refresh, test_zero_refused_at_start, test_change_is_audited |
| What to do | This is the test-pack card of the story (it closes the story's tests). Write every case below first, each from the Given / When / Then of its criterion (section 2), as a failing test; the case turns green as the other cards of the story are built.<br>Cases named in the LLD: `test_new_lock_limit_next_attempt`; `test_new_idle_next_refresh`; `test_zero_refused_at_start`; `test_change_is_audited`. |
| Depends on | No other card of this epic |
| Test first | All cases of the story, in file `backend/tests/api/test_auth_settings_api.py`: TC-LGN01-005-J01, TC-LGN01-005-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S2, file table row ST-LGN01-005-BE-03 (no steps table for this item; the 'Classes and methods' text is the brief) |
| Done when | Every case of section 2 exists in the file and passes once the other cards of the story are built; the S cases are in the security suite; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date compare, no identifier in the path, no credential form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-LGN01-005-BE-01` | AC-LGN-01-11 | TC-LGN01-005-J01 | `backend/config/auth.py` | LLD S2 |
| `ST-LGN01-005-BE-02` | AC-LGN-01-11 | TC-LGN01-005-J01 | `backend/libs/accounts/services/auth_settings_service.py` | LLD S2 |
| `ST-LGN01-005-BE-03` | all | all | `backend/tests/api/test_auth_settings_api.py` | LLD S2 |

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
| 1 | TBD-LGN01-01: Lock limit 5 and idle 15 minutes (CQ-02) | {blue}Settings with defaults 5 and 15; range check at load{/blue} | Open |
| 2 | DR-15 adds the setting second_factor_required (default on). | {blue}Add to AuthSettings with a range check{/blue} | Open |
| 3 | `ST-LGN01-005-BE-01`: register DR-15 applied; lists no such setting. | {blue}Card follows the register{/blue} | Decided by register |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-task cards (pass 1; pseudo-code not yet written) | Deepmindz |
