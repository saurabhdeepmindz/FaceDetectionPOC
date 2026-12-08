# Sub-tasks US-PLT03-013 Overview and usage report agree for the same month

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT03-013 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT03-013 Overview and usage report agree for the same month (INT) |
| Epic | EPIC-PLT-03 Platform overview and usage |
| Goal | As a Platform Super Administrator, I want the totals on the overview and on the usage report to be equal and the link between them to work, so that the two pages never disagree. |
| Built from | `LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT03-013; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: none; uses: none |
| Sub-tasks | 2 cards (013-IN-01, 013-IN-02) |
| Security criteria | 0 of 3 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT03-013-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | API test P (pytest) | End-to-end E | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT03-013-01 | AC-PLT-02-05 | Given the totals on the overview and the usage report for the same month, when they are compared, then they are equal. | `TC-PLT03-013-P01` | `TC-PLT03-013-E01` | - | `ST-PLT03-013-IN-01`, `ST-PLT03-013-IN-02` |
| AC-US-PLT03-013-02 | AC-PLT-02-04 | Given the busiest-tenants block, when the administrator chooses Usage report, then the usage report opens. | `TC-PLT03-013-P02` | `TC-PLT03-013-E02` | - | `ST-PLT03-013-IN-01`, `ST-PLT03-013-IN-02` |
| AC-US-PLT03-013-03 | AC-PLT-07-03 | {blue}Given the usage report, when the figures of a tenant are read, then the four outcome figures add up to its checks.{/blue} | `TC-PLT03-013-P03` | `TC-PLT03-013-E03` | - | `ST-PLT03-013-IN-01`, `ST-PLT03-013-IN-02` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| P | `backend/tests/api/test_overview_usage_agree.py` | |
| E | `frontend/tests/e2e/platform-overview-usage.spec.ts` | |

## 3. What must exist first

Sub-tasks of other stories of this epic that these cards use (build them first, or use the stand-in named on the card):

| Sub-task | What | Needed by |
|---|---|---|
| `ST-PLT03-003-BE-12` | `backend/apps/admin_api/routers/usage/usage_router.py` (usage_router) | `ST-PLT03-013-IN-01` |
| `ST-PLT03-005-BE-05` | `backend/apps/admin_api/routers/usage/overview_router.py` (overview_router) | `ST-PLT03-013-IN-01` |
| `ST-PLT03-006-FE-06` | `frontend/src/features/tenants/components/PlatformOverviewPage/PlatformOverviewPage.tsx` (PlatformOverviewPage) | `ST-PLT03-013-IN-02` |
| `ST-PLT03-009-FE-03` | `frontend/src/features/usage/components/PlatformUsagePage/PlatformUsagePage.tsx` (PlatformUsagePage) | `ST-PLT03-013-IN-02` |

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT03-013-IN-01` | every test case of this story as a placeholder: P01, E01, P02, E02, P03, E03 | tests only (`backend/tests/api/test_overview_usage_agree.py` and the files of section 2) |
| 1 | `ST-PLT03-013-IN-02` | P01, E01, P02, E02, P03, E03 | platform-overview-usage.spec.ts: overview to usage report journey |
| 2 | `ST-PLT03-013-IN-01` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT03-013-IN-01`. The card order below is the LLD order.

### ST-PLT03-013-IN-01 TestOverviewUsageAgree

| Row | Detail |
|---|---|
| Relative size | Medium (a short list of cases) |
| Files | `backend/tests/api/test_overview_usage_agree.py` - New (not in the skeleton) |
| Classes and methods | TestOverviewUsageAgree.test_totals_equal, .test_outcomes_add_up |
| What to do | 1. Write `test_overview_usage_agree.py` with the test methods `test_totals_equal, test_outcomes_add_up`. <br>2. Each method starts as a placeholder from the Given/When/Then of its criterion and turns real as the other cards of story US-PLT03-013 are built.<br>3. Use the shared test kit (fixed clock, test database, role matrix); write nothing to a shared fixture. |
| Depends on | `ST-PLT03-003-BE-12`; `ST-PLT03-005-BE-05` |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: P: `TC-PLT03-013-P01`, `TC-PLT03-013-P02`, `TC-PLT03-013-P03` in `backend/tests/api/test_overview_usage_agree.py`; E: `TC-PLT03-013-E01`, `TC-PLT03-013-E02`, `TC-PLT03-013-E03` in `frontend/tests/e2e/platform-overview-usage.spec.ts` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT03-013-IN-01); no separate steps table |
| Done when | the tests P01, E01, P02, E02, P03, E03 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-013-IN-02 overview

| Row | Detail |
|---|---|
| Relative size | Medium (a short list of cases) |
| Files | `frontend/tests/e2e/platform-overview-usage.spec.ts` - New (not in the skeleton) |
| Classes and methods | overview to usage report journey |
| What to do | 1. Write `platform-overview-usage.spec.ts`: Playwright; compares shown totals.<br>2. Playwright against the running console with the API stand-in; one step per criterion. |
| Depends on | `ST-PLT03-006-FE-06`; `ST-PLT03-009-FE-03`; `ST-PLT03-013-IN-01` |
| Test first | `TC-PLT03-013-P01`, `TC-PLT03-013-E01`, `TC-PLT03-013-P02`, `TC-PLT03-013-E02`, `TC-PLT03-013-P03`, `TC-PLT03-013-E03` (write first from the pack; they fail before the code). Test file: `frontend/tests/e2e/platform-overview-usage.spec.test.tsx` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table (row ST-PLT03-013-IN-02); no separate steps table |
| Done when | the tests P01, E01, P02, E02, P03, E03 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT03-013-IN-01` | AC-US-PLT03-013-01, AC-US-PLT03-013-02, AC-US-PLT03-013-03 | P01, E01, P02, E02, P03, E03 | `backend/tests/api/test_overview_usage_agree.py` | 6.8 Slice H - Test packs (US-PLT03-012, 013, 014, integration) |
| `ST-PLT03-013-IN-02` | AC-US-PLT03-013-01, AC-US-PLT03-013-02, AC-US-PLT03-013-03 | P01, E01, P02, E02, P03, E03 | `frontend/tests/e2e/platform-overview-usage.spec.ts` | 6.8 Slice H - Test packs (US-PLT03-012, 013, 014, integration) |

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
| 1 | No open point for this story. | - | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
