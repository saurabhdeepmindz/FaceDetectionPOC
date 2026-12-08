# Sub-tasks US-TEN04-002 Tenant Admin adds a site or group (server) (v0.1)

FaceDetectAPI (FDAPI) - Phase 1 - draft v0.1 - 5 December 2026 - Author: Deepmindz

Colours: text in {blue}blue{/blue} is Suggested - to confirm; text in black is stated in the story, the LLD or the decision register. Paths are relative to `source-code/`. Sizes are relative; hours are shared out at sprint planning.

## 1. Purpose and status

A sub-task is the smallest piece a developer picks up. This document gives the cards of one story: the file, the class and method, what to do, what it needs, the test written first and when it is done. The LLD reserved the IDs; none is changed here.

| Item | Value |
|---|---|
| Story | US-TEN04-002 Tenant Admin adds a site or group (server) (BE) |
| Epic | EPIC-TEN-04 |
| Built from | LLD-EPIC-TEN-04-sites-and-groups-v0.1.md (slices 6.0, 6.2); stories.json v0.1; decision register DR-01 to DR-22 (`docs/foundation/DECISIONS-LLD-v0.1.md`) |
| Sub-tasks (cards) | 10 |
| Criteria | 7 (2 functional, 5 security) |
| Pseudo-code | Not yet written (pass 2). Each card points to the LLD steps; the pseudo-code is copied from the LLD when pass 2 exists |
| Version | v0.1 draft, 5 December 2026 |

**Test-letter note.** J is a unit test (pytest for the back end, Vitest for the front end), P a pytest API test, E a Playwright journey, S a security test, UX a screen-state check. A full test id is `TC-TEN04-002-<letter><nn>`.

## 2. Acceptance criteria and tests

One row per criterion. A functional criterion has the pair J (unit) and P (API); a security criterion has one security test S. The functional numbers count in order; security criteria are counted separately.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN04-002-A1 | AC-TEN-11-02 | Given a valid new name, when the Tenant Admin adds it, then a site or group with that name is created active inside the tenant, shown in the list and ready for employees; no parent or owner has to be chosen. The entry and its audit entry are written together; if one cannot be written, neither is. | TC-TEN04-002-J01, TC-TEN04-002-P01 | ST-TEN04-002-BE-05, ST-TEN04-002-BE-09 |
| TEN04-002-A2 | AC-TEN-11-03 | Given a name that is empty or already used by another site or group of the tenant, when the admin confirms, then the server refuses it, says why, and nothing is created. | TC-TEN04-002-J02, TC-TEN04-002-P02 | ST-TEN04-002-BE-05, ST-TEN04-002-BE-03 |
| TEN04-002-A3 | AC-SEC-TEN-11-01 | Given a Viewer (20002), when they call add directly on the API (the buttons are hidden), then the server refuses with the standard error, nothing changes and a security-log entry is written. | TC-TEN04-002-S01 | ST-TEN04-002-BE-03 |
| TEN04-002-A4 | AC-SEC-TEN-11-05 | Given a name that is too long, too short, holds markup, quotes or statement separators, or only spaces, when it is added, then the server refuses the wrong values naming the field, treats the rest as plain text, and the name is later shown as text and never runs. | TC-TEN04-002-S02 | ST-TEN04-002-BE-06 |
| TEN04-002-A5 | AC-SEC-TEN-11-07 | Given Add group is sent twice (double click or retry), when the second arrives, then it has no second effect: one group only. | TC-TEN04-002-S03 | ST-TEN04-002-BE-03 |
| TEN04-002-A6 | AC-SEC-TEN-11-08 | Given an add, when it happens (also when refused), then an entry with who, what and when is written to the audit log. | TC-TEN04-002-S04 | ST-TEN04-002-BE-05 |
| TEN04-002-A7 | AC-SEC-TEN-11-11 | {blue}Given a tenant that already holds the stated maximum number of sites and groups, when another is added, then it is refused with the standard error. (The maximum is not stated; 100 is suggested.){/blue} | TC-TEN04-002-S05 | ST-TEN04-002-BE-07 |

Test files. J: ST-TEN04-002-BE-10 (file named on the card).
P: {blue}`backend/tests/api/test_us_ten04_002.py`{/blue}. S: {blue}`backend/tests/security/test_us_ten04_002.py`{/blue}, saved under `.../test-results/security/`. File names are suggested; the LLD names only the J file.

## 3. What must exist first

| Needed | From | Why | Stand-in until it exists |
|---|---|---|---|
| Reuse RolePermissionPolicy.is_allowed | EPIC-SEC-01 | ST-TEN04-001-BE-06; call it, do not rebuild it | Fake in the unit tests |
| Reuse IdempotencyService.run_once | EPIC-SEC-01 | Add group (AC-SEC-TEN-11-07); call it, do not rebuild it | Fake in the unit tests |
| Reuse AuditService.record | EPIC-SEC-01 | Add, rename, state change; call it, do not rebuild it | Fake in the unit tests |
| Sign-in, session, roles | EPIC-LGN-01, EPIC-TEN-09, EPIC-SEC-01 | INTERNAL-CONFIRMED; used in All routes; useCurrentRole; reached by Guards (back end); features/auth public door (front end) | Test fixtures with a signed-in Tenant Admin and Viewer |
| Foundation cards of this story (slice 6.0): ST-TEN04-002-BE-01, ST-TEN04-002-BE-02 | This story | Shared by the slices of the epic | - |
| ST-TEN04-001-BE-12 | this epic | ST-TEN04-002-BE-05 extends the same file | Create the file; the other story adds its part |
| ST-TEN04-001-BE-14 | this epic | ST-TEN04-002-BE-09 extends the same file | Create the file; the other story adds its part |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN04-002-BE-10 | all: J01, P01, J02, P02, S01, S02, S03, S04, S05 | Test pack: write every test of the story from the criteria, as failing placeholders |
| 2 | ST-TEN04-002-BE-01 | none of its own | WorkspaceLimits: max_sites 100, name_min 3, name_max 60 (suggested, B-08) |
| 3 | ST-TEN04-002-BE-02 | none of its own | SiteAuditAction: created, renamed, deactivated, activated, refused (action codes read by EPIC-TEN-07) |
| 4 | ST-TEN04-002-BE-09 | J01, P01 | DatabaseSiteRepository: insert, count, name_key_exists |
| 5 | ST-TEN04-002-BE-08 | none of its own | DuplicateSiteNameException: DUPLICATE_NAME 409; SiteLimitReachedException: LIMIT_REACHED |
| 6 | ST-TEN04-002-BE-06 | S02 | SiteNamePolicy: normalise (name_key: lower case, spaces removed), validate (3 to 60, allowed characters, not blank) |
| 7 | ST-TEN04-002-BE-07 | S05 | SiteLimitPolicy: check (at most WorkspaceLimits.max_sites) |
| 8 | ST-TEN04-002-BE-04 | none of its own | SiteCreateRequest: validate_name, forbid unknown fields |
| 9 | ST-TEN04-002-BE-05 | J01, P01, J02, P02, S04 | SiteService: add_site |
| 10 | ST-TEN04-002-BE-03 | J02, P02, S01, S03 | sites_router: add_site (POST /admin/v1/sites, Idempotency-Key) |

## 5. The sub-tasks

### ST-TEN04-002-BE-01 WorkspaceLimits: max_sites 100, name_min 3, name_max 60 (suggested, B-08)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/config/workspace_limits.py` (New) |
| Classes and methods | WorkspaceLimits: max_sites 100, name_min 3, name_max 60 (suggested, B-08) |
| What to do | Write the typed settings class: WorkspaceLimits: max_sites 100, name_min 3, name_max 60 (suggested, B-08). Fixed safe defaults; every limit is a setting.<br>Behaviour: as the LLD 6.0 class row says. |
| Depends on | ST-TEN04-002-BE-10 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN04-002-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-002-BE-02 SiteAuditAction: created, renamed, deactivated, activated, refused (action codes

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/sites/enums/site_audit_action_enum.py` (New) |
| Classes and methods | SiteAuditAction: created, renamed, deactivated, activated, refused (action codes read by EPIC-TEN-07) |
| What to do | Write the enum: SiteAuditAction: created, renamed, deactivated, activated, refused (action codes read by EPIC-TEN-07).<br>Behaviour: as the LLD 6.0 class row says. |
| Depends on | ST-TEN04-002-BE-10 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN04-002-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-002-BE-03 sites_router: add_site (POST /admin/v1/sites, Idempotency-Key)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/workspace/sites_router.py` (Extend) |
| Classes and methods | sites_router: add_site (POST /admin/v1/sites, Idempotency-Key) |
| What to do | Add the route handler in the router file. Keep it thin: guard, schema, one service call, presenter. No business rule here. Handler: sites_router: add_site (POST /admin/v1/sites, Idempotency-Key).<br>Steps, in order:<br>1. Guard: role sites.write (Tenant Admin only), tenant writable, Idempotency-Key; a repeat with the same key returns the first reply (RolePermissionPolicy.is_allowed; IdempotencyService.run_once).<br>Call the platform class; do not rebuild it: Reuse IdempotencyService (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01). |
| Depends on | ST-TEN04-002-BE-10 (tests first); ST-TEN04-002-BE-04; ST-TEN04-002-BE-05; Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse IdempotencyService (EPIC-SEC-01) |
| Test first | TC-TEN04-002-J02, TC-TEN04-002-P02, TC-TEN04-002-S01, TC-TEN04-002-S03. Written first in ST-TEN04-002-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table |
| OWASP | A01 · AC-SEC-TEN-11-01 · A Viewer cannot add: the server refuses and writes a security-log entry<br>A04 · AC-SEC-TEN-11-07 · Add sent twice (double click or retry) creates one entry |
| Done when | tests J02, P02 pass; the security test S01, S03 of AC-SEC-TEN-11-01, AC-SEC-TEN-11-07 passes, and `@owasp A01 AC-SEC-TEN-11-01` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Branch table: 403: S01; 409: J02; 400: S02; 500 and network: no internal text in the body; shared handler tests of EPIC-SEC-01 (no 500 branch is added here)<br>Not applicable: rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-002-BE-04 SiteCreateRequest: validate_name, forbid unknown fields

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/workspace/site_create_schema.py` (New) |
| Classes and methods | SiteCreateRequest: validate_name, forbid unknown fields |
| What to do | Write the request or response model: SiteCreateRequest: validate_name, forbid unknown fields. Refuse unknown fields; validate before any work; a reply never holds a photo, a template or a secret.<br>Steps, in order:<br>1. Validate the name: 3 to 60 characters, letters, digits, space and . , - _ ( ) & / only, not blank; quotes, markup and statement separators are refused naming `name` (SiteCreateRequest.validate_name; SiteNamePolicy.validate). |
| Depends on | ST-TEN04-002-BE-10 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN04-002-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-002-BE-05 SiteService: add_site

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/sites/services/site_service.py` (Extend) (the file is created first by ST-TEN04-001-BE-12) |
| Classes and methods | SiteService: add_site |
| What to do | Write the service: SiteService: add_site. Keep each method under 30 lines and the class under 250.<br>Steps, in order:<br>1. Guard: role sites.write (Tenant Admin only), tenant writable, Idempotency-Key; a repeat with the same key returns the first reply (RolePermissionPolicy.is_allowed; IdempotencyService.run_once).<br>2. Validate the name: 3 to 60 characters, letters, digits, space and . , - _ ( ) & / only, not blank; quotes, markup and statement separators are refused naming `name` (SiteCreateRequest.validate_name; SiteNamePolicy.validate).<br>3. Make the name key (lower case, spaces removed) and refuse when it exists in the tenant (SiteNamePolicy.normalise; DatabaseSiteRepository.name_key_exists).<br>4. Refuse when the tenant is at the maximum (100) (SiteLimitPolicy.check; DatabaseSiteRepository.count).<br>5. One unit of work: insert the entry as active, write the audit entry (who, what, when); commit; the unique index turns a race into DUPLICATE_NAME (UnitOfWork.begin; DatabaseSiteRepository.insert; AuditService.record).<br>6. Reply 201 with the entry (employee_count 0) (SitePresenter.present_item).<br>7. On a refusal write an audit entry (refused) in its own transaction (AuditService.record (SiteAuditAction.refused)).<br>Call the platform class; do not rebuild it: Reuse AuditService (EPIC-SEC-01). |
| Depends on | ST-TEN04-002-BE-10 (tests first); ST-TEN04-002-BE-06; ST-TEN04-002-BE-07; ST-TEN04-002-BE-08; ST-TEN04-002-BE-02; ST-TEN04-001-BE-12 (same file, built first); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse IdempotencyService (EPIC-SEC-01); Reuse UnitOfWork (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01) |
| Test first | TC-TEN04-002-J01, TC-TEN04-002-P01, TC-TEN04-002-J02, TC-TEN04-002-P02, TC-TEN04-002-S04. Written first in ST-TEN04-002-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table |
| OWASP | A09 · AC-SEC-TEN-11-08 · Add writes who, what and when to the audit log (also when refused) |
| Done when | tests J01, P01, J02, P02 pass; the security test S04 of AC-SEC-TEN-11-08 passes, and `@owasp A09 AC-SEC-TEN-11-08` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: force the second write to fail and show the first is undone (tests J01, J02)<br>Not applicable: branch table, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-002-BE-06 SiteNamePolicy: normalise (name_key: lower case, spaces removed), validate (3 to

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/sites/policies/site_name_policy.py` (New) |
| Classes and methods | SiteNamePolicy: normalise (name_key: lower case, spaces removed), validate (3 to 60, allowed characters, not blank) |
| What to do | Write the policy class: SiteNamePolicy: normalise (name_key: lower case, spaces removed), validate (3 to 60, allowed characters, not blank). Pure rules, no database call.<br>Steps, in order:<br>1. Validate the name: 3 to 60 characters, letters, digits, space and . , - _ ( ) & / only, not blank; quotes, markup and statement separators are refused naming `name` (SiteCreateRequest.validate_name; SiteNamePolicy.validate).<br>2. Make the name key (lower case, spaces removed) and refuse when it exists in the tenant (SiteNamePolicy.normalise; DatabaseSiteRepository.name_key_exists).<br>Call the platform class; do not rebuild it: Reuse Request schema rules (EPIC-SEC-01). |
| Depends on | ST-TEN04-002-BE-10 (tests first); Reuse Request schema rules (EPIC-SEC-01) |
| Test first | TC-TEN04-002-S02. Written first in ST-TEN04-002-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table |
| OWASP | A03 · AC-SEC-TEN-11-05 · A name that is too long, too short, blank, with markup, quotes or statement separators is refused naming the field; the rest is plain text |
| Done when | the unit tests that touch this file pass; the security test S02 of AC-SEC-TEN-11-05 passes, and `@owasp A03 AC-SEC-TEN-11-05` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-002-BE-07 SiteLimitPolicy: check (at most WorkspaceLimits.max_sites)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/sites/policies/site_limit_policy.py` (New) |
| Classes and methods | SiteLimitPolicy: check (at most WorkspaceLimits.max_sites) |
| What to do | Write the policy class: SiteLimitPolicy: check (at most WorkspaceLimits.max_sites). Pure rules, no database call.<br>Steps, in order:<br>1. Refuse when the tenant is at the maximum (100) (SiteLimitPolicy.check; DatabaseSiteRepository.count). |
| Depends on | ST-TEN04-002-BE-10 (tests first) |
| Test first | TC-TEN04-002-S05. Written first in ST-TEN04-002-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table |
| OWASP | A04 · AC-SEC-TEN-11-11 · A tenant at the maximum number of entries cannot add another |
| Done when | the unit tests that touch this file pass; the security test S05 of AC-SEC-TEN-11-11 passes, and `@owasp A04 AC-SEC-TEN-11-11` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-002-BE-08 DuplicateSiteNameException: DUPLICATE_NAME 409; SiteLimitReachedException: LIMIT

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/sites/errors/duplicate_site_name_exception.py` (New)<br>`backend/libs/sites/errors/site_limit_reached_exception.py` (New) |
| Classes and methods | DuplicateSiteNameException: DUPLICATE_NAME 409; SiteLimitReachedException: LIMIT_REACHED |
| What to do | Write the exception class(es): DuplicateSiteNameException: DUPLICATE_NAME 409; SiteLimitReachedException: LIMIT_REACHED. The body carries a code and a hint only, never user data.<br>Behaviour: as the LLD 6.2 class row says. |
| Depends on | ST-TEN04-002-BE-10 (tests first) |
| Test first | No test id of its own. Written first in ST-TEN04-002-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 |
| Done when | the unit tests that touch this file pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-002-BE-09 DatabaseSiteRepository: insert, count, name_key_exists

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/sites/repositories/site/database.py` (Extend) (the file is created first by ST-TEN04-001-BE-14) |
| Classes and methods | DatabaseSiteRepository: insert, count, name_key_exists |
| What to do | Write the database repository: DatabaseSiteRepository: insert, count, name_key_exists. Bound parameters only, and the tenant filter on every method.<br>Steps, in order:<br>1. Make the name key (lower case, spaces removed) and refuse when it exists in the tenant (SiteNamePolicy.normalise; DatabaseSiteRepository.name_key_exists).<br>2. Refuse when the tenant is at the maximum (100) (SiteLimitPolicy.check; DatabaseSiteRepository.count).<br>3. One unit of work: insert the entry as active, write the audit entry (who, what, when); commit; the unique index turns a race into DUPLICATE_NAME (UnitOfWork.begin; DatabaseSiteRepository.insert; AuditService.record). |
| Depends on | ST-TEN04-002-BE-10 (tests first); ST-TEN04-001-BE-14 (same file, built first); Reuse UnitOfWork (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01) |
| Test first | TC-TEN04-002-J01, TC-TEN04-002-P01. Written first in ST-TEN04-002-BE-10. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table |
| Done when | tests J01, P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

### ST-TEN04-002-BE-10 SiteAddTests: duplicate, limit, rollback with forced audit failure (J)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/sites/services/test_site_add.py` (New) |
| Classes and methods | SiteAddTests: duplicate, limit, rollback with forced audit failure (J) |
| What to do | Write the tests of the story from the criteria in section 2: SiteAddTests: duplicate, limit, rollback with forced audit failure (J). Each test starts as a failing placeholder and becomes real as the cards are built.<br>Also create the P file `backend/tests/api/test_us_ten04_002.py` and the S file `backend/tests/security/test_us_ten04_002.py` (suggested names) for the P and S cases of section 2. |
| Depends on | Nothing in this story |
| Test first | This card is the test pack. Tests: J01, P01, J02, P02, S01, S02, S03, S04, S05. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 |
| Done when | every test of the story exists, failed for the right reason before the code, and passes at the end; S tests are saved under `.../test-results/security/`; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: branch table, rollback test, date rule, identifiers in the path, credential question, late call. |

## 6. Trace of the sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-TEN04-002-BE-01 | - | - | backend/config/workspace_limits.py | 6.0 |
| ST-TEN04-002-BE-02 | - | - | backend/libs/sites/enums/site_audit_action_enum.py | 6.0 |
| ST-TEN04-002-BE-03 | TEN04-002-A2, TEN04-002-A3, TEN04-002-A5 | J02, P02, S01, S03 | backend/apps/admin_api/routers/workspace/sites_router.py | 6.2 |
| ST-TEN04-002-BE-04 | - | - | backend/apps/admin_api/schemas/workspace/site_create_schema.py | 6.2 |
| ST-TEN04-002-BE-05 | TEN04-002-A1, TEN04-002-A2, TEN04-002-A6 | J01, P01, J02, P02, S04 | backend/libs/sites/services/site_service.py | 6.2 |
| ST-TEN04-002-BE-06 | TEN04-002-A4 | S02 | backend/libs/sites/policies/site_name_policy.py | 6.2 |
| ST-TEN04-002-BE-07 | TEN04-002-A7 | S05 | backend/libs/sites/policies/site_limit_policy.py | 6.2 |
| ST-TEN04-002-BE-08 | - | - | backend/libs/sites/errors/duplicate_site_name_exception.py and site_limit_reached_exception.py | 6.2 |
| ST-TEN04-002-BE-09 | TEN04-002-A1 | J01, P01 | backend/libs/sites/repositories/site/database.py | 6.2 |
| ST-TEN04-002-BE-10 | - | - | backend/libs/sites/services/test_site_add.py | 6.2 |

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
