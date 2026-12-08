"""
@file     libs/cache/services/test_redis_challenge_store_service.py
@module   Device API: live person
@description
  Tests of the challenge store over the cache.
  In plain words: put, take once, expiry, bad id, store failure raised.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/cache/services/test_redis_challenge_store_service.py
@lld-synced v0.1
@status   built
@story    US-API03-006
@subtask  ST-API03-006-BE-06
@contract C-API03-02
"""

import threading

import pytest

from libs.cache import InMemoryCacheStore, RedisChallengeStoreService

CID = "abcdefghijklmnop1234"


class TestRedisChallengeStore:
    """
    @class TestRedisChallengeStore
    @story US-API03-006
    @subtask ST-API03-006-BE-06
    In plain words: the tests of the challenge store.
    """

    def test_put_then_take_once(self):
        """
        @tc TC-API03-006-J01
        @story US-API03-006
        """
        store = RedisChallengeStoreService(InMemoryCacheStore())
        store.put(CID, "t1", 45)
        assert store.take(CID) == "t1" and store.take(CID) is None

    def test_expires_after_its_life_and_the_life_is_capped(self):
        """
        @tc TC-API03-006-S02
        @story US-API03-006
        """
        cache = InMemoryCacheStore()
        store = RedisChallengeStoreService(cache)
        store.put(CID, "t1", 45)
        cache.now = 45
        assert store.take(CID) is None
        store.put(CID, "t1", 99999)
        cache.now += 301
        assert store.take(CID) is None

    def test_two_takers_one_winner(self):
        """
        @tc TC-API03-006-S01
        @story US-API03-006
        @owasp A04 AC-SEC-API-03-14
        """
        store = RedisChallengeStoreService(InMemoryCacheStore())
        store.put(CID, "t1", 45)
        wins, gate = [], threading.Barrier(6)

        def go():
            gate.wait()
            wins.append(store.take(CID))

        threads = [threading.Thread(target=go) for _ in range(6)]
        [t.start() for t in threads]
        [t.join() for t in threads]
        assert wins.count("t1") == 1

    def test_bad_ids_are_not_found_and_not_stored(self):
        """
        @tc TC-API03-006-P01
        @story US-API03-006
        """
        store = RedisChallengeStoreService(InMemoryCacheStore())
        for bad in ("short", "a b c d e f g h i j k l m n o p", "x" * 200, "../../etc/passwd-aaaaaaaa", ""):
            assert store.take(bad) is None
            with pytest.raises(ValueError):
                store.put(bad, "t1", 45)

    def test_a_failing_store_is_an_error_not_a_pass(self):
        """
        @tc TC-API03-007-S01
        @story US-API03-007
        """
        cache = InMemoryCacheStore()
        store = RedisChallengeStoreService(cache)
        store.put(CID, "t1", 45)
        cache.fail = True
        with pytest.raises(ConnectionError):
            store.take(CID)
        with pytest.raises(ConnectionError):
            store.put(CID, "t1", 45)
