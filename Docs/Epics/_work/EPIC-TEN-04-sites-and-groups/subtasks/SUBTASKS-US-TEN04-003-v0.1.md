# Sub-tasks US-TEN04-003 Tenant Admin renames a site or group (server) (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the story, the LLD or the decision register. Paths are relative to `source-code/`. Sizes are relative; hours are shared out at sprint planning.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives the cards of one story: the file, the class and method, what to do, what it needs, the test written first and when it is done. The LLD reserved the IDs; none is changed here.

| Item | Value |
|---|---|
| Story | US-TEN04-003 Tenant Admin renames a site or group (server) (BE) |
| Epic | EPIC-TEN-04 |
| Built from | LLD-EPIC-TEN-04-sites-and-groups-v0.1.md (slices 6.3); stories.json v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`) |
| Sub-tasks (cards) | 6 |
| Criteria | 5 (1 functional, 4 security) |
| Pseudo-code | Not yet written (pass 2). Each card points to the LLD steps; the pseudo-code is copied from the LLD when pass 2 exists |
| Version | v0.1 draft, 5 December 2026 |

**Test-letter note.** J is a unit test (pytest for the back end, Vitest for the front end), P a pytest API test, E a Playwright journey, S a security test, UX a screen-state check. A full test id is `TC-TEN04-003-<letter><nn>`.

## 2. Acceptance criteria and tests

One row per criterion. A functional criterion has the pair J (unit) and P (API); a security criterion has one security test S. The functional numbers count in order; security criteria are counted separately.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN04-003-A1 | AC-TEN-11-04 | Given a group, when the admin renames it with a valid new name, then only the name changes: the employees, the records and the group identifier that terminals send stay the same. The change and its audit entry are written together or not at all. | TC-TEN04-003-J01, TC-TEN04-003-P01 | ST-TEN04-003-BE-01, ST-TEN04-003-BE-02 |
| TEN04-003-A2 | AC-SEC-TEN-11-01 | Given a Viewer (20002), when they call rename directly on the API, then the server refuses with the standard error, nothing changes and a security-log entry is written. | TC-TEN04-003-S01 | ST-TEN04-003-BE-01 |
| TEN04-003-A3 | AC-SEC-TEN-11-02 | Given a signed-in user of tenant A, when they send the identifier of a site or group of tenant B in a rename call, then nothing of tenant B changes or is returned, and the answer is the standard refusal. | TC-TEN04-003-S02 | ST-TEN04-003-BE-01 |
| TEN04-003-A4 | AC-SEC-TEN-11-05 | Given a name that is too long, too short, holds markup, quotes or statement separators, or only spaces, when it is renamed, then the server refuses the wrong values naming the field, treats the rest as plain text, and the name is later shown as text and never runs. | TC-TEN04-003-S03 | ST-TEN04-003-BE-02 |
| TEN04-003-A5 | AC-SEC-TEN-11-08 | Given a rename, when it happens (also when refused), then an entry with who, what (old and new name) and when is written to the audit log. | TC-TEN04-003-S04 | ST-TEN04-003-BE-04 |

Test files. J: ST-TEN04-003-BE-06 (file named on the card).
P: {blue}`backend/tests/api/test_us_ten04_003.py`{/blue}. S: {blue}`backend/tests/security/test_us_ten04_003.py`{/blue}, saved under `.../test-results/security/`. File names are suggested; the LLD names only the J file.

## 3. What must exist first

| Needed | From | Why | Stand-in until it exists |
|---|---|---|---|
| Sign-in, session, roles | EPIC-LGN-01, EPIC-TEN-09, EPIC-SEC-01 | INTERNAL-CONFIRMED; used in All routes; useCurrentRole; reached by Guards (back end); features/auth public door (front end) | Test fixtures with a signed-in Tenant Admin and Viewer |
| ST-TEN04-001-BE-12 | this epic | ST-TEN04-003-BE-04 extends the same file | Create the file; the other story adds its part |
| ST-TEN04-001-BE-14 | this epic | ST-TEN04-003-BE-05 extends the same file | Create the file; the other story adds its part |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN04-003-BE-06 | all: J01, P01, S01, S02, S03, S04 | Test pack: write every test of the story from the criteria, as failing placeholders |
| 2 | ST-TEN04-003-BE-05 | none of its own | DatabaseSiteRepository: rename |
| 3 | ST-TEN04-003-BE-02 | J01, P01, S03 | SiteRenameRequest: validate_name, forbid unknown fields |
| 4 | ST-TEN04-003-BE-03 | none of its own | SitePatchService: apply (rename or state change by the body type) |
| 5 | ST-TEN04-003-BE-04 | S04 | SiteService: rename_site |
| 6 | ST-TEN04-003-BE-01 | J01, P01, S01, S02 | sites_router: patch_site (PATCH /admin/v1/sites/{site_id}; body is a rename or a state change) |

## 5. The sub-tasks

### ST-TEN04-003-BE-01 sites_router: patch_site (PATCH /admin/v1/sites/{site_id}; body is a rename or a

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/workspace/sites_router.py` (Extend) |
| Classes and methods | sites_router: patch_site (PATCH /admin/v1/sites/{site_id}; body is a rename or a state change) |
| What to do | Add the route handler in the router file. Keep it thin: guard, schema, one service call, presenter. No business rule here. Handler: sites_router: patch_site (PATCH /admin/v1/sites/{site_id}; body is a rename or a state change).<br>Behaviour: as the LLD 6.3 class row says.<br>Call the platform class; do not rebuild it: Reuse RolePermissionPolicy (EPIC-SEC-01). |
| Depends on | ST-TEN04-003-BE-06 (tests first); ST-TEN04-003-BE-02; ST-TEN04-003-BE-03; ST-TEN04-003-BE-04; Reuse RolePermissionPolicy (EPIC-SEC-01) |
| Test first | TC-TEN04-003-J01, TC-TEN04-003-P01, TC-TEN04-003-S01, TC-TEN04-003-S02. Written first in ST-TEN04-003-BE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 |
| OWASP | A01 · AC-SEC-TEN-11-01 · A Viewer cannot rename, deactivate or activate<br>A01 · AC-SEC-TEN-11-02 · Given a signed-in user of tenant A, when they send the identifier of a site or group of tenant B in a rename call, then nothing of tenant B changes or is returned, and the answer is the standard refusal. The control class is built in ST-TEN04-001-BE-14; this card keeps it true on this story's route or screen. |
| Done when | tests J01, P01 pass; the security test S01, S02 of AC-SEC-TEN-11-01, AC-SEC-TEN-11-02 passes, and `@owasp A01 AC-SEC-TEN-11-01` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 403: S01; 404: S02; 400: S03; 500 and network: no internal text in the body; shared handler tests of EPIC-SEC-01 (no 500 branch is added here); Identifiers in the path: `site_id` has one stated format and the shared pipe refuses anything else before a lookup; the route is added to the hostile-input sweep and the company-scope manifest<br>Not applicable: rollback test, date rule, credential question, late call. |

### ST-TEN04-003-BE-02 SiteRenameRequest: validate_name, forbid unknown fields

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/workspace/site_rename_schema.py` (New) |
| Classes and methods | SiteRenameRequest: validate_name, forbid unknown fields |
| What to do | Write the request or response model: SiteRenameRequest: validate_name, forbid unknown fields. Refuse unknown fields; validate before any work; a reply never holds a photo, a template or a secret.<br>Behaviour: as the LLD 6.3 class row says. |
| Depends on | ST-TEN04-003-BE-06 (tests first) |
| Test first | TC-TEN04-003-J01, TC-TEN04-003-P01, TC-TEN04-003-S03. Written first in ST-TEN04-003-BE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 |
| OWASP | A03 · AC-SEC-TEN-11-05 · Given a name that is too long, too short, holds markup, quotes or statement separators, or only spaces, when it is renamed, then the server refuses the wrong values naming the field, treats the rest as plain text, and the name is later shown as text and never runs. The control class is built in ST-TEN04-002-BE-06; this card keeps it true on this story's route or screen. |
| Done when | tests J01, P01 pass; the security test S03 of AC-SEC-TEN-11-05 passes, and `@owasp A03 AC-SEC-TEN-11-05` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-003-BE-03 SitePatchService: apply (rename or state change by the body type)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/sites/services/site_patch_service.py` (New) |
| Classes and methods | SitePatchService: apply (rename or state change by the body type) |
| What to do | Write the service: SitePatchService: apply (rename or state change by the body type). Keep each method under 30 lines and the class under 250.<br>Behaviour: as the LLD 6.3 class row says. |
| Depends on | ST-TEN04-003-BE-06 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN04-003-BE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-003-BE-04 SiteService: rename_site

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/sites/services/site_service.py` (Extend) (the file is created first by ST-TEN04-001-BE-12) |
| Classes and methods | SiteService: rename_site |
| What to do | Write the service: SiteService: rename_site. Keep each method under 30 lines and the class under 250.<br>Behaviour: as the LLD 6.3 class row says.<br>Call the platform class; do not rebuild it: Reuse AuditService (EPIC-SEC-01). |
| Depends on | ST-TEN04-003-BE-06 (tests first); ST-TEN04-001-BE-12 (same file, built first); Reuse AuditService (EPIC-SEC-01) |
| Test first | TC-TEN04-003-S04. Written first in ST-TEN04-003-BE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 |
| OWASP | A09 · AC-SEC-TEN-11-08 · Rename writes the old and new name |
| Done when | the unit tests that touch this file pass; the security test S04 of AC-SEC-TEN-11-08 passes, and `@owasp A09 AC-SEC-TEN-11-08` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: force the second write to fail and show the first is undone (tests J01)<br>Not applicable: branch table, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-003-BE-05 DatabaseSiteRepository: rename

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/sites/repositories/site/database.py` (Extend) (the file is created first by ST-TEN04-001-BE-14) |
| Classes and methods | DatabaseSiteRepository: rename |
| What to do | Write the database repository: DatabaseSiteRepository: rename. Bound parameters only, and the tenant filter on every method.<br>Behaviour: as the LLD 6.3 class row says. |
| Depends on | ST-TEN04-003-BE-06 (tests first); ST-TEN04-001-BE-14 (same file, built first) |
| Test first | No test id of its own. Written first in ST-TEN04-003-BE-06. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-003-BE-06 SiteRenameTests (J)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/sites/services/test_site_rename.py` (New) |
| Classes and methods | SiteRenameTests (J) |
| What to do | Write the tests of the story from the criteria in section 2: SiteRenameTests (J). Each test starts as a failing placeholder and becomes real as the cards are built.<br>Also create the P file `backend/tests/api/test_us_ten04_003.py` and the S file `backend/tests/security/test_us_ten04_003.py` (suggested names) for the P and S cases of section 2. |
| Depends on | Nothing in this story |
| Test first | This card is the test pack. Tests: J01, P01, S01, S02, S03, S04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 |
| Done when | every test of the story exists, failed for the right reason before the code, and passes at the end; S tests are saved under `.../test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

## 6. Trace of the sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-TEN04-003-BE-01 | TEN04-003-A1, TEN04-003-A2, TEN04-003-A3 | J01, P01, S01, S02 | backend/apps/admin_api/routers/workspace/sites_router.py | 6.3 |
| ST-TEN04-003-BE-02 | TEN04-003-A1, TEN04-003-A4 | J01, P01, S03 | backend/apps/admin_api/schemas/workspace/site_rename_schema.py | 6.3 |
| ST-TEN04-003-BE-03 | - | - | backend/libs/sites/services/site_patch_service.py | 6.3 |
| ST-TEN04-003-BE-04 | TEN04-003-A5 | S04 | backend/libs/sites/services/site_service.py | 6.3 |
| ST-TEN04-003-BE-05 | - | - | backend/libs/sites/repositories/site/database.py | 6.3 |
| ST-TEN04-003-BE-06 | - | - | backend/libs/sites/services/test_site_rename.py | 6.3 |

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
| B-08 | Limits, name rules and deactivating while a bulk upload runs | {blue}Maximum 100, name 3 to 60; rows already queued continue, new rows are refused{/blue} | Not yet; the owner decides |
| T-01 | The LLD names the J test file only; the P, E, S and UX test files of this story are not in its tables | {blue}Use the suggested names in section 2 and add them to the LLD v0.2{/blue} | Not yet; the owner decides |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First sub-task document, written from LLD v0.1 pass 1 (no pseudo-code files yet) |
