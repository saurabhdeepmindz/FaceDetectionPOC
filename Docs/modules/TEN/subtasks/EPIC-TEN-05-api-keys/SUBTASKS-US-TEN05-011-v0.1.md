# Sub-tasks US-TEN05-011 Viewer: read-only API Keys page

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As a Viewer I can see which keys exist without being able to change them. This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN05-011 Viewer: read-only API Keys page |
| Epic | EPIC-TEN-05 API keys |
| Story type and size | FE (front end), size Low |
| Actor and trigger | Viewer. A Viewer opens API Keys. |
| Built from | `stories.json` (US-TEN05-011); LLD `LLD-EPIC-TEN-05-api-keys-v0.1.md` (6.1 Slice A); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns none; uses C-TEN05-01 |
| FRD | FR-008.1, FR-008.2 |
| Sub-tasks | 2 (FE-01 to FE-02) |
| Acceptance criteria | 2 (1 functional, 1 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN05-011-<letter><nn>`. J = unit test (Vitest), E = end-to-end (Playwright); S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN05-011-AC01 | AC-TEN-12-15 | Given a user with the Viewer role, when they open API Keys, then they can read the table, see 'Read only - You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9).', and Create key and Revoke are not offered. | TC-TEN05-011-J01, TC-TEN05-011-E01 | FE-01, FE-02 |
| TEN05-011-AC02 | AC-SEC-TEN-12-01 | Given a Viewer, when the page is shown, then Create key and Revoke are not offered, and if a change is still sent the page shows the server's refusal and changes nothing. | TC-TEN05-011-S01 (security) | FE-01 |

Contract checks (C): the LLD test plan counts 1 for this story, named `TC-TEN05-011-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN05-011-FE-02. LLD counts for this story: J 1, P 0, E 1, C 1, S 1.

## 3. What must exist first

This epic reserves no foundation sub-task (story number 000). What every slice stands on is the thin foundation of LLD section 6.0. Each item is built by another epic, so it is not a card here; until it exists the stand-in below is used in the tests.

| Item | Owner | Stand-in until it exists |
|---|---|---|
| Front-end frame `TenantShell`, `components/ui` Button, Input, Modal, Pill, Toast, `components/console/EmptyState`, `lib/api-client.ts`, session store | Shell and sign-in epics (first to need them) | Vitest renders components with a test wrapper |
| Ported stylesheet: HF `hf-tokens.css` and `hf-ui.css` as `frontend/tokens/` and Tailwind classes (rule F11) | Shell epic | Tokens copied from `HF-Mockups/HighFidelityMockups/03-Tenant-Admin/assets` |

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN05-011-FE-02: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN05-011-FE-02 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN05-011-FE-01 | TC-TEN05-011-E01, TC-TEN05-011-J01, TC-TEN05-011-S01 | `frontend/src/features/api-keys/hooks/useCanManageKeys.ts`: useCanManageKeys |
| 3 | ST-TEN05-011-FE-02 | TC-TEN05-011-E01, TC-TEN05-011-J01 | `frontend/src/features/monitoring/components/ViewerNote/ViewerNote.tsx`: ViewerNotice |

## 5. The sub-tasks

### ST-TEN05-011-FE-01 useCanManageKeys

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/api-keys/hooks/useCanManageKeys.ts` (New) |
| Classes and methods | useCanManageKeys |
| What to do | Create the file named above. Reads the role from `features/auth` (EPIC-LGN-01): true for Tenant Admin 20001 only. Hides buttons; the server is the control (AC-SEC-TEN-12-01).<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-011-FE-02 |
| Test first | TC-TEN05-011-E01, TC-TEN05-011-J01, TC-TEN05-011-S01 (file `frontend/src/features/api-keys/hooks/useCanManageKeys.test.ts`); supporting tests without their own id carry story US-TEN05-011 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| OWASP | A01 · AC-SEC-TEN-12-01 · Buttons are hidden for a Viewer (comfort only; the server row above is the control) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`, state(s) `viewer`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN12-07 (viewer) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-011-E01, TC-TEN05-011-J01, TC-TEN05-011-S01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S01` of `AC-SEC-TEN-12-01` passes, and `@owasp A01 AC-SEC-TEN-12-01` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN05-011-FE-02 ViewerNote (Reuse, EPIC-TEN-01)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/monitoring/components/ViewerNote/ViewerNote.tsx` (Reuse) |
| Classes and methods | ViewerNote (EPIC-TEN-01): `render`; the LLD named it ViewerNotice (class `ViewerNotice`: `render`) |
| What to do | Reuse the file named above. HF `viewer-note` block (alert info, "Read only"). {blue}A second feature (policy) draws the same notice: promote to `components/console/ReadOnlyNotice` when both are built (rule F5).{/blue} Per DR-06 the one read-only notice is `ViewerNote` from EPIC-TEN-01. This card places it on the page and tests the HF `viewer-note` text; it builds no notice of its own.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7).<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | Reuse ViewerNote (built in another epic, DR-06) |
| Test first | All cases: TC-TEN05-011-J01, TC-TEN05-011-E01, TC-TEN05-011-S01; contract checks TC-TEN05-011-C01. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `frontend/tests/e2e/`, security cases (S) in `frontend/tests/e2e/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 Slice A, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`; this Playwright card owns the UX spec of every state: UX-TEN12-01 (main), UX-TEN12-02 (empty-list), UX-TEN12-03 (create-key), UX-TEN12-04 (secret-shown-once), UX-TEN12-05 (copy-confirmation), UX-TEN12-06 (revoke-confirmation), UX-TEN12-07 (viewer) (`tests/ux`, `tests/visual`) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded); the results are saved under `test-results/`. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN05-011-FE-01 | TEN05-011-AC01, TEN05-011-AC02 | TC-TEN05-011-E01, TC-TEN05-011-J01, TC-TEN05-011-S01 | `frontend/src/features/api-keys/hooks/useCanManageKeys.ts` | 6.1 Slice A |
| ST-TEN05-011-FE-02 | TEN05-011-AC01 | TC-TEN05-011-E01, TC-TEN05-011-J01 | `frontend/src/features/monitoring/components/ViewerNote/ViewerNote.tsx` | 6.1 Slice A |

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
| DR-06 | ST-TEN05-011-FE-02: the LLD says ViewerNotice.tsx, New, in features/api-keys/components/ViewerNotice/ | Written as the register says (DR-06): Reuse `ViewerNote` (built by EPIC-TEN-01); the name `ReadOnlyNotice`/`ViewerNotice` is retired. | Decided: the register applies (5 Dec 2026) |
| T-1 | The E and UX cases of this story run in the one spec file of ST-TEN05-007-FE-11 | Each card of this story adds its cases to `frontend/tests/e2e/api-keys.spec.ts`; the UX spec is owned by ST-TEN05-007-FE-11. | Decided: LLD 6.1 (ST-TEN05-007-FE-11) |
| P-1 | Pseudo-code (pass 2 of the LLD) does not exist yet | Cards point to the LLD steps tables; add the pseudo-code file path to each card when pass 2 is accepted. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of the story, written from the LLD v0.1 and the decision register. | Deepmindz |
