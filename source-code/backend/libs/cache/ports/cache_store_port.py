"""
@file     libs/cache/ports/cache_store_port.py
@module   Input handling
@description
  Small store contract behind the key cache (Redis in production, a dictionary in tests).
  In plain words: what the key cache needs from a store: read, write with a time limit, delete.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/cache/ports/cache_store_port.py
@lld-synced v0.1
@status   built
@story    US-SEC01-011, US-SEC01-001
@subtask  ST-SEC01-011-BE-05
"""
from typing import Protocol


class CacheStorePort(Protocol):
    """
    @class CacheStorePort
    @story US-SEC01-011, US-SEC01-001
    @subtask ST-SEC01-011-BE-05
    In plain words: read, write with a time limit, delete.
    @dependencies none
    Class RTM: US-SEC01-011, US-SEC01-001 | ST-SEC01-011-BE-05 | no contract
    """

    def get(self, name: str) -> str | None: ...

    def set(self, name: str, value: str, ttl: int) -> None: ...

    def delete(self, name: str) -> None: ...
    def take(self, name: str) -> str | None: ...  # read and delete in one step (Redis GETDEL)
    def incr(self, name: str, ttl: int) -> tuple[int, int]: ...  # one atomic counter: (count, seconds left); the time limit is set on the first count (Redis INCR + EXPIRE in one script)
