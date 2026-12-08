"""
@file     libs/common/services/clock_service.py
@module   Time
@description
  One source of time in UTC for the whole back end.
  In plain words: asks the clock for now in UTC and adds whole days; tests swap in a clock they can move.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/clock_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014, US-SEC01-015, US-SEC01-018, US-SEC01-019
@subtask  ST-SEC01-014-BE-01
"""
from datetime import UTC, datetime, timedelta


class ClockService:
    """
    @class ClockService
    @story US-SEC01-014, US-SEC01-015, US-SEC01-018, US-SEC01-019
    @subtask ST-SEC01-014-BE-01
    In plain words: for clock tests, see `FakeClock` in `clock_fakes.py`.
    @dependencies none
    Class RTM: US-SEC01-014, US-SEC01-015, US-SEC01-018, US-SEC01-019 | ST-SEC01-014-BE-01 | no contract
    """

    def now_utc(self) -> datetime:
        """
        @method ClockService.now_utc
        @story US-SEC01-014, US-SEC01-015, US-SEC01-018, US-SEC01-019
        Returns the current time as a timezone-aware UTC datetime.
        """
        return datetime.now(UTC)

    def add_days(self, moment: datetime, n: int) -> datetime:
        """
        @method ClockService.add_days
        @story US-SEC01-014, US-SEC01-015, US-SEC01-018, US-SEC01-019
        Returns `moment` plus `n` whole days in UTC; a naive moment is refused so local time never slips in.
        """
        if moment.tzinfo is None or moment.utcoffset() is None:
            raise ValueError("moment must carry a timezone")
        if isinstance(n, bool) or not isinstance(n, int):
            raise TypeError("n must be a whole number of days")
        return moment.astimezone(UTC) + timedelta(days=n)
