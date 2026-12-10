"""
@file     libs/cache/services/test_redis_turn_store_service.py
@module   Device API: live person
@description
  Tests of the cache-backed store of open head-turn challenges.
  In plain words: a record is kept with a short life, taken once, and a bad token or a big record is refused.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.2.md
@pseudo-source none (R106)
@lld-synced v0.2
@status   built
@story    US-API03-018
@subtask  ST-API03-018-BE-10
"""

import pytest

from libs.cache import InMemoryCacheStore, RedisTurnStoreService

TOKEN = "tok-" + "a" * 20


class TestRedisTurnStoreService:
    def test_a_record_is_taken_once(self):
        """@tc TC-API03-018-P15"""
        store = RedisTurnStoreService(InMemoryCacheStore())
        store.put(TOKEN, '{"a": 1}', 35)
        assert store.take(TOKEN) == '{"a": 1}' and store.take(TOKEN) is None

    def test_the_life_is_held_between_one_and_three_hundred_seconds(self):
        """@tc TC-API03-018-S12"""
        class Spy(InMemoryCacheStore):
            def set(self, name, value, ttl):
                self.last = (name, ttl)
                super().set(name, value, ttl)

        spy = Spy()
        store = RedisTurnStoreService(spy)
        store.put(TOKEN, "x", 9999)
        assert spy.last == ("liveness:headturn:" + TOKEN, 300)
        store.put(TOKEN, "x", 0)
        assert spy.last[1] == 1

    def test_a_bad_token_or_a_large_or_empty_record_is_refused(self):
        """@tc TC-API03-018-S13"""
        store = RedisTurnStoreService(InMemoryCacheStore())
        assert store.take("short") is None and store.take("bad token with spaces and more !!") is None
        for token, record in (("short", "x"), (TOKEN, ""), (TOKEN, "x" * 1025)):
            with pytest.raises(ValueError):
                store.put(token, record, 10)
