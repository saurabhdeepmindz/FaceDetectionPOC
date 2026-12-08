"""
@file     libs/accounts/policies/second_factor_state_policy.py
@module   Access control
@description
  state_of(user, factor, invitation) returns registered.
  In plain words: state_of(user, factor, invitation) returns registered. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-09
@lld-file docs/modules/TEN/lld/EPIC-TEN-09/LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-09/pseudo-code/libs/accounts/policies/second_factor_state_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN09-001
@subtask  ST-TEN09-001-BE-07
@contract C-TEN09-01
"""

class SecondFactorStatePolicy:
    """
    @class SecondFactorStatePolicy
    @story US-TEN09-001
    @subtask ST-TEN09-001-BE-07
    @contract C-TEN09-01
    In plain words: state_of(user, factor, invitation) returns registered.
    @dependencies none
    Class RTM: US-TEN09-001 | ST-TEN09-001-BE-07 | C-TEN09-01
    """

    def not_registered_yet(self):
        """
        @method SecondFactorStatePolicy.not_registered_yet
        @story US-TEN09-001
        """
        # TODO: steps of SecondFactorStatePolicy.not_registered_yet as the LLD slice describes them
        raise NotImplementedError

    def pending(self):
        """
        @method SecondFactorStatePolicy.pending
        @story US-TEN09-001
        """
        # TODO: steps of SecondFactorStatePolicy.pending as the LLD slice describes them
        raise NotImplementedError

