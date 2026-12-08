# Sub-tasks US-PLT03-012 Checks of the device API are counted with the right outcome and photos

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT03-012 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT03-012 Checks of the device API are counted with the right outcome and photos (INT) |
| Epic | EPIC-PLT-03 Platform overview and usage |
| Goal | As a Platform Super Administrator, I want a matched, not matched, refused and spoof check, one-photo or three-photo, to be counted once with the right outcome, so that the report can be trusted. |
| Built from | `LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT03-012; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: none; uses: none |
| Sub-tasks | 1 cards (012-IN-01) |
| Security criteria | 0 of 3 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT03-012-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | API test P (pytest) | End-to-end E | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT03-012-01 | AC-PLT-07-06 | Given a processed check, when it is stored, then it is counted for its tenant, its day and its month, so that any period can be summed. | `TC-PLT03-012-P01` | `TC-PLT03-012-E01` | - | `ST-PLT03-012-IN-01` |
| AC-US-PLT03-012-02 | AC-PLT-07-04 | {blue}Given a check of several photos, when it is counted, then it counts as one check and the number of photos received is also recorded and shown in the last column.{/blue} | `TC-PLT03-012-P02` | `TC-PLT03-012-E02` | - | `ST-PLT03-012-IN-01` |
| AC-US-PLT03-012-03 | AC-PLT-07-03 | {blue}Given one check of each outcome, when the report is read, then each is under its own column and the four figures add up to the checks.{/blue} | `TC-PLT03-012-P03` | `TC-PLT03-012-E03` | - | `ST-PLT03-012-IN-01` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| P | `backend/tests/api/test_usage_counting.py` | |
| E | `backend/tests/e2e/test_usage_counting_journey.py` | Suggested name (not in the LLD). |

## 3. What must exist first

Sub-tasks of other stories of this epic that these cards use (build them first, or use the stand-in named on the card):

| Sub-task | What | Needed by |
|---|---|---|
| `ST-PLT03-001-BE-13` | `backend/libs/usage/services/usage_counter_service.py` (UsageCounterService) | `ST-PLT03-012-IN-01` |
| `ST-PLT03-002-BE-03` | `backend/libs/usage/services/usage_rollup_service.py` (UsageRollupService) | `ST-PLT03-012-IN-01` |
| `ST-PLT03-003-BE-12` | `backend/apps/admin_api/routers/usage/usage_router.py` (usage_router) | `ST-PLT03-012-IN-01` |

Platform and other-epic classes reused (not rebuilt here; each card names what it calls):

- Stand-in recorder (UsageRecorderPort) until EPIC-API-02, 03, 04 exist

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT03-012-IN-01` | every test case of this story as a placeholder: P01, E01, P02, E02, P03, E03 | tests only (`backend/tests/api/test_usage_counting.py` and the files of section 2) |
| 1 | `ST-PLT03-012-IN-01` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT03-012-IN-01`. The card order below is the LLD order.

### ST-PLT03-012-IN-01 TestUsageCounting

| Row | Detail |
|---|---|
| Relative size | Large (many cases for one story) |
| Files | `backend/tests/api/test_usage_counting.py` - New (not in the skeleton) |
| Classes and methods | TestUsageCounting.test_each_outcome_counted_once, .test_three_photos_one_check, .test_rollback_undoes_count, .test_midnight_ist_boundary |
| What to do | 1. Write `test_usage_counting.py` with the test methods `test_each_outcome_counted_once, test_three_photos_one_check, test_rollback_undoes_count, test_midnight_ist_boundary`. Fixed clock. Stand-in recorder until EPIC-API-02, 03, 04 exist.<br>2. Each method starts as a placeholder from the Given/When/Then of its criterion and turns real as the other cards of story US-PLT03-012 are built.<br>3. Use the shared test kit (fixed clock, test database, role matrix); write nothing to a shared fixture. |
| Depends on | `ST-PLT03-001-BE-13`; `ST-PLT03-002-BE-03`; `ST-PLT03-003-BE-12`; Stand-in recorder (UsageRecorderPort) until EPIC-API-02, 03, 04 exist |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: P: `TC-PLT03-012-P01`, `TC-PLT03-012-P02`, `TC-PLT03-012-P03` in `backend/tests/api/test_usage_counting.py`; E: `TC-PLT03-012-E01`, `TC-PLT03-012-E02`, `TC-PLT03-012-E03` in `backend/tests/e2e/test_usage_counting_journey.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT03-012-IN-01); no separate steps table |
| Done when | the tests P01, E01, P02, E02, P03, E03 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT03-012-IN-01` | AC-US-PLT03-012-01, AC-US-PLT03-012-02, AC-US-PLT03-012-03 | P01, E01, P02, E02, P03, E03 | `backend/tests/api/test_usage_counting.py` | 6.8 Slice H - Test packs (US-PLT03-012, 013, 014, integration) |

## 7. Rules for the developer

- Start each card from the copied pseudo-code once pass 2 exists; until then build from the LLD steps table named on the card.
- Test first: write the card's tests from the test pack, see them fail, then write the code.
- Update the LLD with the code: a changed file, class or method is written back to `LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md` (next version) in the same change.
- Status values of the pseudo-code header: pseudo, elaborated, built. A security card is not built until its `S` test passes and `@owasp` is in the class block.
- No secret, password, link, personal value or full e-mail address in a log, a test name or a failure body (mask e-mail addresses).
- Classes stay under 250 lines and methods under 30; only repositories touch the database; read settings only through `config/`.
- One owner per class and per route (DR-01): where a card says Reuse, call the owner's class; never copy it.

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | TBD-PLT03-01: Outcome names and one call per processed check, inside the check transaction (from EPIC-API-02, 03, 04). | {blue}Stand-in until it exists: Stand-in recorder in tests; provisional mapping table; counts start when the pipeline calls the port{/blue} | - |
| 2 | The LLD names no file for the E cases of this story; they are written as a pytest journey with httpx (DR-19). | {blue}`backend/tests/e2e/test_usage_counting_journey.py`{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
