"""
@file     libs/audit/services/check_log_service.py
@module   Access control
@description
  Record one row per check in a log nobody can change.
  In plain words: Record one row per check in a log nobody can change. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-07
@lld-file docs/modules/TEN/lld/EPIC-TEN-07/LLD-EPIC-TEN-07-audit-log-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-07/pseudo-code/libs/audit/services/check_log_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN07-001
@subtask  ST-TEN07-001-BE-07
@contract C-TEN07-05
"""

class CheckLogService:
    """
    @class CheckLogService
    @story US-TEN07-001
    @subtask ST-TEN07-001-BE-07
    @contract C-TEN07-05
    @owasp A01 AC-SEC-TEN-14-01
    @owasp A01 AC-SEC-TEN-14-01
    @owasp A02 AC-SEC-TEN-14-12
    In plain words: Record one row per check in a log nobody can change.
    @dependencies CheckFacts, CheckLogRepository.add, CheckLogSealService.row_mac, ClockService, _assert_plain_facts
    Class RTM: US-TEN07-001 | ST-TEN07-001-BE-07 | C-TEN07-05 | A01 AC-SEC-TEN-14-01; A01 AC-SEC-TEN-14-01; A02 AC-SEC-TEN-14-12
    """

    def write(self):
        """
        @method CheckLogService.write
        @story US-TEN07-001
        """
        # TODO: step 1: Take `facts` (a `CheckFacts` dataclass: request id, key prefix, endpoint, group id, outcome, reason code, scores, strictness used, pass mark, photos count, step times, matched employee id) (uses `CheckFacts`)
        # TODO: step 2: Control step (A02): refuse the write when `facts` carries a field outside the allowed list, or a value that looks like an image, template or secret (length and prefix check); raise `LogWriteFailedException` (uses `_assert_plain_facts`)
        # TODO: step 3: Build the row with `tenant_id`, `created_at` = now in UTC (uses `ClockService` (libs/common))
        # TODO: step 4: Compute `row_mac` over the fields and the tenant (uses `CheckLogSealService.row_mac`)
        # TODO: step 5: Insert in the monthly partition on the caller's session (same transaction as the usage count) (uses `CheckLogRepository.add`)
        # TODO: step 6: On any database error raise `LogWriteFailedException`; the pipeline decides the check outcome; no partial row remains because the transaction rolls back (uses pipeline of EPIC-API-02)
        raise NotImplementedError

class CheckLogService:
    """
    @class CheckLogService
    @story US-TEN07-002
    @subtask ST-TEN07-002-BE-07
    @contract C-TEN07-01
    @owasp A01 AC-SEC-TEN-14-01
    @owasp A01 AC-SEC-TEN-14-01
    @owasp A02 AC-SEC-TEN-14-12
    In plain words: Read and filter the tenant's log (console route).
    @dependencies CheckLogRepository.page, GroupNamePort.names, LogCursorService.decode, LogCursorService.encode, LogOutcomePolicy.to_stored, LogOutcomePolicy.to_view, LogRetentionPolicy
    Class RTM: US-TEN07-002 | ST-TEN07-002-BE-07 | C-TEN07-01 | A01 AC-SEC-TEN-14-01; A01 AC-SEC-TEN-14-01; A02 AC-SEC-TEN-14-12
    """

    def read(self):
        """
        @method CheckLogService.read
        @story US-TEN07-002
        """
        # TODO: step 1: Decode the cursor when given; a bad signature gives VALIDATION_ERROR on `cursor` (uses `LogCursorService.decode`)
        # TODO: step 2: Map the outcome filter to the stored predicate (uses `LogOutcomePolicy.to_stored`)
        # TODO: step 3: Run one parameterised query with the tenant, the period, the filters, order `created_at desc, id desc`, `limit + 1` rows (A01, A03) (uses `CheckLogRepository.page`)
        # TODO: step 4: Resolve group names for the ids on the page in one call (uses `GroupNamePort.names`)
        # TODO: step 5: Build `CheckLogRowView` rows (outcome mapped to the view value, employee empty when null) (uses `LogOutcomePolicy.to_view`)
        # TODO: step 6: Make the next cursor from the last row when there is one more (uses `LogCursorService.encode`)
        # TODO: step 7: Return `CheckLogPage` with `meta` (retention months, deployment, oldest available) (uses `LogRetentionPolicy`)
        raise NotImplementedError

class CheckLogService:
    """
    @class CheckLogService
    @story US-TEN07-003
    @subtask ST-TEN07-003-BE-01
    @contract C-TEN07-02
    @owasp A01 AC-SEC-TEN-14-01
    @owasp A01 AC-SEC-TEN-14-01
    @owasp A02 AC-SEC-TEN-14-12
    In plain words: Detail of one check: scores and time by step.
    @dependencies none
    Class RTM: US-TEN07-003 | ST-TEN07-003-BE-01 | C-TEN07-02 | A01 AC-SEC-TEN-14-01; A01 AC-SEC-TEN-14-01; A02 AC-SEC-TEN-14-12
    """

    def read_one(self):
        """
        @method CheckLogService.read_one
        @story US-TEN07-003
        """
        # TODO: Tenant comes from the session, every query filtered by tenant; foreign check or tenant id gives nothing
        raise NotImplementedError

