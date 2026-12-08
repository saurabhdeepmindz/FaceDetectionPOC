# Sub-tasks US-TEN05-010 Revoke confirmation and the Revoked row

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As a Tenant Admin I stop a lost or retired terminal's key with one confirmed click. This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN05-010 Revoke confirmation and the Revoked row |
| Epic | EPIC-TEN-05 API keys |
| Story type and size | FE (front end), size Medium |
| Actor and trigger | Tenant Admin. The admin chooses Revoke on an Active row. |
| Built from | `stories.json` (US-TEN05-010); LLD `LLD-EPIC-TEN-05-api-keys-v0.1.md` (6.3 Slice C); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns none; uses C-TEN05-03 |
| FRD | FR-008.2 |
| Sub-tasks | 3 (FE-01 to FE-03) |
| Acceptance criteria | 3 (2 functional, 1 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN05-010-<letter><nn>`. J = unit test (Vitest), E = end-to-end (Playwright); S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN05-010-AC01 | AC-TEN-12-08 | Given an active key, when the admin chooses Revoke, then the dialog 'Revoke the key fdk_8f2a?' says 'Revoking takes effect at once. Pune gate 1 terminal can no longer send checks until you give it a new key.'; Cancel leaves the key active. | TC-TEN05-010-J01, TC-TEN05-010-E01 | FE-03 |
| TEN05-010-AC02 | AC-TEN-12-09 | Given the admin chooses Revoke key, when the server confirms, then the toast 'Key revoked - It stopped working at once.' appears, the row shows Revoked with no action, and the key stays in the list. | TC-TEN05-010-J02, TC-TEN05-010-E02 | FE-01, FE-02, FE-03 |
| TEN05-010-AC03 | AC-SEC-TEN-12-09 | Given Revoke key is pressed twice, when the second press happens, then the button is already disabled and no second call is sent. | TC-TEN05-010-S01 (security) | FE-03 |

Contract checks (C): the LLD test plan counts 1 for this story, named `TC-TEN05-010-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN05-010-FE-03. LLD counts for this story: J 2, P 0, E 2, C 1, S 1.

## 3. What must exist first

This epic reserves no foundation sub-task (story number 000). What every slice stands on is the thin foundation of LLD section 6.0. Each item is built by another epic, so it is not a card here; until it exists the stand-in below is used in the tests.

| Item | Owner | Stand-in until it exists |
|---|---|---|
| Front-end frame `TenantShell`, `components/ui` Button, Input, Modal, Pill, Toast, `components/console/EmptyState`, `lib/api-client.ts`, session store | Shell and sign-in epics (first to need them) | Vitest renders components with a test wrapper |
| Ported stylesheet: HF `hf-tokens.css` and `hf-ui.css` as `frontend/tokens/` and Tailwind classes (rule F11) | Shell epic | Tokens copied from `HF-Mockups/HighFidelityMockups/03-Tenant-Admin/assets` |

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN05-010-FE-03: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN05-010-FE-03 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN05-010-FE-01 | TC-TEN05-010-E02, TC-TEN05-010-J02 | `frontend/src/features/api-keys/services/api-keys.service.ts`: api-keys.service |
| 3 | ST-TEN05-010-FE-02 | TC-TEN05-010-E02, TC-TEN05-010-J02 | `frontend/src/features/api-keys/hooks/useRevokeApiKey.ts`: useRevokeApiKey |
| 4 | ST-TEN05-010-FE-03 | TC-TEN05-010-E01, TC-TEN05-010-E02, TC-TEN05-010-J01, TC-TEN05-010-J02, TC-TEN05-010-S01 | `frontend/src/features/api-keys/components/RevokeKeyDialog/RevokeKeyDialog.tsx`: RevokeKeyDialog |

## 5. The sub-tasks

### ST-TEN05-010-FE-01 api-keys.service

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/api-keys/services/api-keys.service.ts` (Extend) (new in slice A) |
| Classes and methods | api-keys.service: `revokeKey` |
| What to do | Extend the file named above. Sends the key id.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | ST-TEN05-007-FE-04 (same file, created first) |
| Test first | TC-TEN05-010-E02, TC-TEN05-010-J02 (file `frontend/src/features/api-keys/services/api-keys.service.test.ts`); supporting tests without their own id carry story US-TEN05-010 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 Slice C, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`, state(s) `revoke-confirmation`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN12-06 (revoke-confirmation) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-010-E02, TC-TEN05-010-J02 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN05-010-FE-02 useRevokeApiKey

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/api-keys/hooks/useRevokeApiKey.ts` (New) |
| Classes and methods | useRevokeApiKey |
| What to do | Create the file named above. TanStack mutation; refreshes the list so the row shows Revoked.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-010-FE-03 |
| Test first | TC-TEN05-010-E02, TC-TEN05-010-J02 (file `frontend/src/features/api-keys/hooks/useRevokeApiKey.test.ts`); supporting tests without their own id carry story US-TEN05-010 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 Slice C, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`, state(s) `revoke-confirmation`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN12-06 (revoke-confirmation) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-010-E02, TC-TEN05-010-J02 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN05-010-FE-03 RevokeKeyDialog

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/api-keys/components/RevokeKeyDialog/RevokeKeyDialog.tsx` (New) |
| Classes and methods | RevokeKeyDialog: `render`, `handleConfirm` |
| What to do | Create the file named above. HF state `revoke-confirmation`: title "Revoke the key <prefix>?", text, Cancel and Revoke key (danger). Button disabled after the first press (AC-SEC-TEN-12-09).<br>Method steps (from the LLD, plain words):<br>1. Disable the button; send the key id<br>2. On success close, refresh the list, show a toast; on NOT_FOUND refresh the list; on FORBIDDEN show the refusal text<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7).<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | ST-TEN05-010-FE-02 (useRevokeApiKey) |
| Test first | All cases: TC-TEN05-010-J01, TC-TEN05-010-E01, TC-TEN05-010-J02, TC-TEN05-010-E02, TC-TEN05-010-S01; contract checks TC-TEN05-010-C01. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `frontend/tests/e2e/`, security cases (S) in `frontend/tests/e2e/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 Slice C, steps table `RevokeKeyDialog.handleConfirm` |
| OWASP | A04 · AC-SEC-TEN-12-09 · Revoke button disabled after the first press |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`; this Playwright card owns the UX spec of every state: UX-TEN12-01 (main), UX-TEN12-02 (empty-list), UX-TEN12-03 (create-key), UX-TEN12-04 (secret-shown-once), UX-TEN12-05 (copy-confirmation), UX-TEN12-06 (revoke-confirmation), UX-TEN12-07 (viewer) (`tests/ux`, `tests/visual`) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S01` of `AC-SEC-TEN-12-09` passes, and `@owasp A04 AC-SEC-TEN-12-09` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that; the UX test of its states passes (or an accepted difference is recorded); the results are saved under `test-results/`. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN05-010-FE-01 | TEN05-010-AC02 | TC-TEN05-010-E02, TC-TEN05-010-J02 | `frontend/src/features/api-keys/services/api-keys.service.ts` | 6.3 Slice C |
| ST-TEN05-010-FE-02 | TEN05-010-AC02 | TC-TEN05-010-E02, TC-TEN05-010-J02 | `frontend/src/features/api-keys/hooks/useRevokeApiKey.ts` | 6.3 Slice C |
| ST-TEN05-010-FE-03 | TEN05-010-AC01, TEN05-010-AC02, TEN05-010-AC03 | TC-TEN05-010-E01, TC-TEN05-010-E02, TC-TEN05-010-J01, TC-TEN05-010-J02, TC-TEN05-010-S01 | `frontend/src/features/api-keys/components/RevokeKeyDialog/RevokeKeyDialog.tsx` | 6.3 Slice C |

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
| T-1 | The E and UX cases of this story run in the one spec file of ST-TEN05-007-FE-11 | Each card of this story adds its cases to `frontend/tests/e2e/api-keys.spec.ts`; the UX spec is owned by ST-TEN05-007-FE-11. | Decided: LLD 6.1 (ST-TEN05-007-FE-11) |
| P-1 | Pseudo-code (pass 2 of the LLD) does not exist yet | Cards point to the LLD steps tables; add the pseudo-code file path to each card when pass 2 is accepted. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of the story, written from the LLD v0.1 and the decision register. | Deepmindz |
