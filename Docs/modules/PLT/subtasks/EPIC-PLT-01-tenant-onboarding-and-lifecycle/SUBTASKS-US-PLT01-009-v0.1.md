# Sub-tasks US-PLT01-009 Platform administrator offboards a tenant by typing the tenant code (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT01-009. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT01-009 - Platform administrator offboards a tenant by typing the tenant code (FE) |
| Epic | EPIC-PLT-01 Tenant onboarding and lifecycle |
| Built from | LLD `LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 6: 009-FE-01 to 009-FE-06 |
| Acceptance criteria | 5 (2 security) |
| Contracts used | C-PLT01-05 |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT01-009-<letter><nn>`. J: unit test beside the code (Vitest); E: Playwright journey in `frontend/tests/e2e`; S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Unit test (J) | Journey test (E) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT01-009-01 | AC-PLT-04-07 | Given the Offboard dialog, when it opens, then it says the action cannot be undone, that face templates and API keys are deleted and that the usage record is kept for the agreed period, and it asks for the reason and for the tenant code to be typed. | TC-PLT01-009-J01 | TC-PLT01-009-E01 | ST-PLT01-009-FE-01; tests in ST-PLT01-009-FE-05 |
| AC-US-PLT01-009-02 | AC-PLT-04-08 | Given the Offboard dialog, when the reason is given and the typed code equals the tenant code and the administrator confirms, then the row shows 'Data deleted' and offers no action. | TC-PLT01-009-J02 | TC-PLT01-009-E02 | ST-PLT01-009-FE-01, ST-PLT01-009-FE-03, ST-PLT01-009-FE-04; tests in ST-PLT01-009-FE-05 |
| AC-US-PLT01-009-03 | AC-PLT-04-09 | Given the Offboard dialog, when it is cancelled or the typed code does not match, then nothing is deleted and the status does not change (workflow W2). | TC-PLT01-009-J03 | TC-PLT01-009-E03 | ST-PLT01-009-FE-01, ST-PLT01-009-FE-02; tests in ST-PLT01-009-FE-05 |
| AC-US-PLT01-009-04 | AC-SEC-PLT-04-04 | Given the Offboard dialog, when the reason is empty or the typed code does not equal the tenant code, then the confirm button stays off and, if a call is sent anyway, the server's refusal is shown and nothing is deleted. | TC-PLT01-009-S01 (security suite) | - | ST-PLT01-009-FE-01, ST-PLT01-009-FE-02; tests in ST-PLT01-009-FE-05 |
| AC-US-PLT01-009-05 | AC-SEC-PLT-04-05 | Given an offboarding in which one step fails, when the failure happens, then the dialog shows the standard error, the status is not changed and the row shows no 'Data deleted'. | TC-PLT01-009-S02 (security suite) | - | ST-PLT01-009-FE-01; tests in ST-PLT01-009-FE-05 |

UX tests of this story (one per HF state, card ST-PLT01-009-FE-06): UX-PLT-04-offboard-confirmation.

## 3. What must exist first

Foundation and stand-ins from LLD section 6.0 that this story's tests depend on. This epic reserves no foundation sub-task (no `ST-PLT01-000-..` ids); each item is built by the owner shown or replaced by the stand-in.

| Foundation item | Owner | Stand-in until it exists |
|---|---|---|
| Console shell `PlatformShell` (side menu, top bar, crumbs), breadcrumb 'Platform Overview / Tenant List and Status' | EPIC-PLT-03 | Minimal placeholder shell |
| Ported HF stylesheet `frontend/src/styles/hf-tokens.css`, `hf-ui.css` (blocks used here: card, field, input, select, btn, badge, alert, modal, scrim, toolbar, tbl, toasts) | EPIC-LGN-01 (first front-end epic) | Copy from `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/assets/` |
| `ui` Card, Alert, Button, Input; `lib/api-client.ts`; session store with the role | EPIC-LGN-01 | Plain markup with the HF classes |

## 4. Work order (test first)

The test-pack card goes first; every other card starts by turning its own cases from that card into real tests, then writes the code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-PLT01-009-FE-05 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT01-009-FE-02 | TC-PLT01-009-J03, TC-PLT01-009-E03, TC-PLT01-009-S01 | offboardConfirmSchema.parse |
| 3 | ST-PLT01-009-FE-04 | TC-PLT01-009-J02, TC-PLT01-009-E02 | tenantsService.offboardTenant |
| 4 | ST-PLT01-009-FE-03 | TC-PLT01-009-J02, TC-PLT01-009-E02 | useTenantStatusChange.offboard |
| 5 | ST-PLT01-009-FE-01 | TC-PLT01-009-J01, TC-PLT01-009-E01, TC-PLT01-009-J02, TC-PLT01-009-E02, TC-PLT01-009-J03, TC-PLT01-009-E03, TC-PLT01-009-S01, TC-PLT01-009-S02 | ConfirmOffboardDialog.render, ConfirmOffboardDialog.canConfirm, ConfirmOffboardDialog.onConfirm |
| 6 | ST-PLT01-009-FE-06 | unit test beside the code | UX-PLT-04-offboard-confirmation |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT01-009-FE-01 ConfirmOffboardDialog: render, canConfirm, onConfirm

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/components/ConfirmOffboardDialog/ConfirmOffboardDialog.tsx` - New (named in structure) [not on disk yet] |
| Classes and methods | ConfirmOffboardDialog: render, canConfirm, onConfirm |
| What to do | 1. Create the component `frontend/src/features/tenants/components/ConfirmOffboardDialog/ConfirmOffboardDialog.tsx`: ConfirmOffboardDialog.render, ConfirmOffboardDialog.canConfirm, ConfirmOffboardDialog.onConfirm. Build it from the HF markup and classes of the HF reference row; text is escaped, no raw HTML.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S8, steps of Front-end handling of the HF states, step 3: Offboard: button stays off until the reason is given and the typed code equals the code shown; the server checks again. |
| Depends on | ST-PLT01-009-FE-02 (offboardConfirmSchema) |
| Test first | Write first, in the closing card's file: TC-PLT01-009-J01, TC-PLT01-009-E01, TC-PLT01-009-J02, TC-PLT01-009-E02, TC-PLT01-009-J03, TC-PLT01-009-E03, TC-PLT01-009-S01, TC-PLT01-009-S02. Closing card: ST-PLT01-009-FE-05. Own unit test beside the code: `frontend/src/features/tenants/components/ConfirmOffboardDialog/ConfirmOffboardDialog.test.tsx` (no TC id of its own; it carries story US-PLT01-009 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8, table 'Steps: Front-end handling of the HF states (stories 007 to 011)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A04 · AC-SEC-PLT-04-04 · The dialog keeps the confirm button off until reason and code are right<br>A04 · AC-SEC-PLT-04-05 · The dialog shows the standard error and no Data deleted mark when a step fails |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) offboard-confirmation. Draws the HF block(s): modal with the cannot-be-undone text, the reason field and the typed tenant code field; proof: UX-PLT-04-offboard-confirmation in ST-PLT01-009-FE-06. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-009-S01` of `AC-SEC-PLT-04-04` passes, and `@owasp A04 AC-SEC-PLT-04-04` is in the class block of the pseudo-code; the security test `TC-PLT01-009-S02` of `AC-SEC-PLT-04-05` passes, and `@owasp A04 AC-SEC-PLT-04-05` is in the class block of the pseudo-code; the UX test of its states passes (or an accepted difference is recorded in section 8). |
| Prevention checks | Credential question: the dialog carries a typed tenant code; the markup test checks that it is sent as a POST body and never put in an address (test in ST-PLT01-009-FE-05). Others: not applicable. |

### ST-PLT01-009-FE-02 offboardConfirmSchema: parse

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/schemas/offboardConfirmSchema.ts` - New [not on disk yet] |
| Classes and methods | offboardConfirmSchema: parse |
| What to do | 1. Create `frontend/src/features/tenants/schemas/offboardConfirmSchema.ts`: offboardConfirmSchema.parse. The same rules as the server; the server message still wins under the field.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S8, steps of Front-end handling of the HF states, step 3: Offboard: button stays off until the reason is given and the typed code equals the code shown; the server checks again. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-009-J03, TC-PLT01-009-E03, TC-PLT01-009-S01. Closing card: ST-PLT01-009-FE-05. Own unit test beside the code: `frontend/src/features/tenants/schemas/offboardConfirmSchema.test.ts` (no TC id of its own; it carries story US-PLT01-009 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8, table 'Steps: Front-end handling of the HF states (stories 007 to 011)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A04 · AC-SEC-PLT-04-04 · offboardConfirmSchema.parse keeps the confirm button off until reason and typed code are right (the server checks again) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) offboard-confirmation. No block of its own (feschema); it feeds the screen, which ST-PLT01-009-FE-06 proves with UX-PLT-04-offboard-confirmation. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-009-S01` of `AC-SEC-PLT-04-04` passes, and `@owasp A04 AC-SEC-PLT-04-04` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-009-FE-03 useTenantStatusChange: offboard

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/hooks/useTenantStatusChange.ts` - Extend (same file) [made by an earlier sub-task; not on disk yet] |
| Classes and methods | useTenantStatusChange: offboard |
| What to do | 1. Extend `frontend/src/features/tenants/hooks/useTenantStatusChange.ts`: useTenantStatusChange.offboard. Server data goes through this hook and the one service file (F8). |
| Depends on | ST-PLT01-009-FE-04 (tenantsService); ST-PLT01-008-FE-07 (creates the same file) |
| Test first | Write first, in the closing card's file: TC-PLT01-009-J02, TC-PLT01-009-E02. Closing card: ST-PLT01-009-FE-05. Own unit test beside the code: `frontend/src/features/tenants/hooks/useTenantStatusChange.test.ts` (no TC id of its own; it carries story US-PLT01-009 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) offboard-confirmation. No block of its own (hook); it feeds the screen, which ST-PLT01-009-FE-06 proves with UX-PLT-04-offboard-confirmation. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-009-FE-04 tenantsService: offboardTenant

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/services/tenants.service.ts` - Extend (same file) [made by an earlier sub-task; not on disk yet] |
| Classes and methods | tenantsService: offboardTenant |
| What to do | 1. Extend `frontend/src/features/tenants/services/tenants.service.ts`: tenantsService.offboardTenant. One call per function through the shared api-client; the Idempotency-Key header where the contract asks for it. |
| Depends on | ST-PLT01-007-FE-13 (creates the same file) |
| Test first | Write first, in the closing card's file: TC-PLT01-009-J02, TC-PLT01-009-E02. Closing card: ST-PLT01-009-FE-05. Own unit test beside the code: `frontend/src/features/tenants/services/tenants.service.test.ts` (no TC id of its own; it carries story US-PLT01-009 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) offboard-confirmation. No block of its own (feservice); it feeds the screen, which ST-PLT01-009-FE-06 proves with UX-PLT-04-offboard-confirmation. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-009-FE-05 tenant-offboard.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/tenant-offboard.spec.ts` - New [not on disk yet] |
| Classes and methods | code mismatch keeps button off, cancel deletes nothing, success shows Data deleted, failure shows standard error |
| What to do | 1. Create `frontend/tests/e2e/tenant-offboard.spec.ts` with the tests: code mismatch keeps button off, cancel deletes nothing, success shows Data deleted, failure shows standard error. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds code mismatch keeps button off, cancel deletes nothing, success shows Data deleted, failure shows standard error. Test cases of the story: TC-PLT01-009-S01, TC-PLT01-009-S02, TC-PLT01-009-J01, TC-PLT01-009-E01, TC-PLT01-009-J02, TC-PLT01-009-E02, TC-PLT01-009-J03, TC-PLT01-009-E03. Each is written first as a placeholder from the Given / When / Then of section 2; the S cases run in the security suite and save under `test-results/security/`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) offboard-confirmation. The e2e spec drives the states; their UX test ids (UX-PLT-04-offboard-confirmation) belong to ST-PLT01-009-FE-06. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

### ST-PLT01-009-FE-06 tenant-offboard.ux.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/ux/tenant-offboard.ux.spec.ts` - New [not on disk yet] |
| Classes and methods | UX-PLT-04-offboard-confirmation |
| What to do | 1. Create `frontend/tests/ux/tenant-offboard.ux.spec.ts` with the tests: UX-PLT-04-offboard-confirmation. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Supporting test card of the story (the closing card is ST-PLT01-009-FE-05). Cases it holds: UX-PLT-04-offboard-confirmation. It proves the UX ids against the HF page; the criteria are proved by the closing card. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) offboard-confirmation. This card owns the UX spec: UX-PLT-04-offboard-confirmation (and the View-only variant of a main state where the LLD names one). Compare computed style and box with the HF page; an accepted difference is written in section 8. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT01-009-FE-01 | AC-US-PLT01-009-01, AC-US-PLT01-009-02, AC-US-PLT01-009-03, AC-US-PLT01-009-04, AC-US-PLT01-009-05 | TC-PLT01-009-J01, TC-PLT01-009-E01, TC-PLT01-009-J02, TC-PLT01-009-E02, TC-PLT01-009-J03, TC-PLT01-009-E03, TC-PLT01-009-S01, TC-PLT01-009-S02 | `frontend/src/features/tenants/components/ConfirmOffboardDialog/ConfirmOffboardDialog.tsx` | LLD S7 |
| ST-PLT01-009-FE-02 | AC-US-PLT01-009-03, AC-US-PLT01-009-04 | TC-PLT01-009-J03, TC-PLT01-009-E03, TC-PLT01-009-S01 | `frontend/src/features/tenants/schemas/offboardConfirmSchema.ts` | LLD S7 |
| ST-PLT01-009-FE-03 | AC-US-PLT01-009-02 | TC-PLT01-009-J02, TC-PLT01-009-E02 | `frontend/src/features/tenants/hooks/useTenantStatusChange.ts` | LLD S7 |
| ST-PLT01-009-FE-04 | AC-US-PLT01-009-02 | TC-PLT01-009-J02, TC-PLT01-009-E02 | `frontend/src/features/tenants/services/tenants.service.ts` | LLD S7 |
| ST-PLT01-009-FE-05 | - | - | `frontend/tests/e2e/tenant-offboard.spec.ts` | LLD S7 |
| ST-PLT01-009-FE-06 | - | - | `frontend/tests/ux/tenant-offboard.ux.spec.ts` | LLD S7 |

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
| 1 | TBD-PLT01-01: Retention and what is deleted at offboarding; delete-all call of other epics | {blue}`TenantDataRemovalPort`; `usage_retention_months` = 12 setting{/blue} |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
