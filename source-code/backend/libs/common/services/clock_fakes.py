"""
@file     libs/common/services/clock_fakes.py
@module   Time
@description
  A clock tests can move by hand.
  In plain words: tells the time you set, and moves only when the test says so.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/clock_fakes.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014, US-SEC01-015, US-SEC01-018, US-SEC01-019
@subtask  ST-SEC01-014-BE-01
"""
from datetime import UTC, datetime, timedelta

from libs.common.services.clock_service import ClockService


class FakeClock(ClockService):
    """
    @class FakeClock
    @story US-SEC01-014, US-SEC01-015, US-SEC01-018, US-SEC01-019
    @subtask ST-SEC01-014-BE-01
    In plain words: a ClockService that stands still until `advance` is called.
    @dependencies ClockService
    Class RTM: US-SEC01-014, US-SEC01-015, US-SEC01-018, US-SEC01-019 | ST-SEC01-014-BE-01 | no contract
    """

    def __init__(self, start: datetime | None = None) -> None:
        self._now = start or datetime(2026, 1, 1, 12, 0, tzinfo=UTC)
        if self._now.tzinfo is None:
            raise ValueError("start must carry a timezone")

    def now_utc(self) -> datetime:
        return self._now.astimezone(UTC)

    def advance(self, days: int = 0, hours: int = 0, minutes: int = 0, seconds: int = 0) -> datetime:
        self._now += timedelta(days=days, hours=hours, minutes=minutes, seconds=seconds)
        return self._now
