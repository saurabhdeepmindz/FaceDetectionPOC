# Sub-tasks US-TEN07-009 No results and Clear filters

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; black text is stated in the story, the LLD, the decision register or agreed.{/blue}

## 1. Purpose and status

This document gives the developer one card for every sub-task the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test to write first and when it is done. IDs are fixed by the LLD and are not changed here.

| Item | Value |
|---|---|
| Story | US-TEN07-009 No results and Clear filters (front end) |
| Epic | EPIC-TEN-07 Audit log (screen TEN-14, module M007) |
| Built from | `LLD-EPIC-TEN-07-audit-log-v0.1.md` (slices 6.6); `stories.json` of the epic; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Sub-tasks | 1 (`ST-TEN07-009-FE-01` to `ST-TEN07-009-FE-01`) |
| Acceptance criteria | 2 (0 security) |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD table its method steps come from |
| Closing card (test pack) | `ST-TEN07-009-FE-01` |
| Version | v0.1 draft, 5 December 2026 |

## 2. Acceptance criteria and tests

Test letters: J = Vitest unit test; E = Playwright end-to-end test; S = security test (one per security criterion); C = contract test (one per story, listed on the closing card). Test-case id form `TC-TEN07-009-<letter><nn>`.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN07-009-AC01 | AC-TEN-14-07 | Given no row matches, when the filters are applied, then the page shows 'No results - No check matches these filters. Widen the time range or clear a filter.' and a Clear filters button that restores the unfiltered list. | TC-TEN07-009-J01, TC-TEN07-009-E01 | `ST-TEN07-009-FE-01` |
| TEN07-009-AC02 | AC-TEN-14-11 | Given a period older than 3 months is asked for, when the server returns no entry, then the page states that cloud-hosted logs are kept for 3 months. | TC-TEN07-009-J02, TC-TEN07-009-E02 | `ST-TEN07-009-FE-01` |

This story has no security criterion of its own (display of a message and a filter reset only; no input beyond the filters of US-TEN07-008 and no restricted action). No S test is listed.

## 3. What must exist first

**Sub-tasks of other stories this story builds on**

None. This story starts from its own cards and the platform pieces below.

**Platform and other-epic pieces (reuse, never rebuilt here)**

| Piece | Owner | Used by | If not built yet |
|---|---|---|---|
| `EmptyState` | EPIC-TEN-01 | `FE-01` | Stand-in of LLD section 8 (fake in `tests/`) |

This epic reserves no foundation sub-task (`ST-TEN07-000-..` does not exist in the LLD); the thin foundation of LLD 6.0 is reuse of platform and shared pieces.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-TEN07-009-FE-01` | all: E01, E02, J01, J02 (red) | `LogsEmptyState`: message, Clear filters |

## 5. The sub-tasks

### ST-TEN07-009-FE-01 LogsEmptyState

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/monitoring/components/LogsEmptyState/LogsEmptyState.tsx` - New |
| Classes and methods | `LogsEmptyState`: message, Clear filters |
| What to do | 1. Write the component named in the class row; show every value as a text node (no `dangerouslySetInnerHTML`).<br>2. Take styles from the ported classes of the HF page, no inline colours. |
| Depends on | Reuse EmptyState (EPIC-TEN-01) |
| Test first | Closing card: write all test cases of this story first, red: E01, E02, J01, J02. J in Vitest `*.test.tsx` beside each component or hook (LLD: a component folder row also stands for its `index.ts` and `*.test.tsx`). E in `frontend/tests/e2e/audit-log/no-results.spec.ts`. C in `frontend/tests/contract/audit-log/no-results.contract.spec.ts`. UX in `frontend/tests/ux/audit-log.ux.spec.ts`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (Slice F: front end, screen TEN-14), file table row of `ST-TEN07-009-FE-01` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-14-audit-log-viewer.html`; block: No-results block (message, Clear filters); state: no-results; test ids: UX-TEN14-no-results |
| Decision register | DR-06: `EmptyState` is built by EPIC-TEN-01; this component builds on it. |
| Done when | the tests E01, E02, J01, J02 of story 009 pass; the UX test of its states passes (or an accepted difference is recorded); file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

## 6. Trace

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-TEN07-009-FE-01` | TEN07-009-AC01, TEN07-009-AC02 | E01, E02, J01, J02 | `LogsEmptyState.tsx` | 6.6 |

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
| 1 | The LLD reserves no separate test sub-task for this story. The closing card is `ST-TEN07-009-FE-01`; test file paths are Suggested (LLD section 10 names the tools only). | {blue}Keep the closing card as chosen; if the team wants test sub-tasks, add them at sprint planning without changing a reserved id.{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task, pseudo-code pending (pass 2) | Deepmindz |
