"""
@file     libs/usage/repositories/usage_counter/test_usage_counter_database.py
@module   Platform metering
@description  Tests of the usage counter with a fake session.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API01-010
@subtask  ST-API01-010-BE-04
"""
import asyncio
import uuid

from libs.usage import UsageCounterDatabaseRepository
from libs.usage.repositories.usage_counter.database import BIND, UPSERT

TENANT = str(uuid.uuid4())


class FakeSession:
    def __init__(self):
        self.calls = []

    async def __aenter__(self):
        return self

    async def __aexit__(self, *a):
        return False

    def begin(self):
        return self

    async def execute(self, statement, params):
        self.calls.append((statement, params))


class TestUsageCounterDatabaseRepository:
    def test_counts_one_check_in_the_first_day_of_the_month(self):
        """@tc TC-API01-010-P01"""
        s = FakeSession()
        asyncio.run(UsageCounterDatabaseRepository(lambda: s).count(TENANT, True))
        assert [c[0] for c in s.calls] == [BIND, UPSERT] and s.calls[1][1]["month"].day == 1

    def test_count_off_writes_nothing(self):
        """@tc TC-API01-010-P02"""
        s = FakeSession()
        asyncio.run(UsageCounterDatabaseRepository(lambda: s).count(TENANT, False))
        assert s.calls == []

    def test_joined_to_a_unit_of_work_it_uses_that_session_and_no_new_transaction(self):
        """@tc TC-API01-010-P03"""
        s = FakeSession()
        asyncio.run(UsageCounterDatabaseRepository(None).with_session(s).count(TENANT, True))
        assert [c[0] for c in s.calls] == [UPSERT]
