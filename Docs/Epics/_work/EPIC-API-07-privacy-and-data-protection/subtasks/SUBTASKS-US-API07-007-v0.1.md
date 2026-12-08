# Sub-tasks US-API07-007: Store only versioned templates, protected row by row

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API07-007. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API07-007 Store only versioned templates, protected row by row (BE) |
| Epic | EPIC-API-07 |
| Built from | `LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md` (slice 6.7), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 5 |
| Criteria | 3 (1 functional, 2 security) |
| Register decisions applied | none changed a card in this story |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API07-007-<letter><nn>`. Letters: J = unit test (pytest), P = API test (pytest and httpx), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API07-007-01 | AC-API-07-10 | Template stored with its model version | Given a new enrolment, when the record is read from the database, then it holds a template marked with the model version (for example `auraface-v1-r100-512d`) and no image. | TC-API07-007-J01 and TC-API07-007-P01 | `test_template_version_policy.py` `TestTemplateVersionPolicy` (007-BE-03) and `test_template_stored_with_version.py` `TestTemplateStoredWithVersion` (007-BE-04) | ST-API07-007-BE-01, ST-API07-007-BE-02 |
| AC-API07-007-02 | AC-SEC-API-07-20 | Row-level protection of templates | Given a database user other than the service role, when it asks for template rows, then it is refused; row-level security restricts rows to the tenant of the transaction. | TC-API07-007-S01 | `test_template_row_security.py` `TestTemplateRowSecurity` (007-BE-05) | ST-API07-007-BE-01, ST-API07-007-BE-05 |
| AC-API07-007-03 | AC-SEC-API-07-21 | {blue}Model-version control | Given a template with an older model version, when a check runs with a newer model, then the older template is not compared as if it were current; it stays marked with its version. | TC-API07-007-S02 | `test_template_row_security.py` `TestTemplateRowSecurity` (007-BE-05) | ST-API07-007-BE-02 |

The test-pack card of the story is **ST-API07-007-BE-04** (`backend/tests/api/test_template_stored_with_version.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| `TenantScopeService` | EPIC-SEC-01 | 007-BE-01 | Fakes in `*_fakes.py` (LLD 8.1) |

- Migration 0004 `row_level_security` (EPIC-SEC-01, DR-11) must be applied before any test that reads tenant rows.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API07-007-BE-04 | J01, P01, S01, S02 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API07-007-BE-03 | J01 | The test file itself (see Test first). |
| 3 | ST-API07-007-BE-05 | S01, S02 | The test file itself (see Test first). |
| 4 | ST-API07-007-BE-02 | J01, P01, S02 | `template_version_policy.py` (TemplateVersionPolicy) |
| 5 | ST-API07-007-BE-01 | J01, P01, S01 | `database.py` (DatabaseFaceTemplateRepository) |

## 5. The sub-tasks

### ST-API07-007-BE-01 DatabaseFaceTemplateRepository (database.py)

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/employees/repositories/face_template/database.py` - Extend (folder is created by EPIC-API-01 US-API01-004; this epic adds two methods) |
| Classes and methods | `DatabaseFaceTemplateRepository`: `add_versioned`, `select_current`. `add_versioned` refuses a row with no model version; `select_current` takes templates of the active model version only, always with the tenant filter |
| What to do | 1. Open `backend/libs/employees/repositories/face_template/database.py` (folder is created by EPIC-API-01 US-API01-004; this epic adds two methods).<br>2. Write: `DatabaseFaceTemplateRepository`: `add_versioned`, `select_current`.<br>3. Rule from the LLD: `add_versioned` refuses a row with no model version; `select_current` takes templates of the active model version only, always with the tenant filter.<br>4. Follow these method steps (LLD steps table of `DatabaseFaceTemplateRepository.select_current`):<br>&nbsp;&nbsp;1. Take the tenant from `TenantScopeService`; set it for the transaction so row-level security applies (control A01). Uses: TenantScopeService.apply_tenant.<br>&nbsp;&nbsp;2. Filter `is_current` and the active `embed_model_version` (control A04). Uses: TemplateVersionPolicy.is_current.<br>&nbsp;&nbsp;3. Return rows to the recognition port only; no presenter ever receives the vector (slice 6.8). Uses: EPIC-API-02 vector_search port.<br>5. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-007-BE-04 (the story's tests are written first); ST-API07-007-BE-02; Reuse TenantScopeService (EPIC-SEC-01) |
| Test first | Write first, from ST-API07-007-BE-04 (`backend/tests/api/test_template_stored_with_version.py`): TC-API07-007-J01, TC-API07-007-P01, TC-API07-007-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 / steps table of `DatabaseFaceTemplateRepository.select_current` |
| OWASP | A01 · AC-SEC-API-07-20 · Row-level security limits template rows to the tenant of the transaction |
| Done when | the code does what the steps above say and the cases named in Test first pass; the security test `S01` (TC-API07-007-S01) of `AC-SEC-API-07-20` passes, and `@owasp A01 AC-SEC-API-07-20` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-007-BE-02 TemplateVersionPolicy (template_version_policy.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/policies/template_version_policy.py` - New |
| Classes and methods | `TemplateVersionPolicy`: `is_current`. {blue}Suggested{/blue}: an older version is never compared as if current; it stays marked |
| What to do | 1. Create `backend/libs/employees/policies/template_version_policy.py`.<br>2. Write: `TemplateVersionPolicy`: `is_current`.<br>3. Rule from the LLD: {blue}Suggested{/blue}: an older version is never compared as if current; it stays marked.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-007-BE-04 (the story's tests are written first) |
| Test first | Write first, from ST-API07-007-BE-04 (`backend/tests/api/test_template_stored_with_version.py`): TC-API07-007-J01, TC-API07-007-P01, TC-API07-007-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 / file table row of this card |
| OWASP | A04 · AC-SEC-API-07-21 · {blue}An older model version is never compared as if current{/blue} |
| Done when | the code does what the steps above say and the cases named in Test first pass; the security test `S02` (TC-API07-007-S02) of `AC-SEC-API-07-21` passes, and `@owasp A04 AC-SEC-API-07-21` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-007-BE-03 Tests TestTemplateVersionPolicy

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/policies/test_template_version_policy.py` - New |
| Classes and methods | `TestTemplateVersionPolicy`: `test_older_version_not_compared` |
| What to do | 1. Create `backend/libs/employees/policies/test_template_version_policy.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_older_version_not_compared`: older version not compared.<br>3. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API07-007-BE-04 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API07-007-J01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-007-BE-04 Tests TestTemplateStoredWithVersion

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_template_stored_with_version.py` - New |
| Classes and methods | `TestTemplateStoredWithVersion`: `test_row_has_model_version_and_no_image` |
| What to do | 1. Create `backend/tests/api/test_template_stored_with_version.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_row_has_model_version_and_no_image`: row has model version and no image.<br>3. This is the test-pack card of the story: record every test case id of section 2 here (J01, P01, S01, S02) as a placeholder, so each other card starts from it.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API07-007-J01, TC-API07-007-P01, TC-API07-007-S01, TC-API07-007-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-007-BE-05 Tests TestTemplateRowSecurity

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_template_row_security.py` - New |
| Classes and methods | `TestTemplateRowSecurity`: `test_other_database_role_refused`, `test_rls_limits_rows_to_transaction_tenant` |
| What to do | 1. Create `backend/tests/security/test_template_row_security.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_other_database_role_refused`: other database role refused.<br>3. Write `test_rls_limits_rows_to_transaction_tenant`: rls limits rows to transaction tenant.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API07-007-BE-04 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API07-007-S01, TC-API07-007-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 / file table row of this card |
| OWASP | A02 · AC-SEC-API-07-20 · Only the template is stored; a database role other than the service role is refused |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); the security test `S01` (TC-API07-007-S01) of `AC-SEC-API-07-20` passes, and `@owasp A02 AC-SEC-API-07-20` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API07-007-BE-01 | AC-API07-007-01, AC-API07-007-02 | J01, P01, S01 | `backend/libs/employees/repositories/face_template/database.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.7 |
| ST-API07-007-BE-02 | AC-API07-007-01, AC-API07-007-03 | J01, P01, S02 | `backend/libs/employees/policies/template_version_policy.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.7 |
| ST-API07-007-BE-03 | AC-API07-007-01 | J01 | `backend/libs/employees/policies/test_template_version_policy.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.7 |
| ST-API07-007-BE-04 | AC-API07-007-01, AC-API07-007-02, AC-API07-007-03 | J01, P01, S01, S02 | `backend/tests/api/test_template_stored_with_version.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.7 |
| ST-API07-007-BE-05 | AC-API07-007-02 | S01, S02 | `backend/tests/security/test_template_row_security.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.7 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API07-007-BE-04, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-007-01 | TBD-API07-B01: 128 or 512 numbers (Appendix B B-01) | Stand-in: 512 (HLD 12.3, Annex C); the FRD wording is corrected. Resolved when: FRD corrected. | Open |
| OP-007-02 | ST-API07-007-BE-01: the LLD uses `TenantScopeService.apply_tenant`. | EPIC-SEC-01 LLD names `TenantContextService.bind`. {blue}Use the platform name once the EPIC-SEC-01 LLD is final; the behaviour is the same.{/blue} | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
