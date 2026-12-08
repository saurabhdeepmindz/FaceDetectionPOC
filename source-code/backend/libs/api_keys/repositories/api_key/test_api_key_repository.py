"""
@file     libs/api_keys/repositories/api_key/test_api_key_repository.py
@module   Session and credentials
@description
  Tests of the API key model and repository (statements checked, no database).
  In plain words: a key row holds hashes only, is found by its public id, and a status change names the tenant.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/api_keys/repositories/api_key/test_api_key_repository.py
@lld-synced v0.1
@status   built
@story    US-SEC01-013
@subtask  ST-SEC01-013-BE-02
"""
import asyncio
import uuid
from datetime import UTC, datetime

import pytest

from libs.api_keys.models.api_key_model import ApiKeyModel
from libs.api_keys.repositories.api_key import ApiKeyDatabaseRepository, ApiKeyRepository

TENANT = uuid.UUID("11111111-1111-1111-1111-111111111111")
NOW = datetime(2026, 6, 1, 10, 0, tzinfo=UTC)


class _Result:
    def __init__(self, value, rowcount):
        self._value, self.rowcount = value, rowcount

    def scalar_one_or_none(self):
        return self._value


class _Session:
    def __init__(self, value=None, rowcount=1):
        self.value, self.rowcount, self.statements, self.added, self.flushed = value, rowcount, [], [], False

    async def execute(self, stmt):
        self.statements.append(stmt)
        return _Result(self.value, self.rowcount)

    def add(self, obj):
        self.added.append(obj)

    async def flush(self):
        self.flushed = True

    def sql(self):
        from sqlalchemy.dialects import postgresql

        return str(self.statements[-1].compile(dialect=postgresql.dialect()))

    def params(self):
        from sqlalchemy.dialects import postgresql

        return self.statements[-1].compile(dialect=postgresql.dialect()).params


class TestApiKeyRepository:
    """
    @class TestApiKeyRepository
    @story US-SEC01-013
    @subtask ST-SEC01-013-BE-02
    In plain words: the tests of this piece (supporting, no TC id).
    """

    def test_table_holds_hashes_and_ids_only(self):
        """
        @tc -
        @story US-SEC01-013
        In plain words: unique key id and unique key hash; no column can hold the key itself.
        """
        table = ApiKeyModel.__table__
        cols = set(table.columns.keys())
        assert {"tenant_id", "key_id", "key_hash", "scopes", "status", "revoked_at"} <= cols
        assert not {"key", "secret", "raw_key", "api_key", "token"} & cols
        assert table.columns["key_id"].unique and table.columns["key_hash"].unique

    def test_contract_is_abstract(self):
        """
        @tc -
        @story US-SEC01-013
        """
        with pytest.raises(TypeError):
            ApiKeyRepository()  # type: ignore[abstract]

    def test_lookup_uses_a_bound_key_id(self):
        """
        @tc -
        @story US-SEC01-013
        """
        session = _Session(value=None)
        assert asyncio.run(ApiKeyDatabaseRepository(session).get_by_key_id("abc123")) is None
        assert "abc123" not in session.sql() and "abc123" in session.params().values()

    def test_insert_adds_and_flushes(self):
        """
        @tc -
        @story US-SEC01-013
        """
        session = _Session()
        row = ApiKeyModel(tenant_id=TENANT, key_id="k1", key_hash="h" * 64)
        assert asyncio.run(ApiKeyDatabaseRepository(session).insert(row)) is row
        assert session.added == [row] and session.flushed

    def test_revoking_names_the_tenant_and_keeps_the_first_revoke_time(self):
        """
        @tc -
        @story US-SEC01-013
        """
        session = _Session(rowcount=1)
        repo = ApiKeyDatabaseRepository(session)
        assert asyncio.run(repo.set_status(TENANT, "k1", "revoked", NOW)) is True
        sql = session.sql()
        assert "tenant_id" in sql and "coalesce" in sql.lower() and "revoked_at" in sql
        session.rowcount = 0
        assert asyncio.run(repo.set_status(TENANT, "k1", "revoked", NOW)) is False

    def test_another_status_does_not_touch_revoked_at(self):
        """
        @tc -
        @story US-SEC01-013
        """
        session = _Session()
        asyncio.run(ApiKeyDatabaseRepository(session).set_status(TENANT, "k1", "active", NOW))
        assert "revoked_at" not in session.sql()
