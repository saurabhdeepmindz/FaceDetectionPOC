# Sub-tasks US-TEN07-013 Viewer: read, filter and export; nothing to change

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; black text is stated in the story, the LLD, the decision register or agreed.{/blue}

## 1. Purpose and status

This document gives the developer one card for every sub-task the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test to write first and when it is done. IDs are fixed by the LLD and are not changed here.

| Item | Value |
|---|---|
| Story | US-TEN07-013 Viewer: read, filter and export; nothing to change (front end) |
| Epic | EPIC-TEN-07 Audit log (screen TEN-14, module M007) |
| Built from | `LLD-EPIC-TEN-07-audit-log-v0.1.md` (slices 6.6); `stories.json` of the epic; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Sub-tasks | 1 (`ST-TEN07-013-FE-01` to `ST-TEN07-013-FE-01`) |
| Acceptance criteria | 3 (1 security) |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD table its method steps come from |
| Closing card (test pack) | `ST-TEN07-013-FE-01` |
| Version | v0.1 draft, 5 December 2026 |

## 2. Acceptance criteria and tests

Test letters: J = Vitest unit test; E = Playwright end-to-end test; S = security test (one per security criterion); C = contract test (one per story, listed on the closing card). Test-case id form `TC-TEN07-013-<letter><nn>`.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN07-013-AC01 | AC-TEN-14-15 | {blue}Given a Viewer, when they open the page, then they can read, filter and export, 'Read only - You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9).' is shown, and nothing on the page changes data. | TC-TEN07-013-J01, TC-TEN07-013-E01 | `ST-TEN07-013-FE-01` |
| TEN07-013-AC02 | AC-TEN-14-04 | Given the page, when the administrator looks for a control to edit or delete an entry, then none exists. | TC-TEN07-013-J02, TC-TEN07-013-E02 | `ST-TEN07-013-FE-01` |
| TEN07-013-AC03 | AC-SEC-TEN-14-02 | {blue}Given a Viewer, when a write or delete on the log is sent anyway, then the page shows the server's refusal and nothing changes; reading and exporting still work. | TC-TEN07-013-S01 | `ST-TEN07-013-FE-01` |

Each security test (S) is written first from the criterion's Given / When / Then as a placeholder that becomes real as the control cards are built. It runs in the security suite and saves under `.../test-results/security/`.

## 3. What must exist first

**Sub-tasks of other stories this story builds on**

None. This story starts from its own cards and the platform pieces below.

**Platform and other-epic pieces (reuse, never rebuilt here)**

| Piece | Owner | Used by | If not built yet |
|---|---|---|---|
| `ViewerNote` | EPIC-TEN-01 | `FE-01` | Stand-in of LLD section 8 (fake in `tests/`) |

This epic reserves no foundation sub-task (`ST-TEN07-000-..` does not exist in the LLD); the thin foundation of LLD 6.0 is reuse of platform and shared pieces.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-TEN07-013-FE-01` | all: E01, E02, J01, J02, S01 (red) | `ViewerBanner.render` (shown for role 20002) |

## 5. The sub-tasks

### ST-TEN07-013-FE-01 ViewerBanner.render

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | Per DR-06 the shared component is `ViewerNote` (built by EPIC-TEN-01) - Reuse; this card wires it into the page. LLD says New `frontend/src/features/monitoring/components/ViewerBanner/ViewerBanner.tsx` |
| Classes and methods | `ViewerBanner.render` (shown for role 20002) |
| What to do | 1. Use the shared `ViewerNote` (EPIC-TEN-01) in place of a component `ViewerBanner`.<br>2. Show it only when the session store says role 20002 (Viewer), with the read-only sentence of this screen; per DR-20 v0.2 it keeps 'and export it' (a Viewer may export).<br>3. The page has no control to edit or delete an entry for any role. |
| Depends on | Reuse ViewerNote (EPIC-TEN-01) |
| Test first | Closing card: write all test cases of this story first, red: E01, E02, J01, J02, S01. J in Vitest `*.test.tsx` beside each component or hook (LLD: a component folder row also stands for its `index.ts` and `*.test.tsx`). E in `frontend/tests/e2e/audit-log/viewer.spec.ts`. S in `frontend/tests/e2e/audit-log/security.spec.ts`. C in `frontend/tests/contract/audit-log/viewer.contract.spec.ts`. UX in `frontend/tests/ux/audit-log.ux.spec.ts`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 (Slice F: front end, screen TEN-14), file table row of `ST-TEN07-013-FE-01` (steps written for this card from the LLD text below the tables) |
| OWASP | A01 · AC-SEC-TEN-14-02 · the page shows the server's refusal and nothing changes; reading and exporting still work (built here for this story; the LLD 7a row sits on another card) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-14-audit-log-viewer.html`; block: Read only note (`viewer-note` with `alert info`); state: viewer; test ids: UX-TEN14-viewer |
| Decision register | DR-06: the one read-only notice is `ViewerNote` built by EPIC-TEN-01; `ViewerBanner` is retired (LLD says `ViewerBanner`). Reuse it with the Viewer sentence of this screen. DR-20 v0.2: the sentence keeps 'and export it' (a Viewer may export, as LLD). |
| Done when | the tests E01, E02, J01, J02, S01 of story 013 pass; the UX test of its states passes (or an accepted difference is recorded); the security test S01 of AC-SEC-TEN-14-02 passes, and `@owasp A01 AC-SEC-TEN-14-02` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

## 6. Trace

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-TEN07-013-FE-01` | TEN07-013-AC01, TEN07-013-AC02, TEN07-013-AC03 | E01, E02, J01, J02, S01 | `ViewerBanner.tsx` | 6.6 |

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
| 1 | `ST-TEN07-013-FE-01`: DR-06: the one read-only notice is `ViewerNote` built by EPIC-TEN-01; `ViewerBanner` is retired (LLD says `ViewerBanner`). Reuse it with the Viewer sentence of this screen. | The register applies; the LLD is corrected in v0.2 | Register |
| 2 | `ST-TEN07-013-FE-01`: DR-20 v0.2: the sentence keeps 'and export it' (a Viewer may export, as LLD). | Register agrees with the LLD | Register |
| 3 | TBD-Future: Viewer rule in the HLD role table (Appendix B point 5) | {blue}Role code in the session store 20002 shows the banner Product owner{/blue} | Open |
| 4 | The LLD reserves no separate test sub-task for this story. The closing card is `ST-TEN07-013-FE-01`; test file paths are Suggested (LLD section 10 names the tools only). | {blue}Keep the closing card as chosen; if the team wants test sub-tasks, add them at sprint planning without changing a reserved id.{/blue} | Open |
| 5 | Decided 5 Dec 2026: Viewer may export (DR-20 v0.2); story and HF text stand. | {blue}No change to the cards.{/blue} | Decided |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task, pseudo-code pending (pass 2) | Deepmindz |
