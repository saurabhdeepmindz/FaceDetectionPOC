"""
@file     libs/tenants/repositories/allowance_warning/contract.py
@module   Audit and logging
@description
  Tenant administrator is warned when 80% of the monthly allowance is used.
  In plain words: Tenant administrator is warned when 80% of the monthly allowance is used. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/libs/tenants/repositories/allowance_warning/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-008
@subtask  ST-PLT02-008-BE-08
"""

class AllowanceWarningRepository:
    """
    @class AllowanceWarningRepository
    @story US-PLT02-008
    @subtask ST-PLT02-008-BE-08
    In plain words: Tenant administrator is warned when 80% of the monthly allowance is used.
    @dependencies none
    Class RTM: US-PLT02-008 | ST-PLT02-008-BE-08 | no contract
    """

    def insert_once(self):
        """
        @method AllowanceWarningRepository.insert_once
        @story US-PLT02-008
        """
        # TODO: steps of AllowanceWarningRepository.insert_once as the LLD slice describes them
        raise NotImplementedError

    def exists_for_month(self):
        """
        @method AllowanceWarningRepository.exists_for_month
        @story US-PLT02-008
        """
        # TODO: steps of AllowanceWarningRepository.exists_for_month as the LLD slice describes them
        raise NotImplementedError

