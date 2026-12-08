"""
@file     libs/accounts/services/test_session_service.py
@module   Session and credentials
@description
  Unit tests of SessionService over an in-memory session store.
  In plain words: idle and old sessions are refused, refresh values rotate, sign-out ends the session.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/test_session_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-015, US-SEC01-001
@subtask  ST-SEC01-015-BE-03
"""
import asyncio
import hashlib
import uuid
from datetime import timedelta

import pytest

from libs.accounts.policies.session_time_policy import SessionTimePolicy
from libs.accounts.repositories.session.contract import SessionRepository
from libs.accounts.services.session_service import SessionService
from libs.common import FakeClock, SecureTokenService, UnauthorizedException

USER = uuid.UUID("11111111-1111-1111-1111-111111111111")


class MemorySessions(SessionRepository):
    def __init__(self):
        self.rows = {}

    async def get_by_access_hash(self, access_hash):
        return next((r for r in self.rows.values() if r.access_hash == access_hash), None)

    async def get_by_refresh_hash(self, refresh_hash):
        return next((r for r in self.rows.values()
                     if refresh_hash in (r.refresh_hash, r.previous_refresh_hash)), None)

    async def insert(self, session):
        session.id = session.id or uuid.uuid4()
        self.rows[session.id] = session
        return session

    async def rotate(self, session_id, access_hash, refresh_hash, access_expires_at):
        row = self.rows.get(session_id)
        if row is None or row.revoked_at is not None:
            return False
        row.previous_refresh_hash, row.refresh_hash = row.refresh_hash, refresh_hash
        row.access_hash, row.access_expires_at = access_hash, access_expires_at
        return True

    async def revoke(self, session_id, now):
        row = self.rows[session_id]
        row.revoked_at = row.revoked_at or now

    async def touch(self, session_id, now, idle_expires_at):
        row = self.rows[session_id]
        if row.revoked_at is None:
            row.last_seen_at, row.idle_expires_at = now, idle_expires_at


def _build():
    clock, repo = FakeClock(), MemorySessions()
    return SessionService(repo, SecureTokenService(), SessionTimePolicy(), clock), repo, clock


def _run(coro):
    return asyncio.run(coro)


class TestSessionService:
    """
    @class TestSessionService
    @story US-SEC01-015, US-SEC01-001
    @subtask ST-SEC01-015-BE-03
    In plain words: the tests of this piece.
    """

    @pytest.mark.security
    def test_tc_sec01_015_s01(self):
        """
        @tc TC-SEC01-015-S01
        @story US-SEC01-015, US-SEC01-001
        @ac AC-SEC01-015-01
        In plain words: idle for over 15 minutes, an access value over 15 minutes old, or a signed-out session is refused.
        """
        svc, _, clock = _build()
        made = _run(svc.create(USER, "browser"))
        clock.advance(minutes=16)
        with pytest.raises(UnauthorizedException):
            _run(svc.validate(made["access"]))
        fresh = _run(svc.create(USER, "browser"))
        _run(svc.revoke(fresh["session_id"]))
        with pytest.raises(UnauthorizedException):
            _run(svc.validate(fresh["access"]))

    def test_access_older_than_15_minutes_refused_even_when_active(self):
        """
        @tc -
        @story US-SEC01-015
        In plain words: steady use does not keep an access value alive past 15 minutes.
        """
        svc, _, clock = _build()
        made = _run(svc.create(USER, "browser"))
        for _ in range(3):
            clock.advance(minutes=6)
            try:
                _run(svc.validate(made["access"]))
            except UnauthorizedException:
                break
        with pytest.raises(UnauthorizedException):
            _run(svc.validate(made["access"]))

    def test_create_stores_hashes_only_and_new_values_each_time(self):
        """
        @tc -
        @story US-SEC01-015
        In plain words: the store never holds the raw values; each sign-in gets new ones.
        """
        svc, repo, _ = _build()
        one, two = _run(svc.create(USER, "b")), _run(svc.create(USER, "b"))
        assert one["access"] != two["access"] and one["refresh"] != two["refresh"]
        row = repo.rows[one["session_id"]]
        assert row.access_hash == hashlib.sha256(one["access"].encode()).hexdigest()
        assert one["access"] not in (row.access_hash, row.refresh_hash)
        assert row.refresh_expires_at - row.created_at == timedelta(hours=8)

    def test_validate_updates_last_seen(self):
        """
        @tc -
        @story US-SEC01-015
        In plain words: a good call moves the idle limit forward.
        """
        svc, repo, clock = _build()
        made = _run(svc.create(USER, "b"))
        clock.advance(minutes=10)
        row = _run(svc.validate(made["access"]))
        assert row.last_seen_at == clock.now_utc()
        assert repo.rows[made["session_id"]].idle_expires_at > made_idle(clock)

    def test_unknown_access_value_refused(self):
        """
        @tc -
        @story US-SEC01-015
        In plain words: a value nobody issued is refused.
        """
        svc, _, _ = _build()
        with pytest.raises(UnauthorizedException):
            _run(svc.validate("not-a-real-value"))

    def test_rotate_replaces_values_and_old_refresh_reuse_ends_session(self):
        """
        @tc -
        @story US-SEC01-015
        In plain words: each refresh value works once; using the old one again ends the whole session.
        """
        svc, repo, clock = _build()
        made = _run(svc.create(USER, "b"))
        clock.advance(minutes=20)
        new = _run(svc.rotate(made["refresh"]))
        assert new["refresh"] != made["refresh"] and new["access"] != made["access"]
        assert _run(svc.validate(new["access"])) is not None
        with pytest.raises(UnauthorizedException):
            _run(svc.rotate(made["refresh"]))
        assert repo.rows[made["session_id"]].revoked_at is not None
        with pytest.raises(UnauthorizedException):
            _run(svc.validate(new["access"]))
        with pytest.raises(UnauthorizedException):
            _run(svc.rotate(new["refresh"]))

    def test_rotate_refused_after_8_hours(self):
        """
        @tc -
        @story US-SEC01-015
        In plain words: a refresh value older than 8 hours since sign-in no longer works.
        """
        svc, _, clock = _build()
        made = _run(svc.create(USER, "b"))
        clock.advance(hours=8, minutes=1)
        with pytest.raises(UnauthorizedException):
            _run(svc.rotate(made["refresh"]))

    def test_unknown_refresh_refused(self):
        """
        @tc -
        @story US-SEC01-015
        In plain words: a refresh value nobody issued is refused.
        """
        svc, _, _ = _build()
        with pytest.raises(UnauthorizedException):
            _run(svc.rotate("nothing"))


def made_idle(clock):
    return clock.now_utc() - timedelta(minutes=10) + timedelta(minutes=15)
