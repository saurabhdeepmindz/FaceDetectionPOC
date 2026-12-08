"""
@file     libs/usage/repositories/usage_monthly/contract.py
@module   Access control
@description
  Read the tenant's usage: meter figures and checks per day.
  In plain words: Read the tenant's usage: meter figures and checks per day. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-08
@lld-file docs/modules/TEN/lld/EPIC-TEN-08/LLD-EPIC-TEN-08-tenant-usage-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-08/pseudo-code/libs/usage/repositories/usage_monthly/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN08-001
@subtask  ST-TEN08-001-BE-15
@contract C-TEN08-01
"""

class UsageMonthlyRepository:
    """
    @class UsageMonthlyRepository
    @story US-TEN08-001
    @subtask ST-TEN08-001-BE-15
    @contract C-TEN08-01
    In plain words: Read the tenant's usage: meter figures and checks per day.
    @dependencies none
    Class RTM: US-TEN08-001 | ST-TEN08-001-BE-15 | C-TEN08-01
    """

    def get_month(self):
        """
        @method UsageMonthlyRepository.get_month
        @story US-TEN08-001
        """
        # TODO: steps of UsageMonthlyRepository.get_month as the LLD slice describes them
        raise NotImplementedError

