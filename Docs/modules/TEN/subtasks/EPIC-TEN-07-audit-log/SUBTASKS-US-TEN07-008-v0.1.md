# Sub-tasks US-TEN07-008 Filters: time, employee, group, outcome, reason code

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; black text is stated in the story, the LLD, the decision register or agreed.{/blue}

## 1. Purpose and status

This document gives the developer one card for every sub-task the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test to write first and when it is done. IDs are fixed by the LLD and are not changed here.

| Item | Value |
|---|---|
| Story | US-TEN07-008 Filters: time, employee, group, outcome, reason code (front end) |
| Epic | EPIC-TEN-07 Audit log (screen TEN-14, module M007) |
| Built from | `LLD-EPIC-TEN-07-audit-log-v0.1.md` (slices 6.6); `stories.json` of the epic; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Sub-tasks | 2 (`ST-TEN07-008-FE-01` to `ST-TEN07-008-FE-02`) |
| Acceptance criteria | 3 (1 security) |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD table its method steps come from |
| Closing card (test pack) | `ST-TEN07-008-FE-02` |
| Version | v0.1 draft, 5 December 2026 |

## 2. Acceptance criteria and tests

Test letters: J = Vitest unit test; E = Playwright end-to-end test; S = security test (one per security criterion); C = contract test (one per story, listed on the closing card). Test-case id form `TC-TEN07-008-<letter><nn>`.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN07-008-AC01 | AC-TEN-14-05 | Given the filter bar, when the administrator sets From and To, an Employee ID, a Group (All groups, Pune Plant - Gate 1 and so on), an Outcome (All outcomes, Verified, Refused, Spoof blocked) or a Reason code, alone or together, then only the rows that match all chosen filters are listed. | TC-TEN07-008-J01, TC-TEN07-008-E01 | `ST-TEN07-008-FE-01`, `ST-TEN07-008-FE-02` |
| TEN07-008-AC02 | AC-TEN-14-10 | {blue}Given the page opens without a choice, when it loads, then it shows the current day (00:00 to 23:59), as the page does. | TC-TEN07-008-J02, TC-TEN07-008-E02 | `ST-TEN07-008-FE-02` |
| TEN07-008-AC03 | AC-SEC-TEN-14-06 | Given the server refuses a filter value (an employee ID over 64 characters, a reason code with spaces or symbols, an outcome not on the list, an end before the start), when the reply comes, then the page names the field and shows no rows from that request. | TC-TEN07-008-S01 | `ST-TEN07-008-FE-02` |

Each security test (S) is written first from the criterion's Given / When / Then as a placeholder that becomes real as the control cards are built. It runs in the security suite and saves under `.../test-results/security/`.

## 3. What must exist first

**Sub-tasks of other stories this story builds on**

| Needs | Used by | Why |
|---|---|---|
| `ST-TEN07-007-FE-03` (time.ts) | `ST-TEN07-008-FE-02` | `toUtcIso(istLocal)`, `formatIst(utcIso)`, `todayRangeIst()` |

**Platform and other-epic pieces (reuse, never rebuilt here)**

| Piece | Owner | Used by | If not built yet |
|---|---|---|---|
| `FilterBar` | EPIC-TEN-01 | `FE-02` | Stand-in of LLD section 8 (fake in `tests/`) |

This epic reserves no foundation sub-task (`ST-TEN07-000-..` does not exist in the LLD); the thin foundation of LLD 6.0 is reuse of platform and shared pieces.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-TEN07-008-FE-02` | all: E01, E02, J01, J02, S01 (red) | `LogFilterBar`: `onChange`, `onClear`; built on the shared `FilterBar` |
| 2 | `ST-TEN07-008-FE-01` | E01, J01 | `logFilterSchema` (zod: lengths, characters, end not before start) |

## 5. The sub-tasks

### ST-TEN07-008-FE-01 logFilterSchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/schemas/logFilterSchema.ts` - New |
| Classes and methods | `logFilterSchema` (zod: lengths, characters, end not before start) |
| What to do | 1. Write the zod schema named in the class row; it is a comfort check for the user, the server decides. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: E01 in `frontend/tests/e2e/audit-log/filters.spec.ts`; J01 in Vitest `*.test.tsx` beside each component or hook (LLD: a component folder row also stands for its `index.ts` and `*.test.tsx`). Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (Slice F: front end, screen TEN-14), file table row of `ST-TEN07-008-FE-01` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-14-audit-log-viewer.html`; not a drawn block (zod schema); the screen it supports is proved by UX-TEN14-main |
| Done when | the tests E01, J01 of story 008 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-008-FE-02 LogFilterBar

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/monitoring/components/LogFilterBar/LogFilterBar.tsx` - New |
| Classes and methods | `LogFilterBar`: `onChange`, `onClear`; built on the shared `FilterBar` |
| What to do | 1. Check the value with `logFilterSchema` (comfort only; the server decides)<br>2. show the message beside the field<br>3. on a valid change convert IST input to UTC with `toUtcIso`<br>4. update the filter, which reloads the list |
| Depends on | `ST-TEN07-007-FE-03`; `ST-TEN07-008-FE-01`; Reuse FilterBar (EPIC-TEN-01) |
| Test first | Closing card: write all test cases of this story first, red: E01, E02, J01, J02, S01. J in Vitest `*.test.tsx` beside each component or hook (LLD: a component folder row also stands for its `index.ts` and `*.test.tsx`). E in `frontend/tests/e2e/audit-log/filters.spec.ts`. S in `frontend/tests/e2e/audit-log/security.spec.ts`. C in `frontend/tests/contract/audit-log/filters.contract.spec.ts`. UX in `frontend/tests/ux/audit-log.ux.spec.ts`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (Slice F: front end, screen TEN-14), steps table `LogFilterBar.onChange` |
| OWASP | A03 · AC-SEC-TEN-14-06 · the page names the field and shows no rows from that request (built here for this story; the LLD 7a row sits on another card) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-14-audit-log-viewer.html`; block: Filter row (`toolbar`: two `datetime-local`, Employee ID, Group, Outcome, Reason code); state: main, no-results; test ids: UX-TEN14-main |
| Decision register | DR-06: `FilterBar` is built by EPIC-TEN-01 (LLD says EPIC-TEN-02). |
| Done when | the tests E01, E02, J01, J02, S01 of story 008 pass; the UX test of its states passes (or an accepted difference is recorded); the security test S01 of AC-SEC-TEN-14-06 passes, and `@owasp A03 AC-SEC-TEN-14-06` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Credential question: the filter row carries an employee ID, no code, password or e-mail address; values go as GET query values and not in the page address; markup test: no password input. Date rule: IST input to UTC through `toUtcIso`; test with the clock at 23:00 local time |

## 6. Trace

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-TEN07-008-FE-01` | TEN07-008-AC01 | E01, J01 | `logFilterSchema.ts` | 6.6 |
| `ST-TEN07-008-FE-02` | TEN07-008-AC01, TEN07-008-AC02, TEN07-008-AC03 | E01, E02, J01, J02, S01 | `LogFilterBar.tsx` | 6.6 |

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
| 1 | `ST-TEN07-008-FE-02`: DR-06: `FilterBar` is built by EPIC-TEN-01 (LLD says EPIC-TEN-02). | The register applies; the LLD is corrected in v0.2 | Register |
| 2 | TBD-Future: outcome list (Appendix B point 3) | {blue}`OUTCOME_OPTIONS` Three options Product owner{/blue} | Open |
| 3 | The LLD reserves no separate test sub-task for this story. The closing card is `ST-TEN07-008-FE-02`; test file paths are Suggested (LLD section 10 names the tools only). | {blue}Keep the closing card as chosen; if the team wants test sub-tasks, add them at sprint planning without changing a reserved id.{/blue} | Open |
| 4 | Outcome list: Not matched in the filter (LLD open point 3). | {blue}Add Not matched to the filter after the decision; three options until then.{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task, pseudo-code pending (pass 2) | Deepmindz |
