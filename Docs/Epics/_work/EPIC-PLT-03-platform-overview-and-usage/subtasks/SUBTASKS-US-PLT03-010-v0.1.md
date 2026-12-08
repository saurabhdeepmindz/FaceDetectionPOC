# Sub-tasks US-PLT03-010 Platform administrator sees 'No checks in this period'

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT03-010 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT03-010 Platform administrator sees 'No checks in this period' (FE) |
| Epic | EPIC-PLT-03 Platform overview and usage |
| Goal | As a Platform Super Administrator, I want a clear message when the chosen period has no checks, so that I know to choose another period. |
| Built from | `LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT03-010; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: none; uses: C-PLT03-01 |
| Sub-tasks | 1 cards (010-FE-01) |
| Security criteria | 0 of 1 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

HF page: `HF-PLT-07-platform-usage-report.html` states no-data-for-period.

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT03-010-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (Vitest) | End-to-end E (Playwright) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT03-010-01 | AC-PLT-07-08 | Given a period in which no tenant made a check, when it is chosen, then the page says 'No checks in this period' and asks for another period. | `TC-PLT03-010-J01` | `TC-PLT03-010-E01` | - | `ST-PLT03-010-FE-01` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `frontend/src/features/usage/components/UsageEmptyPeriod/UsageEmptyPeriod.test.tsx` | Suggested name (not in the LLD). |
| E | `frontend/tests/e2e/usage-empty-period-010.spec.ts` | Suggested name (not in the LLD). |
| UX | `frontend/tests/ux/plt-07.spec.ts` | Suggested name (not in the LLD). |

UX cases (one per screen state, Playwright, owned by the test card `ST-PLT03-010-FE-01`): `UX-PLT-07-no-data-for-period`.

## 3. What must exist first

Sub-tasks of other stories of this epic that these cards use (build them first, or use the stand-in named on the card):

| Sub-task | What | Needed by |
|---|---|---|
| `ST-PLT03-007-FE-01` | `frontend/src/components/console/EmptyState/EmptyState.tsx` (EmptyState) | `ST-PLT03-010-FE-01` |

Platform and other-epic classes reused (not rebuilt here; each card names what it calls):

- Reuse EmptyState (EPIC-TEN-01, DR-06)

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT03-010-FE-01` | every test case of this story as a placeholder: J01, E01 | tests only (`frontend/src/features/usage/components/UsageEmptyPeriod/UsageEmptyPeriod.tsx` and the files of section 2) |
| 1 | `ST-PLT03-010-FE-01` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT03-010-FE-01`. The card order below is the LLD order.

### ST-PLT03-010-FE-01 UsageEmptyPeriod

| Row | Detail |
|---|---|
| Relative size | Small (one small component) |
| Files | `frontend/src/features/usage/components/UsageEmptyPeriod/UsageEmptyPeriod.tsx` - New (not in the skeleton) |
| Classes and methods | UsageEmptyPeriod |
| What to do | 1. Build `UsageEmptyPeriod` in `UsageEmptyPeriod.tsx`. Uses EmptyState: No checks in this period.<br>2. Props in, markup out. Text from the server is shown as plain text (`SafeText` of EPIC-SEC-01); never `dangerouslySetInnerHTML`.<br>3. Add `UsageEmptyPeriod.test.tsx` beside it and the export in `index.ts`. |
| Depends on | `ST-PLT03-007-FE-01`; Reuse EmptyState (EPIC-TEN-01, DR-06) |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT03-010-J01` in `frontend/src/features/usage/components/UsageEmptyPeriod/UsageEmptyPeriod.test.tsx`; E: `TC-PLT03-010-E01` in `frontend/tests/e2e/usage-empty-period-010.spec.ts`; UX: `UX-PLT-07-no-data-for-period` in `frontend/tests/ux/plt-07.spec.ts` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (row ST-PLT03-010-FE-01); no separate steps table |
| HF reference | File `HF-PLT-07-platform-usage-report.html`. Draws: No checks in this period (state no-data-for-period). UX test ids: `UX-PLT-07-no-data-for-period` (spec owned by `ST-PLT03-010-FE-01`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | the tests J01, E01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Date rule: uses the shared day helper `istDay.ts` (front end), no hand-made date; a test with the clock at 23:00 local time (18:30 UTC) and one across midnight IST; Not applicable here: branch table, rollback, identifiers in the path, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT03-010-FE-01` | AC-US-PLT03-010-01 | J01, E01 | `frontend/src/features/usage/components/UsageEmptyPeriod/UsageEmptyPeriod.tsx` | 6.7 Slice G - Usage report page (US-PLT03-009, 010, 011, front end) |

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
| 1 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
