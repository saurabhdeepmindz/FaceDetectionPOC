"""
@file     tests/security/helpers/memory_challenge_store.py
@module   Device API: live person
@description
  A challenge store in memory with expiry, for the tests.
  In plain words: test data only; `take` removes under a lock so two takers cannot both win.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/tests/security/helpers/memory_challenge_store.py
@lld-synced v0.1
@status   built
@story    US-API03-006
@subtask  ST-API03-006-BE-05
"""

import threading

from libs.common import ClockService


class MemoryChallengeStore:
    """In-memory ChallengeStorePort: expiry follows the given clock; `take` is atomic."""

    def __init__(self, clock: ClockService) -> None:
        self._clock, self._items, self._lock = clock, {}, threading.Lock()

    def put(self, challenge_id: str, tenant_id: str, ttl_seconds: int) -> None:
        with self._lock:
            self._items[challenge_id] = (tenant_id, self._clock.now_utc().timestamp() + ttl_seconds)

    def take(self, challenge_id: str) -> str | None:
        with self._lock:
            item = self._items.pop(challenge_id, None)
        if item is None or item[1] <= self._clock.now_utc().timestamp():
            return None
        return item[0]
