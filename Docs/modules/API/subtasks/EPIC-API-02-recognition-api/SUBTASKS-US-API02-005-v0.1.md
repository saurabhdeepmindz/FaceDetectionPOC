# Sub-tasks US-API02-005: Integrator developer is sure a deactivated employee is never recognised

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As an integrator developer, I want a deactivated employee to be left out of every verification and identification, so that someone who has left cannot be marked present.*

| Item | Value |
|---|---|
| Story | US-API02-005 Integrator developer is sure a deactivated employee is never recognised (BE) |
| Epic | EPIC-API-02 Recognition API |
| Built from | LLD-EPIC-API-02-recognition-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API02-01, C-API02-02 |
| Sub-tasks (cards) | 2 (BE-01, BE-02) |
| Test-pack card | ST-API02-005-BE-02 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API02-005-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| {blue}AC-US-API02-005-01{/blue} | {blue}AC-API-02-13{/blue} | {blue}Given a deactivated employee (FR-013.3), when an identification or verification is made, then that employee is not recognised.{/blue} | TC-API02-005-J01 (unit, `backend/libs/recognition/services/test_active_only.py`); TC-API02-005-P01 (API, `backend/tests/api/test_verify_identify.py` (class per story; file owned by ST-API02-015-IN-01)) | ST-API02-005-BE-01, ST-API02-005-BE-02 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

| Needed first | Used by | Note |
|---|---|---|
| ST-API02-004-BE-02 | ST-API02-005-BE-01 | backend/libs/recognition/repositories/vector_search/contract.py |

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API02-005-BE-02 | all cases of the story as placeholders: TC-API02-005-J01/TC-API02-005-P01 | tests of backend/libs/recognition/services/test_active_only.py |
| 2 | ST-API02-005-BE-01 | TC-API02-005-J01, TC-API02-005-P01 | backend/libs/recognition/repositories/vector_search/database.py |

## 5. The sub-tasks

### ST-API02-005-BE-01 DatabaseVectorSearchRepository.nearest

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/recognition/repositories/vector_search/database.py` (New; same file as the row above; active-only filter); the same file is also touched by ST-API02-004-BE-03 |
| Classes and methods | DatabaseVectorSearchRepository.nearest (employees.status = active) |
| What to do | Write the database class that satisfies the contract. Every query is filtered by the tenant id; use bound parameters only.<br>Steps (from LLD 6.2, IdentifyService.identify and the search (US-API02-003 and 004)):<br>1. Run the query filtered by tenant, group, `is_current` and active status, ordered by cosine distance, limit top_k. Return ids and scores only, never vectors (DatabaseVectorSearchRepository.nearest) |
| Depends on | ST-API02-004-BE-02 |
| Test first | TC-API02-005-J01, TC-API02-005-P01 (written first in ST-API02-005-BE-02) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 table "Steps: IdentifyService.identify and the search (US-API02-003 and 004)" |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-005-BE-02 TestActiveOnly.test_deactivated_never_recognised

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/recognition/services/test_active_only.py` (New) |
| Classes and methods | TestActiveOnly.test_deactivated_never_recognised |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API02-005-J01/TC-API02-005-P01; named tests: TestActiveOnly.test_deactivated_never_recognised |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API02-005-BE-01 | AC-US-API02-005-01 | TC-API02-005-J01, TC-API02-005-P01 | backend/libs/recognition/repositories/vector_search/database.py | 6.2 |
| ST-API02-005-BE-02 | supporting | covered by ST-API02-005-BE-02 | backend/libs/recognition/services/test_active_only.py | 6.2 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 gives the file; until then use the LLD method steps named on the card). `@status` moves pseudo -> elaborated -> built; `/dev` does not mark a class built before its security test passes.
- Test first: the test-pack card writes every case of the story as a placeholder; each other card starts by making its own cases real.
- Update the LLD with the code when a name, path or step changes; the register of decisions wins over the LLD.
- A method stays under 30 lines and a service under 250 lines; split as the card says.
- No secrets, photos, templates or vectors in logs, errors or replies (secure coding baseline). Reuse the platform classes; do not copy them.
- The routes have no identifier in the path; the credential question (forms) and the late call after a sign-out do not apply to this API-only story.
- Sizes are relative; hours are shared out at sprint planning.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | TBD-API02-04 (FR-013.3 deactivation is a suggestion; EPIC-TEN-02) | {blue}Stand-in Filter on active; all employees active behind column `employees.status` read by the repository until: FR-013.3 confirmed{/blue} | |
| 2 | The LLD names no API-test file for this story; its P cases go in `backend/tests/api/test_verify_identify.py` (owned by ST-API02-015-IN-01), one class per story. | {blue}Keep one API test file per epic with a class per story{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
