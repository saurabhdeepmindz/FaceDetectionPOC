"""
@file     tests/security/helpers/fake_clock.py
@module   Security test set
@description
  A clock the tests move by hand.
  In plain words: lets a security test jump forward in time (for lock, session and breaker tests)
  without waiting.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/conftest.py
@lld-synced v0.1
@status   built
@story    US-SEC01-028
@subtask  ST-SEC01-028-IN-01
"""
from datetime import UTC, datetime, timedelta


class FakeClock:
    """
    @class FakeClock
    @story US-SEC01-028
    @subtask ST-SEC01-028-IN-01
    In plain words: a clock that only moves when the test says so.
    @dependencies none
    Class RTM: US-SEC01-028 | ST-SEC01-028-IN-01 | no contract
    """

    def __init__(self, start: datetime | None = None) -> None:
        self._now = start or datetime(2026, 1, 1, 12, 0, tzinfo=UTC)

    def now_utc(self) -> datetime:
        return self._now

    def monotonic(self) -> float:
        return self._now.timestamp()

    def advance(self, seconds: float = 0.0, days: float = 0.0) -> datetime:
        self._now += timedelta(seconds=seconds, days=days)
        return self._now
