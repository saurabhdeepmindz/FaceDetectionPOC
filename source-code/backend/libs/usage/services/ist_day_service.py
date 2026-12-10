"""
@file     libs/usage/services/ist_day_service.py
@module   Tenant usage
@description
  IstDayService.
  In plain words: the one rule that says which day a check belongs to: the Indian Standard Time day (UTC plus 5 hours 30 minutes); the metering, the tenant page and the platform report all use it.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-08
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN08-001
@subtask  ST-TEN08-001-BE-02
@contract C-TEN08-01
"""
from datetime import UTC, date, datetime, timedelta, timezone

IST = timezone(timedelta(hours=5, minutes=30))


class IstDayService:
    """
    @class IstDayService
    @story US-TEN08-001
    @subtask ST-TEN08-001-BE-02
    In plain words: `day_of(moment)` is the IST calendar day of a moment; `month_start(day)` its first day.
    @dependencies none
    Class RTM: US-TEN08-001 | ST-TEN08-001-BE-02 | no contract
    """

    @staticmethod
    def day_of(moment: datetime) -> date:
        if moment.tzinfo is None:
            moment = moment.replace(tzinfo=UTC)
        return moment.astimezone(IST).date()

    @staticmethod
    def month_start(day: date) -> date:
        return day.replace(day=1)

    @staticmethod
    def month_end(day: date) -> date:
        first = day.replace(day=1)
        return (first.replace(year=first.year + 1, month=1) if first.month == 12 else first.replace(month=first.month + 1)) - timedelta(days=1)
