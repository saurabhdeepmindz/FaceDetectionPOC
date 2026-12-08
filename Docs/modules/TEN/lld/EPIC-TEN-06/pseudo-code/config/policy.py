"""
@file     config/policy.py
@module   Access control
@description
  Check every value against the range the platform allows.
  In plain words: Check every value against the range the platform allows. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@lld-file docs/modules/TEN/lld/EPIC-TEN-06/LLD-EPIC-TEN-06-match-strictness-and-policy-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-06/pseudo-code/config/policy.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN06-003
@subtask  ST-TEN06-003-BE-03
@contract C-TEN06-04
"""

class PolicySettings:
    """
    @class PolicySettings
    @story US-TEN06-003
    @subtask ST-TEN06-003-BE-03
    @contract C-TEN06-04
    In plain words: Check every value against the range the platform allows.
    @dependencies none
    Class RTM: US-TEN06-003 | ST-TEN06-003-BE-03 | C-TEN06-04
    """

    def load(self):
        """
        @method PolicySettings.load
        @story US-TEN06-003
        """
        # TODO: steps of PolicySettings.load as the LLD slice describes them
        raise NotImplementedError

