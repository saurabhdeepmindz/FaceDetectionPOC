# Sub-tasks US-TEN06-002 Save the tenant's policy values (server)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As the server, store the four values for the tenant exactly once per save, after checking them. This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN06-002 Save the tenant's policy values (server) |
| Epic | EPIC-TEN-06 Match strictness and policy |
| Story type and size | BE (back end), size High |
| Actor and trigger | Tenant Administrator (through the console). The administrator presses Save changes. |
| Built from | `stories.json` (US-TEN06-002); LLD `LLD-EPIC-TEN-06-match-strictness-and-policy-v0.1.md` (6.2 Slice B); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns C-TEN06-02; uses C-TEN06-03, C-TEN06-04 |
| FRD | FR-009.1, FR-009.3 |
| Sub-tasks | 5 (BE-01 to BE-05) |
| Acceptance criteria | 9 (3 functional, 6 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN06-002-<letter><nn>`. J = unit test (pytest), P = API test (pytest); S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN06-002-AC01 | AC-TEN-13-02 | Given a value inside the allowed range, when the administrator saves, then it is saved for the tenant and the reply confirms it; the next check of the tenant reads the new value (see US-TEN06-013). | TC-TEN06-002-J01, TC-TEN06-002-P01 | BE-01, BE-04, BE-05 |
| TEN06-002-AC02 | AC-TEN-13-05 | Given the presence limits (minimum face size, largest head angle), when valid values are saved, then both are saved for the tenant and the presence gate reads them from the same store. | TC-TEN06-002-J02, TC-TEN06-002-P02 | BE-01, BE-05 |
| TEN06-002-AC03 | AC-TEN-13-06 | {blue}Given a live-person pass mark inside its allowed range, when it is saved, then it is stored for the tenant and the live-person check reads it. | TC-TEN06-002-J03, TC-TEN06-002-P03 | BE-01, BE-05 |
| TEN06-002-AC04 | AC-SEC-TEN-13-02 | Given a Viewer, when they call the save of the policy directly on the API (with the button hidden or not), then the server refuses it, the stored values are unchanged and the refusal is recorded. | TC-TEN06-002-S01 (security) | BE-04 |
| TEN06-002-AC05 | AC-SEC-TEN-13-01 | Given a signed-in administrator of tenant A, when they save the policy and put another tenant's identifier or site in the request, then nothing of tenant B changes, the standard error is returned and the attempt is recorded; the tenant is taken from the session. | TC-TEN06-002-S02 (security) | BE-01 |
| TEN06-002-AC06 | AC-SEC-TEN-13-05 | Given a request whose strictness, face size, angle or pass mark is missing, not a number, negative, not finite, out of range or over-long, when it reaches the server (the browser check bypassed), then it is refused with the standard error naming the field and nothing is saved. | TC-TEN06-002-S03 (security) | BE-01 |
| TEN06-002-AC07 | AC-SEC-TEN-13-06 | Given text with quote, comment or markup characters in any field of the request, when it is sent, then it is refused by the type check and never changes a query or is shown as markup. | TC-TEN06-002-S04 (security) | BE-01 |
| TEN06-002-AC08 | AC-SEC-TEN-13-07 | Given Save changes pressed twice or the same request replayed, when the second arrives, then no second change record and no second change of value results. | TC-TEN06-002-S05 (security) | BE-05 |
| TEN06-002-AC09 | AC-SEC-TEN-13-10 | Given any failure of the policy routes, when the server answers, then the body is the standard failure body without stack, query or library names. | TC-TEN06-002-S06 (security) | BE-04 |

Contract checks (C): the LLD test plan counts 3 for this story, named `TC-TEN06-002-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN06-002-BE-04. LLD counts for this story: J 3, P 3, E 0, C 3, S 6.

## 3. What must exist first

This epic reserves no foundation sub-task (story number 000). What every slice stands on is the thin foundation of LLD section 6.0. Each item is built by another epic, so it is not a card here; until it exists the stand-in below is used in the tests.

| Item | Owner | Stand-in until it exists |
|---|---|---|

Cards of other stories of this epic that these cards build on:

| Sub-task | What it is |
|---|---|
| ST-TEN06-001-BE-09 | PolicyAccessDependency (file `backend/apps/admin_api/dependencies/policy_dependency.py`) |

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN06-002-BE-04: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN06-002-BE-04 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN06-002-BE-01 | TC-TEN06-002-J01, TC-TEN06-002-J02, TC-TEN06-002-J03, TC-TEN06-002-P01, TC-TEN06-002-P02, TC-TEN06-002-P03, TC-TEN06-002-S02, TC-TEN06-002-S03, TC-TEN06-002-S04 | `backend/apps/admin_api/schemas/workspace/policy_update_schema.py`: PolicyUpdateSchema |
| 3 | ST-TEN06-002-BE-02 | supporting test beside the file | `backend/apps/admin_api/schemas/workspace/policy_save_response_schema.py`: PolicySaveResponseSchema |
| 4 | ST-TEN06-002-BE-03 | supporting test beside the file | `backend/apps/admin_api/presenters/policy_presenter.py`: PolicyPresenter |
| 5 | ST-TEN06-002-BE-04 | TC-TEN06-002-J01, TC-TEN06-002-P01, TC-TEN06-002-S01, TC-TEN06-002-S06 | `backend/apps/admin_api/routers/workspace/policy_router.py`: policy_router |
| 6 | ST-TEN06-002-BE-05 | TC-TEN06-002-J01, TC-TEN06-002-J02, TC-TEN06-002-J03, TC-TEN06-002-P01, TC-TEN06-002-P02, TC-TEN06-002-P03, TC-TEN06-002-S05 | `backend/libs/policy/services/policy_service.py`: PolicyService |

## 5. The sub-tasks

### ST-TEN06-002-BE-01 PolicyUpdateSchema

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/schemas/workspace/policy_update_schema.py` (New) |
| Classes and methods | PolicyUpdateSchema: `validate_fields` |
| What to do | Create the file named above. Strict model: four required fields, finite numbers, whole numbers where stated, absolute sanity bounds, no extra field (a tenant or site id is refused).<br>Method steps (from the LLD, plain words):<br>1. Four fields required.<br>2. Numbers must be finite, not negative, whole where stated.<br>3. Absolute sanity bound and length of the raw text.<br>4. Unknown field (tenant_id, site_id) is refused.<br>5. Markup or quote characters fail the type check.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | Reuse platform request-schema rules (EPIC-SEC-01) |
| Test first | TC-TEN06-002-J01, TC-TEN06-002-J02, TC-TEN06-002-J03, TC-TEN06-002-P01, TC-TEN06-002-P02, TC-TEN06-002-P03, TC-TEN06-002-S02, TC-TEN06-002-S03, TC-TEN06-002-S04 (file `backend/apps/admin_api/schemas/workspace/test_policy_update_schema.py`); supporting tests without their own id carry story US-TEN06-002 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, steps table `PolicyUpdateSchema.validate_fields` |
| OWASP | A03 · AC-SEC-TEN-13-05 · Every field checked on the server: required, finite number, whole where stated, range, length; browser check bypassed; A03 · AC-SEC-TEN-13-06 · Quote, comment or markup characters refused by the type check, never shown as markup; A01 · AC-SEC-TEN-13-01 · a tenant or site identifier in the body is an unknown field and is refused; the tenant comes from the session only |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN06-002-J01, TC-TEN06-002-J02, TC-TEN06-002-J03, TC-TEN06-002-P01, TC-TEN06-002-P02, TC-TEN06-002-P03, TC-TEN06-002-S02, TC-TEN06-002-S03, TC-TEN06-002-S04 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S02` of `AC-SEC-TEN-13-01`, `S03` of `AC-SEC-TEN-13-05`, `S04` of `AC-SEC-TEN-13-06` passes, and `@owasp A03 AC-SEC-TEN-13-05`, `@owasp A03 AC-SEC-TEN-13-06`, `@owasp A01 AC-SEC-TEN-13-01` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that. |

### ST-TEN06-002-BE-02 PolicySaveResponseSchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/workspace/policy_save_response_schema.py` (New) |
| Classes and methods | PolicySaveResponseSchema: `from_result` |
| What to do | Create the file named above. Reply: policy, changed, changes[], changed_by, changed_at.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-002-BE-04 |
| Test first | no case of its own (file `backend/apps/admin_api/schemas/workspace/test_policy_save_response_schema.py`); supporting tests without their own id carry story US-TEN06-002 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN06-002-BE-03 PolicyPresenter

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/presenters/policy_presenter.py` (Extend) (same file as 001) (method present_save) |
| Classes and methods | PolicyPresenter: `present_save` |
| What to do | Extend the file named above. <br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | ST-TEN06-001-BE-08 (same file, created first) |
| Test first | no case of its own (file `backend/apps/admin_api/presenters/test_policy_presenter.py`); supporting tests without their own id carry story US-TEN06-002 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, file table row (no steps table for this method) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-TEN06-002-BE-04 policy_router

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/workspace/policy_router.py` (Extend) (same file as 001) (method put_policy) |
| Classes and methods | policy_router: `put_policy` |
| What to do | Extend the file named above. Reads the `Idempotency-Key` header; one service call.<br>Method steps (from the LLD, plain words):<br>1. Guard `PolicyAccessDependency.write` (refuse Viewer and platform users; tenant from session).<br>2. Schema `PolicyUpdateSchema` (refuse bad shape, extra fields).<br>3. Read header `Idempotency-Key` (refuse if missing).<br>4. One call `PolicyService.save`.<br>5. `PolicyPresenter.present_save`.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7).<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | ST-TEN06-001-BE-10 (same file, created first); ST-TEN06-001-BE-09 (PolicyAccessDependency.write); ST-TEN06-002-BE-01 (PolicyUpdateSchema); ST-TEN06-001-BE-06 (PolicyService.save) |
| Test first | All cases: TC-TEN06-002-J01, TC-TEN06-002-P01, TC-TEN06-002-J02, TC-TEN06-002-P02, TC-TEN06-002-J03, TC-TEN06-002-P03, TC-TEN06-002-S01, TC-TEN06-002-S02, TC-TEN06-002-S03, TC-TEN06-002-S04, TC-TEN06-002-S05, TC-TEN06-002-S06; contract checks TC-TEN06-002-C01 to C03. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `backend/tests/e2e/`, security cases (S) in `backend/tests/security/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, steps table `policy_router.put_policy` |
| OWASP | A01 · AC-SEC-TEN-13-02 · the save route depends on PolicyAccessDependency.write (ST-TEN06-001-BE-09): a Viewer is refused, nothing is stored, the refusal is recorded; A05 · AC-SEC-TEN-13-10 · any failure of the save route leaves through the standard failure body of EPIC-SEC-01 |
| Prevention checks | Identifiers in the path: none (the tenant comes from the session; a tenant or site id in path, query or body is refused); the route is added to the hostile-input sweep and to the company-scope manifest. Other prevention rows: not applicable to this card. |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S01` of `AC-SEC-TEN-13-02`, `S06` of `AC-SEC-TEN-13-10` passes, and `@owasp A01 AC-SEC-TEN-13-02`, `@owasp A05 AC-SEC-TEN-13-10` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that; the results are saved under `test-results/`. |

### ST-TEN06-002-BE-05 PolicyService

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/policy/services/policy_service.py` (Extend) (same file as 001) (method save) |
| Classes and methods | PolicyService: `save`, `_check_ranges`, `_store` |
| What to do | Extend the file named above. Orchestrates; each helper under 30 lines.<br>Method steps (from the LLD, plain words):<br>1. `_idempotent_lookup`: if the key was seen, return the first result (repeat-protection helper).<br>2. Read stored values.<br>3. `_check_ranges`: range now current from `LimitsRangePort`, never from the request; `PlatformLimitsPolicy.check`; on violation write a refusal record and raise `ValueOutOfRangeException`.<br>4. `PolicyChangeService.diff`; if empty return `changed=false`, write nothing.<br>5. `_store`: in one unit of work upsert the row and write the records; roll both back on failure.<br>6. `PolicyReaderService.invalidate(tenant_id)`.<br>7. Return result.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | ST-TEN06-001-BE-06 (same file, created first); ST-TEN06-001-BE-03 (PolicyValueRepository); ST-TEN06-003-BE-01 (LimitsRangePort); ST-TEN06-003-BE-05 (PlatformLimitsPolicy); ST-TEN06-004-BE-01 (PolicyChangeService); ST-TEN06-013-IN-03 (PolicyReaderService); Reuse repeat-protection and unit-of-work helpers (EPIC-SEC-01) |
| Test first | TC-TEN06-002-J01, TC-TEN06-002-J02, TC-TEN06-002-J03, TC-TEN06-002-P01, TC-TEN06-002-P02, TC-TEN06-002-P03, TC-TEN06-002-S05 (file `backend/libs/policy/services/test_policy_service.py`); supporting tests without their own id carry story US-TEN06-002 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, steps table `PolicyService.save` |
| OWASP | A04 · AC-SEC-TEN-13-07 · Save pressed twice or replayed: one change and one record (Idempotency-Key) |
| Prevention checks | Rollback test: `test_save_rolled_back_when_record_fails` makes the second write fail and shows the first is undone (value row and change records); supporting test carrying story US-TEN06-002. Other prevention rows: not applicable to this card. |
| Done when | tests TC-TEN06-002-J01, TC-TEN06-002-J02, TC-TEN06-002-J03, TC-TEN06-002-P01, TC-TEN06-002-P02, TC-TEN06-002-P03, TC-TEN06-002-S05 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S05` of `AC-SEC-TEN-13-07` passes, and `@owasp A04 AC-SEC-TEN-13-07` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN06-002-BE-01 | TEN06-002-AC01, TEN06-002-AC02, TEN06-002-AC03, TEN06-002-AC05, TEN06-002-AC06, TEN06-002-AC07 | TC-TEN06-002-J01, TC-TEN06-002-J02, TC-TEN06-002-J03, TC-TEN06-002-P01, TC-TEN06-002-P02, TC-TEN06-002-P03, TC-TEN06-002-S02, TC-TEN06-002-S03, TC-TEN06-002-S04 | `backend/apps/admin_api/schemas/workspace/policy_update_schema.py` | 6.2 Slice B |
| ST-TEN06-002-BE-02 | - | - | `backend/apps/admin_api/schemas/workspace/policy_save_response_schema.py` | 6.2 Slice B |
| ST-TEN06-002-BE-03 | - | - | `backend/apps/admin_api/presenters/policy_presenter.py` | 6.2 Slice B |
| ST-TEN06-002-BE-04 | TEN06-002-AC01, TEN06-002-AC04, TEN06-002-AC09 | TC-TEN06-002-J01, TC-TEN06-002-P01, TC-TEN06-002-S01, TC-TEN06-002-S06 | `backend/apps/admin_api/routers/workspace/policy_router.py` | 6.2 Slice B |
| ST-TEN06-002-BE-05 | TEN06-002-AC01, TEN06-002-AC02, TEN06-002-AC03, TEN06-002-AC08 | TC-TEN06-002-J01, TC-TEN06-002-J02, TC-TEN06-002-J03, TC-TEN06-002-P01, TC-TEN06-002-P02, TC-TEN06-002-P03, TC-TEN06-002-S05 | `backend/libs/policy/services/policy_service.py` | 6.2 Slice B |

## 7. Rules for the developer

- Start each card from the copied pseudo-code of the LLD steps table named in the card (pass 2 files, when they exist); until then build from the numbered steps in the card.
- Test first: write the cases of section 2 from the test-pack card, see them fail, then write the code.
- Update the LLD with the code in the same change (class, method and file names must match).
- Status values of a class: pseudo -> elaborated -> built. A control class is not built until its security test passes.
- No secret, key, password or token in a log, an audit entry, an error body or a test report.
- Reuse the platform classes named in the cards (EPIC-SEC-01); never write a second copy. Stand-ins are used only in tests and local wiring.
- One owner per class and route: where this document and the LLD differ, the decision register applies.

## 8. Open points

| No. | Open point | Suggested answer | Decision made |
|---|---|---|---|
| B1 | Range fields are not on PLT-06 | Add lowest and highest of the four values to PLT-06 and EPIC-PLT-02; until then `DefaultRangeService` serves fixed ranges | Open |
| B3 | Units and ranges (pixels or percent, one angle or three, pass mark 0.85 or 0.58) | Keep pixels and one angle on the screen; store the HLD columns too; state the three ranges | Open |
| P-1 | Pseudo-code (pass 2 of the LLD) does not exist yet | Cards point to the LLD steps tables; add the pseudo-code file path to each card when pass 2 is accepted. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of the story, written from the LLD v0.1 and the decision register. | Deepmindz |
