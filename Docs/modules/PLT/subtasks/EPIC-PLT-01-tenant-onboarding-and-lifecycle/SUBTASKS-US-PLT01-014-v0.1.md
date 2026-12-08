# Sub-tasks US-PLT01-014 Tenant separation test pack for a newly created tenant (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT01-014. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT01-014 - Tenant separation test pack for a newly created tenant (INT) |
| Epic | EPIC-PLT-01 Tenant onboarding and lifecycle |
| Built from | LLD `LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 3: 014-IN-01 to 014-IN-03 |
| Acceptance criteria | 3 (2 security) |
| Contracts used | none |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT01-014-<letter><nn>`. J: unit test beside the code (Vitest); P: pytest API or chain test in `backend/tests/api`; E: journey (Playwright or the chain test of the same card); S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Chain test (P) | Journey test (E) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT01-014-01 | AC-PLT-05-08 | Given two tenants A and B, when the first administrator of B uses the console or when a request with a key of B names tenant A in its body, then only B's data is seen or used; A's employees, templates, logs and keys are not reachable. | TC-PLT01-014-P01 | TC-PLT01-014-E01 | ST-PLT01-014-IN-02; tests in ST-PLT01-014-IN-03 |
| AC-US-PLT01-014-02 | AC-SEC-PLT-05-09 | Given a user of tenant B, when they call any route with the identifier of tenant A, change an identifier in a request, or name tenant A in a body, then nothing of A is returned or changed and the attempt is logged; the tenant is taken from the credential only. | TC-PLT01-014-S01 (security suite) | - | ST-PLT01-014-IN-01; tests in ST-PLT01-014-IN-03 |
| AC-US-PLT01-014-03 | AC-SEC-PLT-05-11 | {blue}Given the tenant identifier shown on the result page, when someone knows it, then it gives no access: access still needs a key or a signed-in user of that tenant.{/blue} | TC-PLT01-014-S02 (security suite) | - | ST-PLT01-014-IN-01; tests in ST-PLT01-014-IN-03 |

## 3. What must exist first

Foundation and stand-ins from LLD section 6.0 that this story's tests depend on. This epic reserves no foundation sub-task (no `ST-PLT01-000-..` ids); each item is built by the owner shown or replaced by the stand-in.

An end-to-end story also needs the build of the other stories of the epic (LLD section 9, steps 1 to 7) or the stand-ins of LLD section 8.1; it adds no product code.

| Foundation item | Owner | Stand-in until it exists |
|---|---|---|
| Standard failure body, exception handler, AuditService, IdempotencyGuard, UnitOfWork, KeyCacheService, TenantScopeService | EPIC-SEC-01 | In-memory fakes in `tests/` only |

## 4. Work order (test first)

The test-pack card goes first; every other card starts by turning its own cases from that card into real tests, then writes the code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-PLT01-014-IN-03 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT01-014-IN-01 | TC-PLT01-014-S01, TC-PLT01-014-S02 | TenantScopeService.resolve_tenant |
| 3 | ST-PLT01-014-IN-02 | TC-PLT01-014-P01, TC-PLT01-014-E01 | test_b_cannot_reach_a_by_path, test_body_tenant_ignored, test_attempt_logged ... |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT01-014-IN-01 TenantScopeService: resolve_tenant

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/access/services/tenant_scope_service.py` - Reuse (EPIC-SEC-01) - call and test |
| Classes and methods | TenantScopeService: resolve_tenant (tenant from the credential only) |
| What to do | 1. Do not rebuild TenantScopeService: it is made by EPIC-SEC-01. This card uses TenantScopeService.resolve_tenant in the code of this story and tests only the behaviour this story needs (the call, its result, its failure).<br>2. If EPIC-SEC-01 has not built it yet, use the in-memory fake of `tests/` named in LLD section 6.0; no product stand-in.<br>3. LLD note: tenant from the credential only. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-014-S01, TC-PLT01-014-S02. Closing card: ST-PLT01-014-IN-03. Behaviour test of the call only (no TC id of its own). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| OWASP | A01 · AC-SEC-PLT-05-09 · A user of tenant B cannot read or change anything of tenant A by path, body or changed identifier; the attempt is logged; the tenant comes from the credential only<br>A01 · AC-SEC-PLT-05-11 · Knowing a tenant identifier gives no access; a key or a signed-in user of that tenant is still needed |
| Done when | the behaviour test passes through the real class (or the named fake) and nothing is rebuilt here; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-014-S01` of `AC-SEC-PLT-05-09` passes, and `@owasp A01 AC-SEC-PLT-05-09` is in the class block of the pseudo-code; the security test `TC-PLT01-014-S02` of `AC-SEC-PLT-05-11` passes, and `@owasp A01 AC-SEC-PLT-05-11` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-014-IN-02 test_tenant_boundary_create.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_tenant_boundary_create.py` - New [not on disk yet] |
| Classes and methods | test_b_cannot_reach_a_by_path, test_body_tenant_ignored, test_attempt_logged, test_tenant_id_gives_no_access |
| What to do | 1. Create `backend/tests/security/test_tenant_boundary_create.py` with the tests: test_b_cannot_reach_a_by_path, test_body_tenant_ignored, test_attempt_logged, test_tenant_id_gives_no_access. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built.<br>2. Add the case of DR-20: a platform session is refused on a tenant-scope route. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Supporting test card of the story (the closing card is ST-PLT01-014-IN-03). Cases it holds: test_b_cannot_reach_a_by_path, test_body_tenant_ignored, test_attempt_logged, test_tenant_id_gives_no_access. Criteria it proves: TC-PLT01-014-P01, TC-PLT01-014-E01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

### ST-PLT01-014-IN-03 test_tenant_controls.py

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/tests/security/test_tenant_controls.py` - New [not on disk yet] |
| Classes and methods | one test per AC-SEC-PLT-04-nn and AC-SEC-PLT-05-nn (see section 10) |
| What to do | 1. Create `backend/tests/security/test_tenant_controls.py` with the tests: one test per AC-SEC-PLT-04-nn and AC-SEC-PLT-05-nn. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built.<br>2. LLD note: see section 10. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds one test per AC-SEC-PLT-04-nn and AC-SEC-PLT-05-nn (see section 10). Test cases of the story: TC-PLT01-014-S01, TC-PLT01-014-S02, TC-PLT01-014-P01, TC-PLT01-014-E01. Each is written first as a placeholder from the Given / When / Then of section 2; the S cases run in the security suite and save under `test-results/security/`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT01-014-IN-01 | AC-US-PLT01-014-02, AC-US-PLT01-014-03 | TC-PLT01-014-S01, TC-PLT01-014-S02 | `backend/libs/access/services/tenant_scope_service.py` | LLD S9 |
| ST-PLT01-014-IN-02 | AC-US-PLT01-014-01 | TC-PLT01-014-P01, TC-PLT01-014-E01 | `backend/tests/security/test_tenant_boundary_create.py` | LLD S9 |
| ST-PLT01-014-IN-03 | - | - | `backend/tests/security/test_tenant_controls.py` | LLD S9 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists the card names the file. Until then the card's steps are the plan.
- Test first: write the cases of the card's Test first row before the code. The test-pack card closes the story's tests.
- Update the LLD with the code; `@status` moves pseudo -> elaborated -> built, and a class with an OWASP row is not marked built before its security test passes and `@owasp` is in the class block.
- Reuse the platform classes named on the cards (`Reuse <class> (EPIC-...)`); never build a copy (DR-01).
- Files stay under 250 lines a class and 30 lines a method. No secrets, passwords, links or e-mail addresses in logs.
- Wording: secure coding baseline; the OWASP codes are an internal tag, not a compliance claim.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | TBD-PLT01-17: Tests of FR-001.3 sit in other epics | {blue}Pack 014 here; cross-tests in EPIC-SEC-01 and API-08{/blue} |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
