"""
@file     libs/cache/services/redis_turn_store_service.py
@module   Device API: live person
@description
  Keeps the open head-turn challenges in the cache store with a short life.
  In plain words: the token is the key, the value is a small JSON text, and taking it removes it in the same call.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.2.md
@pseudo-source none (R106)
@lld-synced v0.2
@status   built
@story    US-API03-018
@subtask  ST-API03-018-BE-04
@contract C-API03-03
@owasp   A04 AC-SEC-API-03-20
"""
import re

from libs.cache.ports.cache_store_port import CacheStorePort

PREFIX = "liveness:headturn:"
MAX_TTL = 300
MAX_RECORD = 1024
TOKEN = re.compile(r"[A-Za-z0-9_-]{16,128}\Z")


class RedisTurnStoreService:
    """
    @class RedisTurnStoreService
    @story US-API03-018
    @subtask ST-API03-018-BE-04
    @contract C-API03-03
    @owasp A04 AC-SEC-API-03-20
    In plain words: `put(token, record, ttl_seconds)` and `take(token)` (the record, removed in the same call). Two takes at once: only one gets the record.
    The life is held between 1 and 300 seconds and a record is at most 1,024 characters, so no picture or template can be put here by mistake.
    It satisfies `TurnStorePort`.
    @dependencies CacheStorePort
    Class RTM: US-API03-018 | ST-API03-018-BE-04 | C-API03-03 | A04 AC-SEC-API-03-20
    """

    def __init__(self, store: CacheStorePort) -> None:
        self._store = store

    def put(self, token: str, record: str, ttl_seconds: int) -> None:
        """
        @method RedisTurnStoreService.put
        @story US-API03-018
        A store failure is raised to the caller.
        """
        if not isinstance(record, str) or not record or len(record) > MAX_RECORD:
            raise ValueError("record")
        self._store.set(self._name(token), record, max(1, min(int(ttl_seconds), MAX_TTL)))

    def take(self, token: str) -> str | None:
        """
        @method RedisTurnStoreService.take
        @story US-API03-018
        The record and its removal in one store call, or None (never stored, used, ended, malformed token). A store failure is raised.
        """
        try:
            name = self._name(token)
        except ValueError:
            return None
        return self._store.take(name)

    @staticmethod
    def _name(token: str) -> str:
        if not isinstance(token, str) or TOKEN.match(token) is None:
            raise ValueError("token")
        return PREFIX + token
