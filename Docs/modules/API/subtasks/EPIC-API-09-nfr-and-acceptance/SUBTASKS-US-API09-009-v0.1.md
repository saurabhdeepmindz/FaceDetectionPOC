# Sub-tasks US-API09-009 Every query is limited to the key's tenant, with one negative test per resource - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API09-009 Every query is limited to the key's tenant, with one negative test per resource (BE) |
| Epic | EPIC-API-09 Non-functional requirements and acceptance |
| Built from | `LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 5 (009-BE-01, 009-BE-02, 009-BE-03, 009-BE-04, 009-BE-05) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a Tenant Admin I want every read and write to touch only my tenant's rows and the tenant never to be read from the request so that nothing of another tenant can be reached by changing an id.

## 2. Acceptance criteria and tests

Test case ids: `TC-API09-009-<letter><nn>`. J = unit test (pytest, beside the code); P = API test (pytest and httpx); S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-API09-009-01 | AC-API-09-10 | Every query is limited to the key's tenant. Given a verified key of tenant A, when any call reads or writes data, then only rows of tenant A are touched and the tenant is never read from the request. | TC-API09-009-J01<br>TC-API09-009-P01 | `TC-API09-009-J01`: no J test file of this epic fits this criterion; the cases sit beside the reused class (see Depends on of the cards that make it pass); names fixed from the criterion at pass 2<br>`TC-API09-009-P01`: `backend/tests/api/test_tenant_from_key_only.py` (ST-API09-009-BE-05): `test_tenant_never_read_from_request` | ST-API09-009-BE-02, ST-API09-009-BE-05 |
| AC-API09-009-02 | AC-SEC-API-09-04 (security) | Cross-tenant test per resource. Given keys of tenant A and tenant B, when A reads, changes or deletes B's employees, keys, logs or figures by changing any id in a call, then nothing of B is returned or changed; one negative test exists for every resource. | TC-API09-009-S01 | `TC-API09-009-S01`: `backend/tests/security/test_tenant_boundary_all_resources.py` (ST-API09-009-BE-03): `test_each_resource_read_change_delete_refused_across_tenants`, `test_every_resource_has_a_negative_test`<br>`TC-API09-009-S01`: `backend/tests/security/test_resource_catalog_util.py` (ST-API09-009-BE-04): `test_uncovered_resource_reported` | ST-API09-009-BE-01, ST-API09-009-BE-03, ST-API09-009-BE-04 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) | Platform or another epic; reused, not rebuilt | ST-API09-009-BE-03, ST-API09-009-BE-04, ST-API09-009-BE-05 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-API09-009-BE-04: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API09-009-BE-04 | TC-API09-009-S01 (all cases of the story, as placeholders) | `backend/tests/security/test_resource_catalog_util.py` |
| 2 | ST-API09-009-BE-03 | TC-API09-009-S01 | `backend/tests/security/test_tenant_boundary_all_resources.py` (tests only) |
| 3 | ST-API09-009-BE-05 | TC-API09-009-P01 | `backend/tests/api/test_tenant_from_key_only.py` (tests only) |
| 4 | ST-API09-009-BE-01 | TC-API09-009-S01 | ResourceCatalog |
| 5 | ST-API09-009-BE-02 | TC-API09-009-J01, TC-API09-009-P01 | Resource names (employees, keys, logs, figures, sites, group |

## 5. The sub-tasks

### ST-API09-009-BE-01 - ResourceCatalog

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/resource_catalog_util.py` - New |
| Classes and methods | `ResourceCatalog`: `resources`, `uncovered`. Builds the list from the generated OpenAPI file and `resources.json`; `uncovered` lists a resource with no negative test |
| What to do | 1. Create `backend/tests/security/resource_catalog_util.py`.<br>2. Build what the LLD names: `ResourceCatalog`: `resources`, `uncovered`. Builds the list from the generated OpenAPI file and `resources.json`; `uncovered` lists a resource with no negative test.<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | `TC-API09-009-S01` (AC-SEC-API-09-04) in `backend/tests/security/test_tenant_boundary_all_resources.py` (card ST-API09-009-BE-03) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 file table row (no steps table for this card) |
| OWASP | A01 · AC-SEC-API-09-04 · One negative cross-tenant test exists for every resource (read, change, delete) (ResourceCatalog.uncovered) |
| Done when | the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-API-09-04` passes, and `@owasp A01 AC-SEC-API-09-04` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Identifiers in the path: format `^[A-Za-z0-9_-]{1,64}$` refused by `IdentifierPolicy` before the service; the route joins the hostile-input sweep and the company-scope manifest |


### ST-API09-009-BE-02 - Resource names (employees, keys, logs, figures, sites, group

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/resources.json` - New |
| Classes and methods | Resource names (employees, keys, logs, figures, sites, groups, policy, users, reports) with their read, change and delete routes |
| What to do | 1. Create `backend/tests/security/resources.json`.<br>2. Build what the LLD names: Resource names (employees, keys, logs, figures, sites, groups, policy, users, reports) with their read, change and delete routes. |
| Depends on | none inside this epic; skeleton files only |
| Test first | `TC-API09-009-J01` (AC-API-09-10): no J test file of this epic fits; the cases sit beside the reused class, names fixed at pass 2<br>`TC-API09-009-P01` (AC-API-09-10) in `backend/tests/api/test_tenant_from_key_only.py` (card ST-API09-009-BE-05) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-009-BE-03 - TestTenantBoundary

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_tenant_boundary_all_resources.py` - New |
| Classes and methods | `TestTenantBoundary`: `test_each_resource_read_change_delete_refused_across_tenants`, `test_every_resource_has_a_negative_test` |
| What to do | 1. Create `backend/tests/security/test_tenant_boundary_all_resources.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-009-S01` (AC-SEC-API-09-04): `test_each_resource_read_change_delete_refused_across_tenants`, `test_every_resource_has_a_negative_test` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Identifiers in the path: format `^[A-Za-z0-9_-]{1,64}$` refused by `IdentifierPolicy` before the service; the route joins the hostile-input sweep and the company-scope manifest |


### ST-API09-009-BE-04 - TestResourceCatalog

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_resource_catalog_util.py` - New |
| Classes and methods | `TestResourceCatalog`: `test_uncovered_resource_reported` |
| What to do | 1. Create `backend/tests/security/test_resource_catalog_util.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-API09-009-BE-01 (ResourceCatalog)<br>Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-009-S01` (AC-SEC-API-09-04): `test_uncovered_resource_reported`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-API09-009-J01, TC-API09-009-P01, TC-API09-009-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-009-BE-05 - TestTenantFromKeyOnly

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_tenant_from_key_only.py` - New |
| Classes and methods | `TestTenantFromKeyOnly`: `test_tenant_never_read_from_request` |
| What to do | 1. Create `backend/tests/api/test_tenant_from_key_only.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-009-P01` (AC-API-09-10): `test_tenant_never_read_from_request` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Identifiers in the path: format `^[A-Za-z0-9_-]{1,64}$` refused by `IdentifierPolicy` before the service; the route joins the hostile-input sweep and the company-scope manifest |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-API09-009-BE-01 | AC-API09-009-02 | TC-API09-009-S01 | `backend/tests/security/resource_catalog_util.py` | EPIC-API-09 LLD 6.9 |
| ST-API09-009-BE-02 | AC-API09-009-01 | TC-API09-009-J01, TC-API09-009-P01 | `backend/tests/security/resources.json` | EPIC-API-09 LLD 6.9 |
| ST-API09-009-BE-03 | AC-API09-009-02 | TC-API09-009-S01 | `backend/tests/security/test_tenant_boundary_all_resources.py` | EPIC-API-09 LLD 6.9 |
| ST-API09-009-BE-04 | AC-API09-009-02 | TC-API09-009-S01 | `backend/tests/security/test_resource_catalog_util.py` | EPIC-API-09 LLD 6.9 |
| ST-API09-009-BE-05 | AC-API09-009-01 | TC-API09-009-J01, TC-API09-009-P01 | `backend/tests/api/test_tenant_from_key_only.py` | EPIC-API-09 LLD 6.9 |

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
| 1 | `TestTenantBoundary` exists in EPIC-SEC-01 (ST-SEC01-002-BE-08) and here (different file, same class name). | {blue}Keep both files; rename here to `TestTenantBoundaryAllResources` if the test runner reports a clash{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
