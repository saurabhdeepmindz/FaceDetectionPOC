"""
@file     libs/common/services/test_clock_service.py
@module   Time
@description
  Tests of ClockService and FakeClock.
  In plain words: the clock gives UTC, adds days without local-time slips, and the fake clock moves by hand.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/test_clock_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014, US-SEC01-015, US-SEC01-018, US-SEC01-019
@subtask  ST-SEC01-014-BE-01
"""
from datetime import UTC, datetime, timedelta, timezone

import pytest

from libs.common.services.clock_fakes import FakeClock
from libs.common.services.clock_service import ClockService


class TestClockService:
    """
    @class TestClockService
    @story US-SEC01-014, US-SEC01-015, US-SEC01-018, US-SEC01-019
    @subtask ST-SEC01-014-BE-01
    In plain words: the tests of this piece.
    """

    def test_now_utc_is_aware_utc_and_close_to_real_time(self):
        """
        @tc -
        @story US-SEC01-014
        In plain words: now is a UTC moment with a timezone.
        """
        now = ClockService().now_utc()
        assert now.utcoffset() == timedelta(0)
        assert abs(datetime.now(UTC) - now) < timedelta(seconds=5)

    def test_add_days_late_evening_local_time(self):
        """
        @tc -
        @story US-SEC01-014
        In plain words: a moment at 23:00 local time (UTC+5:30) plus 7 days lands on the right UTC moment.
        """
        local = datetime(2026, 3, 1, 23, 0, tzinfo=timezone(timedelta(hours=5, minutes=30)))
        result = ClockService().add_days(local, 7)
        assert result == datetime(2026, 3, 8, 17, 30, tzinfo=UTC)
        assert result.utcoffset() == timedelta(0)

    def test_add_days_refuses_naive_moment_and_bad_count(self):
        """
        @tc -
        @story US-SEC01-014
        In plain words: a moment without timezone is refused (ValueError); a non-whole day count is refused (TypeError).
        """
        with pytest.raises(ValueError):
            ClockService().add_days(datetime(2026, 1, 1), 1)
        with pytest.raises(TypeError):
            ClockService().add_days(datetime(2026, 1, 1, tzinfo=UTC), 1.5)

    def test_fake_clock_stands_still_and_advances(self):
        """
        @tc -
        @story US-SEC01-015
        In plain words: the fake clock gives the same time until told to move, and add_days works on it.
        """
        clock = FakeClock(datetime(2026, 5, 1, 0, 0, tzinfo=UTC))
        assert clock.now_utc() == clock.now_utc()
        clock.advance(days=1, minutes=30)
        assert clock.now_utc() == datetime(2026, 5, 2, 0, 30, tzinfo=UTC)
        assert clock.add_days(clock.now_utc(), 7).day == 9
        with pytest.raises(ValueError):
            FakeClock(datetime(2026, 5, 1))
