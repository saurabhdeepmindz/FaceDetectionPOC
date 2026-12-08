"""
@file     libs/cache/services/key_cache_service.py
@module   Session and credentials
@description
  drop. Calls CacheKeyService.build_key; the key cache of API keys keeps its 60-second life.
  In plain words: drop. Calls CacheKeyService.build_key; the key cache of API keys keeps its 60-second life. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/libs/cache/services/key_cache_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-003
@subtask  ST-API08-003-BE-02
@contract C-API08-04
"""

class KeyCacheService:
    """
    @class KeyCacheService
    @story US-API08-003
    @subtask ST-API08-003-BE-02
    @contract C-API08-04
    In plain words: drop. Calls CacheKeyService.build_key; the key cache of API keys keeps its 60-second life.
    @dependencies none
    Class RTM: US-API08-003 | ST-API08-003-BE-02 | C-API08-04
    """

    def get(self):
        """
        @method KeyCacheService.get
        @story US-API08-003
        """
        # TODO: steps of KeyCacheService.get as the LLD slice describes them
        raise NotImplementedError

    def put(self):
        """
        @method KeyCacheService.put
        @story US-API08-003
        """
        # TODO: steps of KeyCacheService.put as the LLD slice describes them
        raise NotImplementedError

