"""
@file     libs/recognition/services/group_size_service.py
@module   Device API: recognition
@description
  Counts the faces of a group, remembering the answer for a short time.
  In plain words: the search mode is chosen from the group size; counting is not done for every call.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/services/group_size_service.py
@lld-synced v0.1
@status   built
@story    US-API02-004
@subtask  ST-API02-004-BE-05
"""

import time
from collections.abc import Awaitable, Callable

CACHE_SECONDS = 60.0


class GroupSizeService:
    """
    @class GroupSizeService
    @story US-API02-004
    @subtask ST-API02-004-BE-05
    In plain words: `count(tenant_id, group_id)` returns the size from the counter, cached for 60 seconds per tenant and group.
    @dependencies none
    Class RTM: US-API02-004 | ST-API02-004-BE-05 | no contract
    """

    def __init__(self, counter: Callable[[str, str], Awaitable[int]], now: Callable[[], float] = time.monotonic, ttl: float = CACHE_SECONDS) -> None:
        self._counter, self._now, self._ttl = counter, now, ttl
        self._seen: dict[tuple[str, str], tuple[float, int]] = {}

    async def count(self, tenant_id: str, group_id: str) -> int:
        """
        @method GroupSizeService.count
        @story US-API02-004
        The key holds the tenant, so one tenant never gets another's cached size.
        """
        key, now = (tenant_id, group_id), self._now()
        hit = self._seen.get(key)
        if hit is not None and now - hit[0] < self._ttl:
            return hit[1]
        size = max(0, int(await self._counter(tenant_id, group_id)))
        self._seen[key] = (now, size)
        return size
