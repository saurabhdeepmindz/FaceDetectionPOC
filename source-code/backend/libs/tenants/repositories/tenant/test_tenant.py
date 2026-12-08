"""
@file     libs/tenants/repositories/tenant/test_tenant.py
@module   Tenant administration
@description
  Tests of the tenant store with a fake session.
  In plain words: bound values, plain wildcards, one conditional write, taken short code.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-001
@subtask  ST-PLT01-001-BE-07
"""
import asyncio
import uuid

import pytest
from sqlalchemy.dialects import postgresql
from sqlalchemy.exc import IntegrityError

from libs.common import ConflictException
from libs.tenants.models.tenant_model import TenantModel
from libs.tenants.repositories.tenant import TenantDatabaseRepository, TenantRepository

TID = uuid.uuid4()


class _Result:
    def __init__(self, value, rowcount):
        self._v, self.rowcount = value, rowcount

    def scalar_one_or_none(self):
        return self._v

    def scalar_one(self):
        return self._v

    def scalars(self):
        return self

    def all(self):
        return list(self._v or [])


class FakeSession:
    def __init__(self, values=(None,), rowcount=1, flush_error=None):
        self.values, self.rowcount, self.flush_error = list(values), rowcount, flush_error
        self.statements, self.added = [], []

    async def execute(self, stmt):
        self.statements.append(stmt)
        value = self.values.pop(0) if len(self.values) > 1 else self.values[0]
        return _Result(value, self.rowcount)

    def add(self, obj):
        self.added.append(obj)

    async def flush(self):
        if self.flush_error:
            raise self.flush_error

    async def refresh(self, obj):
        self.refreshed = getattr(self, "refreshed", 0) + 1

    def compiled(self, index=-1):
        return self.statements[index].compile(dialect=postgresql.dialect())


class TestTenantRepository:
    def test_contract_is_abstract(self):
        """@tc TC-PLT01-001-P01"""
        with pytest.raises(TypeError):
            TenantRepository()

    def test_search_text_is_a_bound_value_with_plain_wildcards(self):
        """@tc TC-PLT01-001-P02"""
        s = FakeSession(values=[0, []])
        hostile = "x' OR '1'='1 %_"
        asyncio.run(TenantDatabaseRepository(s).list_page(hostile, None, 0, 25))
        sql, params = str(s.compiled(0)), s.compiled(0).params
        assert hostile.lower() not in sql.lower()
        assert any(isinstance(v, str) and "x' or '1'='1" in v and "\\%" in v and "\\_" in v for v in params.values())

    def test_status_filter_and_page_window(self):
        """@tc TC-PLT01-001-J02"""
        s = FakeSession(values=[7, []])
        rows, total = asyncio.run(TenantDatabaseRepository(s).list_page(None, "suspended", 50, 25))
        sql = str(s.compiled(1))
        assert total == 7 and rows == [] and "tenants.status" in sql and "LIMIT" in sql and "OFFSET" in sql
        assert 50 in s.compiled(1).params.values() and 25 in s.compiled(1).params.values()

    def test_short_code_lookup_ignores_letter_case(self):
        """@tc TC-PLT01-001-J05"""
        s = FakeSession(values=[None])
        asyncio.run(TenantDatabaseRepository(s).get_by_short_code_ci(" AbC "))
        assert "lower(tenants.short_code)" in str(s.compiled())
        assert "abc" in s.compiled().params.values()

    def test_insert_refuses_a_taken_code(self):
        """@tc TC-PLT01-001-P05"""
        s = FakeSession(values=[TenantModel(name="x", short_code="ABC")])
        with pytest.raises(ConflictException):
            asyncio.run(TenantDatabaseRepository(s).insert(TenantModel(name="y", short_code="abc")))
        assert s.added == []

    def test_insert_turns_a_lost_race_into_the_same_refusal(self):
        """@tc TC-PLT01-001-P05"""
        s = FakeSession(values=[None], flush_error=IntegrityError("insert", {}, Exception("dup")))
        with pytest.raises(ConflictException):
            asyncio.run(TenantDatabaseRepository(s).insert(TenantModel(name="y", short_code="NEW")))

    def test_insert_gives_an_id(self):
        """@tc TC-PLT01-001-J01"""
        s = FakeSession(values=[None])
        saved = asyncio.run(TenantDatabaseRepository(s).insert(TenantModel(name="y", short_code="NEW")))
        assert isinstance(saved.id, uuid.UUID) and s.added == [saved]

    def test_status_change_is_one_conditional_write(self):
        """@tc TC-PLT01-001-J05"""
        s = FakeSession(rowcount=1)
        assert asyncio.run(TenantDatabaseRepository(s).update_status(TID, "active", "suspended")) is True
        sql = str(s.compiled())
        assert "UPDATE tenants" in sql and "tenants.status = " in sql
        assert asyncio.run(TenantDatabaseRepository(FakeSession(rowcount=0)).update_status(TID, "active", "suspended")) is False
