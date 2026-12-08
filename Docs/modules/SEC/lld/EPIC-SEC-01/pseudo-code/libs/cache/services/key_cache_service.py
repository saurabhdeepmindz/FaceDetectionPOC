"""
@file     libs/cache/services/key_cache_service.py
@module   Input handling
@description
  at once on revoke.
  In plain words: at once on revoke. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/cache/services/key_cache_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-011, US-SEC01-001
@subtask  ST-SEC01-011-BE-05
"""

class KeyCacheService:
    """
    @class KeyCacheService
    @story US-SEC01-011, US-SEC01-001
    @subtask ST-SEC01-011-BE-05
    In plain words: at once on revoke.
    @dependencies none
    Class RTM: US-SEC01-011, US-SEC01-001 | ST-SEC01-011-BE-05 | no contract
    """

    def get(self, key_id):
        """
        @method KeyCacheService.get
        @story US-SEC01-011, US-SEC01-001
        """
        # TODO: steps of KeyCacheService.get as the LLD slice describes them
        raise NotImplementedError

    def put(self, key_id, identity, ttl=60):
        """
        @method KeyCacheService.put
        @story US-SEC01-011, US-SEC01-001
        """
        # TODO: steps of KeyCacheService.put as the LLD slice describes them
        raise NotImplementedError

    def evict(self, key_id):
        """
        @method KeyCacheService.evict
        @story US-SEC01-011, US-SEC01-001
        """
        # TODO: steps of KeyCacheService.evict as the LLD slice describes them
        raise NotImplementedError

