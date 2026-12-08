# Sub-tasks US-TEN06-011 Viewer: read-only Match Strictness and Policy page

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As a Viewer I can read the values without being able to change them. This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN06-011 Viewer: read-only Match Strictness and Policy page |
| Epic | EPIC-TEN-06 Match strictness and policy |
| Story type and size | FE (front end), size Low |
| Actor and trigger | Viewer. A Viewer reaches the page (the menu hides it; Appendix B point 4). |
| Built from | `stories.json` (US-TEN06-011); LLD `LLD-EPIC-TEN-06-match-strictness-and-policy-v0.1.md` (6.1 Slice A); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns none; uses C-TEN06-01, C-TEN06-02 |
| FRD | FR-009.1, FR-009.3 |
| Sub-tasks | 2 (FE-01 to FE-02) |
| Acceptance criteria | 2 (1 functional, 1 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN06-011-<letter><nn>`. J = unit test (Vitest), E = end-to-end (Playwright); S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN06-011-AC01 | AC-TEN-13-12 | {blue}Given a Viewer who reaches the page, when it opens, then every field is read-only, Save changes and Cancel are not shown, and 'Read only - You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9).' is shown. | TC-TEN06-011-J01, TC-TEN06-011-E01 | FE-01, FE-02 |
| TEN06-011-AC02 | AC-SEC-TEN-13-02 | {blue}Given a Viewer, when a save is still sent, then the page shows the server's refusal and the stored values are unchanged. | TC-TEN06-011-S01 (security) | FE-01 |

Contract checks (C): the LLD test plan counts 2 for this story, named `TC-TEN06-011-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN06-011-FE-02. LLD counts for this story: J 1, P 0, E 1, C 2, S 1.

## 3. What must exist first

This epic reserves no foundation sub-task (story number 000). What every slice stands on is the thin foundation of LLD section 6.0. Each item is built by another epic, so it is not a card here; until it exists the stand-in below is used in the tests.

| Item | Owner | Stand-in until it exists |
|---|---|---|
| Front-end frame `TenantShell`, `components/ui` Button, Input, Select, Alert, `lib/api-client.ts`, session store | Shell and sign-in epics (first one to need them) | None needed for tests: Vitest renders components with a test wrapper |
| Ported stylesheet: HF tokens `hf-tokens.css`, `hf-ui.css` as `frontend/tokens/` and Tailwind classes (rule F11) | Shell epic | Tokens copied from the HF assets |

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN06-011-FE-02: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN06-011-FE-02 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN06-011-FE-01 | TC-TEN06-011-E01, TC-TEN06-011-J01, TC-TEN06-011-S01 | `frontend/src/features/monitoring/components/ViewerNote/ViewerNote.tsx`: ReadOnlyNotice |
| 3 | ST-TEN06-011-FE-02 | TC-TEN06-011-E01, TC-TEN06-011-J01 | `frontend/src/features/policy/components/MatchPolicyPage/MatchPolicyPage.tsx`: MatchPolicyPage |

## 5. The sub-tasks

### ST-TEN06-011-FE-01 ViewerNote (Reuse, EPIC-TEN-01)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/components/ViewerNote/ViewerNote.tsx` (Reuse) |
| Classes and methods | ViewerNote (EPIC-TEN-01): `render`; the LLD named it ReadOnlyNotice (class `ReadOnlyNotice`: `render`) |
| What to do | Reuse the file named above. HF block `alert info` (Read only). Shown to a Viewer; Save changes and Cancel are not drawn. Per DR-06 the one read-only notice is `ViewerNote` from EPIC-TEN-01. This card does not build a notice: it wires `ViewerNote` into the page and proves the HF `viewer-note` text (the 7a control row of the LLD names `ReadOnlyNotice.render`; read it as `ViewerNote`).<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | Reuse ViewerNote (built in another epic, DR-06) |
| Test first | TC-TEN06-011-E01, TC-TEN06-011-J01, TC-TEN06-011-S01 (file `frontend/src/features/policy/components/MatchPolicyPage/MatchPolicyPage.test.tsx`); supporting tests without their own id carry story US-TEN06-011 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| OWASP | A01 · AC-SEC-TEN-13-02 · Viewer page is read-only in the browser (comfort only, server decides) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-13-match-strictness-and-policy.html`, state(s) `viewer`; draws: Read only notice (`viewer-note`, `alert info`); proved by UX-TEN13-04 (viewer) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN06-011-E01, TC-TEN06-011-J01, TC-TEN06-011-S01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S01` of `AC-SEC-TEN-13-02` passes, and `@owasp A01 AC-SEC-TEN-13-02` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN06-011-FE-02 MatchPolicyPage

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/policy/components/MatchPolicyPage/MatchPolicyPage.tsx` (Extend) (same file as 005) (method renderViewerMode) |
| Classes and methods | MatchPolicyPage: `renderViewerMode` |
| What to do | Extend the file named above. Role comes from the console session (`features/auth`, EPIC-LGN-01). Not a control: the server refuses a Viewer save. Draws `ViewerNote` (not `ReadOnlyNotice`) per DR-06.<br>Method steps (from the LLD, plain words):<br>1. Draw every field disabled.<br>2. Draw `ReadOnlyNotice`.<br>3. Do not draw Save changes and Cancel. The server refuses a Viewer save anyway.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7).<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | ST-TEN06-005-FE-03 (same file, created first); ST-TEN06-011-FE-01 (ReadOnlyNotice) |
| Test first | All cases: TC-TEN06-011-J01, TC-TEN06-011-E01, TC-TEN06-011-S01; contract checks TC-TEN06-011-C01 to C02. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `frontend/tests/e2e/`, security cases (S) in `frontend/tests/e2e/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, steps table `MatchPolicyPage.renderViewerMode` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-13-match-strictness-and-policy.html`, state(s) `viewer`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN13-04 (viewer) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded); the results are saved under `test-results/`. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN06-011-FE-01 | TEN06-011-AC01, TEN06-011-AC02 | TC-TEN06-011-E01, TC-TEN06-011-J01, TC-TEN06-011-S01 | `frontend/src/features/monitoring/components/ViewerNote/ViewerNote.tsx` | 6.1 Slice A |
| ST-TEN06-011-FE-02 | TEN06-011-AC01 | TC-TEN06-011-E01, TC-TEN06-011-J01 | `frontend/src/features/policy/components/MatchPolicyPage/MatchPolicyPage.tsx` | 6.1 Slice A |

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
| B4 | May a Viewer open TEN-13 | No: server refuses read and write; remove the notice. The design has one switch (`policy:read` for 20002) | Open |
| DR-06 | ST-TEN06-011-FE-01: the LLD says ReadOnlyNotice.tsx, New, in features/policy/components/ReadOnlyNotice/ | Written as the register says (DR-06): Reuse `ViewerNote` (built by EPIC-TEN-01); the name `ReadOnlyNotice` is retired. | Decided: the register applies (5 Dec 2026) |
| T-1 | The LLD reserves no card for the Playwright (E) and UX specs of the front-end stories TEN06-005 to 012 | Suggested: write the E and UX cases in one spec file `frontend/tests/e2e/policy-page.spec.ts` (and `tests/ux`), added through the test-pack card of each story; no new ID. | Open |
| P-1 | Pseudo-code (pass 2 of the LLD) does not exist yet | Cards point to the LLD steps tables; add the pseudo-code file path to each card when pass 2 is accepted. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of the story, written from the LLD v0.1 and the decision register. | Deepmindz |
