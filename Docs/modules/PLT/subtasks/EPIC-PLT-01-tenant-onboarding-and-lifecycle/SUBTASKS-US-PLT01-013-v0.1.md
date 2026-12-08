# Sub-tasks US-PLT01-013 Suspended tenant's administrators read but cannot change; first administrator completes the invitation (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT01-013. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT01-013 - Suspended tenant's administrators read but cannot change; first administrator completes the invitation (INT) |
| Epic | EPIC-PLT-01 Tenant onboarding and lifecycle |
| Built from | LLD `LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 2: 013-IN-01 to 013-IN-02 |
| Acceptance criteria | 2 (0 security) |
| Contracts used | none |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT01-013-<letter><nn>`. J: unit test beside the code (Vitest); P: pytest API or chain test in `backend/tests/api`; E: journey (Playwright or the chain test of the same card); S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Chain test (P) | Journey test (E) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT01-013-01 | AC-PLT-04-04 | Given a Suspended tenant, when the administrators of that tenant sign in, then they can sign in, see a Suspended banner and read everything, and nothing can be changed (decision P-D4). | TC-PLT01-013-P01 | TC-PLT01-013-E01 | ST-PLT01-013-IN-01, ST-PLT01-013-IN-02; tests in ST-PLT01-013-IN-01 |
| AC-US-PLT01-013-02 | AC-PLT-05-07 | Given the invitation, when the first administrator opens it, then they set a password and register the second factor (EPIC-LGN-01) and then reach the tenant console of their own tenant. | TC-PLT01-013-P02 | TC-PLT01-013-E02 | ST-PLT01-013-IN-01; tests in ST-PLT01-013-IN-01 |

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
| 1 | ST-PLT01-013-IN-01 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT01-013-IN-02 | TC-PLT01-013-P01, TC-PLT01-013-E01 | test_suspended_tenant_writes_refused_on_existing_routes |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT01-013-IN-01 tenant-lifecycle-chain.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/tenant-lifecycle-chain.spec.ts` - New [not on disk yet] |
| Classes and methods | create, accept invitation, suspend, banner and read-only, reactivate |
| What to do | 1. Create `frontend/tests/e2e/tenant-lifecycle-chain.spec.ts` with the tests: create, accept invitation, suspend, banner and read-only, reactivate. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds create, accept invitation, suspend, banner and read-only, reactivate. Test cases of the story: TC-PLT01-013-P01, TC-PLT01-013-E01, TC-PLT01-013-P02, TC-PLT01-013-E02. Each is written first as a placeholder from the Given / When / Then of section 2; this story has no security case of its own. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

### ST-PLT01-013-IN-02 test_suspended_writes_api.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/api/test_suspended_writes_api.py` - New [not on disk yet] |
| Classes and methods | test_suspended_tenant_writes_refused_on_existing_routes |
| What to do | 1. Create `backend/tests/api/test_suspended_writes_api.py` with the tests: test_suspended_tenant_writes_refused_on_existing_routes. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Supporting test card of the story (the closing card is ST-PLT01-013-IN-01). Cases it holds: test_suspended_tenant_writes_refused_on_existing_routes. Criteria it proves: TC-PLT01-013-P01, TC-PLT01-013-E01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S9 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT01-013-IN-01 | AC-US-PLT01-013-01, AC-US-PLT01-013-02 | TC-PLT01-013-P01, TC-PLT01-013-E01, TC-PLT01-013-P02, TC-PLT01-013-E02 | `frontend/tests/e2e/tenant-lifecycle-chain.spec.ts` | LLD S9 |
| ST-PLT01-013-IN-02 | AC-US-PLT01-013-01 | TC-PLT01-013-P01, TC-PLT01-013-E01 | `backend/tests/api/test_suspended_writes_api.py` | LLD S9 |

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
| 1 | TBD-PLT01-09: Write refusal for a suspended tenant's administrators | {blue}`TenantStatusService.require_writable`{/blue} |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
