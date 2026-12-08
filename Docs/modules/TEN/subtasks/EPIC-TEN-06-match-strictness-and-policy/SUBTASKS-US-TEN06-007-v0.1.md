# Sub-tasks US-TEN06-007 Save changes and the 'Saved, change recorded' confirmation

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As a Tenant Administrator I save my changes and see at once who changed what from which value to which. This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN06-007 Save changes and the 'Saved, change recorded' confirmation |
| Epic | EPIC-TEN-06 Match strictness and policy |
| Story type and size | FE (front end), size Medium |
| Actor and trigger | Tenant Administrator. The administrator presses Save changes. |
| Built from | `stories.json` (US-TEN06-007); LLD `LLD-EPIC-TEN-06-match-strictness-and-policy-v0.1.md` (6.2 Slice B); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns none; uses C-TEN06-02 |
| FRD | FR-009.1, FR-009.4 |
| Sub-tasks | 4 (FE-01 to FE-04) |
| Acceptance criteria | 4 (3 functional, 1 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN06-007-<letter><nn>`. J = unit test (Vitest), E = end-to-end (Playwright); S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN06-007-AC01 | AC-TEN-13-02 | Given a value inside the allowed range, when the administrator presses Save changes, then the page shows 'Saved, change recorded' and the toast 'Saved - The change is recorded.'; the next check uses the new value. | TC-TEN06-007-J01, TC-TEN06-007-E01 | FE-01, FE-02, FE-03, FE-04 |
| TEN06-007-AC02 | AC-TEN-13-09 | {blue}Given a saved change, when the page confirms it, then the confirmation names the user, the date and time, the old and the new value, for example 'Meera Nair changed match strictness from 0.40 to 0.42 on 05-Dec-2026 at 10:12.' | TC-TEN06-007-J02, TC-TEN06-007-E02 | FE-04 |
| TEN06-007-AC03 | AC-TEN-13-10 | {blue}Given a save in which no value differs from the stored one, when the administrator presses Save changes, then the page says nothing changed and shows no change record. | TC-TEN06-007-J03, TC-TEN06-007-E03 | FE-03, FE-04 |
| TEN06-007-AC04 | AC-SEC-TEN-13-07 | {blue}Given Save changes pressed twice, when the second press happens, then the button is already disabled and only one save is sent with one idempotency key. | TC-TEN06-007-S01 (security) | FE-02, FE-03 |

Contract checks (C): the LLD test plan counts 1 for this story, named `TC-TEN06-007-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN06-007-FE-03. LLD counts for this story: J 3, P 0, E 3, C 1, S 1.

## 3. What must exist first

This epic reserves no foundation sub-task (story number 000). What every slice stands on is the thin foundation of LLD section 6.0. Each item is built by another epic, so it is not a card here; until it exists the stand-in below is used in the tests.

| Item | Owner | Stand-in until it exists |
|---|---|---|
| Front-end frame `TenantShell`, `components/ui` Button, Input, Select, Alert, `lib/api-client.ts`, session store | Shell and sign-in epics (first one to need them) | None needed for tests: Vitest renders components with a test wrapper |
| Ported stylesheet: HF tokens `hf-tokens.css`, `hf-ui.css` as `frontend/tokens/` and Tailwind classes (rule F11) | Shell epic | Tokens copied from the HF assets |

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN06-007-FE-03: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN06-007-FE-03 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN06-007-FE-01 | TC-TEN06-007-E01, TC-TEN06-007-J01 | `frontend/src/features/policy/schemas/policySchema.ts`: policySchema |
| 3 | ST-TEN06-007-FE-02 | TC-TEN06-007-E01, TC-TEN06-007-J01, TC-TEN06-007-S01 | `frontend/src/features/policy/hooks/useSavePolicy.ts`: useSavePolicy |
| 4 | ST-TEN06-007-FE-03 | TC-TEN06-007-E01, TC-TEN06-007-E03, TC-TEN06-007-J01, TC-TEN06-007-J03, TC-TEN06-007-S01 | `frontend/src/features/policy/components/MatchPolicyPage/MatchPolicyPage.tsx`: MatchPolicyPage |
| 5 | ST-TEN06-007-FE-04 | TC-TEN06-007-E01, TC-TEN06-007-E02, TC-TEN06-007-E03, TC-TEN06-007-J01, TC-TEN06-007-J02, TC-TEN06-007-J03 | `frontend/src/features/policy/components/PolicyMessages/PolicyMessages.tsx`: PolicyMessages |

## 5. The sub-tasks

### ST-TEN06-007-FE-01 policySchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/policy/schemas/policySchema.ts` (New) |
| Classes and methods | policySchema: `parse` |
| What to do | Create the file named above. Same checks as the server for convenience (not the control).<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-007-FE-03 |
| Test first | TC-TEN06-007-E01, TC-TEN06-007-J01 (file `frontend/src/features/policy/schemas/policySchema.test.ts`); supporting tests without their own id carry story US-TEN06-007 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-13-match-strictness-and-policy.html`, state(s) `main`, `saved`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN13-01 (main), UX-TEN13-02 (saved) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN06-007-E01, TC-TEN06-007-J01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN06-007-FE-02 useSavePolicy

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/policy/hooks/useSavePolicy.ts` (New) |
| Classes and methods | useSavePolicy: `mutate`, `newIdempotencyKey` |
| What to do | Create the file named above. TanStack mutation; one key per press.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-007-FE-03 |
| Test first | TC-TEN06-007-E01, TC-TEN06-007-J01, TC-TEN06-007-S01 (file `frontend/src/features/policy/hooks/useSavePolicy.test.ts`); supporting tests without their own id carry story US-TEN06-007 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-13-match-strictness-and-policy.html`, state(s) `main`, `saved`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN13-01 (main), UX-TEN13-02 (saved) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN06-007-E01, TC-TEN06-007-J01, TC-TEN06-007-S01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN06-007-FE-03 MatchPolicyPage

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/policy/components/MatchPolicyPage/MatchPolicyPage.tsx` (Extend) (same file as 005) (method handleSave) |
| Classes and methods | MatchPolicyPage: `handleSave` |
| What to do | Extend the file named above. Disables the button while saving; sends one request with one key.<br>Method steps (from the LLD, plain words):<br>1. `policySchema.parse` (field messages, send nothing on error).<br>2. Disable the button.<br>3. `useSavePolicy.mutate` with a fresh Idempotency-Key.<br>4. On 200 `changed` show `showSaved`; `changed=false` show the unchanged note; on 400 call `showFieldErrors`; on 401 `handleError`.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7).<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | ST-TEN06-005-FE-03 (same file, created first); ST-TEN06-007-FE-02 (useSavePolicy); ST-TEN06-007-FE-01 (policySchema); ST-TEN06-007-FE-04 (PolicyMessages) |
| Test first | All cases: TC-TEN06-007-J01, TC-TEN06-007-E01, TC-TEN06-007-J02, TC-TEN06-007-E02, TC-TEN06-007-J03, TC-TEN06-007-E03, TC-TEN06-007-S01; contract checks TC-TEN06-007-C01. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `frontend/tests/e2e/`, security cases (S) in `frontend/tests/e2e/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, steps table `MatchPolicyPage.handleSave` |
| OWASP | A04 · AC-SEC-TEN-13-07 · Button disabled while saving; one request with one key per press |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-13-match-strictness-and-policy.html`, state(s) `main`, `saved`; draws: Save changes and Cancel (`adm-only`); proved by UX-TEN13-01 (main), UX-TEN13-02 (saved) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S01` of `AC-SEC-TEN-13-07` passes, and `@owasp A04 AC-SEC-TEN-13-07` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that; the UX test of its states passes (or an accepted difference is recorded); the results are saved under `test-results/`. |

### ST-TEN06-007-FE-04 PolicyMessages

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/policy/components/PolicyMessages/PolicyMessages.tsx` (New) + index.ts |
| Classes and methods | PolicyMessages: `render`, `showSaved` |
| What to do | Create the file named above. HF blocks `alert success` (Saved, change recorded) and `alert danger` (Value outside the allowed range). Text from the server is drawn as text.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-007-FE-03 |
| Test first | TC-TEN06-007-E01, TC-TEN06-007-E02, TC-TEN06-007-E03, TC-TEN06-007-J01, TC-TEN06-007-J02, TC-TEN06-007-J03 (file `frontend/src/features/policy/components/PolicyMessages/PolicyMessages.test.tsx`); supporting tests without their own id carry story US-TEN06-007 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-13-match-strictness-and-policy.html`, state(s) `main`, `saved`; draws: `alert success`: "Saved, change recorded" with user, old and new value, date and time; proved by UX-TEN13-01 (main), UX-TEN13-02 (saved) |
| Prevention checks | Date rule: the date and time of the confirmation use the shared time helper; test with the clock at 23:00 local time. Other prevention rows: not applicable to this card. |
| Done when | tests TC-TEN06-007-E01, TC-TEN06-007-E02, TC-TEN06-007-E03, TC-TEN06-007-J01, TC-TEN06-007-J02, TC-TEN06-007-J03 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN06-007-FE-01 | TEN06-007-AC01 | TC-TEN06-007-E01, TC-TEN06-007-J01 | `frontend/src/features/policy/schemas/policySchema.ts` | 6.2 Slice B |
| ST-TEN06-007-FE-02 | TEN06-007-AC01, TEN06-007-AC04 | TC-TEN06-007-E01, TC-TEN06-007-J01, TC-TEN06-007-S01 | `frontend/src/features/policy/hooks/useSavePolicy.ts` | 6.2 Slice B |
| ST-TEN06-007-FE-03 | TEN06-007-AC01, TEN06-007-AC03, TEN06-007-AC04 | TC-TEN06-007-E01, TC-TEN06-007-E03, TC-TEN06-007-J01, TC-TEN06-007-J03, TC-TEN06-007-S01 | `frontend/src/features/policy/components/MatchPolicyPage/MatchPolicyPage.tsx` | 6.2 Slice B |
| ST-TEN06-007-FE-04 | TEN06-007-AC01, TEN06-007-AC02, TEN06-007-AC03 | TC-TEN06-007-E01, TC-TEN06-007-E02, TC-TEN06-007-E03, TC-TEN06-007-J01, TC-TEN06-007-J02, TC-TEN06-007-J03 | `frontend/src/features/policy/components/PolicyMessages/PolicyMessages.tsx` | 6.2 Slice B |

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
| T-1 | The LLD reserves no card for the Playwright (E) and UX specs of the front-end stories TEN06-005 to 012 | Suggested: write the E and UX cases in one spec file `frontend/tests/e2e/policy-page.spec.ts` (and `tests/ux`), added through the test-pack card of each story; no new ID. | Open |
| P-1 | Pseudo-code (pass 2 of the LLD) does not exist yet | Cards point to the LLD steps tables; add the pseudo-code file path to each card when pass 2 is accepted. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of the story, written from the LLD v0.1 and the decision register. | Deepmindz |
