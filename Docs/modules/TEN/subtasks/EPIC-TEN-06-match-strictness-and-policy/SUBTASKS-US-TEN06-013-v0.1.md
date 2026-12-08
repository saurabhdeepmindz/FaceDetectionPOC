# Sub-tasks US-TEN06-013 Checks read the saved values (recognition, presence gate, live-person)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As a Tenant Administrator I can see the effect of a saved value on the very next check, as the dashboard shows it (W11 step 6). This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN06-013 Checks read the saved values (recognition, presence gate, live-person) |
| Epic | EPIC-TEN-06 Match strictness and policy |
| Story type and size | INT (integration or test pack), size Medium |
| Actor and trigger | Tenant Administrator. A value is saved and a check is made. |
| Built from | `stories.json` (US-TEN06-013); LLD `LLD-EPIC-TEN-06-match-strictness-and-policy-v0.1.md` (6.3 Slice C); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns C-TEN06-05; uses C-TEN06-02 |
| FRD | FR-009.1, FR-009.3 |
| Sub-tasks | 6 (IN-01 to IN-06) |
| Acceptance criteria | 3 (3 functional, 0 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN06-013-<letter><nn>`. P = API test (pytest), E = end-to-end journey; S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN06-013-AC01 | AC-TEN-13-02 | Given a saved match strictness, when the next check of the tenant runs, then it uses the new value without any software change. | TC-TEN06-013-P01, TC-TEN06-013-E01 | IN-02, IN-03, IN-05, IN-06 |
| TEN06-013-AC02 | AC-TEN-13-05 | Given saved presence limits, when the next presence check runs, then it uses the new minimum face size and head angle. | TC-TEN06-013-P02, TC-TEN06-013-E02 | IN-03, IN-05, IN-06 |
| TEN06-013-AC03 | AC-TEN-13-06 | {blue}Given a saved live-person pass mark, when the next live-person check runs, then it uses the new pass mark. | TC-TEN06-013-P03, TC-TEN06-013-E03 | IN-03, IN-05, IN-06 |

Contract checks (C): the LLD test plan counts 2 for this story, named `TC-TEN06-013-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN06-013-IN-05. LLD counts for this story: J 0, P 3, E 3, C 2, S 0.

## 3. What must exist first

This epic reserves no foundation sub-task (story number 000). What every slice stands on is the thin foundation of LLD section 6.0. Each item is built by another epic, so it is not a card here; until it exists the stand-in below is used in the tests.

| Item | Owner | Stand-in until it exists |
|---|---|---|

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN06-013-IN-05: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN06-013-IN-05 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN06-013-IN-01 | supporting test beside the file | `backend/libs/policy/ports/policy_read_port.py`: PolicyReadPort, PolicyValues |
| 3 | ST-TEN06-013-IN-02 | TC-TEN06-013-E01, TC-TEN06-013-P01 | `backend/libs/policy/services/policy_cache_service.py`: PolicyCacheService |
| 4 | ST-TEN06-013-IN-03 | TC-TEN06-013-E01, TC-TEN06-013-E02, TC-TEN06-013-E03, TC-TEN06-013-P01, TC-TEN06-013-P02, TC-TEN06-013-P03 | `backend/libs/policy/services/policy_reader_service.py`: PolicyReaderService |
| 5 | ST-TEN06-013-IN-04 | supporting test beside the file | `backend/libs/policy/services/policy_fakes.py`: FakePolicyReadPort |
| 6 | ST-TEN06-013-IN-05 | TC-TEN06-013-E01, TC-TEN06-013-E02, TC-TEN06-013-E03, TC-TEN06-013-P01, TC-TEN06-013-P02, TC-TEN06-013-P03 | `backend/tests/api/test_policy_checks_read.py`: PolicyChecksReadTest |
| 7 | ST-TEN06-013-IN-06 | TC-TEN06-013-E01, TC-TEN06-013-E02, TC-TEN06-013-E03, TC-TEN06-013-P01, TC-TEN06-013-P02, TC-TEN06-013-P03 | `frontend/tests/e2e/policy-save-then-check.spec.ts`: policySaveThenCheck |

## 5. The sub-tasks

### ST-TEN06-013-IN-01 PolicyReadPort, PolicyValues

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/policy/ports/policy_read_port.py` (New) |
| Classes and methods | PolicyReadPort (Protocol), PolicyValues: `read` |
| What to do | Create the file named above. What the check pipeline needs; built first (build order).<br>Write only the promise (methods and types), no logic (rule B5). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-013-IN-05 |
| Test first | no case of its own (file `backend/libs/policy/ports/test_policy_read_port.py`); supporting tests without their own id carry story US-TEN06-013 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 Slice C, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN06-013-IN-02 PolicyCacheService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/policy/services/policy_cache_service.py` (New) |
| Classes and methods | PolicyCacheService: `get`, `set`, `delete` |
| What to do | Create the file named above. Short Redis cache through `libs.cache`; key is the tenant id.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-013-IN-05 |
| Test first | TC-TEN06-013-E01, TC-TEN06-013-P01 (file `backend/libs/policy/services/test_policy_cache_service.py`); supporting tests without their own id carry story US-TEN06-013 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 Slice C, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN06-013-E01, TC-TEN06-013-P01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN06-013-IN-03 PolicyReaderService

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/policy/services/policy_reader_service.py` (New) |
| Classes and methods | PolicyReaderService: `read`, `invalidate` |
| What to do | Create the file named above. Implements `PolicyReadPort`: cache, then repository, else defaults. `invalidate` is called after every save.<br>Method steps (from the LLD, plain words):<br>1. (read) `PolicyCacheService.get(tenant_id)`; hit returns.<br>2. (read) Miss: `PolicyValueRepository.get_by_tenant`.<br>3. (read) No row: defaults of `PolicySettings`.<br>4. (read) `PolicyCacheService.set` with the cache seconds.<br>5. (read) Return `PolicyValues`.<br>6. (invalidate) `PolicyCacheService.delete(tenant_id)`. Called by `PolicyService.save` after the commit.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | ST-TEN06-013-IN-02 (PolicyCacheService); ST-TEN06-001-BE-03 (PolicyValueRepository) |
| Test first | TC-TEN06-013-E01, TC-TEN06-013-E02, TC-TEN06-013-E03, TC-TEN06-013-P01, TC-TEN06-013-P02, TC-TEN06-013-P03 (file `backend/libs/policy/services/test_policy_reader_service.py`); supporting tests without their own id carry story US-TEN06-013 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 Slice C, steps table `PolicyReaderService.read, PolicyReaderService.invalidate` |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN06-013-E01, TC-TEN06-013-E02, TC-TEN06-013-E03, TC-TEN06-013-P01, TC-TEN06-013-P02, TC-TEN06-013-P03 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN06-013-IN-04 FakePolicyReadPort

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/policy/services/policy_fakes.py` (New) |
| Classes and methods | FakePolicyReadPort: `read`, `set` |
| What to do | Create the file named above. Test stand-in for the pipeline, presence gate and live-person tests of EPIC-API-02 to API-04.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-013-IN-05 |
| Test first | no case of its own (file `backend/libs/policy/services/test_policy_fakes.py`); supporting tests without their own id carry story US-TEN06-013 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 Slice C, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN06-013-IN-05 PolicyChecksReadTest

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_policy_checks_read.py` (New) |
| Classes and methods | PolicyChecksReadTest: `test_new_strictness_used`, `test_presence_limits_used`, `test_pass_mark_used`, `test_delay_measured` |
| What to do | Create the file named above. pytest API tests (P).<br>Write the test code only; it adds no production class.<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | none |
| Test first | All cases: TC-TEN06-013-P01, TC-TEN06-013-E01, TC-TEN06-013-P02, TC-TEN06-013-E02, TC-TEN06-013-P03, TC-TEN06-013-E03; contract checks TC-TEN06-013-C01 to C02. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `backend/tests/e2e/`, security cases (S) in `backend/tests/security/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 Slice C, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the results are saved under `test-results/`. |

### ST-TEN06-013-IN-06 policySaveThenCheck

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/tests/e2e/policy-save-then-check.spec.ts` (New) |
| Classes and methods | policySaveThenCheck: `spec` |
| What to do | Create the file named above. Playwright (E): save in the console, run a check, compare.<br>Write the test code only; it adds no production class. |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-013-IN-05 |
| Test first | TC-TEN06-013-E01, TC-TEN06-013-E02, TC-TEN06-013-E03, TC-TEN06-013-P01, TC-TEN06-013-P02, TC-TEN06-013-P03; supporting tests without their own id carry story US-TEN06-013 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 Slice C, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN06-013-E01, TC-TEN06-013-E02, TC-TEN06-013-E03, TC-TEN06-013-P01, TC-TEN06-013-P02, TC-TEN06-013-P03 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN06-013-IN-01 | - | - | `backend/libs/policy/ports/policy_read_port.py` | 6.3 Slice C |
| ST-TEN06-013-IN-02 | TEN06-013-AC01 | TC-TEN06-013-E01, TC-TEN06-013-P01 | `backend/libs/policy/services/policy_cache_service.py` | 6.3 Slice C |
| ST-TEN06-013-IN-03 | TEN06-013-AC01, TEN06-013-AC02, TEN06-013-AC03 | TC-TEN06-013-E01, TC-TEN06-013-E02, TC-TEN06-013-E03, TC-TEN06-013-P01, TC-TEN06-013-P02, TC-TEN06-013-P03 | `backend/libs/policy/services/policy_reader_service.py` | 6.3 Slice C |
| ST-TEN06-013-IN-04 | - | - | `backend/libs/policy/services/policy_fakes.py` | 6.3 Slice C |
| ST-TEN06-013-IN-05 | TEN06-013-AC01, TEN06-013-AC02, TEN06-013-AC03 | TC-TEN06-013-E01, TC-TEN06-013-E02, TC-TEN06-013-E03, TC-TEN06-013-P01, TC-TEN06-013-P02, TC-TEN06-013-P03 | `backend/tests/api/test_policy_checks_read.py` | 6.3 Slice C |
| ST-TEN06-013-IN-06 | TEN06-013-AC01, TEN06-013-AC02, TEN06-013-AC03 | TC-TEN06-013-E01, TC-TEN06-013-E02, TC-TEN06-013-E03, TC-TEN06-013-P01, TC-TEN06-013-P02, TC-TEN06-013-P03 | `frontend/tests/e2e/policy-save-then-check.spec.ts` | 6.3 Slice C |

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
| B9 | Delay from save to use | 30 seconds cache, deleted on save; test it | Open |
| T-4 | The LLD splits the tests into ST-TEN06-013-IN-05 (pytest, P) and ST-TEN06-013-IN-06 (Playwright, E); the skill wants one test-pack card | IN-05 is the test-pack card; IN-06 closes the E cases; both must pass before the story is done. | Open |
| P-1 | Pseudo-code (pass 2 of the LLD) does not exist yet | Cards point to the LLD steps tables; add the pseudo-code file path to each card when pass 2 is accepted. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of the story, written from the LLD v0.1 and the decision register. | Deepmindz |
