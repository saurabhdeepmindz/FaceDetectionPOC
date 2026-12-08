# Sub-tasks US-SEC01-010 Input handling: repeat has no second effect; failed multi-step actions are undone - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-010 Input handling: repeat has no second effect; failed multi-step actions are undone (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 8 (010-BE-01, 010-BE-02, 010-BE-03, 010-BE-04, 010-BE-05, 010-BE-06, 010-BE-07, 010-FE-01) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a Tenant Admin I want an action sent twice to have no second effect, and an action with several writes to be undone when a step fails, so that double clicks and failures leave no half-done data.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-010-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-010-01 | AC-SEC-PLT-20 (security) | {blue}Given an action sent twice (double click, retry, replay) such as enrol, create tenant, create key or bulk upload, when the second arrives, then it has no second effect.{/blue} | TC-SEC01-010-S01 | `TC-SEC01-010-S01`: `backend/tests/security/test_idempotency.py`, `backend/tests/security/test_rollback.py` (ST-SEC01-010-BE-06): `test_second_request_has_no_second_effect` | ST-SEC01-010-BE-01, ST-SEC01-010-BE-06 |
| AC-SEC01-010-02 | AC-SEC-PLT-24 (security) | {blue}Given an action with several writes (offboarding, bulk enrolment, deletion), when a step fails, then every earlier write of that action is undone and the caller gets the standard error.{/blue} | TC-SEC01-010-S02 | `TC-SEC01-010-S02`: `backend/tests/security/test_idempotency.py`, `backend/tests/security/test_rollback.py` (ST-SEC01-010-BE-06): `test_forced_failure_at_each_step_undoes_all` | ST-SEC01-010-BE-03, ST-SEC01-010-BE-06 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-009-BE-04 | US-SEC01-009 - ConflictException | ST-SEC01-010-BE-01 |
| ST-SEC01-002-BE-06 | US-SEC01-002 - TenantContextService | ST-SEC01-010-BE-03, ST-SEC01-010-BE-07 |
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-010-BE-06 |
| ST-SEC01-002-BE-05 | US-SEC01-002 - TenantScopedQueryService | ST-SEC01-010-BE-07 |
| ST-SEC01-006-BE-01 | US-SEC01-006 - SafeQueryService | ST-SEC01-010-BE-07 |
| ST-SEC01-015-FE-01 | US-SEC01-015 - ApiClient | ST-SEC01-010-FE-01 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-010-BE-06: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-010-BE-06 | TC-SEC01-010-S01, TC-SEC01-010-S02 (all cases of the story, as placeholders) | `backend/tests/security/multi_step_actions_register.py` |
| 2 | ST-SEC01-010-BE-02 | supporting test only | IdempotencyKeyModel, IdempotencyKeyRepository |
| 3 | ST-SEC01-010-BE-01 | TC-SEC01-010-S01; unit file `test_idempotency_service.py` | IdempotencyService |
| 4 | ST-SEC01-010-BE-03 | TC-SEC01-010-S02; unit file `test_unit_of_work_service.py` | UnitOfWorkService, FailAtStepFake |
| 5 | ST-SEC01-010-BE-04 | unit file `test_idempotency_dependency.py` | IdempotencyDependency |
| 6 | ST-SEC01-010-BE-05 | unit file `test_idempotency_dependency.py` | IdempotencyDependency |
| 7 | ST-SEC01-010-BE-07 | supporting test only | (door) |
| 8 | ST-SEC01-010-FE-01 | unit file `ConfirmWithReason.test.tsx` | ConfirmWithReason |

## 5. The sub-tasks

### ST-SEC01-010-BE-01 - IdempotencyService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/database/services/idempotency_service.py` - New<br>`backend/libs/database/services/test_idempotency_service.py` - New (unit test beside the class) |
| Classes and methods | **IdempotencyService**: `begin(scope, key, request_hash)`, `complete(record, response)`, `fail(record)` |
| What to do | 1. Write the unit test file `backend/libs/database/services/test_idempotency_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/database/services/idempotency_service.py`.<br>3. Build what the LLD names: IdempotencyService: `begin(scope, key, request_hash)`, `complete(record, response)`, `fail(record)`.<br>4. Steps of `IdempotencyService.begin` (LLD 6.2): 1. Insert `(tenant, key, request_hash)` if absent (`in_progress`) 2. **control:** Same key and same body: return the stored first result; same key with another body: `ConflictException`; still in progress: `ConflictException` 3. `complete` stores the response; `fail` frees the key so a retry can run; rows expire after 24 hours<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-009-BE-04 (ConflictException) - story 009<br>ST-SEC01-010-BE-02 (IdempotencyKeyRepository) |
| Test first | Unit test beside the class: `backend/libs/database/services/test_idempotency_service.py` (supporting, no TC id; carries US-SEC01-010 and the criterion).<br>`TC-SEC01-010-S01` (AC-SEC-PLT-20) in `backend/tests/security/test_idempotency.py`, `backend/tests/security/test_rollback.py` (card ST-SEC01-010-BE-06) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table (`IdempotencyService.begin`) |
| OWASP | {blue}A04 · AC-SEC-PLT-20 · A repeated action has no second effect (idempotency key) (IdempotencyService.begin){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-20` passes, and `@owasp A04 AC-SEC-PLT-20` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Rollback test: {blue}a case that makes the second write fail and shows the first is undone{/blue} (supporting; runs in `TestRollback` where the story has one)<br>Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue} |


### ST-SEC01-010-BE-02 - IdempotencyKeyModel, IdempotencyKeyRepository

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/database/models/idempotency_key_model.py` - New<br>`backend/libs/database/repositories/idempotency_key/contract.py` - New<br>`backend/libs/database/repositories/idempotency_key/database.py` - New<br>`backend/libs/database/repositories/idempotency_key/__init__.py` - New |
| Classes and methods | **IdempotencyKeyModel**, **IdempotencyKeyRepository**: table `idempotency_keys`; `get(scope, key)`, `insert_if_absent(...)`, `finish(...)`, `purge_expired(before)` |
| What to do | 1. Create `backend/libs/database/models/idempotency_key_model.py`; Create `backend/libs/database/repositories/idempotency_key/contract.py`; Create `backend/libs/database/repositories/idempotency_key/database.py`; Create `backend/libs/database/repositories/idempotency_key/__init__.py`.<br>2. Build what the LLD names: IdempotencyKeyModel, IdempotencyKeyRepository: table `idempotency_keys`; `get(scope, key)`, `insert_if_absent(...)`, `finish(...)`, `purge_expired(before)`.<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-SEC01-010; the story's cases are closed in ST-SEC01-010-BE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue} |


### ST-SEC01-010-BE-03 - UnitOfWorkService, FailAtStepFake

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/database/services/unit_of_work_service.py` - New<br>`backend/libs/database/services/unit_of_work_fakes.py` - New<br>`backend/libs/database/services/test_unit_of_work_service.py` - New (unit test beside the class) |
| Classes and methods | **UnitOfWorkService**, **FailAtStepFake**: `run(scope, steps)` one transaction, rollback on any error; `FailAtStepFake.fail_at(n)` for forced-failure tests |
| What to do | 1. Write the unit test file `backend/libs/database/services/test_unit_of_work_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/database/services/unit_of_work_service.py`; Create `backend/libs/database/services/unit_of_work_fakes.py`.<br>3. Build what the LLD names: UnitOfWorkService, FailAtStepFake: `run(scope, steps)` one transaction, rollback on any error; `FailAtStepFake.fail_at(n)` for forced-failure tests.<br>4. Steps of `UnitOfWorkService.run` (LLD 6.2): 1. Bind the tenant, open one transaction, run the steps in order 2. **control:** Any error rolls back every earlier write and raises the standard error<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-002-BE-06 (TenantContextService) - story 002 |
| Test first | Unit test beside the class: `backend/libs/database/services/test_unit_of_work_service.py` (supporting, no TC id; carries US-SEC01-010 and the criterion).<br>`TC-SEC01-010-S02` (AC-SEC-PLT-24) in `backend/tests/security/test_idempotency.py`, `backend/tests/security/test_rollback.py` (card ST-SEC01-010-BE-06) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table (`UnitOfWorkService.run`) |
| OWASP | {blue}A04 · AC-SEC-PLT-24 · Multi-write actions run in one unit of work and roll back as a whole (UnitOfWorkService.run){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-24` passes, and `@owasp A04 AC-SEC-PLT-24` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Rollback test: {blue}a case that makes the second write fail and shows the first is undone{/blue} (supporting; runs in `TestRollback` where the story has one) |


### ST-SEC01-010-BE-04 - IdempotencyDependency

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/dependencies/idempotency_dependency.py` - New<br>`backend/apps/recognition_api/dependencies/test_idempotency_dependency.py` - New (unit test beside the class) |
| Classes and methods | **IdempotencyDependency**: `__call__(request, scope)` reads `Idempotency-Key`, calls `IdempotencyService.begin` |
| What to do | 1. Write the unit test file `backend/apps/recognition_api/dependencies/test_idempotency_dependency.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/apps/recognition_api/dependencies/idempotency_dependency.py`.<br>3. Build what the LLD names: IdempotencyDependency: `__call__(request, scope)` reads `Idempotency-Key`, calls `IdempotencyService.begin`.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-010-BE-01 (IdempotencyService) |
| Test first | Unit test beside the class: `backend/apps/recognition_api/dependencies/test_idempotency_dependency.py` (supporting, no TC id; carries US-SEC01-010 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 500, network failure, late call; one supporting case each (see ST-SEC01-010-BE-06); {blue}test_<branch> names are Suggested{/blue} |


### ST-SEC01-010-BE-05 - IdempotencyDependency

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/dependencies/idempotency_dependency.py` - New<br>`backend/apps/admin_api/dependencies/test_idempotency_dependency.py` - New (unit test beside the class) |
| Classes and methods | **IdempotencyDependency**: same class name, own file (apps never import each other) |
| What to do | 1. Write the unit test file `backend/apps/admin_api/dependencies/test_idempotency_dependency.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/apps/admin_api/dependencies/idempotency_dependency.py`.<br>3. Build what the LLD names: IdempotencyDependency: same class name, own file (apps never import each other).<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/apps/admin_api/dependencies/test_idempotency_dependency.py` (supporting, no TC id; carries US-SEC01-010 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401, 403, 500, network failure, late call; one supporting case each (see ST-SEC01-010-BE-06); {blue}test_<branch> names are Suggested{/blue} |


### ST-SEC01-010-BE-06 - MultiStepActionRegister, TestIdempotency, TestRollback

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/multi_step_actions_register.py` - New<br>`backend/tests/security/test_idempotency.py` - New<br>`backend/tests/security/test_rollback.py` - New |
| Classes and methods | **MultiStepActionRegister**, **TestIdempotency**, **TestRollback**: `MultiStepActionRegister.add(name, steps)` (each epic registers its multi-write actions); `test_second_request_has_no_second_effect`; `test_forced_failure_at_each_step_undoes_all` |
| What to do | 1. Create `backend/tests/security/multi_step_actions_register.py`, `backend/tests/security/test_idempotency.py`, `backend/tests/security/test_rollback.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-010-S01` (AC-SEC-PLT-20): `test_second_request_has_no_second_effect`<br>`TC-SEC01-010-S02` (AC-SEC-PLT-24): `test_forced_failure_at_each_step_undoes_all`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-010-S01, TC-SEC01-010-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-010-BE-07 - (door)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/database/__init__.py` - Extend (exists in skeleton) |
| Classes and methods | (door): `__all__` lists the database classes above |
| What to do | 1. Open `backend/libs/database/__init__.py`. Replace the empty `__all__` with the public names of the library: `TenantScopedQueryService`, `TenantContextService`, `SafeQueryService`, `IdempotencyService`, `IdempotencyKeyModel`, `IdempotencyKeyRepository`, `UnitOfWorkService`, `FailAtStepFake`. |
| Depends on | ST-SEC01-002-BE-05 (TenantScopedQueryService) - story 002<br>ST-SEC01-002-BE-06 (TenantContextService) - story 002<br>ST-SEC01-006-BE-01 (SafeQueryService) - story 006<br>ST-SEC01-010-BE-01 (IdempotencyService)<br>ST-SEC01-010-BE-02 (IdempotencyKeyModel)<br>ST-SEC01-010-BE-03 (UnitOfWorkService) |
| Test first | No test case of its own. Supporting test (no TC id): {blue}an import check that every name in `__all__` resolves{/blue} that carries US-SEC01-010; the story's cases are closed in ST-SEC01-010-BE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-010-FE-01 - ConfirmWithReason

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/components/console/ConfirmWithReason/ConfirmWithReason.tsx` - New<br>`frontend/src/components/console/ConfirmWithReason/index.ts` - New<br>`frontend/src/components/console/ConfirmWithReason/ConfirmWithReason.test.tsx` - New (unit test beside the class)<br>`frontend/stories/console/ConfirmWithReason.stories.tsx` - New |
| Classes and methods | **ConfirmWithReason**: `onConfirm(reason)`: the reason is required, button disabled while sending (no double submit), sends one `Idempotency-Key` per open dialog |
| What to do | 1. Write the unit test file `frontend/src/components/console/ConfirmWithReason/ConfirmWithReason.test.tsx` first, one test per method named above; run it and see it fail.<br>2. Create `frontend/src/components/console/ConfirmWithReason/ConfirmWithReason.tsx`; Create `frontend/src/components/console/ConfirmWithReason/index.ts`; Create `frontend/stories/console/ConfirmWithReason.stories.tsx`.<br>3. Build what the LLD names: ConfirmWithReason: `onConfirm(reason)`: the reason is required, button disabled while sending (no double submit), sends one `Idempotency-Key` per open dialog.<br>4. Steps of `ConfirmWithReason.onConfirm` (LLD 6.8): 1. **control:** Refuse an empty reason; disable the button while the call runs; one `Idempotency-Key` per open dialog<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-015-FE-01 (ApiClient) - story 015 |
| Test first | Unit test beside the class: `frontend/src/components/console/ConfirmWithReason/ConfirmWithReason.test.tsx` (supporting, no TC id; carries US-SEC01-010 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 steps table (`ConfirmWithReason.onConfirm`) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html and docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state: revoke-confirmation (HF-TEN-12); suspend-dialog, reactivate-dialog, offboard (HF-PLT-04). Test ids: UX-TEN12-revoke-confirmation, UX-PLT04-suspend-dialog, UX-PLT04-reactivate-dialog, UX-PLT04-offboard. This epic has no screen and no UX case (LLD section 10); the screen epic that shows the piece owns the UX test. |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-010-BE-01 | AC-SEC01-010-01 | TC-SEC01-010-S01 | `backend/libs/database/services/idempotency_service.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-010-BE-02 | - | - | `backend/libs/database/models/idempotency_key_model.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-010-BE-03 | AC-SEC01-010-02 | TC-SEC01-010-S02 | `backend/libs/database/services/unit_of_work_service.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-010-BE-04 | - | - | `backend/apps/recognition_api/dependencies/idempotency_dependency.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-010-BE-05 | - | - | `backend/apps/admin_api/dependencies/idempotency_dependency.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-010-BE-06 | AC-SEC01-010-01, AC-SEC01-010-02 | TC-SEC01-010-S01, TC-SEC01-010-S02 | `backend/tests/security/multi_step_actions_register.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-010-BE-07 | - | - | `backend/libs/database/__init__.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-010-FE-01 | - | - | `frontend/src/components/console/ConfirmWithReason/ConfirmWithReason.tsx` | EPIC-SEC-01 LLD 6.8 |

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
| 1 | LLD point 15: Same class name in both apps for the thin middleware and dependencies | {blue}Keep (apps never import each other); the two files stay under 25 lines{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
