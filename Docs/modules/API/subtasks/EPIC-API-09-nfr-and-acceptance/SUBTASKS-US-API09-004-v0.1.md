# Sub-tasks US-API09-004 Search stays fast as employees grow and never crosses tenants - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API09-004 Search stays fast as employees grow and never crosses tenants (BE) |
| Epic | EPIC-API-09 Non-functional requirements and acceptance |
| Built from | `LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 4 (004-BE-01, 004-BE-02, 004-BE-03, 004-BE-04) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a Tenant Admin I want the 1:N search to stay fast with many employees and to return only my tenant's candidates so that large tenants are not slow and no other tenant appears.

## 2. Acceptance criteria and tests

Test case ids: `TC-API09-004-<letter><nn>`. J = unit test (pytest, beside the code); P = API test (pytest and httpx); S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-API09-004-01 | AC-API-09-08 | Search stays fast as employees grow. Given 10,000, 100,000 and 1,000,000 enrolled templates, when 1:N searches run, then search time grows slowly and recall holds, including for a very small group with a tenant filter; the figures are reported. | TC-API09-004-J01<br>TC-API09-004-P01 | `TC-API09-004-J01`: no J test file of this epic fits this criterion; the cases sit beside the reused class (see Depends on of the cards that make it pass); names fixed from the criterion at pass 2<br>`TC-API09-004-P01`: `backend/tests/api/test_search_small_group.py` (ST-API09-004-BE-03): `test_small_group_keeps_recall` | ST-API09-004-BE-01, ST-API09-004-BE-03 |
| AC-API09-004-02 | AC-SEC-API-09-03 (security) | Search never crosses tenants. Given a vector search by tenant A, when the group filter is small or absent, then no candidate of tenant B is ever returned. | TC-API09-004-S01 | `TC-API09-004-S01`: `backend/tests/security/test_search_tenant_boundary.py` (ST-API09-004-BE-04): `test_no_candidate_of_other_tenant_with_small_or_no_group_filter` | ST-API09-004-BE-04 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) | Platform or another epic; reused, not rebuilt | ST-API09-004-BE-02, ST-API09-004-BE-03, ST-API09-004-BE-04 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-API09-004-BE-04: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API09-004-BE-04 | TC-API09-004-S01 (all cases of the story, as placeholders) | `backend/tests/security/test_search_tenant_boundary.py` |
| 2 | ST-API09-004-BE-02 | - | `backend/tests/load/test_index_growth_run.py` (tests only) |
| 3 | ST-API09-004-BE-03 | TC-API09-004-P01 | `backend/tests/api/test_search_small_group.py` (tests only) |
| 4 | ST-API09-004-BE-01 | TC-API09-004-J01, TC-API09-004-P01 | IndexGrowthRun |

## 5. The sub-tasks

### ST-API09-004-BE-01 - IndexGrowthRun

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/load/index_growth_run.py` - New |
| Classes and methods | `IndexGrowthRun`: `execute`, `recall_against_exact_scan`. Loads synthetic templates, runs 1:N searches with tenant and group filters, writes figures |
| What to do | 1. Create `backend/tests/load/index_growth_run.py`.<br>2. Build what the LLD names: `IndexGrowthRun`: `execute`, `recall_against_exact_scan`. Loads synthetic templates, runs 1:N searches with tenant and group filters, writes figures.<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | `TC-API09-004-J01` (AC-API-09-08): no J test file of this epic fits; the cases sit beside the reused class, names fixed at pass 2<br>`TC-API09-004-P01` (AC-API-09-08) in `backend/tests/api/test_search_small_group.py` (card ST-API09-004-BE-03) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-004-BE-02 - TestIndexGrowthRun

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/load/test_index_growth_run.py` - New |
| Classes and methods | `TestIndexGrowthRun`: `test_recall_calculation` |
| What to do | 1. Create `backend/tests/load/test_index_growth_run.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | ST-API09-004-BE-01 (IndexGrowthRun)<br>Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-004-BE-03 - TestSearchSmallGroup

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_search_small_group.py` - New |
| Classes and methods | `TestSearchSmallGroup`: `test_small_group_keeps_recall` |
| What to do | 1. Create `backend/tests/api/test_search_small_group.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-004-P01` (AC-API-09-08): `test_small_group_keeps_recall` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-004-BE-04 - TestSearchTenantBoundary

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_search_tenant_boundary.py` - New |
| Classes and methods | `TestSearchTenantBoundary`: `test_no_candidate_of_other_tenant_with_small_or_no_group_filter` |
| What to do | 1. Create `backend/tests/security/test_search_tenant_boundary.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-004-S01` (AC-SEC-API-09-03): `test_no_candidate_of_other_tenant_with_small_or_no_group_filter`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table row (no steps table for this card) |
| OWASP | A01 · AC-SEC-API-09-03 · Vector search by tenant A never returns a candidate of tenant B, with a small or absent group filter (DatabaseVectorSearchRepository.search) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-API09-004-J01, TC-API09-004-P01, TC-API09-004-S01; the security test `S01` of `AC-SEC-API-09-03` passes, and `@owasp A01 AC-SEC-API-09-03` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-API09-004-BE-01 | AC-API09-004-01 | TC-API09-004-J01, TC-API09-004-P01 | `backend/tests/load/index_growth_run.py` | EPIC-API-09 LLD 6.4 |
| ST-API09-004-BE-02 | - | - | `backend/tests/load/test_index_growth_run.py` | EPIC-API-09 LLD 6.4 |
| ST-API09-004-BE-03 | AC-API09-004-01 | TC-API09-004-J01, TC-API09-004-P01 | `backend/tests/api/test_search_small_group.py` | EPIC-API-09 LLD 6.4 |
| ST-API09-004-BE-04 | AC-API09-004-02 | TC-API09-004-S01 | `backend/tests/security/test_search_tenant_boundary.py` | EPIC-API-09 LLD 6.4 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 adds it to each card). Until then use the LLD steps table named in the card.
- Write the test first. The test-pack card holds the cases; each other card starts by turning its own cases from placeholder to real.
- Reuse, do not rebuild: where a card says `Reuse <class> (EPIC-...)`, call the class and test only the behaviour (DR-01).
- Update the LLD with the code. Status values in the class block: `pseudo`, `elaborated`, `built`. A control class is not `built` before its security test passes and `@owasp <code> <criterion>` is in its block.
- No secret, key, token, image or template in a log line, a reply or a test report.
- Class under 250 lines, method under 30 lines. Where the decision register and the LLD differ, the register applies.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | No open point for this story beyond the LLD. | - | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
