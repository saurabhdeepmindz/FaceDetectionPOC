# Sub-tasks US-API02-004: Integrator developer gets a fast search that stays inside the tenant and group

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As an integrator developer, I want the search to use a vector index filtered by tenant and group, so that matching stays fast with 100,000 or more faces and one company can never be matched against another's staff.*

| Item | Value |
|---|---|
| Story | US-API02-004 Integrator developer gets a fast search that stays inside the tenant and group (BE) |
| Epic | EPIC-API-02 Recognition API |
| Built from | LLD-EPIC-API-02-recognition-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API02-02 |
| Sub-tasks (cards) | 7 (BE-01, BE-02, BE-03, BE-04, BE-05, BE-06, BE-07) |
| Test-pack card | ST-API02-004-BE-07 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API02-004-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API02-004-01 | AC-API-02-10 | Given a tenant with 100,000 or more faces, when identifications are timed on the reference server, then the vector-index search stage is under 5 ms and recall is at or above 99 percent compared with an exact scan (target, to be validated on the Annex E runs). | TC-API02-004-J01 (unit, `backend/libs/recognition/repositories/vector_search/test_vector_search_repository.py`); TC-API02-004-P01 (API, `backend/tests/api/test_verify_identify.py` (class per story; file owned by ST-API02-015-IN-01)) | ST-API02-004-BE-06, ST-API02-004-BE-03, ST-API02-004-BE-01, ST-API02-004-BE-07 |
| AC-US-API02-004-02 | AC-SEC-API-02-20 | Given the search is run for a tenant, when a defect leaves out the tenant filter, then the row-level security of the database still returns only that tenant's faces (tested with two tenants and with an identical embedding in each). | TC-API02-004-S01 (security test, `backend/tests/security/`) | ST-API02-004-BE-03, ST-API02-004-BE-07 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

No card of another story is needed first.

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API02-004-BE-07 | all cases of the story as placeholders: TC-API02-004-J01/TC-API02-004-P01, TC-API02-004-S01 | tests of backend/libs/recognition/repositories/vector_search/test_vector_search_repository.py |
| 2 | ST-API02-004-BE-01 | TC-API02-004-J01, TC-API02-004-P01 | backend/libs/recognition/models/template_index_model.py |
| 3 | ST-API02-004-BE-02 | cases of the test-pack card stay green | backend/libs/recognition/repositories/vector_search/contract.py |
| 4 | ST-API02-004-BE-03 | TC-API02-004-J01, TC-API02-004-P01, TC-API02-004-S01 | backend/libs/recognition/repositories/vector_search/database.py |
| 5 | ST-API02-004-BE-04 | cases of the test-pack card stay green | backend/libs/recognition/repositories/vector_search/__init__.py |
| 6 | ST-API02-004-BE-05 | cases of the test-pack card stay green | backend/libs/recognition/services/group_size_service.py |
| 7 | ST-API02-004-BE-06 | TC-API02-004-J01, TC-API02-004-P01 | backend/libs/recognition/policies/search_mode_policy.py |

## 5. The sub-tasks

### ST-API02-004-BE-01 TemplateIndexRow

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/recognition/models/template_index_model.py` (New) |
| Classes and methods | TemplateIndexRow (read-only mapping of face_templates joined to employees; no migration) |
| What to do | Write the SQLAlchemy model of the table with a tenant id column, the keys and indexes the LLD names. No photo column exists.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none).<br>**Per DR-11:** The mapped tables are made by migration 0011 biometrics (EPIC-API-01); the group column is the site id as text (DR-08). No migration here. |
| Depends on | None (no other card needed) |
| Test first | TC-API02-004-J01, TC-API02-004-P01 (written first in ST-API02-004-BE-07) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-11 value above is used, not the LLD value. |

### ST-API02-004-BE-02 VectorSearchRepository.nearest

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/recognition/repositories/vector_search/contract.py` (New) |
| Classes and methods | VectorSearchRepository.nearest; VectorSearchRepository.similarity_to_employee |
| What to do | Write the repository contract (a `typing.Protocol`) with the methods named. Every query carries the tenant id.<br>Steps (from LLD 6.1, VerifyService.verify (US-API02-001)):<br>1. Ask the repository for the similarity between the vector and the one current, active template of that employee in that group (VectorSearchRepository.similarity_to_employee) |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API02-004-BE-07 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 table "Steps: VerifyService.verify (US-API02-001)" |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-004-BE-03 DatabaseVectorSearchRepository.nearest

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/recognition/repositories/vector_search/database.py` (New); the same file is also touched by ST-API02-005-BE-01 |
| Classes and methods | DatabaseVectorSearchRepository.nearest; DatabaseVectorSearchRepository.similarity_to_employee; DatabaseVectorSearchRepository._set_search_options |
| What to do | Write the database class that satisfies the contract. Every query is filtered by the tenant id; use bound parameters only.<br>Steps (from LLD 6.2, IdentifyService.identify and the search (US-API02-003 and 004)):<br>1. Set the search options inside the transaction: `hnsw.ef_search = 40`, `hnsw.iterative_scan = relaxed_order` (DatabaseVectorSearchRepository._set_search_options)<br>2. Run the query filtered by tenant, group, `is_current` and active status, ordered by cosine distance, limit top_k. Return ids and scores only, never vectors (DatabaseVectorSearchRepository.nearest)<br>Controls built here: The search is filtered by tenant, group and active status, and row-level security returns only that tenant's faces even if the filter is forgotten<br>**Per DR-11:** Row-level security is written by migration 0004 row_level_security (EPIC-SEC-01); the group filter is the site id as text (DR-08). |
| Depends on | ST-API02-004-BE-02 |
| Test first | TC-API02-004-J01, TC-API02-004-P01, TC-API02-004-S01 (written first in ST-API02-004-BE-07) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 table "Steps: IdentifyService.identify and the search (US-API02-003 and 004)" |
| OWASP | A01 · AC-SEC-API-02-20 · The search is filtered by tenant, group and active status, and row-level security returns only that tenant's faces even if the filter is forgotten |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the security test `S01` of `AC-SEC-API-02-20` passes, and `@owasp A01 AC-SEC-API-02-20` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-11 value above is used, not the LLD value. |

### ST-API02-004-BE-04 __init__.py

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/recognition/repositories/vector_search/__init__.py` (New) |
| Classes and methods | door of the vector-search repository |
| What to do | Write the small door file of this repository folder: it exposes the contract and the database class only.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API02-004-BE-07 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-004-BE-05 GroupSizeService.count

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/recognition/services/group_size_service.py` (New) |
| Classes and methods | GroupSizeService.count (cached) |
| What to do | Write the service class. Keep every method under 30 lines; split a long method into the private helpers named.<br>Steps (from LLD 6.2, IdentifyService.identify and the search (US-API02-003 and 004)):<br>1. Count the faces of the group; the count is cached for a short time (GroupSizeService.count)<br>**Per DR-08:** The group counted is the site id as text; no groups table in Phase 1. |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API02-004-BE-07 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 table "Steps: IdentifyService.identify and the search (US-API02-003 and 004)" |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-08 value above is used, not the LLD value. |

### ST-API02-004-BE-06 SearchModePolicy.choose

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/recognition/policies/search_mode_policy.py` (New) |
| Classes and methods | SearchModePolicy.choose (exact scan below the limit, index above) |
| What to do | Write the policy class as a small pure function with no database or network call.<br>Steps (from LLD 6.2, IdentifyService.identify and the search (US-API02-003 and 004)):<br>1. Choose exact scan for groups below about 5,000 faces, the HNSW index above (SearchModePolicy.choose) |
| Depends on | None (no other card needed) |
| Test first | TC-API02-004-J01, TC-API02-004-P01 (written first in ST-API02-004-BE-07) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 table "Steps: IdentifyService.identify and the search (US-API02-003 and 004)" |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-004-BE-07 TestVectorSearch.test_filter_tenant_group

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/recognition/repositories/vector_search/test_vector_search_repository.py` (New) |
| Classes and methods | TestVectorSearch.test_filter_tenant_group; TestVectorSearch.test_recall_vs_exact_scan |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API02-004-J01/TC-API02-004-P01, TC-API02-004-S01; named tests: TestVectorSearch.test_filter_tenant_group; TestVectorSearch.test_recall_vs_exact_scan |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API02-004-BE-01 | AC-US-API02-004-01 | TC-API02-004-J01, TC-API02-004-P01 | backend/libs/recognition/models/template_index_model.py | 6.0 |
| ST-API02-004-BE-02 | supporting | covered by ST-API02-004-BE-07 | backend/libs/recognition/repositories/vector_search/contract.py | 6.2 |
| ST-API02-004-BE-03 | AC-US-API02-004-01, AC-US-API02-004-02 | TC-API02-004-J01, TC-API02-004-P01, TC-API02-004-S01 | backend/libs/recognition/repositories/vector_search/database.py | 6.2 |
| ST-API02-004-BE-04 | supporting | covered by ST-API02-004-BE-07 | backend/libs/recognition/repositories/vector_search/__init__.py | 6.2 |
| ST-API02-004-BE-05 | supporting | covered by ST-API02-004-BE-07 | backend/libs/recognition/services/group_size_service.py | 6.2 |
| ST-API02-004-BE-06 | AC-US-API02-004-01 | TC-API02-004-J01, TC-API02-004-P01 | backend/libs/recognition/policies/search_mode_policy.py | 6.2 |
| ST-API02-004-BE-07 | supporting | covered by ST-API02-004-BE-07 | backend/libs/recognition/repositories/vector_search/test_vector_search_repository.py | 6.2 |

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
| 1 | ST-API02-004-BE-01: LLD says migration 0004 for employees and face_templates. The register (DR-11) is used on the card. | {blue}Fold DR-11 into LLD v0.2{/blue} | |
| 2 | ST-API02-004-BE-03: LLD says row-level security in migration 0006 and a 'group'. The register (DR-11) is used on the card. | {blue}Fold DR-11 into LLD v0.2{/blue} | |
| 3 | The LLD names no API-test file for this story; its P cases go in `backend/tests/api/test_verify_identify.py` (owned by ST-API02-015-IN-01), one class per story. | {blue}Keep one API test file per epic with a class per story{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
