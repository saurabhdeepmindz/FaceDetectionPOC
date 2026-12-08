"""
@file     libs/cache/services/challenge_cache_service.py
@module   Session and credentials
@description
  read and delete in one step.
  In plain words: read and delete in one step. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/cache/services/challenge_cache_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-016
@subtask  ST-SEC01-016-BE-05
"""

class ChallengeCacheService:
    """
    @class ChallengeCacheService
    @story US-SEC01-016
    @subtask ST-SEC01-016-BE-05
    In plain words: read and delete in one step.
    @dependencies none
    Class RTM: US-SEC01-016 | ST-SEC01-016-BE-05 | no contract
    """

    def put(self, challenge_id, user_id, ttl=300):
        """
        @method ChallengeCacheService.put
        @story US-SEC01-016
        """
        # TODO: steps of ChallengeCacheService.put as the LLD slice describes them
        raise NotImplementedError

    def take(self, challenge_id):
        """
        @method ChallengeCacheService.take
        @story US-SEC01-016
        """
        # TODO: steps of ChallengeCacheService.take as the LLD slice describes them
        raise NotImplementedError

