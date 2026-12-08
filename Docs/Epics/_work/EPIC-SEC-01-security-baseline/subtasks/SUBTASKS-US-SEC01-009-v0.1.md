# Sub-tasks US-SEC01-009 Input handling: only allowed status changes - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-009 Input handling: only allowed status changes (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 6 (009-BE-06, 009-BE-01, 009-BE-02, 009-BE-03, 009-BE-04, 009-BE-05) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a Platform Super Admin I want a change of status that is not an allowed step to be refused and the status left as it was, for tenants (active, suspended, offboarded) and API keys (active, revoked).

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-009-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-009-01 | AC-SEC-PLT-19 (security) | Given an item in any status (tenant: active, suspended, offboarded; API key: active, revoked), when a change that is not an allowed transition is requested, then it is refused and the status is unchanged. | TC-SEC01-009-S01 | `TC-SEC01-009-S01`: `backend/tests/security/test_status_transitions.py` (ST-SEC01-009-BE-05): `test_every_pair` | ST-SEC01-009-BE-01, ST-SEC01-009-BE-05 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-002-BE-09 | US-SEC01-002 -  | ST-SEC01-009-BE-06 |
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-009-BE-05 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-009-BE-05: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-009-BE-05 | TC-SEC01-009-S01 (all cases of the story, as placeholders) | `backend/tests/security/test_status_transitions.py` |
| 2 | ST-SEC01-009-BE-06 | supporting test only | (migration) |
| 3 | ST-SEC01-009-BE-02 | unit file `test_tenant_status_policy.py` | TenantStatusPolicy |
| 4 | ST-SEC01-009-BE-03 | unit file `test_key_status_policy.py` | KeyStatusPolicy |
| 5 | ST-SEC01-009-BE-04 | supporting test only | ConflictException |
| 6 | ST-SEC01-009-BE-01 | TC-SEC01-009-S01; unit file `test_status_transition_policy.py` | StatusTransitionPolicy |

## 5. The sub-tasks

### ST-SEC01-009-BE-06 - (migration)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/migrations/versions/0000_tenants_base.py` - New |
| Classes and methods | (migration): `upgrade()` minimal `tenants` (id, name, status with check on the three statuses); EPIC-PLT-01 extends it |
| What to do | 1. Create `backend/migrations/versions/0000_tenants_base.py`. Write `upgrade()` as described in the row above and a matching `downgrade()`. Run upgrade, downgrade, upgrade on an empty PostgreSQL; call `RlsHelper.enable_for_table` for each tenant table where the LLD says so. |
| Depends on | ST-SEC01-002-BE-09 (Alembic set-up) - story 002 |
| Test first | No test case of its own. Supporting test (no TC id): {blue}an upgrade, downgrade, upgrade check on an empty database{/blue} that carries US-SEC01-009; the story's cases are closed in ST-SEC01-009-BE-05. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-009-BE-01 - StatusTransitionPolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/policies/status_transition_policy.py` - New<br>`backend/libs/common/policies/test_status_transition_policy.py` - New (unit test beside the class) |
| Classes and methods | **StatusTransitionPolicy**: `assert_allowed(current, target)` table-driven; refuses with `ConflictException` |
| What to do | 1. Write the unit test file `backend/libs/common/policies/test_status_transition_policy.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/common/policies/status_transition_policy.py`.<br>3. Build what the LLD names: StatusTransitionPolicy: `assert_allowed(current, target)` table-driven; refuses with `ConflictException`.<br>4. Steps of `StatusTransitionPolicy.assert_allowed` (LLD 6.2): 1. **control:** Look up `(current, target)` in the table; a pair not in it raises `ConflictException` and the status stays<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-009-BE-02 (TenantStatusPolicy)<br>ST-SEC01-009-BE-03 (KeyStatusPolicy)<br>ST-SEC01-009-BE-04 (ConflictException) |
| Test first | Unit test beside the class: `backend/libs/common/policies/test_status_transition_policy.py` (supporting, no TC id; carries US-SEC01-009 and the criterion).<br>`TC-SEC01-009-S01` (AC-SEC-PLT-19) in `backend/tests/security/test_status_transitions.py` (card ST-SEC01-009-BE-05) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table (`StatusTransitionPolicy.assert_allowed`) |
| OWASP | A04 · AC-SEC-PLT-19 · Only allowed status changes (StatusTransitionPolicy.assert_allowed) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-19` passes, and `@owasp A04 AC-SEC-PLT-19` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-009-BE-02 - TenantStatusPolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/tenants/policies/tenant_status_policy.py` - New<br>`backend/libs/tenants/policies/test_tenant_status_policy.py` - New (unit test beside the class) |
| Classes and methods | **TenantStatusPolicy**: `TRANSITIONS` (active, suspended, offboarded); `assert_allowed(current, target)` |
| What to do | 1. Write the unit test file `backend/libs/tenants/policies/test_tenant_status_policy.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/tenants/policies/tenant_status_policy.py`.<br>3. Build what the LLD names: TenantStatusPolicy: `TRANSITIONS` (active, suspended, offboarded); `assert_allowed(current, target)`.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/tenants/policies/test_tenant_status_policy.py` (supporting, no TC id; carries US-SEC01-009 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-009-BE-03 - KeyStatusPolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/api_keys/policies/key_status_policy.py` - New<br>`backend/libs/api_keys/policies/test_key_status_policy.py` - New (unit test beside the class) |
| Classes and methods | **KeyStatusPolicy**: `TRANSITIONS` (active, revoked); `assert_allowed(current, target)` |
| What to do | 1. Write the unit test file `backend/libs/api_keys/policies/test_key_status_policy.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/api_keys/policies/key_status_policy.py`.<br>3. Build what the LLD names: KeyStatusPolicy: `TRANSITIONS` (active, revoked); `assert_allowed(current, target)`.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/api_keys/policies/test_key_status_policy.py` (supporting, no TC id; carries US-SEC01-009 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-009-BE-04 - ConflictException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/errors/conflict_exception.py` - New |
| Classes and methods | **ConflictException**: reason code `CONFLICT` (409) |
| What to do | 1. Create `backend/libs/common/errors/conflict_exception.py`.<br>2. Build what the LLD names: ConflictException: reason code `CONFLICT` (409).<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-SEC01-009; the story's cases are closed in ST-SEC01-009-BE-05. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-009-BE-05 - TestStatusTransitions

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_status_transitions.py` - New |
| Classes and methods | **TestStatusTransitions**: `test_every_pair(table, current, target)` (allowed pair works, any other refused and status unchanged) |
| What to do | 1. Create `backend/tests/security/test_status_transitions.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-009-S01` (AC-SEC-PLT-19): `test_every_pair`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-009-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-009-BE-06 | - | - | `backend/migrations/versions/0000_tenants_base.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-009-BE-01 | AC-SEC01-009-01 | TC-SEC01-009-S01 | `backend/libs/common/policies/status_transition_policy.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-009-BE-02 | - | - | `backend/libs/tenants/policies/tenant_status_policy.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-009-BE-03 | - | - | `backend/libs/api_keys/policies/key_status_policy.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-009-BE-04 | - | - | `backend/libs/common/errors/conflict_exception.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-009-BE-05 | AC-SEC01-009-01 | TC-SEC01-009-S01 | `backend/tests/security/test_status_transitions.py` | EPIC-SEC-01 LLD 6.2 |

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
| 1 | LLD point 11: Allowed transitions of tenant status (AC-SEC-PLT-19) | {blue}active to suspended and back; active or suspended to offboarded; offboarded is final. EPIC-PLT-01 confirms{/blue} | Open |
| 2 | LLD point 13: Owner of `admin_users`, `admin_sessions`, `mfa_factors`, `tenants` (minimal) | {blue}This epic creates the security tables and a minimal `tenants`; EPIC-PLT-01, PLT-04, TEN-09 and LGN-01 add columns by their own migrations{/blue} | Open |
| 3 | LLD point 16: New reason codes `INVALID_REQUEST`, `PAYLOAD_TOO_LARGE`, `CONFLICT`, `INTERNAL_ERROR` | {blue}Add to Annex D.5 in the next HLD version{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
