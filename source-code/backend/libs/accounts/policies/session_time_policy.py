"""
@file     libs/accounts/policies/session_time_policy.py
@module   Session and credentials
@description
  Time limits of an administrator session: idle 15 minutes, access value 15 minutes, refresh value 8 hours.
  In plain words: says whether a session has been quiet too long, or its access or refresh value is too old.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/policies/session_time_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-015
@subtask  ST-SEC01-015-BE-01
"""
from datetime import datetime, timedelta


class SessionTimePolicy:
    """
    @class SessionTimePolicy
    @story US-SEC01-015
    @subtask ST-SEC01-015-BE-01
    In plain words: 15 min idle, 15 min access value, 8 h refresh value.
    @dependencies none
    Class RTM: US-SEC01-015 | ST-SEC01-015-BE-01 | no contract
    """

    def __init__(self, idle_minutes: int = 15, access_minutes: int = 15, refresh_hours: int = 8) -> None:
        self._idle = timedelta(minutes=idle_minutes)
        self._access = timedelta(minutes=access_minutes)
        self._refresh = timedelta(hours=refresh_hours)

    def is_idle_expired(self, now: datetime, last_seen: datetime | None) -> bool:
        """
        @method SessionTimePolicy.is_idle_expired
        @story US-SEC01-015
        True when more than the idle limit has passed since `last_seen`; a missing value counts as expired.
        """
        return self._older_than(now, last_seen, self._idle)

    def is_access_expired(self, now: datetime, issued: datetime | None) -> bool:
        """
        @method SessionTimePolicy.is_access_expired
        @story US-SEC01-015
        True when the access value is older than its limit; a missing value counts as expired.
        """
        return self._older_than(now, issued, self._access)

    def is_refresh_expired(self, now: datetime, started: datetime | None) -> bool:
        """
        @method SessionTimePolicy.is_refresh_expired
        @story US-SEC01-015
        True when more than the refresh limit has passed since sign-in; a missing value counts as expired.
        """
        return self._older_than(now, started, self._refresh)

    @staticmethod
    def _older_than(now: datetime, moment: datetime | None, limit: timedelta) -> bool:
        if moment is None:
            return True
        if now.tzinfo is None or moment.tzinfo is None:
            raise ValueError("moments must carry a timezone")
        return now - moment > limit
