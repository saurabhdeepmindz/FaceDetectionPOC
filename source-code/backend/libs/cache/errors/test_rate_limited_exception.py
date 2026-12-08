"""
@file     libs/cache/errors/test_rate_limited_exception.py
@module   Input handling
@description
  Test of the rate-limit refusal.
  In plain words: checks the fixed code RATE_LIMITED, status 429, and the headers.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/cache/errors/test_rate_limited_exception.py
@lld-synced v0.1
@status   built
@story    US-SEC01-011
@subtask  ST-SEC01-011-BE-04
@owasp   A04 AC-SEC-PLT-21
"""
import pytest

from libs.cache import RateLimitedException
from libs.common import BaseApiException


class TestRateLimitedException:
    """
    @class TestRateLimitedException
    @story US-SEC01-011
    @subtask ST-SEC01-011-BE-04
    In plain words: supporting tests, no TC id.
    """

    def test_fixed_code_status_message(self):
        """
        @tc -
        @story US-SEC01-011
        """
        exc = RateLimitedException(retry_after=30, limit=600)
        assert isinstance(exc, BaseApiException)
        assert (exc.code, exc.http_status) == ("RATE_LIMITED", 429)
        assert str(exc) == "RATE_LIMITED"

    def test_headers_carry_retry_after_and_the_limit(self):
        """
        @tc -
        @story US-SEC01-011
        """
        assert RateLimitedException(retry_after=30, limit=600).headers == {
            "Retry-After": "30", "X-RateLimit-Limit": "600", "X-RateLimit-Remaining": "0"}
        assert RateLimitedException().headers == {"Retry-After": "1"}

    @pytest.mark.parametrize(("given", "shown"), [(0, "1"), (-5, "1"), (2.7, "2"), ("7", "7")])
    def test_retry_after_is_whole_seconds_and_at_least_one(self, given, shown):
        """
        @tc -
        @story US-SEC01-011
        """
        assert RateLimitedException(retry_after=given).headers["Retry-After"] == shown
