"""
@file     libs/accounts/policies/test_session_time_policy.py
@module   Session and credentials
@description
  Tests of SessionTimePolicy.
  In plain words: checks the three limits at, before and after the edge.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/policies/test_session_time_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-015
@subtask  ST-SEC01-015-BE-01
"""
from datetime import UTC, datetime, timedelta, timezone

import pytest

from libs.accounts.policies.session_time_policy import SessionTimePolicy

T0 = datetime(2026, 6, 1, 10, 0, tzinfo=UTC)


class TestSessionTimePolicy:
    """
    @class TestSessionTimePolicy
    @story US-SEC01-015
    @subtask ST-SEC01-015-BE-01
    In plain words: the tests of this piece.
    """

    def test_idle_limit_is_fifteen_minutes(self):
        """
        @tc -
        @story US-SEC01-015
        In plain words: a session quiet for 15 minutes is alive; one second more and it is expired.
        """
        policy = SessionTimePolicy()
        assert not policy.is_idle_expired(T0 + timedelta(minutes=15), T0)
        assert policy.is_idle_expired(T0 + timedelta(minutes=15, seconds=1), T0)

    def test_access_limit_is_fifteen_minutes(self):
        """
        @tc -
        @story US-SEC01-015
        In plain words: an access value older than 15 minutes is expired.
        """
        policy = SessionTimePolicy()
        assert not policy.is_access_expired(T0 + timedelta(minutes=14), T0)
        assert policy.is_access_expired(T0 + timedelta(minutes=16), T0)

    def test_refresh_limit_is_eight_hours(self):
        """
        @tc -
        @story US-SEC01-015
        In plain words: a refresh value is refused after 8 hours since sign-in.
        """
        policy = SessionTimePolicy()
        assert not policy.is_refresh_expired(T0 + timedelta(hours=8), T0)
        assert policy.is_refresh_expired(T0 + timedelta(hours=8, seconds=1), T0)

    def test_local_time_late_evening_compares_by_instant(self):
        """
        @tc -
        @story US-SEC01-015
        In plain words: with the clock at 23:00 local time (UTC+5:30) the answer still follows real elapsed time.
        """
        local = timezone(timedelta(hours=5, minutes=30))
        started = datetime(2026, 6, 1, 23, 0, tzinfo=local)
        now = datetime(2026, 6, 1, 17, 30, tzinfo=UTC) + timedelta(hours=7)
        assert not SessionTimePolicy().is_refresh_expired(now, started)
        assert SessionTimePolicy().is_refresh_expired(now + timedelta(hours=2), started)

    def test_missing_moment_is_expired_and_naive_is_refused(self):
        """
        @tc -
        @story US-SEC01-015
        In plain words: no value means expired (fail closed); a time without timezone is refused.
        """
        policy = SessionTimePolicy()
        assert policy.is_idle_expired(T0, None)
        with pytest.raises(ValueError):
            policy.is_idle_expired(T0, datetime(2026, 6, 1, 10, 0))

    def test_limits_can_be_set(self):
        """
        @tc -
        @story US-SEC01-015
        In plain words: the numbers come from settings, so other limits are honoured.
        """
        policy = SessionTimePolicy(idle_minutes=5, access_minutes=5, refresh_hours=1)
        assert policy.is_idle_expired(T0 + timedelta(minutes=6), T0)
        assert policy.is_refresh_expired(T0 + timedelta(hours=2), T0)
