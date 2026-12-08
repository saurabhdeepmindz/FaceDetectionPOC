# Sub-tasks US-TEN08-006 Read-only view for a Viewer, refusals and end of session

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; black text is stated in the story, the LLD, the decision register or agreed.{/blue}

## 1. Purpose and status

This document gives the developer one card for every sub-task the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test to write first and when it is done. IDs are fixed by the LLD and are not changed here.

| Item | Value |
|---|---|
| Story | US-TEN08-006 Read-only view for a Viewer, refusals and end of session (front end) |
| Epic | EPIC-TEN-08 Tenant usage (screen TEN-15, module M002) |
| Built from | `LLD-EPIC-TEN-08-tenant-usage-v0.1.md` (slices 6.5); `stories.json` of the epic; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Sub-tasks | 4 (`ST-TEN08-006-FE-01` to `ST-TEN08-006-FE-04`) |
| Acceptance criteria | 5 (4 security) |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD table its method steps come from |
| Closing card (test pack) | `ST-TEN08-006-FE-04` |
| Version | v0.1 draft, 5 December 2026 |

## 2. Acceptance criteria and tests

Test letters: J = Vitest unit test; E = Playwright end-to-end test; S = security test (one per security criterion); C = contract test (one per story, listed on the closing card). Test-case id form `TC-TEN08-006-<letter><nn>`.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN08-006.1 | AC-TEN-15-11 | {blue}Given a Viewer, when they open the page, then the notice You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9). is shown, the figures can be read and exported and nothing on the page changes data. | TC-TEN08-006-J01, TC-TEN08-006-E01 | `ST-TEN08-006-FE-01`, `ST-TEN08-006-FE-03`, `ST-TEN08-006-FE-04` |
| TEN08-006.2 | AC-SEC-TEN-15-02 | Given the session ends (15-minute idle limit) while the page is open, when the user presses any control, then the page goes to sign-in and shows no usage figure. | TC-TEN08-006-S01 | `ST-TEN08-006-FE-03` |
| TEN08-006.3 | AC-SEC-TEN-15-03 | {blue}Given a Viewer, when the page is shown, then it carries no control that changes data; a write that the server refuses is shown as a plain message. | TC-TEN08-006-S02 | `ST-TEN08-006-FE-01` |
| TEN08-006.4 | AC-SEC-TEN-15-04 | {blue}Given a Platform Super Admin or Platform Support user reaches the page, when the server refuses the call, then the page shows a plain message that the platform usage report is the place for all tenants, and no tenant figure. | TC-TEN08-006-S03 | `ST-TEN08-006-FE-03` |
| TEN08-006.5 | AC-SEC-TEN-15-10 | Given any failure of a usage call, when the page shows it, then only the plain message and the request id are shown, never a stack, query or path. | TC-TEN08-006-S04 | `ST-TEN08-006-FE-02` |

Each security test (S) is written first from the criterion's Given / When / Then as a placeholder that becomes real as the control cards are built. It runs in the security suite and saves under `.../test-results/security/`.

## 3. What must exist first

**Sub-tasks of other stories this story builds on**

| Needs | Used by | Why |
|---|---|---|
| `ST-TEN08-003-FE-03` () | `ST-TEN08-006-FE-03` | `TenantUsagePage`: loads the usage, chooses the state (loading, ready, empty, re |

**Platform and other-epic pieces (reuse, never rebuilt here)**

| Piece | Owner | Used by | If not built yet |
|---|---|---|---|
| `ApiClient` | EPIC-LGN-01 | `FE-03` | Stand-in of LLD section 8 (fake in `tests/`) |
| `ViewerNote` | EPIC-TEN-01 | `FE-01` | Stand-in of LLD section 8 (fake in `tests/`) |

This epic reserves no foundation sub-task (`ST-TEN08-000-..` does not exist in the LLD); the thin foundation of LLD 6.0 is reuse of platform and shared pieces.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-TEN08-006-FE-04` | all: E01, J01, S01, S02, S03, S04 (red) | Playwright: Viewer notice and no change control, platform user message, session end, ... |
| 2 | `ST-TEN08-006-FE-01` | E01, J01, S02 | `ReadOnlyNotice`: the Viewer sentence (T-D9) |
| 3 | `ST-TEN08-006-FE-02` | S04 | `RequestErrorNotice`: plain message and request id only |
| 4 | `ST-TEN08-006-FE-03` | E01, J01, S01, S03 | `TenantUsagePage`: `renderRefusal`, `renderViewerNotice`, 401 handling (same folder as S3) |

## 5. The sub-tasks

### ST-TEN08-006-FE-01 ReadOnlyNotice

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | Per DR-06 the shared component is `ViewerNote` (built by EPIC-TEN-01, `frontend/src/components/console/ViewerNote/`) - Reuse; this card only wires it into the page. LLD says New `frontend/src/components/console/ReadOnlyNotice/` |
| Classes and methods | `ReadOnlyNotice`: the Viewer sentence (T-D9) |
| What to do | 1. Use the shared `ViewerNote` (EPIC-TEN-01); do not create a component named `ReadOnlyNotice`.<br>2. Show it only when the session store says role 20002 (Viewer), with the sentence of this screen.<br>3. Per DR-20 v0.2 the sentence keeps 'and export it' (see Decision register).<br>4. The page carries no control that changes data. |
| Depends on | Reuse ViewerNote (EPIC-TEN-01) |
| Test first | Write first: E01 in `frontend/tests/e2e/tenant-usage/viewer-and-refusals.spec.ts`; J01 in Vitest `*.test.tsx` beside each component or hook; S02 in `frontend/tests/e2e/tenant-usage/viewer-and-refusals.spec.ts`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 (S5 Read-only view, refusals and end of session), file table row of `ST-TEN08-006-FE-01` (steps written for this card from the LLD text below the tables) |
| OWASP | A01 · AC-SEC-TEN-15-03 · it carries no control that changes data; a write that the server refuses is shown as a plain message (built here for this story; the LLD 7a row sits on another card) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-15-tenant-usage.html`; block: Read only banner (You are signed in as a Viewer ...); state: main (Viewer); test ids: UX-TEN15-01 (main) |
| Decision register | DR-06: the one read-only notice is `ViewerNote` built by EPIC-TEN-01; the name `ReadOnlyNotice` is retired (LLD says `ReadOnlyNotice`, file `components/console/ReadOnlyNotice/`). This card uses `ViewerNote` with the sentence of this screen and does not create a second component. DR-20 v0.2: the sentence keeps 'and export it' (the HF text and the LLD say the Viewer can export). |
| Done when | the tests E01, J01, S02 of story 006 pass; the UX test of its states passes (or an accepted difference is recorded); the security test S02 of AC-SEC-TEN-15-03 passes, and `@owasp A01 AC-SEC-TEN-15-03` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-006-FE-02 RequestErrorNotice

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/components/console/RequestErrorNotice/` - New. Shared console piece |
| Classes and methods | `RequestErrorNotice`: plain message and request id only |
| What to do | 1. Write the component named in the class row; show every value as a text node (no `dangerouslySetInnerHTML`).<br>2. Take styles from the ported classes of the HF page, no inline colours. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: S04 in `frontend/tests/e2e/tenant-usage/viewer-and-refusals.spec.ts`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 (S5 Read-only view, refusals and end of session), file table row of `ST-TEN08-006-FE-02` |
| OWASP | A05 · AC-SEC-TEN-15-10 · only the plain message and the request id are shown, never a stack, query or path (built here for this story; the LLD 7a row sits on another card) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-15-tenant-usage.html`; not a drawn block (plain error notice; it replaces the table when a call fails); the screen it supports is proved by UX-TEN15-01 (main) |
| Done when | the tests S04 of story 006 pass; the security test S04 of AC-SEC-TEN-15-10 passes, and `@owasp A05 AC-SEC-TEN-15-10` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN08-006-FE-03 TenantUsagePage

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/usage/components/TenantUsagePage/` - New. Same folder as S3 |
| Classes and methods | `TenantUsagePage`: `renderRefusal`, `renderViewerNotice`, 401 handling (same folder as S3) |
| What to do | 1. Role from the session store: Viewer sees `ReadOnlyNotice` and no control that changes data (there is none on this page).<br>2. 403 from a platform user: plain message that the platform usage report is the place for all tenants; no tenant figure.<br>3. 401 or the 15-minute idle limit: go to sign-in; no figure stays on screen.<br>4. Any other failure: only the plain message and `X-Request-Id`; never stack, query or path. |
| Depends on | `ST-TEN08-003-FE-03`; `ST-TEN08-006-FE-01`; `ST-TEN08-006-FE-02`; Reuse ApiClient (EPIC-LGN-01) |
| Test first | Write first: E01 in `frontend/tests/e2e/tenant-usage/viewer-and-refusals.spec.ts`; J01 in Vitest `*.test.tsx` beside each component or hook; S01, S03 in `frontend/tests/e2e/tenant-usage/viewer-and-refusals.spec.ts`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 (S5 Read-only view, refusals and end of session), steps table `TenantUsagePage refusal handling` |
| OWASP | A01 · AC-SEC-TEN-15-02 · the page goes to sign-in and shows no usage figure (built here for this story; the LLD 7a row sits on another card) / A01 · AC-SEC-TEN-15-04 · the page shows a plain message that the platform usage report is the place for all tenants, and no tenant figure (built here for this story; the LLD 7a row sits on another card) |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-15-tenant-usage.html`; block: Page states: refused, session ended, error (no HF block; plain message only); state: main; test ids: UX-TEN15-01 (main) |
| Done when | the tests E01, J01, S01, S03 of story 006 pass; the UX test of its states passes (or an accepted difference is recorded); the security test S01 of AC-SEC-TEN-15-02 and S03 of AC-SEC-TEN-15-04 passes, and `@owasp A01 AC-SEC-TEN-15-02 @owasp A01 AC-SEC-TEN-15-04` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Late call: when the session has ended or a 401 arrives the page goes to sign-in and a reply that is still on its way is dropped, so no figure stays on screen (E01 of story 006 and S01). Branch table: 401, 403, 400, 429, 503 each have one test (E and S ids of section 2) |

### ST-TEN08-006-FE-04 viewer-and-refusals.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/tenant-usage/viewer-and-refusals.spec.ts` - New |
| Classes and methods | Playwright: Viewer notice and no change control, platform user message, session end, plain error |
| What to do | 1. Write the Playwright spec named in the class row; one test per test-case id of the story.<br>2. Use the mock reply of the contract until the real route exists. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Closing card: write all test cases of this story first, red: E01, J01, S01, S02, S03, S04. J in Vitest `*.test.tsx` beside each component or hook. E in `frontend/tests/e2e/tenant-usage/viewer-and-refusals.spec.ts`. S in `frontend/tests/e2e/tenant-usage/viewer-and-refusals.spec.ts`. C in `frontend/tests/contract/tenant-usage/refusals.contract.spec.ts`. UX in `frontend/tests/ux/tenant-usage.ux.spec.ts`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 (S5 Read-only view, refusals and end of session), file table row of `ST-TEN08-006-FE-04` |
| HF reference | `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/HF-TEN-15-tenant-usage.html`; not a drawn block (Playwright spec of the Viewer and refusals); the screen it supports is proved by UX-TEN15-01 (main) |
| Done when | the tests E01, J01 of story 006 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

## 6. Trace

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-TEN08-006-FE-01` | TEN08-006.1, TEN08-006.3 | E01, J01, S02 | `` | 6.5 |
| `ST-TEN08-006-FE-02` | TEN08-006.5 | S04 | `` | 6.5 |
| `ST-TEN08-006-FE-03` | TEN08-006.1, TEN08-006.2, TEN08-006.4 | E01, J01, S01, S03 | `` | 6.5 |
| `ST-TEN08-006-FE-04` | TEN08-006.1 | E01, J01 | `viewer-and-refusals.spec.ts` | 6.5 |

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
| 1 | `ST-TEN08-006-FE-01`: DR-06: the one read-only notice is `ViewerNote` built by EPIC-TEN-01; the name `ReadOnlyNotice` is retired (LLD says `ReadOnlyNotice`, file `components/console/ReadOnlyNotice/`). This card uses `ViewerNote` with the sentence of this screen and does not create a second component. | The register applies; the LLD is corrected in v0.2 | Register |
| 2 | `ST-TEN08-006-FE-01`: DR-20 v0.2: the sentence keeps 'and export it' (the HF text and the LLD say the Viewer can export). | Register agrees with the LLD | Register |
| 3 | Appendix B point 6: Viewer role missing from the HLD role table; platform roles on this screen not stated | {blue}Viewer reads and exports; platform roles refused (suggested); Viewer added to the HLD by the architect.{/blue} | Open |
| 4 | The component is now `ViewerNote` (DR-06). Decided 5 Dec 2026: Viewer may export (DR-20 v0.2); story and HF text stand. | {blue}Keep the HF sentence{/blue} | Decided |
| 5 | Where the message for a platform user points (platform usage report). | {blue}Plain text only, no link, until EPIC-PLT-03 gives the path.{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task, pseudo-code pending (pass 2) | Deepmindz |
