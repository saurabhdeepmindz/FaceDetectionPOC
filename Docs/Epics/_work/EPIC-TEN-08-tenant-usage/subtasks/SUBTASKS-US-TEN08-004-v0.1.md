# Sub-tasks US-TEN08-004 Checks per day, month total and the No usage yet state

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; black text is stated in the story, the LLD, the decision register or agreed.{/blue}

## 1. Purpose and status

This document gives the developer one card for every sub-task the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test to write first and when it is done. IDs are fixed by the LLD and are not changed here.

| Item | Value |
|---|---|
| Story | US-TEN08-004 Checks per day, month total and the No usage yet state (front end) |
| Epic | EPIC-TEN-08 Tenant usage (screen TEN-15, module M002) |
| Built from | `LLD-EPIC-TEN-08-tenant-usage-v0.1.md` (slices 6.3); `stories.json` of the epic; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Sub-tasks | 5 (`ST-TEN08-004-FE-01` to `ST-TEN08-004-FE-05`) |
| Acceptance criteria | 4 (0 security) |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD table its method steps come from |
| Closing card (test pack) | `ST-TEN08-004-FE-04` |
| Version | v0.1 draft, 5 December 2026 |

## 2. Acceptance criteria and tests

Test letters: J = Vitest unit test; E = Playwright end-to-end test; S = security test (one per security criterion); C = contract test (one per story, listed on the closing card). Test-case id form `TC-TEN08-004-<letter><nn>`.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN08-004.1 | AC-TEN-15-02 | Given checks have been made on several days, when the page loads, then the table lists each day (newest first) with the checks (billable) and the photos received. | TC-TEN08-004-J01, TC-TEN08-004-E01 | `ST-TEN08-004-FE-01`, `ST-TEN08-004-FE-04` |
| TEN08-004.2 | AC-TEN-15-03 | {blue}Given a check made of three photos, when the day is shown, then the table shows the photos received as three times the checks for that check (P-D6), as the server returns them. | TC-TEN08-004-J02, TC-TEN08-004-E02 | `ST-TEN08-004-FE-01`, `ST-TEN08-004-FE-04` |
| TEN08-004.3 | AC-TEN-15-04 | {blue}Given a month is chosen, when the figures are shown, then the page gives the total of that month and each day in it. The HF page has no period control yet (Appendix B point 2); a month selector is suggested. | TC-TEN08-004-J03, TC-TEN08-004-E03 | `ST-TEN08-004-FE-03`, `ST-TEN08-004-FE-04` |
| TEN08-004.4 | AC-TEN-15-06 | Given no check has been made, when the page opens, then it shows No usage yet, says that usage appears after the first check and shows the allowance. | TC-TEN08-004-J04, TC-TEN08-004-E04 | `ST-TEN08-004-FE-02`, `ST-TEN08-004-FE-04`, `ST-TEN08-004-FE-05` |

This story has no security criterion of its own (Display only: no input except an optional month choice that the server validates (US-TEN08-001); no restricted action.). No S test is listed.

## 3. What must exist first

**Sub-tasks of other stories this story builds on**

None. This story starts from its own cards and the platform pieces below.

**Platform and other-epic pieces (reuse, never rebuilt here)**

| Piece | Owner | Used by | If not built yet |
|---|---|---|---|
| `EmptyState` | EPIC-TEN-01 | `FE-02` | Stand-in of LLD section 8 (fake in `tests/`) |

This epic reserves no foundation sub-task (`ST-TEN08-000-..` does not exist in the LLD); the thin foundation of LLD 6.0 is reuse of platform and shared pieces.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-TEN08-004-FE-04` | all: E01, E02, E03, E04, J01, J02, J03, J04 (red) | Playwright: meter 62 percent, days newest first, no usage yet, new allowance |
| 2 | `ST-TEN08-004-FE-01` | E01, E02, J01, J02 | `DailyUsageTable`: Day, Checks (billable), Photos received; month total row |
| 3 | `ST-TEN08-004-FE-02` | E04, J04 | `NoUsageYetState`: No usage yet text and the allowance (uses shared `EmptyState`) |
| 4 | `ST-TEN08-004-FE-03` | E03, J03 | `UsagePeriodPicker`: month choice, optional range (Suggested, Appendix B point 2) |
| 5 | `ST-TEN08-004-FE-05` | E04, J04 | Playwright and axe: one case per HF state (main, no usage yet); meter not by colour alone |

## 5. The sub-tasks

### ST-TEN08-004-FE-01 DailyUsageTable

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/usage/components/DailyUsageTable/` - New |
| Classes and methods | `DailyUsageTable`: Day, Checks (billable), Photos received; month total row |
| What to do | 1. Write the component named in the class row; show every value as a text node (no `dangerouslySetInnerHTML`).<br>2. Take styles from the ported classes of the HF page, no inline colours. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: E01, E02 in `frontend/tests/e2e/tenant-usage/meter-and-table.spec.ts`; J01, J02 in Vitest `*.test.tsx` beside each component or hook. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 (S3 Tenant Usage page: meter, daily table, empty state), file table row of `ST-TEN08-004-FE-01` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-15-tenant-usage.html`; block: Card Checks per day: table Day, Checks (billable), Photos received, note on three photos; state: main; test ids: UX-TEN15-01 (main) |
| Done when | the tests E01, E02, J01, J02 of story 004 pass; the UX test of its states passes (or an accepted difference is recorded); file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-004-FE-02 NoUsageYetState

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/usage/components/NoUsageYetState/` - New |
| Classes and methods | `NoUsageYetState`: No usage yet text and the allowance (uses shared `EmptyState`) |
| What to do | 1. Write the component named in the class row; show every value as a text node (no `dangerouslySetInnerHTML`).<br>2. Take styles from the ported classes of the HF page, no inline colours. |
| Depends on | Reuse EmptyState (EPIC-TEN-01) |
| Test first | Write first: E04 in `frontend/tests/e2e/tenant-usage/meter-and-table.spec.ts`; J04 in Vitest `*.test.tsx` beside each component or hook. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 (S3 Tenant Usage page: meter, daily table, empty state), file table row of `ST-TEN08-004-FE-02` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-15-tenant-usage.html`; block: Card No usage yet: text and allowance; state: no usage yet; test ids: UX-TEN15-02 (no usage yet) |
| Decision register | DR-06: `EmptyState` is built by EPIC-TEN-01; this component uses it. |
| Done when | the tests E04, J04 of story 004 pass; the UX test of its states passes (or an accepted difference is recorded); file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-004-FE-03 UsagePeriodPicker

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/usage/components/UsagePeriodPicker/` - New |
| Classes and methods | `UsagePeriodPicker`: month choice, optional range (Suggested, Appendix B point 2) |
| What to do | 1. Write the component named in the class row; show every value as a text node (no `dangerouslySetInnerHTML`).<br>2. Take styles from the ported classes of the HF page, no inline colours. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: E03 in `frontend/tests/e2e/tenant-usage/meter-and-table.spec.ts`; J03 in Vitest `*.test.tsx` beside each component or hook. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 (S3 Tenant Usage page: meter, daily table, empty state), file table row of `ST-TEN08-004-FE-03` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-15-tenant-usage.html`; block: Month choice and month total (not on the HF page; Suggested in blue, so the visual test leaves it out); state: main; test ids: UX-TEN15-01 (main) |
| Done when | the tests E03, J03 of story 004 pass; the UX test of its states passes (or an accepted difference is recorded); file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Date rule: the month and range go to the server as dates; test with the clock at 23:00 local time and the IST month edge. Credential question: the picker carries a month or two dates only, no code, password or e-mail address |

### ST-TEN08-004-FE-04 meter-and-table.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/tenant-usage/meter-and-table.spec.ts` - New |
| Classes and methods | Playwright: meter 62 percent, days newest first, no usage yet, new allowance |
| What to do | 1. Write the Playwright spec named in the class row; one test per test-case id of the story.<br>2. Use the mock reply of the contract until the real route exists. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Closing card: write all test cases of this story first, red: E01, E02, E03, E04, J01, J02, J03, J04. J in Vitest `*.test.tsx` beside each component or hook. E in `frontend/tests/e2e/tenant-usage/meter-and-table.spec.ts`. C in `frontend/tests/contract/tenant-usage/table.contract.spec.ts`. UX in `frontend/tests/ux/tenant-usage.ux.spec.ts`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 (S3 Tenant Usage page: meter, daily table, empty state), file table row of `ST-TEN08-004-FE-04` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-15-tenant-usage.html`; not a drawn block (Playwright spec of the screen); the screen it supports is proved by UX-TEN15-01 (main), UX-TEN15-02 (no usage yet) |
| Done when | the tests E01, E02, E03, E04, J01, J02, J03, J04 of story 004 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-004-FE-05 tenant-usage.ux.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/ux/tenant-usage.ux.spec.ts` - New |
| Classes and methods | Playwright and axe: one case per HF state (main, no usage yet); meter not by colour alone |
| What to do | 1. Write the screen-state spec named in the class row: one case per HF state, with an accessibility check. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: E04 in `frontend/tests/e2e/tenant-usage/meter-and-table.spec.ts`; J04 in Vitest `*.test.tsx` beside each component or hook. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 (S3 Tenant Usage page: meter, daily table, empty state), file table row of `ST-TEN08-004-FE-05` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-15-tenant-usage.html`; block: whole screen, one case per HF state; state: main, no usage yet; test ids: UX-TEN15-01 (main), UX-TEN15-02 (no usage yet) |
| Done when | the tests E04, J04 of story 004 pass; the UX test of its states passes (or an accepted difference is recorded); file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

## 6. Trace

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-TEN08-004-FE-01` | TEN08-004.1, TEN08-004.2 | E01, E02, J01, J02 | `` | 6.3 |
| `ST-TEN08-004-FE-02` | TEN08-004.4 | E04, J04 | `` | 6.3 |
| `ST-TEN08-004-FE-03` | TEN08-004.3 | E03, J03 | `` | 6.3 |
| `ST-TEN08-004-FE-04` | TEN08-004.1, TEN08-004.2, TEN08-004.3, TEN08-004.4 | E01, E02, E03, E04, J01, J02, J03, J04 | `meter-and-table.spec.ts` | 6.3 |
| `ST-TEN08-004-FE-05` | TEN08-004.4 | E04, J04 | `tenant-usage.ux.spec.ts` | 6.3 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 is not written yet: until it is, build the method from the steps named in the card).
- Test first: write the story's tests (closing card) and the card's own tests before the code, and see them fail.
- Update the LLD with the code in the same change; the LLD and the code never drift.
- Status values of a class block: pseudo -> elaborated -> built. A control class is not marked built before its security test passes and its `@owasp` tag is in the block.
- No secret, photo, template, password or token in a log line, a reply or a test fixture.
- Reuse platform classes by name (EPIC-SEC-01); do not write a second copy. Where the decision register and the LLD differ, the register applies and the card says so.
- Classes stay within 250 lines and methods within 30 lines; routers hold no query and no business rule.

## 8. Open points

| No. | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | Appendix B point 2: period control, month history and chart are not on the HF page | {blue}Month picker and range built as Suggested (blue) in `UsagePeriodPicker`; chart left out.{/blue} | Open |
| 2 | Period control and month total are not on the HF page (Appendix B point 2). | {blue}Built as Suggested (blue); the UX test leaves the picker out.{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task, pseudo-code pending (pass 2) | Deepmindz |
