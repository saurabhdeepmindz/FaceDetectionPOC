"""
@file     libs/common/services/test_request_limit_service.py
@module   Input handling
@description
  Unit tests of the request limit service.
  In plain words: declared length, counted bytes, decompressed size and page size are each held to their cap.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/test_request_limit_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-011
@subtask  ST-SEC01-011-BE-01
@owasp   A04 AC-SEC-PLT-15
"""
import asyncio
import gzip
import zlib

import pytest

from config.security_settings import SecuritySettings
from libs.common import InvalidRequestException, PayloadTooLargeException
from libs.common.services.request_limit_service import RequestLimitService


def _svc(**kw):
    return RequestLimitService(SecuritySettings(environment="test", **kw))


class TestRequestLimitService:
    """
    @class TestRequestLimitService
    @story US-SEC01-011
    @subtask ST-SEC01-011-BE-01
    @owasp A04 AC-SEC-PLT-15
    In plain words: the unit tests of this piece (the security case TC-SEC01-011-S01 is in tests/security/test_limits.py).
    """

    @pytest.mark.parametrize(("header", "expected"), [(None, None), ("0", 0), ("100", 100), (b"100", 100)])
    def test_a_declared_length_within_the_cap_passes(self, header, expected):
        """
        @tc -
        @story US-SEC01-011
        """
        assert _svc().check_content_length(header, 100) == expected

    def test_a_declared_length_over_the_cap_is_a_413(self):
        """
        @tc -
        @story US-SEC01-011
        """
        with pytest.raises(PayloadTooLargeException):
            _svc().check_content_length("101", 100)

    @pytest.mark.parametrize("header", ["", "-1", "1.5", "1e3", "abc", " 5", "5 ", "0x10", "9" * 30, "\u0661\u0662", 5, ["5"]])
    def test_a_header_that_is_not_a_plain_number_is_a_400(self, header):
        """
        @tc -
        @story US-SEC01-011
        """
        with pytest.raises(InvalidRequestException):
            _svc().check_content_length(header, 100)

    def test_the_counting_stream_stops_at_the_cap_not_after_it(self):
        """
        @tc -
        @story US-SEC01-011
        """
        seen = []
        def source():
            for i in range(10):
                seen.append(i)
                yield b"x" * 10
        with pytest.raises(PayloadTooLargeException):
            list(_svc().counting_stream(source(), 35))
        assert seen == [0, 1, 2, 3]  # the fourth chunk crossed 35; the rest was never read
        assert b"".join(_svc().counting_stream([b"x" * 10] * 3, 30)) == b"x" * 30

    def test_the_async_counting_stream_does_the_same(self):
        """
        @tc -
        @story US-SEC01-011
        """
        async def source(n):
            for _ in range(n):
                yield b"x" * 10

        async def run(n, cap):
            return [c async for c in _svc().acounting_stream(source(n), cap)]
        assert len(asyncio.run(run(3, 30))) == 3
        with pytest.raises(PayloadTooLargeException):
            asyncio.run(run(4, 30))

    def test_a_compressed_body_is_inflated_up_to_the_cap(self):
        """
        @tc -
        @story US-SEC01-011
        """
        data = b"hello world " * 100
        for packed in (gzip.compress(data), zlib.compress(data)):
            assert _svc().cap_decompressed([packed[:10], packed[10:]], len(data)) == data

    def test_a_decompression_bomb_is_refused_without_inflating_it(self):
        """
        @tc -
        @story US-SEC01-011
        In plain words: 50 MB of zeros packs to about 50 KB; with a cap of 1 MB it stops at 413.
        """
        bomb = gzip.compress(b"\x00" * (50 * 1024 * 1024))
        assert len(bomb) < 100 * 1024
        with pytest.raises(PayloadTooLargeException):
            _svc().cap_decompressed([bomb], 1024 * 1024)

    @pytest.mark.parametrize("data", [b"not compressed at all", gzip.compress(b"abc")[:-6], b"\x1f\x8b\x08\x00garbage"])
    def test_damaged_or_cut_data_is_a_400(self, data):
        """
        @tc -
        @story US-SEC01-011
        """
        with pytest.raises(InvalidRequestException):
            _svc().cap_decompressed([data], 1000)

    @pytest.mark.parametrize(("limit", "held"), [(None, 50), (1, 1), (100, 100), (101, 100), (10**9, 100)])
    def test_the_page_size_is_held_to_the_setting(self, limit, held):
        """
        @tc -
        @story US-SEC01-011
        """
        assert _svc().cap_page_size(limit) == held

    def test_the_cap_follows_the_setting(self):
        """
        @tc -
        @story US-SEC01-011
        """
        assert _svc(max_page_size=20).cap_page_size(50) == 20 and _svc(max_page_size=20).cap_page_size(None) == 20

    @pytest.mark.parametrize("limit", [0, -1, "10", 1.5, True, [], {}])
    def test_a_page_size_that_is_not_a_whole_number_from_one_is_a_400(self, limit):
        """
        @tc -
        @story US-SEC01-011
        """
        with pytest.raises(InvalidRequestException):
            _svc().cap_page_size(limit)

    @pytest.mark.parametrize("cap", [-1, 1.5, "10", True, None])
    def test_a_bad_cap_is_a_programming_error(self, cap):
        """
        @tc -
        @story US-SEC01-011
        """
        with pytest.raises(ValueError):
            _svc().check_content_length("1", cap)
