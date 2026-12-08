"""
@file     libs/cache/errors/rate_limited_exception.py
@module   Input handling
@description
  returns allowed, remaining, retry_after;  (429).
  In plain words: returns allowed, remaining, retry_after;  (429). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/cache/errors/rate_limited_exception.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-011, US-SEC01-016
@subtask  ST-SEC01-011-BE-04
@contract C-SEC01-01
"""

class RateLimitedException:
    """
    @class RateLimitedException
    @story US-SEC01-011, US-SEC01-016
    @subtask ST-SEC01-011-BE-04
    @contract C-SEC01-01
    In plain words: returns allowed, remaining, retry_after;  (429).
    @dependencies none
    Class RTM: US-SEC01-011, US-SEC01-016 | ST-SEC01-011-BE-04 | C-SEC01-01
    """

    def run(self):
        """
        @method RateLimitedException.run
        @story US-SEC01-011, US-SEC01-016
        """
        # TODO: steps of RateLimitedException.run as the LLD slice describes them
        raise NotImplementedError

