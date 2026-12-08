# Sub-tasks US-TEN07-012 Retention note

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; black text is stated in the story, the LLD, the decision register or agreed.{/blue}

## 1. Purpose and status

This document gives the developer one card for every sub-task the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test to write first and when it is done. IDs are fixed by the LLD and are not changed here.

| Item | Value |
|---|---|
| Story | US-TEN07-012 Retention note (front end) |
| Epic | EPIC-TEN-07 Audit log (screen TEN-14, module M007) |
| Built from | `LLD-EPIC-TEN-07-audit-log-v0.1.md` (slices 6.6); `stories.json` of the epic; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Sub-tasks | 1 (`ST-TEN07-012-FE-01` to `ST-TEN07-012-FE-01`) |
| Acceptance criteria | 3 (0 security) |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD table its method steps come from |
| Closing card (test pack) | `ST-TEN07-012-FE-01` |
| Version | v0.1 draft, 5 December 2026 |

## 2. Acceptance criteria and tests

Test letters: J = Vitest unit test; E = Playwright end-to-end test; S = security test (one per security criterion); C = contract test (one per story, listed on the closing card). Test-case id form `TC-TEN07-012-<letter><nn>`.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN07-012-AC01 | AC-TEN-14-11 | Given the cloud-hosted service, when the page is shown, then the foot says 'Cloud-hosted logs are kept for 3 months.' | TC-TEN07-012-J01, TC-TEN07-012-E01 | `ST-TEN07-012-FE-01` |
| TEN07-012-AC02 | AC-TEN-14-13 | {blue}Given an on-premise delivery, when the note is shown, then it says 'On-premise delivery keeps the same 3 months until ABC says otherwise (T-D4).' and shows the configured period when ABC has changed it. | TC-TEN07-012-J02, TC-TEN07-012-E02 | `ST-TEN07-012-FE-01` |
| TEN07-012-AC03 | AC-TEN-14-14 | {blue}Given an employee whose face data was deleted, when the note is read, then it says 'After an employee's face data is deleted, earlier records stay for this period and show the employee ID only (T-D6).' | TC-TEN07-012-J03, TC-TEN07-012-E03 | `ST-TEN07-012-FE-01` |

This story has no security criterion of its own (static note and one number from the server; no input and no restricted action). No S test is listed.

## 3. What must exist first

**Sub-tasks of other stories this story builds on**

None. This story starts from its own cards and the platform pieces below.

**Platform and other-epic pieces (reuse, never rebuilt here)**

None named in this story's cards.

This epic reserves no foundation sub-task (`ST-TEN07-000-..` does not exist in the LLD); the thin foundation of LLD 6.0 is reuse of platform and shared pieces.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-TEN07-012-FE-01` | all: E01, E02, E03, J01, J02, J03 (red) | `RetentionNote.render(months)` |

## 5. The sub-tasks

### ST-TEN07-012-FE-01 RetentionNote.render(months)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/monitoring/components/RetentionNote/RetentionNote.tsx` - New |
| Classes and methods | `RetentionNote.render(months)` |
| What to do | 1. Three sentences<br>2. months from `meta.retention_months`, else 3 |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Closing card: write all test cases of this story first, red: E01, E02, E03, J01, J02, J03. J in Vitest `*.test.tsx` beside each component or hook (LLD: a component folder row also stands for its `index.ts` and `*.test.tsx`). E in `frontend/tests/e2e/audit-log/retention-note.spec.ts`. C in `frontend/tests/contract/audit-log/retention-note.contract.spec.ts`. UX in `frontend/tests/ux/audit-log.ux.spec.ts`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (Slice F: front end, screen TEN-14), steps table `RetentionNote.render` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-14-audit-log-viewer.html`; block: Card foot (retention sentences); state: main; test ids: UX-TEN14-main |
| Done when | the tests E01, E02, E03, J01, J02, J03 of story 012 pass; the UX test of its states passes (or an accepted difference is recorded); file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Date rule: uses the shared day helper (`ClockService` (libs/common) on the server, `lib/time.ts` in the browser); a test with the clock at 23:00 local time and one at the 00:00 IST edge. Rollback test, credential question and late call: not applicable unless named above |

## 6. Trace

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-TEN07-012-FE-01` | TEN07-012-AC01, TEN07-012-AC02, TEN07-012-AC03 | E01, E02, E03, J01, J02, J03 | `RetentionNote.tsx` | 6.6 |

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
| 1 | TBD-Future: on-premise retention (Q-003, Appendix B point 2) | {blue}`meta.retention_months` 3 months text ABC{/blue} | Open |
| 2 | The LLD reserves no separate test sub-task for this story. The closing card is `ST-TEN07-012-FE-01`; test file paths are Suggested (LLD section 10 names the tools only). | {blue}Keep the closing card as chosen; if the team wants test sub-tasks, add them at sprint planning without changing a reserved id.{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task, pseudo-code pending (pass 2) | Deepmindz |
