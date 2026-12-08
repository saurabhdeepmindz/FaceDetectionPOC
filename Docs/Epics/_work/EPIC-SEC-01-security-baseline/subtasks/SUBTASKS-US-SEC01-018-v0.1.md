# Sub-tasks US-SEC01-018 Audit and logging: audit writer, events and tamper detection - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-018 Audit and logging: audit writer, events and tamper detection (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 10 (018-BE-10, 018-BE-01, 018-BE-02, 018-BE-03, 018-BE-04, 018-BE-05, 018-BE-06, 018-BE-07, 018-BE-08, 018-BE-09) |
| Cards changed by the register | 7 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a Tenant Admin I want every sign-in, refusal, administrator action and privilege change to be recorded with who, what, when and result, and any change or removal of a past entry to be detected.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-018-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-018-01 | AC-SEC-PLT-45 (security) | {blue}Given the audit log, when a past entry is changed or removed, then the change is detected; only the retention job deletes.{/blue} | TC-SEC01-018-S01 | `TC-SEC01-018-S01`: `backend/tests/security/test_audit_events.py`, `backend/tests/security/test_audit_chain.py` (ST-SEC01-018-BE-09): `test_changed_or_removed_entry_detected` | ST-SEC01-018-BE-05, ST-SEC01-018-BE-09 |
| AC-SEC01-018-02 | AC-SEC-PLT-47 (security) | Given a sign-in (success or failure), a refusal, an administrator action or a privilege change, when it happens, then an entry with who, what, when and result is written. | TC-SEC01-018-S02 | `TC-SEC01-018-S02`: `backend/tests/security/test_audit_events.py`, `backend/tests/security/test_audit_chain.py` (ST-SEC01-018-BE-09): `test_changed_or_removed_entry_detected` | ST-SEC01-018-BE-03, ST-SEC01-018-BE-09 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-002-BE-09 | US-SEC01-002 -  | ST-SEC01-018-BE-10 |
| ST-SEC01-010-BE-03 | US-SEC01-010 - UnitOfWorkService, FailAtStepFake | ST-SEC01-018-BE-03 |
| ST-SEC01-014-BE-01 | US-SEC01-014 - ClockService | ST-SEC01-018-BE-03 |
| ST-SEC01-017-BE-01 | US-SEC01-017 - SensitiveFieldPolicy | ST-SEC01-018-BE-03 |
| ST-SEC01-020-BE-01 | US-SEC01-020 - SecuritySettings | ST-SEC01-018-BE-04 |
| ST-SEC01-019-BE-01 | US-SEC01-019 - MetricsService, TracingService | ST-SEC01-018-BE-07 |
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-018-BE-09 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-018-BE-09: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-018-BE-09 | TC-SEC01-018-S01, TC-SEC01-018-S02 (all cases of the story, as placeholders) | `backend/tests/security/test_audit_events.py` |
| 2 | ST-SEC01-018-BE-01 | supporting test only | AuditAction, AuditWriterPort |
| 3 | ST-SEC01-018-BE-02 | supporting test only | AuditLogModel, AuditLogRepository |
| 4 | ST-SEC01-018-BE-10 | supporting test only | (migration) |
| 5 | ST-SEC01-018-BE-04 | unit file `test_audit_chain_service.py` | AuditChainService |
| 6 | ST-SEC01-018-BE-03 | TC-SEC01-018-S02; unit file `test_audit_service.py` | AuditService |
| 7 | ST-SEC01-018-BE-05 | TC-SEC01-018-S01; unit file `test_audit_verify_service.py` | AuditVerifyService |
| 8 | ST-SEC01-018-BE-06 | unit file `test_audit_retention_service.py` | AuditRetentionService, InMemoryAuditWriter |
| 9 | ST-SEC01-018-BE-07 | unit file `test_audit_retention_task.py` | AuditRetentionTask, AuditIntegrityTask, VerifyAuditChainCommand |
| 10 | ST-SEC01-018-BE-08 | supporting test only | (doors) |

## 5. The sub-tasks

### ST-SEC01-018-BE-10 - (migration)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/migrations/versions/0003_audit_log.py` - New |
| Classes and methods | (migration): `upgrade()` `admin_audit_log`, `audit_chain_head`; `REVOKE UPDATE, DELETE` from `fdapi_app`; trigger refuses update; delete only for `fdapi_retention` |
| What to do | 1. Create `backend/migrations/versions/0003_audit_log.py`. Write `upgrade()` as described in the row above and a matching `downgrade()`. Run upgrade, downgrade, upgrade on an empty PostgreSQL; call `RlsHelper.enable_for_table` for each tenant table where the LLD says so.<br>2. **Register DR-18:** Tamper rule is a row MAC plus a daily sealed digest; there is no hash chain. Class and file names of the LLD are kept (the sub-task id is fixed); the behaviour is the MAC per row and the sealed daily digest, and the check recomputes both. Open point: confirm the method names for the seal. |
| Depends on | ST-SEC01-018-BE-02 (AuditLogModel)<br>ST-SEC01-002-BE-09 (Alembic set-up) - story 002 |
| Test first | No test case of its own. Supporting test (no TC id): {blue}an upgrade, downgrade, upgrade check on an empty database{/blue} that carries US-SEC01-018; the story's cases are closed in ST-SEC01-018-BE-09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-018-BE-01 - AuditAction, AuditWriterPort

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/enums/audit_action_enum.py` - New<br>`backend/libs/audit/ports/audit_writer_port.py` - New |
| Classes and methods | **AuditAction**, **AuditWriterPort**: `AuditAction` members (sign-in, refusal, lock, unlock, role change, key create or revoke, admin action); `AuditWriterPort.record(...)` |
| What to do | 1. Create `backend/libs/audit/enums/audit_action_enum.py`; Create `backend/libs/audit/ports/audit_writer_port.py`.<br>2. Build what the LLD names: AuditAction, AuditWriterPort: `AuditAction` members (sign-in, refusal, lock, unlock, role change, key create or revoke, admin action); `AuditWriterPort.record(...)`.<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-SEC01-018; the story's cases are closed in ST-SEC01-018-BE-09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-018-BE-02 - AuditLogModel, AuditLogRepository

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/audit/models/audit_log_model.py` - New<br>`backend/libs/audit/repositories/audit_log/contract.py` - New<br>`backend/libs/audit/repositories/audit_log/database.py` - New<br>`backend/libs/audit/repositories/audit_log/__init__.py` - New |
| Classes and methods | **AuditLogModel**, **AuditLogRepository**: table `admin_audit_log` and `audit_chain_head`; `append(entry)` locks the head row, `range(tenant, a, b)`, `delete_before(cutoff)` only for the retention role |
| What to do | 1. Create `backend/libs/audit/models/audit_log_model.py`; Create `backend/libs/audit/repositories/audit_log/contract.py`; Create `backend/libs/audit/repositories/audit_log/database.py`; Create `backend/libs/audit/repositories/audit_log/__init__.py`.<br>2. Build what the LLD names: AuditLogModel, AuditLogRepository: table `admin_audit_log` and `audit_chain_head`; `append(entry)` locks the head row, `range(tenant, a, b)`, `delete_before(cutoff)` only for the retention role.<br>3. **Register DR-18:** Tamper rule is a row MAC plus a daily sealed digest; there is no hash chain. Class and file names of the LLD are kept (the sub-task id is fixed); the behaviour is the MAC per row and the sealed daily digest, and the check recomputes both. Open point: confirm the method names for the seal.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-SEC01-018; the story's cases are closed in ST-SEC01-018-BE-09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table row (no steps table for this card) |
| Done when | the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue} |


### ST-SEC01-018-BE-03 - AuditService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/audit/services/audit_service.py` - New<br>`backend/libs/audit/services/test_audit_service.py` - New (unit test beside the class) |
| Classes and methods | **AuditService**: `record(actor, action, target, result, tenant_id, details)` masks details, chains, appends |
| What to do | 1. Write the unit test file `backend/libs/audit/services/test_audit_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/audit/services/audit_service.py`.<br>3. Build what the LLD names: AuditService: `record(actor, action, target, result, tenant_id, details)` masks details, chains, appends.<br>4. Steps of `AuditService.record` (LLD 6.4): 1. **control:** Mask `details` with `SensitiveFieldPolicy.strip`; time is UTC from the clock 2. **control:** Lock the tenant's chain head, link the entry to the previous hash, append, move the head 3. One unit of work with the head update; a failure raises and is handled by the caller (refusals are never turned into allows)<br>5. **Register DR-18:** Tamper rule is a row MAC plus a daily sealed digest; there is no hash chain. Class and file names of the LLD are kept (the sub-task id is fixed); the behaviour is the MAC per row and the sealed daily digest, and the check recomputes both. Open point: confirm the method names for the seal.<br>6. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-010-BE-03 (UnitOfWorkService) - story 010<br>ST-SEC01-014-BE-01 (ClockService) - story 014<br>ST-SEC01-017-BE-01 (SensitiveFieldPolicy) - story 017<br>ST-SEC01-018-BE-02 (AuditLogRepository)<br>ST-SEC01-018-BE-04 (AuditChainService) |
| Test first | Unit test beside the class: `backend/libs/audit/services/test_audit_service.py` (supporting, no TC id; carries US-SEC01-018 and the criterion).<br>`TC-SEC01-018-S02` (AC-SEC-PLT-47) in `backend/tests/security/test_audit_events.py`, `backend/tests/security/test_audit_chain.py` (card ST-SEC01-018-BE-09)<br>`TC-SEC01-004-S01` (AC-SEC-PLT-04, story of the criterion owner) runs in the security suite |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table (`AuditService.record`) |
| OWASP | A09 · AC-SEC-PLT-04 · Role change is written to the audit log (second code) (AuditService.record)<br>A09 · AC-SEC-PLT-47 · Sign-ins, refusals, administrator actions, privilege changes are recorded (AuditService.record) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-04` passes, and `@owasp A09 AC-SEC-PLT-04` is in the class block of the pseudo-code; the security test `S02` of `AC-SEC-PLT-47` passes, and `@owasp A09 AC-SEC-PLT-47` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Rollback test: {blue}a case that makes the second write fail and shows the first is undone{/blue} (supporting; runs in `TestRollback` where the story has one) |


### ST-SEC01-018-BE-04 - AuditChainService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/services/audit_chain_service.py` - New<br>`backend/libs/audit/services/test_audit_chain_service.py` - New (unit test beside the class) |
| Classes and methods | **AuditChainService**: `link(previous_hash, entry)` HMAC-SHA256 over a canonical form |
| What to do | 1. Write the unit test file `backend/libs/audit/services/test_audit_chain_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/audit/services/audit_chain_service.py`.<br>3. Build what the LLD names: AuditChainService: `link(previous_hash, entry)` HMAC-SHA256 over a canonical form.<br>4. Steps of `AuditChainService.link` (LLD 6.4): 1. HMAC-SHA256 over a canonical form (id, tenant, actor, action, target, result, time, details, previous hash); key from settings<br>5. **Register DR-18:** Tamper rule is a row MAC plus a daily sealed digest; there is no hash chain. Class and file names of the LLD are kept (the sub-task id is fixed); the behaviour is the MAC per row and the sealed daily digest, and the check recomputes both. Open point: confirm the method names for the seal.<br>6. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-020-BE-01 (SecuritySettings) - story 020 |
| Test first | Unit test beside the class: `backend/libs/audit/services/test_audit_chain_service.py` (supporting, no TC id; carries US-SEC01-018 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table (`AuditChainService.link`) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-018-BE-05 - AuditVerifyService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/services/audit_verify_service.py` - New<br>`backend/libs/audit/services/test_audit_verify_service.py` - New (unit test beside the class) |
| Classes and methods | **AuditVerifyService**: `verify_chain(tenant_id, start, end)` returns the first broken entry, or none |
| What to do | 1. Write the unit test file `backend/libs/audit/services/test_audit_verify_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/audit/services/audit_verify_service.py`.<br>3. Build what the LLD names: AuditVerifyService: `verify_chain(tenant_id, start, end)` returns the first broken entry, or none.<br>4. Steps of `AuditVerifyService.verify_chain` (LLD 6.4): 1. **control:** Read a range in order, recompute each hash, report the first entry that does not match or is missing<br>5. **Register DR-18:** Tamper rule is a row MAC plus a daily sealed digest; there is no hash chain. Class and file names of the LLD are kept (the sub-task id is fixed); the behaviour is the MAC per row and the sealed daily digest, and the check recomputes both. Open point: confirm the method names for the seal.<br>6. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-018-BE-02 (AuditLogRepository) |
| Test first | Unit test beside the class: `backend/libs/audit/services/test_audit_verify_service.py` (supporting, no TC id; carries US-SEC01-018 and the criterion).<br>`TC-SEC01-018-S01` (AC-SEC-PLT-45) in `backend/tests/security/test_audit_events.py`, `backend/tests/security/test_audit_chain.py` (card ST-SEC01-018-BE-09) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table (`AuditVerifyService.verify_chain`) |
| OWASP | {blue}A08 · AC-SEC-PLT-45 · Hash-chained, append-only audit log; changes are detected (AuditVerifyService.verify_chain){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-45` passes, and `@owasp A08 AC-SEC-PLT-45` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-018-BE-06 - AuditRetentionService, InMemoryAuditWriter

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/audit/services/audit_retention_service.py` - New<br>`backend/libs/audit/services/audit_fakes.py` - New<br>`backend/libs/audit/services/test_audit_retention_service.py` - New (unit test beside the class) |
| Classes and methods | **AuditRetentionService**, **InMemoryAuditWriter**: `purge_before(cutoff)` writes a checkpoint entry first; `InMemoryAuditWriter` is the test stand-in |
| What to do | 1. Write the unit test file `backend/libs/audit/services/test_audit_retention_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/audit/services/audit_retention_service.py`; Create `backend/libs/audit/services/audit_fakes.py`.<br>3. Build what the LLD names: AuditRetentionService, InMemoryAuditWriter: `purge_before(cutoff)` writes a checkpoint entry first; `InMemoryAuditWriter` is the test stand-in.<br>4. Steps of `AuditRetentionService.purge_before` (LLD 6.4): 1. **control:** Write a checkpoint entry that holds the hash of the last entry kept; then delete older rows with the retention role only<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-018-BE-02 (AuditLogRepository) |
| Test first | Unit test beside the class: `backend/libs/audit/services/test_audit_retention_service.py` (supporting, no TC id; carries US-SEC01-018 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table (`AuditRetentionService.purge_before`) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: {blue}a case that makes the second write fail and shows the first is undone{/blue} (supporting; runs in `TestRollback` where the story has one)<br>Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue} |


### ST-SEC01-018-BE-07 - AuditRetentionTask, AuditIntegrityTask, VerifyAuditChainCommand

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/scheduler/tasks/audit_retention_task.py` - New<br>`backend/apps/scheduler/tasks/audit_integrity_task.py` - New<br>`backend/apps/control_panel/commands/verify_audit_chain_command.py` - New<br>`backend/apps/scheduler/tasks/test_audit_retention_task.py` - New (unit test beside the class) |
| Classes and methods | **AuditRetentionTask**, **AuditIntegrityTask**, **VerifyAuditChainCommand**: `run()` nightly purge; `run()` nightly chain check (raises the alert counter); `run(tenant)` on demand |
| What to do | 1. Write the unit test file `backend/apps/scheduler/tasks/test_audit_retention_task.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/apps/scheduler/tasks/audit_retention_task.py`; Create `backend/apps/scheduler/tasks/audit_integrity_task.py`; Create `backend/apps/control_panel/commands/verify_audit_chain_command.py`.<br>3. Build what the LLD names: AuditRetentionTask, AuditIntegrityTask, VerifyAuditChainCommand: `run()` nightly purge; `run()` nightly chain check (raises the alert counter); `run(tenant)` on demand.<br>4. Steps of `AuditIntegrityTask.run` (LLD 6.4): 1. Nightly: verify the last day for every tenant; a break raises the alert counter<br>5. **Register DR-18:** Tamper rule is a row MAC plus a daily sealed digest; there is no hash chain. Class and file names of the LLD are kept (the sub-task id is fixed); the behaviour is the MAC per row and the sealed daily digest, and the check recomputes both. Open point: confirm the method names for the seal.<br>6. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-018-BE-05 (AuditVerifyService)<br>ST-SEC01-019-BE-01 (MetricsService) - story 019 |
| Test first | Unit test beside the class: `backend/apps/scheduler/tasks/test_audit_retention_task.py` (supporting, no TC id; carries US-SEC01-018 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table (`AuditIntegrityTask.run`) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue} |


### ST-SEC01-018-BE-08 - (doors)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/__init__.py` - Extend (exists in skeleton)<br>`backend/libs/observability/__init__.py` - Extend (exists in skeleton) |
| Classes and methods | (doors): `__all__` |
| What to do | 1. Open `backend/libs/audit/__init__.py`. Replace the empty `__all__` with the public names of the library: `AuditAction`, `AuditWriterPort`, `AuditLogModel`, `AuditLogRepository`, `AuditService`, `AuditChainService`, `AuditVerifyService`, `AuditRetentionService`, `InMemoryAuditWriter`. |
| Depends on | ST-SEC01-018-BE-01 (AuditAction)<br>ST-SEC01-018-BE-02 (AuditLogModel)<br>ST-SEC01-018-BE-03 (AuditService)<br>ST-SEC01-018-BE-04 (AuditChainService)<br>ST-SEC01-018-BE-05 (AuditVerifyService)<br>ST-SEC01-018-BE-06 (AuditRetentionService) |
| Test first | No test case of its own. Supporting test (no TC id): {blue}an import check that every name in `__all__` resolves{/blue} that carries US-SEC01-018; the story's cases are closed in ST-SEC01-018-BE-09. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-018-BE-09 - TestAuditEvents, TestAuditChain

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_audit_events.py` - New<br>`backend/tests/security/test_audit_chain.py` - New |
| Classes and methods | **TestAuditEvents**, **TestAuditChain**: `test_entry_per_event_type`; `test_changed_or_removed_entry_detected`, `test_only_retention_role_can_delete` |
| What to do | 1. Create `backend/tests/security/test_audit_events.py`, `backend/tests/security/test_audit_chain.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`.<br>3. **Register DR-18:** Tamper rule is a row MAC plus a daily sealed digest; there is no hash chain. Class and file names of the LLD are kept (the sub-task id is fixed); the behaviour is the MAC per row and the sealed daily digest, and the check recomputes both. Open point: confirm the method names for the seal. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-018-S01` (AC-SEC-PLT-45): `test_changed_or_removed_entry_detected`<br>`TC-SEC01-018-S02` (AC-SEC-PLT-47): `test_changed_or_removed_entry_detected`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-018-S01, TC-SEC01-018-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-018-BE-10 | - | - | `backend/migrations/versions/0003_audit_log.py` | EPIC-SEC-01 LLD 6.1 |
| ST-SEC01-018-BE-01 | - | - | `backend/libs/audit/enums/audit_action_enum.py` | EPIC-SEC-01 LLD 6.4 |
| ST-SEC01-018-BE-02 | - | - | `backend/libs/audit/models/audit_log_model.py` | EPIC-SEC-01 LLD 6.4 |
| ST-SEC01-018-BE-03 | AC-SEC01-018-02 | TC-SEC01-018-S02 | `backend/libs/audit/services/audit_service.py` | EPIC-SEC-01 LLD 6.4 |
| ST-SEC01-018-BE-04 | - | - | `backend/libs/audit/services/audit_chain_service.py` | EPIC-SEC-01 LLD 6.4 |
| ST-SEC01-018-BE-05 | AC-SEC01-018-01 | TC-SEC01-018-S01 | `backend/libs/audit/services/audit_verify_service.py` | EPIC-SEC-01 LLD 6.4 |
| ST-SEC01-018-BE-06 | - | - | `backend/libs/audit/services/audit_retention_service.py` | EPIC-SEC-01 LLD 6.4 |
| ST-SEC01-018-BE-07 | - | - | `backend/apps/scheduler/tasks/audit_retention_task.py` | EPIC-SEC-01 LLD 6.4 |
| ST-SEC01-018-BE-08 | - | - | `backend/libs/audit/__init__.py` | EPIC-SEC-01 LLD 6.4 |
| ST-SEC01-018-BE-09 | AC-SEC01-018-01, AC-SEC01-018-02 | TC-SEC01-018-S01, TC-SEC01-018-S02 | `backend/tests/security/test_audit_events.py` | EPIC-SEC-01 LLD 6.4 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 adds it to each card). Until then use the LLD steps table named in the card.
- Write the test first. The test-pack card holds the cases; each other card starts by turning its own cases from placeholder to real.
- Reuse, do not rebuild: where a card says `Reuse <class> (EPIC-...)`, call the class and test only the behaviour (DR-01).
- Update the LLD with the code. Status values in the class block: `pseudo`, `elaborated`, `built`. A control class is not `built` before its security test passes and `@owasp <code> <criterion>` is in its block.
- No secret, key, token, image or template in a log line, a reply or a test report.
- Class under 250 lines, method under 30 lines. Where the decision register and the LLD differ, the register applies.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | ST-SEC01-018-BE-10: register DR-18 applied. LLD says: hash chain: `prev_hash` and `entry_hash`, `audit_chain_head`, `verify_chain`. | {blue}Written as the register says: Tamper rule is a row MAC plus a daily sealed digest; there is no hash chain. Class and file names of the LLD are kept (the sub-task id is fixed); the behaviour is the MAC per row and the sealed daily digest, and the check recomputes both. Open point: confirm the method names for the seal.{/blue} | Register DR-18 (decided) |
| 2 | ST-SEC01-018-BE-02: register DR-18 applied. LLD says: hash chain: `prev_hash` and `entry_hash`, `audit_chain_head`, `verify_chain`. | {blue}Written as the register says: Tamper rule is a row MAC plus a daily sealed digest; there is no hash chain. Class and file names of the LLD are kept (the sub-task id is fixed); the behaviour is the MAC per row and the sealed daily digest, and the check recomputes both. Open point: confirm the method names for the seal.{/blue} | Register DR-18 (decided) |
| 3 | ST-SEC01-018-BE-03: register DR-18 applied. LLD says: hash chain: `prev_hash` and `entry_hash`, `audit_chain_head`, `verify_chain`. | {blue}Written as the register says: Tamper rule is a row MAC plus a daily sealed digest; there is no hash chain. Class and file names of the LLD are kept (the sub-task id is fixed); the behaviour is the MAC per row and the sealed daily digest, and the check recomputes both. Open point: confirm the method names for the seal.{/blue} | Register DR-18 (decided) |
| 4 | ST-SEC01-018-BE-04: register DR-18 applied. LLD says: hash chain: `prev_hash` and `entry_hash`, `audit_chain_head`, `verify_chain`. | {blue}Written as the register says: Tamper rule is a row MAC plus a daily sealed digest; there is no hash chain. Class and file names of the LLD are kept (the sub-task id is fixed); the behaviour is the MAC per row and the sealed daily digest, and the check recomputes both. Open point: confirm the method names for the seal.{/blue} | Register DR-18 (decided) |
| 5 | ST-SEC01-018-BE-05: register DR-18 applied. LLD says: hash chain: `prev_hash` and `entry_hash`, `audit_chain_head`, `verify_chain`. | {blue}Written as the register says: Tamper rule is a row MAC plus a daily sealed digest; there is no hash chain. Class and file names of the LLD are kept (the sub-task id is fixed); the behaviour is the MAC per row and the sealed daily digest, and the check recomputes both. Open point: confirm the method names for the seal.{/blue} | Register DR-18 (decided) |
| 6 | ST-SEC01-018-BE-07: register DR-18 applied. LLD says: hash chain: `prev_hash` and `entry_hash`, `audit_chain_head`, `verify_chain`. | {blue}Written as the register says: Tamper rule is a row MAC plus a daily sealed digest; there is no hash chain. Class and file names of the LLD are kept (the sub-task id is fixed); the behaviour is the MAC per row and the sealed daily digest, and the check recomputes both. Open point: confirm the method names for the seal.{/blue} | Register DR-18 (decided) |
| 7 | ST-SEC01-018-BE-09: register DR-18 applied. LLD says: hash chain: `prev_hash` and `entry_hash`, `audit_chain_head`, `verify_chain`. | {blue}Written as the register says: Tamper rule is a row MAC plus a daily sealed digest; there is no hash chain. Class and file names of the LLD are kept (the sub-task id is fixed); the behaviour is the MAC per row and the sealed daily digest, and the check recomputes both. Open point: confirm the method names for the seal.{/blue} | Register DR-18 (decided) |
| 8 | TBD-SEC01-B12: audit retention (Appendix B B-12) | {blue}Use the Suggested stand-in of the LLD (section 8); change by setting only{/blue} | Open |
| 9 | LLD point 9: Audit retention against log retention (B-12) | {blue}Audit log 12 months (HLD), log store 3 months (T-D4), two settings{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
