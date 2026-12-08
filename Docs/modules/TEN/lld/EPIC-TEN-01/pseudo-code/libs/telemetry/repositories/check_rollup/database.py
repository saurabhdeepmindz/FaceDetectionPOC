"""
@file     libs/telemetry/repositories/check_rollup/database.py
@module   Access control
@description
  .sum_range; .series; .has_any.
  In plain words: .sum_range; .series; .has_any. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@lld-file docs/modules/TEN/lld/EPIC-TEN-01/LLD-EPIC-TEN-01-tenant-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-01/pseudo-code/libs/telemetry/repositories/check_rollup/database.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN01-006
@subtask  ST-TEN01-006-BE-06
@contract C-TEN01-01
"""

class DatabaseCheckRollupRepository:
    """
    @class DatabaseCheckRollupRepository
    @story US-TEN01-006
    @subtask ST-TEN01-006-BE-06
    @contract C-TEN01-01
    @owasp A01 AC-SEC-TEN-03-01
    In plain words: .sum_range; .series; .has_any.
    @dependencies none
    Class RTM: US-TEN01-006 | ST-TEN01-006-BE-06 | C-TEN01-01 | A01 AC-SEC-TEN-03-01
    """

    def upsert_hours(self):
        """
        @method DatabaseCheckRollupRepository.upsert_hours
        @story US-TEN01-006
        """
        # TODO: Tenant taken from the key or session, never the request; every roll-up query filtered by tenant (plus row-level security)
        raise NotImplementedError

