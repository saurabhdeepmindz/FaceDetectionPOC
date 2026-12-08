"""
@file     libs/access/services/test_failed_key_guard_service.py
@module   Access control
@description
  Tests of the wrong-key counter.
  In plain words: 20 wrong keys in 5 minutes from one source are stopped and alerted once; a good key and other sources are not touched.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/access/services/test_failed_key_guard_service.py
@lld-synced v0.1
@status   built
@story    US-API01-007
@subtask  ST-API01-007-BE-05
"""
import asyncio

import pytest

from libs.access.services.failed_key_guard_service import FailedKeyGuardService
from libs.cache import InMemoryCacheStore, RateLimitedException
from libs.common import Principal, ServiceUnavailableException, UnauthorizedException

GOOD = Principal("key", "k1", "tenant-a", None, frozenset({"enroll"}))


class Inner:
    def __init__(self):
        self.calls = 0

    async def authorize_key(self, raw_key, permission, request_ctx=None):
        self.calls += 1
        if raw_key != "good":
            raise UnauthorizedException("no")
        return GOOD


def _guard(limit=3, store=None):
    alerts = []
    inner = Inner()
    return FailedKeyGuardService(inner, store or InMemoryCacheStore(), alerts.append, limit=limit, window_seconds=300), inner, alerts


def _call(guard, key, source="1.2.3.4"):
    return asyncio.run(guard.authorize_key(key, "enroll", {"source": source}))


class TestFailedKeyGuardService:
    """
    @class TestFailedKeyGuardService
    @story US-API01-007
    @subtask ST-API01-007-BE-05
    @owasp A07 AC-SEC-API-01-12
    In plain words: the tests of this piece (supporting, no TC id).
    """

    def test_a_good_key_passes_and_counts_nothing(self):
        """
        @tc -
        @story US-API01-007
        """
        guard, _, alerts = _guard()
        for _ in range(10):
            assert _call(guard, "good") is GOOD
        assert alerts == []

    def test_wrong_keys_up_to_the_limit_are_401_then_the_source_is_429_without_looking_at_the_key(self):
        """
        @tc TC-API01-007-S04
        @story US-API01-007
        @owasp A07 AC-SEC-API-01-12
        """
        guard, inner, alerts = _guard(limit=3)
        for _ in range(3):
            with pytest.raises(UnauthorizedException):
                _call(guard, "bad")
        seen = inner.calls
        with pytest.raises(RateLimitedException) as caught:
            _call(guard, "bad")
        assert caught.value.headers["Retry-After"] == "300" and inner.calls == seen
        with pytest.raises(RateLimitedException):
            _call(guard, "good")  # the source is blocked even for a good key until the window ends
        assert len(alerts) == 1 and alerts[0]["failures"] == 3 and alerts[0]["event"] == "key_guessing"

    def test_another_source_is_not_affected(self):
        """
        @tc -
        @story US-API01-007
        """
        guard, _, _ = _guard(limit=2)
        for _ in range(2):
            with pytest.raises(UnauthorizedException):
                _call(guard, "bad", "9.9.9.9")
        assert _call(guard, "good", "8.8.8.8") is GOOD

    def test_the_alert_carries_a_hash_not_the_address(self):
        """
        @tc -
        @story US-API01-007
        """
        guard, _, alerts = _guard(limit=1)
        with pytest.raises(UnauthorizedException):
            _call(guard, "bad", "10.20.30.40")
        assert "10.20.30.40" not in str(alerts)

    def test_a_broken_store_refuses_with_503(self):
        """
        @tc -
        @story US-API01-007
        """
        store = InMemoryCacheStore()
        store.fail = True
        guard, _, _ = _guard(store=store)
        with pytest.raises(ServiceUnavailableException):
            _call(guard, "good")

    def test_a_failing_alert_does_not_change_the_refusal(self):
        """
        @tc -
        @story US-API01-007
        """
        def boom(_):
            raise RuntimeError("pager down")

        guard = FailedKeyGuardService(Inner(), InMemoryCacheStore(), boom, limit=1)
        with pytest.raises(UnauthorizedException):
            _call(guard, "bad")

    def test_bad_settings_are_refused(self):
        """
        @tc -
        @story US-API01-007
        """
        with pytest.raises(ValueError):
            FailedKeyGuardService(Inner(), InMemoryCacheStore(), limit=0)
