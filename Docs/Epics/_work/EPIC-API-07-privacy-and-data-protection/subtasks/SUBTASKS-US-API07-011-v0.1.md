# Sub-tasks US-API07-011: Check the deletion end to end with the Employee List and the audit log

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API07-011. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API07-011 Check the deletion end to end with the Employee List and the audit log (INT) |
| Epic | EPIC-API-07 |
| Built from | `LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md` (slice 6.11), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 2 |
| Criteria | 1 (1 functional, 0 security) |
| Register decisions applied | DR-19 |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API07-011-<letter><nn>`. Letters: P = API test (pytest and httpx), E = end-to-end journey (pytest, DR-19), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API07-011-01 | AC-API-07-03 | No recognition afterwards | Given an employee was deleted, when a verify (1:1) or identify (1:N) is made for or with that face, then verify returns `USER_NOT_ENROLLED` and identify does not return the employee. | TC-API07-011-P01 and TC-API07-011-E01 | `test_delete_end_to_end.py` `TestDeleteEndToEnd` (011-IN-01) and `test_delete_end_to_end.py` `TestDeleteEndToEnd` (011-IN-01) | ST-API07-011-IN-01, ST-API07-011-IN-02 |

The test-pack card of the story is **ST-API07-011-IN-01** (`backend/tests/e2e/test_delete_end_to_end.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| None beyond the other cards of this story | - | - | - |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API07-011-IN-01 | P01, E01 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API07-011-IN-02 | E01 | The test file itself (see Test first). |

## 5. The sub-tasks

### ST-API07-011-IN-01 Tests TestDeleteEndToEnd

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/e2e/test_delete_end_to_end.py` - New |
| Classes and methods | `TestDeleteEndToEnd`: `test_delete_both_ways_then_verify_and_identify`, `test_audit_entry_has_no_template_or_photo`, `test_deactivated_employee_is_not_a_deletion` |
| What to do | 1. Create `backend/tests/e2e/test_delete_end_to_end.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_delete_both_ways_then_verify_and_identify`: delete both ways then verify and identify.<br>3. Write `test_audit_entry_has_no_template_or_photo`: audit entry has no template or photo.<br>4. Write `test_deactivated_employee_is_not_a_deletion`: deactivated employee is not a deletion.<br>5. This is the test-pack card of the story: record every test case id of section 2 here (P01, E01) as a placeholder, so each other card starts from it.<br>6. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API07-011-P01, TC-API07-011-E01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.11 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-011-IN-02 Tests TestWf09DeleteJourney

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/e2e/test_wf09_delete_employee_journey.py` - New (folder exists) |
| Classes and methods | `TestWf09DeleteJourney`: `test_console_delete_then_data_gone_and_audit_entry_written`. {blue}Suggested{/blue} name. A pytest journey with httpx of WF-09 over the console route (Tenant Admin session, delete, record id, audit entry); skipped with a clear message until EPIC-TEN-02 builds C-TEN02-04 |
| What to do | 1. Create `backend/tests/e2e/test_wf09_delete_employee_journey.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_console_delete_then_data_gone_and_audit_entry_written`: console delete then data gone and audit entry written.<br>3. LLD note: {blue}Suggested{/blue} name. A pytest journey with httpx of WF-09 over the console route (Tenant Admin session, delete, record id, audit entry); skipped with a clear message until EPIC-TEN-02 builds C-TEN02-04.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API07-011-IN-01 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API07-011-E01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.11 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |
| Register | DR-19: LLD says Playwright spec `frontend/tests/e2e/wf-09-delete-employee.spec.ts`; DR-19 uses pytest journeys with httpx for API-only epics (test letter E kept) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API07-011-IN-01 | AC-API07-011-01 | P01, E01 | `backend/tests/e2e/test_delete_end_to_end.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.11 |
| ST-API07-011-IN-02 | AC-API07-011-01 | E01 | `backend/tests/e2e/test_wf09_delete_employee_journey.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.11 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API07-011-IN-01, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-011-01 | ST-API07-011-IN-02: LLD says Playwright spec `frontend/tests/e2e/wf-09-delete-employee.spec.ts`; DR-19 uses pytest journeys with httpx for API-only epics (test letter E kept). | {blue}Write the register value (DR-19); LLD v0.2 folds it in.{/blue} | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
