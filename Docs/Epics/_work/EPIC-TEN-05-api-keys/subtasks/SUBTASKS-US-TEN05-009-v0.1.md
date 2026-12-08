# Sub-tasks US-TEN05-009 Secret shown once: copy and close

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As a Tenant Admin I copy the secret of a new key once and know that it cannot be shown again. This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN05-009 Secret shown once: copy and close |
| Epic | EPIC-TEN-05 API keys |
| Story type and size | FE (front end), size Medium |
| Actor and trigger | Tenant Admin. The create call (C-TEN05-02) succeeded. |
| Built from | `stories.json` (US-TEN05-009); LLD `LLD-EPIC-TEN-05-api-keys-v0.1.md` (6.2 Slice B); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns none; uses C-TEN05-02 |
| FRD | FR-008.1 |
| Sub-tasks | 3 (FE-01 to FE-03) |
| Acceptance criteria | 4 (3 functional, 1 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN05-009-<letter><nn>`. J = unit test (Vitest), E = end-to-end (Playwright); S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN05-009-AC01 | AC-TEN-12-04 | Given a valid name and limit, when the admin confirms, then the dialog 'Copy the secret now' (tag 'Shown once') shows the full secret once with a Copy button and the words 'Only a scrambled form is stored.' | TC-TEN05-009-J01, TC-TEN05-009-E01 | FE-02, FE-03 |
| TEN05-009-AC02 | AC-TEN-12-05 | Given the secret dialog, when the admin chooses Copy, then the secret is copied and the page says 'Copied to the clipboard.'; when they choose 'I have saved it', the dialog closes and the secret is never shown again anywhere. | TC-TEN05-009-J02, TC-TEN05-009-E02 | FE-01 |
| TEN05-009-AC03 | AC-TEN-12-07 | Given the secret was lost, when the admin looks for it, then it cannot be shown; the dialog already said 'If you lose this secret, revoke the key and create a new one.' | TC-TEN05-009-J03, TC-TEN05-009-E03 | FE-02, FE-03 |
| TEN05-009-AC04 | AC-SEC-TEN-12-06 | Given the reply that carries the new secret, when the dialog is closed, then the secret is in no address, history or page state; it was held only in the open dialog and is cleared on close. | TC-TEN05-009-S01 (security) | FE-02, FE-03 |

Contract checks (C): the LLD test plan counts 1 for this story, named `TC-TEN05-009-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN05-009-FE-03. LLD counts for this story: J 3, P 0, E 3, C 1, S 1.

## 3. What must exist first

This epic reserves no foundation sub-task (story number 000). What every slice stands on is the thin foundation of LLD section 6.0. Each item is built by another epic, so it is not a card here; until it exists the stand-in below is used in the tests.

| Item | Owner | Stand-in until it exists |
|---|---|---|
| Front-end frame `TenantShell`, `components/ui` Button, Input, Modal, Pill, Toast, `components/console/EmptyState`, `lib/api-client.ts`, session store | Shell and sign-in epics (first to need them) | Vitest renders components with a test wrapper |
| Ported stylesheet: HF `hf-tokens.css` and `hf-ui.css` as `frontend/tokens/` and Tailwind classes (rule F11) | Shell epic | Tokens copied from `HF-Mockups/HighFidelityMockups/03-Tenant-Admin/assets` |

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN05-009-FE-03: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN05-009-FE-03 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN05-009-FE-01 | TC-TEN05-009-E02, TC-TEN05-009-J02 | `frontend/src/components/console/SecretShownOnce/SecretShownOnce.tsx`: SecretShownOnce |
| 3 | ST-TEN05-009-FE-02 | TC-TEN05-009-E01, TC-TEN05-009-E03, TC-TEN05-009-J01, TC-TEN05-009-J03, TC-TEN05-009-S01 | `frontend/src/features/api-keys/components/SecretShownOnceDialog/SecretShownOnceDialog.tsx`: SecretShownOnceDialog |
| 4 | ST-TEN05-009-FE-03 | TC-TEN05-009-E01, TC-TEN05-009-E03, TC-TEN05-009-J01, TC-TEN05-009-J03, TC-TEN05-009-S01 | `frontend/src/features/api-keys/components/ApiKeysPage/ApiKeysPage.tsx`: ApiKeysPage |

## 5. The sub-tasks

### ST-TEN05-009-FE-01 SecretShownOnce (Reuse, EPIC-SEC-01)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/components/console/SecretShownOnce/SecretShownOnce.tsx` (Reuse) |
| Classes and methods | SecretShownOnce: `render`, `handleCopy` |
| What to do | Reuse the file named above. The read-only mono field with Copy and "Copied to the clipboard." (HF `copy-confirmation`). Reachable by keyboard (HLD 15). Listed in the structure doc under `components/console`. Per DR-06 EPIC-SEC-01 supplies `SecretShownOnce`. This card does not build it: it checks the shared piece does what the dialog needs and adds the dialog-level tests.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | Reuse SecretShownOnce (built in another epic, DR-06) |
| Test first | TC-TEN05-009-E02, TC-TEN05-009-J02 (file `frontend/src/features/api-keys/components/SecretShownOnceDialog/SecretShownOnceDialog.test.tsx`); supporting tests without their own id carry story US-TEN05-009 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`, state(s) `secret-shown-once`, `copy-confirmation`; draws: Modal "Copy the secret now" with warning alert "Shown once"; Read-only mono secret field and Copy button; "Copied to the clipboard." (state `copy-confirmation`); Button "I have saved it"; proved by UX-TEN12-04 (secret-shown-once), UX-TEN12-05 (copy-confirmation) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-009-E02, TC-TEN05-009-J02 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN05-009-FE-02 SecretShownOnceDialog

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/api-keys/components/SecretShownOnceDialog/SecretShownOnceDialog.tsx` (New) |
| Classes and methods | SecretShownOnceDialog: `render`, `handleClose` |
| What to do | Create the file named above. HF state `secret-shown-once`: warning alert "Shown once", the shared field, button "I have saved it". `handleClose` clears the secret.<br>Method steps (from the LLD, plain words):<br>1. Clear the secret held by the page and reset the mutation<br>2. Close the dialog; the secret is in no address, history, store or cache after this step<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | ST-TEN05-007-FE-09 (ApiKeysPage.handleSecretClose); ST-TEN05-008-FE-02 (useCreateApiKey) |
| Test first | TC-TEN05-009-E01, TC-TEN05-009-E03, TC-TEN05-009-J01, TC-TEN05-009-J03, TC-TEN05-009-S01 (file `frontend/src/features/api-keys/components/SecretShownOnceDialog/SecretShownOnceDialog.test.tsx`); supporting tests without their own id carry story US-TEN05-009 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, steps table `SecretShownOnceDialog.handleClose` |
| OWASP | A02 · AC-SEC-TEN-12-06 · The secret leaves the page state when the dialog closes and is in no address or history |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`, state(s) `secret-shown-once`, `copy-confirmation`; draws: Modal "Copy the secret now" with warning alert "Shown once"; Button "I have saved it"; proved by UX-TEN12-04 (secret-shown-once), UX-TEN12-05 (copy-confirmation) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-009-E01, TC-TEN05-009-E03, TC-TEN05-009-J01, TC-TEN05-009-J03, TC-TEN05-009-S01 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S01` of `AC-SEC-TEN-12-06` passes, and `@owasp A02 AC-SEC-TEN-12-06` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN05-009-FE-03 ApiKeysPage

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/api-keys/components/ApiKeysPage/ApiKeysPage.tsx` (Extend) (new in slice A) |
| Classes and methods | ApiKeysPage: `handleCreated`, `handleSecretClose` |
| What to do | Extend the file named above. Holds the secret in one `useState` only while the dialog is open and sets it to `null` on close (AC-SEC-TEN-12-06).<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7).<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | ST-TEN05-007-FE-09 (same file, created first) |
| Test first | All cases: TC-TEN05-009-J01, TC-TEN05-009-E01, TC-TEN05-009-J02, TC-TEN05-009-E02, TC-TEN05-009-J03, TC-TEN05-009-E03, TC-TEN05-009-S01; contract checks TC-TEN05-009-C01. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `frontend/tests/e2e/`, security cases (S) in `frontend/tests/e2e/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`; this Playwright card owns the UX spec of every state: UX-TEN12-01 (main), UX-TEN12-02 (empty-list), UX-TEN12-03 (create-key), UX-TEN12-04 (secret-shown-once), UX-TEN12-05 (copy-confirmation), UX-TEN12-06 (revoke-confirmation), UX-TEN12-07 (viewer) (`tests/ux`, `tests/visual`) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded); the results are saved under `test-results/`. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN05-009-FE-01 | TEN05-009-AC02 | TC-TEN05-009-E02, TC-TEN05-009-J02 | `frontend/src/components/console/SecretShownOnce/SecretShownOnce.tsx` | 6.2 Slice B |
| ST-TEN05-009-FE-02 | TEN05-009-AC01, TEN05-009-AC03, TEN05-009-AC04 | TC-TEN05-009-E01, TC-TEN05-009-E03, TC-TEN05-009-J01, TC-TEN05-009-J03, TC-TEN05-009-S01 | `frontend/src/features/api-keys/components/SecretShownOnceDialog/SecretShownOnceDialog.tsx` | 6.2 Slice B |
| ST-TEN05-009-FE-03 | TEN05-009-AC01, TEN05-009-AC03, TEN05-009-AC04 | TC-TEN05-009-E01, TC-TEN05-009-E03, TC-TEN05-009-J01, TC-TEN05-009-J03, TC-TEN05-009-S01 | `frontend/src/features/api-keys/components/ApiKeysPage/ApiKeysPage.tsx` | 6.2 Slice B |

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
| DR-06 | ST-TEN05-009-FE-01: the LLD says New (shared), built here | Written as the register says (DR-06): Reuse: EPIC-SEC-01 builds `SecretShownOnce` (components/console/SecretShownOnce). | Decided: the register applies (5 Dec 2026) |
| T-1 | The E and UX cases of this story run in the one spec file of ST-TEN05-007-FE-11 | Each card of this story adds its cases to `frontend/tests/e2e/api-keys.spec.ts`; the UX spec is owned by ST-TEN05-007-FE-11. | Decided: LLD 6.1 (ST-TEN05-007-FE-11) |
| P-1 | Pseudo-code (pass 2 of the LLD) does not exist yet | Cards point to the LLD steps tables; add the pseudo-code file path to each card when pass 2 is accepted. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of the story, written from the LLD v0.1 and the decision register. | Deepmindz |
