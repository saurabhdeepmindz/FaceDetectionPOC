# Sub-tasks US-PLT02-012 Limits test pack: one tenant's overload and a failed counter never open the door (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT02-012. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT02-012 - Limits test pack: one tenant's overload and a failed counter never open the door (INT) |
| Epic | EPIC-PLT-02 Tenant limits and features |
| Built from | LLD `LLD-EPIC-PLT-02-limits-and-features-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 3: 012-IN-01 to 012-IN-03 |
| Acceptance criteria | 3 (2 security) |
| Contracts used | none |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT02-012-<letter><nn>`. J: unit test beside the code (Vitest); P: pytest API or chain test in `backend/tests/api`; E: journey (Playwright or the chain test of the same card); S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Chain test (P) | Journey test (E) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT02-012-01 | AC-PLT-06-08 | Given tenant A is over its limit, when tenant B makes calls, then B's calls are not slowed or refused because of A. | TC-PLT02-012-P01 | TC-PLT02-012-E01 | ST-PLT02-012-IN-03; tests in ST-PLT02-012-IN-01 |
| AC-US-PLT02-012-02 | AC-SEC-PLT-06-04 | Given a limit of N per minute per key, when a caller sends more than N calls in a minute with one key, then the extra calls are refused and the reply carries only the limit, the remaining quota and the retry hint, no other tenant's figures and no internal detail. | TC-PLT02-012-S01 (security suite) | - | ST-PLT02-012-IN-01; tests in ST-PLT02-012-IN-01 |
| AC-US-PLT02-012-03 | AC-SEC-PLT-06-09 | Given an error inside the limit or permission check (for example the counter store is down), when a call arrives, then it is refused with the standard error, never allowed without a limit. | TC-PLT02-012-S02 (security suite) | - | ST-PLT02-012-IN-01, ST-PLT02-012-IN-02; tests in ST-PLT02-012-IN-01 |

## 3. What must exist first

Foundation and stand-ins from LLD section 6.0 that this story's tests depend on. This epic reserves no foundation sub-task (no `ST-PLT02-000-..` ids); each item is built by the owner shown or replaced by the stand-in.

An end-to-end story also needs the build of the other stories of the epic (LLD section 9, steps 1 to 7) or the stand-ins of LLD section 8.1; it adds no product code.

| Foundation item | Owner | Stand-in until it exists |
|---|---|---|
| (none beyond the sub-tasks of this story) | - | - |

## 4. Work order (test first)

The test-pack card goes first; every other card starts by turning its own cases from that card into real tests, then writes the code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-PLT02-012-IN-01 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT02-012-IN-02 | TC-PLT02-012-S02 | test_counter_store_down_refuses, test_permission_lookup_error_refuses |
| 3 | ST-PLT02-012-IN-03 | TC-PLT02-012-P01, TC-PLT02-012-E01 | test_tenant_a_overload_does_not_slow_b, test_default_600_vs_planning_load |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT02-012-IN-01 test_limits_controls.py

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/security/test_limits_controls.py` - New [not on disk yet] |
| Classes and methods | one test per AC-SEC-PLT-06-nn (see section 10) |
| What to do | 1. Create `backend/tests/security/test_limits_controls.py` with the tests: one test per AC-SEC-PLT-06-nn. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built.<br>2. LLD note: see section 10. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds one test per AC-SEC-PLT-06-nn (see section 10). Test cases of the story: TC-PLT02-012-S01, TC-PLT02-012-S02, TC-PLT02-012-P01, TC-PLT02-012-E01. Each is written first as a placeholder from the Given / When / Then of section 2; the S cases run in the security suite and save under `test-results/security/`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| OWASP | A04 · AC-SEC-PLT-06-04 · one security test proves the extra calls are refused and the reply carries only this key's limit, remaining and retry hint<br>A04 · AC-SEC-PLT-06-09 · one security test proves a failed limit lookup or counter store refuses the call |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT02-012-S01` of `AC-SEC-PLT-06-04` passes, and `@owasp A04 AC-SEC-PLT-06-04` is in the class block of the pseudo-code; the security test `TC-PLT02-012-S02` of `AC-SEC-PLT-06-09` passes, and `@owasp A04 AC-SEC-PLT-06-09` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

### ST-PLT02-012-IN-02 test_limit_fail_closed.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_limit_fail_closed.py` - New [not on disk yet] |
| Classes and methods | test_counter_store_down_refuses, test_permission_lookup_error_refuses |
| What to do | 1. Create `backend/tests/security/test_limit_fail_closed.py` with the tests: test_counter_store_down_refuses, test_permission_lookup_error_refuses. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Supporting test card of the story (the closing card is ST-PLT02-012-IN-01). Cases it holds: test_counter_store_down_refuses, test_permission_lookup_error_refuses. Criteria it proves: TC-PLT02-012-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| OWASP | A04 · AC-SEC-PLT-06-09 · test_counter_store_down_refuses and test_permission_lookup_error_refuses prove fail closed |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT02-012-S02` of `AC-SEC-PLT-06-09` passes, and `@owasp A04 AC-SEC-PLT-06-09` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

### ST-PLT02-012-IN-03 test_limits_isolation.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/load/test_limits_isolation.py` - New [not on disk yet] |
| Classes and methods | test_tenant_a_overload_does_not_slow_b, test_default_600_vs_planning_load |
| What to do | 1. Create `backend/tests/load/test_limits_isolation.py` with the tests: test_tenant_a_overload_does_not_slow_b, test_default_600_vs_planning_load. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Supporting test card of the story (the closing card is ST-PLT02-012-IN-01). Cases it holds: test_tenant_a_overload_does_not_slow_b, test_default_600_vs_planning_load. Criteria it proves: TC-PLT02-012-P01, TC-PLT02-012-E01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT02-012-IN-01 | AC-US-PLT02-012-02, AC-US-PLT02-012-03 | TC-PLT02-012-S01, TC-PLT02-012-S02 | `backend/tests/security/test_limits_controls.py` | LLD S6 |
| ST-PLT02-012-IN-02 | AC-US-PLT02-012-03 | TC-PLT02-012-S02 | `backend/tests/security/test_limit_fail_closed.py` | LLD S6 |
| ST-PLT02-012-IN-03 | AC-US-PLT02-012-01 | TC-PLT02-012-P01, TC-PLT02-012-E01 | `backend/tests/load/test_limits_isolation.py` | LLD S6 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists the card names the file. Until then the card's steps are the plan.
- Test first: write the cases of the card's Test first row before the code. The test-pack card closes the story's tests.
- Update the LLD with the code; `@status` moves pseudo -> elaborated -> built, and a class with an OWASP row is not marked built before its security test passes and `@owasp` is in the class block.
- Reuse the platform classes named on the cards (`Reuse <class> (EPIC-...)`); never build a copy (DR-01).
- Files stay under 250 lines a class and 30 lines a method. No secrets, passwords, links or e-mail addresses in logs.
- Wording: secure coding baseline; the OWASP codes are an internal tag, not a compliance claim.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | TBD-PLT02-02: Defaults and allowed range of the limits | {blue}Range checks read from `LimitsSettings`; default 600; range {blue}1 to 100000 per minute (Suggested){/blue}{/blue} |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
