"""
@file     libs/cache/services/redis_cache_store_service.py
@module   Platform cache
@description
  The real Redis behind CacheStorePort (rate limit, failed-key guard, challenges, key cache).
  In plain words: get, set with a time limit, delete, take (GETDEL) and one atomic counter (INCR + EXPIRE in one script).
  A Redis failure is raised to the caller; the callers decide fail-open or fail-closed.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none (item 3 wiring; recorded as change-list item 89)
@lld-synced v0.1
@status   built
@story    US-SEC01-011
@subtask  ST-SEC01-011-BE-05
"""
from typing import Any

INCR_SCRIPT = (
    "local c = redis.call('INCR', KEYS[1]) "
    "if c == 1 then redis.call('EXPIRE', KEYS[1], ARGV[1]) end "
    "return {c, redis.call('TTL', KEYS[1])}"
)


class RedisCacheStoreService:
    """
    @class RedisCacheStoreService
    @story US-SEC01-011
    @subtask ST-SEC01-011-BE-05
    In plain words: satisfies CacheStorePort on a redis-py client created with decode_responses=True.
    @dependencies redis client
    Class RTM: US-SEC01-011 | ST-SEC01-011-BE-05 | no contract
    """

    def __init__(self, client: Any) -> None:
        self._r = client

    def get(self, name: str) -> str | None:
        return self._r.get(name)

    def set(self, name: str, value: str, ttl: int) -> None:
        self._r.set(name, value, ex=max(1, int(ttl)))

    def delete(self, name: str) -> None:
        self._r.delete(name)

    def take(self, name: str) -> str | None:
        return self._r.getdel(name)

    def incr(self, name: str, ttl: int) -> tuple[int, int]:
        count, left = self._r.eval(INCR_SCRIPT, 1, name, max(1, int(ttl)))
        return int(count), max(0, int(left))

    @classmethod
    def from_url(cls, url: str, ca_file: str | None = None) -> "RedisCacheStoreService":
        import redis  # imported here so the libs load without a Redis server

        extra = {"ssl_ca_certs": ca_file} if ca_file and url.startswith("rediss://") else {}  # a private authority for the server certificate
        return cls(redis.Redis.from_url(url, decode_responses=True, socket_timeout=2, socket_connect_timeout=2, **extra))
