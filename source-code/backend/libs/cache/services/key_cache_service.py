"""
@file     libs/cache/services/key_cache_service.py
@module   Input handling
@description
  Short-lived cache of the identity of a verified API key; evicted at once on revoke.
  In plain words: remembers who a key belongs to for at most 60 seconds, and forgets at once when the key is revoked.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/cache/services/key_cache_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-011, US-SEC01-001
@subtask  ST-SEC01-011-BE-05
"""
import json

from libs.cache.ports.cache_store_port import CacheStorePort

MAX_TTL = 60
PREFIX = "apikey:identity:"


class KeyCacheService:
    """
    @class KeyCacheService
    @story US-SEC01-011, US-SEC01-001
    @subtask ST-SEC01-011-BE-05
    In plain words: at once on revoke.
    @dependencies CacheStorePort
    Class RTM: US-SEC01-011, US-SEC01-001 | ST-SEC01-011-BE-05 | no contract
    """

    def __init__(self, store: CacheStorePort) -> None:
        self._store = store

    def get(self, key_id: str) -> dict | None:
        """
        @method KeyCacheService.get
        @story US-SEC01-011, US-SEC01-001
        Returns the cached identity, or None on a miss, a damaged entry or a store failure (the caller then verifies).
        """
        try:
            raw = self._store.get(self._name(key_id))
        except (ConnectionError, TimeoutError, OSError):
            return None
        if raw is None:
            return None
        try:
            value = json.loads(raw)
        except ValueError:
            return None
        return value if isinstance(value, dict) else None

    def put(self, key_id: str, identity: dict, ttl: int = MAX_TTL) -> None:
        """
        @method KeyCacheService.put
        @story US-SEC01-011, US-SEC01-001
        Stores the identity; the time limit is held between 1 and 60 seconds. A store failure is not an error here.
        """
        limit = max(1, min(int(ttl), MAX_TTL))
        try:
            self._store.set(self._name(key_id), json.dumps(identity), limit)
        except (ConnectionError, TimeoutError, OSError):
            return

    def evict(self, key_id: str) -> None:
        """
        @method KeyCacheService.evict
        @story US-SEC01-011, US-SEC01-001
        Removes the entry at once; a store failure is raised so the caller knows the entry may live up to 60 seconds.
        """
        self._store.delete(self._name(key_id))

    @staticmethod
    def _name(key_id: str) -> str:
        if not isinstance(key_id, str) or not key_id:
            raise ValueError("key_id is required")
        return PREFIX + key_id
