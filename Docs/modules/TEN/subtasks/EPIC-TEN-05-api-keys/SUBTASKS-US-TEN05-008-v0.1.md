# Sub-tasks US-TEN05-008 Create key dialog: name and requests per minute

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Text in {blue}blue{/blue} is Suggested by Deepmindz for ABC to confirm; black is stated in the FRD, HLD or a workflow, or agreed.

## 1. Purpose and status

As a Tenant Admin I make a key for a terminal with a name and a limit, and I am told at once if either is not allowed. This document breaks the story into small sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The IDs come from the LLD and are not changed.

| Item | Value |
|---|---|
| Story | US-TEN05-008 Create key dialog: name and requests per minute |
| Epic | EPIC-TEN-05 API keys |
| Story type and size | FE (front end), size Medium |
| Actor and trigger | Tenant Admin. The admin chooses Create key. |
| Built from | `stories.json` (US-TEN05-008); LLD `LLD-EPIC-TEN-05-api-keys-v0.1.md` (6.2 Slice B); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Contracts | owns none; uses C-TEN05-02, C-TEN05-01 |
| FRD | FR-008.1 |
| Sub-tasks | 4 (FE-01 to FE-04) |
| Acceptance criteria | 6 (3 functional, 3 security) |
| Version | v0.1, 5 December 2026, draft |

Pseudo-code does not exist yet (pass 2 of the LLD comes later). Each card points to the LLD steps table of its method; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Test case ids follow `TC-TEN05-008-<letter><nn>`. J = unit test (Vitest), E = end-to-end (Playwright); S = security test (one per security criterion, counted separately, run in the security suite, results under `test-results/security/`). The numbers J, P and E count only the functional criteria, the same as the story page.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN05-008-AC01 | AC-TEN-12-02 | Given the admin chooses Create key, when the dialog 'Create an API key' opens, then it asks for Name * ('For example the terminal or application that will use it.') and Requests per minute * ('Up to the limit the platform administrator set for your tenant.'), both required, with Cancel and Create key. | TC-TEN05-008-J01, TC-TEN05-008-E01 | FE-04 |
| TEN05-008-AC02 | AC-TEN-12-03 | Given a limit above the one set for the tenant, or a name that is empty, when the admin confirms, then the dialog refuses, shows the message beside the field and no key is created. | TC-TEN05-008-J02, TC-TEN05-008-E02 | FE-01, FE-04 |
| TEN05-008-AC03 | AC-TEN-12-16 | {blue}Given the server refuses a name (already used or unusual characters), when the dialog gets VALIDATION_ERROR for `name`, then the message is shown beside Name and the dialog stays open. | TC-TEN05-008-J03, TC-TEN05-008-E03 | FE-03, FE-04 |
| TEN05-008-AC04 | AC-SEC-TEN-12-01 | Given a Viewer, when a create is made anyway, then the refusal is shown, no key appears in the table and no secret dialog opens (the button is hidden for a Viewer). | TC-TEN05-008-S01 (security) | FE-04 |
| TEN05-008-AC05 | AC-SEC-TEN-12-09 | Given Create key is pressed twice, when the second press happens, then the button is already disabled and only one create is sent with one idempotency key. | TC-TEN05-008-S02 (security) | FE-02, FE-04 |
| TEN05-008-AC06 | AC-SEC-TEN-12-10 | Given a name with markup or a limit that is not a whole number, when it is typed, then the dialog names the field and sends nothing; the server check still applies. | TC-TEN05-008-S03 (security) | FE-01, FE-04 |

Contract checks (C): the LLD test plan counts 2 for this story, named `TC-TEN05-008-C01` and on; they check the reply shape against the contract and are written in the test-pack card ST-TEN05-008-FE-04. LLD counts for this story: J 3, P 0, E 3, C 2, S 3.

## 3. What must exist first

This epic reserves no foundation sub-task (story number 000). What every slice stands on is the thin foundation of LLD section 6.0. Each item is built by another epic, so it is not a card here; until it exists the stand-in below is used in the tests.

| Item | Owner | Stand-in until it exists |
|---|---|---|
| Front-end frame `TenantShell`, `components/ui` Button, Input, Modal, Pill, Toast, `components/console/EmptyState`, `lib/api-client.ts`, session store | Shell and sign-in epics (first to need them) | Vitest renders components with a test wrapper |
| Ported stylesheet: HF `hf-tokens.css` and `hf-ui.css` as `frontend/tokens/` and Tailwind classes (rule F11) | Shell epic | Tokens copied from `HF-Mockups/HighFidelityMockups/03-Tenant-Admin/assets` |

## 4. Work order (test first)

Step 1 is the test-pack card ST-TEN05-008-FE-04: it writes every test case of section 2 as a failing test. Each later card starts from those tests and writes only what makes its own cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN05-008-FE-04 (test pack) | all cases of section 2 (J, P or E, S and C), as failing tests | none yet |
| 2 | ST-TEN05-008-FE-01 | TC-TEN05-008-E02, TC-TEN05-008-J02, TC-TEN05-008-S03 | `frontend/src/features/api-keys/schemas/keySchema.ts`: keySchema |
| 3 | ST-TEN05-008-FE-02 | TC-TEN05-008-S02 | `frontend/src/features/api-keys/hooks/useCreateApiKey.ts`: useCreateApiKey |
| 4 | ST-TEN05-008-FE-03 | TC-TEN05-008-E03, TC-TEN05-008-J03 | `frontend/src/features/api-keys/services/api-keys.service.ts`: api-keys.service |
| 5 | ST-TEN05-008-FE-04 | TC-TEN05-008-E01, TC-TEN05-008-E02, TC-TEN05-008-E03, TC-TEN05-008-J01, TC-TEN05-008-J02, TC-TEN05-008-J03, TC-TEN05-008-S01, TC-TEN05-008-S02, TC-TEN05-008-S03 | `frontend/src/features/api-keys/components/CreateKeyDialog/CreateKeyDialog.tsx`: CreateKeyDialog |

## 5. The sub-tasks

### ST-TEN05-008-FE-01 keySchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/api-keys/schemas/keySchema.ts` (New) |
| Classes and methods | keySchema (zod): name, rate_limit_rpm |
| What to do | Create the file named above. Name 3 to 60 characters, no markup characters; limit whole number from 1 to `tenant_limit_rpm`. For comfort only; the server decides (rule F10).<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-008-FE-04 |
| Test first | TC-TEN05-008-E02, TC-TEN05-008-J02, TC-TEN05-008-S03 (file `frontend/src/features/api-keys/schemas/keySchema.test.ts`); supporting tests without their own id carry story US-TEN05-008 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`, state(s) `create-key`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN12-03 (create-key) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-008-E02, TC-TEN05-008-J02, TC-TEN05-008-S03 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN05-008-FE-02 useCreateApiKey

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/api-keys/hooks/useCreateApiKey.ts` (New) |
| Classes and methods | useCreateApiKey |
| What to do | Create the file named above. TanStack mutation; one new Idempotency-Key per press; `gcTime` 0 so the secret is not kept in the mutation cache; on success refreshes the list, never writes the secret into it.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | none inside this story; starts from the test-pack card ST-TEN05-008-FE-04 |
| Test first | TC-TEN05-008-S02 (file `frontend/src/features/api-keys/hooks/useCreateApiKey.test.ts`); supporting tests without their own id carry story US-TEN05-008 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`, state(s) `create-key`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN12-03 (create-key) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-008-S02 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN05-008-FE-03 api-keys.service

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/api-keys/services/api-keys.service.ts` (Extend) (new in slice A) |
| Classes and methods | api-keys.service: `createKey` |
| What to do | Extend the file named above. Sends name, limit and the Idempotency-Key header.<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7). |
| Depends on | ST-TEN05-007-FE-04 (same file, created first) |
| Test first | TC-TEN05-008-E03, TC-TEN05-008-J03 (file `frontend/src/features/api-keys/services/api-keys.service.test.ts`); supporting tests without their own id carry story US-TEN05-008 and the nearest criterion. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, file table row (no steps table for this method) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`, state(s) `create-key`; no visual block of its own (data, route or helper for the screen); the screen it feeds is proved by UX-TEN12-03 (create-key) |
| Prevention checks | not applicable (no route, guard, multi-row write, date, form or session end in this card) |
| Done when | tests TC-TEN05-008-E03, TC-TEN05-008-J03 pass; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |

### ST-TEN05-008-FE-04 CreateKeyDialog

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/api-keys/components/CreateKeyDialog/CreateKeyDialog.tsx` (New) |
| Classes and methods | CreateKeyDialog: `render`, `handleSubmit`, `showFieldError` |
| What to do | Create the file named above. HF state `create-key` (name, requests per minute default 120 {blue}(default open, B-02){/blue}, help and `err` lines). Button disabled while sending.<br>Method steps (from the LLD, plain words):<br>1. Check name and limit with the zod schema (comfort only)<br>2. Disable the button; make one new Idempotency-Key for this press<br>3. Send; on VALIDATION_ERROR show the message beside the named field as text and enable the button<br>4. On success close the dialog, hand the secret to the page, refresh the list<br>Keep the file under 250 lines and each method under 30 lines; write its unit test beside it (rule G7).<br>This is the test-pack card of the story: it holds the failing tests of section 2 (J, P or E, S and C cases) and closes the story when they all pass. |
| Depends on | ST-TEN05-008-FE-01 (keySchema); ST-TEN05-008-FE-02 (useCreateApiKey); ST-TEN05-007-FE-09 (ApiKeysPage.handleCreated) |
| Test first | All cases: TC-TEN05-008-J01, TC-TEN05-008-E01, TC-TEN05-008-J02, TC-TEN05-008-E02, TC-TEN05-008-J03, TC-TEN05-008-E03, TC-TEN05-008-S01, TC-TEN05-008-S02, TC-TEN05-008-S03; contract checks TC-TEN05-008-C01 to C02. Unit cases (J) beside the code, API cases (P) in `backend/tests/api/`, end-to-end (E) in `frontend/tests/e2e/`, security cases (S) in `frontend/tests/e2e/` (results under `test-results/security/`); each written first as a failing test and made real as the control cards are built. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 Slice B, steps table `CreateKeyDialog.handleSubmit` |
| OWASP | A03 · AC-SEC-TEN-12-10 · Server messages for name and limit are shown back as text beside the field; A04 · AC-SEC-TEN-12-09 · Create key button disabled while sending; one request with one key per press; A01 · AC-SEC-TEN-12-01 · if the server still refuses a create (FORBIDDEN), the dialog shows the refusal text, no key appears in the table and the secret dialog does not open |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-12-api-keys.html`; this Playwright card owns the UX spec of every state: UX-TEN12-01 (main), UX-TEN12-02 (empty-list), UX-TEN12-03 (create-key), UX-TEN12-04 (secret-shown-once), UX-TEN12-05 (copy-confirmation), UX-TEN12-06 (revoke-confirmation), UX-TEN12-07 (viewer) (`tests/ux`, `tests/visual`) |
| Prevention checks | Credential question: the form carries a name and a number, no credential, code, password or e-mail address, so no `method="post"` markup test is needed; Late call: if the session ended while the dialog was open, the call is refused and the console goes to sign-in; nothing is retried. Other prevention rows: not applicable to this card. |
| Done when | every case of section 2 is written first and seen to fail, then passes as the other cards are built; file within 250 lines and methods under 30; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `S01` of `AC-SEC-TEN-12-01`, `S02` of `AC-SEC-TEN-12-09`, `S03` of `AC-SEC-TEN-12-10` passes, and `@owasp A03 AC-SEC-TEN-12-10`, `@owasp A04 AC-SEC-TEN-12-09`, `@owasp A01 AC-SEC-TEN-12-01` is in the class block of the pseudo-code; `/dev` does not mark the class `built` before that; the UX test of its states passes (or an accepted difference is recorded); the results are saved under `test-results/`. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN05-008-FE-01 | TEN05-008-AC02, TEN05-008-AC06 | TC-TEN05-008-E02, TC-TEN05-008-J02, TC-TEN05-008-S03 | `frontend/src/features/api-keys/schemas/keySchema.ts` | 6.2 Slice B |
| ST-TEN05-008-FE-02 | TEN05-008-AC05 | TC-TEN05-008-S02 | `frontend/src/features/api-keys/hooks/useCreateApiKey.ts` | 6.2 Slice B |
| ST-TEN05-008-FE-03 | TEN05-008-AC03 | TC-TEN05-008-E03, TC-TEN05-008-J03 | `frontend/src/features/api-keys/services/api-keys.service.ts` | 6.2 Slice B |
| ST-TEN05-008-FE-04 | TEN05-008-AC01, TEN05-008-AC02, TEN05-008-AC03, TEN05-008-AC04, TEN05-008-AC05, TEN05-008-AC06 | TC-TEN05-008-E01, TC-TEN05-008-E02, TC-TEN05-008-E03, TC-TEN05-008-J01, TC-TEN05-008-J02, TC-TEN05-008-J03, TC-TEN05-008-S01, TC-TEN05-008-S02, TC-TEN05-008-S03 | `frontend/src/features/api-keys/components/CreateKeyDialog/CreateKeyDialog.tsx` | 6.2 Slice B |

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
| B-02 | Default limit: page 120, HLD 600 | Page default 120; 600 stays the service default; the tenant limit is the upper bound | Open |
| B-04 | Name rules, maximum keys, secret length | Name 3 to 60 characters unique per tenant, 50 keys, secret of 32 characters | Open |
| T-1 | The E and UX cases of this story run in the one spec file of ST-TEN05-007-FE-11 | Each card of this story adds its cases to `frontend/tests/e2e/api-keys.spec.ts`; the UX spec is owned by ST-TEN05-007-FE-11. | Decided: LLD 6.1 (ST-TEN05-007-FE-11) |
| P-1 | Pseudo-code (pass 2 of the LLD) does not exist yet | Cards point to the LLD steps tables; add the pseudo-code file path to each card when pass 2 is accepted. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of the story, written from the LLD v0.1 and the decision register. | Deepmindz |
