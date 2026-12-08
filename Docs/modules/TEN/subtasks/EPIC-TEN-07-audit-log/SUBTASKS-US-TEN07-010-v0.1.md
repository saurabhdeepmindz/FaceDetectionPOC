# Sub-tasks US-TEN07-010 Detail panel for one check

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; black text is stated in the story, the LLD, the decision register or agreed.{/blue}

## 1. Purpose and status

This document gives the developer one card for every sub-task the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test to write first and when it is done. IDs are fixed by the LLD and are not changed here.

| Item | Value |
|---|---|
| Story | US-TEN07-010 Detail panel for one check (front end) |
| Epic | EPIC-TEN-07 Audit log (screen TEN-14, module M007) |
| Built from | `LLD-EPIC-TEN-07-audit-log-v0.1.md` (slices 6.6); `stories.json` of the epic; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Sub-tasks | 2 (`ST-TEN07-010-FE-01` to `ST-TEN07-010-FE-02`) |
| Acceptance criteria | 3 (1 security) |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD table its method steps come from |
| Closing card (test pack) | `ST-TEN07-010-FE-02` |
| Version | v0.1 draft, 5 December 2026 |

## 2. Acceptance criteria and tests

Test letters: J = Vitest unit test; E = Playwright end-to-end test; S = security test (one per security criterion); C = contract test (one per story, listed on the closing card). Test-case id form `TC-TEN07-010-<letter><nn>`.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN07-010-AC01 | AC-TEN-14-02 | Given a row, when the administrator opens its time, then the panel 'Check at 05-Dec-2026 09:41:07' shows Outcome, Key, Employee, Group, Photos in the check (3, counted as one check), Match score with the strictness used (0.91, strictness 0.42), Live-person score with the pass mark (0.97, pass mark 0.85), and Time taken by step (Decode, Detect, Live-person check, Embed, Search, Record, Total). | TC-TEN07-010-J01, TC-TEN07-010-E01 | `ST-TEN07-010-FE-01`, `ST-TEN07-010-FE-02` |
| TEN07-010-AC02 | AC-TEN-14-03 | Given the panel, when it is read, then it says 'No photo and no face data is shown or kept (FR-012.4).' and shows none. | TC-TEN07-010-J02, TC-TEN07-010-E02 | `ST-TEN07-010-FE-02` |
| TEN07-010-AC03 | AC-SEC-TEN-14-08 | Given a detail whose employee ID or reason text holds markup or script, when it is shown in the panel, then it appears as text and does not run. | TC-TEN07-010-S01 | `ST-TEN07-010-FE-02` |

Each security test (S) is written first from the criterion's Given / When / Then as a placeholder that becomes real as the control cards are built. It runs in the security suite and saves under `.../test-results/security/`.

## 3. What must exist first

**Sub-tasks of other stories this story builds on**

None. This story starts from its own cards and the platform pieces below.

**Platform and other-epic pieces (reuse, never rebuilt here)**

| Piece | Owner | Used by | If not built yet |
|---|---|---|---|
| `StepTimeBar` | EPIC-TEN-10 | `FE-02` | Stand-in of LLD section 8 (fake in `tests/`) |

This epic reserves no foundation sub-task (`ST-TEN07-000-..` does not exist in the LLD); the thin foundation of LLD 6.0 is reuse of platform and shared pieces.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-TEN07-010-FE-02` | all: E01, E02, J01, J02, S01 (red) | `CheckDetailDrawer`: `render`, `onClose`; uses the shared `StepTimeBar` |
| 2 | `ST-TEN07-010-FE-01` | E01, J01 | `useCheckDetail(checkId)` |

## 5. The sub-tasks

### ST-TEN07-010-FE-01 useCheckDetail(checkId)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/hooks/useCheckDetail.ts` - New |
| Classes and methods | `useCheckDetail(checkId)` |
| What to do | 1. Write the hook named in the class row on top of the service; it holds loading, error and data state. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: E01 in `frontend/tests/e2e/audit-log/detail-panel.spec.ts`; J01 in Vitest `*.test.tsx` beside each component or hook (LLD: a component folder row also stands for its `index.ts` and `*.test.tsx`). Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (Slice F: front end, screen TEN-14), file table row of `ST-TEN07-010-FE-01` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-14-audit-log-viewer.html`; not a drawn block (hook); the screen it supports is proved by UX-TEN14-detail-panel |
| Done when | the tests E01, J01 of story 010 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Identifiers in the path: none; the check id is held in memory, not in the address. Late call: a detail reply that arrives after the drawer closed or the session ended is dropped |

### ST-TEN07-010-FE-02 CheckDetailDrawer

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/monitoring/components/CheckDetailDrawer/CheckDetailDrawer.tsx` - New |
| Classes and methods | `CheckDetailDrawer`: `render`, `onClose`; uses the shared `StepTimeBar` |
| What to do | 1. `useCheckDetail(checkId)`<br>2. fields as plain text<br>3. steps drawn by `StepTimeBar`<br>4. line "Total N ms" ({blue}the HF line "on average" is wrong for one check, open point 8{/blue})<br>5. NOT_FOUND shows "entry no longer available" |
| Depends on | `ST-TEN07-010-FE-01`; Reuse StepTimeBar (EPIC-TEN-10) |
| Test first | Closing card: write all test cases of this story first, red: E01, E02, J01, J02, S01. J in Vitest `*.test.tsx` beside each component or hook (LLD: a component folder row also stands for its `index.ts` and `*.test.tsx`). E in `frontend/tests/e2e/audit-log/detail-panel.spec.ts`. S in `frontend/tests/e2e/audit-log/security.spec.ts`. C in `frontend/tests/contract/audit-log/detail-panel.contract.spec.ts`. UX in `frontend/tests/ux/audit-log.ux.spec.ts`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (Slice F: front end, screen TEN-14), steps table `CheckDetailDrawer.render` |
| OWASP | A03 · AC-SEC-TEN-14-08 · Same for the detail panel |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-14-audit-log-viewer.html`; block: Drawer (`drawer`, `dl`, step bar, legend, two muted lines); state: detail-panel-for-one-check; test ids: UX-TEN14-detail-panel |
| Done when | the tests E01, E02, J01, J02, S01 of story 010 pass; the UX test of its states passes (or an accepted difference is recorded); the security test S01 of AC-SEC-TEN-14-08 passes, and `@owasp A03 AC-SEC-TEN-14-08` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

## 6. Trace

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-TEN07-010-FE-01` | TEN07-010-AC01 | E01, J01 | `useCheckDetail.ts` | 6.6 |
| `ST-TEN07-010-FE-02` | TEN07-010-AC01, TEN07-010-AC02, TEN07-010-AC03 | E01, E02, J01, J02, S01 | `CheckDetailDrawer.tsx` | 6.6 |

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
| 1 | The LLD reserves no separate test sub-task for this story. The closing card is `ST-TEN07-010-FE-02`; test file paths are Suggested (LLD section 10 names the tools only). | {blue}Keep the closing card as chosen; if the team wants test sub-tasks, add them at sprint planning without changing a reserved id.{/blue} | Open |
| 2 | HF line 'on average' is wrong for one check (LLD open point 8). | {blue}Write 'Total N ms'.{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task, pseudo-code pending (pass 2) | Deepmindz |
