"""
@file     libs/accounts/repositories/password_history/test_password_history_repository.py
@module   Session and credentials
@description
  Tests of the password history model and repository (statements checked, no database).
  In plain words: only hashes are stored, newest first, and the five newest are kept.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/repositories/password_history/test_password_history_repository.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-06
"""
import asyncio
import uuid

import pytest

from libs.accounts.models.password_history_model import PasswordHistoryModel
from libs.accounts.repositories.password_history import (
    PasswordHistoryDatabaseRepository,
    PasswordHistoryRepository,
)

USER = uuid.UUID("22222222-2222-2222-2222-222222222222")


class _Scalars:
    def __init__(self, values):
        self._values = values

    def all(self):
        return list(self._values)


class _Result:
    def __init__(self, values):
        self._values = values

    def scalars(self):
        return _Scalars(self._values)


class _Session:
    def __init__(self, values=()):
        self.values, self.statements, self.added, self.flushed = values, [], [], 0

    async def execute(self, stmt):
        self.statements.append(stmt)
        return _Result(self.values)

    def add(self, obj):
        self.added.append(obj)

    async def flush(self):
        self.flushed += 1

    def sql(self, i=-1):
        from sqlalchemy.dialects import postgresql

        return str(self.statements[i].compile(dialect=postgresql.dialect()))

    def params(self, i=-1):
        from sqlalchemy.dialects import postgresql

        return self.statements[i].compile(dialect=postgresql.dialect()).params


class TestPasswordHistoryRepository:
    """
    @class TestPasswordHistoryRepository
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-06
    In plain words: the tests of this piece (supporting, no TC id).
    """

    def test_table_holds_hashes_only(self):
        """
        @tc -
        @story US-SEC01-014
        """
        cols = set(PasswordHistoryModel.__table__.columns.keys())
        assert {"user_id", "password_hash", "created_at"} <= cols
        assert not {"password", "plain", "secret"} & cols

    def test_contract_is_abstract(self):
        """
        @tc -
        @story US-SEC01-014
        """
        with pytest.raises(TypeError):
            PasswordHistoryRepository()  # type: ignore[abstract]

    def test_last_hashes_are_newest_first_and_limited(self):
        """
        @tc -
        @story US-SEC01-014
        """
        session = _Session(values=["h3", "h2", "h1"])
        out = asyncio.run(PasswordHistoryDatabaseRepository(session).last_hashes(USER, 5))
        assert out == ["h3", "h2", "h1"]
        sql = session.sql()
        assert "ORDER BY password_history.created_at DESC" in sql and "LIMIT" in sql and 5 in session.params().values()

    def test_a_negative_count_gives_no_rows_not_all_rows(self):
        """
        @tc -
        @story US-SEC01-014
        """
        session = _Session()
        asyncio.run(PasswordHistoryDatabaseRepository(session).last_hashes(USER, -1))
        assert 0 in session.params().values()

    def test_add_stores_a_hash_then_prunes_to_the_newest_five_of_that_user(self):
        """
        @tc -
        @story US-SEC01-014
        """
        session = _Session()
        asyncio.run(PasswordHistoryDatabaseRepository(session).add(USER, "$argon2id$x"))
        assert len(session.added) == 1 and session.added[0].password_hash == "$argon2id$x" and session.flushed == 1
        sql = session.sql()
        assert sql.startswith("DELETE FROM password_history") and "NOT IN" in sql and "user_id" in sql
        assert 5 in session.params().values()
