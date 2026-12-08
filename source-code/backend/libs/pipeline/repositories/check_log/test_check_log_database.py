"""
@file     libs/pipeline/repositories/check_log/test_check_log_database.py
@module   Device API: call log
@description  Tests of the call log writer with a fake session.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none (item 3 wiring; change-list item 90)
@lld-synced v0.1
@status   built
@story    US-API01-010
@subtask  ST-API01-010-BE-01
"""
import asyncio
import uuid

import pytest

from libs.pipeline.ports.check_log_port import CallRow
from libs.pipeline.repositories.check_log.database import BIND, INSERT, CheckLogDatabaseRepository

TENANT = str(uuid.uuid4())
ROW = CallRow("2026-12-07T10:00:00+00:00", TENANT, "k1", "g1", "verify", "match", None, "r1", {"total": 12.0})


class FakeSession:
    def __init__(self, fail=False):
        self.calls, self.fail = [], fail

    async def __aenter__(self):
        return self

    async def __aexit__(self, *a):
        return False

    def begin(self):
        return self

    async def execute(self, statement, params):
        if self.fail:
            raise ConnectionError("db down")
        self.calls.append((statement, params))


class TestCheckLogDatabaseRepository:
    def test_binds_the_tenant_then_inserts_one_row_with_bound_values(self):
        """@tc TC-API01-010-P01"""
        s = FakeSession()
        asyncio.run(CheckLogDatabaseRepository(lambda: s).write(ROW))
        assert s.calls[0][0] is BIND and s.calls[0][1] == {"tenant_id": TENANT}
        assert s.calls[1][0] is INSERT and s.calls[1][1]["call"] == "verify" and isinstance(s.calls[1][1]["tenant_id"], uuid.UUID)

    def test_a_database_failure_is_raised(self):
        """@tc TC-API01-010-S01"""
        with pytest.raises(ConnectionError):
            asyncio.run(CheckLogDatabaseRepository(lambda: FakeSession(True)).write(ROW))
