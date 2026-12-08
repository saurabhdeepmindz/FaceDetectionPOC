"""
@file     libs/accounts/policies/session_time_policy.py
@module   Session and credentials
@description
  15 min,  15 min,  8 h.
  In plain words: 15 min,  15 min,  8 h. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/policies/session_time_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-015
@subtask  ST-SEC01-015-BE-01
"""

class SessionTimePolicy:
    """
    @class SessionTimePolicy
    @story US-SEC01-015
    @subtask ST-SEC01-015-BE-01
    In plain words: 15 min,  15 min,  8 h.
    @dependencies none
    Class RTM: US-SEC01-015 | ST-SEC01-015-BE-01 | no contract
    """

    def is_idle_expired(self, now, last_seen):
        """
        @method SessionTimePolicy.is_idle_expired
        @story US-SEC01-015
        """
        # TODO: steps of SessionTimePolicy.is_idle_expired as the LLD slice describes them
        raise NotImplementedError

    def is_access_expired(self, now, issued):
        """
        @method SessionTimePolicy.is_access_expired
        @story US-SEC01-015
        """
        # TODO: steps of SessionTimePolicy.is_access_expired as the LLD slice describes them
        raise NotImplementedError

    def is_refresh_expired(self, now, started):
        """
        @method SessionTimePolicy.is_refresh_expired
        @story US-SEC01-015
        """
        # TODO: steps of SessionTimePolicy.is_refresh_expired as the LLD slice describes them
        raise NotImplementedError

