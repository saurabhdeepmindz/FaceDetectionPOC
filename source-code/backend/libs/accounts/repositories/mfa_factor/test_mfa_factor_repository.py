"""
@file     libs/accounts/repositories/mfa_factor/test_mfa_factor_repository.py
@module   Session and credentials
@description
  Tests of the second-factor model and repository (statements checked, no database).
  In plain words: the seed is only ciphertext, and a code of one time step is accepted once.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/repositories/mfa_factor/test_mfa_factor_repository.py
@lld-synced v0.1
@status   built
@story    US-SEC01-016
@subtask  ST-SEC01-016-BE-02
"""
import asyncio
import uuid
from datetime import UTC, datetime
from types import SimpleNamespace

import pytest

from libs.accounts.models.mfa_factor_model import MfaFactorModel
from libs.accounts.repositories.mfa_factor import MfaFactorDatabaseRepository, MfaFactorRepository

USER = uuid.UUID("44444444-4444-4444-4444-444444444444")
NOW = datetime(2026, 6, 1, 10, 0, tzinfo=UTC)


class _Result:
    def __init__(self, value, rowcount):
        self._value, self.rowcount = value, rowcount

    def scalar_one_or_none(self):
        return self._value


class _Session:
    def __init__(self, value=None, rowcount=1):
        self.value, self.rowcount, self.statements, self.added, self.flushed = value, rowcount, [], [], 0

    async def execute(self, stmt):
        self.statements.append(stmt)
        return _Result(self.value, self.rowcount)

    def add(self, obj):
        self.added.append(obj)

    async def flush(self):
        self.flushed += 1

    def sql(self):
        from sqlalchemy.dialects import postgresql

        return str(self.statements[-1].compile(dialect=postgresql.dialect()))

    def params(self):
        from sqlalchemy.dialects import postgresql

        return self.statements[-1].compile(dialect=postgresql.dialect()).params


class TestMfaFactorRepository:
    """
    @class TestMfaFactorRepository
    @story US-SEC01-016
    @subtask ST-SEC01-016-BE-02
    In plain words: the tests of this piece (supporting, no TC id).
    """

    def test_table_keeps_the_seed_encrypted_and_one_factor_per_user(self):
        """
        @tc -
        @story US-SEC01-016
        """
        table = MfaFactorModel.__table__
        cols = set(table.columns.keys())
        assert {"user_id", "secret_encrypted", "last_used_step", "confirmed_at"} <= cols
        assert not {"secret", "seed", "totp_secret", "secret_plain"} & cols
        assert table.columns["user_id"].unique

    def test_contract_is_abstract(self):
        """
        @tc -
        @story US-SEC01-016
        """
        with pytest.raises(TypeError):
            MfaFactorRepository()  # type: ignore[abstract]

    def test_get_filters_by_user_with_a_bound_value(self):
        """
        @tc -
        @story US-SEC01-016
        """
        session = _Session(value=None)
        assert asyncio.run(MfaFactorDatabaseRepository(session).get(USER)) is None
        assert "user_id" in session.sql() and USER in session.params().values()

    def test_save_adds_a_new_factor(self):
        """
        @tc -
        @story US-SEC01-016
        """
        session = _Session(value=None)
        factor = MfaFactorModel(user_id=USER, secret_encrypted="v1.xxxx")
        assert asyncio.run(MfaFactorDatabaseRepository(session).save(factor)) is factor
        assert session.added == [factor] and session.flushed == 1

    def test_save_over_an_existing_factor_replaces_the_seed_and_resets_use_and_confirmation(self):
        """
        @tc -
        @story US-SEC01-016
        In plain words: enrolling again starts clean: old used step and confirmation do not carry over.
        """
        old = SimpleNamespace(user_id=USER, secret_encrypted="v1.old", last_used_step=99, confirmed_at=NOW)
        session = _Session(value=old)
        out = asyncio.run(MfaFactorDatabaseRepository(session).save(MfaFactorModel(user_id=USER, secret_encrypted="v1.new")))
        assert out is old and old.secret_encrypted == "v1.new" and old.last_used_step is None and old.confirmed_at is None
        assert session.added == []

    def test_confirm_only_changes_an_unconfirmed_factor(self):
        """
        @tc -
        @story US-SEC01-016
        """
        session = _Session(rowcount=1)
        repo = MfaFactorDatabaseRepository(session)
        assert asyncio.run(repo.confirm(USER, NOW)) is True
        assert "confirmed_at IS NULL" in session.sql()
        session.rowcount = 0
        assert asyncio.run(repo.confirm(USER, NOW)) is False

    def test_mark_used_is_one_atomic_update_that_only_moves_forward(self):
        """
        @tc -
        @story US-SEC01-016
        In plain words: the same time step cannot be used twice, and an older step is refused.
        """
        session = _Session(rowcount=1)
        repo = MfaFactorDatabaseRepository(session)
        assert asyncio.run(repo.mark_used(USER, 5000)) is True
        sql = session.sql()
        assert sql.startswith("UPDATE mfa_factors") and "last_used_step IS NULL OR" in sql and "last_used_step <" in sql
        session.rowcount = 0
        assert asyncio.run(repo.mark_used(USER, 5000)) is False
