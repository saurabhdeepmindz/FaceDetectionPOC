"""
@file     libs/cache/services/test_redis_cache_store_service.py
@module   Platform cache
@description  Tests of the Redis adapter against a small hand-made client.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-011
@subtask  ST-SEC01-011-BE-05
"""
import pytest

from libs.cache.services.redis_cache_store_service import INCR_SCRIPT, RedisCacheStoreService


class FakeRedis:
    def __init__(self) -> None:
        self.data, self.ttl, self.down = {}, {}, False

    def _ok(self) -> None:
        if self.down:
            raise ConnectionError("redis down")

    def get(self, n):
        self._ok()
        return self.data.get(n)

    def set(self, n, v, ex=None):
        self._ok()
        self.data[n], self.ttl[n] = v, ex

    def delete(self, n):
        self._ok()
        self.data.pop(n, None)

    def getdel(self, n):
        self._ok()
        return self.data.pop(n, None)

    def eval(self, script, numkeys, name, ttl):
        self._ok()
        assert script == INCR_SCRIPT and numkeys == 1
        self.data[name] = str(int(self.data.get(name, 0)) + 1)
        self.ttl.setdefault(name, ttl)
        return [int(self.data[name]), self.ttl[name]]


class TestRedisCacheStoreService:
    def test_set_get_delete_with_time_limit(self):
        """@tc TC-SEC01-011-P01"""
        r = FakeRedis()
        s = RedisCacheStoreService(r)
        s.set("a", "1", 30)
        assert s.get("a") == "1" and r.ttl["a"] == 30
        s.delete("a")
        assert s.get("a") is None

    def test_take_reads_and_removes(self):
        """@tc TC-SEC01-011-P01"""
        s = RedisCacheStoreService(FakeRedis())
        s.set("c", "tenant", 10)
        assert s.take("c") == "tenant" and s.take("c") is None

    def test_counter_counts_and_keeps_first_time_limit(self):
        """@tc TC-SEC01-011-P01"""
        s = RedisCacheStoreService(FakeRedis())
        assert s.incr("k", 60) == (1, 60) and s.incr("k", 60)[0] == 2

    def test_time_limit_never_below_one_second(self):
        """@tc TC-SEC01-011-S01"""
        r = FakeRedis()
        RedisCacheStoreService(r).set("a", "1", 0)
        assert r.ttl["a"] == 1

    def test_failure_is_raised_not_hidden(self):
        """@tc TC-SEC01-011-S01"""
        r = FakeRedis()
        r.down = True
        with pytest.raises(ConnectionError):
            RedisCacheStoreService(r).get("a")
