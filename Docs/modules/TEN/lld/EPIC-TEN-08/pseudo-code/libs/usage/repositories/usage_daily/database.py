"""
@file     libs/usage/repositories/usage_daily/database.py
@module   Access control
@description
  Read the tenant's usage: meter figures and checks per day.
  In plain words: Read the tenant's usage: meter figures and checks per day. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-08
@lld-file docs/modules/TEN/lld/EPIC-TEN-08/LLD-EPIC-TEN-08-tenant-usage-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-08/pseudo-code/libs/usage/repositories/usage_daily/database.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN08-001
@subtask  ST-TEN08-001-BE-14
@contract C-TEN08-01
"""

class DatabaseUsageDailyRepository:
    """
    @class DatabaseUsageDailyRepository
    @story US-TEN08-001
    @subtask ST-TEN08-001-BE-14
    @contract C-TEN08-01
    @owasp A03 AC-SEC-TEN-15-06
    In plain words: Read the tenant's usage: meter figures and checks per day.
    @dependencies none
    Class RTM: US-TEN08-001 | ST-TEN08-001-BE-14 | C-TEN08-01 | A03 AC-SEC-TEN-15-06
    """

    def list_days(self):
        """
        @method DatabaseUsageDailyRepository.list_days
        @story US-TEN08-001
        """
        # TODO: Hostile text in the period is plain text and refused as invalid; queries are parameterised
        raise NotImplementedError

