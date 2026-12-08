# Sub-tasks US-API08-006: Scale out with load without session state

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API08-006. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API08-006 Scale out with load without session state (BE) |
| Epic | EPIC-API-08 |
| Built from | `LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md` (slice 6.6), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 3 |
| Criteria | 1 (1 functional, 0 security) |
| Register decisions applied | none changed a card in this story |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API08-006-<letter><nn>`. Letters: J = unit test (pytest), P = API test (pytest and httpx), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API08-006-01 | AC-API-08-03 | Scale with load | Given the service runs on about 2 instances, when load rises to the rush level in a load test, then more instances start (up to 6 or 8) and checks continue without failures, and when load falls the number returns to about 2. | TC-API08-006-J01 and TC-API08-006-P01 | `test_no_server_state.py` `TestNoServerState` (006-BE-02) and `test_no_server_state.py` `TestNoServerState` (006-BE-02) | ST-API08-006-BE-01, ST-API08-006-BE-02, ST-API08-006-BE-03 |

The test-pack card of the story is **ST-API08-006-BE-02** (`backend/tests/api/test_no_server_state.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| None beyond the other cards of this story | - | - | - |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API08-006-BE-02 | J01, P01 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API08-006-BE-03 | P01 | The test file itself (see Test first). |
| 3 | ST-API08-006-BE-01 | J01, P01 | `autoscaling.tf` |

## 5. The sub-tasks

### ST-API08-006-BE-01 autoscaling.tf

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `infra/terraform/autoscaling.tf` - New |
| Classes and methods | Target-tracking rule per service: `recognition_api` 2 to 8 ({blue}suggested upper limit 8{/blue}), `worker` 1 to 3; the measure that triggers it is a variable |
| What to do | 1. Create `infra/terraform/autoscaling.tf`.<br>2. Write: Target-tracking rule per service: `recognition_api` 2 to 8 ({blue}suggested upper limit 8{/blue}), `worker` 1 to 3; the measure that triggers it is a variable. |
| Depends on | ST-API08-006-BE-02 (the story's tests are written first) |
| Test first | Write first, from ST-API08-006-BE-02 (`backend/tests/api/test_no_server_state.py`): TC-API08-006-J01, TC-API08-006-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 / file table row of this card |
| Done when | the file is valid for `terraform validate`, and the plan test of this story reads it without a cloud account; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-006-BE-02 Tests TestNoServerState

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_no_server_state.py` - New |
| Classes and methods | `TestNoServerState`: `test_no_module_level_user_state`, `test_second_instance_serves_without_new_sign_in`. Static scan for module-level mutable state plus a two-instance request test |
| What to do | 1. Create `backend/tests/api/test_no_server_state.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_no_module_level_user_state`: no module level user state.<br>3. Write `test_second_instance_serves_without_new_sign_in`: second instance serves without new sign in.<br>4. LLD note: Static scan for module-level mutable state plus a two-instance request test.<br>5. This is the test-pack card of the story: record every test case id of section 2 here (J01, P01) as a placeholder, so each other card starts from it.<br>6. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API08-006-J01, TC-API08-006-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-006-BE-03 Tests TestScaleOut

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/e2e/test_scale_out.py` - New |
| Classes and methods | `TestScaleOut`: `test_instances_added_and_removed_under_load_without_failures`. Runs against the test environment with the load profile of EPIC-API-09; records instance count, errors, latency |
| What to do | 1. Create `backend/tests/e2e/test_scale_out.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_instances_added_and_removed_under_load_without_failures`: instances added and removed under load without failures.<br>3. LLD note: Runs against the test environment with the load profile of EPIC-API-09; records instance count, errors, latency.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-006-BE-02 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API08-006-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API08-006-BE-01 | AC-API08-006-01 | J01, P01 | `infra/terraform/autoscaling.tf` | LLD-EPIC-API-08-deployment-and-tenancy section 6.6 |
| ST-API08-006-BE-02 | AC-API08-006-01 | J01, P01 | `backend/tests/api/test_no_server_state.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.6 |
| ST-API08-006-BE-03 | AC-API08-006-01 | P01 | `backend/tests/e2e/test_scale_out.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.6 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API08-006-BE-02, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-006-01 | TBD-API08-B02: scaling rules (Appendix B B-02) | Stand-in: `recognition_api` 2 to 8, `worker` 1 to 3. Resolved when: Tuned after the load test (HLD 7.3). | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
