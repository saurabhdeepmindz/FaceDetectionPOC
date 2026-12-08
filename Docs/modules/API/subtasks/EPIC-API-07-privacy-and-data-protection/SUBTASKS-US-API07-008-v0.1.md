# Sub-tasks US-API07-008: No call returns a template or a secret

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API07-008. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API07-008 No call returns a template or a secret (BE) |
| Epic | EPIC-API-07 |
| Built from | `LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md` (slice 6.8), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 4 |
| Criteria | 3 (1 functional, 2 security) |
| Register decisions applied | none changed a card in this story |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API07-008-<letter><nn>`. Letters: J = unit test (pytest), P = API test (pytest and httpx), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API07-008-01 | AC-API-07-11 | A template is never returned | Given any call (enrol, verify, identify, liveness, list, logs, telemetry, reports and every console call), when the reply is read, then it contains no template. | TC-API07-008-J01 and TC-API07-008-P01 | `test_forbidden_field_policy.py` `TestForbiddenFieldPolicy` (008-BE-02) and `test_no_template_in_replies.py` `TestNoTemplateInReplies` (008-BE-04) | ST-API07-008-BE-01, ST-API07-008-BE-02 |
| AC-API07-008-02 | AC-SEC-API-07-15 | Templates are not readable through the platform role | Given a Platform Super Admin or Platform Support user, when they use any platform call or screen, then no template is available to them (a platform role cannot read templates). | TC-API07-008-S01 | `test_reply_has_no_template.py` `TestReplyFieldList` (008-BE-03) | ST-API07-008-BE-03 |
| AC-API07-008-03 | AC-SEC-API-07-16 | Presenters leave templates and secrets out | Given every reply shape, when its fields are listed, then no template, key hash, password hash or second-factor secret is among them. | TC-API07-008-S02 | `test_reply_has_no_template.py` `TestReplyFieldList` (008-BE-03) | ST-API07-008-BE-01 |

The test-pack card of the story is **ST-API07-008-BE-04** (`backend/tests/api/test_no_template_in_replies.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| None beyond the other cards of this story | - | - | - |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API07-008-BE-04 | J01, P01, S01, S02 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API07-008-BE-02 | J01 | The test file itself (see Test first). |
| 3 | ST-API07-008-BE-03 | S01, S02 | The test file itself (see Test first). |
| 4 | ST-API07-008-BE-01 | J01, P01, S02 | `forbidden_field_policy.py` (ForbiddenFieldPolicy) |

## 5. The sub-tasks

### ST-API07-008-BE-01 ForbiddenFieldPolicy (forbidden_field_policy.py)

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/common/policies/forbidden_field_policy.py` - New (epic-specific; add to platform list of presenters rules) |
| Classes and methods | `ForbiddenFieldPolicy`: `forbidden_fields`, `assert_clean`. Template, embedding, key hash, password hash, second-factor secret, token |
| What to do | 1. Create `backend/libs/common/policies/forbidden_field_policy.py` (epic-specific; add to platform list of presenters rules).<br>2. Write: `ForbiddenFieldPolicy`: `forbidden_fields`, `assert_clean`.<br>3. Rule from the LLD: Template, embedding, key hash, password hash, second-factor secret, token.<br>4. Follow these method steps (LLD steps table of `ForbiddenFieldPolicy.assert_clean`):<br>&nbsp;&nbsp;1. Walk a response schema and its nested schemas; collect every field name (control A02). Uses: pydantic model_json_schema.<br>&nbsp;&nbsp;2. Fail when a name or alias is in the forbidden list. Uses: ForbiddenFieldPolicy.forbidden_fields.<br>&nbsp;&nbsp;3. Used by each presenter unit test and by the route walk of `TestReplyFieldList`. Uses: tests.<br>5. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-008-BE-04 (the story's tests are written first) |
| Test first | Write first, from ST-API07-008-BE-04 (`backend/tests/api/test_no_template_in_replies.py`): TC-API07-008-J01, TC-API07-008-P01, TC-API07-008-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 / steps table of `ForbiddenFieldPolicy.assert_clean` |
| OWASP | A02 · AC-SEC-API-07-16 · No reply shape holds a template, key hash, password hash or second-factor secret |
| Done when | the code does what the steps above say and the cases named in Test first pass; the security test `S02` (TC-API07-008-S02) of `AC-SEC-API-07-16` passes, and `@owasp A02 AC-SEC-API-07-16` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-008-BE-02 Tests TestForbiddenFieldPolicy

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/policies/test_forbidden_field_policy.py` - New |
| Classes and methods | `TestForbiddenFieldPolicy`: `test_dirty_schema_fails`, `test_clean_schema_passes` |
| What to do | 1. Create `backend/libs/common/policies/test_forbidden_field_policy.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_dirty_schema_fails`: dirty schema fails.<br>3. Write `test_clean_schema_passes`: clean schema passes.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API07-008-BE-04 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API07-008-J01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-008-BE-03 Tests TestReplyFieldList

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_reply_has_no_template.py` - New |
| Classes and methods | `TestReplyFieldList`: `test_no_reply_schema_holds_forbidden_field`; `TestPlatformRoleTemplates`: `test_platform_roles_cannot_read_templates`. Walks the generated OpenAPI file; calls each platform route as 10001 and 10002 |
| What to do | 1. Create `backend/tests/security/test_reply_has_no_template.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_no_reply_schema_holds_forbidden_field`: no reply schema holds forbidden field.<br>3. Write `test_platform_roles_cannot_read_templates`: platform roles cannot read templates.<br>4. LLD note: Walks the generated OpenAPI file; calls each platform route as 10001 and 10002.<br>5. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API07-008-BE-04 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API07-008-S01, TC-API07-008-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 / file table row of this card |
| OWASP | A01 · AC-SEC-API-07-15 · A platform role has no permission to read a template |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); the security test `S01` (TC-API07-008-S01) of `AC-SEC-API-07-15` passes, and `@owasp A01 AC-SEC-API-07-15` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-008-BE-04 Tests TestNoTemplateInReplies

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_no_template_in_replies.py` - New |
| Classes and methods | `TestNoTemplateInReplies`: `test_enrol_verify_identify_list_logs_reports_console` |
| What to do | 1. Create `backend/tests/api/test_no_template_in_replies.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_enrol_verify_identify_list_logs_reports_console`: enrol verify identify list logs reports console.<br>3. This is the test-pack card of the story: record every test case id of section 2 here (J01, P01, S01, S02) as a placeholder, so each other card starts from it.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API07-008-J01, TC-API07-008-P01, TC-API07-008-S01, TC-API07-008-S02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API07-008-BE-01 | AC-API07-008-01, AC-API07-008-03 | J01, P01, S02 | `backend/libs/common/policies/forbidden_field_policy.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.8 |
| ST-API07-008-BE-02 | AC-API07-008-01 | J01 | `backend/libs/common/policies/test_forbidden_field_policy.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.8 |
| ST-API07-008-BE-03 | AC-API07-008-02 | S01, S02 | `backend/tests/security/test_reply_has_no_template.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.8 |
| ST-API07-008-BE-04 | AC-API07-008-01, AC-API07-008-02, AC-API07-008-03 | J01, P01, S01, S02 | `backend/tests/api/test_no_template_in_replies.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.8 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API07-008-BE-04, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-008-01 | None raised for this story. | - | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
