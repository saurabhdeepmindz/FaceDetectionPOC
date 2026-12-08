"""
@file     libs/cache/services/test_rate_limit_service.py
@module   Input handling
@description
  Unit tests of the rate limit service.
  In plain words: the limit counts per bucket and window, tells the seconds to wait, and falls back or refuses when the store is down.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/cache/services/test_rate_limit_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-011
@subtask  ST-SEC01-011-BE-04
@owasp   A04 AC-SEC-PLT-21
"""
import pytest

from config.security_settings import SecuritySettings
from libs.cache.errors.rate_limited_exception import RateLimitedException
from libs.cache.services.cache_store_fakes import InMemoryCacheStore
from libs.cache.services.rate_limit_service import MAX_LOCAL_BUCKETS, RateLimitService
from libs.common import ServiceUnavailableException


class _Clock:
    def __init__(self):
        self.now = 1000.0

    def __call__(self):
        return self.now


def _kit(**kw):
    store, clock = InMemoryCacheStore(), _Clock()
    return RateLimitService(store, SecuritySettings(environment="test", **kw), clock), store, clock


class TestRateLimitService:
    """
    @class TestRateLimitService
    @story US-SEC01-011, US-SEC01-016
    @subtask ST-SEC01-011-BE-04
    @owasp A04 AC-SEC-PLT-21
    In plain words: the unit tests of this piece (the security case TC-SEC01-011-S01 is in tests/security/test_limits.py).
    """

    def test_hits_up_to_the_limit_are_allowed_and_the_next_is_not(self):
        """
        @tc -
        @story US-SEC01-011
        """
        service, _, _ = _kit()
        results = [service.hit("device:t:k1", 3, 60) for _ in range(5)]
        assert [r.allowed for r in results] == [True, True, True, False, False]
        assert [r.remaining for r in results] == [2, 1, 0, 0, 0]
        assert results[3].retry_after == 60 and results[0].retry_after == 0

    def test_the_window_resets_and_the_wait_shrinks(self):
        """
        @tc -
        @story US-SEC01-011
        """
        service, store, _ = _kit()
        for _ in range(3):
            service.hit("b", 2, 60)
        store.now = 45
        assert service.hit("b", 2, 60).retry_after == 15
        store.now = 61
        assert service.hit("b", 2, 60).allowed

    def test_buckets_do_not_share_a_count(self):
        """
        @tc -
        @story US-SEC01-011
        """
        service, _, _ = _kit()
        for _ in range(3):
            service.hit("device:a", 2, 60)
        assert service.hit("device:b", 2, 60).allowed

    def test_the_default_limit_is_the_setting(self):
        """
        @tc -
        @story US-SEC01-011
        """
        service, _, _ = _kit(rate_limit_per_minute=2)
        assert [service.hit("b").allowed for _ in range(3)] == [True, True, False]
        assert _kit()[0].hit("b").remaining == 599

    def test_enforce_raises_the_429_with_retry_after_and_limit(self):
        """
        @tc -
        @story US-SEC01-011
        """
        service, _, _ = _kit()
        service.enforce("b", 1, 60)
        with pytest.raises(RateLimitedException) as caught:
            service.enforce("b", 1, 60)
        assert caught.value.http_status == 429
        assert caught.value.headers == {"Retry-After": "60", "X-RateLimit-Limit": "1", "X-RateLimit-Remaining": "0"}

    def test_with_the_store_down_a_key_limit_counts_in_this_process(self):
        """
        @tc -
        @story US-SEC01-011
        """
        service, store, clock = _kit()
        store.fail = True
        assert [service.hit("device:k", 2, 60).allowed for _ in range(3)] == [True, True, False]
        clock.now += 61
        assert service.hit("device:k", 2, 60).allowed

    def test_with_the_store_down_a_sign_in_limit_refuses(self):
        """
        @tc -
        @story US-SEC01-016
        In plain words: fail closed: no guesses are allowed while the counter cannot be kept.
        """
        service, store, _ = _kit()
        store.fail = True
        with pytest.raises(ServiceUnavailableException):
            service.hit("signin:ip:1.2.3.4", 5, 900, fail_closed=True)

    def test_the_local_counter_is_bounded(self):
        """
        @tc -
        @story US-SEC01-011
        """
        service, store, _ = _kit()
        store.fail = True
        for i in range(MAX_LOCAL_BUCKETS):
            service.hit(f"b{i}", 5, 60)
        assert service.hit("one-more", 5, 60).allowed is False

    @pytest.mark.parametrize("bucket", ["", "a b", "line\nbreak", "x" * 201, None, 5, "semi;colon", "a/b"])
    def test_a_bad_bucket_name_is_refused(self, bucket):
        """
        @tc -
        @story US-SEC01-011
        In plain words: a bucket name cannot reach another cache name.
        """
        with pytest.raises(ValueError):
            _kit()[0].hit(bucket, 1, 60)

    @pytest.mark.parametrize(("limit", "window"), [(0, 60), (-1, 60), (1, 0), (True, 60), (1, 1.5), ("5", 60)])
    def test_a_bad_limit_or_window_is_refused(self, limit, window):
        """
        @tc -
        @story US-SEC01-011
        """
        with pytest.raises(ValueError):
            _kit()[0].hit("b", limit, window)
