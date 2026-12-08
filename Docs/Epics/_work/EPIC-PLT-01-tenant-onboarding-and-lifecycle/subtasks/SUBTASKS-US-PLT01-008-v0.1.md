# Sub-tasks US-PLT01-008 Platform administrator suspends or reactivates a tenant in a reason dialog (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT01-008. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT01-008 - Platform administrator suspends or reactivates a tenant in a reason dialog (FE) |
| Epic | EPIC-PLT-01 Tenant onboarding and lifecycle |
| Built from | LLD `LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 11: 008-FE-01 to 008-FE-11 |
| Acceptance criteria | 4 (1 security) |
| Contracts used | C-PLT01-03, C-PLT01-04 |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT01-008-<letter><nn>`. J: unit test beside the code (Vitest); E: Playwright journey in `frontend/tests/e2e`; S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Unit test (J) | Journey test (E) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT01-008-01 | AC-PLT-04-03 | Given an Active tenant, when the Super Administrator chooses Suspend, gives a reason and confirms, then the status becomes Suspended and the row shows it; the dialog said that its API calls stop at once and nothing is deleted. | TC-PLT01-008-J01 | TC-PLT01-008-E01 | ST-PLT01-008-FE-01, ST-PLT01-008-FE-03, ST-PLT01-008-FE-05, ST-PLT01-008-FE-07, ST-PLT01-008-FE-09; tests in ST-PLT01-008-FE-10 |
| AC-US-PLT01-008-02 | AC-PLT-04-05 | Given a Suspended tenant, when the Super Administrator chooses Reactivate, gives a reason and confirms, then the status becomes Active. | TC-PLT01-008-J02 | TC-PLT01-008-E02 | ST-PLT01-008-FE-01, ST-PLT01-008-FE-07, ST-PLT01-008-FE-09; tests in ST-PLT01-008-FE-10 |
| AC-US-PLT01-008-03 | AC-PLT-04-06 | Given any Suspend, Reactivate or Offboard dialog, when the reason is empty and the action is confirmed, then the dialog stays open, marks the reason as required and nothing changes. | TC-PLT01-008-J03 | TC-PLT01-008-E03 | ST-PLT01-008-FE-02, ST-PLT01-008-FE-04, ST-PLT01-008-FE-06; tests in ST-PLT01-008-FE-10 |
| AC-US-PLT01-008-04 | AC-SEC-PLT-04-03 | Given a suspend sent twice (double click, retry), when the second click arrives, then the dialog sends only one request, so there is one status change and one record. | TC-PLT01-008-S01 (security suite) | - | ST-PLT01-008-FE-01, ST-PLT01-008-FE-08; tests in ST-PLT01-008-FE-10 |

UX tests of this story (one per HF state, card ST-PLT01-008-FE-11): UX-PLT-04-suspend-dialog.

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
| 1 | ST-PLT01-008-FE-10 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT01-008-FE-08 | TC-PLT01-008-S01 | newIdempotencyKey |
| 3 | ST-PLT01-008-FE-06 | TC-PLT01-008-J03, TC-PLT01-008-E03 | statusReasonSchema.parse |
| 4 | ST-PLT01-008-FE-09 | TC-PLT01-008-J01, TC-PLT01-008-E01, TC-PLT01-008-J02, TC-PLT01-008-E02 | tenantsService.suspendTenant, tenantsService.reactivateTenant |
| 5 | ST-PLT01-008-FE-07 | TC-PLT01-008-J01, TC-PLT01-008-E01, TC-PLT01-008-J02, TC-PLT01-008-E02 | useTenantStatusChange.suspend, useTenantStatusChange.reactivate |
| 6 | ST-PLT01-008-FE-01 | TC-PLT01-008-J01, TC-PLT01-008-E01, TC-PLT01-008-J02, TC-PLT01-008-E02, TC-PLT01-008-S01 | TenantStatusDialog.render, TenantStatusDialog.onConfirm |
| 7 | ST-PLT01-008-FE-03 | TC-PLT01-008-J01, TC-PLT01-008-E01 | Modal.render |
| 8 | ST-PLT01-008-FE-04 | TC-PLT01-008-J03, TC-PLT01-008-E03 | Textarea.render |
| 9 | ST-PLT01-008-FE-05 | TC-PLT01-008-J01, TC-PLT01-008-E01 | Toast.show |
| 10 | ST-PLT01-008-FE-02 | TC-PLT01-008-J03, TC-PLT01-008-E03 | ConfirmWithReason.render |
| 11 | ST-PLT01-008-FE-11 | unit test beside the code | UX-PLT-04-suspend-dialog |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT01-008-FE-01 TenantStatusDialog: render, onConfirm

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/components/TenantStatusDialog/TenantStatusDialog.tsx` - New [not on disk yet] |
| Classes and methods | TenantStatusDialog: render, onConfirm (wraps ConfirmWithReason with the HF wording; Confirm disabled while the call runs) |
| What to do | 1. Create the component `frontend/src/features/tenants/components/TenantStatusDialog/TenantStatusDialog.tsx`: TenantStatusDialog.render, TenantStatusDialog.onConfirm. Build it from the HF markup and classes of the HF reference row; text is escaped, no raw HTML.<br>2. LLD note: wraps ConfirmWithReason with the HF wording; Confirm disabled while the call runs.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S8, steps of Front-end handling of the HF states, step 2: Suspend or Reactivate: open the dialog, reason required, send once with a fresh key; show the new status and a toast. |
| Depends on | ST-PLT01-008-FE-06 (statusReasonSchema) |
| Test first | Write first, in the closing card's file: TC-PLT01-008-J01, TC-PLT01-008-E01, TC-PLT01-008-J02, TC-PLT01-008-E02, TC-PLT01-008-S01. Closing card: ST-PLT01-008-FE-10. Own unit test beside the code: `frontend/src/features/tenants/components/TenantStatusDialog/TenantStatusDialog.test.tsx` (no TC id of its own; it carries story US-PLT01-008 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8, table 'Steps: Front-end handling of the HF states (stories 007 to 011)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A04 · AC-SEC-PLT-04-03 · The suspend dialog disables Confirm while the call runs |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) suspend-dialog. Draws the HF block(s): modal-head and modal-foot of the Suspend and Reactivate dialog; proof: UX-PLT-04-suspend-dialog in ST-PLT01-008-FE-11. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-008-S01` of `AC-SEC-PLT-04-03` passes, and `@owasp A04 AC-SEC-PLT-04-03` is in the class block of the pseudo-code; the UX test of its states passes (or an accepted difference is recorded in section 8). |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-008-FE-02 ConfirmWithReason: render

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/components/console/ConfirmWithReason/ConfirmWithReason.tsx` - Reuse (EPIC-SEC-01) - stand-in below |
| Classes and methods | ConfirmWithReason: render (if not yet built, a minimal version is made here and handed to SEC-01) |
| What to do | 1. Do not rebuild ConfirmWithReason: it is made by EPIC-SEC-01. This card uses ConfirmWithReason.render in the code of this story and tests only the behaviour this story needs (the call, its result, its failure).<br>2. If it is not built when this card starts, make the minimal stand-in named in LLD section 3 and hand it over to the owner epic.<br>3. LLD note: if not yet built, a minimal version is made here and handed to SEC-01. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-008-J03, TC-PLT01-008-E03. Closing card: ST-PLT01-008-FE-10. Behaviour test of the call only (no TC id of its own). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) suspend-dialog. Draws the HF block(s): reason field and confirm button with the HF wording; proof: UX-PLT-04-suspend-dialog in ST-PLT01-008-FE-11. |
| Done when | the behaviour test passes through the real class (or the named fake) and nothing is rebuilt here; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-008-FE-03 Modal: render

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/components/ui/Modal/Modal.tsx` - New (shared ui, first needed here) [not on disk yet] |
| Classes and methods | Modal: render |
| What to do | 1. Create the component `frontend/src/components/ui/Modal/Modal.tsx`: Modal.render. Build it from the HF markup and classes of the HF reference row; text is escaped, no raw HTML. |
| Depends on | ST-PLT01-008-FE-06 (statusReasonSchema) |
| Test first | Write first, in the closing card's file: TC-PLT01-008-J01, TC-PLT01-008-E01. Closing card: ST-PLT01-008-FE-10. Own unit test beside the code: `frontend/src/components/ui/Modal/Modal.test.tsx` (no TC id of its own; it carries story US-PLT01-008 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) suspend-dialog. Draws the HF block(s): scrim and modal; proof: UX-PLT-04-suspend-dialog in ST-PLT01-008-FE-11. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded in section 8). |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-008-FE-04 Textarea: render

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/components/ui/Textarea/Textarea.tsx` - New (shared ui) [not on disk yet] |
| Classes and methods | Textarea: render |
| What to do | 1. Create the component `frontend/src/components/ui/Textarea/Textarea.tsx`: Textarea.render. Build it from the HF markup and classes of the HF reference row; text is escaped, no raw HTML. |
| Depends on | ST-PLT01-008-FE-06 (statusReasonSchema) |
| Test first | Write first, in the closing card's file: TC-PLT01-008-J03, TC-PLT01-008-E03. Closing card: ST-PLT01-008-FE-10. Own unit test beside the code: `frontend/src/components/ui/Textarea/Textarea.test.tsx` (no TC id of its own; it carries story US-PLT01-008 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) suspend-dialog. Draws the HF block(s): reason field; proof: UX-PLT-04-suspend-dialog in ST-PLT01-008-FE-11. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded in section 8). |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-008-FE-05 Toast: show

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/components/ui/Toast/Toast.tsx` - New (shared ui) [not on disk yet] |
| Classes and methods | Toast: show |
| What to do | 1. Create the component `frontend/src/components/ui/Toast/Toast.tsx`: Toast.show. Build it from the HF markup and classes of the HF reference row; text is escaped, no raw HTML. |
| Depends on | ST-PLT01-008-FE-06 (statusReasonSchema) |
| Test first | Write first, in the closing card's file: TC-PLT01-008-J01, TC-PLT01-008-E01. Closing card: ST-PLT01-008-FE-10. Own unit test beside the code: `frontend/src/components/ui/Toast/Toast.test.tsx` (no TC id of its own; it carries story US-PLT01-008 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) suspend-dialog. Draws the HF block(s): toast; proof: UX-PLT-04-suspend-dialog in ST-PLT01-008-FE-11. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded in section 8). |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-008-FE-06 statusReasonSchema: parse

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/schemas/statusReasonSchema.ts` - New [not on disk yet] |
| Classes and methods | statusReasonSchema: parse |
| What to do | 1. Create `frontend/src/features/tenants/schemas/statusReasonSchema.ts`: statusReasonSchema.parse. The same rules as the server; the server message still wins under the field. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-008-J03, TC-PLT01-008-E03. Closing card: ST-PLT01-008-FE-10. Own unit test beside the code: `frontend/src/features/tenants/schemas/statusReasonSchema.test.ts` (no TC id of its own; it carries story US-PLT01-008 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) suspend-dialog. No block of its own (feschema); it feeds the screen, which ST-PLT01-008-FE-11 proves with UX-PLT-04-suspend-dialog. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-008-FE-07 useTenantStatusChange: suspend, reactivate

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/hooks/useTenantStatusChange.ts` - New [not on disk yet] |
| Classes and methods | useTenantStatusChange: suspend, reactivate |
| What to do | 1. Create `frontend/src/features/tenants/hooks/useTenantStatusChange.ts`: useTenantStatusChange.suspend, useTenantStatusChange.reactivate. Server data goes through this hook and the one service file (F8).<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S8, steps of Front-end handling of the HF states, step 2: Suspend or Reactivate: open the dialog, reason required, send once with a fresh key; show the new status and a toast. |
| Depends on | ST-PLT01-008-FE-09 (tenantsService) |
| Test first | Write first, in the closing card's file: TC-PLT01-008-J01, TC-PLT01-008-E01, TC-PLT01-008-J02, TC-PLT01-008-E02. Closing card: ST-PLT01-008-FE-10. Own unit test beside the code: `frontend/src/features/tenants/hooks/useTenantStatusChange.test.ts` (no TC id of its own; it carries story US-PLT01-008 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8, table 'Steps: Front-end handling of the HF states (stories 007 to 011)' (steps that call this class). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) suspend-dialog. No block of its own (hook); it feeds the screen, which ST-PLT01-008-FE-11 proves with UX-PLT-04-suspend-dialog. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 200 -> new status and toast; 400 -> reason marked; 403 -> refusal message; 404 -> reload message; 409 INVALID_STATUS_CHANGE -> reload message; 500 and network -> standard error; a second click sends nothing (S of AC-SEC-PLT-04-03). Tests in ST-PLT01-008-FE-10. Others: not applicable. |

### ST-PLT01-008-FE-08 newIdempotencyKey

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/lib/idempotency.ts` - New (shared lib) [not on disk yet] |
| Classes and methods | newIdempotencyKey (a fresh key per confirmation) |
| What to do | 1. Create `frontend/src/lib/idempotency.ts`: newIdempotencyKey.<br>2. LLD note: a fresh key per confirmation.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S8, steps of Front-end handling of the HF states, step 2: Suspend or Reactivate: open the dialog, reason required, send once with a fresh key; show the new status and a toast. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-008-S01. Closing card: ST-PLT01-008-FE-10. Own unit test beside the code: `frontend/src/lib/idempotency.test.ts` (no TC id of its own; it carries story US-PLT01-008 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8, table 'Steps: Front-end handling of the HF states (stories 007 to 011)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A04 · AC-SEC-PLT-04-03 · a fresh Idempotency-Key per confirmation, so a retry of the same confirmation is one change |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) suspend-dialog. No block of its own (lib); it feeds the screen, which ST-PLT01-008-FE-11 proves with UX-PLT-04-suspend-dialog. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-008-S01` of `AC-SEC-PLT-04-03` passes, and `@owasp A04 AC-SEC-PLT-04-03` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-008-FE-09 tenantsService: suspendTenant, reactivateTenant

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/services/tenants.service.ts` - Extend (same file) [made by an earlier sub-task; not on disk yet] |
| Classes and methods | tenantsService: suspendTenant, reactivateTenant |
| What to do | 1. Extend `frontend/src/features/tenants/services/tenants.service.ts`: tenantsService.suspendTenant, tenantsService.reactivateTenant. One call per function through the shared api-client; the Idempotency-Key header where the contract asks for it. |
| Depends on | ST-PLT01-007-FE-13 (creates the same file) |
| Test first | Write first, in the closing card's file: TC-PLT01-008-J01, TC-PLT01-008-E01, TC-PLT01-008-J02, TC-PLT01-008-E02. Closing card: ST-PLT01-008-FE-10. Own unit test beside the code: `frontend/src/features/tenants/services/tenants.service.test.ts` (no TC id of its own; it carries story US-PLT01-008 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) suspend-dialog. No block of its own (feservice); it feeds the screen, which ST-PLT01-008-FE-11 proves with UX-PLT-04-suspend-dialog. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-008-FE-10 tenant-suspend.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/tenant-suspend.spec.ts` - New [not on disk yet] |
| Classes and methods | suspend, reactivate, empty reason, double click, 409 reload |
| What to do | 1. Create `frontend/tests/e2e/tenant-suspend.spec.ts` with the tests: suspend, reactivate, empty reason, double click, 409 reload. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds suspend, reactivate, empty reason, double click, 409 reload. Test cases of the story: TC-PLT01-008-S01, TC-PLT01-008-J01, TC-PLT01-008-E01, TC-PLT01-008-J02, TC-PLT01-008-E02, TC-PLT01-008-J03, TC-PLT01-008-E03. Each is written first as a placeholder from the Given / When / Then of section 2; the S cases run in the security suite and save under `test-results/security/`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) suspend-dialog. The e2e spec drives the states; their UX test ids (UX-PLT-04-suspend-dialog) belong to ST-PLT01-008-FE-11. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

### ST-PLT01-008-FE-11 tenant-suspend.ux.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/ux/tenant-suspend.ux.spec.ts` - New [not on disk yet] |
| Classes and methods | UX-PLT-04-suspend-dialog |
| What to do | 1. Create `frontend/tests/ux/tenant-suspend.ux.spec.ts` with the tests: UX-PLT-04-suspend-dialog. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Supporting test card of the story (the closing card is ST-PLT01-008-FE-10). Cases it holds: UX-PLT-04-suspend-dialog. It proves the UX ids against the HF page; the criteria are proved by the closing card. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-04-tenant-list-and-status.html`, state(s) suspend-dialog. This card owns the UX spec: UX-PLT-04-suspend-dialog (and the View-only variant of a main state where the LLD names one). Compare computed style and box with the HF page; an accepted difference is written in section 8. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT01-008-FE-01 | AC-US-PLT01-008-01, AC-US-PLT01-008-02, AC-US-PLT01-008-04 | TC-PLT01-008-J01, TC-PLT01-008-E01, TC-PLT01-008-J02, TC-PLT01-008-E02, TC-PLT01-008-S01 | `frontend/src/features/tenants/components/TenantStatusDialog/TenantStatusDialog.tsx` | LLD S6 |
| ST-PLT01-008-FE-02 | AC-US-PLT01-008-03 | TC-PLT01-008-J03, TC-PLT01-008-E03 | `frontend/src/components/console/ConfirmWithReason/ConfirmWithReason.tsx` | LLD S6 |
| ST-PLT01-008-FE-03 | AC-US-PLT01-008-01 | TC-PLT01-008-J01, TC-PLT01-008-E01 | `frontend/src/components/ui/Modal/Modal.tsx` | LLD S6 |
| ST-PLT01-008-FE-04 | AC-US-PLT01-008-03 | TC-PLT01-008-J03, TC-PLT01-008-E03 | `frontend/src/components/ui/Textarea/Textarea.tsx` | LLD S6 |
| ST-PLT01-008-FE-05 | AC-US-PLT01-008-01 | TC-PLT01-008-J01, TC-PLT01-008-E01 | `frontend/src/components/ui/Toast/Toast.tsx` | LLD S6 |
| ST-PLT01-008-FE-06 | AC-US-PLT01-008-03 | TC-PLT01-008-J03, TC-PLT01-008-E03 | `frontend/src/features/tenants/schemas/statusReasonSchema.ts` | LLD S6 |
| ST-PLT01-008-FE-07 | AC-US-PLT01-008-01, AC-US-PLT01-008-02 | TC-PLT01-008-J01, TC-PLT01-008-E01, TC-PLT01-008-J02, TC-PLT01-008-E02 | `frontend/src/features/tenants/hooks/useTenantStatusChange.ts` | LLD S6 |
| ST-PLT01-008-FE-08 | AC-US-PLT01-008-04 | TC-PLT01-008-S01 | `frontend/src/lib/idempotency.ts` | LLD S6 |
| ST-PLT01-008-FE-09 | AC-US-PLT01-008-01, AC-US-PLT01-008-02 | TC-PLT01-008-J01, TC-PLT01-008-E01, TC-PLT01-008-J02, TC-PLT01-008-E02 | `frontend/src/features/tenants/services/tenants.service.ts` | LLD S6 |
| ST-PLT01-008-FE-10 | - | - | `frontend/tests/e2e/tenant-suspend.spec.ts` | LLD S6 |
| ST-PLT01-008-FE-11 | - | - | `frontend/tests/ux/tenant-suspend.ux.spec.ts` | LLD S6 |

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
| 1 | TBD-PLT01-11: Reason length | {blue}5 to 500 in `TenantSettings`{/blue} |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
