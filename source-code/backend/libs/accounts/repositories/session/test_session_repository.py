"""
@file     libs/accounts/repositories/session/test_session_repository.py
@module   Session and credentials
@description
  Tests of AdminSessionModel and the session repository.
  In plain words: the table keeps hashes only; rotate keeps the old refresh hash; revoked sessions are not touched.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/repositories/session/test_session_repository.py
@lld-synced v0.1
@status   built
@story    US-SEC01-015
@subtask  ST-SEC01-015-BE-02
"""
import asyncio
import uuid
from datetime import UTC, datetime

import pytest

from libs.accounts.models.admin_session_model import AdminSessionModel
from libs.accounts.repositories.session import SessionDatabaseRepository, SessionRepository
from libs.accounts.repositories.session_fakes import FakeAsyncSession

SID = uuid.UUID("22222222-2222-2222-2222-222222222222")
NOW = datetime(2026, 6, 1, 10, 0, tzinfo=UTC)


class TestSessionRepository:
    """
    @class TestSessionRepository
    @story US-SEC01-015
    @subtask ST-SEC01-015-BE-02
    In plain words: the tests of this piece.
    """

    def test_model_holds_hashes_and_times_only(self):
        """
        @tc -
        @story US-SEC01-015
        In plain words: no column can hold a raw access or refresh value.
        """
        cols = set(AdminSessionModel.__table__.columns.keys())
        assert {"access_hash", "refresh_hash", "previous_refresh_hash", "idle_expires_at",
                "access_expires_at", "refresh_expires_at", "revoked_at"} <= cols
        assert not {"access", "refresh", "access_token", "refresh_token", "token"} & cols

    def test_contract_is_abstract(self):
        """
        @tc -
        @story US-SEC01-015
        In plain words: the contract cannot be used by itself.
        """
        with pytest.raises(TypeError):
            SessionRepository()

    def test_lookups_use_bound_hashes(self):
        """
        @tc -
        @story US-SEC01-015
        In plain words: both lookups pass the hash as a bound value; the refresh lookup also sees the previous hash.
        """
        session = FakeAsyncSession(value=None)
        repo = SessionDatabaseRepository(session)
        assert asyncio.run(repo.get_by_access_hash("a" * 64)) is None
        assert "a" * 64 not in session.last_sql()
        asyncio.run(repo.get_by_refresh_hash("b" * 64))
        assert "previous_refresh_hash" in session.last_sql()

    def test_insert_adds_and_flushes(self):
        """
        @tc -
        @story US-SEC01-015
        In plain words: a new session is added to the unit of work and flushed.
        """
        session = FakeAsyncSession()
        row = AdminSessionModel(user_id=SID, access_hash="a" * 64, refresh_hash="b" * 64)
        assert asyncio.run(SessionDatabaseRepository(session).insert(row)) is row
        assert session.added == [row] and session.flushed

    def test_rotate_keeps_previous_hash_and_skips_revoked(self):
        """
        @tc -
        @story US-SEC01-015
        In plain words: rotate moves the old refresh hash to previous and only acts on a live session.
        """
        session = FakeAsyncSession(rowcount=1)
        repo = SessionDatabaseRepository(session)
        assert asyncio.run(repo.rotate(SID, "c" * 64, "d" * 64, NOW)) is True
        sql = session.last_sql()
        assert "previous_refresh_hash=admin_sessions.refresh_hash" in sql.replace(" ", "") or "previous_refresh_hash = admin_sessions.refresh_hash" in sql
        assert "revoked_at IS NULL" in sql
        session.rowcount = 0
        assert asyncio.run(repo.rotate(SID, "c" * 64, "d" * 64, NOW)) is False

    def test_revoke_keeps_first_time_and_touch_ignores_revoked(self):
        """
        @tc -
        @story US-SEC01-015
        In plain words: revoke never moves an earlier revoke time; touch does nothing to a revoked session.
        """
        session = FakeAsyncSession()
        repo = SessionDatabaseRepository(session)
        asyncio.run(repo.revoke(SID, NOW))
        assert "coalesce" in session.last_sql().lower()
        asyncio.run(repo.touch(SID, NOW, NOW))
        assert "revoked_at IS NULL" in session.last_sql()
