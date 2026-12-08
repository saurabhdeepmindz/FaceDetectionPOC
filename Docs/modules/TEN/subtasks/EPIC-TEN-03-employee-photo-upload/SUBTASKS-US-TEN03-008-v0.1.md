# Sub-tasks US-TEN03-008 Viewer or suspended tenant is not offered the upload (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the story, the LLD or the decision register. Paths are relative to `source-code/`. Sizes are relative; hours are shared out at sprint planning.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives the cards of one story: the file, the class and method, what to do, what it needs, the test written first and when it is done. The LLD reserved the IDs; none is changed here.

| Item | Value |
|---|---|
| Story | US-TEN03-008 Viewer or suspended tenant is not offered the upload (FE) |
| Epic | EPIC-TEN-03 |
| Built from | LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md (slices 6.8); stories.json v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`) |
| Sub-tasks (cards) | 1 |
| Criteria | 3 (2 functional, 1 security) |
| Pseudo-code | Not yet written (pass 2). Each card points to the LLD steps; the pseudo-code is copied from the LLD when pass 2 exists |
| Version | v0.1 draft, 5 December 2026 |

**Test-letter note.** J is a unit test (pytest for the back end, Vitest for the front end), P a pytest API test, E a Playwright journey, S a security test, UX a screen-state check. A full test id is `TC-TEN03-008-<letter><nn>`.

## 2. Acceptance criteria and tests

One row per criterion. A functional criterion has the pair J (Vitest) and E (Playwright); a security criterion has one security test S. The functional numbers count in order; security criteria are counted separately.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN03-008-A1 | AC-TEN-10-13 | {blue}Given a user with the Viewer role, when they open Employee Photo Upload, then they are not offered the upload (the page shows a read-only note or leads back).{/blue} | TC-TEN03-008-J01, TC-TEN03-008-E01 | ST-TEN03-008-FE-01 |
| TEN03-008-A2 | AC-TEN-10-14 | {blue}Given the tenant is suspended, when an admin tries to enrol or upload, then the page shows the tenant-suspended message and nothing is created.{/blue} | TC-TEN03-008-J02, TC-TEN03-008-E02 | ST-TEN03-008-FE-01 |
| TEN03-008-A3 | AC-SEC-TEN-10-01 | Given a Viewer (20002), when a change is tried directly on the API, then the page shows the server's refusal and nothing changes. | TC-TEN03-008-S01 | ST-TEN03-008-FE-01 |

Test files. J: the test cards (file named on the card).
E: {blue}`frontend/tests/e2e/employees/us-ten03-008.spec.ts`{/blue}. S: {blue}`frontend/tests/e2e/employees/us-ten03-008-security.spec.ts`{/blue}. UX: {blue}`frontend/tests/ux/ten10-<state>.spec.ts`{/blue}. File names are suggested; the LLD names only the J file.

## 3. What must exist first

| Needed | From | Why | Stand-in until it exists |
|---|---|---|---|
| Console base: stylesheet port (`hf-tokens.css`, `hf-ui.css`), ApiClient, address map | EPIC-LGN-01 (DR-06) | Every screen draws with the ported HF classes | Fixture client in Vitest |
| TenantShell, EmptyState, ViewerNote | EPIC-TEN-01 (DR-06; LLD says EPIC-TEN-02) | Frame and shared notices | Create at the same path and name if absent (first builder wins) |
| Contracts C-TEN03-01 | EPIC-TEN-03 back-end stories | The screen calls them | Mock service with the contract examples |
| ST-TEN03-005-FE-04 | this epic | ST-TEN03-008-FE-01 extends the same file | Create the file; the other story adds its part |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN03-008-FE-01 | J01, E01, J02, E02, S01 | PhotoUploadPage: Viewer gets ViewerNote and no form; TENANT_SUSPENDED shown as a warning alert |

## 5. The sub-tasks

### ST-TEN03-008-FE-01 PhotoUploadPage: Viewer gets ViewerNote and no form; TENANT_SUSPENDED shown as a

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/employees/components/PhotoUploadPage/PhotoUploadPage.tsx` (Extend) (the file is created first by ST-TEN03-005-FE-04) |
| Classes and methods | PhotoUploadPage: Viewer gets ViewerNote and no form; TENANT_SUSPENDED shown as a warning alert |
| What to do | Add the thin page file: PhotoUploadPage: Viewer gets ViewerNote and no form; TENANT_SUSPENDED shown as a warning alert. It only renders the feature page component.<br>DR-06: ViewerNote is built by EPIC-TEN-01 (LLD says EPIC-TEN-02). A Viewer has no export (DR-20).<br>Behaviour: as the LLD 6.8 class row says. |
| Depends on | ST-TEN03-005-FE-04 (same file, built first); Reuse TenantShell, ViewerNote (EPIC-TEN-01), ApiClient (EPIC-LGN-01), per DR-06 |
| Test first | TC-TEN03-008-J01, TC-TEN03-008-E01, TC-TEN03-008-J02, TC-TEN03-008-E02, TC-TEN03-008-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 |
| OWASP | A01 · AC-SEC-TEN-10-01 · Given a Viewer (20002), when a change is tried directly on the API, then the page shows the server's refusal and nothing changes. The control class is built in ST-TEN03-001-BE-13, ST-TEN03-002-BE-01, ST-TEN03-003-BE-01; this card keeps it true on this story's route or screen. |
| HF reference | HF-TEN-10-employee-photo-upload.html · states: none drawn; Viewer state to be added (B-02) · This card draws them with the HF classes of the LLD 6.8 HF table · UX-TEN10-06, UX-TEN10-07. |
| Done when | tests J01, E01, J02, E02 pass; the security test S01 of AC-SEC-TEN-10-01 passes, and `@owasp A01 AC-SEC-TEN-10-01` is in the class block of the pseudo-code; the UX test of its states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

## 6. Trace of the sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-TEN03-008-FE-01 | TEN03-008-A1, TEN03-008-A2, TEN03-008-A3 | J01, E01, J02, E02, S01 | frontend/src/features/employees/components/PhotoUploadPage/PhotoUploadPage.tsx | 6.8 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD when pass 2 exists; until then build from the LLD steps named on the card.
- Test first: write the tests of the test-pack card from the criteria, watch them fail, then write the code.
- Update the LLD in the same change when the code differs from it. Where the decision register and the LLD differ, the register wins.
- Status values in the class block: pseudo, then elaborated, then built. A control class is built only when its S test passes.
- No secret, photo, template or personal value in a log line, an error body or a test output.
- Reuse the platform classes of EPIC-SEC-01 by name; do not copy them. Their method names are placeholders until its LLD is accepted.
- Keep to the limits: no class over 250 lines, no method over 30.

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| B-02 | No Viewer state on the page | {blue}Viewer cannot upload; show ViewerNote; the server refuses anyway{/blue} | Not yet; the owner decides |
| B-09 | Console and device enrolment are two routes to one pipeline | {blue}Confirm both call the same pipeline service through QualityGatePort{/blue} | Decided by the register: DR-17 |
| B-10 | Where the report (personal data) is stored | {blue}Table enrolment_job_rows, encrypted at rest, deleted with the tenant and after 3 months{/blue} | Not yet; the owner decides |
| D-03 | The stories say upload_jobs; HLD has enrolment_jobs with result_ref in object storage | {blue}Use enrolment_jobs and a table enrolment_job_rows; no object storage in Phase 1{/blue} | Decided by the register: DR-14 |
| T-01 | The LLD names the J test file only; the P, E, S and UX test files of this story are not in its tables | {blue}Use the suggested names in section 2 and add them to the LLD v0.2{/blue} | Not yet; the owner decides |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First sub-task document, written from LLD v0.1 pass 1 (no pseudo-code files yet) |
