"""
@file     libs/accounts/policies/mfa_requirement_policy.py
@module   Session and credentials
@description
  true for 10001 and 20001; the list is a setting (B-10).
  In plain words: true for 10001 and 20001; the list is a setting (B-10). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/policies/mfa_requirement_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-016
@subtask  ST-SEC01-016-BE-03
"""

class MfaRequirementPolicy:
    """
    @class MfaRequirementPolicy
    @story US-SEC01-016
    @subtask ST-SEC01-016-BE-03
    In plain words: true for 10001 and 20001; the list is a setting (B-10).
    @dependencies none
    Class RTM: US-SEC01-016 | ST-SEC01-016-BE-03 | no contract
    """

    def is_required(self, role):
        """
        @method MfaRequirementPolicy.is_required
        @story US-SEC01-016
        """
        # TODO: steps of MfaRequirementPolicy.is_required as the LLD slice describes them
        raise NotImplementedError

