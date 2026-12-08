"""
@file     config/limits.py
@module   Session and credentials
@description
  A tenant that has used its whole monthly allowance is refused.
  In plain words: A tenant that has used its whole monthly allowance is refused. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/config/limits.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-006
@subtask  ST-PLT02-006-BE-02
"""

class LimitsSettings:
    """
    @class LimitsSettings
    @story US-PLT02-006
    @subtask ST-PLT02-006-BE-02
    In plain words: A tenant that has used its whole monthly allowance is refused.
    @dependencies none
    Class RTM: US-PLT02-006 | ST-PLT02-006-BE-02 | no contract
    """

    def allowance_enforcement(self):
        """
        @method LimitsSettings.allowance_enforcement
        @story US-PLT02-006
        """
        # TODO: steps of LimitsSettings.allowance_enforcement as the LLD slice describes them
        raise NotImplementedError

    def default_rate_limit_rpm(self):
        """
        @method LimitsSettings.default_rate_limit_rpm
        @story US-PLT02-006
        """
        # TODO: steps of LimitsSettings.default_rate_limit_rpm as the LLD slice describes them
        raise NotImplementedError

