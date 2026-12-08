"""
@file     libs/cache/services/test_key_cache_service.py
@module   Input handling
@description
  Tests of KeyCacheService.
  In plain words: a stored identity is found, expires after 60 seconds at most, and is gone at once on evict.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/cache/services/test_key_cache_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-011, US-SEC01-001
@subtask  ST-SEC01-011-BE-05
"""
import pytest

from libs.cache.services.cache_store_fakes import InMemoryCacheStore
from libs.cache.services.key_cache_service import KeyCacheService

IDENTITY = {"tenant_id": "t-1", "key_id": "k-1", "scopes": ["recognise"]}


def _make():
    store = InMemoryCacheStore()
    return store, KeyCacheService(store)


class TestKeyCacheService:
    """
    @class TestKeyCacheService
    @story US-SEC01-011, US-SEC01-001
    @subtask ST-SEC01-011-BE-05
    In plain words: the tests of this piece.
    """

    def test_put_then_get_returns_identity(self):
        """
        @tc -
        @story US-SEC01-011, US-SEC01-001
        In plain words: a cached identity is returned until it expires.
        """
        _, cache = _make()
        cache.put("k-1", IDENTITY)
        assert cache.get("k-1") == IDENTITY
        assert cache.get("other") is None

    def test_entry_expires_after_sixty_seconds_at_most(self):
        """
        @tc -
        @story US-SEC01-011, US-SEC01-001
        In plain words: even a long time limit is cut to 60 seconds.
        """
        store, cache = _make()
        cache.put("k-1", IDENTITY, ttl=3600)
        store.now = 59
        assert cache.get("k-1") == IDENTITY
        store.now = 60
        assert cache.get("k-1") is None

    def test_evict_removes_at_once(self):
        """
        @tc -
        @story US-SEC01-011, US-SEC01-001
        In plain words: after revoke the key is not served from the cache.
        """
        _, cache = _make()
        cache.put("k-1", IDENTITY)
        cache.evict("k-1")
        assert cache.get("k-1") is None
        cache.evict("k-1")

    def test_store_down_is_a_miss_on_read_and_write_but_evict_raises(self):
        """
        @tc -
        @story US-SEC01-011, US-SEC01-001
        In plain words: a broken store makes the caller verify again; a failed evict is not hidden.
        """
        store, cache = _make()
        cache.put("k-1", IDENTITY)
        store.fail = True
        assert cache.get("k-1") is None
        cache.put("k-2", IDENTITY)
        with pytest.raises(ConnectionError):
            cache.evict("k-1")

    def test_damaged_entry_and_empty_key_id(self):
        """
        @tc -
        @story US-SEC01-011, US-SEC01-001
        In plain words: unreadable cache text is a miss; an empty key id is refused.
        """
        store, cache = _make()
        store.set("apikey:identity:k-1", "not json", 30)
        assert cache.get("k-1") is None
        store.set("apikey:identity:k-3", "[1]", 30)
        assert cache.get("k-3") is None
        with pytest.raises(ValueError):
            cache.put("", IDENTITY)
