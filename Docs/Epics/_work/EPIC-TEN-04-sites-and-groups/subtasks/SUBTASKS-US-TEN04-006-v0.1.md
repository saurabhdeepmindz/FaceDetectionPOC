# Sub-tasks US-TEN04-006 Tenant Admin or Viewer reads the table of sites and groups (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the story, the LLD or the decision register. Paths are relative to `source-code/`. Sizes are relative; hours are shared out at sprint planning.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives the cards of one story: the file, the class and method, what to do, what it needs, the test written first and when it is done. The LLD reserved the IDs; none is changed here.

| Item | Value |
|---|---|
| Story | US-TEN04-006 Tenant Admin or Viewer reads the table of sites and groups (FE) |
| Epic | EPIC-TEN-04 |
| Built from | LLD-EPIC-TEN-04-sites-and-groups-v0.1.md (slices 6.0, 6.6); stories.json v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`) |
| Sub-tasks (cards) | 11 |
| Criteria | 3 (2 functional, 1 security) |
| Pseudo-code | Not yet written (pass 2). Each card points to the LLD steps; the pseudo-code is copied from the LLD when pass 2 exists |
| Version | v0.1 draft, 5 December 2026 |

**Test-letter note.** J is a unit test (pytest for the back end, Vitest for the front end), P a pytest API test, E a Playwright journey, S a security test, UX a screen-state check. A full test id is `TC-TEN04-006-<letter><nn>`.

## 2. Acceptance criteria and tests

One row per criterion. A functional criterion has the pair J (Vitest) and E (Playwright); a security criterion has one security test S. The functional numbers count in order; security criteria are counted separately.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN04-006-A1 | AC-TEN-11-01 | Given a Tenant Admin or Viewer opens Sites and Groups, when the page loads, then a table lists the sites and groups of that tenant with Name, Employees and State. | TC-TEN04-006-J01, TC-TEN04-006-E01 | ST-TEN04-006-FE-04, ST-TEN04-006-FE-07 |
| TEN04-006-A2 | AC-TEN-11-10 | Given the tenant has no site or group, when the page opens, then it shows 'No sites or groups yet' and 'Create a group for each site or gate you want to search separately.' with a button Add group. | TC-TEN04-006-J02, TC-TEN04-006-E02 | ST-TEN04-006-FE-04, ST-TEN04-006-FE-06 |
| TEN04-006-A3 | AC-SEC-TEN-11-04 | Given a call with no valid sign-in, when the page asks for the list and the server refuses, then the page shows nothing and takes the user to sign-in. | TC-TEN04-006-S01 | ST-TEN04-006-FE-07 |

Test files. J: ST-TEN04-006-FE-11 (file named on the card).
E: {blue}`frontend/tests/e2e/sites/us-ten04-006.spec.ts`{/blue}. S: {blue}`frontend/tests/e2e/sites/us-ten04-006-security.spec.ts`{/blue}. UX: {blue}`frontend/tests/ux/ten11-<state>.spec.ts`{/blue}. File names are suggested; the LLD names only the J file.

## 3. What must exist first

| Needed | From | Why | Stand-in until it exists |
|---|---|---|---|
| Sign-in, session, roles | EPIC-LGN-01, EPIC-TEN-09, EPIC-SEC-01 | INTERNAL-CONFIRMED; used in All routes; useCurrentRole; reached by Guards (back end); features/auth public door (front end) | Test fixtures with a signed-in Tenant Admin and Viewer |
| Shared front-end items | EPIC-TEN-02 / first builder | INTERNAL-CONFIRMED; used in 6.6 to 6.10; reached by Same paths and names | Created here if absent |
| Foundation cards of this story (slice 6.0): ST-TEN04-006-FE-01, ST-TEN04-006-FE-02 | This story | Shared by the slices of the epic | - |
| Console base: stylesheet port (`hf-tokens.css`, `hf-ui.css`), ApiClient, address map | EPIC-LGN-01 (DR-06) | Every screen draws with the ported HF classes | Fixture client in Vitest |
| TenantShell, EmptyState, ViewerNote | EPIC-TEN-01 (DR-06; LLD says EPIC-TEN-02) | Frame and shared notices | Create at the same path and name if absent (first builder wins) |
| Contracts C-TEN04-01 | EPIC-TEN-04 back-end stories | The screen calls them | Mock service with the contract examples |
| ST-TEN02-005-FE-10 | another epic | ST-TEN04-006-FE-06 extends the same file | Create the file; the other story adds its part |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN04-006-FE-11 | all: J01, E01, J02, E02, S01 | Test pack: write every test of the story from the criteria, as failing placeholders |
| 2 | ST-TEN04-006-FE-09 | none of its own | sitesService: listSites, addSite, renameSite, setSiteState; SiteRow type |
| 3 | ST-TEN04-006-FE-01 | none of its own | ROUTES.tenant.sitesAndKeys.sitesAndGroups = /tenant/sitesandkeys/sitesandgroups (F18) |
| 4 | ST-TEN04-006-FE-07 | J01, E01, S01 | useGroups (TanStack Query); sitesKeys |
| 5 | ST-TEN04-006-FE-08 | none of its own | useActiveGroups: id and name of active groups, for the forms of EPIC-TEN-02 and EPIC-TEN-03 |
| 6 | ST-TEN04-006-FE-02 | none of its own | ConfirmDialog: title, text, Cancel, confirm; disabled while sending |
| 7 | ST-TEN04-006-FE-04 | J01, E01, J02, E02 | SitesAndGroupsPage: header, Add group button, table, dialogs; role-aware (US-TEN04-010) |
| 8 | ST-TEN04-006-FE-05 | none of its own | GroupTable: Name, Employees, State (in words), row actions |
| 9 | ST-TEN04-006-FE-06 | J02, E02 | EmptyState: 'No sites or groups yet' with Add group |
| 10 | ST-TEN04-006-FE-03 | none of its own | page: renders SitesAndGroupsPage |
| 11 | ST-TEN04-006-FE-10 | none of its own | index: export SitesAndGroupsPage, useActiveGroups |

## 5. The sub-tasks

### ST-TEN04-006-FE-01 ROUTES.tenant.sitesAndKeys.sitesAndGroups = /tenant/sitesandkeys/sitesandgroups 

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/constants/addressMap.ts` (Extend) (file of its owner, not yet in the skeleton) |
| Classes and methods | ROUTES.tenant.sitesAndKeys.sitesAndGroups = /tenant/sitesandkeys/sitesandgroups (F18) |
| What to do | Add the route constant: ROUTES.tenant.sitesAndKeys.sitesAndGroups = /tenant/sitesandkeys/sitesandgroups (F18).<br>Behaviour: as the LLD 6.0 class row says. |
| Depends on | ST-TEN04-006-FE-11 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN04-006-FE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| HF reference | HF-TEN-11-sites-and-groups.html · states: main, empty-list · This card draws nothing itself; the screen states UX-TEN11-01, UX-TEN11-05 cannot pass without it. |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-006-FE-02 ConfirmDialog: title, text, Cancel, confirm; disabled while sending

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/components/console/ConfirmDialog/ConfirmDialog.tsx` (New) |
| Classes and methods | ConfirmDialog: title, text, Cancel, confirm; disabled while sending |
| What to do | Build the component: ConfirmDialog: title, text, Cancel, confirm; disabled while sending. Use the ported HF classes of the LLD 6.0 HF table; draw every state of the story.<br>Behaviour: as the LLD 6.0 class row says. |
| Depends on | ST-TEN04-006-FE-11 (tests first); Reuse TenantShell, ViewerNote (EPIC-TEN-01), ApiClient (EPIC-LGN-01), per DR-06 |
| Test first | No test id of its own. Written first in ST-TEN04-006-FE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| HF reference | HF-TEN-11-sites-and-groups.html · states: main, empty-list · This card draws them with the HF classes of the LLD 6.0 HF table · UX-TEN11-01, UX-TEN11-05. |
| Done when | the unit tests that touch this file pass; the UX test of its states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Credential question: the form carries no password, code or e-mail address (ids, names, files only)<br>Not applicable: branch table, rollback test, date rule, identifiers in the path, late call. |

### ST-TEN04-006-FE-03 page: renders SitesAndGroupsPage

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/app/(tenant)/sitesandkeys/sitesandgroups/page.tsx` (New) |
| Classes and methods | page: renders SitesAndGroupsPage |
| What to do | Add the thin page file: page: renders SitesAndGroupsPage. It only renders the feature page component.<br>DR-06: TenantShell is built by EPIC-TEN-01; stylesheet port, ApiClient and address map by EPIC-LGN-01 (LLD says EPIC-TEN-02).<br>Behaviour: as the LLD 6.6 class row says. |
| Depends on | ST-TEN04-006-FE-11 (tests first); ST-TEN04-006-FE-02; ST-TEN04-006-FE-04; ST-TEN04-006-FE-05; ST-TEN04-006-FE-06; ST-TEN04-006-FE-07; ST-TEN04-006-FE-08; Reuse TenantShell, ViewerNote (EPIC-TEN-01), ApiClient (EPIC-LGN-01), per DR-06 |
| Test first | No test id of its own. Written first in ST-TEN04-006-FE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 |
| HF reference | HF-TEN-11-sites-and-groups.html · states: main, empty-list · This card draws them with the HF classes of the LLD 6.6 HF table · UX-TEN11-01, UX-TEN11-05. |
| Done when | the unit tests that touch this file pass; the UX test of its states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-006-FE-04 SitesAndGroupsPage: header, Add group button, table, dialogs; role-aware (US-TEN

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/sites/components/SitesAndGroupsPage/SitesAndGroupsPage.tsx` (New) |
| Classes and methods | SitesAndGroupsPage: header, Add group button, table, dialogs; role-aware (US-TEN04-010) |
| What to do | Build the component: SitesAndGroupsPage: header, Add group button, table, dialogs; role-aware (US-TEN04-010). Use the ported HF classes of the LLD 6.6 HF table; draw every state of the story.<br>Steps, in order:<br>1. On open ask C-TEN04-01.<br>2. Draw the table with state in words (Active, Deactivated); a deactivated entry keeps its employee count.<br>3. Names are plain text.<br>4. No identifier column: {blue}Suggested - to confirm: show the identifier read-only (B-06){/blue}.<br>5. Empty: EmptyState with Add group (not for a Viewer).<br>6. 401: sign-in and draw nothing (A07: AC-SEC-TEN-11-04).<br>7. 5xx or network: message and Retry.<br>8. `useActiveGroups` asks `state=active` and returns id and name for the forms of EPIC-TEN-02 and EPIC-TEN-03 through the public door of the feature (F7). |
| Depends on | ST-TEN04-006-FE-11 (tests first); ST-TEN04-006-FE-07; ST-TEN04-006-FE-08; Reuse TenantShell, ViewerNote (EPIC-TEN-01), ApiClient (EPIC-LGN-01), per DR-06 |
| Test first | TC-TEN04-006-J01, TC-TEN04-006-E01, TC-TEN04-006-J02, TC-TEN04-006-E02. Written first in ST-TEN04-006-FE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 Steps paragraph |
| HF reference | HF-TEN-11-sites-and-groups.html · states: main, empty-list · This card draws them with the HF classes of the LLD 6.6 HF table · UX-TEN11-01, UX-TEN11-05. |
| Done when | tests J01, E01, J02, E02 pass; the UX test of its states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-006-FE-05 GroupTable: Name, Employees, State (in words), row actions

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/sites/components/GroupTable/GroupTable.tsx` (New) |
| Classes and methods | GroupTable: Name, Employees, State (in words), row actions |
| What to do | Build the component: GroupTable: Name, Employees, State (in words), row actions. Use the ported HF classes of the LLD 6.6 HF table; draw every state of the story.<br>Behaviour: as the LLD 6.6 class row says. |
| Depends on | ST-TEN04-006-FE-11 (tests first); ST-TEN04-006-FE-07; ST-TEN04-006-FE-08; Reuse TenantShell, ViewerNote (EPIC-TEN-01), ApiClient (EPIC-LGN-01), per DR-06 |
| Test first | No test id of its own. Written first in ST-TEN04-006-FE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 |
| HF reference | HF-TEN-11-sites-and-groups.html · states: main, empty-list · This card draws them with the HF classes of the LLD 6.6 HF table · UX-TEN11-01, UX-TEN11-05. |
| Done when | the unit tests that touch this file pass; the UX test of its states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-006-FE-06 EmptyState: 'No sites or groups yet' with Add group

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/components/console/EmptyState/EmptyState.tsx` (Reuse) |
| Classes and methods | EmptyState: 'No sites or groups yet' with Add group |
| What to do | Build the component: EmptyState: 'No sites or groups yet' with Add group. Use the ported HF classes of the LLD 6.6 HF table; draw every state of the story.<br>DR-06: EmptyState is built by EPIC-TEN-01 (LLD says the file of ST-TEN02-005-FE-10 of EPIC-TEN-02).<br>Behaviour: as the LLD 6.6 class row says. |
| Depends on | ST-TEN04-006-FE-11 (tests first); ST-TEN04-006-FE-07; ST-TEN04-006-FE-08; ST-TEN02-005-FE-10 (same file, built first); Reuse TenantShell, ViewerNote (EPIC-TEN-01), ApiClient (EPIC-LGN-01), per DR-06 |
| Test first | TC-TEN04-006-J02, TC-TEN04-006-E02. Written first in ST-TEN04-006-FE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 |
| HF reference | HF-TEN-11-sites-and-groups.html · states: main, empty-list · This card draws them with the HF classes of the LLD 6.6 HF table · UX-TEN11-01, UX-TEN11-05. |
| Done when | tests J02, E02 pass; the UX test of its states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-006-FE-07 useGroups (TanStack Query); sitesKeys

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/sites/hooks/useGroups.ts` (New)<br>`frontend/src/features/sites/hooks/sites.keys.ts` (New) |
| Classes and methods | useGroups (TanStack Query); sitesKeys |
| What to do | Write the hook: useGroups (TanStack Query); sitesKeys.<br>Steps, in order:<br>1. On open ask C-TEN04-01.<br>2. Draw the table with state in words (Active, Deactivated); a deactivated entry keeps its employee count.<br>3. Names are plain text.<br>4. No identifier column: {blue}Suggested - to confirm: show the identifier read-only (B-06){/blue}.<br>5. Empty: EmptyState with Add group (not for a Viewer).<br>6. 401: sign-in and draw nothing (A07: AC-SEC-TEN-11-04).<br>7. 5xx or network: message and Retry.<br>8. `useActiveGroups` asks `state=active` and returns id and name for the forms of EPIC-TEN-02 and EPIC-TEN-03 through the public door of the feature (F7). |
| Depends on | ST-TEN04-006-FE-11 (tests first); Reuse ApiClient (EPIC-LGN-01) |
| Test first | TC-TEN04-006-J01, TC-TEN04-006-E01, TC-TEN04-006-S01. Written first in ST-TEN04-006-FE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 Steps paragraph |
| OWASP | A01, A07 · AC-SEC-TEN-11-04 · Given a call with no valid sign-in, when the page asks for the list and the server refuses, then the page shows nothing and takes the user to sign-in. The control class is built in ST-TEN04-001-BE-08; this card keeps it true on this story's route or screen. |
| HF reference | HF-TEN-11-sites-and-groups.html · states: main, empty-list · This card draws nothing itself; the screen states UX-TEN11-01, UX-TEN11-05 cannot pass without it. |
| Done when | tests J01, E01 pass; the security test S01 of AC-SEC-TEN-11-04 passes, and `@owasp A01 AC-SEC-TEN-11-04` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401: S01; 403: J01; 500 and network: no internal text in the body; shared handler tests of EPIC-SEC-01 (no 500 branch is added here); Late call: a reply that arrives after sign-out or after the page is left is dropped (tests S01)<br>Not applicable: rollback test, date rule, identifiers in the path, credential question. |

### ST-TEN04-006-FE-08 useActiveGroups: id and name of active groups, for the forms of EPIC-TEN-02 and 

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/sites/hooks/useActiveGroups.ts` (New) |
| Classes and methods | useActiveGroups: id and name of active groups, for the forms of EPIC-TEN-02 and EPIC-TEN-03 |
| What to do | Write the hook: useActiveGroups: id and name of active groups, for the forms of EPIC-TEN-02 and EPIC-TEN-03.<br>Behaviour: as the LLD 6.6 class row says. |
| Depends on | ST-TEN04-006-FE-11 (tests first); Reuse ApiClient (EPIC-LGN-01) |
| Test first | No test id of its own. Written first in ST-TEN04-006-FE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 |
| HF reference | HF-TEN-11-sites-and-groups.html · states: main, empty-list · This card draws nothing itself; the screen states UX-TEN11-01, UX-TEN11-05 cannot pass without it. |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 401: S01; 403: J01; 500 and network: no internal text in the body; shared handler tests of EPIC-SEC-01 (no 500 branch is added here); Late call: a reply that arrives after sign-out or after the page is left is dropped (tests S01)<br>Not applicable: rollback test, date rule, identifiers in the path, credential question. |

### ST-TEN04-006-FE-09 sitesService: listSites, addSite, renameSite, setSiteState; SiteRow type

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/sites/services/sites.service.ts` (New)<br>`types/site.types.ts` (New) |
| Classes and methods | sitesService: listSites, addSite, renameSite, setSiteState; SiteRow type |
| What to do | Write the service: sitesService: listSites, addSite, renameSite, setSiteState; SiteRow type. Keep each method under 30 lines and the class under 250.<br>Behaviour: as the LLD 6.6 class row says. |
| Depends on | ST-TEN04-006-FE-11 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN04-006-FE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 |
| HF reference | HF-TEN-11-sites-and-groups.html · states: main, empty-list · This card draws nothing itself; the screen states UX-TEN11-01, UX-TEN11-05 cannot pass without it. |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-006-FE-10 index: export SitesAndGroupsPage, useActiveGroups

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/features/sites/index.ts` (Extend) |
| Classes and methods | index: export SitesAndGroupsPage, useActiveGroups |
| What to do | Extend the feature door: index: export SitesAndGroupsPage, useActiveGroups. Other features import only from here (rule F7).<br>Behaviour: as the LLD 6.6 class row says. |
| Depends on | ST-TEN04-006-FE-11 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN04-006-FE-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 |
| HF reference | HF-TEN-11-sites-and-groups.html · states: main, empty-list · This card draws nothing itself; the screen states UX-TEN11-01, UX-TEN11-05 cannot pass without it. |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-006-FE-11 GroupTableTests, SitesAndGroupsPageTests (J)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/sites/components/GroupTable/GroupTable.test.tsx` (New) |
| Classes and methods | GroupTableTests, SitesAndGroupsPageTests (J) |
| What to do | Write the tests of the story from the criteria in section 2: GroupTableTests, SitesAndGroupsPageTests (J). Each test starts as a failing placeholder and becomes real as the cards are built.<br>Also create the E file `frontend/tests/e2e/sites/us-ten04-006.spec.ts`, the S file `frontend/tests/e2e/sites/us-ten04-006-security.spec.ts` and the UX specs in `frontend/tests/ux/` (suggested names) for section 2 and the UX ids UX-TEN11-01, UX-TEN11-05. |
| Depends on | Nothing in this story |
| Test first | This card is the test pack. Tests: J01, E01, J02, E02, S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 |
| HF reference | HF-TEN-11-sites-and-groups.html · states: main, empty-list · This card owns the UX spec: one check per state (UX-TEN11-01, UX-TEN11-05) in `frontend/tests/ux/` (Suggested path). |
| Done when | every test of the story exists, failed for the right reason before the code, and passes at the end; S tests are saved under `.../test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

## 6. Trace of the sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-TEN04-006-FE-01 | - | - | frontend/src/constants/addressMap.ts | 6.0 |
| ST-TEN04-006-FE-02 | - | - | frontend/src/components/console/ConfirmDialog/ConfirmDialog.tsx (+ index.ts) | 6.0 |
| ST-TEN04-006-FE-03 | - | - | frontend/src/app/(tenant)/sitesandkeys/sitesandgroups/page.tsx | 6.6 |
| ST-TEN04-006-FE-04 | TEN04-006-A1, TEN04-006-A2 | J01, E01, J02, E02 | frontend/src/features/sites/components/SitesAndGroupsPage/SitesAndGroupsPage.tsx (+ index.ts) | 6.6 |
| ST-TEN04-006-FE-05 | - | - | frontend/src/features/sites/components/GroupTable/GroupTable.tsx (+ index.ts) | 6.6 |
| ST-TEN04-006-FE-06 | TEN04-006-A2 | J02, E02 | frontend/src/components/console/EmptyState/EmptyState.tsx | 6.6 |
| ST-TEN04-006-FE-07 | TEN04-006-A1, TEN04-006-A3 | J01, E01, S01 | frontend/src/features/sites/hooks/useGroups.ts and sites.keys.ts | 6.6 |
| ST-TEN04-006-FE-08 | - | - | frontend/src/features/sites/hooks/useActiveGroups.ts | 6.6 |
| ST-TEN04-006-FE-09 | - | - | frontend/src/features/sites/services/sites.service.ts and types/site.types.ts | 6.6 |
| ST-TEN04-006-FE-10 | - | - | frontend/src/features/sites/index.ts | 6.6 |
| ST-TEN04-006-FE-11 | - | - | frontend/src/features/sites/components/GroupTable/GroupTable.test.tsx | 6.6 |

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
| B-06 | The page does not show the identifier terminals send | {blue}Show the identifier read-only; fix 'never changes on rename' in FR-007.1{/blue} | Not yet; the owner decides |
| B-08 | Limits, name rules and deactivating while a bulk upload runs | {blue}Maximum 100, name 3 to 60; rows already queued continue, new rows are refused{/blue} | Not yet; the owner decides |
| T-01 | The LLD names the J test file only; the P, E, S and UX test files of this story are not in its tables | {blue}Use the suggested names in section 2 and add them to the LLD v0.2{/blue} | Not yet; the owner decides |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First sub-task document, written from LLD v0.1 pass 1 (no pseudo-code files yet) |
