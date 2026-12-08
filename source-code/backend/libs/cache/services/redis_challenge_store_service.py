"""
@file     libs/cache/services/redis_challenge_store_service.py
@module   Device API: live person
@description
  The challenge store of the live-person check, over the cache.
  In plain words: read and delete in one store call, 45-second expiry; a store that fails is an error, never a pass.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/cache/services/redis_challenge_store_service.py
@lld-synced v0.1
@status   built
@story    US-API03-006
@subtask  ST-API03-006-BE-06
@contract C-API03-02
"""

import re

from libs.cache.ports.cache_store_port import CacheStorePort

PREFIX = "liveness:challenge:"
MAX_TTL = 300
CHALLENGE_ID = re.compile(r"[A-Za-z0-9_-]{16,128}\Z")


class RedisChallengeStoreService:
    """
    @class RedisChallengeStoreService
    @story US-API03-006
    @subtask ST-API03-006-BE-06
    @contract C-API03-02
    @owasp A04 AC-SEC-API-03-14
    In plain words: `put(challenge_id, tenant_id, ttl_seconds)` and `take(challenge_id)` (the tenant id, removed in the same call).
    Two takes at once: only one gets the value. It satisfies `ChallengeStorePort`.
    @dependencies CacheStorePort
    Class RTM: US-API03-006 | ST-API03-006-BE-06 | C-API03-02 | A04 AC-SEC-API-03-14
    """

    def __init__(self, store: CacheStorePort) -> None:
        self._store = store

    def put(self, challenge_id: str, tenant_id: str, ttl_seconds: int) -> None:
        """
        @method RedisChallengeStoreService.put
        @story US-API03-006
        The time limit is held between 1 and 300 seconds. A store failure is raised to the caller.
        """
        if not tenant_id:
            raise ValueError("tenant id")
        self._store.set(self._name(challenge_id), tenant_id, max(1, min(int(ttl_seconds), MAX_TTL)))

    def take(self, challenge_id: str) -> str | None:
        """
        @method RedisChallengeStoreService.take
        @story US-API03-006
        The tenant id and removal in one store call, or None (never stored, used, expired, malformed id). A store failure is raised.
        """
        try:
            name = self._name(challenge_id)
        except ValueError:
            return None
        return self._store.take(name)

    @staticmethod
    def _name(challenge_id: str) -> str:
        if not isinstance(challenge_id, str) or CHALLENGE_ID.match(challenge_id) is None:
            raise ValueError("challenge id")
        return PREFIX + challenge_id
