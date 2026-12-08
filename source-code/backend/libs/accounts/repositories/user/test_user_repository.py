"""
@file     libs/accounts/repositories/user/test_user_repository.py
@module   Session and credentials
@description
  Tests of AdminUserModel and the account repository.
  In plain words: the table has no plain password column, the contract cannot be built by itself, and the queries use bound values.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/repositories/user/test_user_repository.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-02
"""
import asyncio
import uuid
from datetime import UTC, datetime

import pytest

from libs.accounts.models.admin_user_model import AdminUserModel
from libs.accounts.repositories.session_fakes import FakeAsyncSession
from libs.accounts.repositories.user import UserDatabaseRepository, UserRepository

UID = uuid.UUID("11111111-1111-1111-1111-111111111111")
NOW = datetime(2026, 6, 1, 10, 0, tzinfo=UTC)


class TestUserRepository:
    """
    @class TestUserRepository
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-02
    In plain words: the tests of this piece.
    """

    def test_model_columns_hold_a_hash_never_a_password(self):
        """
        @tc -
        @story US-SEC01-014
        In plain words: the table keeps a password hash, a lock counter and a role; no plain password column.
        """
        cols = set(AdminUserModel.__table__.columns.keys())
        assert {"password_hash", "failed_count", "locked_at", "role_code", "tenant_id", "username"} <= cols
        assert "password" not in cols
        assert AdminUserModel.__table__.columns["tenant_id"].nullable is True
        assert AdminUserModel.__table__.columns["username"].unique is True

    def test_contract_is_abstract(self):
        """
        @tc -
        @story US-SEC01-014
        In plain words: the contract cannot be used without a database class behind it.
        """
        with pytest.raises(TypeError):
            UserRepository()

    def test_username_lookup_uses_bound_value_even_for_hostile_text(self):
        """
        @tc -
        @story US-SEC01-014
        In plain words: a quote in the user name stays plain text in a bound parameter.
        """
        session = FakeAsyncSession(value=None)
        hostile = "x' OR '1'='1"
        assert asyncio.run(UserDatabaseRepository(session).get_by_username(hostile)) is None
        assert hostile.lower() not in session.last_sql().lower()
        assert hostile.lower() in session.last_params().values()

    def test_save_failure_is_one_update_that_counts_and_locks(self):
        """
        @tc -
        @story US-SEC01-014
        In plain words: a failed sign-in is counted by the database in one statement, with the lock rule inside it.
        """
        session = FakeAsyncSession(value="row")
        assert asyncio.run(UserDatabaseRepository(session).save_failure(UID, NOW, 5)) == "row"
        sql = session.last_sql().lower()
        assert sql.startswith("update admin_users") and "failed_count + " in sql and "case" in sql
        assert 5 in session.last_params().values()

    def test_reset_and_set_role_update_one_user(self):
        """
        @tc -
        @story US-SEC01-014
        In plain words: reset clears count and lock; set_role changes the role of that user only.
        """
        session = FakeAsyncSession()
        repo = UserDatabaseRepository(session)
        asyncio.run(repo.reset_failures(UID))
        assert "failed_count" in session.last_sql() and "locked_at" in session.last_sql()
        asyncio.run(repo.set_role(UID, "viewer"))
        assert "role_code" in session.last_sql() and "WHERE admin_users.id" in session.last_sql()
        assert "viewer" in session.last_params().values()

    def test_set_password_stores_the_hash_and_the_time_for_that_user_only(self):
        """
        @tc -
        @story US-SEC01-014
        In plain words: a new password is one update of the hash and the change time of one user; a hostile hash text stays a bound value.
        """
        session = FakeAsyncSession()
        hostile = "x'; DROP TABLE admin_users; --"
        asyncio.run(UserDatabaseRepository(session).set_password(UID, hostile, NOW))
        sql = session.last_sql().lower()
        assert sql.startswith("update admin_users set") and "password_hash" in sql and "password_changed_at" in sql
        assert "where admin_users.id" in sql and "drop table" not in sql
        assert hostile in session.last_params().values() and NOW in session.last_params().values()

    def test_setting_the_password_accepts_an_invitation(self):
        """
        @tc -
        @story US-SEC01-014
        In plain words: one update sets the hash and turns an invited account active; any other state is kept (found by the whole-stack journey).
        """
        session = FakeAsyncSession(value=None)
        asyncio.run(UserDatabaseRepository(session).set_password(UID, "$argon2id$x", NOW))
        sql = session.last_sql().lower()
        assert "case when" in sql and "'invited'" in sql or "invited" in str(session.last_params().values()).lower()
