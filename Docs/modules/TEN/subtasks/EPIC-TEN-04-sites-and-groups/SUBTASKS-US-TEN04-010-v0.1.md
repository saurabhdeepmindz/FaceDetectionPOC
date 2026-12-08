# Sub-tasks US-TEN04-010 Viewer reads sites and groups without any change action (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the story, the LLD or the decision register. Paths are relative to `source-code/`. Sizes are relative; hours are shared out at sprint planning.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives the cards of one story: the file, the class and method, what to do, what it needs, the test written first and when it is done. The LLD reserved the IDs; none is changed here.

| Item | Value |
|---|---|
| Story | US-TEN04-010 Viewer reads sites and groups without any change action (FE) |
| Epic | EPIC-TEN-04 |
| Built from | LLD-EPIC-TEN-04-sites-and-groups-v0.1.md (slices 6.10); stories.json v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`) |
| Sub-tasks (cards) | 1 |
| Criteria | 2 (1 functional, 1 security) |
| Pseudo-code | Not yet written (pass 2). Each card points to the LLD steps; the pseudo-code is copied from the LLD when pass 2 exists |
| Version | v0.1 draft, 5 December 2026 |

**Test-letter note.** J is a unit test (pytest for the back end, Vitest for the front end), P a pytest API test, E a Playwright journey, S a security test, UX a screen-state check. A full test id is `TC-TEN04-010-<letter><nn>`.

## 2. Acceptance criteria and tests

One row per criterion. A functional criterion has the pair J (Vitest) and E (Playwright); a security criterion has one security test S. The functional numbers count in order; security criteria are counted separately.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN04-010-A1 | AC-TEN-11-11 | Given a user with the Viewer role, when they open Sites and Groups, then they see the table and the note 'You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9).', and Add group, Rename and Deactivate are not offered. | TC-TEN04-010-J01, TC-TEN04-010-E01 | ST-TEN04-010-FE-01 |
| TEN04-010-A2 | AC-SEC-TEN-11-01 | Given a Viewer (20002), when a change is tried directly on the API (the buttons are hidden), then the page shows the server's refusal and nothing changes. | TC-TEN04-010-S01 | ST-TEN04-010-FE-01 |

Test files. J: the test cards (file named on the card).
E: {blue}`frontend/tests/e2e/sites/us-ten04-010.spec.ts`{/blue}. S: {blue}`frontend/tests/e2e/sites/us-ten04-010-security.spec.ts`{/blue}. UX: {blue}`frontend/tests/ux/ten11-<state>.spec.ts`{/blue}. File names are suggested; the LLD names only the J file.

## 3. What must exist first

| Needed | From | Why | Stand-in until it exists |
|---|---|---|---|
| Sign-in, session, roles | EPIC-LGN-01, EPIC-TEN-09, EPIC-SEC-01 | INTERNAL-CONFIRMED; used in All routes; useCurrentRole; reached by Guards (back end); features/auth public door (front end) | Test fixtures with a signed-in Tenant Admin and Viewer |
| Shared front-end items | EPIC-TEN-02 / first builder | INTERNAL-CONFIRMED; used in 6.6 to 6.10; reached by Same paths and names | Created here if absent |
| Console base: stylesheet port (`hf-tokens.css`, `hf-ui.css`), ApiClient, address map | EPIC-LGN-01 (DR-06) | Every screen draws with the ported HF classes | Fixture client in Vitest |
| TenantShell, EmptyState, ViewerNote | EPIC-TEN-01 (DR-06; LLD says EPIC-TEN-02) | Frame and shared notices | Create at the same path and name if absent (first builder wins) |
| Contracts C-TEN04-01 | EPIC-TEN-04 back-end stories | The screen calls them | Mock service with the contract examples |
| ST-TEN04-006-FE-04 | this epic | ST-TEN04-010-FE-01 extends the same file | Create the file; the other story adds its part |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN04-010-FE-01 | J01, E01, S01 | SitesAndGroupsPage: role from useCurrentRole (features/auth, EPIC-LGN-01; fixture until then); ViewerNote; no Add, Rename or Deactivate |

## 5. The sub-tasks

### ST-TEN04-010-FE-01 SitesAndGroupsPage: role from useCurrentRole (features/auth, EPIC-LGN-01; fixtur

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/sites/components/SitesAndGroupsPage/SitesAndGroupsPage.tsx` (Extend) (the file is created first by ST-TEN04-006-FE-04) |
| Classes and methods | SitesAndGroupsPage: role from useCurrentRole (features/auth, EPIC-LGN-01; fixture until then); ViewerNote; no Add, Rename or Deactivate |
| What to do | Add the thin page file: SitesAndGroupsPage: role from useCurrentRole (features/auth, EPIC-LGN-01; fixture until then); ViewerNote; no Add, Rename or Deactivate. It only renders the feature page component.<br>DR-20 v0.2: ViewerNote is built by EPIC-TEN-01. A Viewer may export, so the HF banner text 'and export it' stays (LLD open point D-05: decided 5 Dec 2026).<br>Behaviour: as the LLD 6.10 class row says. |
| Depends on | ST-TEN04-006-FE-04 (same file, built first); Reuse TenantShell, ViewerNote (EPIC-TEN-01), ApiClient (EPIC-LGN-01), per DR-06 |
| Test first | TC-TEN04-010-J01, TC-TEN04-010-E01, TC-TEN04-010-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.10 |
| OWASP | A01 · AC-SEC-TEN-11-01 · Given a Viewer (20002), when a change is tried directly on the API (the buttons are hidden), then the page shows the server's refusal and nothing changes. The control class is built in ST-TEN04-002-BE-03, ST-TEN04-003-BE-01; this card keeps it true on this story's route or screen. |
| HF reference | HF-TEN-11-sites-and-groups.html · states: main (Viewer: 'Read only' badge and banner) · This card draws them with the HF classes of the LLD 6.10 HF table · UX-TEN11-06. |
| Done when | tests J01, E01 pass; the security test S01 of AC-SEC-TEN-11-01 passes, and `@owasp A01 AC-SEC-TEN-11-01` is in the class block of the pseudo-code; the UX test of its states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

## 6. Trace of the sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-TEN04-010-FE-01 | TEN04-010-A1, TEN04-010-A2 | J01, E01, S01 | frontend/src/features/sites/components/SitesAndGroupsPage/SitesAndGroupsPage.tsx | 6.10 |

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
| D-05 | Decided 5 Dec 2026: Viewer may export (DR-20 v0.2); story and HF text stand. | {blue}Banner keeps 'and export it'{/blue} | Decided |
| T-01 | The LLD names the J test file only; the P, E, S and UX test files of this story are not in its tables | {blue}Use the suggested names in section 2 and add them to the LLD v0.2{/blue} | Not yet; the owner decides |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First sub-task document, written from LLD v0.1 pass 1 (no pseudo-code files yet) |
