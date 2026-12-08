"""
@file     libs/accounts/repositories/admin_session/test_admin_session.py
@module   Access control
@description  Tests of the sign-in session store with a fake session.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-09
"""
import asyncio
import uuid
from datetime import UTC, datetime, timedelta

import pytest

from libs.accounts.models.admin_session_model import AdminSessionModel
from libs.accounts.repositories.admin_session import AdminSessionDatabaseRepository, AdminSessionRepository
from libs.accounts.repositories.session_fakes import FakeAsyncSession

UID, SID = uuid.uuid4(), uuid.uuid4()
NOW = datetime(2026, 12, 7, 10, 0, tzinfo=UTC)


class TestAdminSessionRepository:
    def test_contract_is_abstract(self):
        """@tc TC-LGN01-002-P01"""
        with pytest.raises(TypeError):
            AdminSessionRepository()

    def test_create_stores_the_session_with_hashes_only(self):
        """@tc TC-LGN01-002-J01"""
        s = FakeAsyncSession()
        row = AdminSessionModel(user_id=UID, access_hash="a" * 64, refresh_hash="b" * 64, idle_expires_at=NOW + timedelta(minutes=30),
                                access_expires_at=NOW + timedelta(minutes=15), refresh_expires_at=NOW + timedelta(hours=12))
        assert asyncio.run(AdminSessionDatabaseRepository(s).create(row)) is row and s.added == [row] and s.flushed
        assert {"access_hash", "refresh_hash"} <= set(AdminSessionModel.__table__.columns.keys()) and "access_token" not in AdminSessionModel.__table__.columns

    def test_end_all_for_user_touches_only_open_sessions_of_that_user(self):
        """@tc TC-LGN01-002-J01"""
        s = FakeAsyncSession(rowcount=3)
        assert asyncio.run(AdminSessionDatabaseRepository(s).end_all_for_user(UID, NOW)) == 3
        sql = s.last_sql()
        assert sql.startswith("UPDATE admin_sessions") and "user_id" in sql and "revoked_at IS NULL" in sql

    def test_find_by_refresh_hash_looks_at_current_and_previous_value(self):
        """@tc TC-LGN01-002-P01"""
        s = FakeAsyncSession(value=None)
        assert asyncio.run(AdminSessionDatabaseRepository(s).find_by_refresh_hash("h" * 64)) is None
        assert "previous_refresh_hash" in s.last_sql()

    def test_rotate_end_and_touch_use_one_write_each(self):
        """@tc TC-LGN01-002-P01"""
        s = FakeAsyncSession(rowcount=1)
        repo = AdminSessionDatabaseRepository(s)
        assert asyncio.run(repo.rotate_refresh(SID, "a" * 64, "c" * 64, NOW)) is True and "previous_refresh_hash" in s.last_sql()
        asyncio.run(repo.mark_ended(SID, NOW))
        assert "revoked_at" in s.last_sql()
        asyncio.run(repo.touch_last_action(SID, NOW, NOW + timedelta(minutes=30)))
        assert "idle_expires_at" in s.last_sql()
