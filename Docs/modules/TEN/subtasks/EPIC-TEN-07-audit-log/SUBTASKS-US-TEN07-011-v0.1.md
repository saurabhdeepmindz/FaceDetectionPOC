# Sub-tasks US-TEN07-011 Export CSV button

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; black text is stated in the story, the LLD, the decision register or agreed.{/blue}

## 1. Purpose and status

This document gives the developer one card for every sub-task the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test to write first and when it is done. IDs are fixed by the LLD and are not changed here.

| Item | Value |
|---|---|
| Story | US-TEN07-011 Export CSV button (front end) |
| Epic | EPIC-TEN-07 Audit log (screen TEN-14, module M007) |
| Built from | `LLD-EPIC-TEN-07-audit-log-v0.1.md` (slices 6.6); `stories.json` of the epic; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Sub-tasks | 2 (`ST-TEN07-011-FE-01` to `ST-TEN07-011-FE-02`) |
| Acceptance criteria | 2 (1 security) |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD table its method steps come from |
| Closing card (test pack) | `ST-TEN07-011-FE-02` |
| Version | v0.1 draft, 5 December 2026 |

## 2. Acceptance criteria and tests

Test letters: J = Vitest unit test; E = Playwright end-to-end test; S = security test (one per security criterion); C = contract test (one per story, listed on the closing card). Test-case id form `TC-TEN07-011-<letter><nn>`.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN07-011-AC01 | AC-TEN-14-09 | Given the filters chosen, when the administrator presses Export CSV, then a CSV of the same filtered rows is downloaded and the page says 'CSV exported - The log for the chosen filters is downloaded as CSV (P-D9).' | TC-TEN07-011-J01, TC-TEN07-011-E01 | `ST-TEN07-011-FE-01`, `ST-TEN07-011-FE-02` |
| TEN07-011-AC02 | AC-SEC-TEN-14-11 | {blue}Given an export for a very large period, when the server refuses it as too large, then the page asks the administrator to narrow the period or filters and downloads nothing. | TC-TEN07-011-S01 | `ST-TEN07-011-FE-01` |

Each security test (S) is written first from the criterion's Given / When / Then as a placeholder that becomes real as the control cards are built. It runs in the security suite and saves under `.../test-results/security/`.

## 3. What must exist first

**Sub-tasks of other stories this story builds on**

| Needs | Used by | Why |
|---|---|---|
| `ST-TEN07-008-FE-02` (LogFilterBar.tsx) | `ST-TEN07-011-FE-02` | `LogFilterBar`: `onChange`, `onClear`; built on the shared `FilterBar` |

**Platform and other-epic pieces (reuse, never rebuilt here)**

| Piece | Owner | Used by | If not built yet |
|---|---|---|---|
| `Toast` | console ui kit (EPIC-LGN-01) | `FE-02` | Stand-in of LLD section 8 (fake in `tests/`) |

This epic reserves no foundation sub-task (`ST-TEN07-000-..` does not exist in the LLD); the thin foundation of LLD 6.0 is reuse of platform and shared pieces.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-TEN07-011-FE-02` | all: E01, J01, S01 (red) | `LogFilterBar.onExport` |
| 2 | `ST-TEN07-011-FE-01` | E01, J01, S01 | `useExportLogs()` (one press, one export; disabled while running) |

## 5. The sub-tasks

### ST-TEN07-011-FE-01 useExportLogs()

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/hooks/useExportLogs.ts` - New |
| Classes and methods | `useExportLogs()` (one press, one export; disabled while running) |
| What to do | 1. Write the hook named in the class row on top of the service; it holds loading, error and data state. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: E01 in `frontend/tests/e2e/audit-log/export-button.spec.ts`; J01 in Vitest `*.test.tsx` beside each component or hook (LLD: a component folder row also stands for its `index.ts` and `*.test.tsx`); S01 in `frontend/tests/e2e/audit-log/security.spec.ts`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (Slice F: front end, screen TEN-14), file table row of `ST-TEN07-011-FE-01` |
| OWASP | A04 · AC-SEC-TEN-14-11 · the page asks the administrator to narrow the period or filters and downloads nothing (built here for this story; the LLD 7a row sits on another card) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-14-audit-log-viewer.html`; not a drawn block (hook; the toast text it triggers); the screen it supports is proved by UX-TEN14-export-toast |
| Done when | the tests E01, J01, S01 of story 011 pass; the security test S01 of AC-SEC-TEN-14-11 passes, and `@owasp A04 AC-SEC-TEN-14-11` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Late call: an export that is on its way when the session ends is dropped and no file is saved |

### ST-TEN07-011-FE-02 LogFilterBar.onExport

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/monitoring/components/LogFilterBar/LogFilterBar.tsx` - New (same file) |
| Classes and methods | `LogFilterBar.onExport` |
| What to do | 1. Disable the button<br>2. `useExportLogs` sends the same filters as GET values<br>3. on success save the file and show the toast<br>4. EXPORT_TOO_LARGE shows "narrow the filters"<br>5. enable the button |
| Depends on | `ST-TEN07-008-FE-02`; `ST-TEN07-011-FE-01`; Reuse Toast (console ui kit (EPIC-LGN-01)) |
| Test first | Closing card: write all test cases of this story first, red: E01, J01, S01. J in Vitest `*.test.tsx` beside each component or hook (LLD: a component folder row also stands for its `index.ts` and `*.test.tsx`). E in `frontend/tests/e2e/audit-log/export-button.spec.ts`. S in `frontend/tests/e2e/audit-log/security.spec.ts`. C in `frontend/tests/contract/audit-log/export-button.contract.spec.ts`. UX in `frontend/tests/ux/audit-log.ux.spec.ts`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (Slice F: front end, screen TEN-14), steps table `LogFilterBar.onExport` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-14-audit-log-viewer.html`; block: Export CSV button (`data-csv`) and toast CSV exported; state: main; test ids: UX-TEN14-export-toast |
| Decision register | DR-20 v0.2: the Export CSV control is shown to a Viewer too (as LLD). |
| Done when | the tests E01, J01 of story 011 pass; the UX test of its states passes (or an accepted difference is recorded); file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

## 6. Trace

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-TEN07-011-FE-01` | TEN07-011-AC01, TEN07-011-AC02 | E01, J01, S01 | `useExportLogs.ts` | 6.6 |
| `ST-TEN07-011-FE-02` | TEN07-011-AC01 | E01, J01 | `LogFilterBar.tsx` | 6.6 |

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
| 1 | `ST-TEN07-011-FE-02`: DR-20 v0.2: the Export CSV control is shown to a Viewer too (as LLD). | Register agrees with the LLD | Register |
| 2 | TBD-Future: export size limit (Appendix B point 6) | {blue}Message for EXPORT_TOO_LARGE Generic "narrow the filters" Product owner{/blue} | Open |
| 3 | The LLD reserves no separate test sub-task for this story. The closing card is `ST-TEN07-011-FE-02`; test file paths are Suggested (LLD section 10 names the tools only). | {blue}Keep the closing card as chosen; if the team wants test sub-tasks, add them at sprint planning without changing a reserved id.{/blue} | Open |
| 4 | Decided 5 Dec 2026: Viewer may export (DR-20 v0.2); story and HF text stand. | {blue}No change to the cards.{/blue} | Decided |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task, pseudo-code pending (pass 2) | Deepmindz |
