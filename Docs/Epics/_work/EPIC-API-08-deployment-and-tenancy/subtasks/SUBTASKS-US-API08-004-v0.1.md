# Sub-tasks US-API08-004: Cloud service in India with managed, closed data stores

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API08-004. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API08-004 Cloud service in India with managed, closed data stores (BE) |
| Epic | EPIC-API-08 |
| Built from | `LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md` (slice 6.4), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 9 |
| Criteria | 3 (2 functional, 1 security) |
| Register decisions applied | none changed a card in this story |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API08-004-<letter><nn>`. Letters: J = unit test (pytest), P = API test (pytest and httpx), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API08-004-01 | AC-API-08-02 | Data centre in India | Given the production cloud service, when its configuration is inspected, then the application, database, cache and backups are all in a data centre in India; the exact region follows Q-011 (the HLD assumes Mumbai). | TC-API08-004-J01 and TC-API08-004-P01 | `test_public_exposure.py` `TestPublicExposure` (004-BE-09) and `test_cloud_plan_policy.py` `TestCloudPlanPolicy` (004-BE-08) | ST-API08-004-BE-01, ST-API08-004-BE-05, ST-API08-004-BE-08 |
| AC-API08-004-02 | AC-API-08-04 | Managed database and cache, secured access | Given the cloud set-up, when the database and cache are reached from outside the application network, then the connection is refused; only the application zone reaches them. | TC-API08-004-J02 and TC-API08-004-P02 | `test_public_exposure.py` `TestPublicExposure` (004-BE-09) and `test_cloud_plan_policy.py` `TestCloudPlanPolicy` (004-BE-08) | ST-API08-004-BE-02, ST-API08-004-BE-05, ST-API08-004-BE-06, ST-API08-004-BE-08 |
| AC-API08-004-03 | AC-SEC-API-08-04 | Only the load balancer is public | Given a scan from the internet, when it probes the cloud set-up, then only the load balancer answers; database, cache and tasks accept traffic from the application zone only. | TC-API08-004-S01 | `test_public_exposure.py` `TestPublicExposure` (004-BE-09) | ST-API08-004-BE-09 |

The test-pack card of the story is **ST-API08-004-BE-08** (`backend/tests/e2e/test_cloud_plan_policy.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| None beyond the other cards of this story | - | - | - |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API08-004-BE-08 | J01, J02, P01, P02, S01 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API08-004-BE-09 | S01 | The test file itself (see Test first). |
| 3 | ST-API08-004-BE-01 | J01, P01 | `variables.tf` |
| 4 | ST-API08-004-BE-02 | J02, P02 | `network.tf` |
| 5 | ST-API08-004-BE-03 | - | `edge.tf` |
| 6 | ST-API08-004-BE-04 | - | `compute.tf` |
| 7 | ST-API08-004-BE-05 | J01, P01, J02, P02 | `database.tf` |
| 8 | ST-API08-004-BE-06 | J02, P02 | `cache.tf` |
| 9 | ST-API08-004-BE-07 | - | `outputs.tf` |

## 5. The sub-tasks

### ST-API08-004-BE-01 variables.tf

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `infra/terraform/variables.tf` - New |
| Classes and methods | `region` (default `ap-south-1`, {blue}suggested{/blue}), environment, instance sizes, scaling limits |
| What to do | 1. Create `infra/terraform/variables.tf`.<br>2. Write: `region` (default `ap-south-1`, {blue}suggested{/blue}), environment, instance sizes, scaling limits. |
| Depends on | ST-API08-004-BE-08 (the story's tests are written first) |
| Test first | Write first, from ST-API08-004-BE-08 (`backend/tests/e2e/test_cloud_plan_policy.py`): TC-API08-004-J01, TC-API08-004-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 / file table row of this card |
| Done when | the file is valid for `terraform validate`, and the plan test of this story reads it without a cloud account; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-004-BE-02 network.tf

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `infra/terraform/network.tf` - New |
| Classes and methods | Private subnets for tasks, database and cache; security groups allow the application zone only |
| What to do | 1. Create `infra/terraform/network.tf`.<br>2. Write: Private subnets for tasks, database and cache; security groups allow the application zone only. |
| Depends on | ST-API08-004-BE-08 (the story's tests are written first) |
| Test first | Write first, from ST-API08-004-BE-08 (`backend/tests/e2e/test_cloud_plan_policy.py`): TC-API08-004-J02, TC-API08-004-P02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 / file table row of this card |
| Done when | the file is valid for `terraform validate`, and the plan test of this story reads it without a cloud account; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-004-BE-03 edge.tf

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `infra/terraform/edge.tf` - New |
| Classes and methods | DNS, web firewall, load balancer (the only public item) |
| What to do | 1. Create `infra/terraform/edge.tf`.<br>2. Write: DNS, web firewall, load balancer (the only public item). |
| Depends on | ST-API08-004-BE-08 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-004-BE-08 (`backend/tests/e2e/test_cloud_plan_policy.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 / file table row of this card |
| Done when | the file is valid for `terraform validate`, and the plan test of this story reads it without a cloud account; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-004-BE-04 compute.tf

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `infra/terraform/compute.tf` - New |
| Classes and methods | Task definitions: `recognition_api` 2 x 4 vCPU 8 GB, `admin_api` 2 x 1 vCPU, console 2 x 0.5 vCPU, `worker` 1 x 2 vCPU (HLD 7.11) |
| What to do | 1. Create `infra/terraform/compute.tf`.<br>2. Write: Task definitions: `recognition_api` 2 x 4 vCPU 8 GB, `admin_api` 2 x 1 vCPU, console 2 x 0.5 vCPU, `worker` 1 x 2 vCPU (HLD 7.11). |
| Depends on | ST-API08-004-BE-08 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-004-BE-08 (`backend/tests/e2e/test_cloud_plan_policy.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 / file table row of this card |
| Done when | the file is valid for `terraform validate`, and the plan test of this story reads it without a cloud account; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-004-BE-05 database.tf

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `infra/terraform/database.tf` - New |
| Classes and methods | PostgreSQL 16 with pgvector, Multi-AZ, backups 7 days, point-in-time recovery, in the same region |
| What to do | 1. Create `infra/terraform/database.tf`.<br>2. Write: PostgreSQL 16 with pgvector, Multi-AZ, backups 7 days, point-in-time recovery, in the same region. |
| Depends on | ST-API08-004-BE-08 (the story's tests are written first) |
| Test first | Write first, from ST-API08-004-BE-08 (`backend/tests/e2e/test_cloud_plan_policy.py`): TC-API08-004-J01, TC-API08-004-P01, TC-API08-004-J02, TC-API08-004-P02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 / file table row of this card |
| Done when | the file is valid for `terraform validate`, and the plan test of this story reads it without a cloud account; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-004-BE-06 cache.tf

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `infra/terraform/cache.tf` - New |
| Classes and methods | Managed Redis with a replica, not public |
| What to do | 1. Create `infra/terraform/cache.tf`.<br>2. Write: Managed Redis with a replica, not public. |
| Depends on | ST-API08-004-BE-08 (the story's tests are written first) |
| Test first | Write first, from ST-API08-004-BE-08 (`backend/tests/e2e/test_cloud_plan_policy.py`): TC-API08-004-J02, TC-API08-004-P02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 / file table row of this card |
| Done when | the file is valid for `terraform validate`, and the plan test of this story reads it without a cloud account; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-004-BE-07 outputs.tf

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `infra/terraform/outputs.tf` - New |
| Classes and methods | Values the test reads: region, public endpoints |
| What to do | 1. Create `infra/terraform/outputs.tf`.<br>2. Write: Values the test reads: region, public endpoints. |
| Depends on | ST-API08-004-BE-08 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-004-BE-08 (`backend/tests/e2e/test_cloud_plan_policy.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 / file table row of this card |
| Done when | the file is valid for `terraform validate`, and the plan test of this story reads it without a cloud account; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-004-BE-08 Tests TestCloudPlanPolicy

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/e2e/test_cloud_plan_policy.py` - New |
| Classes and methods | `TestCloudPlanPolicy`: `test_every_resource_in_india`, `test_database_and_cache_not_public`, `test_backups_in_region`. Reads the plan in JSON form (`terraform show -json`); runs without a cloud account |
| What to do | 1. Create `backend/tests/e2e/test_cloud_plan_policy.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_every_resource_in_india`: every resource in india.<br>3. Write `test_database_and_cache_not_public`: database and cache not public.<br>4. Write `test_backups_in_region`: backups in region.<br>5. LLD note: Reads the plan in JSON form (`terraform show -json`); runs without a cloud account.<br>6. This is the test-pack card of the story: record every test case id of section 2 here (J01, J02, P01, P02, S01) as a placeholder, so each other card starts from it.<br>7. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API08-004-J01, TC-API08-004-J02, TC-API08-004-P01, TC-API08-004-P02, TC-API08-004-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-004-BE-09 Tests TestPublicExposure

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_public_exposure.py` - New |
| Classes and methods | `TestPublicExposure`: `test_only_load_balancer_answers`. Probe from outside against the test environment |
| What to do | 1. Create `backend/tests/security/test_public_exposure.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_only_load_balancer_answers`: only load balancer answers.<br>3. LLD note: Probe from outside against the test environment.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake.<br>5. Follow these method steps (LLD steps table of `TestPublicExposure.test_only_load_balancer_answers`):<br>&nbsp;&nbsp;1. Resolve the endpoints from `outputs.tf` of the test environment. Uses: outputs.tf.<br>&nbsp;&nbsp;2. Probe the database, cache and task addresses from outside the application network; each must refuse (control A05). Uses: network.tf security groups.<br>&nbsp;&nbsp;3. Probe the load balancer; it answers on the secure port only. Uses: edge.tf. |
| Depends on | ST-API08-004-BE-08 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API08-004-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 / steps table of `TestPublicExposure.test_only_load_balancer_answers` |
| OWASP | A05 · AC-SEC-API-08-04 · Only the load balancer is public; database, cache and tasks accept the application zone only |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); the security test `S01` (TC-API08-004-S01) of `AC-SEC-API-08-04` passes, and `@owasp A05 AC-SEC-API-08-04` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API08-004-BE-01 | AC-API08-004-01 | J01, P01 | `infra/terraform/variables.tf` | LLD-EPIC-API-08-deployment-and-tenancy section 6.4 |
| ST-API08-004-BE-02 | AC-API08-004-02 | J02, P02 | `infra/terraform/network.tf` | LLD-EPIC-API-08-deployment-and-tenancy section 6.4 |
| ST-API08-004-BE-03 | supports the story | - | `infra/terraform/edge.tf` | LLD-EPIC-API-08-deployment-and-tenancy section 6.4 |
| ST-API08-004-BE-04 | supports the story | - | `infra/terraform/compute.tf` | LLD-EPIC-API-08-deployment-and-tenancy section 6.4 |
| ST-API08-004-BE-05 | AC-API08-004-01, AC-API08-004-02 | J01, P01, J02, P02 | `infra/terraform/database.tf` | LLD-EPIC-API-08-deployment-and-tenancy section 6.4 |
| ST-API08-004-BE-06 | AC-API08-004-02 | J02, P02 | `infra/terraform/cache.tf` | LLD-EPIC-API-08-deployment-and-tenancy section 6.4 |
| ST-API08-004-BE-07 | supports the story | - | `infra/terraform/outputs.tf` | LLD-EPIC-API-08-deployment-and-tenancy section 6.4 |
| ST-API08-004-BE-08 | AC-API08-004-01, AC-API08-004-02 | J01, J02, P01, P02, S01 | `backend/tests/e2e/test_cloud_plan_policy.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.4 |
| ST-API08-004-BE-09 | AC-API08-004-03 | S01 | `backend/tests/security/test_public_exposure.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.4 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API08-004-BE-08, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-004-01 | TBD-API08-B01: provider and region (Appendix B B-01, Q-011) | Stand-in: AWS `ap-south-1` assumed, marked 'to confirm'. Resolved when: ABC answers Q-011. | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
