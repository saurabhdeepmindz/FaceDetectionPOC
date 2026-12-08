"""
@file     libs/tenants/repositories/tenant_limits/test_tenant_limits.py
@module   Tenant administration
@description
  Tests of the limits store with a fake session.
  In plain words: one insert, a second is refused.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-05
"""
import asyncio
import uuid

import pytest
from sqlalchemy.exc import IntegrityError

from libs.common import ConflictException
from libs.tenants.models.tenant_limits_model import TenantLimitsModel
from libs.tenants.repositories.tenant_limits import TenantLimitsDatabaseRepository, TenantLimitsRepository


class FakeSession:
    def __init__(self, error=None):
        self.added, self.error = [], error

    def add(self, obj):
        self.added.append(obj)

    async def flush(self):
        if self.error:
            raise self.error


def limits():
    return TenantLimitsModel(tenant_id=uuid.uuid4(), requests_per_minute=60, monthly_allowance=300000)


class TestTenantLimitsRepository:
    def test_contract_is_abstract(self):
        """@tc TC-PLT01-002-P03"""
        with pytest.raises(TypeError):
            TenantLimitsRepository()

    def test_create_adds_one_row(self):
        """@tc TC-PLT01-002-J03"""
        s, row = FakeSession(), limits()
        assert asyncio.run(TenantLimitsDatabaseRepository(s).create(row)) is row and s.added == [row]

    def test_a_second_row_for_the_tenant_is_a_conflict(self):
        """@tc TC-PLT01-002-P03"""
        s = FakeSession(IntegrityError("insert", {}, Exception("dup")))
        with pytest.raises(ConflictException):
            asyncio.run(TenantLimitsDatabaseRepository(s).create(limits()))
