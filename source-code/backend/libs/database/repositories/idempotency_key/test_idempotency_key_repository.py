"""
@file     libs/database/repositories/idempotency_key/test_idempotency_key_repository.py
@module   Input handling
@description
  Tests of the idempotency key model and repository (statements checked, no database).
  In plain words: a key is read and written with its tenant, an insert never overwrites, and the table holds hashes only.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/database/repositories/idempotency_key/test_idempotency_key_repository.py
@lld-synced v0.1
@status   built
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-02
"""
import asyncio
import uuid
from datetime import UTC, datetime

import pytest

from libs.database.models.idempotency_key_model import IdempotencyKeyModel
from libs.database.repositories.idempotency_key import (
    IdempotencyKeyDatabaseRepository,
    IdempotencyKeyRepository,
)

TENANT = uuid.UUID("11111111-1111-1111-1111-111111111111")
NOW = datetime(2026, 6, 1, 10, 0, tzinfo=UTC)


class _Result:
    def __init__(self, value, rowcount):
        self._value, self.rowcount = value, rowcount

    def scalar_one_or_none(self):
        return self._value


class _Session:
    """Records each statement; returns the answer the test set."""

    def __init__(self, value=None, rowcount=1):
        self.value, self.rowcount, self.statements = value, rowcount, []

    async def execute(self, stmt):
        self.statements.append(stmt)
        return _Result(self.value, self.rowcount)

    def sql(self):
        from sqlalchemy.dialects import postgresql

        return str(self.statements[-1].compile(dialect=postgresql.dialect()))

    def params(self):
        from sqlalchemy.dialects import postgresql

        return self.statements[-1].compile(dialect=postgresql.dialect()).params


class TestIdempotencyKeyRepository:
    """
    @class TestIdempotencyKeyRepository
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-02
    In plain words: the tests of this piece (supporting, no TC id).
    """

    def test_table_has_the_agreed_columns_and_one_key_per_tenant(self):
        """
        @tc -
        @story US-SEC01-010
        In plain words: unique (tenant, key); a hash of the body and the result, never the body itself.
        """
        table = IdempotencyKeyModel.__table__
        assert {"tenant_id", "key", "request_hash", "response_json", "status", "expires_at"} <= set(table.columns.keys())
        assert not {"request_body", "body", "payload"} & set(table.columns.keys())
        uniques = [sorted(c.name for c in u.columns) for u in table.constraints if u.__class__.__name__ == "UniqueConstraint"]
        assert ["key", "tenant_id"] in uniques

    def test_contract_is_abstract(self):
        """
        @tc -
        @story US-SEC01-010
        """
        with pytest.raises(TypeError):
            IdempotencyKeyRepository()  # type: ignore[abstract]

    def test_get_filters_by_tenant_and_key_with_bound_values(self):
        """
        @tc -
        @story US-SEC01-010
        In plain words: another tenant's key is never returned, and the key is a bound value.
        """
        session = _Session(value=None)
        assert asyncio.run(IdempotencyKeyDatabaseRepository(session).get(TENANT, "key-1")) is None
        assert "tenant_id" in session.sql() and "key-1" not in session.sql()
        assert "key-1" in session.params().values()

    def test_insert_is_do_nothing_on_conflict_and_reports_whether_it_stored(self):
        """
        @tc -
        @story US-SEC01-010
        In plain words: the second insert of the same key changes nothing and returns False.
        """
        session = _Session(value=TENANT)
        repo = IdempotencyKeyDatabaseRepository(session)
        assert asyncio.run(repo.insert_if_absent(TENANT, "k", "h" * 64, NOW)) is True
        assert "ON CONFLICT" in session.sql() and "DO NOTHING" in session.sql() and "RETURNING" in session.sql()
        session.value = None
        assert asyncio.run(repo.insert_if_absent(TENANT, "k", "h" * 64, NOW)) is False

    def test_finish_acts_only_on_an_in_progress_row_of_the_tenant(self):
        """
        @tc -
        @story US-SEC01-010
        """
        session = _Session(rowcount=1)
        repo = IdempotencyKeyDatabaseRepository(session)
        assert asyncio.run(repo.finish(TENANT, "k", {"ok": True})) is True
        sql = session.sql()
        assert "UPDATE idempotency_keys" in sql and "tenant_id" in sql and "status" in sql
        assert session.params()["status_1"] == "in_progress" and session.params()["status"] == "done"
        session.rowcount = 0
        assert asyncio.run(repo.finish(TENANT, "k", {"ok": True})) is False

    def test_release_frees_only_an_in_progress_key(self):
        """
        @tc -
        @story US-SEC01-010
        In plain words: a failed action frees its key; a finished result is kept.
        """
        session = _Session(rowcount=1)
        assert asyncio.run(IdempotencyKeyDatabaseRepository(session).release(TENANT, "k")) is True
        assert "DELETE FROM idempotency_keys" in session.sql()
        assert "in_progress" in session.params().values()

    def test_purge_deletes_rows_expired_before_the_time(self):
        """
        @tc -
        @story US-SEC01-010
        """
        session = _Session(rowcount=7)
        assert asyncio.run(IdempotencyKeyDatabaseRepository(session).purge_expired(NOW)) == 7
        assert "expires_at <" in session.sql()
