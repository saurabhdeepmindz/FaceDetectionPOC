"""
@file     libs/tenants/errors/limit_check_failed_exception.py
@module   Session and credentials
@description
  Calls over the tenant's limit are refused with 429 and the quota headers.
  In plain words: Calls over the tenant's limit are refused with 429 and the quota headers. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/libs/tenants/errors/limit_check_failed_exception.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-005
@subtask  ST-PLT02-005-BE-04
"""

class LimitCheckFailedException:
    """
    @class LimitCheckFailedException
    @story US-PLT02-005
    @subtask ST-PLT02-005-BE-04
    In plain words: Calls over the tenant's limit are refused with 429 and the quota headers.
    @dependencies none
    Class RTM: US-PLT02-005 | ST-PLT02-005-BE-04 | no contract
    """

    def run(self):
        """
        @method LimitCheckFailedException.run
        @story US-PLT02-005
        """
        # TODO: steps of LimitCheckFailedException.run as the LLD slice describes them
        raise NotImplementedError

