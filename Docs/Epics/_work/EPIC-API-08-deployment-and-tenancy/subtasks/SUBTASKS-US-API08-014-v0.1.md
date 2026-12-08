# Sub-tasks US-API08-014: Record a change of a threshold or limit

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API08-014. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API08-014 Record a change of a threshold or limit (BE) |
| Epic | EPIC-API-08 |
| Built from | `LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md` (slice 6.14), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 4 |
| Criteria | 1 (0 functional, 1 security) |
| Register decisions applied | none changed a card in this story |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API08-014-<letter><nn>`. Letters: J = unit test (pytest), P = API test (pytest and httpx), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API08-014-01 | AC-SEC-API-08-16 | {blue}A configuration change is recorded | Given a change of a threshold or limit in production, when it is made, then the change is recorded (who, what, when) in the release or change record. | TC-API08-014-S01 | `test_config_change_record.py` `TestConfigChangeRecord` (014-BE-04) | ST-API08-014-BE-01 |

The test-pack card of the story is **ST-API08-014-BE-04** (`backend/tests/security/test_config_change_record.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

All criteria of this story are security criteria, so there are no J or P cases; each has one S case.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| None beyond the other cards of this story | - | - | - |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API08-014-BE-04 | S01 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API08-014-BE-01 | S01 | `config_change_service.py` (ConfigChangeService) |
| 3 | ST-API08-014-BE-02 | - | `record_config_change_command.py` (RecordConfigChangeCommand) |
| 4 | ST-API08-014-BE-03 | - | `Jenkinsfile` |

## 5. The sub-tasks

### ST-API08-014-BE-01 ConfigChangeService (config_change_service.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/deployment/services/config_change_service.py` - New |
| Classes and methods | `ConfigChangeService`: `record`. Appends one JSON line; no secret value is written (only the setting name and, for limits, the numbers) |
| What to do | 1. Create `backend/libs/deployment/services/config_change_service.py`.<br>2. Write: `ConfigChangeService`: `record`.<br>3. Rule from the LLD: Appends one JSON line; no secret value is written (only the setting name and, for limits, the numbers).<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-014-BE-04 (the story's tests are written first); ST-API08-008-BE-05 |
| Test first | Write first, from ST-API08-014-BE-04 (`backend/tests/security/test_config_change_record.py`): TC-API08-014-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.14 / file table row of this card |
| OWASP | A09 · AC-SEC-API-08-16 · {blue}A change of a threshold or limit is recorded (who, what, when)  in the change record{/blue} |
| Done when | the code does what the steps above say and the cases named in Test first pass; the security test `S01` (TC-API08-014-S01) of `AC-SEC-API-08-16` passes, and `@owasp A09 AC-SEC-API-08-16` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-014-BE-02 RecordConfigChangeCommand (record_config_change_command.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/apps/control_panel/commands/record_config_change_command.py` - New |
| Classes and methods | `RecordConfigChangeCommand`: `run`. Called by the pipeline stage |
| What to do | 1. Create `backend/apps/control_panel/commands/record_config_change_command.py`.<br>2. Write: `RecordConfigChangeCommand`: `run`.<br>3. Rule from the LLD: Called by the pipeline stage.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-014-BE-04 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-014-BE-04 (`backend/tests/security/test_config_change_record.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.14 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-014-BE-03 Jenkinsfile

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `Jenkinsfile` - Extend (file is created by EPIC-SEC-01 'Pipeline gates'; this epic adds the stage `record-config-change`) |
| Classes and methods | Stand-in until the file exists: the stage is written as a script step in this epic's own `deploy/pipeline/record_config_change.groovy` |
| What to do | 1. Open `Jenkinsfile` (file is created by EPIC-SEC-01 'Pipeline gates'; this epic adds the stage `record-config-change`).<br>2. Write: Stand-in until the file exists: the stage is written as a script step in this epic's own `deploy/pipeline/record_config_change.groovy`. |
| Depends on | ST-API08-014-BE-04 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-014-BE-04 (`backend/tests/security/test_config_change_record.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.14 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-014-BE-04 Tests TestConfigChangeRecord

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_config_change_record.py` - New |
| Classes and methods | `TestConfigChangeRecord`: `test_change_leaves_who_what_when_old_new`, `test_no_secret_value_in_record` |
| What to do | 1. Create `backend/tests/security/test_config_change_record.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_change_leaves_who_what_when_old_new`: change leaves who what when old new.<br>3. Write `test_no_secret_value_in_record`: no secret value in record.<br>4. This is the test-pack card of the story: record every test case id of section 2 here (S01) as a placeholder, so each other card starts from it.<br>5. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API08-014-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.14 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API08-014-BE-01 | AC-API08-014-01 | S01 | `backend/libs/deployment/services/config_change_service.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.14 |
| ST-API08-014-BE-02 | supports the story | - | `backend/apps/control_panel/commands/record_config_change_command.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.14 |
| ST-API08-014-BE-03 | supports the story | - | `Jenkinsfile` | LLD-EPIC-API-08-deployment-and-tenancy section 6.14 |
| ST-API08-014-BE-04 | AC-API08-014-01 | S01 | `backend/tests/security/test_config_change_record.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.14 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API08-014-BE-04, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-014-01 | None raised for this story. | - | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
