# Sub-tasks US-PLT01-011 Platform administrator sees the Tenant created result and can send the invitation again (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Text in {blue}blue{/blue} is Suggested - to confirm; black is stated or agreed. Sub-task IDs are fixed by the LLD; this document adds the detail and never changes an ID.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives one card per sub-task id that the LLD reserved for story US-PLT01-011. Pseudo-code does not exist yet (pass 2 of the LLD): each card says where its method steps are and gains the pseudo-code path later.

| Item | Value |
|---|---|
| Story | US-PLT01-011 - Platform administrator sees the Tenant created result and can send the invitation again (FE) |
| Epic | EPIC-PLT-01 Tenant onboarding and lifecycle |
| Built from | LLD `LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md` (pass 1, 5 Dec 2026); `stories.json`; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22, the register wins where the LLD differs); skill create-subtasks v1.3 |
| Sub-tasks (cards) | 5: 011-FE-01 to 011-FE-05 |
| Acceptance criteria | 3 (1 security) |
| Contracts used | C-PLT01-02, C-PLT01-06 |
| Version | v0.1, 5 December 2026 (draft) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-PLT01-011-<letter><nn>`. J: unit test beside the code (Vitest); E: Playwright journey in `frontend/tests/e2e`; S: security test in `backend/tests/security` (back end) or the Playwright security case of the story (front end); results are saved under `test-results/security/`. Security criteria are counted separately; the J/P/E numbers count only the other criteria.

| Criterion | Epic criterion | What it means | Unit test (J) | Journey test (E) | Sub-task that makes it pass |
|---|---|---|---|---|---|
| AC-US-PLT01-011-01 | AC-PLT-05-06 | Given a tenant was created, when the result page opens, then it shows the identifier, the delivery and region, the e-mail the invitation went to and its validity, the three next steps, and offers Review limits and Back to Tenant List. | TC-PLT01-011-J01 | TC-PLT01-011-E01 | ST-PLT01-011-FE-01; tests in ST-PLT01-011-FE-04 |
| AC-US-PLT01-011-02 | AC-PLT-05-12 | {blue}Given the invitation cannot be sent, when the tenant is created, then the result page says that the invitation was not sent and offers Send again. This state is not drawn.{/blue} | TC-PLT01-011-J02 | TC-PLT01-011-E02 | ST-PLT01-011-FE-01, ST-PLT01-011-FE-02, ST-PLT01-011-FE-03; tests in ST-PLT01-011-FE-04 |
| AC-US-PLT01-011-03 | AC-SEC-PLT-05-07 | Given the first administrator's name and e-mail, when they are shown, then they appear only on this platform page as text, and the page holds no password, link or secret. | TC-PLT01-011-S01 (security suite) | - | ST-PLT01-011-FE-01; tests in ST-PLT01-011-FE-04 |

UX tests of this story (one per HF state, card ST-PLT01-011-FE-05): UX-PLT-05-tenant-created.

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
| 1 | ST-PLT01-011-FE-04 | all cases of the story (section 2), as failing placeholders | the test files named in the card |
| 2 | ST-PLT01-011-FE-03 | TC-PLT01-011-J02, TC-PLT01-011-E02 | tenantsService.resendInvitation |
| 3 | ST-PLT01-011-FE-02 | TC-PLT01-011-J02, TC-PLT01-011-E02 | useResendInvitation.mutate |
| 4 | ST-PLT01-011-FE-01 | TC-PLT01-011-J01, TC-PLT01-011-E01, TC-PLT01-011-J02, TC-PLT01-011-E02, TC-PLT01-011-S01 | TenantCreatedResult.render, TenantCreatedResult.renderNotSent |
| 5 | ST-PLT01-011-FE-05 | unit test beside the code | UX-PLT-05-tenant-created |

## 5. The sub-tasks

Sizes are relative (Small, Medium, Large); hours are shared out at sprint planning, never here.

### ST-PLT01-011-FE-01 TenantCreatedResult: render, renderNotSent

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/components/TenantCreatedResult/TenantCreatedResult.tsx` - New [not on disk yet] |
| Classes and methods | TenantCreatedResult: render, renderNotSent (HF tenant-created; the not-sent state is not drawn (Suggested)) |
| What to do | 1. Create the component `frontend/src/features/tenants/components/TenantCreatedResult/TenantCreatedResult.tsx`: TenantCreatedResult.render, TenantCreatedResult.renderNotSent. Build it from the HF markup and classes of the HF reference row; text is escaped, no raw HTML.<br>2. LLD note: HF tenant-created; the not-sent state is not drawn (Suggested).<br>3. Steps from the LLD for these methods (plain words):<br>- LLD S8, steps of Front-end handling of the HF states, step 4: Create: check with `tenantSchema`; on 400 mark each field with the server message; on 409 show the other tenant; on 201 show the result page.<br>- LLD S8, steps of Front-end handling of the HF states, step 5: If `invitation_sent` is false show 'not sent' and Send again. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Write first, in the closing card's file: TC-PLT01-011-J01, TC-PLT01-011-E01, TC-PLT01-011-J02, TC-PLT01-011-E02, TC-PLT01-011-S01. Closing card: ST-PLT01-011-FE-04. Own unit test beside the code: `frontend/src/features/tenants/components/TenantCreatedResult/TenantCreatedResult.test.tsx` (no TC id of its own; it carries story US-PLT01-011 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8, table 'Steps: Front-end handling of the HF states (stories 007 to 011)' (steps that call this class). When pass 2 exists this row gains the file path. |
| OWASP | A02 · AC-SEC-PLT-05-07 · The page shows the administrator's e-mail as text only on the result page and holds no password, link or secret |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-05-create-tenant.html`, state(s) tenant-created. Draws the HF block(s): alert success and the step list (dot done, dot cur); proof: UX-PLT-05-tenant-created in ST-PLT01-011-FE-05. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-011-S01` of `AC-SEC-PLT-05-07` passes, and `@owasp A02 AC-SEC-PLT-05-07` is in the class block of the pseudo-code; the UX test of its states passes (or an accepted difference is recorded in section 8). |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-011-FE-02 useResendInvitation: mutate

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/hooks/useResendInvitation.ts` - New [not on disk yet] |
| Classes and methods | useResendInvitation: mutate |
| What to do | 1. Create `frontend/src/features/tenants/hooks/useResendInvitation.ts`: useResendInvitation.mutate. Server data goes through this hook and the one service file (F8).<br>2. Steps from the LLD for these methods (plain words):<br>- LLD S8, steps of Front-end handling of the HF states, step 5: If `invitation_sent` is false show 'not sent' and Send again. |
| Depends on | ST-PLT01-011-FE-03 (tenantsService) |
| Test first | Write first, in the closing card's file: TC-PLT01-011-J02, TC-PLT01-011-E02. Closing card: ST-PLT01-011-FE-04. Own unit test beside the code: `frontend/src/features/tenants/hooks/useResendInvitation.test.ts` (no TC id of its own; it carries story US-PLT01-011 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8, table 'Steps: Front-end handling of the HF states (stories 007 to 011)' (steps that call this class). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-05-create-tenant.html`, state(s) tenant-created. No block of its own (hook); it feeds the screen, which ST-PLT01-011-FE-05 proves with UX-PLT-05-tenant-created. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-011-FE-03 tenantsService: resendInvitation

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/tenants/services/tenants.service.ts` - Extend (same file) [made by an earlier sub-task; not on disk yet] |
| Classes and methods | tenantsService: resendInvitation |
| What to do | 1. Extend `frontend/src/features/tenants/services/tenants.service.ts`: tenantsService.resendInvitation. One call per function through the shared api-client; the Idempotency-Key header where the contract asks for it. |
| Depends on | ST-PLT01-007-FE-13 (creates the same file) |
| Test first | Write first, in the closing card's file: TC-PLT01-011-J02, TC-PLT01-011-E02. Closing card: ST-PLT01-011-FE-04. Own unit test beside the code: `frontend/src/features/tenants/services/tenants.service.test.ts` (no TC id of its own; it carries story US-PLT01-011 and the criteria above). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-05-create-tenant.html`, state(s) tenant-created. No block of its own (feservice); it feeds the screen, which ST-PLT01-011-FE-05 proves with UX-PLT-05-tenant-created. |
| Done when | the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out). |

### ST-PLT01-011-FE-04 tenant-created.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/tenant-created.spec.ts` - New [not on disk yet] |
| Classes and methods | result page, review limits, back to list, send again |
| What to do | 1. Create `frontend/tests/e2e/tenant-created.spec.ts` with the tests: result page, review limits, back to list, send again. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | This card closes the story's tests. It holds result page, review limits, back to list, send again. Test cases of the story: TC-PLT01-011-S01, TC-PLT01-011-J01, TC-PLT01-011-E01, TC-PLT01-011-J02, TC-PLT01-011-E02. Each is written first as a placeholder from the Given / When / Then of section 2; the S cases run in the security suite and save under `test-results/security/`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-05-create-tenant.html`, state(s) tenant-created. The e2e spec drives the states; their UX test ids (UX-PLT-05-tenant-created) belong to ST-PLT01-011-FE-05. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

### ST-PLT01-011-FE-05 tenant-created.ux.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/ux/tenant-created.ux.spec.ts` - New [not on disk yet] |
| Classes and methods | UX-PLT-05-tenant-created (and the not-sent variant) |
| What to do | 1. Create `frontend/tests/ux/tenant-created.ux.spec.ts` with the tests: UX-PLT-05-tenant-created. Write them first from the Given / When / Then of the criteria named in 'Test first'; each starts as a failing placeholder and turns real as the code cards are built.<br>2. LLD note: and the not-sent variant. |
| Depends on | No other sub-task of this story; foundation items of section 3 only. |
| Test first | Supporting test card of the story (the closing card is ST-PLT01-011-FE-04). Cases it holds: UX-PLT-05-tenant-created (and the not-sent variant). It proves the UX ids against the HF page; the criteria are proved by the closing card. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S8 file table (no steps table for this method). When pass 2 exists this row gains the file path. |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/02-Platform-Super-Admin/HF-PLT-05-create-tenant.html`, state(s) tenant-created. This card owns the UX spec: UX-PLT-05-tenant-created (and the View-only variant of a main state where the LLD names one). Compare computed style and box with the HF page; an accepted difference is written in section 8. |
| Done when | every case of the Test first row exists, fails for the right reason before the code and passes when the code cards are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: this card holds tests; the checks above are tested in the cards that build them. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-PLT01-011-FE-01 | AC-US-PLT01-011-01, AC-US-PLT01-011-02, AC-US-PLT01-011-03 | TC-PLT01-011-J01, TC-PLT01-011-E01, TC-PLT01-011-J02, TC-PLT01-011-E02, TC-PLT01-011-S01 | `frontend/src/features/tenants/components/TenantCreatedResult/TenantCreatedResult.tsx` | LLD S8 |
| ST-PLT01-011-FE-02 | AC-US-PLT01-011-02 | TC-PLT01-011-J02, TC-PLT01-011-E02 | `frontend/src/features/tenants/hooks/useResendInvitation.ts` | LLD S8 |
| ST-PLT01-011-FE-03 | AC-US-PLT01-011-02 | TC-PLT01-011-J02, TC-PLT01-011-E02 | `frontend/src/features/tenants/services/tenants.service.ts` | LLD S8 |
| ST-PLT01-011-FE-04 | - | - | `frontend/tests/e2e/tenant-created.spec.ts` | LLD S8 |
| ST-PLT01-011-FE-05 | - | - | `frontend/tests/ux/tenant-created.ux.spec.ts` | LLD S8 |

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
| 1 | The 'not sent' variant of the result page is not drawn in the HF page. | {blue}Build it from the HF alert and step-list classes; UX test of the variant is Suggested.{/blue} |  |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | First draft of the sub-tasks, from LLD pass 1 (no pseudo-code yet) | Deepmindz |
