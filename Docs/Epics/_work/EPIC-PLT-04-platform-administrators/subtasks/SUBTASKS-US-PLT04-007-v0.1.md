# Sub-tasks US-PLT04-007 Super Administrator: every platform administrator action is recorded and can be read

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT04-007 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT04-007 Super Administrator: every platform administrator action is recorded and can be read (BE) |
| Epic | EPIC-PLT-04 Platform administrators |
| Goal | As a Platform Super Administrator, I want every action of a platform administrator recorded with the user, the time and the action, and a way to read the record, so that there is never an argument about who did what. |
| Built from | `LLD-EPIC-PLT-04-platform-administrators-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT04-007; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: C-PLT04-07; uses: none |
| Sub-tasks | 6 cards (007-BE-01, 007-BE-02, 007-BE-03, 007-BE-04, 007-BE-05, 007-BE-06) |
| Security criteria | 1 of 3 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT04-007-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (pytest) | API test P (pytest) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT04-007-01 | AC-PLT-08-15 | Given any action of a platform administrator (sign-in, add, send again, unlock, role change, remove, and the actions on the other platform screens such as create tenant, suspend, limits and export), when it happens, then it is recorded with the user, the time and the action. | `TC-PLT04-007-J01` | `TC-PLT04-007-P01` | - | `ST-PLT04-007-BE-02` |
| AC-US-PLT04-007-02 | AC-PLT-08-16 | {blue}Given the recorded actions, when the Super Administrator wants to read them, then an audit view is available. No screen for this is drawn; the screen set has none (Appendix B).{/blue} | `TC-PLT04-007-J02` | `TC-PLT04-007-P02` | - | `ST-PLT04-007-BE-02` |
| AC-US-PLT04-007-03 | AC-SEC-PLT-08-10 | Given an add, resend, role change, removal or unlock, or a refused attempt at any of them, when it happens, then an entry with user, time, action, target and result is written, and the entry cannot be changed unseen. | - | - | `TC-PLT04-007-S01` | `ST-PLT04-007-BE-02` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `backend/libs/audit/services/test_platform_audit_read_service.py` | Suggested name (not in the LLD). |
| P | `backend/tests/api/test_platform_audit_recorder_007_api.py` | Suggested name (not in the LLD). |
| S | `backend/tests/security/test_platform_audit_recorder_007_security.py` | Suggested name (not in the LLD). |

## 3. What must exist first

No sub-task of another story is needed first.

Platform and other-epic classes reused (not rebuilt here; each card names what it calls):

- Reuse AuditService (EPIC-SEC-01)
- Reuse AuditService and tamper detection (EPIC-SEC-01)

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT04-007-BE-06` | every test case of this story as a placeholder: J01, P01, J02, P02, S01 | tests only (`backend/apps/admin_api/routers/accounts/platform_audit_router.py` and the files of section 2) |
| 1 | `ST-PLT04-007-BE-01` | supporting test beside the file | platform_audit_action_enum.py: PlatformAuditAction (USER_ADDED, INVITATION_RESENT, USER_UNLOCKED, ROLE_CHANGED, USER_REMO |
| 2 | `ST-PLT04-007-BE-03` | supporting test beside the file | platform_audit_query_schema.py: PlatformAuditQuerySchema.validate_filters |
| 3 | `ST-PLT04-007-BE-04` | supporting test beside the file | platform_audit_entry_schema.py: PlatformAuditEntrySchema |
| 4 | `ST-PLT04-007-BE-02` | J01, P01, J02, P02, S01 | platform_audit_recorder.py: PlatformAuditRecorder.record_action |
| 5 | `ST-PLT04-007-BE-05` | supporting test beside the file | platform_audit_read_service.py: PlatformAuditReadService.read_entries |
| 6 | `ST-PLT04-007-BE-06` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT04-007-BE-06`. The card order below is the LLD order.

### ST-PLT04-007-BE-01 PlatformAuditAction

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `backend/libs/audit/enums/platform_audit_action_enum.py` - New (not in the skeleton) |
| Classes and methods | PlatformAuditAction (USER_ADDED, INVITATION_RESENT, USER_UNLOCKED, ROLE_CHANGED, USER_REMOVED, REFUSED, ...) |
| What to do | 1. Create `platform_audit_action_enum.py` with `PlatformAuditAction`: This epic names the events; the other platform epics add theirs.<br>2. Constants only. No logic and no import from another library (rule B3).<br>3. List it in the public door of the library (the `__init__.py` card of this epic). |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/libs/audit/enums/test_platform_audit_action_enum.py`; it carries story US-PLT04-007 and the criteria of the cards that use it. The card is covered by `ST-PLT04-007-BE-06`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT04-007-BE-01); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-007-BE-02 PlatformAuditRecorder

| Row | Detail |
|---|---|
| Relative size | Medium (0 steps) |
| Files | `backend/libs/audit/services/platform_audit_recorder.py` - New (not in the skeleton) |
| Classes and methods | PlatformAuditRecorder.record_action |
| What to do | 1. Write `PlatformAuditRecorder` in `platform_audit_recorder.py` with `record_action`. who, action, target (masked), result; used by every service of this epic.<br>2. Keep the class under 250 lines and every method under 30 lines (split into private helpers as the steps show). |
| Depends on | `ST-PLT04-007-BE-01`; Reuse AuditService (EPIC-SEC-01); Reuse AuditService and tamper detection (EPIC-SEC-01) |
| Test first | `TC-PLT04-007-J01`, `TC-PLT04-007-P01`, `TC-PLT04-007-J02`, `TC-PLT04-007-P02`, `TC-PLT04-007-S01` (write first from the pack; they fail before the code). Test file: `backend/libs/audit/services/test_platform_audit_recorder.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (row ST-PLT04-007-BE-02); no separate steps table |
| OWASP | A09 · AC-SEC-PLT-08-02 · Role change writes who, what, when, result; A09 · AC-SEC-PLT-08-10 · Every add, resend, role change, removal, unlock and every refused attempt writes user, time, action, target, result; entries cannot be changed unseen |
| Done when | the tests J01, P01, J02, P02, S01 pass; the security test `TC-PLT04-005-S02` of `AC-SEC-PLT-08-02` passes, and `@owasp A09 AC-SEC-PLT-08-02` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); the security test `TC-PLT04-007-S01` of `AC-SEC-PLT-08-10` passes, and `@owasp A09 AC-SEC-PLT-08-10` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Rollback test: a test makes the second write fail and shows the first is undone (`test_record_action_failure_undoes_all`); Not applicable here: branch table, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-007-BE-03 PlatformAuditQuerySchema

| Row | Detail |
|---|---|
| Relative size | Small (one short file) |
| Files | `backend/apps/admin_api/schemas/accounts/platform_audit_query_schema.py` - New (not in the skeleton) |
| Classes and methods | PlatformAuditQuerySchema.validate_filters |
| What to do | 1. Write `PlatformAuditQuerySchema.validate_filters` in `platform_audit_query_schema.py`. from, to, limit, cursor.<br>2. Use the shared validation of EPIC-SEC-01 (strict model: unknown fields refused). Type, length and format limits as in the story's field table.<br>3. A refusal names the field; it never echoes the bad value into a log. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/apps/admin_api/schemas/accounts/test_platform_audit_query_schema.py`; it carries story US-PLT04-007 and the criteria of the cards that use it. The card is covered by `ST-PLT04-007-BE-06`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (row ST-PLT04-007-BE-03); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-007-BE-04 PlatformAuditEntrySchema

| Row | Detail |
|---|---|
| Relative size | Small (one short file) |
| Files | `backend/apps/admin_api/schemas/accounts/platform_audit_entry_schema.py` - New (not in the skeleton) |
| Classes and methods | PlatformAuditEntrySchema |
| What to do | 1. Write `PlatformAuditEntrySchema` in `platform_audit_entry_schema.py`. time, user, action, target, result.<br>2. Use the shared validation of EPIC-SEC-01 (strict model: unknown fields refused). Type, length and format limits as in the story's field table.<br>3. A refusal names the field; it never echoes the bad value into a log. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `backend/apps/admin_api/schemas/accounts/test_platform_audit_entry_schema.py`; it carries story US-PLT04-007 and the criteria of the cards that use it. The card is covered by `ST-PLT04-007-BE-06`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (row ST-PLT04-007-BE-04); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-007-BE-05 PlatformAuditReadService

| Row | Detail |
|---|---|
| Relative size | Medium (0 steps) |
| Files | `backend/libs/audit/services/platform_audit_read_service.py` - New (not in the skeleton) |
| Classes and methods | PlatformAuditReadService.read_entries |
| What to do | 1. Write `PlatformAuditReadService` in `platform_audit_read_service.py` with `read_entries`. Reads admin_audit_log newest first; no change or delete route exists.<br>2. Keep the class under 250 lines and every method under 30 lines (split into private helpers as the steps show). |
| Depends on | `ST-PLT04-007-BE-01` |
| Test first | Supporting test with no TC id of its own: `backend/libs/audit/services/test_platform_audit_read_service.py`; it carries story US-PLT04-007 and the criteria of the cards that use it. The card is covered by `ST-PLT04-007-BE-06`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (row ST-PLT04-007-BE-05); no separate steps table |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Rollback test: a test makes the second write fail and shows the first is undone (`test_read_entries_failure_undoes_all`); Not applicable here: branch table, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT04-007-BE-06 platform_audit_router

| Row | Detail |
|---|---|
| Relative size | Medium (thin handlers) |
| Files | `backend/apps/admin_api/routers/accounts/platform_audit_router.py` - New (not in the skeleton) |
| Classes and methods | platform_audit_router.read_audit |
| What to do | 1. Add the handler(s) `read_audit` to `platform_audit_router.py`. Super Administrator only until ABC decides (TBD-PLT04-01).<br>2. Keep each handler thin: platform guard, schema check, one service call, presenter, return. No rule, no query.<br>3. Contract: C-PLT04-07: GET `/admin/v1/platform-audit` (answers 401 UNAUTHORIZED, 403 FORBIDDEN, 400 VALIDATION_FAILED, 429 RATE_LIMITED).<br>4. Add no handler for a method the contract does not list (a write verb on a read route is refused by the framework). |
| Depends on | `ST-PLT04-007-BE-02`; `ST-PLT04-007-BE-03`; `ST-PLT04-007-BE-04`; `ST-PLT04-007-BE-05` |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT04-007-J01`, `TC-PLT04-007-J02` in `backend/libs/audit/services/test_platform_audit_read_service.py`; P: `TC-PLT04-007-P01`, `TC-PLT04-007-P02` in `backend/tests/api/test_platform_audit_recorder_007_api.py`; S: `TC-PLT04-007-S01` in `backend/tests/security/test_platform_audit_recorder_007_security.py` (security suite, saves under `test-results/security/`) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.7 file table (row ST-PLT04-007-BE-06); no separate steps table |
| Done when | the tests J01, P01, J02, P02, S01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30. |
| Prevention checks | Branch table: 400 (field named), 401 (no or ended session), 403 (wrong role, audited), 409/429 where the contract lists them, 500 (standard body, no internal text): one test per answer class, ids `TC-PLT04-007-J01`, `TC-PLT04-007-P01`, `TC-PLT04-007-J02`, `TC-PLT04-007-P02`, `TC-PLT04-007-S01`; Identifiers in the path: none (query values only, each checked by the shared validation); route still added to the hostile-input sweep; Not applicable here: rollback, date rule, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT04-007-BE-01` | - | supporting | `backend/libs/audit/enums/platform_audit_action_enum.py` | 6.0 Foundation (shared, thin) |
| `ST-PLT04-007-BE-02` | AC-US-PLT04-007-01, AC-US-PLT04-007-02, AC-US-PLT04-007-03 | J01, P01, J02, P02, S01 | `backend/libs/audit/services/platform_audit_recorder.py` | 6.2 Slice B - Add and invite (US-PLT04-002, back end) |
| `ST-PLT04-007-BE-03` | - | supporting | `backend/apps/admin_api/schemas/accounts/platform_audit_query_schema.py` | 6.7 Slice G - Audit record and read (US-PLT04-007, back end) |
| `ST-PLT04-007-BE-04` | - | supporting | `backend/apps/admin_api/schemas/accounts/platform_audit_entry_schema.py` | 6.7 Slice G - Audit record and read (US-PLT04-007, back end) |
| `ST-PLT04-007-BE-05` | - | supporting | `backend/libs/audit/services/platform_audit_read_service.py` | 6.7 Slice G - Audit record and read (US-PLT04-007, back end) |
| `ST-PLT04-007-BE-06` | AC-US-PLT04-007-01, AC-US-PLT04-007-02, AC-US-PLT04-007-03 | J01, P01, J02, P02, S01 | `backend/apps/admin_api/routers/accounts/platform_audit_router.py` | 6.7 Slice G - Audit record and read (US-PLT04-007, back end) |

## 7. Rules for the developer

- Start each card from the copied pseudo-code once pass 2 exists; until then build from the LLD steps table named on the card.
- Test first: write the card's tests from the test pack, see them fail, then write the code.
- Update the LLD with the code: a changed file, class or method is written back to `LLD-EPIC-PLT-04-platform-administrators-v0.1.md` (next version) in the same change.
- Status values of the pseudo-code header: pseudo, elaborated, built. A security card is not built until its `S` test passes and `@owasp` is in the class block.
- No secret, password, link, personal value or full e-mail address in a log, a test name or a failure body (mask e-mail addresses).
- Classes stay under 250 lines and methods under 30; only repositories touch the database; read settings only through `config/`.
- One owner per class and per route (DR-01): where a card says Reuse, call the owner's class; never copy it.

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | `PlatformAuditRecorder` (ST-PLT04-007-BE-02): DR-18 sets the audit tamper rule (a row MAC plus a daily sealed digest) in `AuditService` (EPIC-SEC-01). | {blue}The recorder adds nothing to it; it only calls `AuditService.record` so every row is sealed the same way.{/blue} | - |
| 2 | TBD-PLT04-01: Read screen for the platform administrator audit (from No epic yet (ABC decision)). | {blue}Stand-in until it exists: Route exists, no screen; Super Administrator only{/blue} | - |
| 3 | TBD-PLT04-14: Which actions are recorded (reads?) (from FR-005.4). | {blue}Stand-in until it exists: Sign-ins, changes, exports and refusals; not page views{/blue} | - |
| 4 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
