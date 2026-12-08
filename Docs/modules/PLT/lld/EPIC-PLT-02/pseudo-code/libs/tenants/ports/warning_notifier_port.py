"""
@file     libs/tenants/ports/warning_notifier_port.py
@module   Audit and logging
@description
  Tenant administrator is warned when 80% of the monthly allowance is used.
  In plain words: Tenant administrator is warned when 80% of the monthly allowance is used. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/libs/tenants/ports/warning_notifier_port.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-008
@subtask  ST-PLT02-008-BE-04
"""

class WarningNotifierPort:
    """
    @class WarningNotifierPort
    @story US-PLT02-008
    @subtask ST-PLT02-008-BE-04
    In plain words: Tenant administrator is warned when 80% of the monthly allowance is used.
    @dependencies none
    Class RTM: US-PLT02-008 | ST-PLT02-008-BE-04 | no contract
    """

    def notify(self):
        """
        @method WarningNotifierPort.notify
        @story US-PLT02-008
        """
        # TODO: steps of WarningNotifierPort.notify as the LLD slice describes them
        raise NotImplementedError

