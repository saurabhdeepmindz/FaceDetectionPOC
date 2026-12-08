"""
@file     libs/tenants/repositories/tenant_status/test_tenant_status_database.py
@module   Platform tenants
@description  Tests of the tenant status reader with a fake session.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API01-007
@subtask  ST-API01-007-BE-07
"""
import asyncio
import uuid

import pytest

from libs.tenants.repositories.tenant_status.database import SQL, DatabaseTenantStatus

ACTIVE, SANDBOX = str(uuid.uuid4()), str(uuid.uuid4())
ROWS = {uuid.UUID(ACTIVE): ("suspended", 0), uuid.UUID(SANDBOX): ("active", 1)}


class FakeSession:
    async def __aenter__(self):
        return self

    async def __aexit__(self, *a):
        return False

    async def execute(self, statement, params):
        assert statement is SQL and isinstance(params["id"], uuid.UUID)
        row = ROWS.get(params["id"])
        return type("R", (), {"first": lambda self: row})()


class TestDatabaseTenantStatus:
    def test_reads_status_and_sandbox(self):
        """@tc TC-API01-007-P01"""
        reader = DatabaseTenantStatus(FakeSession)
        assert asyncio.run(reader.describe(ACTIVE)).status == "suspended"
        assert asyncio.run(reader.describe(SANDBOX)).sandbox is True

    def test_unknown_or_malformed_tenant_is_none(self):
        """@tc TC-API01-007-S01"""
        reader = DatabaseTenantStatus(FakeSession)
        assert asyncio.run(reader.describe(str(uuid.uuid4()))) is None and asyncio.run(reader.describe("not-a-uuid")) is None

    def test_database_failure_is_raised(self):
        """@tc TC-API01-007-S02"""
        def broken():
            raise ConnectionError("db down")

        with pytest.raises(ConnectionError):
            asyncio.run(DatabaseTenantStatus(broken).describe(ACTIVE))
