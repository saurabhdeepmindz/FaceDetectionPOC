"""
@file     apps/admin_api/schemas/monitoring/log_query_schema.py
@module   Input handling
@description
  field types and lengths.
  In plain words: field types and lengths. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-07
@lld-file docs/modules/TEN/lld/EPIC-TEN-07/LLD-EPIC-TEN-07-audit-log-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-07/pseudo-code/apps/admin_api/schemas/monitoring/log_query_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN07-002
@subtask  ST-TEN07-002-BE-10
@contract C-TEN07-01
"""

class LogQuerySchema:
    """
    @class LogQuerySchema
    @story US-TEN07-002
    @subtask ST-TEN07-002-BE-10
    @contract C-TEN07-01
    @owasp A03 AC-SEC-TEN-14-06
    @owasp A04 AC-SEC-TEN-14-10
    In plain words: field types and lengths.
    @dependencies none
    Class RTM: US-TEN07-002 | ST-TEN07-002-BE-10 | C-TEN07-01 | A03 AC-SEC-TEN-14-06; A04 AC-SEC-TEN-14-10
    """

    def to_filter(self):
        """
        @method LogQuerySchema.to_filter
        @story US-TEN07-002
        """
        # TODO: step 1: Accept only the names `from, to, employee_id, group_id, outcome, reason_code, limit, cursor, format`; any other name gives VALIDATION_ERROR naming it
        # TODO: step 2: `employee_id`: 1 to 64 characters of letters, digits, dash, underscore, dot; `reason_code`: `^[A-Z0-9_]{1,64}$`; `outcome` on the list of `LogOutcomePolicy`
        # TODO: step 3: `from`, `to` parsed as UTC ISO 8601; `to` not before `from`; otherwise VALIDATION_ERROR on the field
        # TODO: step 4: Clamp `from` to `LogRetentionPolicy.oldest_available(now)`; when `to` is before it the page is empty and `meta.oldest_available` says why (A01, AC-SEC-TEN-14-05)
        # TODO: step 5: `limit` default 50; above 200 is refused, not clamped (A04)
        # TODO: step 6: Return a frozen `CheckLogFilter`; values stay plain data and are passed only as query parameters
        raise NotImplementedError

