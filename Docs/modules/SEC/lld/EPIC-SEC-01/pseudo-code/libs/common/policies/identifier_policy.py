"""
@file     libs/common/policies/identifier_policy.py
@module   Input handling
@description
  for path and body identifiers ().
  In plain words: for path and body identifiers (). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/policies/identifier_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-005
@subtask  ST-SEC01-005-BE-03
"""

class IdentifierPolicy:
    """
    @class IdentifierPolicy
    @story US-SEC01-005
    @subtask ST-SEC01-005-BE-03
    In plain words: for path and body identifiers ().
    @dependencies none
    Class RTM: US-SEC01-005 | ST-SEC01-005-BE-03 | no contract
    """

    def is_valid(self, value):
        """
        @method IdentifierPolicy.is_valid
        @story US-SEC01-005
        """
        # TODO: steps of IdentifierPolicy.is_valid as the LLD slice describes them
        raise NotImplementedError

    def require(self, value):
        """
        @method IdentifierPolicy.require
        @story US-SEC01-005
        """
        # TODO: steps of IdentifierPolicy.require as the LLD slice describes them
        raise NotImplementedError

