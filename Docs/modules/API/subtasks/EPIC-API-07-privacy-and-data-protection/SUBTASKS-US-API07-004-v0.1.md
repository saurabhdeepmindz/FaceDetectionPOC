# Sub-tasks US-API07-004: Record every deletion in the audit and security logs

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API07-004. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API07-004 Record every deletion in the audit and security logs (BE) |
| Epic | EPIC-API-07 |
| Built from | `LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md` (slice 6.4), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 5 |
| Criteria | 2 (1 functional, 1 security) |
| Register decisions applied | DR-01, DR-18 |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API07-004-<letter><nn>`. Letters: J = unit test (pytest), P = API test (pytest and httpx), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API07-004-01 | AC-API-07-05 | {blue}Audit entry | Given a deletion has completed, when the audit log is read, then it holds an entry with who, what (employee id), when and from where; the entry holds no template and no photo. | TC-API07-004-J01 and TC-API07-004-P01 | `test_deletion_audit_service.py` `TestDeletionAuditService` (004-BE-04) and `test_deletion_audit_log.py` `TestDeletionAuditLog` (004-BE-05) | ST-API07-004-BE-01, ST-API07-004-BE-02, ST-API07-004-BE-03 |
| AC-API07-004-02 | AC-SEC-API-07-09 | Deletion and refusal are logged | Given a deletion, a refused deletion or a failed one, when the audit and security logs are read, then each has an entry (who, what, when, result); the log is append-only and a changed entry is detected. | TC-API07-004-S01 | `test_deletion_audit_log.py` `TestDeletionAuditLog` (004-BE-05) | ST-API07-004-BE-05, ST-API07-004-BE-01 |

The test-pack card of the story is **ST-API07-004-BE-05** (`backend/tests/security/test_deletion_audit_log.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| `AuditService` | EPIC-SEC-01 | 004-BE-01 | Fakes in `*_fakes.py` (LLD 8.1) |
| `AuditWriterPort` | EPIC-SEC-01 | 004-BE-01 | Fakes in `*_fakes.py` (LLD 8.1) |
| `UnitOfWorkService` | EPIC-SEC-01 | 004-BE-01 | Fakes in `*_fakes.py` (LLD 8.1) |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API07-004-BE-05 | J01, P01, S01 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API07-004-BE-04 | J01 | The test file itself (see Test first). |
| 3 | ST-API07-004-BE-02 | J01, P01 | `audit_writer_port.py` (AuditWriterPort) |
| 4 | ST-API07-004-BE-03 | J01, P01 | `audit_fakes.py` (InMemoryAuditWriter) |
| 5 | ST-API07-004-BE-01 | J01, P01, S01 | `deletion_audit_service.py` (DeletionAuditService) |

## 5. The sub-tasks

### ST-API07-004-BE-01 DeletionAuditService (deletion_audit_service.py)

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/privacy/services/deletion_audit_service.py` - New |
| Classes and methods | `DeletionAuditService`: `record_done`, `record_failed`, `_build_entry`. Action `face_data.delete`; target is the employee id by value; no name, no template; result done, refused or failed |
| What to do | 1. Create `backend/libs/privacy/services/deletion_audit_service.py`.<br>2. Write: `DeletionAuditService`: `record_done`, `record_failed`, `_build_entry`.<br>3. Rule from the LLD: Action `face_data.delete`; target is the employee id by value; no name, no template; result done, refused or failed.<br>4. Follow these method steps (LLD steps table of `DeletionAuditService.record_done`):<br>&nbsp;&nbsp;1. Build the entry: actor (user id or key id with type), action `face_data.delete`, target employee id, result `done`. Uses: DeletionAuditService._build_entry.<br>&nbsp;&nbsp;2. Hand it to the audit writer; the entry is appended with its row MAC (sealed daily) (control A09, A08). Uses: AuditWriterPort.write_entry, AuditService (EPIC-SEC-01).<br>&nbsp;&nbsp;3. Return the entry id, or raise so that the unit of work is undone. Uses: UnitOfWorkService.<br>5. Per DR-18: The audit tamper rule is a row MAC plus a daily sealed digest, written by `AuditService` of EPIC-SEC-01; this card builds only the entry shape.<br>6. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-004-BE-05 (the story's tests are written first); ST-API07-004-BE-02; Reuse UnitOfWorkService (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01); Reuse AuditWriterPort (EPIC-SEC-01) |
| Test first | Write first, from ST-API07-004-BE-05 (`backend/tests/security/test_deletion_audit_log.py`): TC-API07-004-J01, TC-API07-004-P01, TC-API07-004-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 / steps table of `DeletionAuditService.record_done` |
| OWASP | A09 · AC-SEC-API-07-09 · Deletion, refused deletion and failed deletion each write an entry (who, what, when, result) |
| Done when | the code does what the steps above say and the cases named in Test first pass; the security test `S01` (TC-API07-004-S01) of `AC-SEC-API-07-09` passes, and `@owasp A09 AC-SEC-API-07-09` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: make the second write fail and show the first is undone (`test_rollback_on_each_failing_step` or the case of the LLD for this card). Other prevention rows (credential form, late call at sign-out, front-end date rule): not applicable, no screen and no sign-out in this card. |
| Register | DR-18: LLD says hash chain; DR-18 gives a row MAC plus a daily sealed digest (no hash chain); The audit tamper rule is a row MAC plus a daily sealed digest, written by `AuditService` of EPIC-SEC-01; this card builds only the entry shape. |

### ST-API07-004-BE-02 AuditWriterPort (audit_writer_port.py)

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/audit/ports/audit_writer_port.py` - Reuse (owned by EPIC-SEC-01; no new file here) |
| Classes and methods | `AuditWriterPort`: `record` (EPIC-SEC-01 name; the LLD wrote `write_entry`). Owned by EPIC-SEC-01. This card only checks the `libs.audit` door exports it and that the entry can carry `actor_type` (key or user, TBD-API07-B06); no copy is built here |
| What to do | 1. Use `backend/libs/audit/ports/audit_writer_port.py` (owned by EPIC-SEC-01; no new file here).<br>2. Write: `AuditWriterPort`: `record` (EPIC-SEC-01 name; the LLD wrote `write_entry`).<br>3. Rule from the LLD: Owned by EPIC-SEC-01. This card only checks the `libs.audit` door exports it and that the entry can carry `actor_type` (key or user, TBD-API07-B06); no copy is built here.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-004-BE-05 (the story's tests are written first) |
| Test first | Write first, from ST-API07-004-BE-05 (`backend/tests/security/test_deletion_audit_log.py`): TC-API07-004-J01, TC-API07-004-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |
| Register | DR-01: LLD says new `backend/libs/privacy/ports/audit_writer_port.py`; DR-01 (one owner per class) and EPIC-SEC-01 section 9c give the port to EPIC-SEC-01 |

### ST-API07-004-BE-03 InMemoryAuditWriter (audit_fakes.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/services/audit_fakes.py` - Reuse (owned by EPIC-SEC-01; no new file here) |
| Classes and methods | `InMemoryAuditWriter`: `record`. Test stand-in owned by EPIC-SEC-01. This card uses it in this story's tests and, if EPIC-SEC-01 has not published it yet, adds it in that file under the SEC-01 name; no second copy in `libs/privacy` |
| What to do | 1. Use `backend/libs/audit/services/audit_fakes.py` (owned by EPIC-SEC-01; no new file here).<br>2. Write: `InMemoryAuditWriter`: `record`.<br>3. Rule from the LLD: Test stand-in owned by EPIC-SEC-01. This card uses it in this story's tests and, if EPIC-SEC-01 has not published it yet, adds it in that file under the SEC-01 name; no second copy in `libs/privacy`.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API07-004-BE-05 (the story's tests are written first) |
| Test first | Write first, from ST-API07-004-BE-05 (`backend/tests/security/test_deletion_audit_log.py`): TC-API07-004-J01, TC-API07-004-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |
| Register | DR-01: LLD says new `backend/libs/privacy/ports/audit_writer_fakes.py`; DR-01 and EPIC-SEC-01 section 9c give the stand-in to EPIC-SEC-01 |

### ST-API07-004-BE-04 Tests TestDeletionAuditService

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/privacy/services/test_deletion_audit_service.py` - New |
| Classes and methods | `TestDeletionAuditService`: `test_entry_has_who_what_when_result`, `test_unwritable_log_fails_the_unit` |
| What to do | 1. Create `backend/libs/privacy/services/test_deletion_audit_service.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_entry_has_who_what_when_result`: entry has who what when result.<br>3. Write `test_unwritable_log_fails_the_unit`: unwritable log fails the unit.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API07-004-BE-05 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API07-004-J01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API07-004-BE-05 Tests TestDeletionAuditLog

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_deletion_audit_log.py` - New |
| Classes and methods | `TestDeletionAuditLog`: `test_done_refused_failed_each_logged`, `test_changed_entry_is_detected` |
| What to do | 1. Create `backend/tests/security/test_deletion_audit_log.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_done_refused_failed_each_logged`: done refused failed each logged.<br>3. Write `test_changed_entry_is_detected`: changed entry is detected.<br>4. This is the test-pack card of the story: record every test case id of section 2 here (J01, P01, S01) as a placeholder, so each other card starts from it.<br>5. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API07-004-J01, TC-API07-004-P01, TC-API07-004-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 / file table row of this card |
| OWASP | A08 · AC-SEC-API-07-09 · Audit entry is append-only and protected by a row MAC and a daily sealed digest; a changed entry is detected |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); the security test `S01` (TC-API07-004-S01) of `AC-SEC-API-07-09` passes, and `@owasp A08 AC-SEC-API-07-09` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |
| Register | DR-18: LLD says hash chain; DR-18 gives a row MAC plus a daily sealed digest (no hash chain) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API07-004-BE-01 | AC-API07-004-01, AC-API07-004-02 | J01, P01, S01 | `backend/libs/privacy/services/deletion_audit_service.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.4 |
| ST-API07-004-BE-02 | AC-API07-004-01 | J01, P01 | `backend/libs/audit/ports/audit_writer_port.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.4 |
| ST-API07-004-BE-03 | AC-API07-004-01 | J01, P01 | `backend/libs/audit/services/audit_fakes.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.4 |
| ST-API07-004-BE-04 | AC-API07-004-01 | J01 | `backend/libs/privacy/services/test_deletion_audit_service.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.4 |
| ST-API07-004-BE-05 | AC-API07-004-02 | J01, P01, S01 | `backend/tests/security/test_deletion_audit_log.py` | LLD-EPIC-API-07-privacy-and-data-protection section 6.4 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API07-004-BE-05, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-004-01 | TBD-API07-B06: audit actor for a key-based deletion (Appendix B B-06) | Stand-in: Actor is the key id with `actor_type = key`. Resolved when: Annex C `admin_audit_log` column decided. | Open |
| OP-004-02 | ST-API07-004-BE-01: LLD says hash chain; DR-18 gives a row MAC plus a daily sealed digest (no hash chain). | {blue}Write the register value (DR-18); LLD v0.2 folds it in.{/blue} | Open |
| OP-004-03 | ST-API07-004-BE-01: DR-18 adds a duty to this card: The audit tamper rule is a row MAC plus a daily sealed digest, written by `AuditService` of EPIC-SEC-01; this card builds only the entry shape. | {blue}Built as written in the card; LLD v0.2 folds it in.{/blue} | Open |
| OP-004-04 | ST-API07-004-BE-02: LLD says new `backend/libs/privacy/ports/audit_writer_port.py`; DR-01 (one owner per class) and EPIC-SEC-01 section 9c give the port to EPIC-SEC-01. | {blue}Write the register value (DR-01); LLD v0.2 folds it in.{/blue} | Open |
| OP-004-05 | ST-API07-004-BE-03: LLD says new `backend/libs/privacy/ports/audit_writer_fakes.py`; DR-01 and EPIC-SEC-01 section 9c give the stand-in to EPIC-SEC-01. | {blue}Write the register value (DR-01); LLD v0.2 folds it in.{/blue} | Open |
| OP-004-06 | ST-API07-004-BE-05: LLD says hash chain; DR-18 gives a row MAC plus a daily sealed digest (no hash chain). | {blue}Write the register value (DR-18); LLD v0.2 folds it in.{/blue} | Open |
| OP-004-07 | ST-API07-004-BE-01: the reply of the audit writer for a key actor (TBD-API07-B06) needs an `actor_type` argument. | {blue}Actor is the key id with `actor_type = key`; ask EPIC-SEC-01 to add the argument to `AuditWriterPort.record`.{/blue} | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
