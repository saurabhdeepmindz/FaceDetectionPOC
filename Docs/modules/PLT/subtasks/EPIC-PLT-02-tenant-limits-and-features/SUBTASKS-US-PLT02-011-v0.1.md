# Sub-tasks US-PLT02-011 Limits, switches and the 80% warning work end to end with the device API and the dashboards (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT02-011. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT02-011 - Limits, switches and the 80% warning work end to end with the device API and the dashboards (INT) |
| Epic | EPIC-PLT-02 Tenant limits and features |
| Built from | LLD `LLD-EPIC-PLT-02-limits-and-features-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 3: 011-IN-01 to 011-IN-03 |
| Acceptance criteria | 3 (0 security) |
| Contracts used | none |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT02-011-<letter><nn>`. J: unit test beside the code (Vitest); P: pytest API or chain test in `backend/tests/api`; E: journey (Playwright or the chain test of the same card); S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Chain test (P) | Journey test (E) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT02-011-01 | AC-PLT-06-06 | Given a tenant with a limit of N requests per minute per API key, when a key makes the (N plus 1)th call in that minute, then the call is refused with HTTP 429 and the reply RATE_LIMIT_EXCEEDED. | TC-PLT02-011-P01 | TC-PLT02-011-E01 | ST-PLT02-011-IN-02; tests in ST-PLT02-011-IN-02 |
| AC-US-PLT02-011-02 | AC-PLT-06-07 | Given any reply of the device API for a key with a limit, when it is read, then it carries headers showing the limit and the remaining quota; on the refusal it also says when to retry. | TC-PLT02-011-P02 | TC-PLT02-011-E02 | ST-PLT02-011-IN-02; tests in ST-PLT02-011-IN-02 |
| AC-US-PLT02-011-03 | AC-PLT-06-12 | Given a tenant that has used 80% of its monthly allowance, when the check runs, then the tenant administrator is warned, and the tenant appears in the Close to their allowance list of the Platform Overview. | TC-PLT02-011-P03 | TC-PLT02-011-E03 | ST-PLT02-011-IN-01, ST-PLT02-011-IN-02; tests in ST-PLT02-011-IN-02 |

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
| 1 | ST-PLT02-011-IN-02 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT02-011-IN-01 | TC-PLT02-011-P03, TC-PLT02-011-E03 | FakeDeviceApi, FakeLivenessCaller, FakeDashboardReader |
| 3 | ST-PLT02-011-IN-03 | unit test beside the code | save a low limit in the screen, then call the API |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT02-011-IN-01 limits_chain_fakes.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/limits_chain_fakes.py` - New [not on disk yet] |
| Classes and methods | FakeDeviceApi, FakeLivenessCaller, FakeDashboardReader (stand-ins; the code is read from LimitReplyCode) |
| What to do | 1. Create `backend/tests/api/limits_chain_fakes.py` with the tests: FakeDeviceApi, FakeLivenessCaller, FakeDashboardReader. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built.<br>2. LLD note: stand-ins; the code is read from LimitReplyCode. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Supporting test card of the story (the closing card is ST-PLT02-011-IN-02). Cases it holds: FakeDeviceApi, FakeLivenessCaller, FakeDashboardReader (stand-ins; the code is read from LimitReplyCode). Criteria it proves: TC-PLT02-011-P03, TC-PLT02-011-E03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

### ST-PLT02-011-IN-02 test_limits_chain_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_limits_chain_api.py` - New [not on disk yet] |
| Classes and methods | test_limit_429_and_headers, test_switch_off_refused, test_80_percent_flag_and_overview |
| What to do | 1. Create `backend/tests/api/test_limits_chain_api.py` with the tests: test_limit_429_and_headers, test_switch_off_refused, test_80_percent_flag_and_overview. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds test_limit_429_and_headers, test_switch_off_refused, test_80_percent_flag_and_overview. Test cases of the story: TC-PLT02-011-P01, TC-PLT02-011-E01, TC-PLT02-011-P02, TC-PLT02-011-E02, TC-PLT02-011-P03, TC-PLT02-011-E03. Each is written first as a placeholder from the Given / When / Then of section 2; this story has no security case of its own. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

### ST-PLT02-011-IN-03 tenant-limits-chain.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/tenant-limits-chain.spec.ts` - New [not on disk yet] |
| Classes and methods | save a low limit in the screen, then call the API |
| What to do | 1. Create `frontend/tests/e2e/tenant-limits-chain.spec.ts` with the tests: save a low limit in the screen, then call the API. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Supporting test card of the story (the closing card is ST-PLT02-011-IN-02). Cases it holds: save a low limit in the screen, then call the API. Criteria it proves: see section 2. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT02-011-IN-01 | AC-US-PLT02-011-03 | TC-PLT02-011-P03, TC-PLT02-011-E03 | `backend/tests/api/limits_chain_fakes.py` | LLD S6 |
| ST-PLT02-011-IN-02 | AC-US-PLT02-011-01, AC-US-PLT02-011-02, AC-US-PLT02-011-03 | TC-PLT02-011-P01, TC-PLT02-011-E01, TC-PLT02-011-P02, TC-PLT02-011-E02, TC-PLT02-011-P03, TC-PLT02-011-E03 | `backend/tests/api/test_limits_chain_api.py` | LLD S6 |
| ST-PLT02-011-IN-03 | - | - | `frontend/tests/e2e/tenant-limits-chain.spec.ts` | LLD S6 |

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
| 1 | TBD-PLT02-01: Reply code RATE_LIMIT_EXCEEDED or RATE_LIMITED | {blue}One enum `LimitReplyCode`; default RATE_LIMIT_EXCEEDED{/blue} |  |
| 2 | TBD-PLT02-05: How the tenant administrator is warned | {blue}Console flag by default; e-mail adapter behind `WarningNotifierPort`{/blue} |  |
| 3 | TBD-PLT02-06: List of optional capabilities and defaults | {blue}`Feature` enum has two members; absent row means off{/blue} |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
