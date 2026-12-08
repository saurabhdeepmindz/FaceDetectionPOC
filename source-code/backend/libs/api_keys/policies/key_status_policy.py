"""
@file     libs/api_keys/policies/key_status_policy.py
@module   Input handling
@description
  Status table of an API key (active, revoked) and the transition check.
  In plain words: a key may go from active to revoked and never back; any other move is refused.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/api_keys/policies/key_status_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-009
@subtask  ST-SEC01-009-BE-03
"""
from libs.common import ConflictException


class KeyStatusPolicy:
    """
    @class KeyStatusPolicy
    @story US-SEC01-009
    @subtask ST-SEC01-009-BE-03
    In plain words: (active, revoked).
    @dependencies ConflictException
    Class RTM: US-SEC01-009 | ST-SEC01-009-BE-03 | no contract
    """

    TRANSITIONS: frozenset[tuple[str, str]] = frozenset({("active", "revoked")})

    def assert_allowed(self, current: str, target: str) -> None:
        """
        @method KeyStatusPolicy.assert_allowed
        @story US-SEC01-009
        Allows only a pair in TRANSITIONS; any other pair raises ConflictException and the status stays.
        """
        if (current, target) not in self.TRANSITIONS:
            raise ConflictException()
