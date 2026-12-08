# Sub-tasks US-TEN06-003 Check every value against the range the platform allows

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As the platform, make sure a tenant can never save a value outside the limits the platform administrator set. This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN06-003 Check every value against the range the platform allows |
| Epic | EPIC-TEN-06 Match strictness and policy |
| Story type and size | BE (back end), size Medium |
| Actor and trigger | Tenant Administrator (through the console). A save reaches the server. |
| Built from | `stories.json` (US-TEN06-003); LLD `LLD-EPIC-TEN-06-match-strictness-and-policy-v0.1.md` (6.1 Slice A); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns C-TEN06-04 |
| FRD | FR-009.1, FR-009.3 |
| Sub-tasks | 6 (BE-01 to BE-06) |
| Acceptance criteria | 3 (2 functional, 1 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN06-003-<letter><nn>`. J = unit test (pytest), P = API test (pytest); S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN06-003-AC01 | AC-TEN-13-03 | Given a match strictness outside the allowed range, when the administrator saves, then nothing is saved, the reply states the range, and the saved value stays as it was (W11 step 5). | TC-TEN06-003-J01, TC-TEN06-003-P01 | BE-02, BE-05, BE-06 |
| TEN06-003-AC02 | AC-TEN-13-07 | {blue}Given a presence limit or pass mark outside its allowed values, when the administrator saves, then nothing is saved and the reply names which value is not allowed and its range. | TC-TEN06-003-J02, TC-TEN06-003-P02 | BE-05, BE-06 |
| TEN06-003-AC03 | AC-SEC-TEN-13-08 | Given the range check, when a save is made, then the range that is current at the moment of saving is applied by the server, never a range sent by the browser. | TC-TEN06-003-S01 (security) | BE-05 |

Contract checks (C): the LLD test plan counts 1 for this story, named `TC-TEN06-003-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN06-003-BE-05. LLD counts for this story: J 2, P 2, E 0, C 1, S 1.

## 3. What must exist first

This epic reserves no foundation sub-task (story number 000). What every slice stands on is the thin foundation of LLD section 6.0. Each item is built by another epic, so it is not a card here; until it exists the stand-in below is used in the tests.

| Item | Owner | Stand-in until it exists |
|---|---|---|
| Request schema rules, `BaseApiException`, exception handler | EPIC-SEC-01 (US-SEC01-005, 026) | Plain Pydantic and one handler in tests |

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN06-003-BE-05: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN06-003-BE-05 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN06-003-BE-01 | supporting test beside the file | `backend/libs/policy/ports/limits_range_port.py`: LimitsRangePort, PolicyRanges |
| 3 | ST-TEN06-003-BE-02 | TC-TEN06-003-J01, TC-TEN06-003-P01 | `backend/libs/policy/services/default_range_service.py`: DefaultRangeService |
| 4 | ST-TEN06-003-BE-03 | supporting test beside the file | `backend/config/policy.py`: PolicySettings |
| 5 | ST-TEN06-003-BE-04 | supporting test beside the file | `.env.example`: settings names |
| 6 | ST-TEN06-003-BE-05 | TC-TEN06-003-J01, TC-TEN06-003-J02, TC-TEN06-003-P01, TC-TEN06-003-P02, TC-TEN06-003-S01 | `backend/libs/policy/policies/platform_limits_policy.py`: PlatformLimitsPolicy |
| 7 | ST-TEN06-003-BE-06 | TC-TEN06-003-J01, TC-TEN06-003-J02, TC-TEN06-003-P01, TC-TEN06-003-P02 | `backend/libs/policy/errors/value_out_of_range_exception.py`: ValueOutOfRangeException |

## 5. The sub-tasks

### ST-TEN06-003-BE-01 LimitsRangePort, PolicyRanges

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/policy/ports/limits_range_port.py` (New) |
| Classes and methods | LimitsRangePort (Protocol), PolicyRanges: `get_ranges` |
| What to do | Create the file named above. The interface to EPIC-PLT-02. `libs/policy` and `libs/tenants` are domain peers, so the link is a port filled by the app wiring (rule B3).<br>Write only the promise (methods and types), no logic (rule B5). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-003-BE-05 |
| Test first | no case of its own (file `backend/libs/policy/ports/test_limits_range_port.py`); supporting tests without their own id carry story US-TEN06-003 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN06-003-BE-02 DefaultRangeService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/policy/services/default_range_service.py` (New) |
| Classes and methods | DefaultRangeService: `get_ranges` |
| What to do | Create the file named above. Stand-in until PLT-06 has range fields: returns the ranges of `PolicySettings`.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-003-BE-05 |
| Test first | TC-TEN06-003-J01, TC-TEN06-003-P01 (file `backend/libs/policy/services/test_default_range_service.py`); supporting tests without their own id carry story US-TEN06-003 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN06-003-J01, TC-TEN06-003-P01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN06-003-BE-03 PolicySettings

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/config/policy.py` (New) (folder has only `.gitkeep`) |
| Classes and methods | PolicySettings: `load` |
| What to do | Create the file named above. Defaults (0.42 and others), fallback ranges, cache seconds; read from the environment (rule B12).<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-003-BE-05 |
| Test first | no case of its own (file `backend/config/test_policy.py`); supporting tests without their own id carry story US-TEN06-003 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN06-003-BE-04 settings names

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `.env.example` (Extend) (file exists) |
| Classes and methods | (settings list): `add POLICY_* names` |
| What to do | Extend the file named above. Root of `source-code`; values empty.<br>Add names only, never values (rule G11). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-003-BE-05 |
| Test first | no case of its own; supporting tests without their own id carry story US-TEN06-003 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN06-003-BE-05 PlatformLimitsPolicy

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/policy/policies/platform_limits_policy.py` (New) |
| Classes and methods | PlatformLimitsPolicy: `check` |
| What to do | Create the file named above. Decision rule: each value inside min and max; returns the list of violations.<br>Method steps (from the LLD, plain words):<br>1. For each of the four values test min <= value <= max.<br>2. Collect violations (field, value, min, max).<br>3. Return inside, or the list.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7).<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | ST-TEN06-003-BE-01 (PolicyRanges) |
| Test first | All cases: TC-TEN06-003-J01, TC-TEN06-003-P01, TC-TEN06-003-J02, TC-TEN06-003-P02, TC-TEN06-003-S01; contract checks TC-TEN06-003-C01. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `backend/tests/e2e/`, security cases (S) in `backend/tests/security/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, steps table `PlatformLimitsPolicy.check` |
| OWASP | A04 · AC-SEC-TEN-13-08 · Range applied is the one current at the moment of saving, read by the server; none accepted from the browser |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S01` of `AC-SEC-TEN-13-08` passes, and `@owasp A04 AC-SEC-TEN-13-08` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that; the results are saved under `test-results/`. |

### ST-TEN06-003-BE-06 ValueOutOfRangeException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/policy/errors/value_out_of_range_exception.py` (New) |
| Classes and methods | ValueOutOfRangeException: `__init__`, `to_body` |
| What to do | Create the file named above. Extends `BaseApiException` of `libs/common` (EPIC-SEC-01); body carries field, min, max and the value sent, never internal detail.<br>Extend `BaseApiException` (Reuse BaseApiException, EPIC-SEC-01); the body names the field or code and never internal detail. |
| Depends on | Reuse BaseApiException and exception handler (EPIC-SEC-01); stand-in until it exists: Plain Pydantic and one handler in tests |
| Test first | TC-TEN06-003-J01, TC-TEN06-003-J02, TC-TEN06-003-P01, TC-TEN06-003-P02 (file `backend/libs/policy/errors/test_value_out_of_range_exception.py`); supporting tests without their own id carry story US-TEN06-003 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| OWASP | A05 · AC-SEC-TEN-13-10 · Any failure answers with the standard failure body: no stack, query or library names |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN06-003-J01, TC-TEN06-003-J02, TC-TEN06-003-P01, TC-TEN06-003-P02 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test of `AC-SEC-TEN-13-10` passes, and `@owasp A05 AC-SEC-TEN-13-10` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN06-003-BE-01 | - | - | `backend/libs/policy/ports/limits_range_port.py` | 6.1 Slice A |
| ST-TEN06-003-BE-02 | TEN06-003-AC01 | TC-TEN06-003-J01, TC-TEN06-003-P01 | `backend/libs/policy/services/default_range_service.py` | 6.1 Slice A |
| ST-TEN06-003-BE-03 | - | - | `backend/config/policy.py` | 6.1 Slice A |
| ST-TEN06-003-BE-04 | - | - | `.env.example` | 6.1 Slice A |
| ST-TEN06-003-BE-05 | TEN06-003-AC01, TEN06-003-AC02, TEN06-003-AC03 | TC-TEN06-003-J01, TC-TEN06-003-J02, TC-TEN06-003-P01, TC-TEN06-003-P02, TC-TEN06-003-S01 | `backend/libs/policy/policies/platform_limits_policy.py` | 6.1 Slice A |
| ST-TEN06-003-BE-06 | TEN06-003-AC01, TEN06-003-AC02 | TC-TEN06-003-J01, TC-TEN06-003-J02, TC-TEN06-003-P01, TC-TEN06-003-P02 | `backend/libs/policy/errors/value_out_of_range_exception.py` | 6.1 Slice A |

## 7. Rules for the developer

- Start each card from the copied pseudo-code of the LLD steps table named in the card (pass 2 files, when they exist); until then build from the numbered steps in the card.
- Test first: write the cases of section 2 from the test-pack card, see them fail, then write the code.
- Update the LLD with the code in the same change (class, method and file names must match).
- Status values of a class: pseudo -> elaborated -> built. A control class is not built until its security test passes.
- No secret, key, password or token in a log, an audit entry, an error body or a test report.
- Reuse the platform classes named in the cards (EPIC-SEC-01); never write a second copy. Stand-ins are used only in tests and local wiring.
- One owner per class and route: where this document and the LLD differ, the decision register applies.

## 8. Open points

| No. | Open point | Suggested answer | Decision made |
|---|---|---|---|
| B1 | Range fields are not on PLT-06 | Add lowest and highest of the four values to PLT-06 and EPIC-PLT-02; until then `DefaultRangeService` serves fixed ranges | Open |
| P-1 | Pseudo-code (pass 2 of the LLD) does not exist yet | Cards point to the LLD steps tables; add the pseudo-code file path to each card when pass 2 is accepted. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of the story, written from the LLD v0.1 and the decision register. | Deepmindz |
