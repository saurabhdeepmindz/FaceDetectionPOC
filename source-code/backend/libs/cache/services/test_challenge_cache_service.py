"""
@file     libs/cache/services/test_challenge_cache_service.py
@module   Session and credentials
@description
  Unit tests of the challenge cache.
  In plain words: a challenge is stored for five minutes at most and works once.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/cache/services/test_challenge_cache_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-016
@subtask  ST-SEC01-016-BE-05
@owasp   A07 AC-SEC-PLT-42
"""
import pytest

from libs.cache.services.cache_store_fakes import InMemoryCacheStore
from libs.cache.services.challenge_cache_service import MAX_TTL, ChallengeCacheService

CID = "c" * 32


def _svc():
    store = InMemoryCacheStore()
    return ChallengeCacheService(store), store


class TestChallengeCacheService:
    """
    @class TestChallengeCacheService
    @story US-SEC01-016
    @subtask ST-SEC01-016-BE-05
    @owasp A07 AC-SEC-PLT-42
    In plain words: the unit tests of this piece (supporting, no TC id).
    """

    def test_take_gives_the_user_once_and_then_nothing(self):
        """
        @tc -
        @story US-SEC01-016
        """
        svc, _ = _svc()
        svc.put(CID, "user-1")
        assert svc.take(CID) == "user-1"
        assert svc.take(CID) is None

    def test_a_challenge_expires_after_five_minutes(self):
        """
        @tc -
        @story US-SEC01-016
        """
        svc, store = _svc()
        svc.put(CID, "user-1", ttl=300)
        store.now = 299
        assert svc.take(CID) == "user-1"
        svc.put(CID, "user-1", ttl=300)
        store.now = 299 + 300
        assert svc.take(CID) is None

    @pytest.mark.parametrize(("given", "held"), [(10_000, MAX_TTL), (0, 1), (-5, 1), (60, 60)])
    def test_the_time_limit_is_held_between_one_and_three_hundred_seconds(self, given, held):
        """
        @tc -
        @story US-SEC01-016
        """
        svc, store = _svc()
        svc.put(CID, "user-1", ttl=given)
        assert store._data["mfa:challenge:" + CID][1] == held

    def test_take_is_one_store_call_so_two_requests_cannot_both_win(self):
        """
        @tc -
        @story US-SEC01-016
        """
        svc, store = _svc()
        calls = []
        original = store.take

        def spy(name):
            calls.append(name)
            return original(name)

        store.take = spy  # type: ignore[method-assign]
        svc.put(CID, "user-1")
        svc.take(CID)
        assert calls == ["mfa:challenge:" + CID]  # no separate get and delete

    @pytest.mark.parametrize("bad", ["", "short", "has space " * 4, "a/b" * 10, "x" * 129, None, 5, "line\nbreak" * 4])
    def test_a_malformed_id_is_refused_on_put_and_finds_nothing_on_take(self, bad):
        """
        @tc -
        @story US-SEC01-016
        In plain words: an id cannot reach another cache name.
        """
        svc, _ = _svc()
        with pytest.raises(ValueError):
            svc.put(bad, "user-1")  # type: ignore[arg-type]
        assert svc.take(bad) is None  # type: ignore[arg-type]

    @pytest.mark.parametrize("user", ["", None, 5])
    def test_a_missing_user_is_refused(self, user):
        """
        @tc -
        @story US-SEC01-016
        """
        with pytest.raises(ValueError):
            _svc()[0].put(CID, user)  # type: ignore[arg-type]

    def test_a_store_failure_is_raised_and_never_turned_into_a_pass(self):
        """
        @tc -
        @story US-SEC01-016
        In plain words: when the store is down, no challenge can be made or taken (fail closed).
        """
        svc, store = _svc()
        svc.put(CID, "user-1")
        store.fail = True
        with pytest.raises(ConnectionError):
            svc.take(CID)
        with pytest.raises(ConnectionError):
            svc.put(CID, "user-1")
