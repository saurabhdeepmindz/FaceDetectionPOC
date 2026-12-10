"""
@file     apps/recognition_api/dependencies/test_rate_limit_dependency.py
@module   Input handling
@description
  Unit tests of the rate limit guard of the device API.
  In plain words: the limit headers are on every answer and the limit is enforced per key.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/dependencies/test_rate_limit_dependency.py
@lld-synced v0.1
@status   built
@story    US-SEC01-011
@subtask  ST-SEC01-011-BE-06
"""
import asyncio
from types import SimpleNamespace

import pytest

from apps.recognition_api.dependencies.rate_limit_dependency import RateLimitDependency
from config.security_settings import SecuritySettings
from libs.cache import RateLimitedException
from libs.common import Principal, UnauthorizedException


class FakeService:
    """Stand-in for RateLimitService: counts like the real one, without Redis."""

    def __init__(self, allowed=True, remaining=599, retry_after=0, error=None, awaitable=True):
        self.calls, self.result, self.error, self.awaitable = [], SimpleNamespace(allowed=allowed, remaining=remaining, retry_after=retry_after), error, awaitable

    def hit(self, bucket, limit, window_seconds):
        self.calls.append((bucket, limit, window_seconds))
        if self.error:
            raise self.error
        if not self.awaitable:
            return self.result

        async def done():
            return self.result

        return done()


def _response():
    return SimpleNamespace(headers={})


def _key(subject="key-1", tenant="t-1"):
    return Principal(kind="key", subject_id=subject, tenant_id=tenant)


def _settings(**kw):
    return SecuritySettings(**{"environment": "test", **kw})


class TestRateLimitDependency:
    """
    @class TestRateLimitDependency
    @story US-SEC01-011
    @subtask ST-SEC01-011-BE-06
    In plain words: the tests of this piece (supporting, no TC id).
    """

    def test_an_allowed_call_shows_limit_and_remaining(self):
        """
        @tc -
        @story US-SEC01-011
        """
        service, response = FakeService(remaining=42), _response()
        dep = RateLimitDependency(service, _settings())
        out = asyncio.run(dep(_key(), response))
        assert out.allowed is True
        assert response.headers == {"X-RateLimit-Limit": "600", "X-RateLimit-Remaining": "42"}
        assert service.calls == [("device:t-1:key-1", 600, 60)]

    def test_the_limit_comes_from_the_setting(self):
        """
        @tc -
        @story US-SEC01-011
        """
        service, response = FakeService(), _response()
        asyncio.run(RateLimitDependency(service, _settings(rate_limit_per_minute=5))(_key(), response))
        assert response.headers["X-RateLimit-Limit"] == "5" and service.calls[0][1] == 5

    def test_over_the_limit_is_refused_with_retry_after(self):
        """
        @tc -
        @story US-SEC01-011
        In plain words: 429 RATE_LIMITED; Retry-After and the limit travel with the refusal.
        """
        dep = RateLimitDependency(FakeService(allowed=False, remaining=0, retry_after=17), _settings())
        with pytest.raises(RateLimitedException) as caught:
            asyncio.run(dep(_key(), _response()))
        assert caught.value.http_status == 429
        assert caught.value.headers["Retry-After"] == "17" and caught.value.headers["X-RateLimit-Limit"] == "600"

    def test_the_refused_response_object_also_shows_remaining_zero(self):
        """
        @tc -
        @story US-SEC01-011
        """
        response = _response()
        with pytest.raises(RateLimitedException):
            asyncio.run(RateLimitDependency(FakeService(allowed=False, remaining=-3, retry_after=1), _settings())(_key(), response))
        assert response.headers["X-RateLimit-Remaining"] == "0"

    def test_each_key_has_its_own_bucket(self):
        """
        @tc -
        @story US-SEC01-011
        """
        service = FakeService()
        dep = RateLimitDependency(service, _settings())
        asyncio.run(dep(_key("a", "t-1"), _response()))
        asyncio.run(dep(_key("b", "t-1"), _response()))
        asyncio.run(dep(_key("a", "t-2"), _response()))
        assert len({c[0] for c in service.calls}) == 3

    def test_no_principal_is_refused(self):
        """
        @tc -
        @story US-SEC01-011
        """
        service = FakeService()
        with pytest.raises(UnauthorizedException):
            asyncio.run(RateLimitDependency(service, _settings())(None, _response()))
        assert service.calls == []

    def test_a_failing_service_is_not_swallowed(self):
        """
        @tc -
        @story US-SEC01-011
        In plain words: if the counter cannot be read the call fails; it is not let through.
        """
        dep = RateLimitDependency(FakeService(error=RuntimeError("redis down")), _settings())
        with pytest.raises(RuntimeError):
            asyncio.run(dep(_key(), _response()))

    def test_a_synchronous_service_also_works(self):
        """
        @tc -
        @story US-SEC01-011
        """
        response = _response()
        asyncio.run(RateLimitDependency(FakeService(awaitable=False, remaining=9), _settings())(_key(), response))
        assert response.headers["X-RateLimit-Remaining"] == "9"


class _DeviceLimits:
    def __init__(self, own):
        self.own, self.asked = own, []

    async def limit_for(self, key_id):
        self.asked.append(key_id)
        return self.own


class TestDeviceOwnLimit:
    def test_a_device_limit_below_the_tenant_limit_counts_and_is_shown(self):
        """@tc TC-API10-008-F03"""
        service, response = FakeService(), _response()
        dep = RateLimitDependency(service, _settings(), device_limits=_DeviceLimits(30))
        asyncio.run(dep(_key("fdd_x1"), response))
        assert service.calls == [("device:t-1:fdd_x1", 30, 60)] and response.headers["X-RateLimit-Limit"] == "30"

    def test_a_device_limit_never_raises_the_tenant_limit_and_none_changes_nothing(self):
        """@tc TC-API10-008-F04"""
        service = FakeService()
        asyncio.run(RateLimitDependency(service, _settings(), device_limits=_DeviceLimits(5000))(_key("fdd_x1"), _response()))
        asyncio.run(RateLimitDependency(service, _settings(), device_limits=_DeviceLimits(None))(_key("fdd_x2"), _response()))
        assert [c[1] for c in service.calls] == [600, 600]
