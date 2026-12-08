# Sub-tasks US-TEN06-005 Match Strictness and Policy page: current values, range and scope

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As a Tenant Administrator I see how strict matching is now, the limits I may work in, and that the value applies to the whole tenant. This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN06-005 Match Strictness and Policy page: current values, range and scope |
| Epic | EPIC-TEN-06 Match strictness and policy |
| Story type and size | FE (front end), size Medium |
| Actor and trigger | Tenant Administrator. The administrator opens Policy > Match Strictness and Policy. |
| Built from | `stories.json` (US-TEN06-005); LLD `LLD-EPIC-TEN-06-match-strictness-and-policy-v0.1.md` (6.1 Slice A); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns none; uses C-TEN06-01 |
| FRD | FR-009.1, FR-009.2, FR-009.3 |
| Sub-tasks | 8 (FE-01 to FE-08) |
| Acceptance criteria | 2 (2 functional, 0 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN06-005-<letter><nn>`. J = unit test (Vitest), E = end-to-end (Playwright); S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN06-005-AC01 | AC-TEN-13-01 | Given a Tenant Administrator, when they open Match Strictness and Policy, then the page shows 'Tune the checks within the limits the platform administrator set.', the current match strictness (0.42 until changed) with 'Allowed range 0.30 to 0.60, set by the platform administrator.', the presence limits and the live-person pass mark. | TC-TEN06-005-J01, TC-TEN06-005-E01 | FE-03, FE-04, FE-06, FE-07 |
| TEN06-005-AC02 | AC-TEN-13-08 | {blue}Given that ABC has not asked for per-group values, when the administrator opens the Scope dropdown, then only 'Whole tenant' is offered, with 'One value for the whole tenant. A per-group value is added only if ABC asks (T-D5).' | TC-TEN06-005-J02, TC-TEN06-005-E02 | FE-03 |

Contract checks (C): the LLD test plan counts 1 for this story, named `TC-TEN06-005-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN06-005-FE-03. LLD counts for this story: J 2, P 0, E 2, C 1, S 0.

## 3. What must exist first

This epic reserves no foundation sub-task (story number 000). What every slice stands on is the thin foundation of LLD section 6.0. Each item is built by another epic, so it is not a card here; until it exists the stand-in below is used in the tests.

| Item | Owner | Stand-in until it exists |
|---|---|---|
| Front-end frame `TenantShell`, `components/ui` Button, Input, Select, Alert, `lib/api-client.ts`, session store | Shell and sign-in epics (first one to need them) | None needed for tests: Vitest renders components with a test wrapper |
| Ported stylesheet: HF tokens `hf-tokens.css`, `hf-ui.css` as `frontend/tokens/` and Tailwind classes (rule F11) | Shell epic | Tokens copied from the HF assets |

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN06-005-FE-03: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN06-005-FE-03 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN06-005-FE-01 | supporting test beside the file | `frontend/src/app/`: page |
| 3 | ST-TEN06-005-FE-02 | supporting test beside the file | `frontend/src/constants/addressMap.ts`: ROUTES |
| 4 | ST-TEN06-005-FE-03 | TC-TEN06-005-E01, TC-TEN06-005-E02, TC-TEN06-005-J01, TC-TEN06-005-J02 | `frontend/src/features/policy/components/MatchPolicyPage/MatchPolicyPage.tsx`: MatchPolicyPage |
| 5 | ST-TEN06-005-FE-04 | TC-TEN06-005-E01, TC-TEN06-005-J01 | `frontend/src/features/policy/hooks/usePolicy.ts`: usePolicy |
| 6 | ST-TEN06-005-FE-05 | supporting test beside the file | `frontend/src/features/policy/hooks/policy.keys.ts`: policyKeys |
| 7 | ST-TEN06-005-FE-06 | TC-TEN06-005-E01, TC-TEN06-005-J01 | `frontend/src/features/policy/services/policy.service.ts`: policyService |
| 8 | ST-TEN06-005-FE-07 | TC-TEN06-005-E01, TC-TEN06-005-J01 | `frontend/src/features/policy/types/policy.types.ts`: PolicyValues, PolicyRanges, PolicyChange |
| 9 | ST-TEN06-005-FE-08 | supporting test beside the file | `frontend/src/features/policy/index.ts`: public door |

## 5. The sub-tasks

### ST-TEN06-005-FE-01 page

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/app/` (New) (`src/app/` has only `.gitkeep`) |
| Classes and methods | page (thin): `default export` |
| What to do | Create the file named above. Renders `MatchPolicyPage` (rule F1, F7 exception).<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-005-FE-03 |
| Test first | no case of its own; supporting tests without their own id carry story US-TEN06-005 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-13-match-strictness-and-policy.html`, state(s) `main`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN13-01 (main) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN06-005-FE-02 ROUTES

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/constants/addressMap.ts` (Extend) (shared; extend if another epic made it first) |
| Classes and methods | ROUTES: `policy.matchpolicy` |
| What to do | Extend the file named above. Address written once (rule F18); also holds `LEGACY_ADDRESSES`. Per DR-06 EPIC-LGN-01 builds the console base first, so this card adds one entry.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-005-FE-03 |
| Test first | no case of its own (file `frontend/src/constants/addressMap.test.ts`); supporting tests without their own id carry story US-TEN06-005 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-13-match-strictness-and-policy.html`, state(s) `main`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN13-01 (main) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN06-005-FE-03 MatchPolicyPage

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `frontend/src/features/policy/components/MatchPolicyPage/MatchPolicyPage.tsx` (New) + index.ts |
| Classes and methods | MatchPolicyPage: `render`, `handleSave`, `handleCancel`, `showFieldErrors`, `renderViewerMode` |
| What to do | Create the file named above. Whole screen TEN-13. One file; each handler is added by the story named in its own row below.<br>Method steps (from the LLD, plain words):<br>1. (render) `usePolicy` loads.<br>2. (render) While loading show the skeleton; on error show the error alert.<br>3. (render) If role is Viewer call `renderViewerMode`.<br>4. (render) Else draw scope, slider, presence form, pass mark, note, buttons.<br>5. (handleSave) `policySchema.parse` (field messages, send nothing on error).<br>6. (handleSave) Disable the button.<br>7. (handleSave) `useSavePolicy.mutate` with a fresh Idempotency-Key.<br>8. (handleSave) On 200 `changed` show `showSaved`; `changed=false` show the unchanged note; on 400 call `showFieldErrors`; on 401 `handleError`.<br>9. (handleCancel) Reset the form values to the last loaded policy.<br>10. (handleCancel) Clear messages.<br>11. (handleCancel) Send nothing.<br>12. (renderViewerMode) Draw every field disabled.<br>13. (renderViewerMode) Draw `ReadOnlyNotice`.<br>14. (renderViewerMode) Do not draw Save changes and Cancel. The server refuses a Viewer save anyway.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7).<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | ST-TEN06-005-FE-04 (usePolicy); ST-TEN06-006-FE-01 (StrictnessSlider); ST-TEN06-009-FE-01 (PresenceLimitsForm); ST-TEN06-007-FE-02 (useSavePolicy); ST-TEN06-007-FE-01 (policySchema); ST-TEN06-007-FE-04 (PolicyMessages); ST-TEN06-011-FE-01 (ReadOnlyNotice) |
| Test first | All cases: TC-TEN06-005-J01, TC-TEN06-005-E01, TC-TEN06-005-J02, TC-TEN06-005-E02; contract checks TC-TEN06-005-C01. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `frontend/tests/e2e/`, security cases (S) in `frontend/tests/e2e/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, steps table `MatchPolicyPage.render, MatchPolicyPage.handleSave, MatchPolicyPage.handleCancel, MatchPolicyPage.renderViewerMode` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-13-match-strictness-and-policy.html`, state(s) `main`; draws: Page head and breadcrumb "Match Strictness and Policy"; Scope select ("Whole tenant - ABC Industries"); Change record note (`note-box`); proved by UX-TEN13-01 (main) |
| Prevention checks | Credential question: the page form holds four numbers and no credential, code, password or e-mail address. Other prevention rows: not applicable to this card. |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded); the results are saved under `test-results/`. |

### ST-TEN06-005-FE-04 usePolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/policy/hooks/usePolicy.ts` (New) |
| Classes and methods | usePolicy: `usePolicy` |
| What to do | Create the file named above. TanStack Query hook; calls the service.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-005-FE-03 |
| Test first | TC-TEN06-005-E01, TC-TEN06-005-J01 (file `frontend/src/features/policy/hooks/usePolicy.test.ts`); supporting tests without their own id carry story US-TEN06-005 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-13-match-strictness-and-policy.html`, state(s) `main`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN13-01 (main) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN06-005-E01, TC-TEN06-005-J01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN06-005-FE-05 policyKeys

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/policy/hooks/policy.keys.ts` (New) |
| Classes and methods | policyKeys: `detail` |
| What to do | Create the file named above. Query keys.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-005-FE-03 |
| Test first | no case of its own (file `frontend/src/features/policy/hooks/policy.keys.test.ts`); supporting tests without their own id carry story US-TEN06-005 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-13-match-strictness-and-policy.html`, state(s) `main`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN13-01 (main) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN06-005-FE-06 policyService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/policy/services/policy.service.ts` (New) |
| Classes and methods | policyService: `getPolicy`, `savePolicy` |
| What to do | Create the file named above. The only caller of `lib/api-client.ts`; `savePolicy` is filled in story 007.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-005-FE-03 |
| Test first | TC-TEN06-005-E01, TC-TEN06-005-J01 (file `frontend/src/features/policy/services/policy.service.test.ts`); supporting tests without their own id carry story US-TEN06-005 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-13-match-strictness-and-policy.html`, state(s) `main`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN13-01 (main) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN06-005-E01, TC-TEN06-005-J01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN06-005-FE-07 PolicyValues, PolicyRanges, PolicyChange

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/policy/types/policy.types.ts` (New) |
| Classes and methods | PolicyValues, PolicyRanges, PolicyChange |
| What to do | Create the file named above. <br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-005-FE-03 |
| Test first | TC-TEN06-005-E01, TC-TEN06-005-J01 (file `frontend/src/features/policy/types/policy.types.test.ts`); supporting tests without their own id carry story US-TEN06-005 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-13-match-strictness-and-policy.html`, state(s) `main`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN13-01 (main) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN06-005-E01, TC-TEN06-005-J01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN06-005-FE-08 public door

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/policy/index.ts` (Extend) (skeleton, `export {}`) |
| Classes and methods | (public door): `export MatchPolicyPage` |
| What to do | Extend the file named above. <br>Export only the names listed; nothing else leaves the folder (rule B17). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-005-FE-03 |
| Test first | no case of its own (file `frontend/src/features/policy/index.test.ts`); supporting tests without their own id carry story US-TEN06-005 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-13-match-strictness-and-policy.html`, state(s) `main`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN13-01 (main) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | its supporting test passes and the cases that use it still pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN06-005-FE-01 | - | - | `frontend/src/app/` | 6.1 Slice A |
| ST-TEN06-005-FE-02 | - | - | `frontend/src/constants/addressMap.ts` | 6.1 Slice A |
| ST-TEN06-005-FE-03 | TEN06-005-AC01, TEN06-005-AC02 | TC-TEN06-005-E01, TC-TEN06-005-E02, TC-TEN06-005-J01, TC-TEN06-005-J02 | `frontend/src/features/policy/components/MatchPolicyPage/MatchPolicyPage.tsx` | 6.1 Slice A |
| ST-TEN06-005-FE-04 | TEN06-005-AC01 | TC-TEN06-005-E01, TC-TEN06-005-J01 | `frontend/src/features/policy/hooks/usePolicy.ts` | 6.1 Slice A |
| ST-TEN06-005-FE-05 | - | - | `frontend/src/features/policy/hooks/policy.keys.ts` | 6.1 Slice A |
| ST-TEN06-005-FE-06 | TEN06-005-AC01 | TC-TEN06-005-E01, TC-TEN06-005-J01 | `frontend/src/features/policy/services/policy.service.ts` | 6.1 Slice A |
| ST-TEN06-005-FE-07 | TEN06-005-AC01 | TC-TEN06-005-E01, TC-TEN06-005-J01 | `frontend/src/features/policy/types/policy.types.ts` | 6.1 Slice A |
| ST-TEN06-005-FE-08 | - | - | `frontend/src/features/policy/index.ts` | 6.1 Slice A |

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
| B8 | Q-004 one value per company or per site | Confirm T-D5 before build | Open |
| DR-06 | ST-TEN06-005-FE-02: the LLD says New (shared; extend if another epic made it first) | Written as the register says (DR-06): Extend: EPIC-LGN-01 builds the address map first. | Decided: the register applies (5 Dec 2026) |
| T-1 | The LLD reserves no card for the Playwright (E) and UX specs of the front-end stories TEN06-005 to 012 | Suggested: write the E and UX cases in one spec file `frontend/tests/e2e/policy-page.spec.ts` (and `tests/ux`), added through the test-pack card of each story; no new ID. | Open |
| P-1 | Pseudo-code (pass 2 of the LLD) does not exist yet | Cards point to the LLD steps tables; add the pseudo-code file path to each card when pass 2 is accepted. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of the story, written from the LLD v0.1 and the decision register. | Deepmindz |
