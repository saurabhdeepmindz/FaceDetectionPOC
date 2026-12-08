# Sub-tasks US-PLT02-010 Platform administrator edits limits and switches and saves them (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT02-010. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT02-010 - Platform administrator edits limits and switches and saves them (FE) |
| Epic | EPIC-PLT-02 Tenant limits and features |
| Built from | LLD `LLD-EPIC-PLT-02-limits-and-features-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 11: 010-FE-01 to 010-FE-11 |
| Acceptance criteria | 7 (3 security) |
| Contracts used | C-PLT02-03 |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT02-010-<letter><nn>`. J: unit test beside the code (Vitest); E: Playwright journey in `frontend/tests/e2e`; S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Unit test (J) | Journey test (E) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT02-010-01 | AC-PLT-06-03 | Given the administrator changes a value, when they edit it, then the page shows 'You have unsaved changes'; when they press Cancel, then the saved values come back. | TC-PLT02-010-J01 | TC-PLT02-010-E01 | ST-PLT02-010-FE-01, ST-PLT02-010-FE-04, ST-PLT02-010-FE-06; tests in ST-PLT02-010-FE-09 |
| AC-US-PLT02-010-02 | AC-PLT-06-04 | Given valid values, when Save and apply is pressed, then the limits and switches are saved together, the page says 'Saved, applied at once', the new limits are used from the next request, and the change is recorded with the administrator's name and the time. | TC-PLT02-010-J02 | TC-PLT02-010-E02 | ST-PLT02-010-FE-01, ST-PLT02-010-FE-07, ST-PLT02-010-FE-08, ST-PLT02-010-FE-04; tests in ST-PLT02-010-FE-09 |
| AC-US-PLT02-010-03 | AC-PLT-06-05 | {blue}Given a request limit or allowance that is empty, zero, negative, not a whole number or outside the allowed range, when Save is pressed, then the field is marked, nothing is saved and the old limits stay in force. The allowed range is not stated.{/blue} | TC-PLT02-010-J03 | TC-PLT02-010-E03 | ST-PLT02-010-FE-01, ST-PLT02-010-FE-05; tests in ST-PLT02-010-FE-09 |
| AC-US-PLT02-010-04 | AC-PLT-06-10 | Given a switch for the infrared check or the standalone live-person check, when it is turned on or off and saved, then the page shows the new state and the capability applies from the next request. | TC-PLT02-010-J04 | TC-PLT02-010-E04 | ST-PLT02-010-FE-02, ST-PLT02-010-FE-03; tests in ST-PLT02-010-FE-09 |
| AC-US-PLT02-010-05 | AC-SEC-PLT-06-02 | Given a limit, allowance or switch with a wrong type or range, when it is sent, then the page shows the server's refusal naming the field and nothing is saved. | TC-PLT02-010-S01 (security suite) | - | ST-PLT02-010-FE-05; tests in ST-PLT02-010-FE-09 |
| AC-US-PLT02-010-06 | AC-SEC-PLT-06-07 | {blue}Given two administrators who opened the same tenant, when the second saves after the first, then the page shows a message to reload instead of silently overwriting.{/blue} | TC-PLT02-010-S02 (security suite) | - | ST-PLT02-010-FE-04; tests in ST-PLT02-010-FE-09 |
| AC-US-PLT02-010-07 | AC-SEC-PLT-06-08 | Given a failure while saving limits and switches together, when it happens, then the page shows the standard error and both parts keep their old values. | TC-PLT02-010-S03 (security suite) | - | ST-PLT02-010-FE-07; tests in ST-PLT02-010-FE-09 |

UX tests of this story (one per HF state, card ST-PLT02-010-FE-10): UX-PLT-06-unsaved-changes, UX-PLT-06-saved.

## 3. What must exist first

Foundation and stand-ins from LLD section 6.0 that this story's tests depend on. This epic reserves no foundation sub-task (no `ST-PLT02-000-..` ids); each item is built by the owner shown or replaced by the stand-in.

| Foundation item | Owner | Stand-in until it exists |
|---|---|---|
| Console shell `PlatformShell` (side menu, top bar, crumbs) | EPIC-PLT-03 | A minimal `PlatformShell` placeholder made by EPIC-LGN-01 or PLT-01 if PLT-03 is later |
| Ported HF stylesheet `frontend/src/styles/hf-tokens.css`, `hf-ui.css` (blocks used here: card, field, input, select, help, err, alert, btn, toasts) | EPIC-LGN-01 (first front-end epic) | Copy from `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/assets/` if not yet ported |
| Shared ui `Card`, `Alert`, `Button`, `Input`, `Select`, `Toast` | first front-end epics (LGN-01, PLT-01) | Plain markup with the HF classes |
| `frontend/src/lib/api-client.ts`, `store` with the session role | EPIC-LGN-01 | None; the role comes from the signed-in session |

## 4. Work order (test first)

The test-pack card goes first; every other card starts by turning its own cases from that card into real tests, then writes the code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-PLT02-010-FE-09 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT02-010-FE-05 | TC-PLT02-010-J03, TC-PLT02-010-E03, TC-PLT02-010-S01 | limitsSchema.parse |
| 3 | ST-PLT02-010-FE-08 | TC-PLT02-010-J02, TC-PLT02-010-E02 | limitsService.saveLimitsAndFeatures |
| 4 | ST-PLT02-010-FE-06 | TC-PLT02-010-J01, TC-PLT02-010-E01 | useLimitsForm.isDirty, useLimitsForm.reset |
| 5 | ST-PLT02-010-FE-07 | TC-PLT02-010-J02, TC-PLT02-010-E02, TC-PLT02-010-S03 | useSaveLimits.mutate |
| 6 | ST-PLT02-010-FE-01 | TC-PLT02-010-J01, TC-PLT02-010-E01, TC-PLT02-010-J02, TC-PLT02-010-E02, TC-PLT02-010-J03, TC-PLT02-010-E03 | LimitsForm.render, LimitsForm.onSave, LimitsForm.onCancel |
| 7 | ST-PLT02-010-FE-02 | TC-PLT02-010-J04, TC-PLT02-010-E04 | CapabilitySwitches.render |
| 8 | ST-PLT02-010-FE-03 | TC-PLT02-010-J04, TC-PLT02-010-E04 | Switch.render |
| 9 | ST-PLT02-010-FE-04 | TC-PLT02-010-J01, TC-PLT02-010-E01, TC-PLT02-010-J02, TC-PLT02-010-E02, TC-PLT02-010-S02 | LimitsStatusBanners.renderUnsaved, LimitsStatusBanners.renderSaved, LimitsStatusBanners.renderStale |
| 10 | ST-PLT02-010-FE-10 | unit test beside the code | UX-PLT-06-main, UX-PLT-06-unsaved-changes, UX-PLT-06-saved |
| 11 | ST-PLT02-010-FE-11 | unit test beside the code | compare the three states with the HF page |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT02-010-FE-01 LimitsForm: render, onSave, onCancel

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `frontend/src/features/tenants/components/LimitsForm/LimitsForm.tsx` - New [not on disk yet] |
| Classes and methods | LimitsForm: render, onSave, onCancel (react-hook-form with limitsSchema; HF fields rpm and allow, buttons Save and apply, Cancel) |
| What to do | 1. Create the component `frontend/src/features/tenants/components/LimitsForm/LimitsForm.tsx`: LimitsForm.render, LimitsForm.onSave, LimitsForm.onCancel. Build it from the HF markup and classes of the HF reference row; text is escaped, no raw HTML.<br>2. LLD note: react-hook-form with limitsSchema; HF fields rpm and allow, buttons Save and apply, Cancel. |
| Depends on | ST-PLT02-010-FE-05 (limitsSchema) |
| Test first | Write first, in the closing card's file: TC-PLT02-010-J01, TC-PLT02-010-E01, TC-PLT02-010-J02, TC-PLT02-010-E02, TC-PLT02-010-J03, TC-PLT02-010-E03. Closing card: ST-PLT02-010-FE-09. Own unit test beside the code: `frontend/src/features/tenants/components/LimitsForm/LimitsForm.test.tsx` (no TC id of its own; it carries story US-PLT02-010 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) unsaved-changes, saved. Draws the HF block(s): fields rpm and allow, buttons Save and apply and Cancel; proof: UX-PLT-06-unsaved-changes, UX-PLT-06-saved in ST-PLT02-010-FE-10. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded in section 8). |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-010-FE-02 CapabilitySwitches: render

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/components/CapabilitySwitches/CapabilitySwitches.tsx` - New [not on disk yet] |
| Classes and methods | CapabilitySwitches: render (HF switches cInfra and cLive) |
| What to do | 1. Create the component `frontend/src/features/tenants/components/CapabilitySwitches/CapabilitySwitches.tsx`: CapabilitySwitches.render. Build it from the HF markup and classes of the HF reference row; text is escaped, no raw HTML.<br>2. LLD note: HF switches cInfra and cLive. |
| Depends on | ST-PLT02-010-FE-05 (limitsSchema) |
| Test first | Write first, in the closing card's file: TC-PLT02-010-J04, TC-PLT02-010-E04. Closing card: ST-PLT02-010-FE-09. Own unit test beside the code: `frontend/src/features/tenants/components/CapabilitySwitches/CapabilitySwitches.test.tsx` (no TC id of its own; it carries story US-PLT02-010 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) unsaved-changes, saved. Draws the HF block(s): switches cInfra and cLive; proof: UX-PLT-06-unsaved-changes, UX-PLT-06-saved in ST-PLT02-010-FE-10. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded in section 8). |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-010-FE-03 Switch: render

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/components/ui/Switch/Switch.tsx` - New (shared ui, first needed here) [not on disk yet] |
| Classes and methods | Switch: render |
| What to do | 1. Create the component `frontend/src/components/ui/Switch/Switch.tsx`: Switch.render. Build it from the HF markup and classes of the HF reference row; text is escaped, no raw HTML. |
| Depends on | ST-PLT02-010-FE-05 (limitsSchema) |
| Test first | Write first, in the closing card's file: TC-PLT02-010-J04, TC-PLT02-010-E04. Closing card: ST-PLT02-010-FE-09. Own unit test beside the code: `frontend/src/components/ui/Switch/Switch.test.tsx` (no TC id of its own; it carries story US-PLT02-010 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) unsaved-changes, saved. Draws the HF block(s): switch; proof: UX-PLT-06-unsaved-changes, UX-PLT-06-saved in ST-PLT02-010-FE-10. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded in section 8). |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-010-FE-04 LimitsStatusBanners: renderUnsaved, renderSaved, renderStale

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/components/LimitsStatusBanners/LimitsStatusBanners.tsx` - Extend (same file as above) [made by an earlier sub-task; not on disk yet] |
| Classes and methods | LimitsStatusBanners: renderUnsaved, renderSaved, renderStale (HF alert warning and alert success) |
| What to do | 1. Extend the component `frontend/src/features/tenants/components/LimitsStatusBanners/LimitsStatusBanners.tsx`: LimitsStatusBanners.renderUnsaved, LimitsStatusBanners.renderSaved, LimitsStatusBanners.renderStale. Build it from the HF markup and classes of the HF reference row; text is escaped, no raw HTML.<br>2. LLD note: HF alert warning and alert success.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S5, steps of TenantLimitsPage states, step 4: An edit shows 'You have unsaved changes'; Cancel restores the saved values.<br>- LLD S5, steps of TenantLimitsPage states, step 5: Save and apply: check with limitsSchema, send once (button disabled), then show 'Saved, applied at once' or the server message under the field; stale version shows the reload message. |
| Depends on | ST-PLT02-010-FE-05 (limitsSchema); ST-PLT02-009-FE-07 (creates the same file) |
| Test first | Write first, in the closing card's file: TC-PLT02-010-J01, TC-PLT02-010-E01, TC-PLT02-010-J02, TC-PLT02-010-E02, TC-PLT02-010-S02. Closing card: ST-PLT02-010-FE-09. Own unit test beside the code: `frontend/src/features/tenants/components/LimitsStatusBanners/LimitsStatusBanners.test.tsx` (no TC id of its own; it carries story US-PLT02-010 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5, table 'Steps: TenantLimitsPage states (US-PLT02-009, 010)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A04 · AC-SEC-PLT-06-07 · The page shows a reload message on a stale save instead of overwriting |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) unsaved-changes, saved. Draws the HF block(s): alert info (read-only), alert warning (unsaved, stale) and alert success (saved); proof: UX-PLT-06-unsaved-changes, UX-PLT-06-saved in ST-PLT02-010-FE-10. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT02-010-S02` of `AC-SEC-PLT-06-07` passes, and `@owasp A04 AC-SEC-PLT-06-07` is in the class block of the pseudo-code; the UX test of its states passes (or an accepted difference is recorded in section 8). |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-010-FE-05 limitsSchema: parse

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/schemas/limitsSchema.ts` - New [not on disk yet] |
| Classes and methods | limitsSchema: parse |
| What to do | 1. Create `frontend/src/features/tenants/schemas/limitsSchema.ts`: limitsSchema.parse. The same rules as the server; the server message still wins under the field.<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S5, steps of TenantLimitsPage states, step 5: Save and apply: check with limitsSchema, send once (button disabled), then show 'Saved, applied at once' or the server message under the field; stale version shows the reload message. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT02-010-J03, TC-PLT02-010-E03, TC-PLT02-010-S01. Closing card: ST-PLT02-010-FE-09. Own unit test beside the code: `frontend/src/features/tenants/schemas/limitsSchema.test.ts` (no TC id of its own; it carries story US-PLT02-010 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5, table 'Steps: TenantLimitsPage states (US-PLT02-009, 010)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A03 · AC-SEC-PLT-06-02 · The page checks the same rules before sending and shows the server message under the field |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) unsaved-changes, saved. No block of its own (feschema); it feeds the screen, which ST-PLT02-010-FE-10 proves with UX-PLT-06-unsaved-changes, UX-PLT-06-saved. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT02-010-S01` of `AC-SEC-PLT-06-02` passes, and `@owasp A03 AC-SEC-PLT-06-02` is in the class block of the pseudo-code. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-010-FE-06 useLimitsForm: isDirty, reset

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/hooks/useLimitsForm.ts` - New [not on disk yet] |
| Classes and methods | useLimitsForm: isDirty, reset |
| What to do | 1. Create `frontend/src/features/tenants/hooks/useLimitsForm.ts`: useLimitsForm.isDirty, useLimitsForm.reset. Server data goes through this hook and the one service file (F8).<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S5, steps of TenantLimitsPage states, step 4: An edit shows 'You have unsaved changes'; Cancel restores the saved values. |
| Depends on | ST-PLT02-010-FE-08 (limitsService) |
| Test first | Write first, in the closing card's file: TC-PLT02-010-J01, TC-PLT02-010-E01. Closing card: ST-PLT02-010-FE-09. Own unit test beside the code: `frontend/src/features/tenants/hooks/useLimitsForm.test.ts` (no TC id of its own; it carries story US-PLT02-010 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5, table 'Steps: TenantLimitsPage states (US-PLT02-009, 010)' (steps that call this class). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) unsaved-changes, saved. No block of its own (hook); it feeds the screen, which ST-PLT02-010-FE-10 proves with UX-PLT-06-unsaved-changes, UX-PLT-06-saved. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-010-FE-07 useSaveLimits: mutate

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/hooks/useSaveLimits.ts` - New [not on disk yet] |
| Classes and methods | useSaveLimits: mutate (disables Save while the call runs) |
| What to do | 1. Create `frontend/src/features/tenants/hooks/useSaveLimits.ts`: useSaveLimits.mutate. Server data goes through this hook and the one service file (F8).<br>2. LLD note: disables Save while the call runs.<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S5, steps of TenantLimitsPage states, step 5: Save and apply: check with limitsSchema, send once (button disabled), then show 'Saved, applied at once' or the server message under the field; stale version shows the reload message. |
| Depends on | ST-PLT02-010-FE-08 (limitsService) |
| Test first | Write first, in the closing card's file: TC-PLT02-010-J02, TC-PLT02-010-E02, TC-PLT02-010-S03. Closing card: ST-PLT02-010-FE-09. Own unit test beside the code: `frontend/src/features/tenants/hooks/useSaveLimits.test.ts` (no TC id of its own; it carries story US-PLT02-010 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5, table 'Steps: TenantLimitsPage states (US-PLT02-009, 010)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A04 · AC-SEC-PLT-06-08 · The page sends one request and shows the standard error when the save fails |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) unsaved-changes, saved. No block of its own (hook); it feeds the screen, which ST-PLT02-010-FE-10 proves with UX-PLT-06-unsaved-changes, UX-PLT-06-saved. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT02-010-S03` of `AC-SEC-PLT-06-08` passes, and `@owasp A04 AC-SEC-PLT-06-08` is in the class block of the pseudo-code. |
| Prevention checks | Branch table: 200 -> saved; 400 -> server message under the field; 403 -> refusal; 404 -> not found; 409 -> reload message (stale); 500 and network -> standard error; Save is disabled while the call runs. Tests in ST-PLT02-010-FE-09. Others: not applicable. |

### ST-PLT02-010-FE-08 limitsService: saveLimitsAndFeatures

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/services/limits.service.ts` - Extend (same file) [made by an earlier sub-task; not on disk yet] |
| Classes and methods | limitsService: saveLimitsAndFeatures |
| What to do | 1. Extend `frontend/src/features/tenants/services/limits.service.ts`: limitsService.saveLimitsAndFeatures. One call per function through the shared api-client; the Idempotency-Key header where the contract asks for it. |
| Depends on | ST-PLT02-009-FE-11 (creates the same file) |
| Test first | Write first, in the closing card's file: TC-PLT02-010-J02, TC-PLT02-010-E02. Closing card: ST-PLT02-010-FE-09. Own unit test beside the code: `frontend/src/features/tenants/services/limits.service.test.ts` (no TC id of its own; it carries story US-PLT02-010 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) unsaved-changes, saved. No block of its own (feservice); it feeds the screen, which ST-PLT02-010-FE-10 proves with UX-PLT-06-unsaved-changes, UX-PLT-06-saved. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT02-010-FE-09 tenant-limits-save.spec.ts

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `frontend/tests/e2e/tenant-limits-save.spec.ts` - New [not on disk yet] |
| Classes and methods | unsaved banner, cancel, save, stale reload, server field message |
| What to do | 1. Create `frontend/tests/e2e/tenant-limits-save.spec.ts` with the tests: unsaved banner, cancel, save, stale reload, server field message. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds unsaved banner, cancel, save, stale reload, server field message. Test cases of the story: TC-PLT02-010-S01, TC-PLT02-010-S02, TC-PLT02-010-S03, TC-PLT02-010-J01, TC-PLT02-010-E01, TC-PLT02-010-J02, TC-PLT02-010-E02, TC-PLT02-010-J03, TC-PLT02-010-E03, TC-PLT02-010-J04, TC-PLT02-010-E04. Each is written first as a placeholder from the Given / When / Then of section 2; the S cases run in the security suite and save under `test-results/security/`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) unsaved-changes, saved. The e2e spec drives the states; their UX test ids (UX-PLT-06-unsaved-changes, UX-PLT-06-saved) belong to ST-PLT02-010-FE-10. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

### ST-PLT02-010-FE-10 tenant-limits.ux.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/ux/tenant-limits.ux.spec.ts` - New [not on disk yet] |
| Classes and methods | UX-PLT-06-main, UX-PLT-06-unsaved-changes, UX-PLT-06-saved (and read-only variant) |
| What to do | 1. Create `frontend/tests/ux/tenant-limits.ux.spec.ts` with the tests: UX-PLT-06-main, UX-PLT-06-unsaved-changes, UX-PLT-06-saved. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built.<br>2. LLD note: and read-only variant. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Supporting test card of the story (the closing card is ST-PLT02-010-FE-09). Cases it holds: UX-PLT-06-main, UX-PLT-06-unsaved-changes, UX-PLT-06-saved (and read-only variant). It proves the UX ids against the HF page; the criteria are proved by the closing card. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) unsaved-changes, saved. This card owns the UX spec: UX-PLT-06-unsaved-changes, UX-PLT-06-saved and UX-PLT-06-main (state of US-PLT02-009) (and the View-only variant of a main state where the LLD names one). Compare computed style and box with the HF page; an accepted difference is written in section 8. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

### ST-PLT02-010-FE-11 tenant-limits.visual.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/visual/tenant-limits.visual.spec.ts` - New [not on disk yet] |
| Classes and methods | compare the three states with the HF page |
| What to do | 1. Create `frontend/tests/visual/tenant-limits.visual.spec.ts` with the tests: compare the three states with the HF page. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Supporting test card of the story (the closing card is ST-PLT02-010-FE-09). Cases it holds: compare the three states with the HF page. It proves the UX ids against the HF page; the criteria are proved by the closing card. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S5 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-06-tenant-limits-and-features.html`, state(s) unsaved-changes, saved. This card owns the UX spec: UX-PLT-06-unsaved-changes, UX-PLT-06-saved and UX-PLT-06-main (state of US-PLT02-009) (and the View-only variant of a main state where the LLD names one). Compare computed style and box with the HF page; an accepted difference is written in section 8. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT02-010-FE-01 | AC-US-PLT02-010-01, AC-US-PLT02-010-02, AC-US-PLT02-010-03 | TC-PLT02-010-J01, TC-PLT02-010-E01, TC-PLT02-010-J02, TC-PLT02-010-E02, TC-PLT02-010-J03, TC-PLT02-010-E03 | `frontend/src/features/tenants/components/LimitsForm/LimitsForm.tsx` | LLD S5 |
| ST-PLT02-010-FE-02 | AC-US-PLT02-010-04 | TC-PLT02-010-J04, TC-PLT02-010-E04 | `frontend/src/features/tenants/components/CapabilitySwitches/CapabilitySwitches.tsx` | LLD S5 |
| ST-PLT02-010-FE-03 | AC-US-PLT02-010-04 | TC-PLT02-010-J04, TC-PLT02-010-E04 | `frontend/src/components/ui/Switch/Switch.tsx` | LLD S5 |
| ST-PLT02-010-FE-04 | AC-US-PLT02-010-01, AC-US-PLT02-010-02, AC-US-PLT02-010-06 | TC-PLT02-010-J01, TC-PLT02-010-E01, TC-PLT02-010-J02, TC-PLT02-010-E02, TC-PLT02-010-S02 | `frontend/src/features/tenants/components/LimitsStatusBanners/LimitsStatusBanners.tsx` | LLD S5 |
| ST-PLT02-010-FE-05 | AC-US-PLT02-010-03, AC-US-PLT02-010-05 | TC-PLT02-010-J03, TC-PLT02-010-E03, TC-PLT02-010-S01 | `frontend/src/features/tenants/schemas/limitsSchema.ts` | LLD S5 |
| ST-PLT02-010-FE-06 | AC-US-PLT02-010-01 | TC-PLT02-010-J01, TC-PLT02-010-E01 | `frontend/src/features/tenants/hooks/useLimitsForm.ts` | LLD S5 |
| ST-PLT02-010-FE-07 | AC-US-PLT02-010-02, AC-US-PLT02-010-07 | TC-PLT02-010-J02, TC-PLT02-010-E02, TC-PLT02-010-S03 | `frontend/src/features/tenants/hooks/useSaveLimits.ts` | LLD S5 |
| ST-PLT02-010-FE-08 | AC-US-PLT02-010-02 | TC-PLT02-010-J02, TC-PLT02-010-E02 | `frontend/src/features/tenants/services/limits.service.ts` | LLD S5 |
| ST-PLT02-010-FE-09 | - | - | `frontend/tests/e2e/tenant-limits-save.spec.ts` | LLD S5 |
| ST-PLT02-010-FE-10 | - | - | `frontend/tests/ux/tenant-limits.ux.spec.ts` | LLD S5 |
| ST-PLT02-010-FE-11 | - | - | `frontend/tests/visual/tenant-limits.visual.spec.ts` | LLD S5 |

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
| 1 | TBD-PLT02-02: Defaults and allowed range of the limits | {blue}Range checks read from `LimitsSettings`; default 600; range {blue}1 to 100000 per minute (Suggested){/blue}{/blue} |  |
| 2 | TBD-PLT02-13: Prompt before leaving with unsaved changes | {blue}Discard as the HF page says; a prompt is an add-on in `LimitsForm`{/blue} |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
