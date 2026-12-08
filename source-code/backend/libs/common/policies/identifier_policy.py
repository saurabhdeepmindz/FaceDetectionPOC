"""
@file     libs/common/policies/identifier_policy.py
@module   Input validation
@description
  one format rule for identifiers in paths and bodies.
  In plain words: one format rule for identifiers in paths and bodies.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/policies/identifier_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-005
@subtask  ST-SEC01-005-BE-03
"""

import re

_PATTERN = re.compile(r"[A-Za-z0-9_-]{1,64}", re.ASCII)


class IdentifierPolicy:
    """
    @class IdentifierPolicy
    @story US-SEC01-005
    @subtask ST-SEC01-005-BE-03
    In plain words: an identifier is 1 to 64 plain ASCII letters, digits, underscore or hyphen, and nothing else.
    @dependencies none
    Class RTM: US-SEC01-005 | ST-SEC01-005-BE-03 | no contract
    """

    def is_valid(self, value: object) -> bool:
        """
        @method IdentifierPolicy.is_valid
        @story US-SEC01-005
        """
        return isinstance(value, str) and _PATTERN.fullmatch(value) is not None

    def require(self, value: object) -> str:
        """
        @method IdentifierPolicy.require
        @story US-SEC01-005
        Raises ValueError without echoing the value; the request layer maps it to INVALID_REQUEST.
        """
        if not self.is_valid(value):
            raise ValueError("invalid identifier")
        return str(value)
