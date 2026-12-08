# Sub-tasks US-TEN06-006 Match strictness control: slider and number box in step

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As a Tenant Administrator I set match strictness by dragging or typing and see both agree. This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN06-006 Match strictness control: slider and number box in step |
| Epic | EPIC-TEN-06 Match strictness and policy |
| Story type and size | FE (front end), size Low |
| Actor and trigger | Tenant Administrator. The administrator moves the slider or types in the number box. |
| Built from | `stories.json` (US-TEN06-006); LLD `LLD-EPIC-TEN-06-match-strictness-and-policy-v0.1.md` (6.1 Slice A); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns none; uses C-TEN06-01 |
| FRD | FR-009.1 |
| Sub-tasks | 2 (FE-01 to FE-02) |
| Acceptance criteria | 1 (1 functional, 0 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN06-006-<letter><nn>`. J = unit test (Vitest), E = end-to-end (Playwright); S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN06-006-AC01 | AC-TEN-13-04 | Given the slider and the number box, when the administrator moves one, then the other shows the same value; a value that is not a number is refused with a message beside the box. | TC-TEN06-006-J01, TC-TEN06-006-E01 | FE-01, FE-02 |

Contract checks (C): the LLD test plan counts 1 for this story, named `TC-TEN06-006-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN06-006-FE-01. LLD counts for this story: J 1, P 0, E 1, C 1, S 0.

## 3. What must exist first

This epic reserves no foundation sub-task (story number 000). What every slice stands on is the thin foundation of LLD section 6.0. Each item is built by another epic, so it is not a card here; until it exists the stand-in below is used in the tests.

| Item | Owner | Stand-in until it exists |
|---|---|---|
| Front-end frame `TenantShell`, `components/ui` Button, Input, Select, Alert, `lib/api-client.ts`, session store | Shell and sign-in epics (first one to need them) | None needed for tests: Vitest renders components with a test wrapper |
| Ported stylesheet: HF tokens `hf-tokens.css`, `hf-ui.css` as `frontend/tokens/` and Tailwind classes (rule F11) | Shell epic | Tokens copied from the HF assets |

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN06-006-FE-01: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN06-006-FE-01 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN06-006-FE-01 | TC-TEN06-006-E01, TC-TEN06-006-J01 | `frontend/src/features/policy/components/StrictnessSlider/StrictnessSlider.tsx`: StrictnessSlider |
| 3 | ST-TEN06-006-FE-02 | TC-TEN06-006-E01, TC-TEN06-006-J01 | `frontend/src/features/policy/utils/parseNumberInput.ts`: parseNumberInput |

## 5. The sub-tasks

### ST-TEN06-006-FE-01 StrictnessSlider

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/policy/components/StrictnessSlider/StrictnessSlider.tsx` (New) + index.ts |
| Classes and methods | StrictnessSlider: `render`, `handleSlide`, `handleType` |
| What to do | Create the file named above. Range input and number box kept in step. Used twice: match strictness and live-person pass mark.<br>Method steps (from the LLD, plain words):<br>1. Slide: write the number into the box.<br>2. Type: `parseNumberInput` returns a number or an error; on error show the message beside the box and keep the last good value on the slider.<br>3. Call `onChange` with the number.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7).<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | ST-TEN06-006-FE-02 (parseNumberInput) |
| Test first | All cases: TC-TEN06-006-J01, TC-TEN06-006-E01; contract checks TC-TEN06-006-C01. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `frontend/tests/e2e/`, security cases (S) in `frontend/tests/e2e/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, steps table `StrictnessSlider.handleSlide` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-13-match-strictness-and-policy.html`, state(s) `main`; draws: Match strictness: range input and number box, help text with range; proved by UX-TEN13-01 (main) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded); the results are saved under `test-results/`. |

### ST-TEN06-006-FE-02 parseNumberInput

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/policy/utils/parseNumberInput.ts` (New) |
| Classes and methods | parseNumberInput: `parse` |
| What to do | Create the file named above. Returns a number or an error code; text is refused.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN06-006-FE-01 |
| Test first | TC-TEN06-006-E01, TC-TEN06-006-J01 (file `frontend/src/features/policy/utils/parseNumberInput.test.ts`); supporting tests without their own id carry story US-TEN06-006 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-13-match-strictness-and-policy.html`, state(s) `main`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN13-01 (main) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN06-006-E01, TC-TEN06-006-J01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN06-006-FE-01 | TEN06-006-AC01 | TC-TEN06-006-E01, TC-TEN06-006-J01 | `frontend/src/features/policy/components/StrictnessSlider/StrictnessSlider.tsx` | 6.1 Slice A |
| ST-TEN06-006-FE-02 | TEN06-006-AC01 | TC-TEN06-006-E01, TC-TEN06-006-J01 | `frontend/src/features/policy/utils/parseNumberInput.ts` | 6.1 Slice A |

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
