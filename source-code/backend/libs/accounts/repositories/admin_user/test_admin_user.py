"""
@file     libs/accounts/repositories/admin_user/test_admin_user.py
@module   Access control
@description  Tests of the sign-in account store with a fake session.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-08
"""
import asyncio
import uuid
from datetime import UTC, datetime

import pytest

from libs.accounts.repositories.admin_user import AdminUserDatabaseRepository, AdminUserRepository
from libs.accounts.repositories.session_fakes import FakeAsyncSession

UID = uuid.uuid4()


class TestAdminUserRepository:
    def test_contract_is_abstract(self):
        """@tc TC-LGN01-001-P01"""
        with pytest.raises(TypeError):
            AdminUserRepository()

    def test_username_with_quotes_stays_a_bound_value(self):
        """@tc TC-LGN01-001-P01"""
        s = FakeAsyncSession(value=None)
        hostile = "x' OR '1'='1"
        assert asyncio.run(AdminUserDatabaseRepository(s).get_by_username(hostile)) is None
        assert hostile.lower() not in s.last_sql().lower() and hostile.lower() in s.last_params().values()

    def test_one_failed_attempt_is_one_counted_write(self):
        """@tc TC-LGN01-001-J01"""
        s = FakeAsyncSession(value=3)
        assert asyncio.run(AdminUserDatabaseRepository(s).bump_failed_attempts(UID)) == 3
        assert "failed_count + " in s.last_sql() and "UPDATE" in s.last_sql()

    def test_lock_and_clear_are_single_writes(self):
        """@tc TC-LGN01-001-J01"""
        s = FakeAsyncSession()
        repo = AdminUserDatabaseRepository(s)
        asyncio.run(repo.set_locked(UID, datetime.now(UTC)))
        assert s.last_params()["status"] == "locked" and s.last_params()["locked_at"] is not None
        asyncio.run(repo.clear_attempts(UID))
        assert s.last_params()["status"] == "active" and s.last_params()["failed_count"] == 0 and s.last_params()["locked_at"] is None
